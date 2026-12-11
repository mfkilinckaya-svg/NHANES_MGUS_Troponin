#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"
# Run in a copy of the original project. Existing outputs in this copy will be replaced.
mkdir -p output_crcys2021 output_cys2012 exhibits figures revision_logs
for EG in crcys2021 cys2012; do
  O=output_$EG
  export EGFR="$EG"
  "$PYTHON" scripts/01_merge_describe.py raw "$O" > "revision_logs/${EG}_01.log"
  "$PYTHON" scripts/02_loq_sensitivity.py "$O/analytic_dataset.csv" "$O" > "revision_logs/${EG}_02.log"
  "$PYTHON" scripts/03_weighted_mortality.py "$O/analytic_dataset.csv" raw "$O" > "revision_logs/${EG}_03.log"
  "$PYTHON" scripts/04_cause_specific.py "$O/analytic_dataset.csv" raw "$O" > "revision_logs/${EG}_04.log"
  "$PYTHON" scripts/05_robustness.py "$O/analytic_dataset.csv" raw "$O" > "revision_logs/${EG}_05.log"
  echo "Completed $EG"
done
O=output_crcys2021
"$PYTHON" scripts/06_finegray_ipw.py raw "$O/analytic_dataset.csv" "$O" > revision_logs/06.log
"$PYTHON" scripts/08_elevation_nhanes_url.py "$O/analytic_dataset.csv" "$O" > revision_logs/08.log
"$PYTHON" scripts/09_exent_loq_sensitivity.py "$O/analytic_dataset.csv" raw "$O" > revision_logs/09.log
"$PYTHON" scripts/10_exhibit_data.py "$O/analytic_dataset.csv" raw exhibits > revision_logs/10.log
"$PYTHON" scripts/07_figures.py "$O/analytic_dataset.csv" figures > revision_logs/07.log
"$PYTHON" scripts/11_table1_docx.py exhibits/table1_characteristics.csv exhibits/Table1.docx > revision_logs/11.log
"$PYTHON" scripts/12_figure4_forest.py exhibits/table2_mortality_hr.csv "$O/06_finegray_ipw.md" figures > revision_logs/12.log
"$PYTHON" scripts/13_figure1_flow.py exhibits/figure1_flow.csv figures > revision_logs/13.log
"$PYTHON" scripts/14_table2_docx.py exhibits/table2_mortality_hr.csv exhibits/Table2.docx > revision_logs/14.log
"$PYTHON" scripts/16_reviewer_analyses.py "$O/analytic_dataset.csv" raw "$O" > revision_logs/16.log
"$PYTHON" scripts/17_supplement.py "$O/analytic_dataset.csv" raw "$O" exhibits > revision_logs/17.log
Rscript scripts/15_R_check.R "$O/analytic_dataset.csv" raw exhibits | tee revision_logs/15_R_check.log
echo 'Full pipeline finished. Inspect all outputs and R comparison before manuscript submission.'
