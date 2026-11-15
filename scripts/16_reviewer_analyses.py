"""
16_reviewer_analyses.py — Hakem/eleştiri sonrası ek analizler (15 Kasım 2026).

Kullanım: python scripts/16_reviewer_analyses.py output_crcys2021/analytic_dataset.csv raw output_crcys2021

A) Yaşam tarzı + sosyoekonomik ayar (sigara/kotinin, BMI, eğitim, PIR)    -> biyobelirteç ve mortalite
B) İlk 2 yıl ölümlerini dışlama (ters nedensellik)                         -> mortalite
C) Yalnızca kreatinin eGFR (CKD-EPI 2021)                                   -> biyobelirteç ve mortalite
D) Daha "klinik" MS-MGUS tanımları: tek pik; en büyük pik ≥0,5 g/L           -> biyobelirteç ve mortalite
E) Assay oranları: çift başına n, ortalama log konsantrasyon kovaryatı, IgG-baskın, ≥2×LoQ (hepsi ağırlıklı)
F) Doğrudan uyumsuzluk (Kavsak & Ma 2024 tanımı) MS grubuna göre
G) Hafif zincir n'leri
Tüm tahminler survey ağırlıklı, varyans tasarıma dayalı (strata + PSU, t dağılımı).
"""
import sys, warnings
import numpy as np, pandas as pd
from patsy import dmatrices
from scipy import stats
from lifelines import CoxPHFitter
from statsmodels.stats.multitest import multipletests
from nhanes_tools import svy_ols as _svy_ols, design_cox as _design_cox, read_mortality

# Ortak yapı taşlarının bu scriptteki kullanımı: ağırlık sütunu "w"; Cox'ta seyrek olaylar için küçük adım.
def svy_ols(formula, data):
    r = _svy_ols(formula, data, w="w"); return r, r.attrs["n"]

def design_cox(x, cov, terms):
    return _design_cox(x, cov, terms, fit_options={"step_size": 0.3, "max_steps": 1000})
warnings.filterwarnings("ignore")
A, RAW, O = sys.argv[1:4]
L = []; p = L.append

d = pd.read_csv(A)
d = d[d.WTSSCB2Y.notna()].copy()
d["w"] = d.WTSSCB2Y / 3
d["grp"] = pd.Categorical(d.grp, ["Negative", "MGIP", "MGUS"])
d["pircat"] = pd.cut(d.pir, [-1, 1.3, 3.5, 99], labels=["<1.3", "1.3-3.5", ">3.5"]).astype(object).fillna("missing")

# ---------------------------------------------------------------- yardımcılar
pct = lambda b: f"{(np.exp(b)-1)*100:+.1f}"
COV2 = "age + I(age**2) + female + C(race) + np.log({e}) + htn + dm + cvd + C(cycle)"
LIFE = " + C(smoke) + bmi + C(educ) + C(pircat)"
BM = [("SSTNT", "hs-cTnT"), ("SSTNIA", "hs-cTnI Abbott"), ("SSTNIS", "hs-cTnI Siemens"), ("SSTNIO", "hs-cTnI Ortho"), ("SSBNP", "NT-proBNP")]

def biomarker_block(title, data, cov, terms=("MGIP", "MGUS")):
    rows = []
    for v, lab in BM:
        x = data.dropna(subset=["ln_" + v])
        r, n = svy_ols(f"ln_{v} ~ C(grp) + {cov}", x)
        for g in terms:
            k = f"C(grp)[T.{g}]"
            if k in r.index:
                b, lo, hi, pv = r.loc[k]
                rows.append([lab, g, n, pct(b), f"{pct(lo)} to {pct(hi)}", f"{pv:.2g}"])
    p(f"\n### {title}\n" + pd.DataFrame(rows, columns=["biomarker", "group", "n", "% diff", "95% CI", "p"]).to_markdown(index=False))

