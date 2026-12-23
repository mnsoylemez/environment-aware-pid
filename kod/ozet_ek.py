"""ozet_ek.py — E2–E7 sonuç dosyalarından özet JSON'ları (makaledeki sayıların kaynağı).
Girdi: sonuc/E{2..7}*.json   Çıktı: sonuc/OZET_E2.json ... OZET_E7.json ve OZET_EK.md
Anahtar düzeni: OZET_En[vaka] izlemeli protokol; OZET_En[vaka + "_g"] gönderilen protokol.
Kullanım: python ozet_ek.py
"""
import json, pathlib
import numpy as np
from istatistik_ana import esli, ga

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"
VAKALAR = ("dizel", "isitici", "motor", "cstr")
md = []


def dosyalar(kok):
    """(anahtar, veri) çiftleri: izlemeli -> vaka, gönderilen -> vaka_g."""
    for v in VAKALAR:
        for tag, ek in (("i", ""), ("", "_g")):
            y = SONUC / f"{kok.format(tag=tag)}_{v}.json"
            if y.exists():
                yield v + ek, v, tag, json.load(open(y))


def os_(x):
    x = np.asarray(x, float)
    return dict(ort=float(x.mean()), std=float(x.std(ddof=1)) if x.size > 1 else float(x.std()), medyan=float(np.median(x)),
                min=float(x.min()), max=float(x.max()))


