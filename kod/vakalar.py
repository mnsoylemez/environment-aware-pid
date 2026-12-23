"""vakalar.py — vaka tanımları (kod/temel/vaka_genis.py ile aynı sabitler).
Her vaka: tesis parametre işlevi param(env), env (m,) ya da (N, m) olabilir.
"""
from __future__ import annotations
import numpy as np
import cekirdek as C


def _zaman(T, dt):
    t = np.arange(0, T + dt, dt)
    return dict(dt=dt, t=t, sp=np.ones_like(t), sifir=np.zeros_like(t))


def dizel():
    Kproc, tau, L = 1.2, 0.8, 0.15
    T_ref, P_ref, Q_ref = 25.0, 101.3, 42.5

    def param(env):
        T, P, Q = env[..., 0], env[..., 1], env[..., 2]
        Ke = Kproc * (P / P_ref) * ((T_ref + 273.15) / (T + 273.15)) * (Q / Q_ref)
        te = tau * (1 + 0.1 * (T - T_ref) / (T_ref + 273.15))
        Le = np.maximum(0.05, L * (1 + 0.015 * (T_ref - T)))
        return Ke, te, Le

    Kp = 1.2 * tau / (Kproc * L)
    c = dict(ad="dizel", m=3, param=param, cekirdek=C.k_fopdt, sinir=(10.0, -1.0, 2.0),
             env_refs=np.array([T_ref, P_ref, Q_ref]), env_ranges=np.array([70.0, 31.3, 11.0]),
             mutlak=np.array([273.15, 0.0, 0.0]),
             butce=[(-20.0, 50.0), (70.0, 101.3), (35.0, 46.0)],
             env_cond=np.array([[25, 101.3, 42.5], [50, 101.3, 42.5], [-20, 101.3, 42.5],
                                [25, 70.0, 42.5], [50, 70.0, 35.0], [-20, 101.3, 46.0],
                                [10, 85.0, 38.0], [40, 90.0, 44.0]], float),
             lb=np.array([0.1, 0.01, 0.0]), ub=np.array([20.0, 15.0, 5.0]), alfa_sinir=3.0,
             theta0=np.array([Kp, Kp / (2 * L), Kp * 0.5 * L]),
             spsa={'a': 0.5, 'c': 0.1, 'A': 10, 'rho': 0.602, 'gamma': 0.101}, lam=0.5)
    c.update(_zaman(12, 0.01))
    return c


def isitici():
    Kh, tau1, tau2, Lh = 1.0, 5.0, 2.0, 1.0
    T_ref, T_sp = 20.0, 60.0

    def param(env):
        To = np.minimum(env[..., 0], T_sp - 1)
        return Kh * (T_sp - T_ref) / (T_sp - To), tau1, tau2, Lh

    Kp = 1.2 * tau1 / (Kh * tau2)
    c = dict(ad="isitici", m=1, param=param, cekirdek=C.k_sopdt, sinir=(20.0, -1.0, 2.0),
             env_refs=np.array([T_ref]), env_ranges=np.array([55.0]),
             mutlak=np.array([273.15]), butce=[(-5.0, 50.0)],
             env_cond=np.array([[20], [-5], [5], [30], [40], [50]], float),
             lb=np.array([0.1, 0.01, 0.0]), ub=np.array([30.0, 10.0, 15.0]), alfa_sinir=3.0,
             theta0=np.array([Kp, Kp / (2 * tau2), Kp * 0.5 * tau2]),
             spsa={'a': 0.3, 'c': 0.08, 'A': 10, 'rho': 0.602, 'gamma': 0.101}, lam=0.5)
    c.update(_zaman(80, 0.01))
    return c


