"""cekirdek.py — EAAI-26-26655 revizyonu ortak benzetim çekirdeği.

Gönderilen makalenin kodu (kod/temel: makale_sim.py, vaka_genis.py,
deney_gereklilik.py) ile varsayılan ayarlarda aynı özyinelemeleri koşar; sinama_regresyon.py
iki kodu karşılaştırır. Tek kapalı çevrim değerlendirmesi ve PSO ile eğitilen sonuçlar
yuvarlama düzeyinde aynıdır. SPSA ile eğitilen sonuçlar aynı DEĞİLDİR (regülatörde maliyette
en çok %1,4, motorda 0,20): maliyetteki yerleşme süresi kazançlara göre süreksizdir ve SPSA
yolu yuvarlama farkını büyütür; başlangıç kazançlarına 1e-13 bağıl sapma aynı büyüklükte
fark üretir. Üzerine eklenenler:
  * geri beslemede ölçüm gürültüsü, tesis girişinde bozucu,
  * bölüm içinde değişen ortam (adım adım kazanç ve tesis parametresi),
  * kontrolcünün gördüğü ortam ölçümünde hata,
  * düzeltme yapıları: lin (Denk. 2-4), us (Denk. 14), tanh (Denk. 16), kare,
  * ağırlık, normalizasyon, lambda, kelepçe seçenekleri,
  * doğrusal olmayan CSTR tesisi (vakalar.py).
Zaman birimi: dizel/ısıtıcı/motor saniye, CSTR dakika.
"""
from __future__ import annotations
import numpy as np
from numba import njit

W0 = np.array([1.0, 10.0, 0.5, 0.01])
CEZA = 1e6
CEZA_ESIK = 1e4          # bileşik amaçta "ceza görmüş" sayma eşiği
# Güvenlik izleme kuralları (bir kapalı çevrim deneyi için)
IZLE = dict(y_acma=2.0,       # K1: |y| > 2.0 (ayar noktasının iki katı) -> açma
            sal_pencere=0.25,  # K2: ufkun son %25'inde
            sal_genlik=0.10,   #     tepeden tepeye genlik > 0.10 -> sönmeyen salınım
            doy_bas=0.10,      # K3: ufkun ilk %10'undan sonra
            doy_oran=0.50)     #     eyleyici sınırda geçen süre > %50 -> doygunluk


# ───────────────────────── tesis çekirdekleri ─────────────────────────────
# Kazanç ve tesis parametre dizileri 1 (sabit ortam) ya da N (değişen ortam) uzunlukta.
@njit(cache=True, inline="always")
def _g(a, k):
    return a[k] if a.shape[0] > 1 else a[0]


@njit(cache=True)
def k_bilesen(y, u, e, dt):
    """ISE, OS, ts (son %2 bant dışı an), CE, başarısızlık."""
    N = len(y)
    for k in range(N):
        if np.isnan(y[k]) or abs(y[k]) > 10.0:
            return CEZA, CEZA, (N - 1) * dt, CEZA, True
    ise = 0.0; ce = 0.0; ymax = y[0]; son = -1
    for k in range(N):
        ise += e[k]*e[k]; ce += u[k]*u[k]
        if y[k] > ymax:
            ymax = y[k]
        if not (abs(y[k] - 1.0) < 0.02):
            son = k
    return ise*dt, max(0.0, ymax - 1.0), son, ce*dt, False

@njit(cache=True)
def k_fopdt(Kp, Ki, Kd, K, tau, Ld, sp, dt, gur, boz, ilim, ulo, uhi):
    N = len(sp)
    y = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    ie = 0.0; pe = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        em = e[k] - gur[k]
        ie = min(max(ie + em*dt, -ilim), ilim)
        de = (em - pe) / dt
        u[k] = min(max(_g(Kp, k)*em + _g(Ki, k)*ie + _g(Kd, k)*de, ulo), uhi)
        j = k - round(_g(Ld, k) / dt)
        ua = boz[k]
        if j >= 0:
            ua += u[j]
        y[k] = y[k-1] + ((-y[k-1] + _g(K, k)*ua) / _g(tau, k)) * dt
        pe = em
    return y, u, e


