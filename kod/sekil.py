"""sekil.py — revize makalenin şekilleri (tümü on tohum üzerinden).
Girdi: sonuc/E1{tag}_ana_*.json, OZET_*.json, E4/E5 dosyaları.  Çıktı: sekil/*.png (300 dpi)
Kullanım: python sekil.py [tag]     (tag: "i" izlemeli [varsayılan], "" gönderilen)
Renk: varlığa bağlı sabit eşleme (sabit kazanç = mavi, düzeltmeli = turuncu,
çizelge = yeşil-mavi, yeniden ayar = koyu gri).
"""
import json, sys, pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import cekirdek as C, vakalar as V

KOK = pathlib.Path(__file__).resolve().parent.parent
SONUC = KOK / "sonuc"; SEKIL = KOK / "sekil"; SEKIL.mkdir(exist_ok=True)
MAVI, TURUNCU, AQUA, SARI, MOR, GRI = "#257de0", "#f47230", "#00b894", "#f2a600", "#6a4ce2", "#444444"
AD = dict(dizel="Governor", isitici="Heater", motor="Motor", cstr="Reactor")
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6,
                     "axes.edgecolor": "#888888", "lines.linewidth": 1.6, "legend.frameon": False,
                     "savefig.dpi": 300, "figure.dpi": 100, "font.family": "DejaVu Sans"})


def e1(v, tag):
    return json.load(open(SONUC / f"E1{tag}_ana_{v}.json"))


def kaydet(fig, ad):
    fig.tight_layout(); fig.savefig(SEKIL / f"{ad}.png"); plt.close(fig); print("->", ad)


def kosul_etiket(c, e):
    return ", ".join(f"{x:g}" for x in e)


def sekil_yakinsama(tag, vakalar):
    """Şekil: en iyi J_train'in bileşik değerlendirme sayısına göre seyri (medyan ve tohum aralığı)."""
    fig, axs = plt.subplots(1, len(vakalar), figsize=(max(6.5, 1.9 * len(vakalar) + 0.4), 2.6))
    for ax, v in zip(np.atleast_1d(axs), vakalar):
        d = e1(v, tag); S = d["satirlar"]
        for k, renk, et, x0 in (("spsa_b", MOR, "SPSA, gains (stage 1)", 0), ("pso_b", MAVI, "PSO, gains (stage 1)", 0),
                                ("pso_c", TURUNCU, "correction on PSO parent (stage 2)", 3000)):
            H = np.array([np.minimum.accumulate(np.minimum(r[k]["hist"], 1e3)) for r in S])
            x = x0 + np.linspace(3000 / H.shape[1], 3000, H.shape[1])
            ax.fill_between(x, H.min(0), H.max(0), color=renk, alpha=0.18, lw=0)
            ax.plot(x, np.median(H, 0), color=renk, label=et)
        ax.set_yscale("log"); ax.set_title(AD[v]); ax.set_xlabel("composite evaluations")
    np.atleast_1d(axs)[0].set_ylabel(r"best $J_{\mathrm{train}}$ so far")
    h, l = np.atleast_1d(axs)[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02))
    fig.tight_layout(rect=(0, 0.08, 1, 1)); fig.savefig(SEKIL / f"fig_convergence{tag}.png"); plt.close(fig)
    print("-> fig_convergence")


def sekil_adim(tag, v):
    """Şekil: eğitim koşullarında adım cevapları; on tohumun medyanı ve aralığı."""
    c = V.kur(v, "izlemeli" if tag == "i" else "gonderilen"); d = e1(v, tag); S = d["satirlar"]
    K = np.array(d["env_cond"]); n = len(K); nc = min(4, n); nr = int(np.ceil(n / nc))
    fig, axs = plt.subplots(nr, nc, figsize=(1.75 * nc + 0.3, 1.45 * nr + 0.5), sharex=True, sharey=True)
    axs = np.atleast_1d(axs).ravel(); t = c["t"]
    birim = "min" if v == "cstr" else "s"
    for i, e in enumerate(K):
        ax = axs[i]
        for k, ue, renk, et in (("pso_b", False, MAVI, "fixed gains (PSO)"), ("pso_c", True, TURUNCU, "with correction (staged)")):
            Y = np.array([C.degerlendir(c, np.array(r[k]["theta"]), e, use_env=ue, tam=True, izle=False)[2] for r in S])
            ax.fill_between(t, Y.min(0), Y.max(0), color=renk, alpha=0.2, lw=0)
            ax.plot(t, np.median(Y, 0), color=renk, label=et, lw=1.3)
        yr = C.degerlendir_k(c, np.array(d["retune"]["kazanc"][i]), e, tam=True, izle=False)[2]
        ax.plot(t, yr, color=GRI, lw=1.0, ls="--", label="re-tuned at this condition")
        ax.axhline(1, color="#aaaaaa", lw=0.5)
        ax.set_title(kosul_etiket(c, e), fontsize=7)
        ax.set_ylim(-0.1, 1.6)
        if v == "cstr":
            ax.set_xlim(0, 5); ax.set_ylim(0.8, 1.15)
    for ax in axs[n:]:
        ax.axis("off")
    for ax in axs[(nr - 1) * nc:]:
        ax.set_xlabel(f"time ({birim})")
    axs[0].set_ylabel("output (step = 1)")
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.06, 1, 1)); fig.savefig(SEKIL / f"fig_step_{v}{tag}.png"); plt.close(fig)
    print("-> fig_step", v)


