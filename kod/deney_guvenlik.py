"""deney_guvenlik.py — E6: eğitim sırasında tesisin gördüğü güvensiz deney sayısı.

Bir "deney" = tek ortam koşulunda tek kapalı çevrim adım cevabı. Güvensiz deney:
izleme kurallarından (cekirdek.IZLE: K1 açma, K2 sönmeyen salınım, K3 doygunluk)
en az birini çiğneyen deney. İki protokolde, aynı tohumlarla sayılır:
  asama1_spsa   SPSA sabit kazanç (gönderilen: ZN'den; izlemeli: güvenli başlangıçtan)
  asama1_pso    PSO sabit kazanç
  asama2        E1'in PSO tabanı üzerinde düzeltme katsayıları (SPSA)
Her biri için: toplam deney, güvensiz deney (kural bazında), son maliyet.
Çıktı: sonuc/E6_guvenlik_{vaka}.json (iki protokol birlikte)
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


class Sayac:
    def __init__(self, c, use_env):
        self.c = c; self.ue = use_env; self.deney = 0; self.kural = {1: 0, 2: 0, 3: 0}

    def __call__(self, th):
        c = self.c; v = []
        for e in c["env_cond"]:
            J, b = C.degerlendir(c, th, e, "lin", self.ue)
            self.deney += 1
            if b[4] > 0:
                self.kural[int(b[4])] += 1
            v.append(J)
        v = np.array(v)
        return float((1 - c["lam"]) * v.mean() + c["lam"] * v.max())

    def ozet(self):
        return dict(deney=self.deney, guvensiz=int(sum(self.kural.values())),
                    K1_acma=self.kural[1], K2_salinim=self.kural[2], K3_doygunluk=self.kural[3])


def kos(vaka, tohum_n=10):
    out = dict(vaka=vaka, kurallar=C.IZLE, protokol={}); t0 = time.time()
    for protokol in ("gonderilen", "izlemeli"):
        c = V.kur(vaka, protokol); m = c["m"]; tag = V.ETIKET[protokol]
        e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
        rows = []
        for s in range(tohum_n):
            r = dict(tohum=s)
            th0 = C.tam_theta(c, c["theta0"]); ak = np.zeros(len(th0), bool); ak[:3] = True
            lb = np.concatenate([c["lb"], np.zeros(3*m)]); ub = np.concatenate([c["ub"], np.zeros(3*m)])
            f = Sayac(c, False)
            th, _ = C.spsa(f, th0, lb, ub, c["spsa"], 1000, np.random.default_rng(s), ak,
                           koru=c.get("koru", False))
            r["asama1_spsa"] = dict(f.ozet(), J=float(C.J_kosullar(c, th, use_env=False, izle=False).mean()))
            f = Sayac(c, False)
            x, _ = C.pso(lambda x3: f(C.tam_theta(c, x3)), c["lb"], c["ub"],
                         np.random.default_rng(30_000 + s), [c["theta0"]])
            r["asama1_pso"] = dict(f.ozet(), J=float(C.J_kosullar(c, C.tam_theta(c, x), use_env=False, izle=False).mean()))
            p = np.array(e1["satirlar"][s]["pso_b"]["theta"][:3])
            lb2 = np.concatenate([p, -c["alfa_sinir"]*np.ones(3*m)]); ub2 = np.concatenate([p, c["alfa_sinir"]*np.ones(3*m)])
            f = Sayac(c, True)
            th, _ = C.spsa(f, C.tam_theta(c, p), lb2, ub2, c["spsa"], 1000,
                           np.random.default_rng(40_000 + s), koru=c.get("koru", False))
            r["asama2"] = dict(f.ozet(), J=float(C.J_kosullar(c, th, izle=False).mean()))
            rows.append(r)
            print(f"{vaka} {protokol} t{s}: " + " | ".join(
                f"{k} gz={r[k]['guvensiz']}/{r[k]['deney']} J={r[k]['J']:.3f}"
                for k in ("asama1_spsa", "asama1_pso", "asama2")) + f"  ({time.time()-t0:.0f}s)", flush=True)
        out["protokol"][protokol] = rows
    json.dump(out, open(SONUC / f"E6_guvenlik_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1])