# ---------------------------------------------------------------- mortalite verisi
mo = read_mortality(RAW)
s = d.merge(mo, on="SEQN"); s = s[(s.elig == 1) & (s.permth_exm > 0)].copy()
s["t"] = s.permth_exm / 12
s["cause"] = np.where(s.mortstat == 1, np.where(s.ucod == 1, 1, np.where(s.ucod == 2, 2, np.where(s.ucod == 3, 3, np.where(s.ucod == 8, 8, 9)))), 0)

def prep(x, egfr="egfr", life=False, extra=()):
    x = x.copy(); x["MGIP"] = (x.grp == "MGIP").astype(int); x["MGUS"] = (x.grp == "MGUS").astype(int)
    x["age10"] = x.age / 10; x["age2"] = (x.age - 60) ** 2 / 100; x["lnegfr"] = np.log(x[egfr])
    cats = ["race", "cycle"] + (["smoke", "educ", "pircat"] if life else [])
    need = ["htn", "dm", "cvd", egfr] + (["smoke", "bmi", "educ"] if life else []) + list(extra)
    x = x.dropna(subset=need)
    x = pd.get_dummies(x, columns=cats, drop_first=True, dtype=int)
    cov = ["age10", "age2", "female", "lnegfr", "htn", "dm", "cvd"] + (["bmi"] if life else []) + list(extra) + \
          [c for c in x if c.startswith(tuple(f"{k}_" for k in cats))]
    return x, cov

OUT = [("All-cause", lambda c: c > 0), ("Cancer", lambda c: c == 2), ("Heart disease", lambda c: c == 1),
       ("Chronic lower respiratory", lambda c: c == 3), ("Influenza & pneumonia", lambda c: c == 8)]

def mortality_block(title, data, egfr="egfr", life=False, outcomes=OUT, terms=("MGIP", "MGUS"), extra=()):
    rows = []
    x, cov = prep(data, egfr, life, extra)
    for lab, fn in outcomes:
        x["ev"] = fn(x.cause).astype(int)
        try:
            r, n, ev = design_cox(x, cov, list(terms))
            for g in terms:
                hr, lo, hi, pv = r[g]; rows.append([lab, g, n, ev, f"{hr:.2f}", f"{lo:.2f}–{hi:.2f}", f"{pv:.2g}"])
        except Exception as e:
            rows.append([lab, "fail", "", "", str(e)[:40], "", ""])
    p(f"\n### {title}\n" + pd.DataFrame(rows, columns=["outcome", "group", "n", "events", "HR", "95% CI", "p"]).to_markdown(index=False))

p("# Step 16 · reviewer-driven analyses (all survey-weighted, design-based variance)")
dc = d.dropna(subset=["htn", "dm", "cvd", "egfr"])

# A) yaşam tarzı
p("\n## A. Additional adjustment for smoking (self-report + cotinine), BMI, education, poverty-income ratio")
dl = dc.dropna(subset=["smoke", "bmi", "educ"])
p(f"Complete for lifestyle covariates: {len(dl)} of {len(dc)} ({100*len(dl)/len(dc):.1f}%). PIR missing kept as a category.")
biomarker_block("A1. Biomarkers: Model 2 (same sample, without lifestyle)", dl, COV2.format(e="egfr"))
biomarker_block("A2. Biomarkers: Model 2 + lifestyle", dl, COV2.format(e="egfr") + LIFE)
sl = s.dropna(subset=["smoke", "bmi", "educ"])
mortality_block("A3. Mortality: Model 2 (same sample, without lifestyle)", sl)
mortality_block("A4. Mortality: Model 2 + lifestyle", sl, life=True)

# B) ilk 2 yıl
p("\n## B. Excluding deaths and follow-up in the first 2 years")
s2 = s[s.t > 2].copy(); s2["t"] = s2.t - 2
mortality_block("B1. Mortality, landmark at 2 years (Model 2)", s2, outcomes=OUT[:3])
mortality_block("B2. Mortality, landmark at 2 years (Model 2 + lifestyle)", s2.dropna(subset=["smoke", "bmi", "educ"]), life=True, outcomes=OUT[:3])

