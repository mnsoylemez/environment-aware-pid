"""deney_kararlilik.py — E7: kararlılık denetiminin açık hali.

Makaledeki "Routh-Hurwitz ile kesin denetim" iddiası ölü zamanlı tesislerde
geçerli değildir (karakteristik denklem aşkın). Burada üç ayrı şey ayrılır:
 (1) AYRIK KESİN SINAMA: benzetilen çevrim (ileri Euler, tam sayı örnek gecikmesi,
     doygunluk ve integral kelepçesi etkin değilken) sonlu boyutlu doğrusal ayrık
     sistemdir; kararlılık = durum geçiş matrisinin spektral yarıçapı < 1.
     Bu, benzetim modeli için kesindir (küçük işaret).
 (2) SÜREKLİ ZAMAN PAYLARI: L(jw) = C(jw) G(jw) frekans taramasıyla kazanç payı,
     faz payı, gecikme payı; süzgeçsiz türevli PID + ölü zaman nötr tip sistemdir,
     gerek koşul |L(j inf)| < 1 (FOPDT için Kd K / tau < 1).
 (3) SONLU SÜRELİ CEVAP İZLEME: eğitimde fiilen kullanılan ölçüt (|y| > 10 -> ceza).
Sorular: (a) son kontrolcüler eğitim koşullarında ve zarfta (Sobol-1024) (1)'e göre
kararlı mı, payları ne; (b) rastgele kazançlarda (3), (1) ile ne kadar örtüşüyor.
CSTR doğrusal değildir: yalnız (3) uygulanır, burada yer almaz.
Çıktı: sonuc/E7_kararlilik_{vaka}.json
"""
import json, sys, time, pathlib
import numpy as np
import cekirdek as C, vakalar as V

SONUC = pathlib.Path(__file__).resolve().parent.parent / "sonuc"


def gecis_matrisi(c, K3, env):
    """Doygunluksuz, ayar noktası sıfır homojen çevrimin A matrisi."""
    Kp, Ki, Kd = K3; dt = c["dt"]; p = [float(x) for x in c["param"](np.asarray(env, float))]
    ad = c["ad"]
    if ad == "motor":
        Km, wn, ze = p; n = 4          # y, yd, ie, pe

        def adim(x):
            y, yd, ie, pe = x
            e = -y; ie2 = ie + e*dt; u = Kp*e + Ki*ie2 + Kd*(e - pe)/dt
            yd2 = yd + (Km*wn**2*u - 2*ze*wn*yd - wn**2*y)*dt
            return np.array([y + yd2*dt, yd2, ie2, e])
    else:
        if ad == "dizel":
            K, tau, L = p; nx = 1
        else:
            K, t1, t2, L = p; nx = 2
        d = int(round(L / dt)); n = nx + 2 + d

        def adim(x):
            y = x[nx-1]; ie, pe = x[nx], x[nx+1]; hat = x[nx+2:]
            e = -y; ie2 = ie + e*dt; u = Kp*e + Ki*ie2 + Kd*(e - pe)/dt
            ua = hat[-1] if d > 0 else u
            if ad == "dizel":
                yeni = [y + (-y + K*ua)/tau*dt]
            else:
                x1 = x[0] + (-x[0] + K*ua)/t1*dt
                yeni = [x1, y + (-y + x1)/t2*dt]
            return np.concatenate([yeni, [ie2, e], [u] if d > 0 else [], hat[:-1]])
    A = np.zeros((n, n))
    for i in range(n):
        x = np.zeros(n); x[i] = 1.0
        A[:, i] = adim(x)
    return A


def spektral(c, K3, env):
    return float(np.max(np.abs(np.linalg.eigvals(gecis_matrisi(c, K3, env)))))


W = np.logspace(-3, 3.5, 40000)


