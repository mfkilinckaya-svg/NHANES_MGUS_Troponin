# NHANES 1999–2004 · MS monoclonal gammopathy × cardiac biomarkers — step 1

## Flow
- SSMGMS records (age>=40): 9145
- valid MS classification: 7806
- with hs-cTnT: 7747
- with hs-cTnI Abbott: 7754
- with all 4 hs-cTn: 7545
- with NT-proBNP: 7742
- with cystatin C: 7780
- with eGFR (crcys2021): 7763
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
| eGFR median (IQR)              | 101.24 (85.77–111.96) | 94.32 (76.62–106.85) | 84.73 (65.65–99.98)   |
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
| model                     | biomarker   | term           |    n |   % diff | 95% CI        |        p |
|:--------------------------|:------------|:---------------|-----:|---------:|:--------------|---------:|
| All: group vs Negative    | SSTNT       | C(grp)[T.MGIP] | 7535 |     -0.8 | -3.1 to +1.6  | 0.523    |
| All: group vs Negative    | SSTNT       | C(grp)[T.MGUS] | 7535 |      2.4 | -1.0 to +5.9  | 0.168    |
| All: group vs Negative    | SSTNIA      | C(grp)[T.MGIP] | 7539 |      3.6 | -0.1 to +7.5  | 0.0583   |
| All: group vs Negative    | SSTNIA      | C(grp)[T.MGUS] | 7539 |      4.1 | -1.2 to +9.7  | 0.13     |
| All: group vs Negative    | SSTNIS      | C(grp)[T.MGIP] | 7398 |     -3   | -9.8 to +4.4  | 0.416    |
| All: group vs Negative    | SSTNIS      | C(grp)[T.MGUS] | 7398 |     -5.2 | -13.4 to +3.7 | 0.242    |
| All: group vs Negative    | SSTNIO      | C(grp)[T.MGIP] | 7542 |     -0.2 | -7.8 to +8.0  | 0.957    |
| All: group vs Negative    | SSTNIO      | C(grp)[T.MGUS] | 7542 |      6   | -4.6 to +17.7 | 0.278    |
| All: group vs Negative    | SSBNP       | C(grp)[T.MGIP] | 7528 |      8.5 | +3.4 to +13.8 | 0.000945 |
| All: group vs Negative    | SSBNP       | C(grp)[T.MGUS] | 7528 |     12.8 | +5.0 to +21.1 | 0.000917 |
| MG+: any lambda peak      | SSTNT       | lambda_any     | 3692 |      2.2 | -1.3 to +5.9  | 0.218    |
| MG+: any lambda peak      | SSTNIA      | lambda_any     | 3692 |      3.2 | -2.3 to +9.0  | 0.264    |
| MG+: any lambda peak      | SSTNIS      | lambda_any     | 3622 |     -0.9 | -9.9 to +8.9  | 0.848    |
| MG+: any lambda peak      | SSTNIO      | lambda_any     | 3692 |      9.6 | -1.5 to +22.0 | 0.0932   |
| MG+: any lambda peak      | SSBNP       | lambda_any     | 3687 |      4.2 | -3.1 to +12.1 | 0.27     |
| MG+: per e-fold M-protein | SSTNT       | lnmp           | 3692 |     -0   | -1.1 to +1.1  | 0.976    |
| MG+: per e-fold M-protein | SSTNIA      | lnmp           | 3692 |     -0.6 | -2.4 to +1.1  | 0.489    |
| MG+: per e-fold M-protein | SSTNIS      | lnmp           | 3622 |     -1.2 | -4.1 to +1.8  | 0.413    |
| MG+: per e-fold M-protein | SSTNIO      | lnmp           | 3692 |      1.2 | -2.1 to +4.6  | 0.486    |
| MG+: per e-fold M-protein | SSBNP       | lnmp           | 3687 |      0.5 | -1.8 to +2.8  | 0.67     |

## Assay discordance: adjusted % difference in concentration ratio vs Negative (both assays > 0)
| ratio                                | group   |    n |   % diff | 95% CI        |        p |
|:-------------------------------------|:--------|-----:|---------:|:--------------|---------:|
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | MGIP    | 7486 |      3.9 | +0.5 to +7.4  | 0.0229   |
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | MGUS    | 7486 |      1   | -3.6 to +5.8  | 0.677    |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | MGIP    | 7165 |     -0.7 | -5.3 to +4.1  | 0.775    |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | MGUS    | 7165 |     -7.1 | -12.8 to -1.0 | 0.0233   |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | MGIP    | 6845 |      1.1 | -3.8 to +6.2  | 0.669    |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | MGUS    | 6845 |      8   | +1.1 to +15.4 | 0.0222   |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | MGIP    | 7145 |      4.5 | +0.7 to +8.5  | 0.0196   |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | MGUS    | 7145 |      8.4 | +3.0 to +14.1 | 0.0021   |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | MGIP    | 6846 |      3.6 | -0.8 to +8.2  | 0.11     |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | MGUS    | 6846 |     -5.7 | -10.8 to -0.3 | 0.0381   |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | MGIP    | 6597 |     -2   | -7.3 to +3.5  | 0.462    |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | MGUS    | 6597 |    -14.1 | -20.0 to -7.8 | 2.55e-05 |

### By dominant heavy chain (vs Negative)
| ratio                                | group           |   % diff | 95% CI        |       p |
|:-------------------------------------|:----------------|---------:|:--------------|--------:|
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | IgG-dominant MG |      3.8 | -0.9 to +8.7  | 0.117   |
| hs-cTnI (Abbott) / hs-cTnT (Roche)   | non-IgG MG      |      2.9 | -0.5 to +6.4  | 0.0919  |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | IgG-dominant MG |     -5.2 | -11.1 to +1.2 | 0.109   |
| hs-cTnI (Siemens) / hs-cTnT (Roche)  | non-IgG MG      |     -1.5 | -6.0 to +3.3  | 0.535   |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | IgG-dominant MG |      6.2 | -0.8 to +13.6 | 0.082   |
| hs-cTnI (Ortho) / hs-cTnT (Roche)    | non-IgG MG      |      1.8 | -3.1 to +6.9  | 0.487   |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | IgG-dominant MG |      8.8 | +3.3 to +14.5 | 0.00138 |
| hs-cTnI (Abbott) / hs-cTnI (Siemens) | non-IgG MG      |      4.4 | +0.6 to +8.4  | 0.0216  |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | IgG-dominant MG |     -1.5 | -7.0 to +4.3  | 0.598   |
| hs-cTnI (Abbott) / hs-cTnI (Ortho)   | non-IgG MG      |      1.9 | -2.4 to +6.4  | 0.388   |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | IgG-dominant MG |    -10.7 | -17.0 to -3.9 | 0.00258 |
| hs-cTnI (Siemens) / hs-cTnI (Ortho)  | non-IgG MG      |     -3.6 | -8.7 to +1.8  | 0.19    |