def e2():
    O = {}
    for k, v, tag, d in dosyalar("E2{tag}_dayaniklilik"):
        e1 = json.load(open(SONUC / f"E1{tag}_ana_{v}.json")); S = e1["satirlar"]
        temiz = {a: np.array([np.mean(r[a]["Jk"]) for r in S]) for a in ("spsa_b", "spsa_c", "pso_b", "pso_c", "pso_b6")}
        temiz["gs_egitim"] = np.array([np.mean(e1["gs_egitim"]["Jk"])])
        temiz["gs_izgara"] = np.array([np.mean(e1["gs_izgara"]["Jk"])])
        o = dict(temiz={a: os_(x) for a, x in temiz.items()}, gurultu={}, bozucu={}, degisen={}, olcum={})
        for s in ("0.005", "0.01", "0.02"):
            o["gurultu"][s] = {a: os_(d["gurultu"][a][s]) for a in d["gurultu"]}
            o["gurultu"][s]["esli pso_c|pso_b"] = esli(d["gurultu"]["pso_b"][s], d["gurultu"]["pso_c"][s])
            o["gurultu"][s]["esli spsa_c|spsa_b"] = esli(d["gurultu"]["spsa_b"][s], d["gurultu"]["spsa_c"][s])
        for a, rows in d["bozucu"].items():
            o["bozucu"][a] = {q: os_([r[q] for r in rows]) for q in ("ise", "tepe", "toparlanma")}
            o["bozucu"][a]["basarisiz"] = int(sum(r["basarisiz"] for r in rows))
        for q in ("ise", "tepe", "toparlanma"):
            o["bozucu"][f"esli {q} pso_c|pso_b"] = esli([r[q] for r in d["bozucu"]["pso_b"]],
                                                       [r[q] for r in d["bozucu"]["pso_c"]])
        for yad in list(d["degisen"]["pso_b"].keys()):
            o["degisen"][yad] = {a: {q: os_([r[q] for r in d["degisen"][a][yad]]) for q in ("J", "ise_rampa", "tepe_rampa")}
                                 for a in d["degisen"]}
            o["degisen"][yad]["basarisiz"] = {a: int(sum(r["J"] >= 1e4 for r in d["degisen"][a][yad])) for a in d["degisen"]}
            for q in ("J", "ise_rampa", "tepe_rampa"):
                o["degisen"][yad][f"esli {q} pso_c|pso_b"] = esli([r[q] for r in d["degisen"]["pso_b"][yad]],
                                                                  [r[q] for r in d["degisen"]["pso_c"][yad]])
        for a in d["olcum"]:
            o["olcum"][a] = {}
            for oran, rows in d["olcum"][a].items():
                x = np.array([r["ort"] for r in rows]); w = np.array([r["enkotu_sapma_ort"] for r in rows])
                t = temiz[a] if len(temiz[a]) == len(x) else temiz[a][:1]
                o["olcum"][a][oran] = dict(ort=float(x.mean()), enkotu_sapma_ort=float(w.mean()),
                                           artis_yuzde_ort=float(np.mean(100 * (x - t) / t)),
                                           artis_yuzde_enkotu_sapma=float(np.mean(100 * (w - t) / t)))
            if a in ("pso_c", "spsa_c"):
                b = temiz[a.replace("_c", "_b")]
                for oran, rows in d["olcum"][a].items():
                    o["olcum"][a][oran]["esli_enkotu_sapma|ebeveyn"] = esli(b, [r["enkotu_sapma_ort"] for r in rows])
        ge = d["gurultulu_egitim"]
        o["gurultulu_egitim"] = dict(
            spsa=os_([r["spsa"]["J_temiz"] for r in ge]), pso=os_([r["pso"]["J_temiz"] for r in ge]),
            spsa_temiz_egitim=os_(temiz["spsa_b"]), pso_temiz_egitim=os_(temiz["pso_b"]),
            esli_pso_gurultulu_temiz=esli(temiz["pso_b"], [r["pso"]["J_temiz"] for r in ge]),
            esli_spsa_gurultulu_temiz=esli(temiz["spsa_b"], [r["spsa"]["J_temiz"] for r in ge]))
        O[k] = o
        md.append(f"\n## E2 {k}\n")
        md.append("| kontrolcü | temiz | σ=0.005 | σ=0.01 | σ=0.02 | bozucu ISE | bozucu tepe | toparlanma | rampa J (alt→üst) | rampa J (üst→alt) |\n|---|---|---|---|---|---|---|---|---|---|")
        for a in d["gurultu"]:
            md.append(f"| {a} | {o['temiz'][a]['ort']:.3f} | " + " | ".join(f"{o['gurultu'][s][a]['ort']:.3f}" for s in ("0.005", "0.01", "0.02"))
                      + f" | {o['bozucu'][a]['ise']['ort']:.4f} | {o['bozucu'][a]['tepe']['ort']:.3f} | {o['bozucu'][a]['toparlanma']['ort']:.2f}"
                      + f" | {o['degisen']['alt_ust'][a]['J']['ort']:.3f} | {o['degisen']['ust_alt'][a]['J']['ort']:.3f} |")
        for s in ("0.005", "0.01", "0.02"):
            e = o["gurultu"][s]["esli pso_c|pso_b"]
            md.append(f"- gürültü σ={s}: pso_c|pso_b kazanç %{e['ort']:+.1f} ± {e['std']:.1f} GA [{e['ga95'][0]:+.1f}, {e['ga95'][1]:+.1f}] (+{e['pozitif']}/−{e['negatif']})")
        for q in ("ise", "tepe", "toparlanma"):
            e = o["bozucu"][f"esli {q} pso_c|pso_b"]
            md.append(f"- bozucu {q}: pso_c|pso_b %{e['ort']:+.1f} ± {e['std']:.1f} (+{e['pozitif']}/−{e['negatif']})")
        for yad in o["degisen"]:
            e = o["degisen"][yad]["esli J pso_c|pso_b"]
            md.append(f"- değişen ortam {yad}: J pso_c|pso_b %{e['ort']:+.1f} ± {e['std']:.1f} (+{e['pozitif']}/−{e['negatif']})")
        for a in o["olcum"]:
            md.append(f"- ortam ölçüm hatası {a}: " + "; ".join(
                f"±{float(oran)*100:.0f}%: ortalama artış %{x['artis_yuzde_ort']:+.1f}, en kötü işaret %{x['artis_yuzde_enkotu_sapma']:+.1f}"
                + (f", ebeveyne göre kazanç %{x['esli_enkotu_sapma|ebeveyn']['ort']:+.1f}" if 'esli_enkotu_sapma|ebeveyn' in x else "")
                for oran, x in o["olcum"][a].items()))
        g = o["gurultulu_egitim"]
        md.append(f"- gürültülü amaçla eğitim (temiz ölçüm): SPSA {g['spsa']['ort']:.3f} (temiz eğitim {g['spsa_temiz_egitim']['ort']:.3f}); "
                  f"PSO {g['pso']['ort']:.3f} (temiz eğitim {g['pso_temiz_egitim']['ort']:.3f})")
    json.dump(O, open(SONUC / "OZET_E2.json", "w"), indent=1)


