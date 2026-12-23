"""deney_ana.py — E1: ana kampanya (tüm yöntemler, on tohum, tek kod tabanı).

Yöntemler (tohum başına):
  zn        (a) Ziegler-Nichols, sabit
  spsa_b    (b) SPSA sabit kazanç, 1000 yineleme (3000 bileşik değerlendirme)
  spsa_c    (c) (b) tabanı + aşama 2 düzeltme katsayıları (SPSA, 3000)
  pso_b     (e) PSO sabit kazanç, 30x100 (3000)
  pso_c     (f) (e) tabanı + aşama 2 (SPSA, 3000)            toplam 6000
  pso_b6    PSO sabit kazanç, 30x200 (6000)  — toplam bütçesi eşit taban çizgisi
  spsa_b2   SPSA sabit kazanç, 2000 yineleme (6000) — toplam bütçesi eşit
  ortak     tüm parametreler birlikte SPSA (3000) — Şekil 6'daki 'joint'
Tohumsuz (vaka başına bir kez):
  retune    (d) eğitim koşullarının her birinde PSO (30x100, tek koşul)
  gs_egitim kazanç çizelgesi: eğitim koşullarındaki (d) kazançları + enterpolasyon
  gs_izgara kazanç çizelgesi: zarfın 3 düzeyli tam ızgarası, her düğümde PSO
  retune_z  ayrılmış zarf kümesinin ilk 64 noktasında koşul başına PSO (alt sınır)
Ölçüm: eğitim koşulları (J ve bileşenler) + ayrılmış Sobol-256 zarf kümesi.
Çıktı: sonuc/E1_ana_{vaka}.json (gönderilen protokol), sonuc/E1i_ana_{vaka}.json (izlemeli)
Kullanım: python deney_ana.py vaka [gonderilen|izlemeli] [tohum_n]
"""
import json, sys, time, pathlib, itertools
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def _rho(c, K3, e):
    if c["ad"] == "cstr":
        return None
    import deney_kararlilik as K
    return K.spektral(c, tuple(float(x) for x in K3), e)


def olc(c, th, use_env, Z, yapi="lin"):
    """Ham maliyet (izle=False), bileşenler [ISE, OS, ts, CE, izleme kodu],
    eğitim koşullarında spektral yarıçap, zarfta güvensiz nokta sayısı."""
    Jk, B, rho = [], [], []
    for e in c["env_cond"]:
        J, b = C.degerlendir(c, th, e, yapi, use_env, izle=False); Jk.append(J); B.append(list(map(float, b)))
        rho.append(_rho(c, C.kazanclar(c, np.asarray(th, float), e, yapi, use_env), e))
    R = [C.degerlendir(c, th, e, yapi, use_env, izle=False) for e in Z]
    return dict(theta=list(map(float, th)), Jk=list(map(float, Jk)), bil=B, rho=rho,
                Jz=[float(r[0]) for r in R], zarf_guvensiz=int(sum(r[1][4] > 0 for r in R)))


def olc_k(c, f, Z):
    Jk, B, rho = [], [], []
    for e in c["env_cond"]:
        J, b = C.degerlendir_k(c, f(e), e, izle=False); Jk.append(J); B.append(list(map(float, b)))
        rho.append(_rho(c, f(e), e))
    R = [C.degerlendir_k(c, f(e), e, izle=False) for e in Z]
    return dict(Jk=list(map(float, Jk)), bil=B, rho=rho,
                Jz=[float(r[0]) for r in R], zarf_guvensiz=int(sum(r[1][4] > 0 for r in R)))


