"""
13_figure1_flow.py — Figure 1: çalışma akış şeması (flow diagram).

Kullanım (proje klasöründen):
    python scripts/13_figure1_flow.py exhibits/figure1_flow.csv figures

Girdi : exhibits/figure1_flow.csv (10_exhibit_data.py üretir; sütunlar key, label, n)
Çıktı : figures/Figure1_flow.tiff (600 dpi), figures/Figure1_flow_preview.png
Sayılar elle yazılmaz, hepsi CSV'den gelir; analiz değişirse şema da kendiliğinden güncellenir.
"""
import sys
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

CSV, OUT = sys.argv[1:3]
N = pd.read_csv(CSV).set_index("key")["n"]
f = lambda k: f"{int(N[k]):,}".replace(",", " ")      # 7806 -> "7 806" (dergi stili: binlik ayıracı boşluk)

plt.rcParams.update({"font.family": "Arial", "font.size": 7.5})
fig, ax = plt.subplots(figsize=(17.1 / 2.54, 13 / 2.54))
ax.set_xlim(0, 100); ax.set_ylim(15, 100); ax.axis("off")


def box(x, y, w, h, text, bold_first=False, fill="white"):
    """(x, y) = kutunun merkezi. Metin ortalanır; ilk satır istenirse kalın."""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="square,pad=0",
                                fc=fill, ec="black", lw=0.8))
    lines = text.split("\n")
    step = 2.4                                   # satır aralığı (eksen birimi)
    for i, line in enumerate(lines):
        yy = y + (len(lines) - 1) / 2 * step - i * step
        ax.text(x, yy, line, ha="center", va="center",
                fontweight="bold" if (bold_first and i == 0) else "normal",
                fontstyle="italic" if line.startswith("Excluded") else "normal")


def arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color="black", shrinkA=0, shrinkB=0))


GREY = "#EDEDED"   # dışlananlar gri kutuda

# 1) Başlangıç
box(40, 93, 46, 7, f"NHANES 1999–2004 participants aged ≥40 y\nin the mass-spectrometry file (n = {f('start')})")
arrow(40, 89.5, 40, 80.5)
box(80, 85, 32, 6, f"Excluded (n = {f('excl_ms')})\nNo valid mass-spectrometry result", fill=GREY)
arrow(40, 85, 64, 85)

# 2) MS sınıflaması
box(40, 77, 46, 7, f"Valid mass-spectrometry classification\n(n = {f('ms')})")
arrow(40, 73.5, 40, 69)
ax.plot([12, 68], [69, 69], color="black", lw=0.8)
for x in (12, 40, 68):
    arrow(x, 69, x, 66)
box(12, 61.5, 22, 9, f"MS-negative\nn = {f('neg')}\nno peak ≥0.015 g/L", bold_first=True)
box(40, 61.5, 22, 9, f"MGIP\nn = {f('mgip')}\n0.015 to <0.2 g/L", bold_first=True)
box(68, 61.5, 22, 9, f"MS-MGUS\nn = {f('mgus')}\n≥0.2 g/L", bold_first=True)

# 3) İki analiz kolu: üç grup birleşir, sonra ikiye ayrılır
for x in (12, 40, 68):
    ax.plot([x, x], [57, 54.5], color="black", lw=0.8)
ax.plot([12, 68], [54.5, 54.5], color="black", lw=0.8)
ax.plot([40, 40], [54.5, 51.5], color="black", lw=0.8)
ax.plot([22, 67], [51.5, 51.5], color="black", lw=0.8)
arrow(22, 51.5, 22, 48)
arrow(67, 51.5, 67, 48)

# Sol kol: kesitsel biyobelirteç analizi
box(22, 42, 38, 12, f"Cross-sectional biomarker analysis\nComplete covariates, n = {f('bm')}\n"
    f"Excluded: missing covariates (n = {f('excl_cov')})", bold_first=True)
box(22, 25, 38, 17,
    f"hs-cTnT (Roche), n = {f('bm_hs-cTnT')}\nhs-cTnI (Abbott), n = {f('bm_Abbott')}\n"
    f"hs-cTnI (Siemens), n = {f('bm_Siemens')}\nhs-cTnI (Ortho), n = {f('bm_Ortho')}\n"
    f"NT-proBNP, n = {f('bm_NT-proBNP')}")
arrow(22, 36, 22, 33.5)

# Sağ kol: mortalite analizi
box(67, 42, 42, 12, f"Mortality analysis (NDI through 2019)\nComplete covariates, n = {f('mort')}\n"
    f"Excluded: no linkage ({f('excl_mort')}), missing covariates ({f('excl_mortcov')})", bold_first=True)
fu = N["fu_median"] / 10
box(67, 25, 42, 17,
    f"Median follow-up {fu:.1f} y\nDeaths, all causes, n = {f('deaths')}\n"
    f"Heart disease, n = {f('deaths_heart')}\nCancer, n = {f('deaths_cancer')}")
arrow(67, 36, 67, 33.5)

fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
fig.savefig(f"{OUT}/Figure1_flow.tiff", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
fig.savefig(f"{OUT}/Figure1_flow_preview.png", dpi=150)
print("Kaydedildi:", f"{OUT}/Figure1_flow.tiff")
