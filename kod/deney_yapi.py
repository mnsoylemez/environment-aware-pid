"""deney_yapi.py — E4: düzeltme yapısı, eniyileme yeterliliği, kelepçe, eğitim ızgarası.

Soru (Hakem 1-6, Hakem 4): yeniden eğitimden sonra kalan geri tepme bölgesi
yapısal mı, yoksa (i) eksik eniyileme, (ii) katsayı/kelepçe sınırları,
(iii) J_train'deki ortalama–en kötü ödünleşimi, (iv) eğitim kapsamı mı?
E1'in PSO tabanları (10 tohum) sabit tutulur; yalnız aşama 2 değişir.
  yapı        lin (Denk. 2-4), us (Denk. 14), tanh (Denk. 16), kare
  eğitim kümesi  8 (özgün), 16 (yoğun), 64 (Sobol)
  eniyileme   SPSA 3000; SPSA 9000; PSO 3000; PSO 9000 (küresel, katsayı uzayında)
  kelepçe     [0.3, 2.5] (özgün); [0.1, 6]
  lambda      0.5 (özgün); 0; 1   (yalnız aşama 2'de)
Her sonuç için karşıt denetim: Sobol-2048 zarf taraması, oran = J_düzeltmeli/J_ebeveyn;
en kötü oran, oran > 1.15 sayısı, eğitim ve zarf ortalama kazancı.
Çıktı: sonuc/E4_yapi_{vaka}.json
"""
import json, os, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"
ESIK = 1.15

EK16 = dict(
    dizel=[[35, 100, 46], [30, 101.3, 44], [40, 95, 46], [0, 80, 40],
           [50, 85, 46], [-20, 70, 35], [10, 101.3, 46], [35, 75, 38]],
    isitici=[[-2], [12], [25], [35], [45], [48]],
    cstr=[[80, 0.9, 340], [120, 1.1, 360], [110, 0.95, 355], [90, 0.95, 350],
          [110, 1.05, 345], [80, 1.0, 360], [120, 1.0, 340], [100, 1.05, 350]],
    motor=[[60, 0.04], [90, 0.08], [30, 0.08], [90, 0.01]],
)


