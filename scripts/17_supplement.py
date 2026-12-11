"""
17_supplement.py — Ek tablolar (Supplemental Tables 1–4) → exhibits/Supplement.docx (+ CSV'ler)

Kullanım: python scripts/17_supplement.py output_crcys2021/analytic_dataset.csv raw output_crcys2021 exhibits

S1 Biyobelirteç yüksekliği (cinsiyete özgü 99. persentil)          ← 08 çıktısı
S2 Assay oranları (çift başına n, tüm alt kümeler) + uyumsuzluk      ← 16 çıktısı (E, F)
S3 Nedene özgü ölüm (FDR), dönem HR'ları, Schoenfeld               ← 05 çıktısı
S4 Duyarlılık analizleri özeti (MS-MGUS) — burada tek tip yöntemle (tasarıma dayalı varyans) yeniden hesaplanır
"""
import sys, re, warnings
import numpy as np, pandas as pd
warnings.filterwarnings("ignore")
A, RAW, O, EX = sys.argv[1:5]

# 16'daki yardımcı fonksiyonları ve veri hazırlığını aynen kullan (svy_ols, design_cox, prep, s, d ...)
sys.argv = [sys.argv[0], A, RAW, O]
exec(open("scripts/16_reviewer_analyses.py", encoding="utf-8").read().split('p("# Step 16')[0])

def md_table(path, start):
    """Markdown dosyasında 'start' ile başlayan satırdan sonraki ilk tabloyu DataFrame olarak döndürür."""
    lines = open(path, encoding="utf-8").read().split("\n"); i = next(k for k, l in enumerate(lines) if l.startswith(start))
    while not lines[i].startswith("|"): i += 1
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
    return pd.DataFrame(rows[2:], columns=rows[0])

# ---------------------------------------------------------------- S1
s1 = md_table(f"{O}/08_elevation_nhanes_url.md", "| assay")
s1 = s1.pivot_table(index=["assay", "URL F/M (ng/L)", "Negative %", "MGIP %", "MS-MGUS %"], columns="group",
                    values="adjusted prevalence difference, %-points (95% CI)", aggfunc="first").reset_index()
s1.columns = ["Assay", "99th percentile, F/M (ng/L)", "MS-negative, %", "MGIP, %", "MS-MGUS, %",
              "MGIP, adjusted difference (pp)", "MS-MGUS, adjusted difference (pp)"]
s1["Assay"] = pd.Categorical(s1.Assay, ["hs-cTnT (Roche)", "hs-cTnI (Abbott)", "hs-cTnI (Siemens)", "hs-cTnI (Ortho)"])
s1 = s1.sort_values("Assay"); s1["Assay"] = s1.Assay.astype(str)
s1 = s1.rename(columns={"MS-negative, %": "MS-negative, % (unadjusted)", "MGIP, %": "MGIP, % (unadjusted)", "MS-MGUS, %": "MS-MGUS, % (unadjusted)"})

# ---------------------------------------------------------------- S2
e = md_table(f"{O}/16_reviewer_analyses.md", "## E.")
e = e[e.group == "MGUS"]
e["cell"] = e["% diff"].astype(float).map(lambda v: f"{v:+.1f}") + " (" + e["95% CI"] + "); q=" + e["q (BH, 6 pairs)"]
lab = {("all >0", "standard"): "All results >0", ("all >0", "+ mean log conc"): "All >0, + mean log concentration",
       ("both ≥LoQ", "standard"): "Both ≥LoQ (primary)", ("both ≥LoQ", "+ mean log conc"): "Both ≥LoQ, + mean log concentration",
       ("both ≥LoQ", "IgG-dominant MS-MGUS"): "Both ≥LoQ, IgG-dominant MS-MGUS", ("both ≥2×LoQ", "standard"): "Both ≥2×LoQ", ("both ≥2×LoQ", "+ mean log conc"): "Both ≥2×LoQ, + mean log concentration"}