def kos(vaka, protokol="gonderilen", tohum_n=10):
    c = V.kur(vaka, protokol); m = c["m"]; tag = V.ETIKET[protokol]
    Z = C.sobol_zarf(c, 256)
    t0 = time.time()
    out = dict(vaka=vaka, protokol=protokol, baslangic_olcek=c.get("baslangic_olcek", 1.0), env_cond=c["env_cond"].tolist(), zarf=Z.tolist(),
               theta0=c["theta0"].tolist(), lam=c["lam"], satirlar=[])
    zn = C.tam_theta(c, np.clip(c["zn"], c["lb"], c["ub"]))
    out["zn"] = olc(c, zn, False, Z)
    out["baslangic"] = olc(c, C.tam_theta(c, c["theta0"]), False, Z)
    for s in range(tohum_n):
        r = dict(tohum=s)
        g = {}
        b = C.asama1_spsa(c, s, gunluk=g)
        r["spsa_b"] = olc(c, C.tam_theta(c, b), False, Z)
        r["spsa_b"]["ceza_pm"] = g["ceza_pm"]; r["spsa_b"]["ceza_n"] = g["ceza_n"]
        r["spsa_b"]["hist"] = g["hist"][::5].tolist()
        g = {}
        r["spsa_c"] = olc(c, C.asama2_spsa(c, b, 20_000 + s, gunluk=g), True, Z)
        r["spsa_c"]["ceza_pm"] = g["ceza_pm"]; r["spsa_c"]["ceza_n"] = g["ceza_n"]
        g = {}
        p = C.asama1_pso(c, 30_000 + s, gunluk=g)
        r["pso_b"] = olc(c, C.tam_theta(c, p), False, Z)
        r["pso_b"]["ceza"] = g["ceza"]; r["pso_b"]["hist"] = g["hist"].tolist()
        g = {}
        r["pso_c"] = olc(c, C.asama2_spsa(c, p, 40_000 + s, gunluk=g), True, Z)
        r["pso_c"]["ceza_pm"] = g["ceza_pm"]; r["pso_c"]["ceza_n"] = g["ceza_n"]; r["pso_c"]["hist"] = g["hist"][::5].tolist()
        p6 = C.asama1_pso(c, 30_000 + s, n_iter=200)
        r["pso_b6"] = olc(c, C.tam_theta(c, p6), False, Z)
        b2 = C.asama1_spsa(c, s, n_iter=2000)
        r["spsa_b2"] = olc(c, C.tam_theta(c, b2), False, Z)
        # ortak eğitim (taban + katsayılar birlikte), deney_atribusyon deseni
        th0 = C.tam_theta(c, c["theta0"])
        lb = np.concatenate([c["lb"], -c["alfa_sinir"] * np.ones(3*m)])
        ub = np.concatenate([c["ub"], c["alfa_sinir"] * np.ones(3*m)])
        tho, _ = C.spsa(lambda th: C.J_egitim(c, th), th0, lb, ub, c["spsa"], 1000,
                        np.random.default_rng(10_000 + s), koru=c.get("koru", False))
        r["ortak"] = olc(c, tho, True, Z)
        r["ortak_alfasiz"] = olc(c, C.tam_theta(c, tho[:3]), False, Z)
        out["satirlar"].append(r)
        print(f"{vaka} t{s}: spsa_b={np.mean(r['spsa_b']['Jk']):.3f} spsa_c={np.mean(r['spsa_c']['Jk']):.3f} "
              f"pso_b={np.mean(r['pso_b']['Jk']):.3f} pso_c={np.mean(r['pso_c']['Jk']):.3f} "
              f"pso_b6={np.mean(r['pso_b6']['Jk']):.3f} spsa_b2={np.mean(r['spsa_b2']['Jk']):.3f} "
              f"ortak={np.mean(r['ortak']['Jk']):.3f}  ({time.time()-t0:.0f}s)", flush=True)

    # (d) koşul başına yeniden ayar: en iyi PSO tabanıyla tohumlanmış (gönderilen protokol)
    eniyi = min(out["satirlar"], key=lambda r: np.mean(r["pso_b"]["Jk"]))["pso_b"]["theta"][:3]
    Kd_, Jd_ = [], []
    for e in c["env_cond"]:
        x, J = C.yeniden_ayar(c, e, eniyi); Kd_.append(x.tolist())
        Jd_.append(float(C.degerlendir(c, C.tam_theta(c, x), e, use_env=False, izle=False)[0]))
    out["retune"] = dict(kazanc=Kd_, Jk=Jd_, tohum_taban=eniyi)
    print(f"{vaka} retune ort={np.mean(Jd_):.3f}", flush=True)

    # kazanç çizelgesi 1: eğitim koşullarındaki kazançlar
    tur = "dogrusal" if m == 1 else "idw"
    gs = C.Cizelge(c, c["env_cond"], Kd_, tur)
    out["gs_egitim"] = olc_k(c, gs, Z); out["gs_egitim"]["tur"] = tur
    # kazanç çizelgesi 2: 3 düzeyli tam ızgara
    eks = [np.array([lo, 0.5*(lo+hi), hi]) for lo, hi in c["butce"]]
    dug = np.array(list(itertools.product(*eks)))
    Kg = []
    for e in dug:
        x, J = C.yeniden_ayar(c, e, eniyi); Kg.append(x.tolist())
    gz = C.Cizelge(c, dug, Kg, "izgara", eks)
    out["gs_izgara"] = olc_k(c, gz, Z)
    out["gs_izgara"].update(dugum=dug.tolist(), kazanc=Kg)
    # ayrılmış kümenin ilk 64 noktasında koşul başına ayar (alt sınır)
    Jr = []
    for e in Z[:64]:
        x, J = C.yeniden_ayar(c, e, eniyi)
        Jr.append(float(C.degerlendir(c, C.tam_theta(c, x), e, use_env=False, izle=False)[0]))
    out["retune_z"] = dict(Jz64=Jr)
    out["sure_s"] = time.time() - t0
    print(f"{vaka} gs_egitim zarf ort={np.mean(out['gs_egitim']['Jz']):.3f} "
          f"gs_izgara zarf ort={np.mean(out['gs_izgara']['Jz']):.3f} "
          f"retune_z64 ort={np.mean(Jr):.3f}  toplam {out['sure_s']:.0f}s", flush=True)
    json.dump(out, open(SONUC / f"E1{tag}_ana_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "gonderilen",
        int(sys.argv[3]) if len(sys.argv) > 3 else 10)
