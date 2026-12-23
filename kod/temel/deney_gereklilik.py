"""deney_gereklilik.py — α-GEREKLİ senaryolarda tam kampanya (vaka_genis).

Yöntemler (vaka başına, 10 tohum):
  ZN        : Ziegler–Nichols sabit (deterministik, tohumsuz)
  SPSA-b    : SPSA aşama-1 sabit kazanç (α kilitli, 1000 iter)      [makalenin (b)'si]
  SPSA-c    : SPSA-b tabanı + aşama-2 α (SPSA, 1000 iter)           [makalenin aşamalı (c)'si]
  PSO-b     : PSO sabit kazanç (30 parçacık × 100 iter = eşit bütçe)
  PSO-c     : PSO-b tabanı + aşama-2 α (SPSA, 1000 iter)
  RETUNE    : koşul-başına PSO (PSO-b ile tohumlanmış) — pratik olmayan üst sınır

Rapor: J_ort (eğitim koşulları ortalaması) ort±std; α katkısı (kendi ebeveynine
karşı, eşleştirilmiş); gereklilik boşluğu (sabit / RETUNE); boşluğun α ile
kapatılan oranı.

Kullanım: python deney_gereklilik.py [--tohum-n 10] [--iter 1000] [--jit]
Çıktı: rapor/gereklilik.json
"""
from __future__ import annotations
import argparse, json, time
import numpy as np
import pathlib, sys

KOK = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(KOK))
import makale_sim as M
from vaka import AGIRLIKLAR
import vaka_genis as VG


def J_ort(th, c, use_env):
    return float(np.mean([M.evaluate_controller(np.asarray(th, float), c["plant"], e,
                  c["env_refs"], c["env_ranges"], c["m"], AGIRLIKLAR, use_env)[2]
                  for e in c["env_cond"]]))


def J_train(th, c, use_env):
    return M._composite_J(np.asarray(th, float), c["plant"], np.atleast_2d(c["env_cond"]),
                          c["env_refs"], c["env_ranges"], c["m"], AGIRLIKLAR, use_env, c["lam"])


def pso(c, tohum, seed_extra=None, n_parcacik=30, n_iter=100):
    rng = np.random.default_rng(tohum)
    lb = np.array(c["lb"][:3], float); ub = np.array(c["ub"][:3], float)
    aralik = ub - lb
    X = lb + rng.random((n_parcacik, 3)) * aralik
    X[0] = np.clip(np.array(c["theta0"][:3], float), lb, ub)
    if seed_extra is not None:
        X[1] = np.clip(np.array(seed_extra, float), lb, ub)
    V = (rng.random((n_parcacik, 3)) - 0.5) * 0.2 * aralik
    vmax = 0.2 * aralik
    w, c1, c2 = 0.7298, 1.49618, 1.49618

    def deger(x3):
        th = np.concatenate([x3, np.zeros(len(c["theta0"]) - 3)])
        return J_train(th, c, False)

    P = X.copy(); Pj = np.array([deger(x) for x in X]); g = int(np.argmin(Pj))
    for _ in range(n_iter - 1):
        r1 = rng.random((n_parcacik, 3)); r2 = rng.random((n_parcacik, 3))
        V = np.clip(w*V + c1*r1*(P - X) + c2*r2*(P[g] - X), -vmax, vmax)
        X = np.clip(X + V, lb, ub)
        J = np.array([deger(x) for x in X])
        iyi = J < Pj
        P[iyi] = X[iyi]; Pj[iyi] = J[iyi]; g = int(np.argmin(Pj))
    return P[g], float(Pj[g])


def spsa_egit(c, theta0, use_env, lb, ub, n_iter, rng_tohum):
    M.RNG = np.random.default_rng(rng_tohum)
    th, _ = M.train_pid(np.asarray(theta0, float), c["plant"], c["env_cond"],
                        c["env_refs"], c["env_ranges"], c["m"], AGIRLIKLAR,
                        c["spsa"], lb, ub, n_iter, use_env, worst_case_lam=c["lam"])
    return th


def asama2_alfa(c, taban3, n_iter, rng_tohum):
    """Taban donmuş, yalnız α eğitilir (egit_iki_asamali deseni)."""
    n = len(c["theta0"])
    th0 = np.concatenate([taban3, np.zeros(n - 3)])
    lb2 = list(c["lb"]); ub2 = list(c["ub"])
    lb2[:3] = list(taban3); ub2[:3] = list(taban3)
    return spsa_egit(c, th0, True, lb2, ub2, n_iter, rng_tohum)