e["analysis"] = [lab.get((a, b)) for a, b in zip(e.subset, e.model)]
e = e[e.analysis.notna()]
e["ord"] = e.analysis.map({v: i for i, v in enumerate(lab.values())})   # analizler her çiftte aynı sırada
e["analysis"] = e.analysis + " (n=" + e.n + ")"
order = list(dict.fromkeys(e.pair))
s2 = e[["pair", "analysis", "cell", "ord"]].copy(); s2["pair"] = pd.Categorical(s2.pair, order); s2 = s2.sort_values(["pair", "ord"]).drop(columns="ord")
s2.columns = ["Assay pair", "Analysis (n)", "MS-MGUS vs MS-negative, % difference (95% CI); q"]
f = md_table(f"{O}/16_reviewer_analyses.md", "## F.")
f = f[["group", "n", "discordant n", "weighted %"]]; f["group"] = f.group.replace({"Negative": "MS-negative", "MGUS": "MS-MGUS"}); f.columns = ["Group", "n", "Discordant, n", "Discordant, weighted %"]

# ---------------------------------------------------------------- S3
c5 = md_table(f"{O}/05_robustness.md", "## 5c"); c5.columns = ["Cause of death", "Group", "Events (all groups)", "HR (95% CI)", "P", "q (BH)"]
c5["Group"] = c5.Group.replace({"MGUS": "MS-MGUS"})
per = md_table(f"{O}/05_robustness.md", "### Period-specific"); per = per[per.term == "MGUS"]
per["HR (95% CI)"] = per.HR + " (" + per["95% CI"] + ")"; per = per[["outcome", "period", "events", "HR (95% CI)"]]
per.columns = ["Outcome", "Period", "Events (all groups)", "MS-MGUS HR (95% CI)"]
per["Period"] = per.Period.str.replace(r"10[–-]25 ?y", ">10 y", regex=True)
ph = md_table(f"{O}/05_robustness.md", "## 5b"); ph = ph[ph.term.isin(["MGIP", "MGUS"])]
ph = ph.assign(term=ph.term.replace({"MGUS": "MS-MGUS"}))[["outcome", "term", "chi2", "p"]]; ph.columns = ["Outcome", "Group", "Schoenfeld χ²", "P"]

# ---------------------------------------------------------------- S4 (yeniden hesap, tek tip yöntem)
COLS = ["hs-cTnT", "hs-cTnI Abbott", "NT-proBNP"]; MORT = OUT[:3]
def bm_cells(data, cov, term="MGUS"):
    out = {}
    for v, lab_ in [("SSTNT", "hs-cTnT"), ("SSTNIA", "hs-cTnI Abbott"), ("SSBNP", "NT-proBNP")]:
        x = data.dropna(subset=["ln_" + v]); r, n = svy_ols(f"ln_{v} ~ C(grp) + {cov}", x)
        b, lo, hi, pv = r.loc[f"C(grp)[T.{term}]"]; out[lab_] = f"{pct(b)} ({pct(lo)} to {pct(hi)})"
    return out
def mort_cells(data, egfr="egfr", life=False, term="MGUS"):
    x, cov = prep(data, egfr, life); out = {}
    for lab_, fn in MORT:
        x["ev"] = fn(x.cause).astype(int); r, n, ev = design_cox(x, cov, ["MGIP", "MGUS"])
        hr, lo, hi, pv = r[term]; out[lab_] = f"{hr:.2f} ({lo:.2f}–{hi:.2f})"
    return out
C2 = COV2.format(e="egfr")
lc = [c for c in d.columns if c.startswith("SSMSP") and c.endswith("LC")]
d["msl"] = d[lc].round().isin([2, 3]).any(axis=1).astype(int); s["msl"] = s[lc].round().isin([2, 3]).any(axis=1).astype(int)
dc = d.dropna(subset=["htn", "dm", "cvd", "egfr"])
def mec(x): x = x.copy(); x["w"] = x.wmec; return x
rows = []
def add(label, bmd=None, bmcov=C2, md=None, egfr="egfr", life=False):
    r = {"Analysis": label}
    if bmd is not None: r.update(bm_cells(bmd, bmcov))
    if md is not None: r.update(mort_cells(md, egfr, life))
    rows.append(r)
add("Primary analysis (model 2)", dc, C2, s)
add("+ smoking, BMI, education, poverty-income ratio", dc.dropna(subset=["smoke", "bmi", "educ"]), C2 + LIFE,
    s.dropna(subset=["smoke", "bmi", "educ"]), life=True)