@njit(cache=True)
def k_sopdt(Kp, Ki, Kd, K, tau1, tau2, Ld, sp, dt, gur, boz, ilim, ulo, uhi):
    N = len(sp)
    y = np.zeros(N); x1 = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    ie = 0.0; pe = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        em = e[k] - gur[k]
        ie = min(max(ie + em*dt, -ilim), ilim)
        de = (em - pe) / dt
        u[k] = min(max(_g(Kp, k)*em + _g(Ki, k)*ie + _g(Kd, k)*de, ulo), uhi)
        j = k - round(_g(Ld, k) / dt)
        ua = boz[k]
        if j >= 0:
            ua += u[j]
        x1[k] = x1[k-1] + ((-x1[k-1] + _g(K, k)*ua) / _g(tau1, k)) * dt
        y[k] = y[k-1] + ((-y[k-1] + x1[k]) / _g(tau2, k)) * dt
        pe = em
    return y, u, e


@njit(cache=True)
def k_ikinci(Kp, Ki, Kd, Km, wn, zeta, sp, dt, gur, boz, ilim, ulo, uhi):
    N = len(sp)
    y = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    ie = 0.0; pe = 0.0; yd = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        em = e[k] - gur[k]
        ie = min(max(ie + em*dt, -ilim), ilim)
        de = (em - pe) / dt
        u[k] = min(max(_g(Kp, k)*em + _g(Ki, k)*ie + _g(Kd, k)*de, ulo), uhi)
        ydd = _g(Km, k)*_g(wn, k)**2*(u[k] + boz[k]) - 2*_g(zeta, k)*_g(wn, k)*yd - _g(wn, k)**2*y[k-1]
        yd = yd + ydd*dt
        y[k] = y[k-1] + yd*dt
        pe = em
        if abs(y[k]) > 100.0:
            for j in range(k, N):
                y[j] = np.nan
            break
    return y, u, e


@njit(cache=True)
def k_izle(y, u, ulo, uhi, y_acma, sal_pencere, sal_genlik, doy_bas, doy_oran):
    """Güvenlik izleme kodu: 0 güvenli, 1 açma, 2 sönmeyen salınım, 3 doygunluk."""
    N = len(y)
    for k in range(N):
        if np.isnan(y[k]) or abs(y[k]) > y_acma:
            return 1
    k0 = int((1.0 - sal_pencere) * N)
    mn = y[k0]; mx = y[k0]
    for k in range(k0, N):
        if y[k] < mn:
            mn = y[k]
        if y[k] > mx:
            mx = y[k]
    if mx - mn > sal_genlik:
        return 2
    k1 = int(doy_bas * N); n = 0
    for k in range(k1, N):
        if u[k] <= ulo + 1e-9 or u[k] >= uhi - 1e-9:
            n += 1
    if n > doy_oran * (N - k1):
        return 3
    return 0


def izle_kod(c, y, u):
    z = IZLE
    return int(k_izle(y, u, c["sinir"][1], c["sinir"][2], z["y_acma"], z["sal_pencere"],
                      z["sal_genlik"], z["doy_bas"], z["doy_oran"]))


# ───────────────────────── düzeltme yapıları ──────────────────────────────
YAPILAR = ("lin", "us", "tanh", "kare")


def alfa_boyut(yapi: str, m: int) -> int:
    """Kazanç başına katsayı sayısı."""
    if yapi in ("lin", "us"):
        return m
    if yapi == "tanh":
        return m + m*(m-1)//2
    if yapi == "kare":
        return 2*m
    raise ValueError(yapi)


def carpan(a, denv, lnr, yapi, lo, hi):
    """a: tek kazancın katsayıları; denv, lnr: (..., m). Dönen: (...,) çarpan."""
    m = denv.shape[-1]
    if yapi == "lin":
        return np.clip(1 + denv @ a, lo, hi)
    if yapi == "us":                       # Denk. 14: prod (d/d_ref)^a
        return np.clip(np.exp(lnr @ a), lo, hi)
    if yapi == "tanh":                     # Denk. 16
        z = denv @ a[:m]
        n = m
        for i in range(m):
            for j in range(i+1, m):
                z = z + a[n]*denv[..., i]*denv[..., j]; n += 1
        return np.clip(1 + np.tanh(z), lo, hi)
    if yapi == "kare":
        return np.clip(1 + denv @ a[:m] + (denv**2) @ a[m:], lo, hi)
    raise ValueError(yapi)