# C) yalnızca kreatinin eGFR
p("\n## C. Creatinine-only eGFR (CKD-EPI 2021) instead of creatinine–cystatin C")
biomarker_block("C1. Biomarkers", d.dropna(subset=["htn", "dm", "cvd", "egfr_cr2021"]), COV2.format(e="egfr_cr2021"))
mortality_block("C2. Mortality", s, egfr="egfr_cr2021", outcomes=OUT[:3])

# D) daha klinik MS-MGUS tanımları
p("\n## D. Stricter MS-MGUS definitions (other MS-MGUS excluded; MGIP kept)")
for lab, keep in [("single peak only", lambda x: (x.grp != "MGUS") | (x.SSMSPN == 1)),
                  ("largest peak ≥0.5 g/L", lambda x: (x.grp != "MGUS") | (x.SSMSMAX >= 0.5)),
                  ("single peak AND ≥0.5 g/L", lambda x: (x.grp != "MGUS") | ((x.SSMSPN == 1) & (x.SSMSMAX >= 0.5)))]:
    dd = dc[keep(dc)]; ss = s[keep(s)]
    p(f"\n**{lab}:** MS-MGUS n = {int((dd.grp=='MGUS').sum())} (biomarker sample), {int((ss.grp=='MGUS').sum())} (mortality sample)")
    biomarker_block(f"D. Biomarkers — {lab}", dd, COV2.format(e="egfr"), terms=("MGUS",))
    mortality_block(f"D. Mortality — {lab}", ss, outcomes=OUT[:3], terms=("MGIP", "MGUS"))

# D2) tek pikli MS-MGUS'ta kardiyak biyobelirteçlerle ayar (Model 3) ve yaşam tarzı
single = lambda x: (x.grp != "MGUS") | (x.SSMSPN == 1)
mortality_block("D2. Single-peak MS-MGUS — Model 3 (+ ln NT-proBNP, ln hs-cTnT)", s[single(s)], outcomes=OUT[:3], extra=("ln_SSBNP", "ln_SSTNT"))
mortality_block("D3. Single-peak MS-MGUS — Model 2 + lifestyle", s[single(s)].dropna(subset=["smoke", "bmi", "educ"]), life=True, outcomes=OUT[:3])
mortality_block("D4. Multi-peak MS-MGUS only (single-peak excluded) — Model 2", s[(s.grp != "MGUS") | (s.SSMSPN > 1)], outcomes=OUT[:3])

# D5) Heterojenlik testi: tek pikli ve çok pikli MS-MGUS aynı modelde, HR'ların oranı (Wald, tasarıma dayalı)
x = s.copy()
x["MGUS1"] = ((x.grp == "MGUS") & (x.SSMSPN == 1)).astype(int); x["MGUSm"] = ((x.grp == "MGUS") & (x.SSMSPN > 1)).astype(int)
xx, cov5 = prep(x); xx["MGUS1"] = x.loc[xx.index, "MGUS1"]; xx["MGUSm"] = x.loc[xx.index, "MGUSm"]
rows = []
for lab, fn in OUT[:3]:
    xx["ev"] = fn(xx.cause).astype(int); terms = ["MGIP", "MGUS1", "MGUSm"]
    X = xx[["t", "ev", "w"] + terms + cov5]
    f = CoxPHFitter().fit(X, "t", "ev", weights_col="w", fit_options={"step_size": 0.3, "max_steps": 1000})
    U = f.compute_residuals(X, "score"); D = U.values @ f.variance_matrix_.loc[U.columns, U.columns].values
    g = pd.DataFrame(D, index=U.index, columns=U.columns); g["h"] = xx.loc[U.index, "SDMVSTRA"].values; g["psu"] = xx.loc[U.index, "SDMVPSU"].values
    tot = g.groupby(["h", "psu"]).sum().reset_index(); V = np.zeros((len(U.columns),) * 2)
    for _, gg in tot.groupby("h"):
        z = gg[U.columns].values; nh = len(z); zc = z - z.mean(0); V += nh / (nh - 1) * zc.T @ zc
    dfr = len(tot) - tot.h.nunique(); q = stats.t.ppf(.975, dfr); cols = list(U.columns)
    cell = []
    for tm in ["MGUS1", "MGUSm"]:
        i = cols.index(tm); b = f.params_[tm]; se = np.sqrt(V[i, i]); cell.append(f"{np.exp(b):.2f} ({np.exp(b-q*se):.2f}–{np.exp(b+q*se):.2f})")
    i, j = cols.index("MGUS1"), cols.index("MGUSm"); dd_ = f.params_["MGUS1"] - f.params_["MGUSm"]; sed = np.sqrt(V[i, i] + V[j, j] - 2 * V[i, j])
    rows.append([lab] + cell + [f"{np.exp(dd_):.2f} ({np.exp(dd_-q*sed):.2f}–{np.exp(dd_+q*sed):.2f})", f"{2*stats.t.sf(abs(dd_/sed), dfr):.2g}"])