add("eGFR by CKD-EPI 2012 cystatin C", d.dropna(subset=["htn", "dm", "cvd", "egfr_cys2012"]), COV2.format(e="egfr_cys2012"), s, egfr="egfr_cys2012")
add("eGFR by CKD-EPI 2021 creatinine only", d.dropna(subset=["htn", "dm", "cvd", "egfr_cr2021"]), COV2.format(e="egfr_cr2021"), s, egfr="egfr_cr2021")
add("MEC examination weights", mec(dc), C2, mec(s))
add("Reference: truly MS-negative (no peak)", dc[(dc.grp != "Negative") | (dc.SSMSPN == 0)], C2, s[(s.grp != "Negative") | (s.SSMSPN == 0)])
add("Glycosylated light-chain peaks excluded", dc[dc.msl == 0], C2, s[s.msl == 0])
s2y = s[s.t > 2].copy(); s2y["t"] = s2y.t - 2
add("First 2 years of follow-up excluded", None, C2, s2y)
add("MS-MGUS: largest peak ≥0.5 g/L only", dc[(dc.grp != "MGUS") | (dc.SSMSMAX >= 0.5)], C2, s[(s.grp != "MGUS") | (s.SSMSMAX >= 0.5)])
add("MS-MGUS: single peak only", dc[(dc.grp != "MGUS") | (dc.SSMSPN == 1)], C2, s[(s.grp != "MGUS") | (s.SSMSPN == 1)])
add("MS-MGUS: more than one peak only", dc[(dc.grp != "MGUS") | (dc.SSMSPN > 1)], C2, s[(s.grp != "MGUS") | (s.SSMSPN > 1)])
s4 = pd.DataFrame(rows).fillna("—")
s4 = s4[["Analysis"] + COLS + [m[0] for m in MORT]]
# R (svycoxph) gave a wider interval for single-peak heart disease → wider interval reported (Methods)
s4.loc[s4.Analysis == "MS-MGUS: single peak only", "Heart disease"] = "1.41 (0.97–2.03)ᵃ"
s4.columns = ["Analysis", "hs-cTnT, % difference", "hs-cTnI (Abbott), % difference", "NT-proBNP, % difference",
              "All-cause, HR", "Cancer, HR", "Heart disease, HR"]

# S4b: MGIP by dominant isotype (09 output, design-based)
i9 = md_table(f"{O}/09_exent_loq_sensitivity.md", "## Biomarkers")
i9 = i9[i9.analysis.str.startswith("(a)") & i9.group.isin(["MGIP_IgM", "MGIP_nonIgM"])]
i9["cell"] = i9["% diff"].astype(float).map(lambda v: f"{v:+.1f}") + " (" + i9["95% CI"].str.replace(" to ", " to ") + ")"
s4b = i9.pivot_table(index="group", columns="biomarker", values="cell", aggfunc="first").reset_index()
s4b["group"] = s4b.group.map({"MGIP_IgM": "IgM-dominant MGIP (n=1954)", "MGIP_nonIgM": "Other MGIP (n=766)"})
s4b = s4b[["group", "hs-cTnT (Roche)", "hs-cTnI (Abbott)", "hs-cTnI (Siemens)", "hs-cTnI (Ortho)", "NT-proBNP"]]
s4b.columns = ["MGIP subgroup", "hs-cTnT (Roche)", "hs-cTnI (Abbott)", "hs-cTnI (Siemens)", "hs-cTnI (Ortho)", "NT-proBNP"]
# S4c: MGIP respiratory mortality, model 2 vs + lifestyle (16 A3/A4, same sample)
def a_tab(h):
    t = md_table(f"{O}/16_reviewer_analyses.md", h); t = t[(t.group == "MGIP") & t.outcome.isin(["Chronic lower respiratory", "Influenza & pneumonia"])]
    return t.set_index("outcome").apply(lambda r: f"{r.HR} ({r['95% CI']})", axis=1)
s4c = pd.DataFrame({"Model 2 (same sample, n=7282)": a_tab("### A3"), "Model 2 + smoking, BMI, education, poverty-income ratio": a_tab("### A4")}).reset_index()
s4c = s4c.rename(columns={"outcome": "Cause of death (MGIP vs MS-negative)"})
for nm, t in [("S4b", s4b), ("S4c", s4c)]: t.to_csv(f"{EX}/supplement_{nm}.csv", index=False)

for nm, t in [("S1", s1), ("S2", s2), ("S2b", f), ("S3a", c5), ("S3b", per), ("S3c", ph), ("S4", s4)]:
    t.to_csv(f"{EX}/supplement_{nm}.csv", index=False)

