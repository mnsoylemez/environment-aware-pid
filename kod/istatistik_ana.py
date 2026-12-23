"""istatistik_ana.py — E1 sonuçlarının tohum düzeyi istatistikleri.
Girdi: sonuc/E1_ana_{vaka}.json   Çıktı: sonuc/OZET_E1.json, sonuc/OZET_E1.md
Tanımlar:
  J_k     bir eğitim koşulundaki bileşik maliyet (Denk. 6)
  J_ort   eğitim koşulları üzerinden ortalama (tablolardaki sayı)
  J_train (1-lambda) ortalama + lambda en büyük (eniyilenen amaç)
  kazanç  100 (J_ebeveyn - J_çocuk) / J_ebeveyn, tohum bazında eşli
  açık kapanma  (J_ebeveyn - J_çocuk) / (J_ebeveyn - J_yeniden_ayar)
  korumalı  çocuk, J_train'i ebeveyninkinden düşük değilse ebeveyn döndürülür
"""
import json, pathlib
import numpy as np
from scipy import stats

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"
VAKALAR = ("dizel", "isitici", "motor", "cstr")
rng = np.random.default_rng(0)


def ga(x, n=20000):
    """Ortalama için önyükleme %95 güven aralığı (tohumlar yeniden örneklenir)."""
    x = np.asarray(x, float)
    b = x[rng.integers(0, len(x), (n, len(x)))].mean(1)
    return [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))]


def esli(Jb, Jc):
    Jb, Jc = np.asarray(Jb), np.asarray(Jc)
    k = 100 * (Jb - Jc) / Jb
    d = Jb - Jc
    try:
        pw = float(stats.wilcoxon(Jb, Jc).pvalue) if np.any(d != 0) else 1.0
    except ValueError:
        pw = 1.0
    return dict(kazanc=k.tolist(), ort=float(k.mean()), std=float(k.std(ddof=1)), medyan=float(np.median(k)),
                ga95=ga(k), p_t=float(stats.ttest_rel(Jb, Jc).pvalue) if np.any(d != 0) else 1.0,
                p_wilcoxon=pw, pozitif=int(np.sum(k > 0)), negatif=int(np.sum(k < 0)),
                enkotu=float(k.min()), mutlak_fark_ort=float(d.mean()), mutlak_fark_ga95=ga(d))


