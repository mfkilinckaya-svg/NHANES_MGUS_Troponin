"""
10_exhibit_data.py — Table 1, Table 2, Figure 1 ve Figure 4 için veri dosyalarını üretir.

Çalıştırma (proje klasöründen):
    python scripts/10_exhibit_data.py output_crcys2021/analytic_dataset.csv raw exhibits

Girdi : 01 numaralı scriptin ürettiği analiz veri seti + mortalite dosyaları (raw/)
Çıktı : exhibits/ klasöründe 4 CSV dosyası. Bunlarla tabloları ve şekilleri istediğin
        programda (Excel, GraphPad, R, Python) kendin çizebilirsin.
"""
import sys, numpy as np, pandas as pd
from scipy import stats
from lifelines import CoxPHFitter
import warnings
# lifelines, survey ağırlıkları tam sayı olmadığı için 'naive variance biased' uyarısı verir.
# Bizi etkilemez: varyansı design_cox içinde kendimiz (strata + PSU) hesaplıyoruz.
warnings.filterwarnings("ignore", message="It appears your weights are not integers")

A, RAW, O = sys.argv[1:4]
d = pd.read_csv(A)
d["w"] = d.w6          # combined six-year weight from step 01
GR = ["Negative", "MGIP", "MGUS"]

# ---------------------------------------------------------------------------
# Yardımcı fonksiyonlar: survey ağırlıklı ortalama, yüzde ve medyan
# ---------------------------------------------------------------------------
def w_mean(x, w):
    m = x.notna() & w.notna()
    return np.average(x[m], weights=w[m])

def w_pct(cond, w):                      # cond: 0/1 değişken
    return 100 * w_mean(cond.astype(float), w)

def w_quantile(x, w, q):                 # ağırlıklı yüzdelik (medyan için q=0.5)
    m = x.notna() & w.notna()
    x, w = x[m].values, w[m].values
    o = np.argsort(x); x, w = x[o], w[o]
    cw = np.cumsum(w) / w.sum()
    return x[np.searchsorted(cw, q)]

def med_iqr(x, w, dec=1):
    return f"{w_quantile(x,w,.5):.{dec}f} ({w_quantile(x,w,.25):.{dec}f}–{w_quantile(x,w,.75):.{dec}f})"

# ---------------------------------------------------------------------------
# 1) TABLE 1 — gruplara göre özellikler (ağırlıklı), n ağırlıksız
# ---------------------------------------------------------------------------
race_lab = {"NHWhite": "Non-Hispanic White", "NHBlack": "Non-Hispanic Black",
            "MexAm": "Mexican American", "OtherHisp": "Other Hispanic", "Other": "Other"}
rows = []
for g in GR:
    x = d[d.grp == g]; w = x.w
    r = {"Group": g, "n (unweighted)": len(x),
         "Age, years, mean": f"{w_mean(x.age, w):.1f}",
         "Female, %": f"{w_pct(x.female == 1, w):.1f}"}
    for k, lab in race_lab.items():
        r[f"Race/ethnicity: {lab}, %"] = f"{w_pct(x.race == k, w):.1f}"
    r["eGFR, mL/min/1.73 m², median (IQR)"] = med_iqr(x.egfr, w, 0)
    r["Hypertension, %"] = f"{w_pct((x.htn == 1).where(x.htn.notna()), w):.1f}"
    r["Diabetes, %"] = f"{w_pct((x.dm == 1).where(x.dm.notna()), w):.1f}"
    r["Cardiovascular disease, %"] = f"{w_pct(x.cvd == 1, w):.1f}"
    if g != "Negative":
        r["M-protein, g/L, median (IQR)"] = med_iqr(x.SSMSMAX, w, 2)
        for h in ["IgG", "IgA", "IgM"]:
            r[f"Dominant peak {h}, %"] = f"{w_pct(x.p1_heavy == h, w):.1f}"
        r["Light chain kappa, %"] = f"{w_pct(x.p1_light == 'kappa', w):.1f}"
        r["Light chain lambda, %"] = f"{w_pct(x.p1_light == 'lambda', w):.1f}"
        r["Light chain not reported, %"] = f"{w_pct(x.p1_light.isna(), w):.1f}"
    else:
        for c in ["M-protein, g/L, median (IQR)", "Dominant peak IgG, %", "Dominant peak IgA, %",
                  "Dominant peak IgM, %", "Light chain kappa, %",
                  "Light chain lambda, %", "Light chain not reported, %"]:
            r[c] = "—"
    r["FLC ratio, median (IQR)"] = med_iqr(x.SSMSFLC, w, 2)
    for v, lab, dec in [("SSTNT", "hs-cTnT (Roche), ng/L", 1), ("SSTNIA", "hs-cTnI (Abbott), ng/L", 1),
                        ("SSTNIS", "hs-cTnI (Siemens), ng/L", 1), ("SSTNIO", "hs-cTnI (Ortho), ng/L", 2),
                        ("SSBNP", "NT-proBNP, ng/L", 0)]:
        r[f"{lab}, median (IQR)"] = med_iqr(x[v], w, dec)
    rows.append(r)
