"""deney_karsit.py — E5: karşıt arama araçlarının eşit bütçede, tekrarlı kıyası.

Hedef: E1'in on tohumunun her birinde aşamalı kontrolcü (pso_c); hakem: kendi
sabit kazançlı ebeveyni (pso_b). Aranan: oran = J_c / J_b en büyük olan ortam.
Arayıcılar (her biri B = 2048 kapalı çevrim çifti, R tekrar):
  sobol     karıştırılmış Sobol dizisi
  rastgele  düzgün rastgele
  de        diferansiyel evrim (rand/1/bin, 32 birey x 64 kuşak, F=0.7, CR=0.9)
  sac       tek adımlı soft actor-critic (gönderilen makaledeki rakip;
            kod/temel/rakip/sac_rakip.py, 150 rastgele ısınma bölümü)
Başvuru: kontrolcü başına Sobol-16384 taraması (yaklaşık gerçek en kötü).
Ölçütler: bulunan en büyük oran; başvurunun %95'ine ilk ulaşılan değerlendirme;
kenar (oran > 1.15) sayısı.
Çıktı: sonuc/E5_karsit_{vaka}.json
Kullanım: python deney_karsit.py vaka [protokol] [tekrar]
"""
import os
os.environ.setdefault("KMP_DUPLICATE_LIB_OK", "TRUE")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import json, sys, time, pathlib, random
from collections import deque
import numpy as np
import cekirdek as C, vakalar as V

KOK = pathlib.Path(__file__).resolve().parent
SONUC = KOK.parent / "sonuc"
sys.path.insert(0, str(KOK / "temel"))
B = 2048; ESIK = 1.15; AKS_N = 6


def kos(vaka, protokol="izlemeli", R=5, tohum_n=10):
    import torch
    torch.set_num_threads(1)
    from rakip.sac_rakip import SacRakip
    from scipy.stats import qmc
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; m = c["m"]; t0 = time.time()
    lo = np.array([b[0] for b in c["butce"]]); hi = np.array([b[1] for b in c["butce"]])
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
    out = dict(vaka=vaka, protokol=protokol, B=B, R=R, esik=ESIK, kontrolcu=[])
    for s in range(tohum_n):
        r = e1["satirlar"][s]
        thb = np.array(r["pso_b"]["theta"]); thc = np.array(r["pso_c"]["theta"])

        def oran(u):                      # u in [0,1]^m
            env = lo + np.clip(u, 0, 1) * (hi - lo)
            Jb = C.degerlendir(c, thb, env, use_env=False, izle=False)[0]
            Jc = C.degerlendir(c, thc, env, izle=False)[0]
            return Jc / max(Jb, 1e-12)

        U = qmc.Sobol(d=m, scramble=True, seed=99).random(16384)
        ref = np.array([oran(u) for u in U])
        basvuru = float(ref.max())
        K = dict(tohum=s, basvuru=basvuru, basvuru_env=(lo + U[int(ref.argmax())] * (hi - lo)).tolist(),
                 basvuru_kenar_orani=float(np.mean(ref > ESIK)), arama={})

        def kayit(iz, us):
            iz = np.asarray(iz); en = np.maximum.accumulate(iz)
            ilk = np.where(en >= 0.95 * basvuru)[0]
            return dict(enb=float(iz.max()), env=(lo + np.clip(us[int(iz.argmax())], 0, 1) * (hi - lo)).tolist(),
                        ilk95=int(ilk[0]) + 1 if len(ilk) else None, kenar=int(np.sum(iz > ESIK)),
                        enb_512=float(en[511]), enb_1024=float(en[1023]))

        for ad in ("sobol", "rastgele", "de", "sac"):
            K["arama"][ad] = []
            for rep in range(R):
                rng = np.random.default_rng(1000 * rep + 7)
                if ad == "sobol":
                    us = qmc.Sobol(d=m, scramble=True, seed=rep).random(B)
                    iz = [oran(u) for u in us]
                elif ad == "rastgele":
                    us = rng.random((B, m)); iz = [oran(u) for u in us]
                elif ad == "de":
                    NP = 32; X = rng.random((NP, m)); F_ = np.array([oran(x) for x in X])
                    us = list(X.copy()); iz = list(F_)
                    while len(iz) < B:
                        for i in range(NP):
                            a, b_, d = X[rng.choice([j for j in range(NP) if j != i], 3, replace=False)]
                            v = np.clip(a + 0.7 * (b_ - d), 0, 1)
                            kes = rng.random(m) < 0.9; kes[rng.integers(m)] = True
                            y = np.where(kes, v, X[i]); fy = oran(y)
                            us.append(y); iz.append(fy)
                            if fy > F_[i]:
                                X[i] = y; F_[i] = fy
                    us = np.array(us[:B]); iz = iz[:B]
                else:
                    torch.manual_seed(rep); random.seed(rep)
                    rakip = SacRakip()
                    son = dict(kenar=deque(maxlen=20), oran=deque(maxlen=20), odul=deque(maxlen=20))
                    son_aks = 0.0; us = []; iz = []
                    for jen in range(B):
                        obs = np.array([np.mean(son["kenar"]) if son["kenar"] else 0.0,
                                        np.mean(son["oran"]) if son["oran"] else 0.0, 0.0,
                                        np.mean(son["odul"]) if son["odul"] else 0.0,
                                        son_aks, jen / B])
                        aks = rng.uniform(-1, 1, AKS_N) if jen < 150 else rakip.aksiyon(obs)
                        aks = np.asarray(aks, float); aks[m:] = 0.0
                        u = (np.clip(aks[:m], -1, 1) + 1) / 2
                        o = oran(u); kenar = o > ESIK
                        odul = min(o / ESIK, 10.0) + (2.0 if kenar else 0.0)
                        rakip.kaydet_gecis(obs, aks, odul); rakip.guncelle()
                        son["kenar"].append(float(kenar)); son["oran"].append(min(o, 5.0) / 5.0)
                        son["odul"].append(odul); son_aks = float(np.mean(aks[:m]))
                        us.append(u); iz.append(o)
                    us = np.array(us)
                K["arama"][ad].append(kayit(iz, us))
            e = [x["enb"] for x in K["arama"][ad]]
            print(f"{vaka} t{s} {ad:9s} enb ort={np.mean(e):.3f} min={np.min(e):.3f} "
                  f"(basvuru {basvuru:.3f})  ({time.time()-t0:.0f}s)", flush=True)
        out["kontrolcu"].append(K)
        json.dump(out, open(SONUC / f"E5{tag}_karsit_{vaka}.json", "w"), indent=1)
    out["sure_s"] = time.time() - t0
    json.dump(out, open(SONUC / f"E5{tag}_karsit_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    if (SONUC / "_zincir2_dur").exists() and os.environ.get("EAAI_ZINCIR") != "3":
        print("atlandı: zincir 3 koşacak"); sys.exit(0)
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli",
        int(sys.argv[3]) if len(sys.argv) > 3 else 5)
