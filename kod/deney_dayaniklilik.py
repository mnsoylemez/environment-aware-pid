"""deney_dayaniklilik.py — E2: eğitimde görülmemiş sınama koşulları.

E1'de eğitilmiş kontrolcüler (pso_b, pso_c, pso_b6, spsa_b, spsa_c ve iki kazanç
çizelgesi) yeniden eğitilmeden şu sınamalardan geçer (eğitim koşullarında):
  gurultu   geri beslemede beyaz ölçüm gürültüsü, sigma = 0.005, 0.01, 0.02
            (ayar noktasının kesri); koşul başına 5 gürültü gerçeklemesi.
            Maliyet gerçek (gürültüsüz) çıkış üzerinden hesaplanır.
  bozucu    ufkun yarısında tesis girişine 0.2 basamak bozucu; ölçütler bozucu
            sonrası pencere: ISE_d, en büyük sapma, toparlanma süresi (%2).
  degisen   bölüm içinde ortam, zarfın bir köşesinden karşı köşesine doğrusal
            rampa (ufkun %20-%80'i); kazançlar adım adım güncellenir; iki yön.
            Ayrıca yarı genişlikte rampa (zarf ortası -+ aralığın %25'i), iki yön.
  olcum     kontrolcünün gördüğü ortamda sabit sapma: aralığın +-%5 ve +-%10'u
            (her kanalda, tüm işaret bileşimleri; en kötü ve ortalama).
Ek: gürültülü amaçla eğitim — aşama 1 SPSA ve PSO, sigma = 0.01 gürültü altında
(her değerlendirmede yeni gerçekleme), eşit bütçe; sonuç gürültüsüz ölçülür.
Çıktı: sonuc/E2_dayaniklilik_{vaka}.json
"""
import json, sys, time, pathlib, itertools
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def denetleyiciler(c, e1):
    """E1'den: ad -> (tohum listesi ya da tek) kazanç işlevi env -> (Kp,Ki,Kd)."""
    def sabit(th, use_env):
        th = np.asarray(th, float)
        return lambda env: np.stack(C.kazanclar(c, th, np.asarray(env, float), "lin", use_env), -1) \
            if np.ndim(env) == 2 else np.array(C.kazanclar(c, th, np.asarray(env, float), "lin", use_env))
    D = {}
    for ad, ue in (("spsa_b", False), ("spsa_c", True), ("pso_b", False), ("pso_c", True), ("pso_b6", False)):
        D[ad] = [sabit(r[ad]["theta"], ue) for r in e1["satirlar"]]
    tur = e1["gs_egitim"]["tur"]
    D["gs_egitim"] = [C.Cizelge(c, c["env_cond"], e1["retune"]["kazanc"], tur)]
    eks = [np.array([lo, 0.5*(lo+hi), hi]) for lo, hi in c["butce"]]
    D["gs_izgara"] = [C.Cizelge(c, e1["gs_izgara"]["dugum"], e1["gs_izgara"]["kazanc"], "izgara", eks)]
    return D


