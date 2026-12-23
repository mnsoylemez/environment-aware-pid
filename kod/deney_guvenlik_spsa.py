"""deney_guvenlik_spsa.py — E6b: SPSA ebeveyni üzerinde aşama 2 sırasında güvensiz deney sayısı.

E6 (deney_guvenlik.py) aşama 2'yi yalnız PSO ebeveyni üzerinde sayar. Bu betik aynı
sayımı E1'in SPSA ebeveyni (yöntem b) üzerinde yapar; böylece hiçbir aşaması benzetim
gerektirmeyen yol (SPSA → SPSA) için de aşama 2 güvenlik sayısı elde edilir.
Aşama 2 ayarları ve tohum (20 000 + s) E1'deki (c) yöntemiyle aynıdır.
Çıktı: sonuc/E6b_guvenlik_spsa_{vaka}.json (iki protokol birlikte)
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V
from deney_guvenlik import Sayac

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def kos(vaka, tohum_n=10):
    out = dict(vaka=vaka, kurallar=C.IZLE, protokol={}); t0 = time.time()
    for protokol in ("gonderilen", "izlemeli"):
        c = V.kur(vaka, protokol); m = c["m"]; tag = V.ETIKET[protokol]
        e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
        rows = []
        for s in range(tohum_n):
            p = np.array(e1["satirlar"][s]["spsa_b"]["theta"][:3])
            lb2 = np.concatenate([p, -c["alfa_sinir"]*np.ones(3*m)]); ub2 = np.concatenate([p, c["alfa_sinir"]*np.ones(3*m)])
            f = Sayac(c, True)
            th, _ = C.spsa(f, C.tam_theta(c, p), lb2, ub2, c["spsa"], 1000,
                           np.random.default_rng(20_000 + s), koru=c.get("koru", False))
            r = dict(tohum=s, asama2_spsa_ebeveyn=dict(
                f.ozet(), J=float(C.J_kosullar(c, th, izle=False).mean()),
                J_ebeveyn=float(C.J_kosullar(c, C.tam_theta(c, p), use_env=False, izle=False).mean()),
                J_E1=float(np.mean(e1["satirlar"][s]["spsa_c"]["Jk"]))))
            rows.append(r); x = r["asama2_spsa_ebeveyn"]
            print(f"{vaka} {protokol} t{s}: gz={x['guvensiz']}/{x['deney']} J={x['J']:.4f} "
                  f"(E1 spsa_c {x['J_E1']:.4f}; ebeveyn {x['J_ebeveyn']:.4f})  ({time.time()-t0:.0f}s)", flush=True)
        out["protokol"][protokol] = rows
    json.dump(out, open(SONUC / f"E6b_guvenlik_spsa_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1])