def kazanclar(c, theta, env_olcum, yapi="lin", use_env=True, kelepce=(0.3, 2.5)):
    """Etkin kazançlar. env_olcum: (m,) ya da (N, m). Dönen skaler ya da (N,)."""
    Kp, Ki, Kd = theta[0], theta[1], theta[2]
    if use_env and c["m"] > 0:
        m = c["m"]; nb = alfa_boyut(yapi, m)
        denv = (env_olcum - c["env_refs"]) / (c["env_ranges"] + 1e-10)
        lnr = None
        if yapi == "us":
            lnr = np.log((env_olcum + c["mutlak"]) / (c["env_refs"] + c["mutlak"]))
        lo, hi = kelepce
        Kp = Kp * carpan(theta[3:3+nb], denv, lnr, yapi, lo, hi)
        Ki = Ki * carpan(theta[3+nb:3+2*nb], denv, lnr, yapi, lo, hi)
        Kd = Kd * carpan(theta[3+2*nb:3+3*nb], denv, lnr, yapi, lo, hi)
    return np.maximum(0.001, Kp), np.maximum(0.001, Ki), np.maximum(0.0, Kd)


# ───────────────────────── değerlendirme ──────────────────────────────────
def _d(x):
    return np.atleast_1d(np.asarray(x, dtype=np.float64))


def benzet(c, Kp, Ki, Kd, env, gur=None, boz=None, sp=None):
    """Kazanç (skaler ya da dizi) ve ortam (m,) ya da (N,m) ile kapalı çevrim."""
    sp = c["sp"] if sp is None else sp
    N = len(sp)
    gur = c["sifir"] if gur is None else gur
    boz = c["sifir"] if boz is None else boz
    if len(gur) != N:
        gur = np.zeros(N) if gur is c["sifir"] else gur
    if len(boz) != N:
        boz = np.zeros(N) if boz is c["sifir"] else boz
    p = c["param"](env)                        # tesis parametreleri (skaler/dizi)
    P = [_d(x) for x in p]
    return c["cekirdek"](_d(Kp), _d(Ki), _d(Kd), *P, sp, c["dt"], gur, boz,
                         *c["sinir"])


def bilesenler(c, y, u, e):
    """[ISE, OS, ts, CE] ve başarısızlık bayrağı (makale_sim ile aynı)."""
    ise, os_, son, ce, f = k_bilesen(y, u, e, c["dt"])
    if f:
        return np.array([CEZA, CEZA, (len(y) - 1) * c["dt"], CEZA]), True
    ts = c["t"][int(son)] if son >= 0 else 0.0
    return np.array([ise, os_, ts, ce]), False


def maliyet(b, basarisiz, w=W0, norm=None):
    if basarisiz:
        return CEZA
    v = np.array([b[0], b[1]**2, b[2], b[3]])
    if norm is not None:
        v = v / norm
    return float(w @ v)


def _sonuc(c, y, u, e, w, norm, izle):
    b, f = bilesenler(c, y, u, e)
    kod = 1 if f else izle_kod(c, y, u)
    J = maliyet(b, f, w, norm)
    if (c.get("izle", False) if izle is None else izle) and kod:
        J = CEZA
    return J, np.append(b, kod)


def degerlendir(c, theta, env, yapi="lin", use_env=True, w=W0, norm=None,
                kelepce=(0.3, 2.5), gur=None, boz=None, env_olcum=None, tam=False,
                izle=None):
    """Dönen: J ve b = [ISE, OS, ts, CE, izleme kodu]. izle=None -> c["izle"]
    (eğitimde protokolün ayarı); raporlamada izle=False verilir (ham maliyet)."""
    theta = np.asarray(theta, float); env = np.asarray(env, float)
    eo = env if env_olcum is None else np.asarray(env_olcum, float)
    Kp, Ki, Kd = kazanclar(c, theta, eo, yapi, use_env, kelepce)
    y, u, e = benzet(c, Kp, Ki, Kd, env, gur, boz)
    J, b = _sonuc(c, y, u, e, w, norm, izle)
    if tam:
        return J, b, y, u, e
    return J, b