def kos(vaka, protokol="izlemeli"):
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; m = c["m"]; N = len(c["t"]); dt = c["dt"]
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
    D = denetleyiciler(c, e1)
    out = dict(vaka=vaka, protokol=protokol); t0 = time.time()

    # 1) ölçüm gürültüsü
    rng = np.random.default_rng(777)
    G = {s: [rng.normal(0, s, N) for _ in range(5)] for s in (0.005, 0.01, 0.02)}
    out["gurultu"] = {}
    for ad, L in D.items():
        out["gurultu"][ad] = {}
        for s, gl in G.items():
            v = []
            for f in L:
                v.append(float(np.mean([C.degerlendir_k(c, f(e), e, gur=g, izle=False)[0]
                                        for e in c["env_cond"] for g in gl])))
            out["gurultu"][ad][str(s)] = v
    print(vaka, "gurultu", time.time() - t0, flush=True)

    # 2) bozucu reddi
    k0 = N // 2
    boz = np.zeros(N); boz[k0:] = 0.2
    out["bozucu"] = {}
    for ad, L in D.items():
        rows = []
        for f in L:
            ise, tepe, top, bas = [], [], [], 0
            for e in c["env_cond"]:
                J, b, y, u, er = C.degerlendir_k(c, f(e), e, boz=boz, tam=True, izle=False)
                if J >= C.CEZA:
                    bas += 1; continue
                yd = y[k0:] - 1.0
                ise.append(float(np.sum(yd**2) * dt)); tepe.append(float(np.max(np.abs(yd))))
                dis = np.where(np.abs(yd) >= 0.02)[0]
                top.append(float(dis[-1] * dt) if len(dis) else 0.0)
            rows.append(dict(ise=float(np.mean(ise)), tepe=float(np.mean(tepe)),
                             toparlanma=float(np.mean(top)), basarisiz=bas))
        out["bozucu"][ad] = rows
    print(vaka, "bozucu", time.time() - t0, flush=True)

    # 3) bölüm içinde değişen ortam (köşeden köşeye rampa, iki yön)
    lo = np.array([b[0] for b in c["butce"]]); hi = np.array([b[1] for b in c["butce"]])
    s = np.clip((np.arange(N) / (N - 1) - 0.2) / 0.6, 0, 1)[:, None]
    yollar = {"alt_ust": lo + s * (hi - lo), "ust_alt": hi + s * (lo - hi)}
    # yarı genişlikte rampa: zarfın ortası çevresinde aralığın -%25'inden +%25'ine (ve tersi)
    o_, g_ = 0.5 * (lo + hi), 0.25 * (hi - lo)
    yollar["yarim_alt_ust"] = (o_ - g_) + s * 2 * g_
    yollar["yarim_ust_alt"] = (o_ + g_) - s * 2 * g_
    out["degisen"] = {}
    for ad, L in D.items():
        out["degisen"][ad] = {}
        for yad, E in yollar.items():
            v = []
            for f in L:
                J, b, y, u, er = C.degerlendir_k(c, f(E), E, tam=True, izle=False)
                # rampa penceresi için izleme ölçütü: ISE ve en büyük sapma (t > %20)
                k1 = int(0.2 * N)
                v.append(dict(J=float(J), ise_rampa=float(np.sum((y[k1:] - 1)**2) * dt),
                              tepe_rampa=float(np.nanmax(np.abs(y[k1:] - 1)))))
            out["degisen"][ad][yad] = v
    print(vaka, "degisen", time.time() - t0, flush=True)

    # 4) hatalı ortam ölçümü (yalnız ortamı kullanan kontrolcüler)
    out["olcum"] = {}
    for ad in ("pso_c", "spsa_c", "gs_egitim", "gs_izgara"):
        out["olcum"][ad] = {}
        for oran in (0.05, 0.10):
            sap = [np.array(z) * oran * c["env_ranges"] for z in itertools.product((-1, 1), repeat=m)]
            v = []
            for f in D[ad]:
                Js = np.array([[C.degerlendir_k(c, f(e + d), e, izle=False)[0] for e in c["env_cond"]] for d in sap])
                v.append(dict(ort=float(Js.mean()), enkotu_sapma_ort=float(Js.mean(1).max()),
                              enkotu=float(Js.max())))
            out["olcum"][ad][str(oran)] = v
    print(vaka, "olcum", time.time() - t0, flush=True)

    # 5) gürültülü amaçla aşama 1 eğitimi: SPSA ve PSO
    out["gurultulu_egitim"] = []
    for sd in range(10):
        r = dict(tohum=sd)
        for ad in ("spsa", "pso"):
            gr = np.random.default_rng(50_000 + sd)

            def kw_f(th, _gr=gr):
                vv = np.array([C.degerlendir(c, th, e, "lin", False, gur=_gr.normal(0, 0.01, N))[0]
                               for e in c["env_cond"]])
                return float((1 - c["lam"]) * vv.mean() + c["lam"] * vv.max())
            if ad == "spsa":
                th0 = C.tam_theta(c, c["theta0"]); ak = np.zeros(len(th0), bool); ak[:3] = True
                lb = np.concatenate([c["lb"], np.zeros(len(th0) - 3)])
                ub = np.concatenate([c["ub"], np.zeros(len(th0) - 3)])
                th, _ = C.spsa(kw_f, th0, lb, ub, c["spsa"], 1000, np.random.default_rng(sd), ak, koru=c.get("koru", False))
                x = th[:3]
            else:
                x, _ = C.pso(lambda x3: kw_f(C.tam_theta(c, x3)), c["lb"], c["ub"],
                             np.random.default_rng(30_000 + sd), [c["theta0"]])
            r[ad] = dict(theta=x.tolist(),
                         J_temiz=float(C.J_kosullar(c, C.tam_theta(c, x), use_env=False, izle=False).mean()))
        out["gurultulu_egitim"].append(r)
        print(vaka, "gurultulu egitim", sd, r["spsa"]["J_temiz"], r["pso"]["J_temiz"], flush=True)
    out["sure_s"] = time.time() - t0
    json.dump(out, open(SONUC / f"E2{tag}_dayaniklilik_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli")