def paylar(c, K3, env):
    Kp, Ki, Kd = K3; p = [float(x) for x in c["param"](np.asarray(env, float))]
    s = 1j * W
    if c["ad"] == "dizel":
        K, tau, L = p; G = K*np.exp(-L*s)/(tau*s + 1); sonsuz = Kd*K/tau
    elif c["ad"] == "isitici":
        K, t1, t2, L = p; G = K*np.exp(-L*s)/((t1*s + 1)*(t2*s + 1)); sonsuz = 0.0
    else:
        Km, wn, ze = p; G = Km*wn**2/(s**2 + 2*ze*wn*s + wn**2); sonsuz = 0.0
    Lw = (Kp + Ki/s + Kd*s) * G
    mag = np.abs(Lw); faz = np.unwrap(np.angle(Lw))
    gc = np.where(np.diff(np.sign(mag - 1)) != 0)[0]
    pm = float(np.min(180 + np.degrees(faz[gc]))) if len(gc) else None
    dm = float(np.min((np.pi + faz[gc]) / W[gc])) if len(gc) else None
    k = np.round((faz + np.pi) / (2*np.pi))
    pc = np.where(np.diff(np.sign(np.sin(faz))) != 0)[0]
    pc = [i for i in pc if np.cos(faz[i]) < 0]
    gm = float(np.min(1 / mag[pc])) if len(pc) else None
    return dict(pm_derece=pm, gm=gm, gecikme_payi=dm, L_sonsuz=float(sonsuz))


def kos(vaka, protokol="izlemeli"):
    c = V.kur(vaka, protokol); tag = V.ETIKET[protokol]; t0 = time.time()
    e1 = json.load(open(SONUC / f"E1{tag}_ana_{vaka}.json"))
    Z = C.sobol_zarf(c, 1024, tohum=7)
    out = dict(vaka=vaka, protokol=protokol, kontrolcu={})
    for ad, ue in (("pso_b", False), ("pso_c", True), ("spsa_b", False), ("spsa_c", True)):
        rows = []
        for r in e1["satirlar"]:
            th = np.array(r[ad]["theta"])
            rk = [spektral(c, C.kazanclar(c, th, e, "lin", ue), e) for e in c["env_cond"]]
            rz = np.array([spektral(c, C.kazanclar(c, th, e, "lin", ue), e) for e in Z])
            py = [paylar(c, C.kazanclar(c, th, e, "lin", ue), e) for e in c["env_cond"]]
            rows.append(dict(tohum=r["tohum"], rho_egitim=rk, rho_zarf_enb=float(rz.max()),
                             zarf_kararsiz_n=int(np.sum(rz >= 1.0)), paylar_egitim=py))
        out["kontrolcu"][ad] = rows
        pm = [p["pm_derece"] for r in rows for p in r["paylar_egitim"] if p["pm_derece"] is not None]
        print(f"{vaka} {ad}: rho egitim enb={max(max(r['rho_egitim']) for r in rows):.5f} "
              f"zarf enb={max(r['rho_zarf_enb'] for r in rows):.5f} kararsiz={sum(r['zarf_kararsiz_n'] for r in rows)} "
              f"PM min={min(pm) if pm else None}", flush=True)
    # (b) rastgele kazançlarda sonlu süreli izleme ile ayrık kesin sınama
    rng = np.random.default_rng(11)
    n = 4000; tablo = np.zeros((2, 2), int); tablo2 = np.zeros((2, 2), int)
    for _ in range(n):
        x = c["lb"] + rng.random(3) * (c["ub"] - c["lb"])
        e = c["env_cond"][rng.integers(len(c["env_cond"]))]
        K3 = (max(0.001, x[0]), max(0.001, x[1]), max(0.0, x[2]))
        kararli = spektral(c, K3, e) < 1.0
        J, b, y, u, er = C.degerlendir(c, C.tam_theta(c, x), e, use_env=False, tam=True, izle=False)
        tablo[int(kararli), int(J < C.CEZA)] += 1          # gönderilen ölçüt: |y| > 10
        tablo2[int(kararli), int(b[4] == 0)] += 1          # izleme kuralları K1-K3
    out["izleme_karsilastirma"] = dict(n=n, aciklama="satir: ayrik sinama (0 kararsiz, 1 kararli); sutun: izleme (0 ceza, 1 gecti)",
                                        tablo=tablo.tolist(), tablo_izleme_kurallari=tablo2.tolist())
    print(vaka, "izleme tablosu [kararsiz/ceza, kararsiz/gecti; kararli/ceza, kararli/gecti]", tablo.tolist(), "K1-K3:", tablo2.tolist(), time.time() - t0)
    json.dump(out, open(SONUC / f"E7{tag}_kararlilik_{vaka}.json", "w"), indent=1)


if __name__ == "__main__":
    kos(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "izlemeli")