def e3():
    O = {}
    for k, v, tag, d in dosyalar("E3{tag}_duyarlilik"):
        o = dict(norm=d["norm"], yapilandirma={}, spsa_ac={})
        md.append(f"\n## E3 {k}\n\n| yapılandırma | ebeveyn | aşamalı | kazanç % (kendi maliyeti) | GA | kazanç % (varsayılan maliyet) | yeniden ayar | açık kapanma % |\n|---|---|---|---|---|---|---|---|")
        for ad, y in d["yapilandirma"].items():
            jp, jc = np.array(y["J_ebeveyn"]), np.array(y["J_asamali"])
            e = esli(jp, jc); e0 = esli(y["J_ebeveyn_varsayilan"], y["J_asamali_varsayilan"])
            kap = 100 * (jp.mean() - jc.mean()) / (jp.mean() - y["J_retune"])
            kapm = 100 * (np.median(jp) - np.median(jc)) / (np.median(jp) - y["J_retune"])
            o["yapilandirma"][ad] = dict(lam=y["lam"], w=y["w"], ebeveyn=os_(jp), asamali=os_(jc), esli=e,
                                         esli_varsayilan=e0, J_retune=y["J_retune"],
                                         gereklilik=float(jp.mean() / y["J_retune"]),
                                         kapanma_ortlar=float(kap), kapanma_medyanlar=float(kapm))
            md.append(f"| {ad} | {jp.mean():.3f} | {jc.mean():.3f} | {e['ort']:+.1f} ± {e['std']:.1f} | [{e['ga95'][0]:+.1f}, {e['ga95'][1]:+.1f}] | {e0['ort']:+.1f} | {y['J_retune']:.3f} | {kap:.1f} |")
        # lambda taraması: varsayılan maliyetle koşul ortalaması ve en kötü koşul (ortalama–en kötü ödünleşimi)
        import cekirdek as C, vakalar as V
        c = V.kur(v, "izlemeli" if tag == "i" else "gonderilen")
        e1 = json.load(open(SONUC / f"E1{tag}_ana_{v}.json"))
        kume = {"lam_%g" % c["lam"]: ([r["pso_b"]["theta"] for r in e1["satirlar"]], [r["pso_c"]["theta"] for r in e1["satirlar"]])}
        for ad, y in d["yapilandirma"].items():
            if ad.startswith("lam_"):
                kume[ad] = ([C.tam_theta(c, np.array(t)) for t in y["taban"]], y["theta"])
        o["lam_tarama"] = {}
        md.append("\n| λ | ebeveyn ort | ebeveyn en kötü koşul | aşamalı ort | aşamalı en kötü koşul |\n|---|---|---|---|---|")
        for ad in sorted(kume, key=lambda s: float(s[4:])):
            P, Cc = kume[ad]
            Jp = np.array([C.J_kosullar(c, np.array(t), use_env=False, izle=False) for t in P])
            Jc = np.array([C.J_kosullar(c, np.array(t), izle=False) for t in Cc])
            o["lam_tarama"][ad] = dict(lam=float(ad[4:]), ebeveyn_ort=float(Jp.mean()), ebeveyn_enkotu=float(Jp.max(1).mean()),
                                       asamali_ort=float(Jc.mean()), asamali_enkotu=float(Jc.max(1).mean()),
                                       esli_enkotu=esli(Jp.max(1), Jc.max(1)))
            q = o["lam_tarama"][ad]
            md.append(f"| {ad[4:]} | {q['ebeveyn_ort']:.3f} | {q['ebeveyn_enkotu']:.3f} | {q['asamali_ort']:.3f} | {q['asamali_enkotu']:.3f} |")
        md.append("\n| a × | c × | kazanç % ort ± std | en kötü tohum |\n|---|---|---|---|")
        for ad, y in d["spsa_ac"].items():
            x = np.array(y["kazanc_yuzde"])
            o["spsa_ac"][ad] = dict(a=y["a"], c=y["c"], **os_(x), ga95=ga(x))
            md.append(f"| {ad.split('_')[0][1:]} | {ad.split('_')[1][1:]} | {x.mean():+.1f} ± {x.std(ddof=1):.1f} | {x.min():+.1f} |")
        O[k] = o
    json.dump(O, open(SONUC / "OZET_E3.json", "w"), indent=1)