p("\n### D5. Single- vs multi-peak MS-MGUS in one model (Model 2) with heterogeneity test\n" +
  pd.DataFrame(rows, columns=["outcome", "HR single-peak", "HR multi-peak", "ratio of HRs", "p heterogeneity"]).to_markdown(index=False))

# E) assay oranları
p("\n## E. Inter-assay ratios, MS-MGUS (and MGIP) vs MS-negative, survey-weighted")
loq = {"SSTNT": 6, "SSTNIA": 2.3, "SSTNIS": 2.5, "SSTNIO": 1.23}
nm = {"SSTNT": "TnT Roche", "SSTNIA": "TnI Abbott", "SSTNIS": "TnI Siemens", "SSTNIO": "TnI Ortho"}
pairs = [("SSTNIA", "SSTNT"), ("SSTNIS", "SSTNT"), ("SSTNIO", "SSTNT"), ("SSTNIA", "SSTNIS"), ("SSTNIA", "SSTNIO"), ("SSTNIS", "SSTNIO")]
cov = COV2.format(e="egfr")
rows = []
for a, b in pairs:
    for sub, mult in [("all >0", 0), ("both ≥LoQ", 1), ("both ≥2×LoQ", 2)]:
        x = dc[(dc[a] > 0) & (dc[b] > 0)].copy()
        if mult: x = x[(x[a] >= mult * loq[a]) & (x[b] >= mult * loq[b])]
        x["dr"] = np.log(x[a]) - np.log(x[b]); x["mlc"] = (np.log(x[a]) + np.log(x[b])) / 2
        for spec, extra in [("standard", ""), ("+ mean log conc", " + mlc")]:
            r, n = svy_ols(f"dr ~ C(grp) + {cov}{extra}", x)
            for g in ["MGIP", "MGUS"]:
                bb, lo, hi, pv = r.loc[f"C(grp)[T.{g}]"]
                rows.append([f"{nm[a]}/{nm[b]}", sub, spec, g, n, int((x.grp == g).sum()), pct(bb), f"{pct(lo)} to {pct(hi)}", pv])
        # IgG-baskın MS-MGUS (diğer MS-MGUS dışarıda)
        xi = x[(x.grp != "MGUS") | (x.p1_heavy == "IgG")]
        r, n = svy_ols(f"dr ~ C(grp) + {cov}", xi); bb, lo, hi, pv = r.loc["C(grp)[T.MGUS]"]
        rows.append([f"{nm[a]}/{nm[b]}", sub, "IgG-dominant MS-MGUS", "MGUS", n, int((xi.grp == "MGUS").sum()), pct(bb), f"{pct(lo)} to {pct(hi)}", pv])
E = pd.DataFrame(rows, columns=["pair", "subset", "model", "group", "n", "n group", "% diff", "95% CI", "p"])
E["q (BH, 6 pairs)"] = np.nan
for _, idx in E.groupby(["subset", "model", "group"]).groups.items():
    E.loc[idx, "q (BH, 6 pairs)"] = multipletests(E.loc[idx, "p"], method="fdr_bh")[1]