def motor():
    Km, wn, zeta, T_ref, s_ref = 50.0, 10.0, 0.3, 40.0, 0.02

    def param(env):
        T, s = env[..., 0], env[..., 1]
        return Km * (1 - s) / (1 - s_ref), wn, zeta * (1 + 0.003 * (T - T_ref))

    Kp = 0.6 * wn ** 2 / Km
    c = dict(ad="motor", m=2, param=param, cekirdek=C.k_ikinci, sinir=(5.0, -2.0, 2.0),
             env_refs=np.array([T_ref, s_ref]), env_ranges=np.array([60.0, 0.07]),
             mutlak=np.array([273.15, 0.0]), butce=[(30.0, 90.0), (0.01, 0.08)],
             env_cond=np.array([[40, 0.02], [80, 0.02], [40, 0.06], [80, 0.06], [30, 0.01]], float),
             lb=np.array([0.01, 0.01, 0.0]), ub=np.array([10.0, 50.0, 2.0]), alfa_sinir=1.5,
             theta0=np.array([Kp, Kp * wn * 0.5, Kp / (wn * 0.8)]),
             spsa={'a': 0.3, 'c': 0.05, 'A': 10, 'rho': 0.602, 'gamma': 0.101}, lam=0.7)
    c.update(_zaman(5, 0.001))
    return c


KUR = dict(dizel=dizel, isitici=isitici, motor=motor)
UC_VAKA = ("dizel", "isitici", "motor")


def cstr():
    """Doğrusal olmayan ekzotermik CSTR (cekirdek.k_cstr). Ortam: besleme debisi
    q [L/dk], besleme derişimi CAf [mol/L], besleme sıcaklığı Tf [K].
    Görev: reaktör sıcaklığı 325 K -> 330 K (tutuşma dönüm noktasına doğru).
    Başlangıç kazançları: nominalde açık çevrim adım deneyi + ZN (reaksiyon eğrisi)."""
    c = dict(ad="cstr", m=3, param=lambda env: (env[..., 0], env[..., 1], env[..., 2]),
             cekirdek=C.k_cstr, sinir=(20.0, -2.0, 2.0),
             env_refs=np.array([100.0, 1.0, 350.0]), env_ranges=np.array([40.0, 0.2, 20.0]),
             mutlak=np.zeros(3), butce=[(80.0, 120.0), (0.9, 1.1), (340.0, 360.0)],
             env_cond=np.array([[100, 1.0, 350], [80, 1.0, 350], [120, 1.0, 350],
                                [100, 0.9, 350], [100, 1.1, 350], [80, 1.1, 360],
                                [120, 0.9, 340], [90, 1.05, 345]], float),
             lb=np.array([0.05, 0.01, 0.0]), ub=np.array([40.0, 60.0, 5.0]), alfa_sinir=3.0,
             spsa={'a': 0.5, 'c': 0.1, 'A': 10, 'rho': 0.602, 'gamma': 0.101}, lam=0.5)
    c.update(_zaman(15, 0.01))
    y, _, _ = C.benzet(c, 0.0, 0.0, 0.0, c["env_refs"], boz=0.2 * np.ones_like(c["t"]))
    K = y[-1] / 0.2
    t28 = c["t"][np.argmax(y > 0.283 * y[-1])]; t63 = c["t"][np.argmax(y > 0.632 * y[-1])]
    tau = 1.5 * (t63 - t28); L = t63 - tau
    Kp = 1.2 * tau / (K * L)
    c["theta0"] = np.array([Kp, Kp / (2 * L), Kp * 0.5 * L])
    c["acik_cevrim"] = dict(K=float(K), tau=float(tau), L=float(L))
    return c


KUR["cstr"] = cstr
TUM_VAKA = ("dizel", "isitici", "motor", "cstr")


def kur(vaka, protokol="gonderilen"):
    """protokol:
      'gonderilen'  makaleyle gönderilen kodun davranışı (yalnız |y|>10 cezası,
                    ZN başlangıcı, geri alma yok, ebeveyn koruması yok)
      'izlemeli'    güvenlik izleme kuralları (cekirdek.IZLE) eğitimde etkin:
                    güvensiz deney CEZA alır; SPSA korumalı (geri alma, ölçek
                    yarılama, ebeveyn koruması); başlangıç = izlemeden geçene
                    dek yarılanmış ZN kazançları."""
    c = KUR[vaka]()
    c["protokol"] = protokol
    c["zn"] = c["theta0"].copy()
    if protokol == "izlemeli":
        c["izle"] = True; c["koru"] = True
        g, k, n = C.guvenli_baslangic(c, c["zn"])
        c["theta0"] = g; c["baslangic_olcek"] = k; c["baslangic_deney"] = n
    elif protokol != "gonderilen":
        raise ValueError(protokol)
    return c


ETIKET = dict(gonderilen="", izlemeli="i")