def e4():
    O = {}
    for k, v, tag, d in dosyalar("E4{tag}_yapi"):
        o = dict(esik=d["esik"], varyant={})
        md.append(f"\n## E4 {k}  (zarf taraması Sobol-2048, eşik {d['esik']})\n\n| varyant | eğitim kazancı % | zarf kazancı % | en kötü oran ort / medyan / maks | oran>eşik payı % ort | geri tepen tohum | yeni güvensiz nokta |\n|---|---|---|---|---|---|---|")
        for ad, y in d["varyant"].items():
            R = y["satirlar"]; a = lambda q: np.array([r[q] for r in R], float)
            o["varyant"][ad] = dict(
                yapi=y["yapi"], kume=y["kume"], eniyileyici=y["eniyileyici"], butce=y["butce"], kelepce=y["kelepce"], lam=y["lam"],
                kazanc8=os_(a("kazanc8")), kazanc8_ga95=ga(a("kazanc8")), kazanc_zarf=os_(a("kazanc_zarf")),
                kazanc_zarf_ga95=ga(a("kazanc_zarf")), enkotu_oran=os_(a("enkotu_oran")),
                geri_tepme_pay=os_(100 * a("geri_tepme_n") / 2048), geri_tepen_tohum=int(np.sum(a("geri_tepme_n") > 0)),
                kotulesen_pay=os_(100 * a("kotulesen_n") / 2048), yeni_guvensiz=os_(a("yeni_guvensiz_n")),
                n_tohum=len(R), enkotu_env=[r["enkotu_env"] for r in R])
            x = o["varyant"][ad]
            md.append(f"| {ad} | {x['kazanc8']['ort']:+.1f} ± {x['kazanc8']['std']:.1f} | {x['kazanc_zarf']['ort']:+.1f} ± {x['kazanc_zarf']['std']:.1f} | "
                      f"{x['enkotu_oran']['ort']:.2f} / {x['enkotu_oran']['medyan']:.2f} / {x['enkotu_oran']['max']:.2f} | {x['geri_tepme_pay']['ort']:.1f} | "
                      f"{x['geri_tepen_tohum']}/{len(R)} | {x['yeni_guvensiz']['ort']:.1f} |")
        O[k] = o
    json.dump(O, open(SONUC / "OZET_E4.json", "w"), indent=1)


def e5():
    O = {}
    for k, v, tag, d in dosyalar("E5{tag}_karsit"):
        Kn = d["kontrolcu"]; ar = ("sobol", "rastgele", "de", "sac")
        o = dict(B=d["B"], R=d["R"], n_kontrolcu=len(Kn), basvuru=[x["basvuru"] for x in Kn],
                 basvuru_env=[x["basvuru_env"] for x in Kn], basvuru_kenar_orani=[x["basvuru_kenar_orani"] for x in Kn],
                 arama={})
        md.append(f"\n## E5 {k}  (B={d['B']}, {d['R']} tekrar, {len(Kn)} kontrolcü)\n\nBaşvuru en kötü oran (tohum bazında): {np.round(o['basvuru'], 3).tolist()}\n\n"
                  "| arayıcı | bulunan / başvuru ort | min | %95'e ulaşan koşu payı | ilk ulaşma medyan | 512'de | 1024'te | kenar sayısı ort |\n|---|---|---|---|---|---|---|---|")
        ortk = {}
        for a in ar:
            nis = np.array([[r["enb"] / x["basvuru"] for r in x["arama"][a]] for x in Kn])
            n5 = np.array([[r["enb_512"] / x["basvuru"] for r in x["arama"][a]] for x in Kn])
            n10 = np.array([[r["enb_1024"] / x["basvuru"] for r in x["arama"][a]] for x in Kn])
            ilk = [r["ilk95"] for x in Kn for r in x["arama"][a]]
            ul = [i for i in ilk if i is not None]
            ken = np.array([[r["kenar"] for r in x["arama"][a]] for x in Kn])
            ortk[a] = nis.mean(1)
            o["arama"][a] = dict(oran_ort=float(nis.mean()), oran_std=float(nis.std(ddof=1)), oran_min=float(nis.min()),
                                 oran_512=float(n5.mean()), oran_1024=float(n10.mean()),
                                 ulasan_pay=float(len(ul) / len(ilk)), ilk95_medyan=float(np.median(ul)) if ul else None,
                                 kenar_ort=float(ken.mean()), kontrolcu_ort=nis.mean(1).tolist(),
                                 mutlak_enb_ort=float(np.mean([r["enb"] for x in Kn for r in x["arama"][a]])))
            x = o["arama"][a]
            md.append(f"| {a} | {x['oran_ort']:.3f} ± {x['oran_std']:.3f} | {x['oran_min']:.3f} | {100*x['ulasan_pay']:.0f}% | {x['ilk95_medyan']} | {x['oran_512']:.3f} | {x['oran_1024']:.3f} | {x['kenar_ort']:.0f} |")
        o["sac_karsi"] = {}
        for a in ("sobol", "rastgele", "de"):
            df = ortk["sac"] - ortk[a]
            from scipy import stats
            try:
                p = float(stats.wilcoxon(ortk["sac"], ortk[a]).pvalue) if np.any(df != 0) else 1.0
            except ValueError:
                p = 1.0
            o["sac_karsi"][a] = dict(fark_ort=float(df.mean()), fark_ga95=ga(df), sac_iyi=int(np.sum(df > 0)),
                                     sac_kotu=int(np.sum(df < 0)), p_wilcoxon=p)
            md.append(f"- SAC − {a} (bulunan/başvuru, kontrolcü ortalaması): {df.mean():+.4f} GA [{o['sac_karsi'][a]['fark_ga95'][0]:+.4f}, {o['sac_karsi'][a]['fark_ga95'][1]:+.4f}]; SAC iyi {int(np.sum(df > 0))}, kötü {int(np.sum(df < 0))}; p={p:.2g}")
        md.append("- Başvuru en kötü ortam (tohum bazında): " + "; ".join(str(np.round(e, 2).tolist()) for e in o["basvuru_env"]))
        O[k] = o
    json.dump(O, open(SONUC / "OZET_E5.json", "w"), indent=1)


