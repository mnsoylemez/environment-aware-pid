"""vaka_genis.py — α'nın GEREKLİ olduğu genişletilmiş çevre senaryoları.

Tasarım ilkesi: sabit tek kazanç setinin tüm koşulları taşıyamayacağı,
kazanç-programlamanın (dolayısıyla α düzeltmesinin) fiziksel olarak zorunlu
olduğu rejimler — ama düzeltme kelepçesi [0.3, 2.5]'in telafi edebileceği
dinamik aralık içinde kalacak şekilde.

DİZEL (genişletilmiş): T −20…50 °C, P 70…101.3 kPa (yüksek irtifa),
Q 35…46 MJ/kg. Ek fizik: soğukta tutuşma gecikmesi — ölü zaman
L_eff = L·(1 + 0.015·(T_ref − T)), soğukta L 0.15→0.25 s (dizel soğuk
çalıştırmada tutuşma gecikmesi artışı; yakıt viskozitesi + şarj yoğunluğu).
Kazanç aralığı ≈ 0.53–1.31×, ölü zaman ≈ 0.09–0.25 s.

ISITICI (genişletilmiş): T_sp = 60 °C, dış sıcaklık −5…50 °C (ref 20),
ve fiziksel gerekçeli ölü zaman L_h = 1.0 s (ısı dağıtım/taşıma gecikmesi;
SOPDT model). K_eff = K_h·(T_sp−T_ref)/(T_sp−T_out): 40/65 = 0.62× … 40/10
= 4.0× (6.5× kazanç salınımı, setpoint her koşulda ulaşılabilir: 0.62·2>1).
Ölü zaman + kazanç salınımı birlikte gerçek kazanç-programlama talebi
yaratır; ideal telafi δ'da TAM DOĞRUSAL (ısı kaybı yasası).

MOTOR: bilinçli olarak DEĞİŞTİRİLMEDİ — zayıf-kanal kontrast vakası
(tasarım kuralının "α verme" tarafı).
"""
from __future__ import annotations
import numpy as np
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import makale_sim as M

# ── SOPDT: ikinci-derece + ölü zaman (ısıtıcı v2 için) ──────────────────────
from numba import njit

@njit(cache=True)
def _sopdt(Kp, Ki, Kd, Kh, tau1, tau2, L, t, sp, dt):
    N = len(t)
    y = np.zeros(N); x1 = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    integral_e = 0.0; prev_e = 0.0
    delay = round(L / dt)
    u_del = np.zeros(N + delay)
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        integral_e = min(max(integral_e + e[k]*dt, -20.0), 20.0)
        deriv = (e[k] - prev_e) / dt
        u[k] = min(max(Kp*e[k] + Ki*integral_e + Kd*deriv, -1.0), 2.0)
        u_del[k + delay] = u[k]
        u_act = u_del[k]
        x1[k] = x1[k-1] + ((-x1[k-1] + Kh*u_act) / tau1) * dt
        y[k]  = y[k-1]  + ((-y[k-1]  + x1[k])   / tau2) * dt
        prev_e = e[k]
    return y, u, e

def simulate_sopdt(Kp, Ki, Kd, Kh, tau1, tau2, L, t, sp, dt):
    y, u, e = _sopdt(Kp, Ki, Kd, Kh, tau1, tau2, L, t, sp, dt)
    return y, u, e, t

from vaka import vaka_kur as vaka_kur_dar, AGIRLIKLAR


def vaka_kur(vaka: str) -> dict:
    if vaka == "dizel":
        Kproc, tau, L = 1.2, 0.8, 0.15
        T_ref, P_ref, Q_ref = 25.0, 101.3, 42.5
        dt = 0.01; t = np.arange(0, 12 + dt, dt); sp = np.ones_like(t)

        def plant(Kp, Ki, Kd, env):
            Ke = Kproc * (env[1] / P_ref) * ((T_ref + 273.15) / (env[0] + 273.15)) * (env[2] / Q_ref)
            te = tau * (1 + 0.1 * (env[0] - T_ref) / (T_ref + 273.15))
            Le = max(0.05, L * (1 + 0.015 * (T_ref - env[0])))   # soğuk-ateşleme gecikmesi
            return M.simulate_fopdt(Kp, Ki, Kd, Ke, te, Le, t, sp, dt)

        Kp_zn = 1.2 * tau / (Kproc * L); Ki_zn = Kp_zn / (2 * L); Kd_zn = Kp_zn * 0.5 * L
        return dict(
            plant=plant, m=3,
            env_refs=np.array([T_ref, P_ref, Q_ref]),
            env_ranges=np.array([70.0, 31.3, 11.0]),
            butce=[(-20.0, 50.0), (70.0, 101.3), (35.0, 46.0)],
            env_cond=np.array([
                [25, 101.3, 42.5],    # nominal
                [50, 101.3, 42.5],    # çok sıcak
                [-20, 101.3, 42.5],   # çok soğuk (uzun ölü zaman)
                [25, 70.0, 42.5],     # yüksek irtifa
                [50, 70.0, 35.0],     # sıcak + irtifa + kötü yakıt (min kazanç)
                [-20, 101.3, 46.0],   # soğuk + iyi yakıt
                [10, 85.0, 38.0],     # karışık
                [40, 90.0, 44.0],     # karışık 2
            ], dtype=float),
            lb=[0.1, 0.01, 0.0] + [-3] * 9, ub=[20.0, 15.0, 5.0] + [3] * 9,
            theta0=np.array([Kp_zn, Ki_zn, Kd_zn] + [0.0] * 9),
            spsa={'a': 0.5, 'c': 0.1, 'A': 10, 'rho': 0.602, 'gamma': 0.101},
            lam=0.5, n_iter=200,
        )
    if vaka == "isitici":
        Kh, tau1, tau2, Lh = 1.0, 5.0, 2.0, 1.0     # Lh: dağıtım/taşıma ölü zamanı
        T_out_ref, T_sp = 20.0, 60.0
        dt = 0.01; t = np.arange(0, 80 + dt, dt); sp = np.ones_like(t)

        def plant(Kp, Ki, Kd, env):
            T_out = min(float(env[0]), T_sp - 1)
            Ke = Kh * (T_sp - T_out_ref) / (T_sp - T_out)
            return simulate_sopdt(Kp, Ki, Kd, Ke, tau1, tau2, Lh, t, sp, dt)

        Kp_zn = 1.2 * tau1 / (Kh * tau2); Ki_zn = Kp_zn / (2 * tau2); Kd_zn = Kp_zn * 0.5 * tau2
        return dict(
            plant=plant, m=1,
            env_refs=np.array([T_out_ref]), env_ranges=np.array([55.0]),
            butce=[(-5.0, 50.0)],
            env_cond=np.array([[20], [-5], [5], [30], [40], [50]], dtype=float),
            lb=[0.1, 0.01, 0.0, -3, -3, -3], ub=[30.0, 10.0, 15.0, 3, 3, 3],
            theta0=np.array([Kp_zn, Ki_zn, Kd_zn, 0.0, 0.0, 0.0]),
            spsa={'a': 0.3, 'c': 0.08, 'A': 10, 'rho': 0.602, 'gamma': 0.101},
            lam=0.5, n_iter=200,
        )
    if vaka == "motor":
        return vaka_kur_dar("motor")   # bilinçli kontrast: değişmedi
    raise ValueError(vaka)


VAKA_ADLARI = ("dizel", "isitici", "motor")