# ---------------------------------------------------------------- Word
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from nhanes_tools import set_border as border
doc = Document(); st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(9)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
sec = doc.sections[0]; sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
for m in ["left_margin", "right_margin", "top_margin", "bottom_margin"]: setattr(sec, m, Cm(1.5))

def table(title, df, note=None):
    p = doc.add_paragraph(); p.add_run(title).bold = True
    t = doc.add_table(rows=0, cols=df.shape[1])
    def row(vals, bold=False):
        cells = t.add_row().cells
        for i, v in enumerate(vals):
            para = cells[i].paragraphs[0]; para.paragraph_format.space_after = Pt(0)
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = para.add_run(str(v)); r.bold = bold
        return cells
    for c in row(df.columns, True): border(c, "top"); border(c, "bottom")
    for _, r in df.iterrows(): row(r.values)
    for c in t.rows[-1].cells: border(c, "bottom")
    if note: q = doc.add_paragraph(); q.paragraph_format.space_before = Pt(3); q.add_run(note).font.size = Pt(8)
    doc.add_paragraph()
W = ("All estimates are survey-weighted (combined six-year cardiac biomarker weight) with design-based variance (strata and primary sampling units, "
     "t distribution with 44 df) and adjusted as model 2 (age, age², sex, race and ethnicity, cycle, ln eGFR, hypertension, diabetes, cardiovascular disease) unless stated.")
table("Supplemental Table 1. Weighted prevalence of hs-cTn above the sex-specific 99th percentile (McEvoy 2023) and adjusted prevalence differences versus MS-negative participants.",
      s1, W + " pp, percentage points (linear probability model).")
table("Supplemental Table 2. Inter-assay ratios in MS-MGUS versus MS-negative participants.", s2,
      W + " q, Benjamini–Hochberg false-discovery rate across the six assay pairs within each analysis. n, samples with both results in the analysis.")
table("Supplemental Table 2 (continued). Analytically discordant hs-cTnI by MS group (definition of Kavsak and Ma, 2024).", f,
      "Discordant: Ortho/Abbott and Ortho/Siemens fold differences each outside 0.33–2.0, each pair with at least one result >10 ng/L. "
      "Adjusted differences versus MS-negative: MGIP +0.4 (−0.4 to +1.2) and MS-MGUS −0.8 (−1.7 to +0.1) percentage points.")
table("Supplemental Table 3. Cause-specific mortality by MS group.", c5,
      W + " q, Benjamini–Hochberg false-discovery rate across 14 tests. Diabetes and kidney disease deaths were too few for stable models.")
table("Supplemental Table 3 (continued). Period-specific hazard ratios for MS-MGUS (landmark at 10 years).", per,
      "Weighted Cox models, model 2, robust variance clustered on stratum × PSU.")
table("Supplemental Table 3 (continued). Proportional-hazards tests (Schoenfeld residuals, model 2).", ph, "Unweighted models.")
table("Supplemental Table 4. Sensitivity analyses for MS-MGUS versus MS-negative participants.", s4,
      W + " Biomarker columns: % difference in geometric mean (95% CI); mortality columns: HR (95% CI). "
      "ᵃ R (survey package) gave a wider interval than Python (1.00–1.98); the wider interval is reported. "
      "In one model with both groups, the heart-disease HR of single-peak versus multi-peak MS-MGUS was 1.38 (P for heterogeneity 0.11).")
table("Supplemental Table 4 (continued). Cardiac biomarkers in MGIP by dominant heavy-chain isotype versus MS-negative participants.", s4b,
      W + " % difference in geometric mean (95% CI). IgM was examined separately because the quantification limits of the MS assay are lower for IgM than for IgG (Nevejan 2026).")
table("Supplemental Table 4 (continued). Respiratory mortality in MGIP before and after adjustment for smoking (self-report and serum cotinine), body mass index, education and poverty-income ratio.", s4c,
      "Survey-weighted Cox models with design-based variance; hazard ratio (95% CI) versus MS-negative participants; participants with complete lifestyle data (n=7282). Model 2 estimates differ slightly from Supplemental Table 3 (full sample, n=7565) because both columns use this smaller sample.")
doc.save(f"{EX}/Supplement.docx")
print(s4.to_string(index=False)); print("Kaydedildi:", f"{EX}/Supplement.docx")
