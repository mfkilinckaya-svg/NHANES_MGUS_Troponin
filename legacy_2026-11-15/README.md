# MS-detected monoclonal gammopathy, high-sensitivity cardiac troponins and NT-proBNP (NHANES 1999–2004)

Analysis code for the manuscript:

> Kilinckaya MF. *Mass spectrometry–detected monoclonal gammopathy, high-sensitivity cardiac troponins and NT-proBNP in US adults: assay agreement and long-term mortality.* (submitted to *Clinical Chemistry*)

The study links NHANES 1999–2004 mass spectrometry M-protein results (SSMGMS) with four high-sensitivity cardiac troponin assays (Roche hs-cTnT; Abbott, Siemens and Ortho hs-cTnI), NT-proBNP and mortality through 31 December 2019, in participants aged ≥40 years.

## Data

All data are public and are **not** included in this repository.
`raw/urls.txt` lists every file used (NHANES 1999–2004 data files and the 2019 public-use linked mortality files).
Download them into `raw/` with:

```bash
bash scripts/00_download_data.sh
```

## Requirements

- Python 3.10 or later with the packages in `requirements.txt`
- R 4.x with the `survey` and `survival` packages (only for the independent check in `scripts/15_R_check.R`)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the analysis

```bash
bash run_all.sh
```

This runs every step from the raw files and writes results to `output_crcys2021/` (primary analysis, CKD-EPI 2021 creatinine–cystatin C eGFR), `output_cys2012/` (sensitivity analysis, CKD-EPI 2012 cystatin C eGFR), `figures/` and `exhibits/`. A full run takes several minutes on a laptop; step 06 alone takes 2–3 minutes.

The R check is run separately:

```bash
Rscript scripts/15_R_check.R output_crcys2021/analytic_dataset.csv raw exhibits
```

## Scripts

| Script | What it does | Manuscript |
|---|---|---|
| `00_download_data.sh` | Downloads the public data files | — |
| `01_merge_describe.py` | Merges files, derives eGFR, covariates and MS groups; descriptive statistics | Table 1 |
| `02_loq_sensitivity.py` | Inter-assay ratios by limit-of-quantification restriction (initial checks) | — |
| `03_weighted_mortality.py` | Survey-weighted biomarker models and Cox models | Results |
| `04_cause_specific.py` | Cause-specific mortality with false-discovery-rate control | Suppl. Table 3 |
| `05_robustness.py` | Design-based variance, Schoenfeld tests, period-specific hazard ratios | Suppl. Table 3 |
| `06_finegray_ipw.py` | Inverse-probability-of-inclusion weights; Fine–Gray competing-risk models | Figure 4 |
| `07_figures.py` | Figures 2 and 3 | Figures 2–3 |
| `08_elevation_nhanes_url.py` | Elevation above sex-specific 99th percentiles | Suppl. Table 1 |
| `09_exent_loq_sensitivity.py` | MGIP by isotype; glycosylated light-chain peaks excluded | Suppl. Table 4 |
| `10_exhibit_data.py` | Data for Tables 1–2 and Figure 1 | Tables 1–2, Figure 1 |
| `11_table1_docx.py`, `14_table2_docx.py` | Word versions of Tables 1 and 2 | Tables 1–2 |
| `12_figure4_forest.py`, `13_figure1_flow.py` | Figures 4 and 1 | Figures 1, 4 |
| `15_R_check.R` | Independent replication of key estimates in R (`survey`, `survival`) | Methods |
| `16_reviewer_analyses.py` | Lifestyle adjustment, 2-year exclusion, creatinine eGFR, stricter MS-MGUS definitions, assay ratios, analytical discordance | Results, Suppl. Tables 2 and 4 |
| `17_supplement.py` | Supplemental Tables 1–4 (Word and CSV) | Supplement |
| `nhanes_tools.py` | Shared functions: survey-weighted regression and Cox models with design-based (Taylor linearization) variance | — |

`SCRIPTLER_REHBERI.md` is a detailed guide to the scripts and methods (in Turkish).

## Methods in brief

- Weights: surplus cardiac-biomarker weights `WTSSCB2Y/3` (6-year combined sample); MEC weights as sensitivity analysis.
- Variance: Taylor linearization with strata (`SDMVSTRA`) and primary sampling units (`SDMVPSU`); *t* distribution with 44 degrees of freedom.
- Biomarkers: log-transformed; results as % difference in geometric mean versus MS-negative participants.
- Mortality: survey-weighted Cox models (models 1–3, plus a lifestyle model); Fine–Gray models with inverse-probability-of-censoring × survey weights.

## License

Code: MIT (see `LICENSE`). NHANES data are public-domain data from the US National Center for Health Statistics.

## Contact

Muhammed F. Kilinckaya — Department of Medical Biochemistry, Helse Møre og Romsdal Hospital Trust, Norway — ORCID [0000-0002-0815-5467](https://orcid.org/0000-0002-0815-5467)