def e6():
    O = {}
    for v in VAKALAR:
        y = SONUC / f"E6_guvenlik_{v}.json"
        if not y.exists():
            continue
        d = json.load(open(y)); o = dict(kurallar=d["kurallar"])
        md.append(f"\n## E6 {v}\n\n| protokol | aşama | deney | güvensiz ort (min–maks) | pay % | K1 | K2 | K3 | son J ort |\n|---|---|---|---|---|---|---|---|---|")
        for pr, rows in d["protokol"].items():
            o[pr] = {}
            for a in ("asama1_spsa", "asama1_pso", "asama2"):
                g = np.array([r[a]["guvensiz"] for r in rows]); n = np.array([r[a]["deney"] for r in rows])
                o[pr][a] = dict(deney=os_(n), guvensiz=os_(g), pay_yuzde=os_(100 * g / n),
                                K1=float(np.mean([r[a]["K1_acma"] for r in rows])),
                                K2=float(np.mean([r[a]["K2_salinim"] for r in rows])),
                                K3=float(np.mean([r[a]["K3_doygunluk"] for r in rows])),
                                J=os_([r[a]["J"] for r in rows]), sifir_guvensiz_tohum=int(np.sum(g == 0)))
                x = o[pr][a]
                md.append(f"| {pr} | {a} | {x['deney']['ort']:.0f} | {x['guvensiz']['ort']:.0f} ({x['guvensiz']['min']:.0f}–{x['guvensiz']['max']:.0f}) | {x['pay_yuzde']['ort']:.1f} | {x['K1']:.0f} | {x['K2']:.0f} | {x['K3']:.0f} | {x['J']['ort']:.3f} |")
        yb = SONUC / f"E6b_guvenlik_spsa_{v}.json"          # aşama 2, SPSA ebeveyni üzerinde (deney_guvenlik_spsa.py)
        if yb.exists():
            for pr, rows in json.load(open(yb))["protokol"].items():
                a = "asama2_spsa_ebeveyn"
                g = np.array([r[a]["guvensiz"] for r in rows]); n = np.array([r[a]["deney"] for r in rows])
                o[pr][a] = dict(deney=os_(n), guvensiz=os_(g), pay_yuzde=os_(100 * g / n),
                                K1=float(np.mean([r[a]["K1_acma"] for r in rows])),
                                K2=float(np.mean([r[a]["K2_salinim"] for r in rows])),
                                K3=float(np.mean([r[a]["K3_doygunluk"] for r in rows])),
                                J=os_([r[a]["J"] for r in rows]), J_ebeveyn=os_([r[a]["J_ebeveyn"] for r in rows]),
                                J_E1_fark_enb=float(max(abs(r[a]["J"] - r[a]["J_E1"]) for r in rows)),
                                sifir_guvensiz_tohum=int(np.sum(g == 0)))
                x = o[pr][a]
                md.append(f"| {pr} | {a} | {x['deney']['ort']:.0f} | {x['guvensiz']['ort']:.0f} ({x['guvensiz']['min']:.0f}–{x['guvensiz']['max']:.0f}) | {x['pay_yuzde']['ort']:.1f} | {x['K1']:.0f} | {x['K2']:.0f} | {x['K3']:.0f} | {x['J']['ort']:.3f} |")
        O[v] = o
    json.dump(O, open(SONUC / "OZET_E6.json", "w"), indent=1)