def sekil_esli(tag, vakalar):
    """Şekil: tohum bazında ebeveyn -> düzeltmeli; eğitim koşulları ve ayrılmış zarf kümesi."""
    fig, axs = plt.subplots(2, len(vakalar), figsize=(1.75 * len(vakalar) + 0.5, 4.0))
    for j, v in enumerate(vakalar):
        d = e1(v, tag); S = d["satirlar"]
        for i, (f, et) in enumerate((("Jk", "training conditions"), ("Jz", "held-out envelope"))):
            ax = axs[i, j]
            b = np.array([np.mean(r["pso_b"][f]) for r in S]); cc = np.array([np.mean(r["pso_c"][f]) for r in S])
            for x, y in zip(b, cc):
                ax.plot([0, 1], [x, y], color=TURUNCU if y < x else GRI, lw=1.0, marker="o", ms=3,
                        markerfacecolor="white", markeredgewidth=0.9)
            ref = np.mean(d["retune"]["Jk"]) if f == "Jk" else np.mean(d["retune_z"]["Jz64"])
            ax.axhline(ref, color=GRI, ls="--", lw=0.9)
            ax.text(1.02, ref, "re-tuned", va="center", fontsize=6, color=GRI, transform=ax.get_yaxis_transform())
            ax.set_xticks([0, 1]); ax.set_xticklabels(["fixed\nparent", "with\ncorrection"]); ax.set_xlim(-0.25, 1.25)
            if b.max() / max(min(cc.min(), ref), 1e-9) > 4:
                ax.set_yscale("log")
            elif (max(b.max(), cc.max()) - min(cc.min(), ref)) < 0.05 * b.mean():
                ax.set_ylim(0.9 * b.mean(), 1.1 * b.mean())     # fark ihmal edilebilir: ekseni büyütme
            if i == 0:
                ax.set_title(AD[v])
            if j == 0:
                ax.set_ylabel(f"mean cost, {et}")
    kaydet(fig, f"fig_paired{tag}")


