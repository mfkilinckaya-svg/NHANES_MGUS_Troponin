# Step 3 · survey-weighted models and mortality

## 3a. Weighted prevalence of elevated biomarkers (%, weight WTSSCB2Y/3)
|                                    |   Negative |   MGIP |   MGUS |
|:-----------------------------------|-----------:|-------:|-------:|
| hs-cTnT ≥14 ng/L                   |        9   |   14.5 |   26.2 |
| Abbott hs-cTnI > sex-specific 99th |        1.1 |    2.5 |    2.7 |
| NT-proBNP ≥125 ng/L                |       21.6 |   31.9 |   42.5 |

## 3b. Survey-weighted adjusted models: % difference in geometric mean vs Negative
Taylor linearisation with strata/PSU. Covariates: age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle.
| weight   | biomarker         | model   | group   |    n |   % diff | 95% CI         |      p |
|:---------|:------------------|:--------|:--------|-----:|---------:|:---------------|-------:|
| w6       | hs-cTnT (Roche)   | age+sex | MGIP    | 7747 |      0   | -3.2 to +3.3   | 1      |
| w6       | hs-cTnT (Roche)   | age+sex | MGUS    | 7747 |      5.5 | +0.8 to +10.3  | 0.022  |
| w6       | hs-cTnT (Roche)   | full    | MGIP    | 7552 |     -1.9 | -5.2 to +1.4   | 0.24   |
| w6       | hs-cTnT (Roche)   | full    | MGUS    | 7552 |      0.9 | -3.0 to +5.0   | 0.65   |
| w6       | hs-cTnI (Abbott)  | age+sex | MGIP    | 7754 |      6.6 | +2.6 to +10.8  | 0.0018 |
| w6       | hs-cTnI (Abbott)  | age+sex | MGUS    | 7754 |      2   | -3.6 to +7.9   | 0.49   |
| w6       | hs-cTnI (Abbott)  | full    | MGIP    | 7556 |      3.8 | -0.2 to +7.9   | 0.06   |
| w6       | hs-cTnI (Abbott)  | full    | MGUS    | 7556 |     -0.9 | -5.9 to +4.4   | 0.74   |
| w6       | hs-cTnI (Siemens) | age+sex | MGIP    | 7602 |      3.2 | -7.1 to +14.7  | 0.54   |
| w6       | hs-cTnI (Siemens) | age+sex | MGUS    | 7602 |     -4.1 | -14.5 to +7.7  | 0.47   |
| w6       | hs-cTnI (Siemens) | full    | MGIP    | 7413 |      0.1 | -10.4 to +11.9 | 0.99   |
| w6       | hs-cTnI (Siemens) | full    | MGUS    | 7413 |     -6.7 | -17.2 to +5.1  | 0.25   |
| w6       | hs-cTnI (Ortho)   | age+sex | MGIP    | 7758 |     -0.2 | -10.9 to +11.9 | 0.98   |
| w6       | hs-cTnI (Ortho)   | age+sex | MGUS    | 7758 |      2.1 | -13.3 to +20.2 | 0.8    |
| w6       | hs-cTnI (Ortho)   | full    | MGIP    | 7558 |     -4.3 | -14.5 to +7.1  | 0.43   |
| w6       | hs-cTnI (Ortho)   | full    | MGUS    | 7558 |     -2.7 | -16.3 to +13.1 | 0.72   |
| w6       | NT-proBNP         | age+sex | MGIP    | 7742 |     10.3 | +2.3 to +18.9  | 0.011  |
| w6       | NT-proBNP         | age+sex | MGUS    | 7742 |     13.6 | +3.7 to +24.4  | 0.0072 |
| w6       | NT-proBNP         | full    | MGIP    | 7545 |      7.8 | +0.3 to +15.9  | 0.042  |
| w6       | NT-proBNP         | full    | MGUS    | 7545 |      7.3 | -0.1 to +15.2  | 0.053  |
| wmec     | hs-cTnT (Roche)   | age+sex | MGIP    | 7747 |     -0.1 | -3.3 to +3.2   | 0.96   |
| wmec     | hs-cTnT (Roche)   | age+sex | MGUS    | 7747 |      5.4 | +0.8 to +10.3  | 0.023  |
| wmec     | hs-cTnT (Roche)   | full    | MGIP    | 7552 |     -2   | -5.2 to +1.3   | 0.23   |
| wmec     | hs-cTnT (Roche)   | full    | MGUS    | 7552 |      1   | -2.9 to +5.0   | 0.62   |
| wmec     | hs-cTnI (Abbott)  | age+sex | MGIP    | 7754 |      6.4 | +2.4 to +10.6  | 0.0024 |
| wmec     | hs-cTnI (Abbott)  | age+sex | MGUS    | 7754 |      2.1 | -3.6 to +8.1   | 0.47   |
| wmec     | hs-cTnI (Abbott)  | full    | MGIP    | 7556 |      3.7 | -0.3 to +7.8   | 0.067  |
| wmec     | hs-cTnI (Abbott)  | full    | MGUS    | 7556 |     -0.7 | -5.7 to +4.6   | 0.79   |
| wmec     | hs-cTnI (Siemens) | age+sex | MGIP    | 7602 |      3.1 | -7.3 to +14.7  | 0.56   |
| wmec     | hs-cTnI (Siemens) | age+sex | MGUS    | 7602 |     -3.8 | -14.3 to +8.1  | 0.51   |
| wmec     | hs-cTnI (Siemens) | full    | MGIP    | 7413 |      0   | -10.6 to +11.9 | 1      |
| wmec     | hs-cTnI (Siemens) | full    | MGUS    | 7413 |     -6.3 | -16.9 to +5.7  | 0.28   |
| wmec     | hs-cTnI (Ortho)   | age+sex | MGIP    | 7758 |     -0.4 | -11.2 to +11.8 | 0.95   |
| wmec     | hs-cTnI (Ortho)   | age+sex | MGUS    | 7758 |      2.3 | -13.0 to +20.3 | 0.78   |
| wmec     | hs-cTnI (Ortho)   | full    | MGIP    | 7558 |     -4.5 | -14.7 to +7.0  | 0.42   |
| wmec     | hs-cTnI (Ortho)   | full    | MGUS    | 7558 |     -2.4 | -16.0 to +13.5 | 0.75   |
| wmec     | NT-proBNP         | age+sex | MGIP    | 7742 |     10.1 | +2.2 to +18.6  | 0.012  |
| wmec     | NT-proBNP         | age+sex | MGUS    | 7742 |     13.5 | +3.7 to +24.4  | 0.0073 |
| wmec     | NT-proBNP         | full    | MGIP    | 7545 |      7.7 | +0.2 to +15.7  | 0.043  |
| wmec     | NT-proBNP         | full    | MGUS    | 7545 |      7.4 | +0.0 to +15.3  | 0.049  |