def e7():
    O = {}
    for k, v, tag, d in dosyalar("E7{tag}_kararlilik"):
        o = dict(kontrolcu={})
        md.append(f"\n## E7 {k}\n\n| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |\n|---|---|---|---|---|---|---|---|")
        for a, rows in d["kontrolcu"].items():
            rk = np.array([max(r["rho_egitim"]) for r in rows])
            kararli = [r for r in rows if max(r["rho_egitim"]) < 1]
            al = lambda q: [p[q] for r in kararli for p in r["paylar_egitim"] if p[q] is not None]
            pm, gm, dm = al("pm_derece"), al("gm"), al("gecikme_payi")
            o["kontrolcu"][a] = dict(
                egitim_kararsiz_tohum=int(np.sum(rk >= 1)), rho_egitim_enb=float(rk.max()), rho_egitim_tohum=rk.tolist(),
                zarf_kararsiz_n=int(sum(r["zarf_kararsiz_n"] for r in rows)),
                zarf_kararsiz_tohum=int(sum(r["zarf_kararsiz_n"] > 0 for r in rows)),
                rho_zarf_enb=float(max(r["rho_zarf_enb"] for r in rows)),
                pm_min=float(min(pm)) if pm else None, gm_min=float(min(gm)) if gm else None,
                gecikme_payi_min=float(min(dm)) if dm else None,
                L_sonsuz_enb=float(max(p["L_sonsuz"] for r in rows for p in r["paylar_egitim"])),
                n_tohum=len(rows), pay_hesabi_tohum=len(kararli))
            x = o["kontrolcu"][a]
            f = lambda z, b: "—" if z is None else format(z, b)
            md.append(f"| {a} | {x['egitim_kararsiz_tohum']}/{len(rows)} | {x['rho_egitim_enb']:.4f} | {x['zarf_kararsiz_n']} | {x['zarf_kararsiz_tohum']}/{len(rows)} | {f(x['pm_min'], '.1f')} | {f(x['gm_min'], '.2f')} | {f(x['gecikme_payi_min'], '.3f')} |")
        t = np.array(d["izleme_karsilastirma"]["tablo"]); t2 = np.array(d["izleme_karsilastirma"]["tablo_izleme_kurallari"])
        o["izleme"] = dict(n=d["izleme_karsilastirma"]["n"], kararsiz=int(t[0].sum()), kararli=int(t[1].sum()),
                           gonderilen_olcut_kararsiz_yakalanan=int(t[0, 0]), gonderilen_olcut_kararli_cezalanan=int(t[1, 0]),
                           kurallar_kararsiz_yakalanan=int(t2[0, 0]), kurallar_kararsiz_kacan=int(t2[0, 1]),
                           kurallar_kararli_cezalanan=int(t2[1, 0]), kurallar_kararli_gecen=int(t2[1, 1]))
        x = o["izleme"]
        md.append(f"\nRastgele {x['n']} kazanç kümesi: doğrusal kararsız {x['kararsiz']}, kararlı {x['kararli']}. "
                  f"Gönderilen ölçüt (|y|>10) kararsızların {x['gonderilen_olcut_kararsiz_yakalanan']} tanesini yakaladı. "
                  f"İzleme kuralları: kararsızların {x['kurallar_kararsiz_yakalanan']} tanesi yakalandı, {x['kurallar_kararsiz_kacan']} kaçtı; "
                  f"kararlıların {x['kurallar_kararli_cezalanan']} tanesi reddedildi.")
        O[k] = o
    json.dump(O, open(SONUC / "OZET_E7.json", "w"), indent=1)


