"""
14_table2_docx.py — Table 2'yi (mortalite HR'ları) CSV'den Word tablosuna çevirir.

Kullanım:
    python scripts/14_table2_docx.py exhibits/table2_mortality_hr.csv exhibits/Table2.docx
"""
import sys
import pandas as pd
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from nhanes_tools import set_border

inp, out = sys.argv[1], sys.argv[2]

# 1) CSV'yi oku ve her hücre için "1.21 (1.06–1.39)" metnini hazırla
t = pd.read_csv(inp)
t["cell"] = t.apply(lambda r: f"{r.HR:.2f} ({r['CI low']:.2f}–{r['CI high']:.2f})", axis=1)

# 2) Uzun tabloyu genişe çevir: satır = (sonlanım, grup), sütun = model
wide = t.pivot_table(index=["Outcome", "Group"], columns="Model", values="cell", aggfunc="first")
events = t[t.Model == "Model 2"].groupby("Outcome").Events.first()     # Model 2'deki ölüm sayısı

models = ["Model 1", "Model 2", "Model 3"]
outcomes = [("All-cause", "All-cause mortality"),
            ("Cancer", "Cancer mortality"),
            ("Heart disease", "Heart-disease mortality")]
groups = [("MGIP", "MGIP"), ("MGUS", "MS-MGUS")]

title = ("Table 2. Hazard ratios for mortality by mass-spectrometry monoclonal gammopathy status, "
         "NHANES 1999–2004 with follow-up through 2019.")
footnote = (
    "Values are hazard ratios (95% CI) from survey-weighted Cox models; for cancer and heart disease, "
    "cause-specific hazards. CIs use design-based (Taylor linearization) variance with strata and PSUs "
    "and a t distribution with 44 degrees of freedom. Reference group: MS-negative (no M-protein peak quantifiable at ≥0.015 g/L). "
    "Death counts refer to the Model 2 sample (n = {n2}).\n"
    "Model 1: age, age², sex, race/ethnicity, and survey cycle.\n"
    "Model 2: Model 1 + ln eGFR (CKD-EPI 2021 creatinine–cystatin C), hypertension, diabetes, "
    "and cardiovascular disease.\n"
    "Model 3: Model 2 + ln NT-proBNP and ln hs-cTnT."
).format(n2=f"{int(t[t.Model == 'Model 2'].n.iloc[0]):,}".replace(",", " "))

# 3) Word belgesi
doc = Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"; st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
p = doc.add_paragraph(); p.add_run(title).bold = True

tbl = doc.add_table(rows=0, cols=4)
widths = [Cm(6.4), Cm(3.5), Cm(3.5), Cm(3.5)]


def add_row(values, bold=False, italic=False):
    cells = tbl.add_row().cells
    for i, v in enumerate(values):
        cells[i].width = widths[i]
        para = cells[i].paragraphs[0]
        para.paragraph_format.space_after = Pt(0)
        para.paragraph_format.line_spacing = 1.0
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.CENTER
        r = para.add_run(str(v)); r.bold, r.italic = bold, italic
    return cells


hdr = add_row(["Outcome / group"] + models, bold=True)
for c in hdr:
    set_border(c, "top"); set_border(c, "bottom")

for key, label in outcomes:
    add_row([f"{label} ({int(events[key]):,} deaths)".replace(",", " "), "", "", ""], italic=True)
    add_row(["   MS-negative", "1 (reference)", "1 (reference)", "1 (reference)"])
    for g, glab in groups:
        add_row([f"   {glab}"] + [wide.loc[(key, g), m] for m in models])

for c in tbl.rows[-1].cells:
    set_border(c, "bottom")
for i, col in enumerate(tbl.columns):
    col.width = widths[i]

fn = doc.add_paragraph(); fn.paragraph_format.space_before = Pt(4)
fn.add_run(footnote).font.size = Pt(9)
doc.save(out)
print(wide[models].to_string())
print("Kaydedildi:", out)