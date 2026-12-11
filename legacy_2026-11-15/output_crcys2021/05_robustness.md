# Step 5 · robustness
## 5a. Weighted Cox with design-based variance (Taylor linearisation, strata + PSU; df = #PSU − #strata)
Adjusted as M2 (age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle).
| outcome             | term   |   events |   HR | 95% CI (design)   |   p (design) |   SE cluster-only |   SE strata+PSU |
|:--------------------|:-------|---------:|-----:|:------------------|-------------:|------------------:|----------------:|
| All-cause           | MGIP   |     3197 | 1.09 | 0.98–1.22         |       0.12   |             0.054 |           0.056 |
| All-cause           | MGUS   |     3197 | 1.21 | 1.06–1.39         |       0.0071 |             0.067 |           0.068 |
| Heart disease       | MGIP   |      855 | 1.01 | 0.84–1.23         |       0.89   |             0.1   |           0.095 |
| Heart disease       | MGUS   |      855 | 1.11 | 0.92–1.35         |       0.28   |             0.106 |           0.097 |
| Malignant neoplasms | MGIP   |      678 | 1.08 | 0.87–1.35         |       0.46   |             0.109 |           0.108 |
| Malignant neoplasms | MGUS   |      678 | 1.66 | 1.21–2.28         |       0.0022 |             0.148 |           0.156 |

## 5b. Proportional-hazards test (Schoenfeld, rank time; unweighted M2)
| outcome             | term                           |   chi2 | p                     |
|:--------------------|:-------------------------------|-------:|:----------------------|
| All-cause           | MGIP                           |   0.02 | 0.88                  |
| All-cause           | MGUS                           |   0.83 | 0.36                  |
| All-cause           | global (all covariates, min p) |        | 7.8e-06 (age)         |
| Heart disease       | MGIP                           |   0.24 | 0.62                  |
| Heart disease       | MGUS                           |   1.7  | 0.19                  |
| Heart disease       | global (all covariates, min p) |        | 0.0071 (race_NHWhite) |
| Malignant neoplasms | MGIP                           |   1.4  | 0.24                  |
| Malignant neoplasms | MGUS                           |   0.02 | 0.9                   |
| Malignant neoplasms | global (all covariates, min p) |        | 0.0054 (race_NHBlack) |

### Period-specific HRs (landmark split at 10 y; robust SE)
| outcome             | period   | term   |   events |   HR | 95% CI    |
|:--------------------|:---------|:-------|---------:|-----:|:----------|
| All-cause           | 0–10 y   | MGIP   |     1763 | 1.08 | 0.94–1.25 |
| All-cause           | 0–10 y   | MGUS   |     1763 | 1.33 | 1.13–1.57 |
| All-cause           | 10–25 y  | MGIP   |     1434 | 1.09 | 0.94–1.26 |
| All-cause           | 10–25 y  | MGUS   |     1434 | 1.05 | 0.87–1.27 |
| Malignant neoplasms | 0–10 y   | MGIP   |      397 | 1.01 | 0.75–1.35 |
| Malignant neoplasms | 0–10 y   | MGUS   |      397 | 1.79 | 1.30–2.45 |
| Malignant neoplasms | 10–25 y  | MGIP   |      281 | 1.18 | 0.84–1.66 |
| Malignant neoplasms | 10–25 y  | MGUS   |      281 | 1.44 | 0.97–2.14 |
| Heart disease       | 0–10 y   | MGIP   |      483 | 1.1  | 0.84–1.45 |
| Heart disease       | 0–10 y   | MGUS   |      483 | 1.28 | 0.95–1.73 |
| Heart disease       | 10–25 y  | MGIP   |      372 | 0.94 | 0.70–1.25 |
| Heart disease       | 10–25 y  | MGUS   |      372 | 0.92 | 0.64–1.33 |
- Diabetes: model not estimable (only 118 events, sparse covariate cells); omitted
- Kidney disease: model not estimable (only 82 events, sparse covariate cells); omitted

## 5c. Cause-specific mortality, design-based variance, Benjamini–Hochberg FDR
| cause                     | term   |   events | HR (95% CI)      |       p |   q (BH, 14 tests) |
|:--------------------------|:-------|---------:|:-----------------|--------:|-------------------:|
| Heart disease             | MGIP   |      855 | 1.01 (0.84–1.23) | 0.893   |             0.909  |
| Heart disease             | MGUS   |      855 | 1.11 (0.92–1.35) | 0.275   |             0.642  |
| Malignant neoplasms       | MGIP   |      678 | 1.08 (0.87–1.35) | 0.463   |             0.909  |
| Malignant neoplasms       | MGUS   |      678 | 1.66 (1.21–2.28) | 0.00218 |             0.0261 |
| Chronic lower respiratory | MGIP   |      180 | 1.90 (1.22–2.97) | 0.0056  |             0.0261 |
| Chronic lower respiratory | MGUS   |      180 | 1.70 (1.06–2.74) | 0.0291  |             0.102  |
| Cerebrovascular           | MGIP   |      190 | 0.94 (0.58–1.51) | 0.779   |             0.909  |
| Cerebrovascular           | MGUS   |      190 | 0.95 (0.59–1.52) | 0.828   |             0.909  |
| Alzheimer                 | MGIP   |      152 | 1.03 (0.63–1.67) | 0.909   |             0.909  |
| Alzheimer                 | MGUS   |      152 | 1.49 (0.34–6.65) | 0.591   |             0.909  |
| Influenza & pneumonia     | MGIP   |       68 | 2.42 (1.33–4.42) | 0.00491 |             0.0261 |
| Influenza & pneumonia     | MGUS   |       68 | 1.76 (0.71–4.38) | 0.217   |             0.609  |
| All other causes          | MGIP   |      786 | 1.06 (0.83–1.36) | 0.63    |             0.909  |
| All other causes          | MGUS   |      786 | 1.04 (0.81–1.32) | 0.767   |             0.909  |