E["p"] = E.p.map(lambda v: f"{v:.2g}"); E["q (BH, 6 pairs)"] = E["q (BH, 6 pairs)"].map(lambda v: f"{v:.2g}")
p(E.to_markdown(index=False))

# F) doğrudan uyumsuzluk (Kavsak & Ma, Clin Chem 2024)
p("\n## F. Analytically discordant hs-cTnI (Kavsak & Ma 2024): Ortho/Abbott AND Ortho/Siemens fold difference <0.33 or >2.0, each with ≥1 assay of the pair >10 ng/L (reproduces 1.30% in all 19 026 SSTROP_A samples)")
x = dc.dropna(subset=["SSTNIA", "SSTNIS", "SSTNIO"]).copy()
with np.errstate(divide="ignore", invalid="ignore"):
    oa = x.SSTNIO / x.SSTNIA; os_ = x.SSTNIS.rdiv(x.SSTNIO)
out = lambda r: (r < 0.33) | (r > 2.0)
# Her oran için, o çiftteki iki yöntemden en az biri >10 ng/L; iki çiftin İKİSİ de uyumsuz olmalı.
# Bu tanım tüm NHANES SSTROP_A örneklerinde (n=19 026) Kavsak & Ma'nın sonuçlarını birebir verir:
# %1.30 genel, Ortho >11 ng/L grubunda %7.5 (n=308), yalnız Ortho/Siemens ile %15.6.
d1 = ((x.SSTNIO > 10) | (x.SSTNIA > 10)) & out(oa)
d2 = ((x.SSTNIO > 10) | (x.SSTNIS > 10)) & out(os_)
x["disc"] = (d1 & d2).astype(float)
x["any10"] = (x[["SSTNIA", "SSTNIS", "SSTNIO"]] > 10).any(axis=1).astype(float)
rows = []
for g in ["Negative", "MGIP", "MGUS"]:
    xx = x[x.grp == g]; w = xx.w
    rows.append([g, len(xx), int(xx.disc.sum()), f"{100*np.average(xx.disc, weights=w):.2f}",
                 int(xx.any10.sum()), f"{100*xx.disc.sum()/max(xx.any10.sum(),1):.1f}"])
xm = x[x.grp == "MGUS"]
for lab, m in [("MS-MGUS IgG-dominant", xm.p1_heavy == "IgG"), ("MS-MGUS IgA/IgM-dominant", xm.p1_heavy.isin(["IgA", "IgM"])),
               ("MS-MGUS ≥0.5 g/L", xm.SSMSMAX >= 0.5)]:
    xx = xm[m]; rows.append([lab, len(xx), int(xx.disc.sum()), f"{100*np.average(xx.disc, weights=xx.w):.2f}", int(xx.any10.sum()),
                             f"{100*xx.disc.sum()/max(xx.any10.sum(),1):.1f}"])
p(pd.DataFrame(rows, columns=["group", "n", "discordant n", "weighted %", "n with any hs-cTnI >10", "% of those >10 (unweighted)"]).to_markdown(index=False))
r, n = svy_ols(f"disc ~ C(grp) + {cov}", x)
p("\nAdjusted difference in discordance probability (percentage points, linear probability model, Model 2 covariates):")
for g in ["MGIP", "MGUS"]:
    b, lo, hi, pv = r.loc[f"C(grp)[T.{g}]"]; p(f"- {g}: {100*b:+.2f} ({100*lo:+.2f} to {100*hi:+.2f}), p={pv:.2g}")

# G) hafif zincir
p("\n## G. Light chain of the dominant peak (unweighted n)")
p(pd.crosstab(d.grp, d.p1_light.fillna("not reported")).to_markdown())

open(f"{O}/16_reviewer_analyses.md", "w").write("\n".join(L))
print("\n".join(L))