def sekil_acik(tag, vakalar):
    """Şekil: sabit kazanç ile koşul başına ayar arasındaki açığın kapanan kesri (ayrılmış 64 nokta)."""
    fig, ax = plt.subplots(figsize=(6.0, 2.9))
    w = 0.25
    for j, v in enumerate(vakalar):
        d = e1(v, tag); S = d["satirlar"]
        z = lambda k: np.array([np.mean(r[k]["Jz"][:64]) for r in S])
        r = np.mean(d["retune_z"]["Jz64"]); b = z("pso_b")
        kap = lambda x: 100 * (np.mean(b) - x) / (np.mean(b) - r)      # metindeki tanım: ortalama maliyetlerden
        kc = 100 * (b - z("pso_c")) / (b - r)
        ax.bar(j - w, kap(np.mean(z("pso_c"))), w * 0.92, color=TURUNCU, label="correction, staged (dots: seeds)" if j == 0 else None)
        ax.plot(np.full(len(kc), j - w), np.clip(kc, -60, 130), "o", ms=2.5, color="#191919", alpha=0.6)
        ax.bar(j, kap(np.mean(d["gs_egitim"]["Jz"][:64])), w * 0.92, color=AQUA, label="schedule from the training points" if j == 0 else None)
        ax.bar(j + w, kap(np.mean(d["gs_izgara"]["Jz"][:64])), w * 0.92, color=SARI, label="schedule from a three-level grid" if j == 0 else None)
    ax.axhline(0, color="#666666", lw=0.8); ax.axhline(100, color=GRI, ls="--", lw=0.8)
    ax.text(len(vakalar) - 0.45, 101, "per-condition re-tuning", fontsize=6, color=GRI, va="bottom", ha="right")
    ax.set_xticks(range(len(vakalar))); ax.set_xticklabels([AD[v] for v in vakalar])
    ax.set_ylabel("gap closed on held-out conditions (%)"); ax.set_ylim(-65, 135)
    fig.legend(loc="lower center", fontsize=6.5, ncol=3, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(SEKIL / f"fig_gap{tag}.png"); plt.close(fig)


def sekil_oran(tag, vakalar):
    """Şekil: zarfta geri tepme oranı R'nin dağılımı (256 nokta x 10 tohum), tohum bazında ECDF.
    Açığı olmayan motor (R hep 1 dolayında) çizilmez."""
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
    vakalar = [v for v in vakalar if v != "motor"]
    fig, axs = plt.subplots(1, len(vakalar), figsize=(2.3 * len(vakalar) + 0.4, 2.4), sharey=True)
    for k, (ax, v) in enumerate(zip(np.atleast_1d(axs), vakalar)):
        S = e1(v, tag)["satirlar"]; lo, hi = 1.0, 1.0
        for r in S:
            R = np.sort(np.array(r["pso_c"]["Jz"]) / np.array(r["pso_b"]["Jz"]))
            lo, hi = min(lo, R[0]), max(hi, R[-1])
            ax.plot(R, np.linspace(0, 1, len(R)), color=TURUNCU, lw=0.8, alpha=0.7)
        ax.axvline(1.0, color="#666666", lw=0.8); ax.axvline(1.15, color=GRI, ls="--", lw=0.8)
        ax.set_xscale("log"); ax.set_title(AD[v])
        aday = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.15, 1.5, 2.0, 3.0, 4.0, 5.0]
        if hi / lo > 3:
            aday = [0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0]
        tk = [x for x in aday if lo * 0.97 <= x <= hi * 1.03]
        ax.xaxis.set_major_locator(FixedLocator(tk)); ax.xaxis.set_major_formatter(FixedFormatter([f"{x:g}" for x in tk]))
        ax.xaxis.set_minor_locator(NullLocator())
    np.atleast_1d(axs)[0].set_ylabel("fraction of held-out conditions")
    fig.supxlabel(r"$R$ = cost with correction / cost of fixed-gain parent (log scale)", fontsize=8)
    kaydet(fig, f"fig_ratio{tag}")


def sekil_arayici(tag):
    """Şekil: arayıcıların bulduğu en büyük oran / başvuru; her nokta bir koşu."""
    yol = [(v, SONUC / f"E5{tag}_karsit_{v}.json") for v in ("dizel", "cstr")]
    yol = [(v, y) for v, y in yol if y.exists()]
    if not yol:
        return
    fig, axs = plt.subplots(1, len(yol), figsize=(2.8 * len(yol) + 0.3, 2.5), sharey=True)
    ad = dict(sobol="Sobol", rastgele="random", de="differential\nevolution", sac="soft\nactor–critic")
    rng = np.random.default_rng(0)
    for ax, (v, y) in zip(np.atleast_1d(axs), yol):
        d = json.load(open(y))
        for i, a in enumerate(ad):
            x = np.array([r["enb"] / k["basvuru"] for k in d["kontrolcu"] for r in k["arama"][a]])
            ax.plot(i + rng.uniform(-0.18, 0.18, len(x)), x, "o", ms=2.5, color=MAVI, alpha=0.55, markeredgewidth=0)
            ax.plot([i - 0.28, i + 0.28], [np.mean(x)] * 2, color="#191919", lw=1.4)      # tablodaki istatistik: ortalama
        ax.axhline(1, color=GRI, ls="--", lw=0.8)
        ax.set_xticks(range(4)); ax.set_xticklabels(list(ad.values()), fontsize=7); ax.set_title(AD[v])
    np.atleast_1d(axs)[0].set_ylabel("largest ratio found / reference scan")
    kaydet(fig, f"fig_search{tag}")