## 5d. Assay discordance restricted to documented LoQ (TnT 6, Abbott 2.3, Siemens 2.5, Ortho 1.23 ng/L)
| ratio                      | subset   | exposure        |    n |   % diff vs Neg | 95% CI        |      p |   q (BH within subset) |
|:---------------------------|:---------|:----------------|-----:|----------------:|:--------------|-------:|-----------------------:|
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | MGIP            | 3492 |             1.3 | -3.2 to +6.0  | 0.586  |                  0.929 |
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | MGUS            | 3492 |            -1   | -6.4 to +4.6  | 0.713  |                  0.929 |
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | IgG-dominant MG | 3492 |             0.3 | -5.1 to +6.1  | 0.906  |                  0.947 |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | MGIP            | 1208 |             4.8 | -3.8 to +14.2 | 0.28   |                  0.65  |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | MGUS            | 1208 |             4   | -5.5 to +14.4 | 0.423  |                  0.733 |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | IgG-dominant MG | 1208 |             3.8 | -5.7 to +14.2 | 0.448  |                  0.733 |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | MGIP            | 3816 |             1.9 | -3.7 to +7.8  | 0.518  |                  0.929 |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | MGUS            | 3816 |            -3   | -9.3 to +3.8  | 0.379  |                  0.929 |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | IgG-dominant MG | 3816 |            -2.6 | -9.2 to +4.4  | 0.452  |                  0.929 |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | MGIP            | 1417 |             4.1 | -5.9 to +15.3 | 0.432  |                  0.733 |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | MGUS            | 1417 |             1.6 | -9.0 to +13.4 | 0.781  |                  0.858 |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | IgG-dominant MG | 1417 |             3.2 | -7.9 to +15.8 | 0.586  |                  0.819 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | MGIP            | 2558 |            -0.8 | -6.4 to +5.0  | 0.774  |                  0.929 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | MGUS            | 2558 |             0.2 | -6.7 to +7.7  | 0.947  |                  0.947 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | IgG-dominant MG | 2558 |            -2.3 | -9.1 to +5.0  | 0.533  |                  0.929 |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | MGIP            | 1093 |             2.6 | -6.6 to +12.8 | 0.592  |                  0.819 |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | MGUS            | 1093 |             7.4 | -3.6 to +19.8 | 0.197  |                  0.65  |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | IgG-dominant MG | 1093 |             6.7 | -4.4 to +19.0 | 0.247  |                  0.65  |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | MGIP            | 3707 |            -0.4 | -3.9 to +3.3  | 0.846  |                  0.947 |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | MGUS            | 3707 |             5.7 | +1.1 to +10.5 | 0.0155 |                  0.229 |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | IgG-dominant MG | 3707 |             5.5 | +0.7 to +10.6 | 0.0254 |                  0.229 |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | MGIP            | 1667 |            -1   | -6.3 to +4.8  | 0.738  |                  0.858 |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | MGUS            | 1667 |             7.5 | +0.4 to +15.2 | 0.0384 |                  0.65  |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | IgG-dominant MG | 1667 |             5.6 | -2.2 to +14.0 | 0.163  |                  0.65  |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | MGIP            | 2605 |             3.6 | -0.6 to +8.0  | 0.0939 |                  0.563 |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | MGUS            | 2605 |             0.7 | -4.0 to +5.8  | 0.767  |                  0.929 |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | IgG-dominant MG | 2605 |             3.6 | -1.3 to +8.8  | 0.149  |                  0.595 |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | MGIP            | 1273 |             3.4 | -2.4 to +9.6  | 0.259  |                  0.65  |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | MGUS            | 1273 |            -1.2 | -7.5 to +5.5  | 0.718  |                  0.858 |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | IgG-dominant MG | 1273 |             0.7 | -5.8 to +7.7  | 0.831  |                  0.858 |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | MGIP            | 2587 |             2.7 | -3.1 to +8.8  | 0.373  |                  0.929 |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | MGUS            | 2587 |            -4.4 | -10.3 to +1.9 | 0.165  |                  0.595 |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | IgG-dominant MG | 2587 |            -1.5 | -8.0 to +5.5  | 0.661  |                  0.929 |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | MGIP            | 1348 |             0.7 | -6.9 to +9.0  | 0.858  |                  0.858 |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | MGUS            | 1348 |            -6.8 | -14.5 to +1.6 | 0.109  |                  0.65  |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | IgG-dominant MG | 1348 |            -4.9 | -13.3 to +4.3 | 0.289  |                  0.65  |