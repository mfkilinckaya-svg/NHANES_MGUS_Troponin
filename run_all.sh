#!/bin/bash
# Runs the full NHANES MGUS–troponin analysis from the raw files.
# Usage (from this folder):  bash run_all.sh
set -e
cd "$(dirname "$0")"
source .venv/bin/activate
for EG in crcys2021 cys2012; do            # primary eGFR, then sensitivity eGFR
  O=output_$EG; mkdir -p $O
  echo "== eGFR: $EG"
  EGFR=$EG python scripts/01_merge_describe.py raw $O          > /dev/null && echo "01 merge + descriptives   OK"
  python scripts/02_loq_sensitivity.py $O/analytic_dataset.csv $O > /dev/null && echo "02 LoQ discordance        OK"
  python scripts/03_weighted_mortality.py $O/analytic_dataset.csv raw $O > /dev/null && echo "03 weighted models + Cox  OK"
  python scripts/04_cause_specific.py $O/analytic_dataset.csv raw $O > /dev/null && echo "04 cause-specific deaths  OK"
  python scripts/05_robustness.py $O/analytic_dataset.csv raw $O > /dev/null && echo "05 design variance, PH    OK"
done
O=output_crcys2021
python scripts/06_finegray_ipw.py raw $O/analytic_dataset.csv $O > /dev/null && echo "06 IPW + Fine-Gray        OK (takes 2-3 min)"

python scripts/08_elevation_nhanes_url.py $O/analytic_dataset.csv $O > /dev/null && echo "08 NHANES URL elevation    OK"
python scripts/09_exent_loq_sensitivity.py $O/analytic_dataset.csv raw $O > /dev/null && echo "09 EXENT sensitivity      OK"
mkdir -p exhibits
python scripts/10_exhibit_data.py $O/analytic_dataset.csv raw exhibits > /dev/null && echo "10 exhibit data           OK"
python scripts/07_figures.py $O/analytic_dataset.csv figures > /dev/null && echo "07 figures                OK"
python scripts/11_table1_docx.py exhibits/table1_characteristics.csv exhibits/Table1.docx
python scripts/12_figure4_forest.py exhibits/table2_mortality_hr.csv $O/06_finegray_ipw.md figures > /dev/null && echo "12 Figure 4 forest        OK"
python scripts/13_figure1_flow.py exhibits/figure1_flow.csv figures > /dev/null && echo "13 Figure 1 flow          OK"
python scripts/14_table2_docx.py exhibits/table2_mortality_hr.csv exhibits/Table2.docx > /dev/null && echo "14 Table 2 docx           OK"
python scripts/16_reviewer_analyses.py $O/analytic_dataset.csv raw $O > /dev/null && echo "16 reviewer analyses      OK"
python scripts/17_supplement.py $O/analytic_dataset.csv raw $O exhibits > /dev/null && echo "17 Supplement docx        OK"
echo "Done. Results: output_crcys2021/*.md, output_cys2012/*.md, figures/"