def sekil_yapi(tag):
    """Şekil: düzeltme yapısı ve eğitim kümesi — zarf kazancı ve en kötü oran (tohum noktaları)."""
    yol = [(v, SONUC / f"E4{tag}_yapi_{v}.json") for v in ("dizel", "isitici", "cstr")]
    yol = [(v, y) for v, y in yol if y.exists()]
    if not yol:
        return
    var = [("lin_8_spsa3000", "linear"), ("lin_64_spsa3000", "linear,\n64 cond."), ("lin_8_pso9000", "linear,\nglobal search"),
           ("lin_64_pso9000", "linear, 64,\nglobal search"),
           ("us_8_spsa3000", "exponential"), ("tanh_8_spsa3000", "saturating"), ("kare_8_spsa3000", "quadratic")]
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator
    fig, axs = plt.subplots(2, len(yol), figsize=(2.6 * len(yol) + 0.3, 4.6), sharex=True)
    axs = np.atleast_2d(axs).reshape(2, len(yol)); rng = np.random.default_rng(0)
    for j, (v, y) in enumerate(yol):
        d = json.load(open(y))["varyant"]; ust = 1.2
        for i, (k, et) in enumerate(var):
            if k not in d:
                continue
            for a, q, renk in ((0, "kazanc_zarf", TURUNCU), (1, "enkotu_oran", MAVI)):
                x = np.array([r[q] for r in d[k]["satirlar"]])
                if a == 1:
                    ust = max(ust, x.max())
                axs[a, j].plot(i + rng.uniform(-0.15, 0.15, len(x)), x, "o", ms=2.5, color=renk, alpha=0.6, markeredgewidth=0)
                axs[a, j].plot([i - 0.28, i + 0.28], [(np.mean(x) if a == 0 else np.median(x))] * 2, color="#191919", lw=1.4)   # tablodaki gibi: üstte ortalama, altta medyan
        axs[0, j].axhline(0, color="#666666", lw=0.8); axs[1, j].axhline(1.15, color=GRI, ls="--", lw=0.8)
        axs[1, j].set_yscale("log"); axs[0, j].set_title(AD[v])
        tk = [x for x in (1, 1.15, 1.5, 2, 3, 5, 8) if x <= ust * 1.05] if ust > 1.6 else [1, 1.1, 1.15, 1.2, 1.3, 1.4]
        axs[1, j].yaxis.set_major_locator(FixedLocator(tk)); axs[1, j].yaxis.set_major_formatter(FixedFormatter([f"{x:g}" for x in tk]))
        axs[1, j].yaxis.set_minor_locator(NullLocator())
        axs[1, j].set_xticks(range(len(var))); axs[1, j].set_xticklabels([e for _, e in var], rotation=60, ha="right", fontsize=6.5)
    axs[0, 0].set_ylabel("gain on envelope scan (%)"); axs[1, 0].set_ylabel(r"worst ratio $R$ on envelope scan")
    kaydet(fig, f"fig_structure{tag}")


def sekil_guvenlik():
    """Şekil: eğitim boyunca güvensiz deney payı, iki protokol (tohum noktaları)."""
    V_ = [v for v in ("dizel", "isitici", "motor", "cstr") if (SONUC / f"E6_guvenlik_{v}.json").exists()]
    if not V_:
        return
    fig, axs = plt.subplots(1, len(V_), figsize=(1.75 * len(V_) + 0.4, 2.5), sharey=True)
    rng = np.random.default_rng(0)
    for ax, v in zip(np.atleast_1d(axs), V_):
        d = json.load(open(SONUC / f"E6_guvenlik_{v}.json"))["protokol"]
        for i, a in enumerate(("asama1_spsa", "asama1_pso", "asama2")):
            for dx, pr, renk in ((-0.17, "gonderilen", GRI), (0.17, "izlemeli", AQUA)):
                x = np.array([100 * r[a]["guvensiz"] / r[a]["deney"] for r in d[pr]])
                ax.plot(i + dx + rng.uniform(-0.07, 0.07, len(x)), x, "o", ms=2.8, color=renk, alpha=0.7, markeredgewidth=0,
                        label=("plain protocol" if pr == "gonderilen" else "monitored protocol") if i == 0 else None)
        ax.set_xticks(range(3)); ax.set_xticklabels(["stage 1\nSPSA", "stage 1\nPSO", "stage 2\nSPSA"], fontsize=7)
        ax.set_title(AD[v])
    np.atleast_1d(axs)[0].set_ylabel("unsafe closed-loop experiments (%)")
    h, l = np.atleast_1d(axs)[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01), fontsize=7)
    fig.tight_layout(rect=(0, 0.07, 1, 1)); fig.savefig(SEKIL / "fig_unsafe.png"); plt.close(fig)


if __name__ == "__main__":
    tag = sys.argv[1] if len(sys.argv) > 1 else "i"
    var = [v for v in ("dizel", "isitici", "motor", "cstr") if (SONUC / f"E1{tag}_ana_{v}.json").exists()]
    isler = [lambda: sekil_yakinsama(tag, var), lambda: sekil_esli(tag, var), lambda: sekil_acik(tag, var),
             lambda: sekil_oran(tag, var), lambda: sekil_arayici(tag), lambda: sekil_yapi(tag), sekil_guvenlik]
    isler += [(lambda v=v: sekil_adim(tag, v)) for v in var if v != "motor"]
    for f in isler:
        try:
            f()
        except Exception:
            import traceback; traceback.print_exc()