t1 = pd.DataFrame(rows).set_index("Group").T            # satır = özellik, sütun = grup
t1.to_csv(f"{O}/table1_characteristics.csv")

# ---------------------------------------------------------------------------
# 2) Mortalite verisini hazırla (Table 2, Figure 1 ve Figure 4 için)
# ---------------------------------------------------------------------------
mo = pd.concat([pd.read_fwf(f"{RAW}/NHANES_{f}_MORT_2019_PUBLIC.dat",
                colspecs=[(0, 14), (14, 15), (15, 16), (16, 19), (45, 48)],
                names=["SEQN", "elig", "mortstat", "ucod", "permth_exm"], na_values=["."], dtype=str)
                for f in ["1999_2000", "2001_2002", "2003_2004"]]).apply(pd.to_numeric, errors="coerce")
s = d.merge(mo, on="SEQN")
s = s[(s.elig == 1) & (s.permth_exm > 0)].copy()
s["t"] = s.permth_exm / 12                                  # takip süresi (yıl)
s["cause"] = np.where(s.mortstat == 1,                      # 0 hayatta, 1 kalp, 2 kanser, 3 diğer
                      np.where(s.ucod == 1, 1, np.where(s.ucod == 2, 2, 3)), 0)

# ---------------------------------------------------------------------------
# 3) TABLE 2 — Cox modelleri (Model 1, 2, 3), tüm nedenli, kalp ve kanser ölümü
# ---------------------------------------------------------------------------
c = s.copy()
c["MGIP"] = (c.grp == "MGIP").astype(int); c["MGUS"] = (c.grp == "MGUS").astype(int)
c["age10"] = c.age / 10; c["age2"] = (c.age - 60) ** 2 / 100     # ölçeklenmiş yaş (sayısal kararlılık için)
c["lnegfr"] = np.log(c.egfr); c["ln_bnp"] = c.ln_SSBNP; c["ln_tnt"] = c.ln_SSTNT
c["clu"] = c.SDMVSTRA * 10 + c.SDMVPSU                          # strata × PSU kümesi
c = pd.get_dummies(c, columns=["race", "cycle"], drop_first=True, dtype=int)
base = ["age10", "age2", "female"] + [k for k in c if k.startswith(("race_", "cycle_"))]
models = {"Model 1": base,
          "Model 2": base + ["lnegfr", "htn", "dm", "cvd"],
          "Model 3": base + ["lnegfr", "htn", "dm", "cvd", "ln_bnp", "ln_tnt"]}
def design_cox(x, ev, cov, terms=("MGIP", "MGUS")):
    """Ağırlıklı Cox + survey tasarımına dayalı (Taylor) varyans.
    1) Cox modeli survey ağırlığıyla kurulur (nokta tahmini = HR).
    2) Her kişinin skor artığı × varyans matrisi = o kişinin katsayıya 'katkısı'.
    3) Katkılar PSU'larda toplanır; aynı strata içindeki PSU'lar arasındaki farktan varyans hesaplanır.
    4) Güven aralığı t dağılımıyla, serbestlik derecesi = PSU sayısı − strata sayısı (NHANES standardı).
    05_robustness.py'deki svy_cox ile aynı yöntem; makaledeki tüm HR'lar bu yöntemle verilir."""
    X = x[["t", ev, "w", "MGIP", "MGUS"] + cov]
    f = CoxPHFitter().fit(X, "t", ev, weights_col="w")
    U = f.compute_residuals(X, "score")                       # kişi başına skor artıkları
    D = U.values @ f.variance_matrix_.loc[U.columns, U.columns].values
    g = pd.DataFrame(D, index=U.index, columns=U.columns)
    g["h"] = x.loc[U.index, "SDMVSTRA"].values; g["psu"] = x.loc[U.index, "SDMVPSU"].values
    tot = g.groupby(["h", "psu"]).sum().reset_index()           # PSU toplamları
    V = np.zeros((len(U.columns),) * 2)
    for _, gg in tot.groupby("h"):                              # strata içi varyans
        z = gg[U.columns].values; nh = len(z)
        if nh > 1:
            zc = z - z.mean(0); V += nh / (nh - 1) * zc.T @ zc
    dfree = len(tot) - tot.h.nunique()
    q = stats.t.ppf(0.975, dfree)
    res = {}
    for tm in terms:
        i = list(U.columns).index(tm); b = f.params_[tm]; se = np.sqrt(V[i, i])
        res[tm] = (np.exp(b), np.exp(b - q * se), np.exp(b + q * se), 2 * stats.t.sf(abs(b / se), dfree))
    return res


