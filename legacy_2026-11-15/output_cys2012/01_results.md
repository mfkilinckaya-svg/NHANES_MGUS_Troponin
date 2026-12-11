# NHANES 1999–2004 · MS monoclonal gammopathy × cardiac biomarkers — step 1

## Flow
- SSMGMS records (age>=40): 9145
- valid MS classification: 7806
- with hs-cTnT: 7747
- with hs-cTnI Abbott: 7754
- with all 4 hs-cTn: 7545
- with NT-proBNP: 7742
- with cystatin C: 7780
- with eGFR (cys2012): 7780
- pristine troponin sample: 7791

## Classification by cycle (n, unweighted %)
| cycle     |   Negative |   MGIP |   MGUS |   All |
|:----------|-----------:|-------:|-------:|------:|
| 1999-2000 |       1069 |    857 |    346 |  2272 |
| 2001-2002 |       1481 |    918 |    366 |  2765 |
| 2003-2004 |       1424 |    945 |    400 |  2769 |
| All       |       3974 |   2720 |   1112 |  7806 |

Weighted prevalence (surplus cardiac-biomarker weight /3, n with weight=7791):
- MGIP: 34.4%
- MGUS: 11.4%

## Characteristics by group
|                                | Negative              | MGIP                 | MGUS                  |
|:-------------------------------|:----------------------|:---------------------|:----------------------|
| n                              | 3974                  | 2720                 | 1112                  |
| age, mean                      | 57.8                  | 63.4                 | 68.6                  |
| female %                       | 51.7                  | 49.7                 | 45.5                  |
| eGFR median (IQR)              | 102.95 (84.37–113.56) | 94.62 (73.35–108.15) | 82.33 (62.79–100.00)  |
| HTN %                          | 38.4                  | 48.5                 | 48.1                  |
| DM %                           | 13.4                  | 15.6                 | 15.3                  |
| CVD %                          | 12.1                  | 17.8                 | 21.9                  |
| M-protein g/L median (IQR)     |                       | 0.05 (0.03–0.08)     | 0.43 (0.28–0.99)      |
| FLC ratio median (IQR)         | 1.26 (1.08–1.45)      | 1.26 (1.08–1.45)     | 1.32 (1.08–1.61)      |
| abnormal FLC ratio %           | 10.7                  | 10.7                 | 23.2                  |
| hs-cTnT (Roche) median (IQR)   | 6.36 (4.43–10.20)     | 7.92 (5.23–13.04)    | 10.40 (6.45–17.61)    |
| hs-cTnI (Abbott) median (IQR)  | 2.20 (1.40–3.70)      | 2.70 (1.70–4.80)     | 3.30 (2.00–6.50)      |
| hs-cTnI (Siemens) median (IQR) | 3.28 (1.82–6.25)      | 4.04 (2.12–7.82)     | 4.85 (2.62–9.80)      |
| hs-cTnI (Ortho) median (IQR)   | 0.64 (0.25–1.44)      | 0.91 (0.37–2.09)     | 1.38 (0.57–3.15)      |
| NT-proBNP median (IQR)         | 59.89 (28.73–137.30)  | 88.92 (41.37–213.55) | 122.80 (50.01–336.90) |
| hs-cTnT >=14 ng/L %            | 14.5                  | 22.4                 | 34.5                  |
| Abbott hs-cTnI > sex 99th %    | 1.7                   | 3.4                  | 4.4                   |
| NT-proBNP >=125 %              | 27.5                  | 39.0                 | 49.7                  |

## Dominant-peak isotype (MG-positive)
| p1_heavy   |   Negative |   MGIP |   MGUS |
|:-----------|-----------:|-------:|-------:|
| IgA        |         18 |    494 |    147 |
| IgG        |          0 |    272 |    796 |
| IgM        |        430 |   1954 |    169 |
| LC only    |        319 |      0 |      0 |
| p1_light   |   Negative |   MGIP |   MGUS |
|:-----------|-----------:|-------:|-------:|
| kappa      |         83 |     82 |    405 |
| lambda     |        239 |    183 |    397 |