def e8():
    O = {}
    for k, v, tag, d in dosyalar("E8{tag}_ince"):
        e1 = json.load(open(SONUC / f"E1{tag}_ana_{v}.json")); S = e1["satirlar"]; R = d["satirlar"]
        Jr = float(np.mean(e1["retune"]["Jk"])); Jr64 = float(np.mean(e1["retune_z"]["Jz64"]))
        pb = np.array([np.mean(r["pso_b"]["Jk"]) for r in S]); pbz = np.array([np.mean(r["pso_b"]["Jz"]) for r in S])
        pc = np.array([np.mean(r["pso_c"]["Jk"]) for r in S]); pcz = np.array([np.mean(r["pso_c"]["Jz"]) for r in S])
        pbz64 = np.array([np.mean(r["pso_b"]["Jz"][:64]) for r in S])
        o = {}
        md.append(f"\n## E8 {k}\n\n| yöntem | eğitim ort ± std | ebeveyne göre % | aşamalıya göre % | açık kapanma % (ort.) | zarf ort | zarfta ebeveyne göre % (+/−) | zarf açık kapanma % | zarfta en kötü oran ort/maks | zarfta oran>1.15 payı % | zarfta güvensiz |\n|---|---|---|---|---|---|---|---|---|---|---|")
        for a in ("ortak_pso6", "ince", "ince_spsa"):
            if a not in R[0]:
                continue
            J = np.array([np.mean(r[a]["Jk"]) for r in R]); Jz = np.array([np.mean(r[a]["Jz"]) for r in R])
            Jz64 = np.array([np.mean(r[a]["Jz"][:64]) for r in R])
            orr = [np.array(r[a]["Jz"]) / np.array(s_["pso_b"]["Jz"]) for r, s_ in zip(R, S)]
            o[a] = dict(egitim=os_(J), zarf=os_(Jz), esli_ebeveyn=esli(pb, J), esli_asamali=esli(pc, J),
                        zarf_esli_ebeveyn=esli(pbz, Jz), zarf_esli_asamali=esli(pcz, Jz),
                        kapanma_ortlar=float(100 * (pb.mean() - J.mean()) / (pb.mean() - Jr)),
                        kapanma_medyanlar=float(100 * (np.median(pb) - np.median(J)) / (np.median(pb) - Jr)),
                        zarf64_kapanma_ortlar=float(100 * (pbz64.mean() - Jz64.mean()) / (pbz64.mean() - Jr64)),
                        zarf64_kapanma_medyanlar=float(100 * (np.median(pbz64) - np.median(Jz64)) / (np.median(pbz64) - Jr64)),
                        enkotu_oran=os_([x.max() for x in orr]), pay_115=os_([100 * np.mean(x > 1.15) for x in orr]),
                        zarf_guvensiz=int(sum(r[a]["zarf_guvensiz"] for r in R)),
                        egitim_guvensiz=int(sum(r[a]["egitim_guvensiz"] for r in R)),
                        egitim_guvensiz_deney=os_([r[a]["egitim_sayac"]["guvensiz"] for r in R]),
                        egitim_guvensiz_pay=os_([100 * r[a]["egitim_sayac"]["guvensiz"] / r[a]["egitim_sayac"]["deney"] for r in R]))
            x = o[a]
            md.append(f"| {a} | {J.mean():.3f} ± {J.std(ddof=1):.3f} | {x['esli_ebeveyn']['ort']:+.1f} | {x['esli_asamali']['ort']:+.1f} | {x['kapanma_ortlar']:.0f} | {Jz.mean():.3f} | "
                      f"{x['zarf_esli_ebeveyn']['ort']:+.1f} ({x['zarf_esli_ebeveyn']['pozitif']}/{x['zarf_esli_ebeveyn']['negatif']}) | {x['zarf64_kapanma_ortlar']:.0f} | "
                      f"{x['enkotu_oran']['ort']:.2f}/{x['enkotu_oran']['max']:.2f} | {x['pay_115']['ort']:.1f} | {x['zarf_guvensiz']} | eğitimde güvensiz deney ort {x['egitim_guvensiz_deney']['ort']:.0f} (%{x['egitim_guvensiz_pay']['ort']:.1f}) |")
        O[k] = o
    json.dump(O, open(SONUC / "OZET_E8.json", "w"), indent=1)


if __name__ == "__main__":
    for f in (e2, e3, e4, e5, e6, e7, e8):
        try:
            f()
        except Exception as ex:           # eksik dosya ya da biçim: bildir, sürdür
            import traceback; traceback.print_exc()
            md.append(f"\n**{f.__name__}: HATA {ex!r}**")
    open(SONUC / "OZET_EK.md", "w", encoding="utf-8").write("# E2–E7 özet (ozet_ek.py)\n" + "\n".join(md) + "\n")
    print("\n".join(md))
