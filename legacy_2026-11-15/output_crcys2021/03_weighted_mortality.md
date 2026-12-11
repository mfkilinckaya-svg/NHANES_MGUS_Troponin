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
| w6       | hs-cTnT (Roche)   | full    | MGIP    | 7535 |     -1.5 | -4.7 to +1.7   | 0.35   |
| w6       | hs-cTnT (Roche)   | full    | MGUS    | 7535 |      1.6 | -2.3 to +5.7   | 0.42   |
| w6       | hs-cTnI (Abbott)  | age+sex | MGIP    | 7754 |      6.6 | +2.6 to +10.8  | 0.0018 |
| w6       | hs-cTnI (Abbott)  | age+sex | MGUS    | 7754 |      2   | -3.6 to +7.9   | 0.49   |
| w6       | hs-cTnI (Abbott)  | full    | MGIP    | 7539 |      4.1 | +0.1 to +8.2   | 0.043  |
| w6       | hs-cTnI (Abbott)  | full    | MGUS    | 7539 |     -0.2 | -5.1 to +5.0   | 0.93   |
| w6       | hs-cTnI (Siemens) | age+sex | MGIP    | 7602 |      3.2 | -7.1 to +14.7  | 0.54   |
| w6       | hs-cTnI (Siemens) | age+sex | MGUS    | 7602 |     -4.1 | -14.5 to +7.7  | 0.47   |
| w6       | hs-cTnI (Siemens) | full    | MGIP    | 7398 |      0.5 | -10.2 to +12.4 | 0.93   |
| w6       | hs-cTnI (Siemens) | full    | MGUS    | 7398 |     -6.1 | -16.7 to +5.9  | 0.3    |
| w6       | hs-cTnI (Ortho)   | age+sex | MGIP    | 7758 |     -0.2 | -10.9 to +11.9 | 0.98   |
| w6       | hs-cTnI (Ortho)   | age+sex | MGUS    | 7758 |      2.1 | -13.3 to +20.2 | 0.8    |
| w6       | hs-cTnI (Ortho)   | full    | MGIP    | 7542 |     -4.2 | -14.4 to +7.3  | 0.45   |
| w6       | hs-cTnI (Ortho)   | full    | MGUS    | 7542 |     -2   | -15.8 to +14.1 | 0.79   |
| w6       | NT-proBNP         | age+sex | MGIP    | 7742 |     10.3 | +2.3 to +18.9  | 0.011  |
| w6       | NT-proBNP         | age+sex | MGUS    | 7742 |     13.6 | +3.7 to +24.4  | 0.0072 |
| w6       | NT-proBNP         | full    | MGIP    | 7528 |      8.3 | +0.7 to +16.3  | 0.031  |
| w6       | NT-proBNP         | full    | MGUS    | 7528 |      8.7 | +0.8 to +17.2  | 0.031  |
| wmec     | hs-cTnT (Roche)   | age+sex | MGIP    | 7747 |     -0.1 | -3.3 to +3.2   | 0.96   |
| wmec     | hs-cTnT (Roche)   | age+sex | MGUS    | 7747 |      5.4 | +0.8 to +10.3  | 0.023  |
| wmec     | hs-cTnT (Roche)   | full    | MGIP    | 7535 |     -1.6 | -4.7 to +1.7   | 0.34   |
| wmec     | hs-cTnT (Roche)   | full    | MGUS    | 7535 |      1.7 | -2.3 to +5.7   | 0.4    |
| wmec     | hs-cTnI (Abbott)  | age+sex | MGIP    | 7754 |      6.4 | +2.4 to +10.6  | 0.0024 |
| wmec     | hs-cTnI (Abbott)  | age+sex | MGUS    | 7754 |      2.1 | -3.6 to +8.1   | 0.47   |
| wmec     | hs-cTnI (Abbott)  | full    | MGIP    | 7539 |      4   | +0.0 to +8.1   | 0.049  |
| wmec     | hs-cTnI (Abbott)  | full    | MGUS    | 7539 |     -0   | -5.0 to +5.2   | 0.99   |
| wmec     | hs-cTnI (Siemens) | age+sex | MGIP    | 7602 |      3.1 | -7.3 to +14.7  | 0.56   |
| wmec     | hs-cTnI (Siemens) | age+sex | MGUS    | 7602 |     -3.8 | -14.3 to +8.1  | 0.51   |
| wmec     | hs-cTnI (Siemens) | full    | MGIP    | 7398 |      0.4 | -10.4 to +12.5 | 0.95   |
| wmec     | hs-cTnI (Siemens) | full    | MGUS    | 7398 |     -5.7 | -16.4 to +6.5  | 0.34   |
| wmec     | hs-cTnI (Ortho)   | age+sex | MGIP    | 7758 |     -0.4 | -11.2 to +11.8 | 0.95   |
| wmec     | hs-cTnI (Ortho)   | age+sex | MGUS    | 7758 |      2.3 | -13.0 to +20.3 | 0.78   |
| wmec     | hs-cTnI (Ortho)   | full    | MGIP    | 7542 |     -4.3 | -14.6 to +7.3  | 0.44   |
| wmec     | hs-cTnI (Ortho)   | full    | MGUS    | 7542 |     -1.6 | -15.5 to +14.4 | 0.83   |
| wmec     | NT-proBNP         | age+sex | MGIP    | 7742 |     10.1 | +2.2 to +18.6  | 0.012  |
| wmec     | NT-proBNP         | age+sex | MGUS    | 7742 |     13.5 | +3.7 to +24.4  | 0.0073 |
| wmec     | NT-proBNP         | full    | MGIP    | 7528 |      8.1 | +0.7 to +16.1  | 0.032  |
| wmec     | NT-proBNP         | full    | MGUS    | 7528 |      8.8 | +0.9 to +17.4  | 0.029  |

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
| All-cause     | M2 + eGFRcys, HTN, DM, CVD     | MGIP   | 7565 |     3197 | 1.09 | 0.98–1.21 | 0.098   |
| All-cause     | M2 + eGFRcys, HTN, DM, CVD     | MGUS   | 7565 |     3197 | 1.21 | 1.07–1.37 | 0.0022  |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | MGIP   | 7512 |     3179 | 1.08 | 0.98–1.20 | 0.14    |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | MGUS   | 7512 |     3179 | 1.17 | 1.04–1.31 | 0.011   |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | ln_bnp | 7512 |     3179 | 1.23 | 1.16–1.29 | 7.6e-15 |
| All-cause     | M3 + ln NT-proBNP + ln hs-cTnT | ln_tnt | 7512 |     3179 | 1.49 | 1.34–1.67 | 8.1e-13 |
| Heart disease | M1 age/sex/race/cycle          | MGIP   | 7780 |      888 | 1.07 | 0.90–1.27 | 0.46    |
| Heart disease | M1 age/sex/race/cycle          | MGUS   | 7780 |      888 | 1.18 | 0.97–1.44 | 0.094   |
| Heart disease | M2 + eGFRcys, HTN, DM, CVD     | MGIP   | 7565 |      855 | 1.01 | 0.83–1.24 | 0.9     |
| Heart disease | M2 + eGFRcys, HTN, DM, CVD     | MGUS   | 7565 |      855 | 1.11 | 0.89–1.40 | 0.35    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | MGIP   | 7512 |      850 | 1.01 | 0.83–1.21 | 0.95    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | MGUS   | 7512 |      850 | 1.04 | 0.84–1.29 | 0.71    |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | ln_bnp | 7512 |      850 | 1.4  | 1.27–1.54 | 7.6e-12 |
| Heart disease | M3 + ln NT-proBNP + ln hs-cTnT | ln_tnt | 7512 |      850 | 1.74 | 1.48–2.04 | 3.1e-11 |

### Joint MG status × NT-proBNP (ref: MG− / NT-proBNP <125; adjusted as M2)
| outcome       | category                                       |   HR | 95% CI    |       p |
|:--------------|:-----------------------------------------------|-----:|:----------|--------:|
| All-cause     | MG− / NT-proBNP ≥125                           | 1.57 | 1.35–1.83 | 6.4e-09 |
| All-cause     | MG+ / NT-proBNP <125                           | 1.12 | 0.99–1.27 | 0.08    |
| All-cause     | MG+ / NT-proBNP ≥125                           | 1.76 | 1.53–2.03 | 2e-15   |
| All-cause     | interaction MG+ × NT-proBNP≥125 (ratio of HRs) | 1    | 0.86–1.17 | 1       |
| Heart disease | MG− / NT-proBNP ≥125                           | 2.03 | 1.52–2.72 | 1.6e-06 |
| Heart disease | MG+ / NT-proBNP <125                           | 0.95 | 0.72–1.27 | 0.75    |
| Heart disease | MG+ / NT-proBNP ≥125                           | 2.21 | 1.57–3.12 | 6.1e-06 |
| Heart disease | interaction MG+ × NT-proBNP≥125 (ratio of HRs) | 1.14 | 0.85–1.53 | 0.39    |