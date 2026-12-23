"""deney_isitici_ideal.py — E9: ısıtıcıda "ideal" kazanç telafisinin maliyeti.

Isıtıcıda tesis kazancı K_h ortamla değişir; çevrim kazancını sabit tutan
düzeltme 1/K_h = 1 - 1.375*delta, yani Denk. (2)-(4) ile (kelepçe dışında) tam
temsil edilir. Soru: bu telafi, maliyet (Denk. 8) açısından da en iyi midir?
  ideal      başvuru koşulunda (20 °C) koşul başına ayarlanmış kazançlar +
             alfa = -1.375 (üç kanalda)
  ideal_gen  aynısı, kelepçe [0.1, 6] ile (50 °C'de 0.25 çarpanı temsil edilir)
  nominal    aynı kazançlar, düzeltmesiz
Kıyas: E1'in koşul başına yeniden ayarı (d), sabit kazanç (e), aşamalı (f).
Ayrıca koşul başına ayarlı kazançların başvuru kazançlarına oranı ile 1/K_h.
Çıktı: sonuc/E9{tag}_isitici_ideal.json   (hafif; saniyeler)
"""
import json, sys, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def kos(protokol="izlemeli"):
    c = V.kur("isitici", protokol); tag = V.ETIKET[protokol]
    e1 = json.load(open(SONUC / f"E1{tag}_ana_isitici.json"))
    kos_ = [list(map(float, e)) for e in c["env_cond"]]
    ref = [i for i, e in enumerate(kos_) if abs(e[0] - 20.0) < 1e-9][0]
    Kr = np.array(e1["retune"]["kazanc"], float)          # koşul başına ayarlı kazançlar
    Knom = Kr[ref]
    Kh = np.array([(60 - 20) / (60 - min(e[0], 59.0)) for e in kos_])
    th_nom = C.tam_theta(c, Knom)
    th_id = th_nom.copy(); th_id[3:] = -1.375
    J = lambda th, env, kel=(0.3, 2.5): np.array([C.degerlendir(c, th, e, use_env=env, izle=False, kelepce=kel)[0]
                                                  for e in c["env_cond"]])
    out = dict(protokol=protokol, kosul=kos_, K_h=Kh.tolist(), ters_K_h=(1 / Kh).tolist(),
               kazanc_nominal=Knom.tolist(), kazanc_kosul=Kr.tolist(),
               oran_kosul=(Kr / np.maximum(Knom, 1e-12)).tolist(),
               J_nominal=J(th_nom, False).tolist(), J_ideal=J(th_id, True).tolist(),
               J_ideal_gen=J(th_id, True, (0.1, 6.0)).tolist(),
               J_kosul=[float(C.degerlendir(c, C.tam_theta(c, k), e, use_env=False, izle=False)[0]) for k, e in zip(Kr, c["env_cond"])],
               J_sabit=np.mean([J(np.array(r["pso_b"]["theta"]), False) for r in e1["satirlar"]], 0).tolist(),
               J_asamali=np.mean([J(np.array(r["pso_c"]["theta"]), True) for r in e1["satirlar"]], 0).tolist())
    # doygunluk: eyleyicinin sınırda kaldığı örnek payı ve bileşenler (ISE, OS, ts, CE)
    def ayr(th, env):
        r = []
        for ee in c["env_cond"]:
            Jx, bb, y, u, er = C.degerlendir(c, th, ee, use_env=env, izle=False, tam=True)
            u = np.asarray(u, float)
            r.append(dict(J=float(Jx), ise=float(bb[0]), os=float(bb[1]), ts=float(bb[2]), ce=float(bb[3]),
                          doygun_pay=float(np.mean((u >= c["sinir"][2] - 1e-9) | (u <= c["sinir"][1] + 1e-9))),
                          u_tepe=float(np.max(u))))
        return r
    out["ayrinti_nominal"] = ayr(th_nom, False); out["ayrinti_ideal"] = ayr(th_id, True)
    out["ayrinti_kosul"] = []
    for k_, ee in zip(Kr, c["env_cond"]):
        Jx, bb, y, u, er = C.degerlendir(c, C.tam_theta(c, k_), ee, use_env=False, izle=False, tam=True)
        u = np.asarray(u, float)
        out["ayrinti_kosul"].append(dict(J=float(Jx), ts=float(bb[2]), os=float(bb[1]),
                                         doygun_pay=float(np.mean((u >= c["sinir"][2] - 1e-9) | (u <= c["sinir"][1] + 1e-9)))))
    out["u_sinir"] = [float(c["sinir"][1]), float(c["sinir"][2])]
    for ad in ("ayrinti_nominal", "ayrinti_ideal", "ayrinti_kosul"):
        print(ad, [(round(r["ts"], 1), round(r["os"], 3), round(r["doygun_pay"], 3)) for r in out[ad]])
    for k in ("J_nominal", "J_ideal", "J_ideal_gen", "J_kosul", "J_sabit", "J_asamali"):
        if out[k] is not None:
            out[k + "_ort"] = float(np.mean(out[k]))
    json.dump(out, open(SONUC / f"E9{tag}_isitici_ideal.json", "w"), indent=1)
    for k in ("J_nominal", "J_ideal", "J_ideal_gen", "J_kosul", "J_sabit", "J_asamali"):
        print(k, None if out[k] is None else np.round(out[k], 2).tolist(), out.get(k + "_ort"))
    print("oran Kp,Ki,Kd / 1/K_h:", np.round(out["oran_kosul"], 2).tolist(), np.round(out["ters_K_h"], 2).tolist())


if __name__ == "__main__":
    kos(sys.argv[1] if len(sys.argv) > 1 else "izlemeli")