## 3c. Linked mortality (NDI through 31 Dec 2019)
Eligible with follow-up: 7797; median follow-up 16.2 y; deaths 3316; heart-disease deaths 892.
| grp      |   alive |   dead |   All |
|:---------|--------:|-------:|------:|
| Negative |    2663 |   1306 |  3969 |
| MGIP     |    1417 |   1299 |  2716 |
| MGUS     |     401 |    711 |  1112 |
| All      |    4481 |   3316 |  7797 |

Weighted Cox (WTSSCB2Y/3), robust SE clustered on stratum×PSU. HR vs Negative.
| outcome       | model                          | term   |    n |   events |   HR | 95% CI    |       p |
|:--------------|:-------------------------------|:-------|-----:|---------:|-----:|:----------|--------:|
| All-cause     | M1 age/sex/race/cycle          | MGIP   | 7780 |     3306 | 1.11 | 1.01–1.23 | 0.039   |
| All-cause     | M1 age/sex/race/cycle          | MGUS   | 7780 |     3306 | 1.25 | 1.11–1.42 | 0.00037 |
| All-cause     | M2 + eGFRcys, HTN, DM, CVD     | MGIP   | 7582 |     3206 | 1.09 | 0.99–1.21 | 0.08    |
| All-cause     | M2 + eGFRcys, HTN, DM, CVD     | MGUS   | 7582 |     3206 | 1.2  | 1.06–1.35 | 0.0031  |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | MGIP   | 7529 |     3188 | 1.09 | 0.98–1.20 | 0.1     |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | MGUS   | 7529 |     3188 | 1.16 | 1.03–1.31 | 0.013   |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | ln_bnp | 7529 |     3188 | 1.21 | 1.15–1.27 | 3.8e-13 |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | ln_tnt | 7529 |     3188 | 1.4  | 1.25–1.56 | 3.5e-09 |
| Heart disease | M1 age/sex/race/cycle          | MGIP   | 7780 |      888 | 1.07 | 0.90–1.27 | 0.46    |
| Heart disease | M1 age/sex/race/cycle          | MGUS   | 7780 |      888 | 1.18 | 0.97–1.44 | 0.094   |
| Heart disease | M2 + eGFRcys, HTN, DM, CVD     | MGIP   | 7582 |      860 | 1.02 | 0.84–1.24 | 0.81    |
| Heart disease | M2 + eGFRcys, HTN, DM, CVD     | MGUS   | 7582 |      860 | 1.11 | 0.88–1.39 | 0.37    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | MGIP   | 7529 |      855 | 1.02 | 0.85–1.23 | 0.82    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | MGUS   | 7529 |      855 | 1.04 | 0.84–1.29 | 0.71    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | ln_bnp | 7529 |      855 | 1.38 | 1.25–1.51 | 3.7e-11 |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | ln_tnt | 7529 |      855 | 1.61 | 1.36–1.90 | 2.9e-08 |

### Joint MG status × NT-proBNP (ref: MG− / NT-proBNP <125; adjusted as M2)
| outcome       | category                                       |   HR | 95% CI    |       p |
|:--------------|:-----------------------------------------------|-----:|:----------|--------:|
| All-cause     | MG− / NT-proBNP ≥125                           | 1.52 | 1.30–1.77 | 8.3e-08 |
| All-cause     | MG+ / NT-proBNP <125                           | 1.12 | 0.98–1.27 | 0.086   |
| All-cause     | MG+ / NT-proBNP ≥125                           | 1.7  | 1.48–1.96 | 5.1e-14 |
| All-cause     | interaction MG+ × NT-proBNP≥125 (ratio of HRs) | 1    | 0.86–1.18 | 0.96    |
| Heart disease | MG− / NT-proBNP ≥125                           | 1.95 | 1.46–2.61 | 7.4e-06 |
| Heart disease | MG+ / NT-proBNP <125                           | 0.95 | 0.72–1.26 | 0.73    |
| Heart disease | MG+ / NT-proBNP ≥125                           | 2.14 | 1.52–3.02 | 1.2e-05 |
| Heart disease | interaction MG+ × NT-proBNP≥125 (ratio of HRs) | 1.16 | 0.85–1.56 | 0.35    |