def J_kosullar(c, theta, yapi="lin", use_env=True, kosullar=None, **kw):
    ks = c["env_cond"] if kosullar is None else kosullar
    return np.array([degerlendir(c, theta, e, yapi, use_env, **kw)[0] for e in ks])


def J_egitim(c, theta, yapi="lin", use_env=True, lam=None, kosullar=None, **kw):
    v = J_kosullar(c, theta, yapi, use_env, kosullar, **kw)
    v = np.where(np.isfinite(v), v, CEZA)
    lam = c["lam"] if lam is None else lam
    return float((1 - lam) * np.mean(v) + lam * np.max(v))


# ───────────────────────── eniyileyiciler ─────────────────────────────────
def spsa(f, theta0, lb, ub, sp_ayar, n_iter, rng, aktif=None, gunluk=None,
         kirp=10.0, koru=False, olcek_taban=0.125):
    """Projeksiyonlu SPSA. koru=False: gönderilen kodla aynı özyineleme
    (makale_sim.train_pid). koru=True (izlemeli protokol):
      * başlangıç noktası değerlendirilir ve ilk 'en iyi' olur (ebeveyn koruması);
      * theta+ ya da theta- güvensizse (amaç CEZA görmüşse) o yinelemede güncelleme
        yapılmaz, pertürbasyon ölçeği 0.5 ile çarpılır;
      * güncel aday güvensizse güncelleme geri alınır, adım ölçeği 0.5 ile çarpılır;
      * ölçekler olcek_taban'ın altına inmez.
    gunluk: ceza_pm, ceza_n (CEZA görmüş bileşik değerlendirme sayıları), hist,
    deger_n (toplam bileşik değerlendirme), a_olcek, c_olcek."""
    lb = np.array(lb, float); ub = np.array(ub, float)
    th = np.array(theta0, float)
    th_iyi = th.copy(); J_iyi = np.inf
    hist = np.zeros(n_iter)
    ceza_pm = 0; ceza_n = 0; n_deger = 0; a_ol = 1.0; c_ol = 1.0
    if koru:
        J_iyi = f(th); n_deger += 1
    for k in range(1, n_iter + 1):
        ak = a_ol * sp_ayar["a"] / (sp_ayar["A"] + k) ** sp_ayar["rho"]
        ck = c_ol * sp_ayar["c"] / k ** sp_ayar["gamma"]
        d = 2 * (rng.random(len(th)) > 0.5) - 1.0
        if aktif is not None:
            d[~aktif] = 0.0
        tp = np.clip(th + ck*d, lb, ub); tm = np.clip(th - ck*d, lb, ub)
        Jp = f(tp); Jm = f(tm); n_deger += 2
        gp = (Jp >= CEZA_ESIK) + (Jm >= CEZA_ESIK)
        ceza_pm += gp
        if koru and gp:
            c_ol = max(olcek_taban, 0.5 * c_ol)
            hist[k-1] = J_iyi
            continue
        g = np.clip((Jp - Jm) / (2*ck*d + 1e-10), -kirp, kirp)
        tn = np.clip(th - ak*g, lb, ub)
        Jn = f(tn); n_deger += 1
        gn = Jn >= CEZA_ESIK
        ceza_n += gn
        if koru and gn:
            a_ol = max(olcek_taban, 0.5 * a_ol)
            hist[k-1] = J_iyi
            continue
        if np.isfinite(Jn):
            th = tn
            if Jn < J_iyi:
                J_iyi = Jn; th_iyi = tn.copy()
        hist[k-1] = J_iyi
    if gunluk is not None:
        gunluk.update(ceza_pm=int(ceza_pm), ceza_n=int(ceza_n), hist=hist,
                      deger_n=n_deger, a_olcek=a_ol, c_olcek=c_ol)
    return th_iyi, float(J_iyi)


