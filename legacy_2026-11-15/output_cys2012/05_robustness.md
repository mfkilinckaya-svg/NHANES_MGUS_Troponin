# Step 5 · robustness
## 5a. Weighted Cox with design-based variance (Taylor linearisation, strata + PSU; df = #PSU − #strata)
Adjusted as M2 (age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle).
| outcome             | term   |   events |   HR | 95% CI (design)   |   p (design) |   SE cluster-only |   SE strata+PSU |
|:--------------------|:-------|---------:|-----:|:------------------|-------------:|------------------:|----------------:|
| All-cause           | MGIP   |     3206 | 1.09 | 0.98–1.22         |       0.11   |             0.053 |           0.054 |
| All-cause           | MGUS   |     3206 | 1.2  | 1.05–1.37         |       0.0086 |             0.065 |           0.066 |
| Heart disease       | MGIP   |      860 | 1.02 | 0.85–1.23         |       0.8    |             0.098 |           0.092 |
| Heart disease       | MGUS   |      860 | 1.11 | 0.91–1.35         |       0.29   |             0.106 |           0.098 |
| Malignant neoplasms | MGIP   |      680 | 1.09 | 0.88–1.35         |       0.45   |             0.109 |           0.107 |
| Malignant neoplasms | MGUS   |      680 | 1.65 | 1.21–2.25         |       0.0024 |             0.147 |           0.155 |

## 5b. Proportional-hazards test (Schoenfeld, rank time; unweighted M2)
| outcome             | term                           |   chi2 | p                     |
|:--------------------|:-------------------------------|-------:|:----------------------|
| All-cause           | MGIP                           |   0.02 | 0.89                  |
| All-cause           | MGUS                           |   0.86 | 0.35                  |
| All-cause           | global (all covariates, min p) |        | 6e-06 (age)           |
| Heart disease       | MGIP                           |   0.27 | 0.6                   |
| Heart disease       | MGUS                           |   1.74 | 0.19                  |
| Heart disease       | global (all covariates, min p) |        | 0.0057 (race_NHWhite) |
| Malignant neoplasms | MGIP                           |   1.39 | 0.24                  |
| Malignant neoplasms | MGUS                           |   0.04 | 0.83                  |
| Malignant neoplasms | global (all covariates, min p) |        | 0.0076 (race_NHBlack) |

### Period-specific HRs (landmark split at 10 y; robust SE)
| outcome             | period   | term   |   events |   HR | 95% CI    |
|:--------------------|:---------|:-------|---------:|-----:|:----------|
| All-cause           | 0–10 y   | MGIP   |     1768 | 1.09 | 0.95–1.25 |
| All-cause           | 0–10 y   | MGUS   |     1768 | 1.32 | 1.12–1.55 |
| All-cause           | 10–25 y  | MGIP   |     1438 | 1.09 | 0.94–1.26 |
| All-cause           | 10–25 y  | MGUS   |     1438 | 1.05 | 0.87–1.27 |
| Malignant neoplasms | 0–10 y   | MGIP   |      398 | 1.01 | 0.76–1.36 |
| Malignant neoplasms | 0–10 y   | MGUS   |      398 | 1.75 | 1.28–2.41 |
| Malignant neoplasms | 10–25 y  | MGIP   |      282 | 1.17 | 0.83–1.65 |
| Malignant neoplasms | 10–25 y  | MGUS   |      282 | 1.46 | 0.99–2.16 |
| Heart disease       | 0–10 y   | MGIP   |      487 | 1.12 | 0.86–1.47 |
| Heart disease       | 0–10 y   | MGUS   |      487 | 1.27 | 0.94–1.72 |
| Heart disease       | 10–25 y  | MGIP   |      373 | 0.94 | 0.71–1.25 |
| Heart disease       | 10–25 y  | MGUS   |      373 | 0.93 | 0.65–1.34 |
- Diabetes: model not estimable (only 118 events, sparse covariate cells); omitted
- Kidney disease: model not estimable (only 82 events, sparse covariate cells); omitted

## 5c. Cause-specific mortality, design-based variance, Benjamini–Hochberg FDR
| cause                     | term   |   events | HR (95% CI)      |       p |   q (BH, 14 tests) |
|:--------------------------|:-------|---------:|:-----------------|--------:|-------------------:|
| Heart disease             | MGIP   |      860 | 1.02 (0.85–1.23) | 0.801   |              0.901 |
| Heart disease             | MGUS   |      860 | 1.11 (0.91–1.35) | 0.293   |              0.684 |
| Malignant neoplasms       | MGIP   |      680 | 1.09 (0.88–1.35) | 0.446   |              0.79  |
| Malignant neoplasms       | MGUS   |      680 | 1.65 (1.21–2.25) | 0.00236 |              0.024 |
| Chronic lower respiratory | MGIP   |      181 | 1.91 (1.23–2.97) | 0.00514 |              0.024 |
| Chronic lower respiratory | MGUS   |      181 | 1.66 (1.04–2.68) | 0.0361  |              0.126 |
| Cerebrovascular           | MGIP   |      190 | 0.94 (0.58–1.51) | 0.783   |              0.901 |
| Cerebrovascular           | MGUS   |      190 | 0.94 (0.59–1.51) | 0.791   |              0.901 |
| Alzheimer                 | MGIP   |      153 | 1.00 (0.68–1.46) | 0.982   |              0.982 |
| Alzheimer                 | MGUS   |      153 | 1.24 (0.70–2.23) | 0.451   |              0.79  |
| Influenza & pneumonia     | MGIP   |       68 | 2.44 (1.34–4.47) | 0.00469 |              0.024 |
| Influenza & pneumonia     | MGUS   |       68 | 1.71 (0.69–4.23) | 0.241   |              0.674 |
| All other causes          | MGIP   |      786 | 1.06 (0.83–1.36) | 0.614   |              0.901 |
| All other causes          | MGUS   |      786 | 1.03 (0.80–1.31) | 0.837   |              0.901 |

