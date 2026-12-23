"""deney_ince.py — E8: taban kazançlar ile katsayıların birlikte eniyilenmesi (küresel).

Aşamalı eğitimde taban kazançlar, düzeltme yokken bulunan uzlaşma değerinde dondurulur.
Soru: taban kazançlar da serbest bırakılırsa aynı doğrusal yapı ne kadar kazanır, ve
bu kazanç eğitim koşullarının dışına taşınır mı?
  ortak_pso6   3 + 3 n_v parametrenin tümü PSO ile, 6000 bileşik değerlendirme
               (aşamalı ile eşit toplam bütçe); sürü, protokolün başlangıç kazançlarıyla tohumlanır
  ince         aşamalı çözümden başlayan ortak PSO inceltmesi, 3000 bileşik değerlendirme
               (toplam 9000); sürü, ebeveyn ve aşamalı çözümle tohumlanır
  ince_spsa    aşamalı çözümden başlayan ortak korumalı SPSA (Algoritma 1), 1000 yineleme
               (3000 bileşik değerlendirme, toplam 9000); tüm parametreler serbest
Her koşuda eğitim sırasında tesisin gördüğü güvensiz deney sayısı da sayılır.
Her ikisi E1'in tohumlarıyla; eğitim koşulları ve ayrılmış zarf kümesi (E1'deki 256 nokta).
Çıktı: sonuc/E8{tag}_ince_{vaka}.json
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def kos(vaka, protokol="izlemeli"):
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; m = c["m"]; t0 = time.time()
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json")); Z = np.array(e1["zarf"])
    lb = np.concatenate([c["lb"], -c["alfa_sinir"] * np.ones(3 * m)])
    ub = np.concatenate([c["ub"], c["alfa_sinir"] * np.ones(3 * m)])
    say = dict(deney=0, guvensiz=0)

    def f(th):
        v = []
        for e in c["env_cond"]:
            J, bb = C.degerlendir(c, th, e)
            say["deney"] += 1; say["guvensiz"] += int(bb[4] > 0); v.append(J)
        v = np.array(v)
        return float((1 - c["lam"]) * v.mean() + c["lam"] * v.max())

    def olc(th):
        Rk = [C.degerlendir(c, th, e, izle=False) for e in c["env_cond"]]
        Rz = [C.degerlendir(c, th, e, izle=False) for e in Z]
        return dict(theta=list(map(float, th)), Jk=[float(r[0]) for r in Rk], Jz=[float(r[0]) for r in Rz],
                    egitim_guvensiz=int(sum(r[1][4] > 0 for r in Rk)), zarf_guvensiz=int(sum(r[1][4] > 0 for r in Rz)))
    rows = []
    for s, r in enumerate(e1["satirlar"]):
        p = np.array(r["pso_b"]["theta"]); pc = np.array(r["pso_c"]["theta"])
        say.update(deney=0, guvensiz=0)
        x6, _ = C.pso(f, lb, ub, np.random.default_rng(80_000 + s), [C.tam_theta(c, c["theta0"])], n_iter=200)
        s6 = dict(say); say.update(deney=0, guvensiz=0)
        xi, _ = C.pso(f, lb, ub, np.random.default_rng(70_000 + s), [p, pc], n_iter=100)
        si = dict(say); say.update(deney=0, guvensiz=0)
        xs, _ = C.spsa(f, pc.copy(), lb, ub, c["spsa"], 1000, np.random.default_rng(90_000 + s), koru=c.get("koru", False))
        ss = dict(say)
        rows.append(dict(tohum=s, ortak_pso6=dict(olc(x6), egitim_sayac=s6), ince=dict(olc(xi), egitim_sayac=si),
                         ince_spsa=dict(olc(xs), egitim_sayac=ss)))
        print(f"{vaka} t{s}: ebeveyn={np.mean(r['pso_b']['Jk']):.3f} asamali={np.mean(r['pso_c']['Jk']):.3f} "
              f"ortak_pso6={np.mean(rows[-1]['ortak_pso6']['Jk']):.3f} ince={np.mean(rows[-1]['ince']['Jk']):.3f} ince_spsa={np.mean(rows[-1]['ince_spsa']['Jk']):.3f} gz={si['guvensiz']}/{si['deney']},{ss['guvensiz']}/{ss['deney']} | zarf "
              f"{np.mean(r['pso_b']['Jz']):.3f} {np.mean(r['pso_c']['Jz']):.3f} {np.mean(rows[-1]['ortak_pso6']['Jz']):.3f} "
              f"{np.mean(rows[-1]['ince']['Jz']):.3f}  ({time.time()-t0:.0f}s)", flush=True)
    json.dump(dict(vaka=vaka, protokol=protokol, satirlar=rows, sure_s=time.time() - t0),
              open(SONUC / f"E8{tag}_ince_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli")
