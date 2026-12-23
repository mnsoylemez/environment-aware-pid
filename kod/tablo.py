"""tablo.py — parametre tablosu ve eğitim koşulları tablosu, doğrudan vaka tanımlarından.
Çıktı: makale/tablo_parametre.md (makaleye eklenir), sonuc/OZET_TABLO.json
Kullanım: python tablo.py
"""
import json, pathlib
import numpy as np
import cekirdek as C, vakalar as V

KOK = pathlib.Path(__file__).resolve().parent.parent
AD = dict(dizel="Governor", isitici="Heater", motor="Motor", cstr="Reactor")
BIRIM = dict(dizel="s", isitici="s", motor="s", cstr="min")
ENV = dict(dizel=[r"$T_{\mathrm{amb}}$ (°C)", r"$P_{\mathrm{atm}}$ (kPa)", r"$Q_{\mathrm{fuel}}$ (MJ/kg)"],
           isitici=[r"$T_{\mathrm{out}}$ (°C)"], motor=[r"$T_{\mathrm{mot}}$ (°C)", r"$s_{\mathrm{slip}}$"],
           cstr=[r"$q$ (L/min)", r"$C_{Af}$ (mol/L)", r"$T_f$ (K)"])
g = lambda x: ", ".join(f"{v:.4g}" for v in np.atleast_1d(x))

cs = {v: V.kur(v, "izlemeli") for v in V.TUM_VAKA}
O = {}
sat = []


def satir(ad, f):
    sat.append("| " + ad + " | " + " | ".join(f(v, cs[v]) for v in V.TUM_VAKA) + " |")


satir("Environmental variables", lambda v, c: "; ".join(ENV[v]))
satir("Envelope", lambda v, c: "; ".join(f"[{a:g}, {b:g}]" for a, b in c["butce"]))
satir("Reference values $v^{\\mathrm{ref}}$", lambda v, c: g(c["env_refs"]))
satir("Range widths $r_j$", lambda v, c: g(c["env_ranges"]))
satir("Training conditions $n_c$", lambda v, c: str(len(c["env_cond"])))
satir("Sampling period $h$", lambda v, c: f"{c['dt']:g} {BIRIM[v]}")
satir("Horizon $t_{\\mathrm{end}}$", lambda v, c: f"{c['t'][-1]:g} {BIRIM[v]}")
satir("Actuator limits $[u_{\\min}, u_{\\max}]$", lambda v, c: f"[{c['sinir'][1]:g}, {c['sinir'][2]:g}]")
satir("Integrator limit $I_{\\max}$", lambda v, c: f"{c['sinir'][0]:g}")
satir("Ziegler–Nichols gains $(K_P, K_I, K_D)$", lambda v, c: g(c["zn"]))
satir("Safe-start scale (Section 3.5)", lambda v, c: f"{c['baslangic_olcek']:g}")
satir("Starting gains, monitored protocol", lambda v, c: g(c["theta0"]))
satir("Lower bounds of $(K_P, K_I, K_D)$", lambda v, c: g(c["lb"]))
satir("Upper bounds of $(K_P, K_I, K_D)$", lambda v, c: g(c["ub"]))
satir("Bounds of the coefficients $\\alpha$", lambda v, c: f"±{c['alfa_sinir']:g}")
satir("Clamp $[\\phi_{\\min}, \\phi_{\\max}]$", lambda v, c: "[0.3, 2.5]")
satir("SPSA $a_0$", lambda v, c: f"{c['spsa']['a']:g}")
satir("SPSA $c_0$", lambda v, c: f"{c['spsa']['c']:g}")
satir("SPSA $k_0$, $p_a$, $p_c$, $g_{\\max}$", lambda v, c: f"{c['spsa']['A']:g}, {c['spsa']['rho']:g}, {c['spsa']['gamma']:g}, 10")
satir("Iterations per stage (SPSA)", lambda v, c: "1000")
satir("PSO particles × iterations per stage", lambda v, c: "30 × 100")
satir("$\\lambda$ in Eq. (9)", lambda v, c: f"{c['lam']:g}")
satir("Weights $w_1,\\dots,w_4$", lambda v, c: g(C.W0))
satir("Monitor M1 / M2 / M3 thresholds", lambda v, c: "2 / 0.10 over last 25% / 50% after first 10%")

md = ["Table {#T:parametre}. Plant, controller and training parameters of the four cases. Gains are in the normalized units of each loop (setpoint step = 1).", "",
      "| Quantity | " + " | ".join(AD[v] for v in V.TUM_VAKA) + " |", "|:---|" + ":---|" * 4] + sat
md += ["", "Table {#T:kosul}. Training conditions (the first row of each case is the reference condition).", "",
       "| Case | Variables | Training conditions |", "|:---|:---|:---|"]
for v in V.TUM_VAKA:
    c = cs[v]
    md.append(f"| {AD[v]} | {'; '.join(ENV[v])} | " + "; ".join("(" + ", ".join(f"{x:g}" for x in e) + ")" for e in c["env_cond"]) + " |")
    O[v] = dict(zn=c["zn"].tolist(), baslangic=c["theta0"].tolist(), baslangic_olcek=float(c["baslangic_olcek"]),
                n_kosul=len(c["env_cond"]), n_ortam=c["m"], dt=c["dt"], ufuk=float(c["t"][-1]), lam=c["lam"],
                lb=c["lb"].tolist(), ub=c["ub"].tolist(), spsa=c["spsa"],
                deney_asama=3000 * len(c["env_cond"]), deney_asamali=6000 * len(c["env_cond"]),
                deney_izgara=3000 * 3 ** c["m"], izgara_dugum=3 ** c["m"],
                saat_asama=3000 * len(c["env_cond"]) * float(c["t"][-1]) * (60 if v == "cstr" else 1) / 3600)
    if "acik_cevrim" in c:
        O[v]["acik_cevrim"] = c["acik_cevrim"]
O["izle"] = C.IZLE
(KOK / "makale" / "tablo_parametre.md").write_text("\n".join(md) + "\n", encoding="utf-8")
json.dump(O, open(KOK / "sonuc" / "OZET_TABLO.json", "w"), indent=1, default=float)
print("\n".join(md))
