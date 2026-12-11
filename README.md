# Cardiac biomarkers and mortality in adults with mass spectrometry-detected monoclonal gammopathy

Analysis code for the revised manuscript intended for Medicina Clínica. NHANES 1999–2004 participants aged 40 years or older; mortality linkage through 2019.

## Current version — 11 December 2026

The six-year survey weights have been corrected: for 1999–2000 and 2001–2002, use WTSSCB4Y × 2/3; for 2003–2004, use WTSSCB2Y × 1/3. The corresponding MEC weights are WTMEC4YR × 2/3 and WTMEC2YR × 1/3. Step 01 constructs these weights once, and downstream scripts use the derived weights.

CDC guidance: https://wwwn.cdc.gov/nchs/nhanes/tutorials/weighting.aspx

The revised pipeline ran successfully on the author's Mac on 10 December 2026. The R/Python comparison in exhibits/R_vs_Python.csv shows matching point estimates to the reported precision for ten biomarker and six mortality comparisons. For the revised manuscript's primary mortality results, use the R survey confidence intervals. Not every secondary analysis was independently replicated in R.

**Historical results:** legacy_2026-11-15/ contains the previous output files and script guide, retained for provenance only. Their weights and results are superseded. Do not use them to reproduce the revised manuscript. The full corrected output set can be regenerated locally; only selected corrected aggregate outputs are included in this commit.

## Data and dependencies

Public NHANES raw data are not included. Download the listed files using:

```bash
bash scripts/00_download_data.sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install R and its survey and survival packages. The verified R run used R 4.6.1, survey 4.5 and survival 3.8.12. The Python environment used Python 3.14; see requirements-lock.txt for the original dependency snapshot (the corrected run's installed versions were not separately locked).

## Reproduce the analysis

```bash
source .venv/bin/activate
bash run_revision.sh
```

The runner executes the primary creatinine–cystatin C analysis, cystatin C sensitivity analysis, exhibits, and independent R verification. Results are written to output_crcys2021/, output_cys2012/, exhibits/, figures/ and revision_logs/. The original analysis figure numbering and table scripts are retained; the clinical manuscript uses a selected and reformatted subset. The R comparison is the authoritative source for the primary mortality CIs, not the Python-only generated Table2.

## Interpretation and limitations

Some exploratory rare-cause mortality models (diabetes and kidney disease) showed numerical convergence problems. An additional inclusion-weight model produced an unstable interval; period-specific mortality estimates require caution. These are not relied upon in the revised manuscript. Check numerical warnings and generated outputs before using any secondary estimates. This is an observational secondary analysis; MS-MGUS is a laboratory category, not a confirmed clinical diagnosis.

## License

MIT for code (LICENSE). Raw and participant-level derived data are excluded. Repository visibility remains private.
