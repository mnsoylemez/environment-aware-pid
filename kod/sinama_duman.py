"""sinama_duman.py — E2–E5 betiklerinin kullandığı çağrıların küçük bütçeli duman sınaması.
Sonuç üretmez; yalnız çağrıların hatasız çalıştığını denetler.
Kullanım: python sinama_duman.py [vaka] [protokol]
"""
import os
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
import json, sys, pathlib, itertools
import numpy as np
import cekirdek as C, vakalar as V
import deney_dayaniklilik as D2

vaka = sys.argv[1] if len(sys.argv) > 1 else "dizel"
prot = sys.argv[2] if len(sys.argv) > 2 else "gonderilen"
SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"
c = V.kur(vaka, prot); tag = V.ETIKET[prot]; m = c["m"]; N = len(c["t"])
e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
D = D2.denetleyiciler(c, e1)
e = c["env_cond"][0]
g = np.random.default_rng(0).normal(0, 0.01, N)
boz = np.zeros(N); boz[N // 2:] = 0.2
lo = np.array([b[0] for b in c["butce"]]); hi = np.array([b[1] for b in c["butce"]])
s = np.clip((np.arange(N) / (N - 1) - 0.2) / 0.6, 0, 1)[:, None]
E = lo + s * (hi - lo)
for ad, L in D.items():
    f = L[0]
    a = C.degerlendir_k(c, f(e), e, gur=g, izle=False)[0]
    b = C.degerlendir_k(c, f(e), e, boz=boz, tam=True, izle=False)
    d = C.degerlendir_k(c, f(E), E, tam=True, izle=False)
    print("E2", ad, round(a, 3), round(b[0], 3), round(d[0], 3), np.shape(f(E)), len(b))
print("E2 gur egitim", C.degerlendir(c, C.tam_theta(c, c["theta0"]), e, "lin", False, gur=g)[0])

# E3
zn = C.tam_theta(c, np.clip(c["zn"], c["lb"], c["ub"]))
B = np.array([C.degerlendir(c, zn, x, use_env=False, izle=False)[1] for x in c["env_cond"]])
norm = np.maximum(np.array([B[:, 0].mean(), (B[:, 1]**2).mean(), B[:, 2].mean(), B[:, 3].mean()]), 1e-3)
for kw, lam in ((dict(w=np.ones(4), norm=norm), c["lam"]), (dict(w=np.array([1, 0, 0, 0.0])), 0.0)):
    p = C.asama1_pso(c, 30_000, n_iter=3, lam=lam, **kw)
    th = C.asama2_spsa(c, p, 40_000, n_iter=5, lam=lam, **kw)
    r = C.yeniden_ayar(c, e, p, n_iter=2, **kw)
    print("E3", p, C.J_kosullar(c, th, izle=False, **kw).mean(), r[0])
sa = dict(c["spsa"]); sa["a"] *= 2
print("E3 ac", C.asama2_spsa(c, p, 40_000, n_iter=5, sp_ayar=sa)[:3])

# E4
import deney_yapi as D4
K16 = np.vstack([c["env_cond"], np.array(D4.EK16[vaka], float)])
Z = C.sobol_zarf(c, 8, tohum=2024)
for yapi in C.YAPILAR:
    for kel in ((0.3, 2.5), (0.1, 6.0)):
        th = C.asama2_spsa(c, p, 40_000, n_iter=4, yapi=yapi, alfa_sinir=c["alfa_sinir"],
                           kosullar=K16, kelepce=kel, lam=None)
        na = 3 * C.alfa_boyut(yapi, m)
        f = lambda a: C.J_egitim(c, np.concatenate([p, a]), yapi, True, kosullar=K16, kelepce=kel, lam=None)
        a, _ = C.pso(f, -np.ones(na), np.ones(na), np.random.default_rng(1), [np.zeros(na)], n_iter=2)
        R = [C.degerlendir(c, th, x, yapi, kelepce=kel, izle=False) for x in Z]
        print("E4", yapi, kel, len(th), na, round(float(np.mean([r[0] for r in R])), 3), R[0][1][4])

# E5
import torch, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "temel"))
from rakip.sac_rakip import SacRakip
torch.manual_seed(0); random.seed(0)
rk = SacRakip()
obs = np.zeros(6)
for j in range(200):
    aks = np.random.uniform(-1, 1, 6) if j < 150 else np.asarray(rk.aksiyon(obs), float)
    rk.kaydet_gecis(obs, aks, 1.0); rk.guncelle()
print("E5 sac", aks)
print("DUMAN TAMAM")