## 5d. Assay discordance restricted to documented LoQ (TnT 6, Abbott 2.3, Siemens 2.5, Ortho 1.23 ng/L)
| ratio                      | subset   | exposure        |    n |   % diff vs Neg | 95% CI        |      p |   q (BH within subset) |
|:---------------------------|:---------|:----------------|-----:|----------------:|:--------------|-------:|-----------------------:|
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | MGIP            | 3503 |             1.4 | -3.1 to +6.1  | 0.556  |                  0.91  |
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | MGUS            | 3503 |            -1   | -6.4 to +4.6  | 0.714  |                  0.932 |
| cTnI Abbott / cTnT Roche   | ≥ LoQ    | IgG-dominant MG | 3503 |             0.4 | -5.0 to +6.2  | 0.88   |                  0.932 |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | MGIP            | 1213 |             4.9 | -3.6 to +14.2 | 0.269  |                  0.692 |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | MGUS            | 1213 |             3.9 | -5.6 to +14.2 | 0.435  |                  0.713 |
| cTnI Abbott / cTnT Roche   | ≥ 2×LoQ  | IgG-dominant MG | 1213 |             3.9 | -5.6 to +14.2 | 0.435  |                  0.713 |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | MGIP            | 3826 |             2   | -3.6 to +8.0  | 0.484  |                  0.91  |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | MGUS            | 3826 |            -2.7 | -9.0 to +4.1  | 0.425  |                  0.91  |
| cTnI Siemens / cTnT Roche  | ≥ LoQ    | IgG-dominant MG | 3826 |            -2.4 | -8.9 to +4.7  | 0.499  |                  0.91  |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | MGIP            | 1422 |             4.3 | -5.7 to +15.3 | 0.418  |                  0.713 |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | MGUS            | 1422 |             1.8 | -8.7 to +13.5 | 0.75   |                  0.844 |
| cTnI Siemens / cTnT Roche  | ≥ 2×LoQ  | IgG-dominant MG | 1422 |             3.7 | -7.5 to +16.3 | 0.529  |                  0.788 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | MGIP            | 2567 |            -0.8 | -6.3 to +5.1  | 0.795  |                  0.932 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | MGUS            | 2567 |             0.3 | -6.6 to +7.7  | 0.937  |                  0.937 |
| cTnI Ortho / cTnT Roche    | ≥ LoQ    | IgG-dominant MG | 2567 |            -2.1 | -8.9 to +5.2  | 0.556  |                  0.91  |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | MGIP            | 1097 |             2.8 | -6.5 to +12.9 | 0.569  |                  0.788 |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | MGUS            | 1097 |             7.5 | -3.5 to +19.7 | 0.192  |                  0.692 |
| cTnI Ortho / cTnT Roche    | ≥ 2×LoQ  | IgG-dominant MG | 1097 |             6.9 | -4.2 to +19.2 | 0.232  |                  0.692 |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | MGIP            | 3716 |            -0.3 | -3.8 to +3.3  | 0.857  |                  0.932 |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | MGUS            | 3716 |             5.5 | +0.9 to +10.3 | 0.0195 |                  0.284 |
| cTnI Abbott / cTnI Siemens | ≥ LoQ    | IgG-dominant MG | 3716 |             5.3 | +0.5 to +10.4 | 0.0316 |                  0.284 |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | MGIP            | 1671 |            -1   | -6.4 to +4.7  | 0.727  |                  0.844 |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | MGUS            | 1671 |             7.3 | +0.2 to +14.9 | 0.0451 |                  0.692 |
| cTnI Abbott / cTnI Siemens | ≥ 2×LoQ  | IgG-dominant MG | 1671 |             5.4 | -2.4 to +13.7 | 0.181  |                  0.692 |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | MGIP            | 2612 |             3.7 | -0.5 to +8.1  | 0.0863 |                  0.518 |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | MGUS            | 2612 |             0.7 | -4.1 to +5.7  | 0.771  |                  0.932 |
| cTnI Abbott / cTnI Ortho   | ≥ LoQ    | IgG-dominant MG | 2612 |             3.7 | -1.2 to +8.8  | 0.145  |                  0.652 |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | MGIP            | 1277 |             3.4 | -2.4 to +9.6  | 0.258  |                  0.692 |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | MGUS            | 1277 |            -1.3 | -7.5 to +5.4  | 0.703  |                  0.844 |
| cTnI Abbott / cTnI Ortho   | ≥ 2×LoQ  | IgG-dominant MG | 1277 |             0.7 | -5.8 to +7.7  | 0.826  |                  0.845 |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | MGIP            | 2595 |             2.7 | -3.0 to +8.8  | 0.361  |                  0.91  |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | MGUS            | 2595 |            -4.2 | -10.1 to +2.0 | 0.183  |                  0.659 |
| cTnI Siemens / cTnI Ortho  | ≥ LoQ    | IgG-dominant MG | 2595 |            -1.4 | -7.9 to +5.6  | 0.694  |                  0.932 |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | MGIP            | 1353 |             0.8 | -6.9 to +9.1  | 0.845  |                  0.845 |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | MGUS            | 1353 |            -6.5 | -14.2 to +1.8 | 0.122  |                  0.692 |
| cTnI Siemens / cTnI Ortho  | ≥ 2×LoQ  | IgG-dominant MG | 1353 |            -4.5 | -12.9 to +4.7 | 0.323  |                  0.713 |