rows = []
for out, lab in [("all", "All-cause"), (1, "Heart disease"), (2, "Cancer")]:
    c["ev"] = ((c.cause > 0) if out == "all" else (c.cause == out)).astype(int)
    for mname, cov in models.items():
        x = c[["t", "ev", "w", "SDMVSTRA", "SDMVPSU", "MGIP", "MGUS"] + cov].dropna()
        res = design_cox(x, "ev", cov)
        for g in ["MGIP", "MGUS"]:
            hr, lo, hi, pv = res[g]
            rows.append({"Outcome": lab, "Model": mname, "Group": g, "n": len(x), "Events": int(x.ev.sum()),
                         "HR": round(hr, 2), "CI low": round(lo, 2), "CI high": round(hi, 2), "P": f"{pv:.3g}"})
pd.DataFrame(rows).to_csv(f"{O}/table2_mortality_hr.csv", index=False)

# ---------------------------------------------------------------------------
# 4) FIGURE 1 — akış şeması sayıları
# ---------------------------------------------------------------------------
cov_cols = ["egfr", "htn", "dm", "cvd"]
dc = d.dropna(subset=cov_cols)                     # kovaryatları tam olanlar
sc = s.dropna(subset=cov_cols)                     # mortalite analizi (Model 2 ile aynı örneklem)
bm_n = {lab: int(dc[v].notna().sum()) for v, lab in
        [("SSTNT", "hs-cTnT"), ("SSTNIA", "Abbott"), ("SSTNIS", "Siemens"), ("SSTNIO", "Ortho"), ("SSBNP", "NT-proBNP")]}
flow = [
    ("start",        "Participants aged ≥40 y in the NHANES 1999–2004 MS file", 9145),
    ("excl_ms",      "No valid mass-spectrometry result", 9145 - len(d)),
    ("ms",           "Valid mass-spectrometry classification", len(d)),
    ("neg",          "MS-negative", int((d.grp == "Negative").sum())),
    ("mgip",         "MGIP", int((d.grp == "MGIP").sum())),
    ("mgus",         "MS-MGUS", int((d.grp == "MGUS").sum())),
    ("excl_cov",     "Missing covariates (eGFR, hypertension, diabetes, CVD)", len(d) - len(dc)),
    ("bm",           "Biomarker analysis, complete covariates", len(dc)),
    ("bm_min",       "Per-assay n, minimum", min(bm_n.values())),
    ("bm_max",       "Per-assay n, maximum", max(bm_n.values())),
] + [(f"bm_{k}", f"n with {k} result", v) for k, v in bm_n.items()] + [
    ("excl_mort",    "Not eligible for mortality linkage or no follow-up", len(d) - len(s)),
    ("mort_linked",  "Linked mortality data", len(s)),
    ("excl_mortcov", "Missing covariates", len(s) - len(sc)),
    ("mort",         "Mortality analysis", len(sc)),
    ("deaths",       "Deaths, all causes", int((sc.cause > 0).sum())),
    ("deaths_heart", "Heart-disease deaths", int((sc.cause == 1).sum())),
    ("deaths_cancer","Cancer deaths", int((sc.cause == 2).sum())),
    ("fu_median",    "Median follow-up, years (x10)", int(round(sc.t.median() * 10))),
]
pd.DataFrame(flow, columns=["key", "label", "n"]).to_csv(f"{O}/figure1_flow.csv", index=False)

# ---------------------------------------------------------------------------
# 5) FIGURE 4 — ağırlıklı kümülatif insidans (Aalen–Johansen), rekabet eden riskler
#    Kanser ve kalp ölümü için, grup başına, 0–20 yıl
# ---------------------------------------------------------------------------
def aalen_johansen(t, cause, w, k, grid):
    """Neden k için kümülatif insidans: CIF(t) = Σ S(u-) × d_k(u) / n(u)."""
    o = np.argsort(t); t, cause, w = t[o], cause[o], w[o]
    times = np.unique(t[cause > 0])
    S, cif, out, j = 1.0, 0.0, [], 0
    at_risk_w = w[::-1].cumsum()[::-1]                     # her sıradaki kişiden itibaren risk altındaki ağırlık
    res = {}
    for u in times:
        i = np.searchsorted(t, u)                          # u zamanında risk altındakiler
        n_u = at_risk_w[i]
        at_u = t == u
        d_all = w[at_u & (cause > 0)].sum(); d_k = w[at_u & (cause == k)].sum()
        cif += S * d_k / n_u
        S *= (1 - d_all / n_u)
        res[u] = cif
    ts = np.array(list(res.keys())); cs = np.array(list(res.values()))
    return [cs[ts <= g][-1] if (ts <= g).any() else 0.0 for g in grid]

grid = np.arange(0, 20.5, 0.5)
rows = []
for k, lab in [(2, "Cancer death"), (1, "Heart-disease death")]:
    for g in GR:
        x = s[(s.grp == g) & s.w.notna()]          # ağırlığı eksik kişiler (n≈15) çıkarılır
        cif = aalen_johansen(x.t.values, x.cause.values, x.w.values, k, grid)
        for yr, v in zip(grid, cif):
            rows.append({"Outcome": lab, "Group": g, "Year": yr, "Cumulative incidence, %": round(100 * v, 2)})
pd.DataFrame(rows).to_csv(f"{O}/figure4_cumulative_incidence.csv", index=False)

print("Hazır:", O)
print(t1.to_string())
