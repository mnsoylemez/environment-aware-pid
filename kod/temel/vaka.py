"""
vaka.py — üç vaka konfigürasyonu, run_sim_py.py'nin run_case_* sabitlerinin
AYNEN çıkarılmış hali (plant kapanışları, eğitim koşulları, sınırlar, SPSA).
Zarf bütçesi = makalenin beyan ettiği fiziksel aralıklar (Bölüm 4).
"""
from __future__ import annotations
import numpy as np

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import makale_sim as M

AGIRLIKLAR = [1.0, 10.0, 0.5, 0.01]


def vaka_kur(vaka: str) -> dict:
    if vaka == "dizel":
        Kproc, tau, L = 1.2, 0.8, 0.15
        T_ref, P_ref, Q_ref = 25, 101.3, 42.5
        dt = 0.01; t = np.arange(0, 10 + dt, dt); sp = np.ones_like(t)

        def plant(Kp, Ki, Kd, env):
            Ke = Kproc * (env[1] / P_ref) * ((T_ref + 273.15) / (env[0] + 273.15)) * (env[2] / Q_ref)
            te = tau * (1 + 0.1 * (env[0] - T_ref) / (T_ref + 273.15))
            return M.simulate_fopdt(Kp, Ki, Kd, Ke, te, L, t, sp, dt)

        Kp_zn = 1.2 * tau / (Kproc * L); Ki_zn = Kp_zn / (2 * L); Kd_zn = Kp_zn * 0.5 * L
        return dict(
            plant=plant, m=3,
            env_refs=np.array([T_ref, P_ref, Q_ref], float),
            env_ranges=np.array([40.0, 16.3, 6.0]),
            butce=[(5.0, 45.0), (85.0, 101.3), (38.0, 44.0)],   # makale Bölüm 4.1
            env_cond=np.array([[25, 101.3, 42.5], [45, 101.3, 42.5], [45, 85.0, 42.5],
                               [25, 101.3, 38.0], [5, 101.3, 44.0], [35, 95.0, 40.0]]),
            lb=[0.1, 0.01, 0.0] + [-3] * 9, ub=[20.0, 15.0, 5.0] + [3] * 9,
            theta0=np.array([Kp_zn, Ki_zn, Kd_zn] + [0.0] * 9),
            spsa={'a': 0.5, 'c': 0.1, 'A': 10, 'rho': 0.602, 'gamma': 0.101},
            lam=0.5, n_iter=200,
        )
    if vaka == "isitici":
        Kh, tau1, tau2, T_out_ref, T_sp = 1.0, 5.0, 2.0, 20, 70
        dt = 0.01; t = np.arange(0, 60 + dt, dt); sp = np.ones_like(t)

        def plant(Kp, Ki, Kd, env):
            T_out = min(float(env[0]), T_sp - 1)
            Ke = Kh * (T_sp - T_out_ref) / (T_sp - T_out)
            return M.simulate_second_order(Kp, Ki, Kd, Ke, tau1, tau2, t, sp, dt)

        Kp_zn = 1.2 * tau1 / (Kh * tau2); Ki_zn = Kp_zn / (2 * tau2); Kd_zn = Kp_zn * 0.5 * tau2
        return dict(
            plant=plant, m=1,
            env_refs=np.array([T_out_ref], float), env_ranges=np.array([45.0]),
            butce=[(-10.0, 35.0)],                                  # makale Bölüm 4.2
            env_cond=np.array([[20], [-10], [0], [35], [10]]),
            lb=[0.1, 0.01, 0.0, -3, -3, -3], ub=[30.0, 10.0, 15.0, 3, 3, 3],
            theta0=np.array([Kp_zn, Ki_zn, Kd_zn, 0.0, 0.0, 0.0]),
            spsa={'a': 0.3, 'c': 0.08, 'A': 10, 'rho': 0.602, 'gamma': 0.101},
            lam=0.5, n_iter=200,
        )
    if vaka == "motor":
        Km, wn, zeta, T_motor_ref, slip_ref = 50, 10, 0.3, 40, 0.02
        dt = 0.001; t = np.arange(0, 5 + dt, dt); sp = np.ones_like(t)

        def plant(Kp, Ki, Kd, env):
            Ke = Km * (1 - env[1]) / (1 - slip_ref)
            ze = zeta * (1 + 0.003 * (env[0] - T_motor_ref))
            return M.simulate_underdamped(Kp, Ki, Kd, Ke, wn, ze, t, sp, dt)

        Kp_zn = 0.6 * wn ** 2 / Km; Ki_zn = Kp_zn * wn * 0.5; Kd_zn = Kp_zn / (wn * 0.8)
        return dict(
            plant=plant, m=2,
            env_refs=np.array([T_motor_ref, slip_ref], float),
            env_ranges=np.array([60.0, 0.07]),
            butce=[(30.0, 90.0), (0.01, 0.08)],                     # makale Bölüm 4.3
            env_cond=np.array([[40, 0.02], [80, 0.02], [40, 0.06], [80, 0.06], [30, 0.01]]),
            lb=[0.01, 0.01, 0.0] + [-1.5] * 6, ub=[10.0, 50.0, 2.0] + [1.5] * 6,
            theta0=np.array([Kp_zn, Ki_zn, Kd_zn] + [0.0] * 6),
            spsa={'a': 0.3, 'c': 0.05, 'A': 10, 'rho': 0.602, 'gamma': 0.101},
            lam=0.7, n_iter=200,
        )
    raise ValueError(vaka)


VAKA_ADLARI = ("dizel", "isitici", "motor")
