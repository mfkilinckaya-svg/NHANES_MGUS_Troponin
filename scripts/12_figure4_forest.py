"""
12_figure4_forest.py — Figure 4: mortalite HR'larının forest plot'u.

Kullanım (proje klasöründen):
    python scripts/12_figure4_forest.py exhibits/table2_mortality_hr.csv output_crcys2021/06_finegray_ipw.md figures

Girdi : - Table 2 CSV (10_exhibit_data.py) -> Cox HR, Model 2, tasarıma dayalı varyans
        - 06_finegray_ipw.md (06_finegray_ipw.py) -> Fine–Gray alt-dağılım HR'ları (survey ağırlıklı)
Çıktı : figures/Figure4_forest.tiff (600 dpi, dergi için), figures/Figure4_forest_preview.png,
        exhibits/figure4_forest_data.csv (grafikte kullanılan sayıların tamamı)
"""
import sys, re
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

T2, FG, OUT = sys.argv[1:4]
DF = 44                       # survey serbestlik derecesi: 87 PSU − 43 strata
T = stats.t.ppf(0.975, DF)    # ≈2.015 (normal dağılımda 1.96 olurdu)

# ---------------------------------------------------------------------------
# 1) Cox HR'ları (Model 2) — Table 2'den
# ---------------------------------------------------------------------------
t2 = pd.read_csv(T2)
cox = t2[t2.Model == "Model 2"].rename(columns={"CI low": "lo", "CI high": "hi"})
cox = cox[["Outcome", "Group", "HR", "lo", "hi"]].assign(Method="Cox HR")

# ---------------------------------------------------------------------------
# 2) Fine–Gray HR'ları — 06 çıktısındaki markdown tablosundan okunur
#    06'da güven aralığı normal dağılımla (1.96) hesaplandı; burada aynı SE ile
#    t dağılımına (df = 44) çevrilir ki Cox sonuçlarıyla aynı kurala uysun.
# ---------------------------------------------------------------------------
fg = []
for line in open(FG, encoding="utf-8"):
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) == 7 and c[1] == "Fine–Gray sHR" and c[2] == "survey weight":
        lo, hi = map(float, c[5].split("–"))
        se = (np.log(hi) - np.log(lo)) / (2 * 1.96)            # log-HR'nin standart hatası
        b = np.log(float(c[4]))
        fg.append({"Outcome": {"Malignant neoplasms": "Cancer"}.get(c[0], c[0]), "Group": c[3],
                   "HR": float(c[4]), "lo": np.exp(b - T * se), "hi": np.exp(b + T * se),
                   "Method": "Fine–Gray subdistribution HR"})
data = pd.concat([cox, pd.DataFrame(fg)], ignore_index=True)
data[["HR", "lo", "hi"]] = data[["HR", "lo", "hi"]].round(2)
data.to_csv("exhibits/figure4_forest_data.csv", index=False)

# ---------------------------------------------------------------------------
# 3) Grafiğin satır düzeni (yukarıdan aşağıya)
# ---------------------------------------------------------------------------
COL = {"Cox HR": "#0072B2", "Fine–Gray subdistribution HR": "#D55E00"}   # mavi / turuncu (renk körlüğüne uygun)
MRK = {"Cox HR": "o", "Fine–Gray subdistribution HR": "D"}                # daire / elmas (renksiz baskıda da ayırt edilir)
GLAB = {"MGIP": "MGIP", "MGUS": "MS-MGUS"}
order = [("All-cause", "All-cause mortality"), ("Cancer", "Cancer mortality"),
         ("Heart disease", "Heart-disease mortality")]

rows = []          # (tip, metin, veri satırı)
for key, title in order:
    rows.append(("head", title, None))
    for g in ["MGIP", "MGUS"]:
        for m in COL:
            r = data[(data.Outcome == key) & (data.Group == g) & (data.Method == m)]
            if len(r):
                rows.append(("data", GLAB[g] if m == "Cox HR" else "", r.iloc[0]))
    rows.append(("gap", "", None))
rows = rows[:-1]

# ---------------------------------------------------------------------------
# 4) Çizim
# ---------------------------------------------------------------------------
plt.rcParams.update({"font.family": "Arial", "font.size": 8})
fig, ax = plt.subplots(figsize=(17.1 / 2.54, 0.42 * len(rows) / 2.54 * 2.2 + 1.2))
y = np.arange(len(rows))[::-1]
for yi, (kind, text, r) in zip(y, rows):
    if kind == "head":
        ax.text(-0.02, yi, text, transform=ax.get_yaxis_transform(), ha="right", va="center", fontweight="bold")
    elif kind == "data":
        ax.text(-0.02, yi, text, transform=ax.get_yaxis_transform(), ha="right", va="center")
        ax.plot([r.lo, r.hi], [yi, yi], color=COL[r.Method], lw=2, solid_capstyle="round")
        ax.plot(r.HR, yi, MRK[r.Method], color=COL[r.Method], ms=6, mec="white", mew=1)
        ax.text(1.02, yi, f"{r.HR:.2f} ({r.lo:.2f}–{r.hi:.2f})", transform=ax.get_yaxis_transform(),
                ha="left", va="center", color="black")
ax.axvline(1, color="0.4", lw=1, ls="--", zorder=0)
ax.set_xscale("log")
ax.set_xlim(0.7, 2.5)
ax.set_xticks([0.7, 1, 1.5, 2, 2.5]); ax.set_xticklabels(["0.7", "1.0", "1.5", "2.0", "2.5"])
ax.minorticks_off()
ax.set_ylim(-0.7, len(rows) - 0.3)
ax.set_yticks([])
for sp in ["top", "right", "left"]:
    ax.spines[sp].set_visible(False)
ax.set_xlabel("Hazard ratio (95% CI) vs MS-negative")
ax.text(1.02, len(rows) - 0.3, "HR (95% CI)", transform=ax.get_yaxis_transform(), ha="left", va="bottom",
        fontweight="bold")
handles = [plt.Line2D([], [], color=COL[m], marker=MRK[m], lw=2, ms=6, mec="white", label=m) for m in COL]
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.03), ncol=2, frameon=False)
fig.subplots_adjust(left=0.27, right=0.75, top=0.88, bottom=0.12)
fig.savefig(f"{OUT}/Figure4_forest.tiff", dpi=600, pil_kwargs={"compression": "tiff_lzw"})
fig.savefig(f"{OUT}/Figure4_forest_preview.png", dpi=150)
print(data.to_string(index=False))
print("Kaydedildi:", f"{OUT}/Figure4_forest.tiff")
