"""deney_duyarlilik.py — E3: ağırlık, lambda, normalizasyon ve SPSA sabitleri.

Her yapılandırmada 10 tohum: PSO sabit kazanç (3000) + aşama 2 (SPSA, 3000) ve
bir kez koşul başına yeniden ayar. Raporlanan: ebeveyn ve aşamalı maliyet
(yapılandırmanın kendi maliyetiyle ve varsayılan maliyetle), eşli kazanç,
çizelgeleme açığının kapanan kesri.
  lam_*    lambda = 0, 0.25, 0.75, 1 (varsayılan 0.5; motor 0.7)
  w_*      ağırlık seçenekleri (varsayılan [1, 10, 0.5, 0.01])
  norm_*   Bölüm 3.3'teki normalizasyon: bileşenler ZN değerine bölünür
  ac_*     aşama 2 SPSA sabitleri: a ve c, 0.5x / 1x / 2x (E1 tabanları üzerinde)
Çıktı: sonuc/E3_duyarlilik_{vaka}.json
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def ozet(c, P, Cc, kw, lam):
    """P, Cc: tohum başına taban3 ve tam theta. kw: maliyet seçenekleri."""
    Jp = np.array([C.J_kosullar(c, C.tam_theta(c, p), use_env=False, izle=False, **kw).mean() for p in P])
    Jc = np.array([C.J_kosullar(c, th, izle=False, **kw).mean() for th in Cc])
    Jp0 = np.array([C.J_kosullar(c, C.tam_theta(c, p), use_env=False, izle=False).mean() for p in P])
    Jc0 = np.array([C.J_kosullar(c, th, izle=False).mean() for th in Cc])
    eniyi = P[int(np.argmin(Jp))]
    Jr = [C.degerlendir(c, C.tam_theta(c, C.yeniden_ayar(c, e, eniyi, **kw)[0]), e, use_env=False,
                        izle=False, **kw)[0] for e in c["env_cond"]]
    return dict(J_ebeveyn=Jp.tolist(), J_asamali=Jc.tolist(),
                J_ebeveyn_varsayilan=Jp0.tolist(), J_asamali_varsayilan=Jc0.tolist(),
                J_retune=float(np.mean(Jr)), taban=[list(map(float, p)) for p in P],
                theta=[list(map(float, t)) for t in Cc])


def kos(vaka, protokol="izlemeli", tohum_n=10):
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; t0 = time.time()
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
    zn = C.tam_theta(c, np.clip(c["zn"], c["lb"], c["ub"]))
    B = np.array([C.degerlendir(c, zn, e, use_env=False, izle=False)[1] for e in c["env_cond"]])
    norm = np.maximum(np.array([B[:, 0].mean(), (B[:, 1]**2).mean(), B[:, 2].mean(), B[:, 3].mean()]), 1e-3)
    W = C.W0
    yap = {
        "lam_0": dict(lam=0.0), "lam_0.25": dict(lam=0.25), "lam_0.75": dict(lam=0.75), "lam_1": dict(lam=1.0),
        "w_asim_dusuk": dict(w=np.array([1, 1, 0.5, 0.01])),
        "w_ts_dusuk": dict(w=np.array([1, 10, 0.1, 0.01])),
        "w_ts_yuksek": dict(w=np.array([1, 10, 2.0, 0.01])),
        "w_ts_yok": dict(w=np.array([1, 10, 0.0, 0.01])),
        "w_efor_yuksek": dict(w=np.array([1, 10, 0.5, 0.1])),
        "w_yalniz_ise": dict(w=np.array([1, 0, 0, 0.0])),
        "norm_esit": dict(w=np.ones(4), norm=norm),
        "norm_ayni_w": dict(w=W, norm=norm),
    }
    out = dict(vaka=vaka, protokol=protokol, norm=norm.tolist(), yapilandirma={})
    for ad, y in yap.items():
        lam = y.get("lam", c["lam"])
        kw = {k: v for k, v in y.items() if k != "lam"}
        P, Cc = [], []
        for s in range(tohum_n):
            p = C.asama1_pso(c, 30_000 + s, lam=lam, **kw)
            P.append(p); Cc.append(C.asama2_spsa(c, p, 40_000 + s, lam=lam, **kw))
        o = ozet(c, P, Cc, kw, lam); o["lam"] = lam
        o["w"] = list(map(float, kw.get("w", W)))
        out["yapilandirma"][ad] = o
        jp, jc = np.array(o["J_ebeveyn"]), np.array(o["J_asamali"])
        print(f"{vaka} {ad}: ebeveyn={jp.mean():.3f} asamali={jc.mean():.3f} "
              f"kazanc=%{100*np.mean((jp-jc)/jp):+.1f} retune={o['J_retune']:.3f} ({time.time()-t0:.0f}s)", flush=True)
    # aşama 2 SPSA sabitleri (E1'in PSO tabanları üzerinde, varsayılan maliyet)
    P = [np.array(r["pso_b"]["theta"][:3]) for r in e1["satirlar"]]
    Jp = np.array([np.mean(r["pso_b"]["Jk"]) for r in e1["satirlar"]])
    out["spsa_ac"] = {}
    for fa in (0.5, 1.0, 2.0):
        for fc in (0.5, 1.0, 2.0):
            sa = dict(c["spsa"]); sa["a"] *= fa; sa["c"] *= fc
            Jc = np.array([C.J_kosullar(c, C.asama2_spsa(c, p, 40_000 + s, sp_ayar=sa), izle=False).mean()
                           for s, p in enumerate(P)])
            out["spsa_ac"][f"a{fa}_c{fc}"] = dict(a=sa["a"], c=sa["c"], J_asamali=Jc.tolist(),
                                                   kazanc_yuzde=(100*(Jp-Jc)/Jp).tolist())
            print(f"{vaka} a x{fa} c x{fc}: kazanc=%{np.mean(100*(Jp-Jc)/Jp):+.1f}", flush=True)
    out["sure_s"] = time.time() - t0
    json.dump(out, open(SONUC / f"E3{tag}_duyarlilik_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli")
