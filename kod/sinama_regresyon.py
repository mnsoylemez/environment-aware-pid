"""sinama_regresyon.py — cekirdek.py, gönderilen makalenin kodunun JIT koşusuyla
(kod/temel/rapor/gereklilik.json) aynı sayıları veriyor mu?
Kullanım: python sinama_regresyon.py [tohum_n]
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

KOK = pathlib.Path(__file__).resolve().parent
ref = json.load(open(KOK / "temel" / "rapor" / "gereklilik.json"))
n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
enb = 0.0
for vaka in V.UC_VAKA:
    c = V.KUR[vaka](); t0 = time.time()
    for s in range(n):
        r = ref[vaka]["satirlar"][s]
        b = C.asama1_spsa(c, s)
        Jsb = C.J_kosullar(c, C.tam_theta(c, b), use_env=False).mean()
        Jsc = C.J_kosullar(c, C.asama2_spsa(c, b, 20_000 + s)).mean()
        p = C.asama1_pso(c, 30_000 + s)
        Jpb = C.J_kosullar(c, C.tam_theta(c, p), use_env=False).mean()
        Jpc = C.J_kosullar(c, C.asama2_spsa(c, p, 40_000 + s)).mean()
        f = [abs(Jsb - r["J_spsa_b"]), abs(Jsc - r["J_spsa_c"]),
             abs(Jpb - r["J_pso_b"]), abs(Jpc - r["J_pso_c"])]
        enb = max(enb, max(f))
        print(vaka, s, ["%.2e" % x for x in f], flush=True)
    print(vaka, "sure %.0f s" % (time.time() - t0))
print("EN BUYUK FARK", enb, "->", "AYNI" if enb < 1e-9 else "FARK VAR")