def pso(f, lb, ub, rng, tohumlar=(), n_parcacik=30, n_iter=100, gunluk=None):
    """deney_gereklilik.pso ile aynı (Clerc sabitleri, hız kelepçesi 0.2*aralık)."""
    lb = np.array(lb, float); ub = np.array(ub, float)
    n = len(lb); ar = ub - lb
    X = lb + rng.random((n_parcacik, n)) * ar
    for i, s in enumerate(tohumlar):
        X[i] = np.clip(np.array(s, float), lb, ub)
    V = (rng.random((n_parcacik, n)) - 0.5) * 0.2 * ar
    vmax = 0.2 * ar
    w, c1, c2 = 0.7298, 1.49618, 1.49618
    P = X.copy(); Pj = np.array([f(x) for x in X]); g = int(np.argmin(Pj))
    hist = [float(Pj[g])]
    ceza = int(np.sum(Pj >= CEZA_ESIK))
    for _ in range(n_iter - 1):
        r1 = rng.random((n_parcacik, n)); r2 = rng.random((n_parcacik, n))
        V = np.clip(w*V + c1*r1*(P - X) + c2*r2*(P[g] - X), -vmax, vmax)
        X = np.clip(X + V, lb, ub)
        J = np.array([f(x) for x in X])
        ceza += int(np.sum(J >= CEZA_ESIK))
        iyi = J < Pj
        P[iyi] = X[iyi]; Pj[iyi] = J[iyi]; g = int(np.argmin(Pj))
        hist.append(float(Pj[g]))
    if gunluk is not None:
        gunluk.update(ceza=ceza, hist=np.array(hist))
    return P[g].copy(), float(Pj[g])


# ───────────────────────── yöntem sarmalayıcıları ─────────────────────────
def tam_theta(c, taban3, yapi="lin", alfa=None):
    nb = 3 * alfa_boyut(yapi, c["m"])
    a = np.zeros(nb) if alfa is None else np.asarray(alfa, float)
    return np.concatenate([np.asarray(taban3, float), a])


def asama1_spsa(c, tohum, n_iter=1000, gunluk=None, **kw):
    """Yöntem (b): SPSA sabit kazanç, ZN başlangıcı."""
    th0 = tam_theta(c, c["theta0"][:3])
    aktif = np.zeros(len(th0), bool); aktif[:3] = True
    lb = np.concatenate([c["lb"][:3], np.zeros(len(th0)-3)])
    ub = np.concatenate([c["ub"][:3], np.zeros(len(th0)-3)])
    f = lambda th: J_egitim(c, th, "lin", False, **kw)
    th, _ = spsa(f, th0, lb, ub, c["spsa"], n_iter, np.random.default_rng(tohum),
                 aktif, gunluk, koru=c.get("koru", False))
    return th[:3]


def asama1_pso(c, tohum, n_iter=100, tohumlar=None, gunluk=None, **kw):
    """Yöntem (e): PSO sabit kazanç, ZN noktası sürüye tohumlanmış."""
    f = lambda x: J_egitim(c, tam_theta(c, x), "lin", False, **kw)
    ts = [c["theta0"][:3]] if tohumlar is None else tohumlar
    x, _ = pso(f, c["lb"][:3], c["ub"][:3], np.random.default_rng(tohum), ts,
               n_iter=n_iter, gunluk=gunluk)
    return x


def asama2_spsa(c, taban3, tohum, n_iter=1000, yapi="lin", alfa_sinir=None,
                sp_ayar=None, gunluk=None, **kw):
    """Aşama 2: taban donuk (lb=ub), yalnız düzeltme katsayıları SPSA ile."""
    th0 = tam_theta(c, taban3, yapi)
    na = len(th0) - 3
    s = c["alfa_sinir"] if alfa_sinir is None else alfa_sinir
    lb = np.concatenate([taban3, -s*np.ones(na)])
    ub = np.concatenate([taban3, s*np.ones(na)])
    f = lambda th: J_egitim(c, th, yapi, True, **kw)
    th, _ = spsa(f, th0, lb, ub, sp_ayar or c["spsa"], n_iter,
                 np.random.default_rng(tohum), None, gunluk, koru=c.get("koru", False))
    return th


