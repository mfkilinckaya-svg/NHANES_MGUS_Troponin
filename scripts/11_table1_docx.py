"""
11_table1_docx.py — Table 1'i CSV'den Word (.docx) tablosuna çevirir.

Kullanım:
    python scripts/11_table1_docx.py exhibits/table1_characteristics.csv exhibits/Table1.docx

Girdi : 10_exhibit_data.py'nin ürettiği table1_characteristics.csv
Çıktı : Clinical Chemistry stilinde (dikey çizgisiz, 3 yatay çizgi) Word tablosu
Gerekli paket: python-docx   (pip install python-docx)
"""
import sys
import pandas as pd
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from nhanes_tools import set_border

inp, out = sys.argv[1], sys.argv[2]

# ---------------------------------------------------------------------------
# 1) CSV'yi oku. İlk sütun (özellik adları) index olur.
# ---------------------------------------------------------------------------
t = pd.read_csv(inp, index_col=0)
n = t.loc["n (unweighted)"]                 # grup büyüklükleri başlıkta kullanılacak
t = t.drop("n (unweighted)")

# Sütun başlıkları: CSV'deki kısa adlar -> makaledeki adlar
col_names = {"Negative": "MS-negative", "MGIP": "MGIP", "MGUS": "MS-MGUS"}

# ---------------------------------------------------------------------------
# 2) Tablonun düzeni: (bölüm başlığı, [CSV satır adı -> tabloda görünecek ad])
#    Satırların sırasını ve adını buradan değiştirirsin.
# ---------------------------------------------------------------------------
layout = [
    ("Demographics", [
        ("Age, years, mean", "Age, years, mean"),
        ("Female, %", "Female, %"),
        (None, "Race/ethnicity, %"),                         # alt başlık, değer yok
        ("Race/ethnicity: Non-Hispanic White, %", "   Non-Hispanic White"),
        ("Race/ethnicity: Non-Hispanic Black, %", "   Non-Hispanic Black"),
        ("Race/ethnicity: Mexican American, %", "   Mexican American"),
        ("Race/ethnicity: Other Hispanic, %", "   Other Hispanic"),
        ("Race/ethnicity: Other, %", "   Other"),
    ]),
    ("Clinical characteristics", [
        ("eGFR, mL/min/1.73 m², median (IQR)", "eGFR, mL/min/1.73 m², median (IQR)ᵃ"),
        ("Hypertension, %", "Hypertension, %"),
        ("Diabetes, %", "Diabetes, %"),
        ("Cardiovascular disease, %", "Cardiovascular disease, %ᵇ"),
    ]),
    ("M-protein characteristics", [
        ("M-protein, g/L, median (IQR)", "M-protein, g/L, median (IQR)ᶜ"),
        (None, "Heavy chain of dominant peak, %"),
        ("Dominant peak IgG, %", "   IgG"),
        ("Dominant peak IgA, %", "   IgA"),
        ("Dominant peak IgM, %", "   IgM"),
        (None, "Light chain of dominant peak, %"),
        ("Light chain kappa, %", "   Kappa"),
        ("Light chain lambda, %", "   Lambda"),
        ("Light chain not reported, %", "   Not reported"),
        ("FLC ratio, median (IQR)", "Serum FLC κ/λ ratio, median (IQR)"),
    ]),
    ("Cardiac biomarkers, ng/L, median (IQR)", [
        ("hs-cTnT (Roche), ng/L, median (IQR)", "hs-cTnT (Roche)"),
        ("hs-cTnI (Abbott), ng/L, median (IQR)", "hs-cTnI (Abbott)"),
        ("hs-cTnI (Siemens), ng/L, median (IQR)", "hs-cTnI (Siemens)"),
        ("hs-cTnI (Ortho), ng/L, median (IQR)", "hs-cTnI (Ortho)"),
        ("NT-proBNP, ng/L, median (IQR)", "NT-proBNP"),
    ]),
]

title = ("Table 1. Characteristics of NHANES 1999–2004 participants by "
         "mass-spectrometry monoclonal gammopathy status.")
footnote = (
    "Percentages, means, and medians are survey-weighted; n is unweighted. "
    "MS-negative, no M-protein peak quantifiable at ≥0.015 g/L; MGIP, monoclonal gammopathy of indeterminate potential (M-protein 0.015 to <0.2 g/L); "
    "MS-MGUS, mass-spectrometry-detected monoclonal gammopathy of undetermined significance "
    "(M-protein ≥0.2 g/L); FLC, free light chain; IQR, interquartile range; "
    "—, not applicable. Hypertension and diabetes were self-reported physician diagnoses.\n"
    "ᵃ CKD-EPI 2021 creatinine–cystatin C equation.\n"
    "ᵇ Self-reported physician-diagnosed congestive heart failure, coronary heart disease, myocardial infarction, or stroke.\n"
    "ᶜ Concentration of the largest M-protein peak."
)
# ᵇ tanımı 01_merge_describe.py'deki cvd ile aynı: MCQ160B/C/E/F (KKY, KAH, MI, inme).

# ---------------------------------------------------------------------------
# 3) Word dokümanı oluştur
# ---------------------------------------------------------------------------
doc = Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")

sec = doc.sections[0]
sec.left_margin = sec.right_margin = Cm(2)

p = doc.add_paragraph()
p.add_run(title).bold = True

ncol = 1 + len(col_names)
tbl = doc.add_table(rows=0, cols=ncol)
tbl.autofit = False
widths = [Cm(7.5)] + [Cm(3.2)] * (ncol - 1)


def add_row(values, bold=False, italic=False):
    cells = tbl.add_row().cells
    for i, v in enumerate(values):
        cells[i].width = widths[i]
        para = cells[i].paragraphs[0]
        para.paragraph_format.space_after = Pt(0)
        para.alignment = WD_ALIGN_PARAGRAPH.LEFT if i == 0 else WD_ALIGN_PARAGRAPH.CENTER
        run = para.add_run("" if pd.isna(v) else str(v))
        run.bold, run.italic = bold, italic
    return cells


# Başlık satırı: "MS-negative (n = 3974)"
hdr = add_row(["Characteristic"] +
              [f"{col_names[c]}\n(n = {int(n[c])})" for c in col_names], bold=True)
for c in hdr:
    set_border(c, "top")
    set_border(c, "bottom")

# Gövde
for section, rows in layout:
    add_row([section] + [""] * (ncol - 1), italic=True)
    for key, label in rows:
        if key is None:
            add_row([label] + [""] * (ncol - 1))
        else:
            add_row([label] + [t.loc[key, c] for c in col_names])

# Sütun genişliklerini tablo düzeyinde de sabitle (Word ve LibreOffice ikisi de doğru göstersin)
for i, col in enumerate(tbl.columns):
    col.width = widths[i]

# Son satırın altına çizgi
for c in tbl.rows[-1].cells:
    set_border(c, "bottom")

# Dipnot
fn = doc.add_paragraph()
fn.paragraph_format.space_before = Pt(4)
r = fn.add_run(footnote)
r.font.size = Pt(9)

doc.save(out)
print("Kaydedildi:", out)