def kos(tohum_n=10, n_iter=1000, jit=False):
    if jit:
        import hizli_sim; hizli_sim.yama()
    sonuc = {}
    for vaka in VG.VAKA_ADLARI:
        c = VG.vaka_kur(vaka)
        n = len(c["theta0"])
        zn = np.concatenate([np.clip(np.array(c["theta0"][:3]), c["lb"][:3], c["ub"][:3]),
                             np.zeros(n - 3)])
        J_zn = J_ort(zn, c, False)
        satirlar = []
        t0 = time.time()
        for tohum in range(tohum_n):
            # SPSA aşama-1 (b) ve aşama-2 (c)
            thb = spsa_egit(c, c["theta0"], False, c["lb"], c["ub"], n_iter, tohum)
            J_sb = J_ort(thb, c, False)
            thc = asama2_alfa(c, thb[:3], n_iter, 20_000 + tohum)
            J_sc = J_ort(thc, c, True)
            # PSO tabanı (b*) ve aşama-2 α (c*)
            thp3, _ = pso(c, 30_000 + tohum)
            thp = np.concatenate([thp3, np.zeros(n - 3)])
            J_pb = J_ort(thp, c, False)
            thpc = asama2_alfa(c, thp3, n_iter, 40_000 + tohum)
            J_pc = J_ort(thpc, c, True)
            satirlar.append(dict(
                tohum=tohum, J_spsa_b=J_sb, J_spsa_c=J_sc, J_pso_b=J_pb, J_pso_c=J_pc,
                spsa_katki=100*(J_sb-J_sc)/J_sb, pso_katki=100*(J_pb-J_pc)/J_pb,
                max_alfa_spsa=float(np.abs(thc[3:]).max()),
                max_alfa_pso=float(np.abs(thpc[3:]).max()),
                theta_pso_b=list(map(float, thp3)),
                theta_pso_c=list(map(float, thpc)),
            ))
            r = satirlar[-1]
            print(f"{vaka} t{tohum}: SPSA b={J_sb:7.3f} c={J_sc:7.3f} ({r['spsa_katki']:+5.1f}%)  "
                  f"PSO b={J_pb:7.3f} c={J_pc:7.3f} ({r['pso_katki']:+5.1f}%)  max|α|={r['max_alfa_pso']:.2f}")
        # koşul-başına RETUNE üst sınırı (en iyi PSO-b tabanıyla tohumlanmış)
        en_iyi = min(satirlar, key=lambda r: r["J_pso_b"])
        J_re = []
        for e in c["env_cond"]:
            ce = dict(c); ce["env_cond"] = np.array([e])
            the, _ = pso(ce, 31_000, seed_extra=en_iyi["theta_pso_b"])
            J_re.append(J_ort(np.concatenate([the, np.zeros(n-3)]), ce, False))
        J_re_ort = float(np.mean(J_re))
        s = np.array([[r["J_spsa_b"], r["J_spsa_c"], r["J_pso_b"], r["J_pso_c"],
                       r["spsa_katki"], r["pso_katki"]] for r in satirlar])
        try:
            from scipy import stats
            p_spsa = float(stats.ttest_rel(s[:,0], s[:,1]).pvalue)
            p_pso  = float(stats.ttest_rel(s[:,2], s[:,3]).pvalue)
        except Exception:
            p_spsa = p_pso = None
        bosluk = s[:,2].mean() / J_re_ort
        kapatma = 100 * (s[:,2].mean() - s[:,3].mean()) / max(s[:,2].mean() - J_re_ort, 1e-12)
        print(f"ÖZET {vaka}: ZN={J_zn:.3f}  SPSA-b={s[:,0].mean():.3f}±{s[:,0].std():.3f}  "
              f"SPSA-c={s[:,1].mean():.3f}±{s[:,1].std():.3f} (katkı %{s[:,4].mean():+.1f}, p={p_spsa})")
        print(f"           PSO-b={s[:,2].mean():.3f}±{s[:,2].std():.3f}  "
              f"PSO-c={s[:,3].mean():.3f}±{s[:,3].std():.3f} (katkı %{s[:,5].mean():+.1f}±{s[:,5].std():.1f}, p={p_pso})")
        print(f"           RETUNE={J_re_ort:.3f}  boşluk={bosluk:.2f}x  α'nın kapattığı boşluk %{kapatma:.0f}  ({time.time()-t0:.0f}s)")
        sonuc[vaka] = dict(J_zn=J_zn, J_retune=J_re_ort, J_retune_liste=J_re,
                           p_spsa=p_spsa, p_pso=p_pso, bosluk=bosluk, kapatma_yuzde=kapatma,
                           ozet={k: [float(s[:,i].mean()), float(s[:,i].std())]
                                 for i,k in enumerate(["spsa_b","spsa_c","pso_b","pso_c","spsa_katki","pso_katki"])},
                           satirlar=satirlar)
    yol = KOK / "rapor" / "gereklilik.json"
    json.dump(sonuc, open(yol, "w"), indent=1)
    print("→", yol)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tohum-n", type=int, default=10)
    ap.add_argument("--iter", type=int, default=1000)
    ap.add_argument("--jit", action="store_true")
    a = ap.parse_args()
    kos(a.tohum_n, a.iter, a.jit)