## Exploratory adjusted models (OLS on ln biomarker, HC3 SE, unweighted)
Adjusted for age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle. Effect = % difference in geometric mean.
| model                     | biomarker   | term           |    n |   % diff | 95% CI        |       p |
|:--------------------------|:------------|:---------------|-----:|---------:|:--------------|--------:|
| All: group vs Negative    | SSTNT       | C(grp)[T.MGIP] | 7552 |     -1.1 | -3.4 to +1.2  | 0.346   |
| All: group vs Negative    | SSTNT       | C(grp)[T.MGUS] | 7552 |      1.6 | -1.8 to +5.0  | 0.367   |
| All: group vs Negative    | SSTNIA      | C(grp)[T.MGIP] | 7556 |      3.4 | -0.4 to +7.2  | 0.0796  |
| All: group vs Negative    | SSTNIA      | C(grp)[T.MGUS] | 7556 |      3.2 | -2.0 to +8.7  | 0.233   |
| All: group vs Negative    | SSTNIS      | C(grp)[T.MGIP] | 7413 |     -3.3 | -10.1 to +4.1 | 0.375   |
| All: group vs Negative    | SSTNIS      | C(grp)[T.MGUS] | 7413 |     -5.9 | -14.0 to +2.9 | 0.183   |
| All: group vs Negative    | SSTNIO      | C(grp)[T.MGIP] | 7558 |     -0.4 | -8.0 to +7.8  | 0.912   |
| All: group vs Negative    | SSTNIO      | C(grp)[T.MGUS] | 7558 |      4.9 | -5.5 to +16.4 | 0.371   |
| All: group vs Negative    | SSBNP       | C(grp)[T.MGIP] | 7545 |      7.9 | +2.9 to +13.2 | 0.0018  |
| All: group vs Negative    | SSBNP       | C(grp)[T.MGUS] | 7545 |     11   | +3.5 to +19.1 | 0.00365 |
| MG+: any lambda peak      | SSTNT       | lambda_any     | 3704 |      1.8 | -1.7 to +5.5  | 0.311   |
| MG+: any lambda peak      | SSTNIA      | lambda_any     | 3704 |      2.8 | -2.7 to +8.6  | 0.325   |
| MG+: any lambda peak      | SSTNIS      | lambda_any     | 3633 |     -1.2 | -10.1 to +8.6 | 0.798   |
| MG+: any lambda peak      | SSTNIO      | lambda_any     | 3704 |      9   | -2.0 to +21.3 | 0.113   |
| MG+: any lambda peak      | SSBNP       | lambda_any     | 3699 |      3.4 | -3.8 to +11.2 | 0.362   |
| MG+: per e-fold M-protein | SSTNT       | lnmp           | 3704 |     -0.2 | -1.2 to +0.9  | 0.784   |
| MG+: per e-fold M-protein | SSTNIA      | lnmp           | 3704 |     -0.8 | -2.5 to +1.0  | 0.375   |
| MG+: per e-fold M-protein | SSTNIS      | lnmp           | 3633 |     -1.3 | -4.2 to +1.6  | 0.377   |
| MG+: per e-fold M-protein | SSTNIO      | lnmp           | 3704 |      1   | -2.3 to +4.3  | 0.573   |
| MG+: per e-fold M-protein | SSBNP       | lnmp           | 3699 |      0.1 | -2.1 to +2.4  | 0.924   |

## Assay discordance: adjusted % difference in concentration ratio vs Negative (both assays > 0)
| ratio                                | group   |    n |   % diff | 95% CI        |        p |
|:-------------------------------------|:--------|-----:|---------:|:--------------|---------:|
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | MGIP    | 7503 |      4   | +0.6 to +7.5  | 0.0196   |
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | MGUS    | 7503 |      1   | -3.6 to +5.8  | 0.67     |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | MGIP    | 7180 |     -0.6 | -5.2 to +4.2  | 0.804    |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | MGUS    | 7180 |     -7   | -12.7 to -0.9 | 0.0255   |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | MGIP    | 6860 |      1.1 | -3.8 to +6.2  | 0.672    |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | MGUS    | 6860 |      7.8 | +0.9 to +15.1 | 0.0256   |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | MGIP    | 7160 |      4.5 | +0.7 to +8.5  | 0.019    |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | MGUS    | 7160 |      8.3 | +2.9 to +14.0 | 0.00225  |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | MGIP    | 6861 |      3.7 | -0.7 to +8.3  | 0.0982   |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | MGUS    | 6861 |     -5.5 | -10.6 to -0.1 | 0.0465   |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | MGIP    | 6611 |     -2   | -7.2 to +3.6  | 0.475    |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | MGUS    | 6611 |    -13.8 | -19.7 to -7.5 | 3.62e-05 |

### By dominant heavy chain (vs Negative)
| ratio                                | group           |   % diff | 95% CI        |       p |
|:-------------------------------------|:----------------|---------:|:--------------|--------:|
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | IgG-dominant MG |      3.9 | -0.8 to +8.8  | 0.109   |
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | non-IgG MG      |      3   | -0.4 to +6.4  | 0.0833  |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | IgG-dominant MG |     -5   | -11.0 to +1.3 | 0.119   |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | non-IgG MG      |     -1.4 | -5.9 to +3.3  | 0.558   |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | IgG-dominant MG |      6.1 | -0.8 to +13.5 | 0.0836  |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | non-IgG MG      |      1.7 | -3.2 to +6.8  | 0.504   |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | IgG-dominant MG |      8.7 | +3.2 to +14.4 | 0.00148 |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | non-IgG MG      |      4.5 | +0.7 to +8.4  | 0.0211  |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | IgG-dominant MG |     -1.4 | -6.9 to +4.4  | 0.63    |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | non-IgG MG      |      2.1 | -2.2 to +6.6  | 0.348   |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | IgG-dominant MG |    -10.5 | -16.9 to -3.7 | 0.0029  |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | non-IgG MG      |     -3.5 | -8.6 to +1.9  | 0.205   |