def ana(tag=""):
    O = {}; md = []
    for v in VAKALAR:
        yol = SONUC / f"E1{tag}_ana_{v}.json"
        if not yol.exists():
            continue
        d = json.load(open(yol)); S = d["satirlar"]; lam = d["lam"]; nk = len(d["env_cond"])
        m = len(d["env_cond"][0])
        Jo = lambda k, f="Jk": np.array([np.mean(r[k][f]) for r in S])
        Jt = lambda k: np.array([(1-lam)*np.mean(r[k]["Jk"]) + lam*np.max(r[k]["Jk"]) for r in S])
        o = dict(lam=lam, n_kosul=nk, yontem={})
        for k in ("spsa_b", "spsa_c", "pso_b", "pso_c", "pso_b6", "spsa_b2", "ortak", "ortak_alfasiz"):
            a, z = Jo(k), Jo(k, "Jz")
            zm = np.array([np.max(r[k]["Jz"]) for r in S])
            o["yontem"][k] = dict(J_ort=a.tolist(), ort=float(a.mean()), std=float(a.std(ddof=1)),
                                  medyan=float(np.median(a)), min=float(a.min()), max=float(a.max()),
                                  ga95=ga(a), J_train_ort=float(Jt(k).mean()),
                                  zarf_ort=float(z.mean()), zarf_medyan=float(np.median(z)),
                                  zarf_enkotu_ort=float(zm.mean()), zarf_J=z.tolist())
        o["zn"] = dict(ort=float(np.mean(d["zn"]["Jk"])), zarf_ort=float(np.mean(d["zn"]["Jz"])))
        o["baslangic"] = dict(ort=float(np.mean(d["baslangic"]["Jk"])), zarf_ort=float(np.mean(d["baslangic"]["Jz"])),
                              olcek=d.get("baslangic_olcek"))
        # maliyet bileşenlerinin payı (ağırlıklı terim / J), eğitim koşulları ve tohumlar üzerinden ortalama
        W_ = np.array([1.0, 10.0, 0.5, 0.01])
        def pay(k):
            P = []
            for r in S:
                for bb in r[k]["bil"]:
                    t = W_ * np.array([bb[0], bb[1]**2, bb[2], bb[3]])
                    if t.sum() > 0 and t.sum() < 1e4:
                        P.append(t / t.sum())
            return (100 * np.mean(P, 0)).tolist() if P else None
        o["pay"] = {k: pay(k) for k in ("pso_b", "pso_c", "spsa_b")}
        o["bilesen"] = {k: np.mean([[bb[:4] for bb in r[k]["bil"]] for r in S], axis=(0, 1)).tolist() for k in ("pso_b", "pso_c")}
        Jr = float(np.mean(d["retune"]["Jk"])); Jr64 = float(np.mean(d["retune_z"]["Jz64"]))
        o["retune"] = dict(ort=Jr, Jk=d["retune"]["Jk"], zarf64_ort=Jr64)
        for g in ("gs_egitim", "gs_izgara"):
            o[g] = dict(ort=float(np.mean(d[g]["Jk"])), zarf_ort=float(np.mean(d[g]["Jz"])),
                        zarf_enkotu=float(np.max(d[g]["Jz"])), zarf64_ort=float(np.mean(d[g]["Jz"][:64])))
        o["butce_kapali_cevrim"] = dict(asamali=6000*nk, sabit3000=3000*nk, gs_egitim=3000*nk,
                                        gs_izgara=3000*3**m)
        # eşli kıyaslar
        E = {}
        E["spsa_c|spsa_b"] = esli(Jo("spsa_b"), Jo("spsa_c"))
        E["pso_c|pso_b"] = esli(Jo("pso_b"), Jo("pso_c"))
        E["pso_c|pso_b6"] = esli(Jo("pso_b6"), Jo("pso_c"))
        E["spsa_c|spsa_b2"] = esli(Jo("spsa_b2"), Jo("spsa_c"))
        E["ortak|ortak_alfasiz"] = esli(Jo("ortak_alfasiz"), Jo("ortak"))
        for x_, y_ in (("spsa_b", "ortak"), ("pso_b", "spsa_b"), ("pso_c", "spsa_c")):
            w_ = stats.ttest_ind(Jo(x_), Jo(y_), equal_var=False)
            o.setdefault("welch", {})[f"{x_} vs {y_}"] = dict(p=float(w_.pvalue), t=float(w_.statistic),
                                                             fark_ort=float(Jo(x_).mean() - Jo(y_).mean()))
        E["zarf pso_c|pso_b"] = esli(Jo("pso_b", "Jz"), Jo("pso_c", "Jz"))
        E["zarf spsa_c|spsa_b"] = esli(Jo("spsa_b", "Jz"), Jo("spsa_c", "Jz"))
        # ebeveyn korumalı
        for ck, bk in (("pso_c", "pso_b"), ("spsa_c", "spsa_b")):
            al = Jt(ck) < Jt(bk)
            Jk_ = np.where(al, Jo(ck), Jo(bk)); Jz_ = np.where(al, Jo(ck, "Jz"), Jo(bk, "Jz"))
            E[f"{ck} korumali|{bk}"] = esli(Jo(bk), Jk_); E[f"{ck} korumali|{bk}"]["kabul"] = int(al.sum())
            E[f"zarf {ck} korumali|{bk}"] = esli(Jo(bk, "Jz"), Jz_)
            o["yontem"][ck + "_korumali"] = dict(ort=float(Jk_.mean()), std=float(Jk_.std(ddof=1)),
                                                 medyan=float(np.median(Jk_)), zarf_ort=float(Jz_.mean()),
                                                 zarf_medyan=float(np.median(Jz_)), J_ort=Jk_.tolist())
        o["esli"] = E
        # açık kapanma
        pb, pc = Jo("pso_b"), Jo("pso_c"); pck = np.array(o["yontem"]["pso_c_korumali"]["J_ort"])
        kap = lambda b, c_, r: 100 * (b - c_) / (b - r)
        z64 = lambda k: np.array([np.mean(r[k]["Jz"][:64]) for r in S])
        o["acik"] = dict(
            gereklilik_ort=float(pb.mean() / Jr), gereklilik_medyan=float(np.median(pb) / Jr),
            kapanma_ortlar=float(kap(pb.mean(), pc.mean(), Jr)),
            ortlar_fark_yuzde=float(100 * (pb.mean() - pc.mean()) / pb.mean()),
            kapanma_medyanlar=float(kap(np.median(pb), np.median(pc), Jr)),
            kapanma_tohum=kap(pb, pc, Jr).tolist(), kapanma_tohum_medyan=float(np.median(kap(pb, pc, Jr))),
            kapanma_korumali_ortlar=float(kap(pb.mean(), pck.mean(), Jr)),
            zarf64_kapanma_ortlar=float(kap(z64("pso_b").mean(), z64("pso_c").mean(), Jr64)),
            zarf64_kapanma_medyanlar=float(kap(np.median(z64("pso_b")), np.median(z64("pso_c")), Jr64)),
            zarf64_gs_izgara_kapanma=float(kap(z64("pso_b").mean(), o["gs_izgara"]["zarf64_ort"], Jr64)),
            zarf64_gs_egitim_kapanma=float(kap(z64("pso_b").mean(), o["gs_egitim"]["zarf64_ort"], Jr64)))
        # zarfta geri tepme: tohum bazında en kötü oran ve oran>1.15 payı
        orr = [np.array(r["pso_c"]["Jz"]) / np.array(r["pso_b"]["Jz"]) for r in S]
        o["zarf_oran"] = dict(enkotu=[float(x.max()) for x in orr],
                              pay_115=[float(np.mean(x > 1.15)) for x in orr],
                              pay_kotulesen=[float(np.mean(x > 1.0)) for x in orr])
        o["zarf_oran"].update(enkotu_medyan=float(np.median([x.max() for x in orr])), enkotu_max=float(max(x.max() for x in orr)),
                              enkotu_min=float(min(x.max() for x in orr)),
                              pay_115_ort=float(100 * np.mean([np.mean(x > 1.15) for x in orr])),
                              pay_115_max=float(100 * max(np.mean(x > 1.15) for x in orr)),
                              pay_kotulesen_ort=float(100 * np.mean([np.mean(x > 1.0) for x in orr])),
                              tohum_115=int(sum(np.any(x > 1.15) for x in orr)),
                              iyilesen_pay_ort=float(100 * np.mean([np.mean(x < 1.0) for x in orr])))
        if S[0]["pso_b"].get("rho") and S[0]["pso_b"]["rho"][0] is not None:
            o["rho_enb"] = {k: [float(max(r[k]["rho"])) for r in S] for k in ("spsa_b", "spsa_c", "pso_b", "pso_c", "pso_b6", "spsa_b2", "ortak")}
            o["rho_zn_enb"] = float(max(d["zn"]["rho"]))
        if "bil" in S[0]["pso_b"] and len(S[0]["pso_b"]["bil"][0]) > 4:
            o["izleme_guvensiz_egitim"] = {k: [int(sum(b[4] > 0 for b in r[k]["bil"])) for r in S] for k in ("spsa_b", "spsa_c", "pso_b", "pso_c", "pso_b6", "spsa_b2", "ortak")}
            o["izleme_guvensiz_zarf"] = {k: [r[k].get("zarf_guvensiz") for r in S] for k in ("spsa_b", "spsa_c", "pso_b", "pso_c")}
        o["ceza"] = dict(spsa_b_pm=[r["spsa_b"]["ceza_pm"] for r in S], spsa_b_n=[r["spsa_b"]["ceza_n"] for r in S],
                         pso_b=[r["pso_b"]["ceza"] for r in S], pso_c_pm=[r["pso_c"]["ceza_pm"] for r in S],
                         spsa_c_pm=[r["spsa_c"]["ceza_pm"] for r in S])
        O[v] = o
        md.append(f"\n## {v}  (lambda={lam}, {nk} eğitim koşulu)\n")
        md.append("| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |\n|---|---|---|---|---|")
        md.append(f"| zn | {o['zn']['ort']:.3f} | | {o['zn']['zarf_ort']:.3f} | |")
        for k, y in o["yontem"].items():
            md.append(f"| {k} | {y['ort']:.3f} ± {y['std']:.3f} | {y['medyan']:.3f} | {y['zarf_ort']:.3f} | {y['zarf_medyan']:.3f} |")
        md.append(f"| retune (d) | {Jr:.3f} | | {Jr64:.3f} (64 nokta) | |")
        for g in ("gs_egitim", "gs_izgara"):
            md.append(f"| {g} | {o[g]['ort']:.3f} | | {o[g]['zarf_ort']:.3f} | |")
        md.append("\n| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |\n|---|---|---|---|---|---|---|")
        for k, e in E.items():
            md.append(f"| {k} | {e['ort']:+.1f} ± {e['std']:.1f} | {e['medyan']:+.1f} | [{e['ga95'][0]:+.1f}, {e['ga95'][1]:+.1f}] | {e['p_t']:.2g} | {e['p_wilcoxon']:.2g} | {e['pozitif']}/{e['negatif']} |")
        a = o["acik"]
        md.append(f"\nGereklilik açığı (PSO sabit / yeniden ayar): ortalama {a['gereklilik_ort']:.2f}x, medyan {a['gereklilik_medyan']:.2f}x. "
                  f"Kapanan kesir: ortalamalarla %{a['kapanma_ortlar']:.1f}, medyanlarla %{a['kapanma_medyanlar']:.1f}, "
                  f"tohum medyanı %{a['kapanma_tohum_medyan']:.1f}; zarf(64) ortalamalarla %{a['zarf64_kapanma_ortlar']:.1f}, "
                  f"medyanlarla %{a['zarf64_kapanma_medyanlar']:.1f}; çizelge (ızgara) %{a['zarf64_gs_izgara_kapanma']:.1f}, "
                  f"çizelge (eğitim noktaları) %{a['zarf64_gs_egitim_kapanma']:.1f}.")
        if "rho_enb" in o:
            md.append("Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): " +
                      ", ".join(f"{k} {sum(x >= 1 for x in vv)}/10" for k, vv in o["rho_enb"].items()) +
                      f"; ZN en büyük {o['rho_zn_enb']:.3f}")
        if "izleme_guvensiz_egitim" in o:
            md.append("İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: " +
                      ", ".join(f"{k} {sum(x > 0 for x in vv)}/10" for k, vv in o["izleme_guvensiz_egitim"].items()))
        md.append(f"Zarfta en kötü oran (tohum bazında): {np.round(o['zarf_oran']['enkotu'], 2).tolist()}; "
                  f"oran>1.15 payı: {np.round(o['zarf_oran']['pay_115'], 3).tolist()}")
    json.dump(O, open(SONUC / f"OZET_E1{tag}.json", "w"), indent=1)
    open(SONUC / f"OZET_E1{tag}.md", "w", encoding="utf-8").write("# E1 özet (istatistik_ana.py)\n" + "\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    import sys
    ana(sys.argv[1] if len(sys.argv) > 1 else "")