def yeniden_ayar(c, env, tohum_theta, tohum=31_000, n_iter=100, **kw):
    """Yöntem (d): tek koşulda PSO; ZN ve verilen taban sürüye tohumlanır."""
    f = lambda x: degerlendir(c, tam_theta(c, x), env, "lin", False, **kw)[0]
    x, J = pso(f, c["lb"][:3], c["ub"][:3], np.random.default_rng(tohum),
               [c["theta0"][:3], tohum_theta], n_iter=n_iter)
    return x, J


# ───────────────────────── doğrusal olmayan tesis: CSTR ───────────────────
# Tersinmez ekzotermik A->B, soğutma ceketli sürekli karıştırmalı reaktör
# (Henson ve Seborg, Nonlinear Process Control, 1997, parametreleri).
# Eklenenler: ceket gecikmesi (birinci derece), ölçüm ölü zamanı.
# Zaman birimi dakika. Çıkış y = (T_olcum - T0)/DT, giriş Tc = Tc_ss + US*u.
CSTR_V, CSTR_RCP, CSTR_DH, CSTR_ER = 100.0, 239.0, 5.0e4, 8750.0
CSTR_K0, CSTR_UA = 7.2e10, 5.0e4
CSTR_T0, CSTR_DT, CSTR_US = 325.0, 5.0, 5.0
CSTR_TJ, CSTR_OLU = 0.25, 0.10


@njit(cache=True)
def cstr_denge(q, CAf, Tf, T):
    """T sıcaklığında denge: CA ve gereken soğutucu sıcaklığı."""
    k = CSTR_K0 * np.exp(-CSTR_ER / T)
    CA = (q / CSTR_V) * CAf / (q / CSTR_V + k)
    Tc = T - ((q / CSTR_V) * (Tf - T) + (CSTR_DH / CSTR_RCP) * k * CA) / (CSTR_UA / (CSTR_V * CSTR_RCP))
    return CA, Tc


@njit(cache=True)
def _cstr_f(CA, T, Tj, Tc, q, CAf, Tf):
    k = CSTR_K0 * np.exp(-CSTR_ER / T)
    dCA = (q / CSTR_V) * (CAf - CA) - k * CA
    dT = (q / CSTR_V) * (Tf - T) + (CSTR_DH / CSTR_RCP) * k * CA + (CSTR_UA / (CSTR_V * CSTR_RCP)) * (Tj - T)
    dTj = (Tc - Tj) / CSTR_TJ
    return dCA, dT, dTj


@njit(cache=True)
def k_cstr(Kp, Ki, Kd, q, CAf, Tf, sp, dt, gur, boz, ilim, ulo, uhi):
    N = len(sp)
    y = np.zeros(N); u = np.zeros(N); e = np.zeros(N); Tg = np.zeros(N)
    CA, Tc0 = cstr_denge(q[0], CAf[0], Tf[0], CSTR_T0)
    T = CSTR_T0; Tj = Tc0
    Tg[0] = T
    gec = round(CSTR_OLU / dt)
    ie = 0.0; pe = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        em = e[k] - gur[k]
        ie = min(max(ie + em*dt, -ilim), ilim)
        de = (em - pe) / dt
        u[k] = min(max(_g(Kp, k)*em + _g(Ki, k)*ie + _g(Kd, k)*de, ulo), uhi)
        Tc = Tc0 + CSTR_US * (u[k] + boz[k])
        qk = _g(q, k); ck = _g(CAf, k); fk = _g(Tf, k)
        a1, b1, c1 = _cstr_f(CA, T, Tj, Tc, qk, ck, fk)
        a2, b2, c2 = _cstr_f(CA + 0.5*dt*a1, T + 0.5*dt*b1, Tj + 0.5*dt*c1, Tc, qk, ck, fk)
        a3, b3, c3 = _cstr_f(CA + 0.5*dt*a2, T + 0.5*dt*b2, Tj + 0.5*dt*c2, Tc, qk, ck, fk)
        a4, b4, c4 = _cstr_f(CA + dt*a3, T + dt*b3, Tj + dt*c3, Tc, qk, ck, fk)
        CA += dt*(a1 + 2*a2 + 2*a3 + a4)/6
        T += dt*(b1 + 2*b2 + 2*b3 + b4)/6
        Tj += dt*(c1 + 2*c2 + 2*c3 + c4)/6
        Tg[k] = T
        j = k - gec
        Tm = Tg[j] if j >= 0 else CSTR_T0
        y[k] = (Tm - CSTR_T0) / CSTR_DT
        pe = em
        if not (abs(y[k]) < 100.0):
            for jj in range(k, N):
                y[jj] = np.nan
            break
    return y, u, e