def kos(vaka, protokol="izlemeli", tohum_n=10):
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; t0 = time.time()
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
    P = [np.array(r["pso_b"]["theta"][:3]) for r in e1["satirlar"]][:tohum_n]
    Z = C.sobol_zarf(c, 2048, tohum=2024)
    K8 = c["env_cond"]
    K16 = np.vstack([K8, np.array(EK16[vaka], float)])
    K64 = C.sobol_zarf(c, 64, tohum=64)
    Rb = [[C.degerlendir(c, C.tam_theta(c, p), e, use_env=False, izle=False) for e in Z] for p in P]
    Jb_z = [np.array([r[0] for r in R]) for R in Rb]
    kb_z = [np.array([r[1][4] for r in R]) for R in Rb]
    Jb_8 = [C.J_kosullar(c, C.tam_theta(c, p), use_env=False, izle=False).mean() for p in P]

    def egit(p, s, yapi, kume, eniy, butce, kelepce, lam):
        kw = dict(kosullar=kume, kelepce=kelepce, lam=lam)
        sinir = c["alfa_sinir"] if kelepce == (0.3, 2.5) else 2 * c["alfa_sinir"]
        if eniy == "spsa":
            return C.asama2_spsa(c, p, 40_000 + s, n_iter=butce // 3, yapi=yapi,
                                 alfa_sinir=sinir, **kw)
        na = 3 * C.alfa_boyut(yapi, c["m"])
        f = lambda a: C.J_egitim(c, np.concatenate([p, a]), yapi, True, **kw)
        a, _ = C.pso(f, -sinir * np.ones(na), sinir * np.ones(na),
                     np.random.default_rng(60_000 + s), [np.zeros(na)], n_iter=butce // 30)
        return np.concatenate([p, a])

    V_ = []   # (ad, yapi, kume_adi, eniy, butce, kelepce, lam)
    for yapi in C.YAPILAR:
        for ka in ("8", "16", "64"):
            V_.append((f"{yapi}_{ka}_spsa3000", yapi, ka, "spsa", 3000, (0.3, 2.5), None))
    for yapi in ("lin", "kare"):
        V_ += [(f"{yapi}_8_spsa9000", yapi, "8", "spsa", 9000, (0.3, 2.5), None),
               (f"{yapi}_8_pso3000", yapi, "8", "pso", 3000, (0.3, 2.5), None),
               (f"{yapi}_8_pso9000", yapi, "8", "pso", 9000, (0.3, 2.5), None),
               (f"{yapi}_64_pso9000", yapi, "64", "pso", 9000, (0.3, 2.5), None)]
    V_ += [("lin_8_spsa3000_genis", "lin", "8", "spsa", 3000, (0.1, 6.0), None),
           ("lin_8_pso9000_genis", "lin", "8", "pso", 9000, (0.1, 6.0), None),
           ("lin_8_spsa3000_lam0", "lin", "8", "spsa", 3000, (0.3, 2.5), 0.0),
           ("lin_8_spsa3000_lam1", "lin", "8", "spsa", 3000, (0.3, 2.5), 1.0)]
    # hafif kapsam (EAAI_HAFIF=1): doğrusal olmayan yapıların 16/64 koşullu eğitimi ve kare_64_pso9000 atlanır
    hafif = os.environ.get("EAAI_HAFIF") == "1"
    if hafif:
        V_ = [v_ for v_ in V_ if not ((v_[1] != "lin" and v_[2] in ("16", "64")))]
    kumeler = {"8": K8, "16": K16, "64": K64}
    out = dict(vaka=vaka, protokol=protokol, esik=ESIK, K16=K16.tolist(), kapsam="hafif" if hafif else "tam", varyant={})
    for ad, yapi, ka, eniy, butce, kel, lam in V_:
        rows = []
        for s, p in enumerate(P):
            th = egit(p, s, yapi, kumeler[ka], eniy, butce, kel, lam)
            J8 = C.J_kosullar(c, th, yapi, kelepce=kel, izle=False).mean()
            Rz = [C.degerlendir(c, th, e, yapi, kelepce=kel, izle=False) for e in Z]
            Jz = np.array([r[0] for r in Rz]); kz = np.array([r[1][4] for r in Rz])
            oran = Jz / np.maximum(Jb_z[s], 1e-12)
            i = int(np.argmax(oran))
            rows.append(dict(tohum=s, theta=list(map(float, th)),
                             kazanc8=float(100 * (Jb_8[s] - J8) / Jb_8[s]),
                             kazanc_zarf=float(100 * (Jb_z[s].mean() - Jz.mean()) / Jb_z[s].mean()),
                             J8=float(J8), Jz_ort=float(Jz.mean()),
                             enkotu_oran=float(oran[i]), enkotu_env=Z[i].tolist(),
                             geri_tepme_n=int(np.sum(oran > ESIK)),
                             guvensiz_n=int(np.sum(kz > 0)),
                             yeni_guvensiz_n=int(np.sum((kz > 0) & (kb_z[s] == 0))),
                             kotulesen_n=int(np.sum(oran > 1.0))))
        out["varyant"][ad] = dict(yapi=yapi, kume=ka, eniyileyici=eniy, butce=butce,
                                  kelepce=kel, lam=lam, satirlar=rows)
        a = lambda k: np.array([r[k] for r in rows])
        print(f"{vaka} {ad:26s} kazanc8=%{a('kazanc8').mean():+6.1f} zarf=%{a('kazanc_zarf').mean():+6.1f} "
              f"enkotu oran ort={a('enkotu_oran').mean():.2f} maks={a('enkotu_oran').max():.2f} "
              f"geri tepme ort={a('geri_tepme_n').mean():.0f}/2048 ({time.time()-t0:.0f}s)", flush=True)
        json.dump(out, open(SONUC / f"E4{tag}_yapi_{vaka}.json", "w"), indent=1)
    out["sure_s"] = time.time() - t0
    json.dump(out, open(SONUC / f"E4{tag}_yapi_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    if (SONUC / "_zincir2_dur").exists() and os.environ.get("EAAI_ZINCIR") != "3":
        print("atlandı: zincir 3 koşacak"); sys.exit(0)
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli")