# ───────────────────────── kazanç çizelgeli taban çizgisi ─────────────────
class Cizelge:
    """Enterpolasyonlu klasik kazanç çizelgesi. noktalar: (n, m) ortam,
    kazanc: (n, 3). tur: 'dogrusal' (m=1, parça parça doğrusal),
    'idw' (dağınık noktalar, ters uzaklık ağırlığı, üs 2, normalize uzayda),
    'izgara' (düzgün ızgara, çok doğrusal)."""

    def __init__(self, c, noktalar, kazanc, tur, eksenler=None):
        self.c = c; self.tur = tur
        self.P = np.asarray(noktalar, float); self.K = np.asarray(kazanc, float)
        if tur == "dogrusal":
            s = np.argsort(self.P[:, 0]); self.P = self.P[s]; self.K = self.K[s]
        if tur == "izgara":
            from scipy.interpolate import RegularGridInterpolator
            self.eks = eksenler
            sek = tuple(len(a) for a in eksenler)
            self.f = [RegularGridInterpolator(eksenler, self.K[:, i].reshape(sek))
                      for i in range(3)]

    def __call__(self, env):
        env = np.asarray(env, float)
        tek = env.ndim == 1
        E = np.atleast_2d(env)
        if self.tur == "dogrusal":
            G = np.stack([np.interp(E[:, 0], self.P[:, 0], self.K[:, i]) for i in range(3)], 1)
        elif self.tur == "idw":
            D = (E[:, None, :] - self.P[None, :, :]) / self.c["env_ranges"]
            d2 = np.sum(D**2, -1)
            W = 1.0 / np.maximum(d2, 1e-18)
            G = (W @ self.K) / W.sum(1, keepdims=True)
        else:
            Ec = np.stack([np.clip(E[:, j], self.eks[j][0], self.eks[j][-1])
                           for j in range(E.shape[1])], 1)
            G = np.stack([f(Ec) for f in self.f], 1)
        return G[0] if tek else G


def degerlendir_k(c, K3, env, w=W0, norm=None, gur=None, boz=None, tam=False, izle=None):
    """Kazançları doğrudan verilen (ör. çizelgeden) kapalı çevrim. K3: (3,) ya da (N,3)."""
    K3 = np.asarray(K3, float); env = np.asarray(env, float)
    y, u, e = benzet(c, np.maximum(0.001, K3[..., 0]), np.maximum(0.001, K3[..., 1]),
                     np.maximum(0.0, K3[..., 2]), env, gur, boz)
    J, b = _sonuc(c, y, u, e, w, norm, izle)
    if tam:
        return J, b, y, u, e
    return J, b


def sobol_zarf(c, n, tohum=12345):
    from scipy.stats import qmc
    U = qmc.Sobol(d=c["m"], scramble=True, seed=tohum).random(n)
    lo = np.array([b[0] for b in c["butce"]]); hi = np.array([b[1] for b in c["butce"]])
    return lo + U * (hi - lo)


def guvenli_baslangic(c, taban3):
    """İzlemeli protokolün başlangıç kuralı: kazançlar, tüm eğitim koşullarında
    izleme güvenli diyene dek yarıya indirilir (1, 1/2, 1/4, ...).
    Dönen: (kazançlar, ölçek, kullanılan kapalı çevrim deneyi sayısı)."""
    k = 1.0; n = 0
    for _ in range(12):
        th = tam_theta(c, np.clip(k * np.asarray(taban3, float), c["lb"], c["ub"]))
        kod = [degerlendir(c, th, e, use_env=False, izle=False)[1][4] for e in c["env_cond"]]
        n += len(kod)
        if not any(kod):
            return th[:3], k, n
        k *= 0.5
    raise RuntimeError("guvenli baslangic bulunamadi")
