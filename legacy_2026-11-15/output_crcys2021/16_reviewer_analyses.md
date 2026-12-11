# Step 16 · reviewer-driven analyses (all survey-weighted, design-based variance)

## A. Additional adjustment for smoking (self-report + cotinine), BMI, education, poverty-income ratio
Complete for lifestyle covariates: 7290 of 7573 (96.3%). PIR missing kept as a category.

### A1. Biomarkers: Model 2 (same sample, without lifestyle)
| biomarker       | group   |    n |   % diff | 95% CI         |     p |
|:----------------|:--------|-----:|---------:|:---------------|------:|
| hs-cTnT         | MGIP    | 7253 |     -1.3 | -4.6 to +2.1   | 0.45  |
| hs-cTnT         | MGUS    | 7253 |      1.7 | -2.2 to +5.7   | 0.4   |
| hs-cTnI Abbott  | MGIP    | 7262 |      4.2 | +0.1 to +8.4   | 0.044 |
| hs-cTnI Abbott  | MGUS    | 7262 |     -0.3 | -5.2 to +4.9   | 0.9   |
| hs-cTnI Siemens | MGIP    | 7123 |      0.6 | -10.2 to +12.7 | 0.92  |
| hs-cTnI Siemens | MGUS    | 7123 |     -5.8 | -16.4 to +6.2  | 0.32  |
| hs-cTnI Ortho   | MGIP    | 7260 |     -3.1 | -13.5 to +8.5  | 0.57  |
| hs-cTnI Ortho   | MGUS    | 7260 |     -1.2 | -15.2 to +15.2 | 0.87  |
| NT-proBNP       | MGIP    | 7248 |      8.4 | +1.0 to +16.3  | 0.027 |
| NT-proBNP       | MGUS    | 7248 |      6.9 | -1.1 to +15.5  | 0.092 |

### A2. Biomarkers: Model 2 + lifestyle
| biomarker       | group   |    n |   % diff | 95% CI         |     p |
|:----------------|:--------|-----:|---------:|:---------------|------:|
| hs-cTnT         | MGIP    | 7253 |     -1.2 | -4.5 to +2.2   | 0.49  |
| hs-cTnT         | MGUS    | 7253 |      1.7 | -2.1 to +5.7   | 0.37  |
| hs-cTnI Abbott  | MGIP    | 7262 |      4.3 | +0.2 to +8.5   | 0.04  |
| hs-cTnI Abbott  | MGUS    | 7262 |      0.1 | -4.8 to +5.2   | 0.98  |
| hs-cTnI Siemens | MGIP    | 7123 |      0.6 | -10.3 to +12.9 | 0.91  |
| hs-cTnI Siemens | MGUS    | 7123 |     -5.3 | -16.1 to +6.8  | 0.36  |
| hs-cTnI Ortho   | MGIP    | 7260 |     -2.5 | -13.0 to +9.3  | 0.66  |
| hs-cTnI Ortho   | MGUS    | 7260 |     -0.3 | -14.8 to +16.6 | 0.97  |
| NT-proBNP       | MGIP    | 7248 |      7.9 | +0.6 to +15.7  | 0.035 |
| NT-proBNP       | MGUS    | 7248 |      6.6 | -1.3 to +15.0  | 0.1   |

### A3. Mortality: Model 2 (same sample, without lifestyle)
| outcome                   | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause                 | MGIP    | 7282 |     2987 | 1.1  | 0.98–1.23 | 0.12   |
| All-cause                 | MGUS    | 7282 |     2987 | 1.23 | 1.07–1.42 | 0.0057 |
| Cancer                    | MGIP    | 7282 |      644 | 1.12 | 0.89–1.40 | 0.32   |
| Cancer                    | MGUS    | 7282 |      644 | 1.73 | 1.25–2.39 | 0.0015 |
| Heart disease             | MGIP    | 7282 |      792 | 1.01 | 0.84–1.22 | 0.9    |
| Heart disease             | MGUS    | 7282 |      792 | 1.15 | 0.94–1.40 | 0.17   |
| Chronic lower respiratory | MGIP    | 7282 |      175 | 1.86 | 1.20–2.90 | 0.0069 |
| Chronic lower respiratory | MGUS    | 7282 |      175 | 1.61 | 0.99–2.61 | 0.054  |
| Influenza & pneumonia     | MGIP    | 7282 |       63 | 2.39 | 1.29–4.41 | 0.0065 |
| Influenza & pneumonia     | MGUS    | 7282 |       63 | 1.77 | 0.71–4.43 | 0.21   |

### A4. Mortality: Model 2 + lifestyle
| outcome                   | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause                 | MGIP    | 7282 |     2987 | 1.05 | 0.94–1.18 | 0.38   |
| All-cause                 | MGUS    | 7282 |     2987 | 1.23 | 1.07–1.42 | 0.0045 |
| Cancer                    | MGIP    | 7282 |      644 | 1.04 | 0.84–1.30 | 0.7    |
| Cancer                    | MGUS    | 7282 |      644 | 1.65 | 1.19–2.28 | 0.0035 |
| Heart disease             | MGIP    | 7282 |      792 | 0.98 | 0.79–1.21 | 0.87   |
| Heart disease             | MGUS    | 7282 |      792 | 1.17 | 0.95–1.45 | 0.14   |
| Chronic lower respiratory | MGIP    | 7282 |      175 | 1.55 | 1.07–2.26 | 0.021  |
| Chronic lower respiratory | MGUS    | 7282 |      175 | 1.55 | 1.02–2.36 | 0.04   |
| Influenza & pneumonia     | MGIP    | 7282 |       63 | 2.23 | 1.21–4.12 | 0.011  |
| Influenza & pneumonia     | MGUS    | 7282 |       63 | 1.83 | 0.71–4.74 | 0.21   |

## B. Excluding deaths and follow-up in the first 2 years

### B1. Mortality, landmark at 2 years (Model 2)
| outcome       | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause     | MGIP    | 7298 |     2930 | 1.1  | 0.99–1.24 | 0.084  |
| All-cause     | MGUS    | 7298 |     2930 | 1.22 | 1.05–1.42 | 0.012  |
| Cancer        | MGIP    | 7298 |      610 | 1.1  | 0.88–1.38 | 0.41   |
| Cancer        | MGUS    | 7298 |      610 | 1.66 | 1.17–2.36 | 0.0059 |
| Heart disease | MGIP    | 7298 |      773 | 1.05 | 0.86–1.27 | 0.63   |
| Heart disease | MGUS    | 7298 |      773 | 1.11 | 0.90–1.37 | 0.31   |

### B2. Mortality, landmark at 2 years (Model 2 + lifestyle)
| outcome       | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause     | MGIP    | 7057 |     2762 | 1.06 | 0.95–1.19 | 0.29   |
| All-cause     | MGUS    | 7057 |     2762 | 1.25 | 1.07–1.45 | 0.0054 |
| Cancer        | MGIP    | 7057 |      581 | 1.06 | 0.84–1.34 | 0.61   |
| Cancer        | MGUS    | 7057 |      581 | 1.67 | 1.16–2.40 | 0.0068 |
| Heart disease | MGIP    | 7057 |      727 | 1.01 | 0.79–1.29 | 0.92   |
| Heart disease | MGUS    | 7057 |      727 | 1.19 | 0.93–1.52 | 0.17   |

## C. Creatinine-only eGFR (CKD-EPI 2021) instead of creatinine–cystatin C

### C1. Biomarkers
| biomarker       | group   |    n |   % diff | 95% CI         |     p |
|:----------------|:--------|-----:|---------:|:---------------|------:|
| hs-cTnT         | MGIP    | 7540 |     -1.1 | -4.3 to +2.2   | 0.49  |
| hs-cTnT         | MGUS    | 7540 |      3.2 | -0.7 to +7.2   | 0.11  |
| hs-cTnI Abbott  | MGIP    | 7547 |      4.4 | +0.5 to +8.5   | 0.026 |
| hs-cTnI Abbott  | MGUS    | 7547 |      1.2 | -3.6 to +6.1   | 0.63  |
| hs-cTnI Siemens | MGIP    | 7400 |      0.8 | -10.0 to +12.8 | 0.89  |
| hs-cTnI Siemens | MGUS    | 7400 |     -4.6 | -15.5 to +7.7  | 0.44  |
| hs-cTnI Ortho   | MGIP    | 7552 |     -3.6 | -14.0 to +7.9  | 0.51  |
| hs-cTnI Ortho   | MGUS    | 7552 |      0.3 | -14.1 to +17.1 | 0.97  |
| NT-proBNP       | MGIP    | 7535 |      8.8 | +1.1 to +17.0  | 0.024 |
| NT-proBNP       | MGUS    | 7535 |     11.4 | +2.7 to +20.7  | 0.01  |

### C2. Mortality
| outcome       | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause     | MGIP    | 7575 |     3201 | 1.08 | 0.96–1.21 | 0.18   |
| All-cause     | MGUS    | 7575 |     3201 | 1.24 | 1.08–1.42 | 0.0036 |
| Cancer        | MGIP    | 7575 |      678 | 1.08 | 0.87–1.34 | 0.48   |
| Cancer        | MGUS    | 7575 |      678 | 1.7  | 1.24–2.33 | 0.0015 |
| Heart disease | MGIP    | 7575 |      855 | 1    | 0.82–1.21 | 0.98   |
| Heart disease | MGUS    | 7575 |      855 | 1.14 | 0.93–1.38 | 0.2    |

## D. Stricter MS-MGUS definitions (other MS-MGUS excluded; MGIP kept)

**single peak only:** MS-MGUS n = 308 (biomarker sample), 318 (mortality sample)

### D. Biomarkers — single peak only
| biomarker       | group   |    n |   % diff | 95% CI         |    p |
|:----------------|:--------|-----:|---------:|:---------------|-----:|
| hs-cTnT         | MGUS    | 6769 |     -0.1 | -7.1 to +7.4   | 0.97 |
| hs-cTnI Abbott  | MGUS    | 6772 |     -6.3 | -14.3 to +2.5  | 0.15 |
| hs-cTnI Siemens | MGUS    | 6646 |     -8.3 | -24.6 to +11.6 | 0.38 |
| hs-cTnI Ortho   | MGUS    | 6775 |    -11.8 | -32.3 to +14.8 | 0.34 |
| NT-proBNP       | MGUS    | 6762 |      5.7 | -9.5 to +23.4  | 0.47 |

### D. Mortality — single peak only
| outcome       | group   |    n |   events |   HR | 95% CI    |       p |
|:--------------|:--------|-----:|---------:|-----:|:----------|--------:|
| All-cause     | MGIP    | 6794 |     2680 | 1.08 | 0.97–1.21 | 0.15    |
| All-cause     | MGUS    | 6794 |     2680 | 1.38 | 1.18–1.62 | 0.00015 |
| Cancer        | MGIP    | 6794 |      562 | 1.07 | 0.86–1.34 | 0.52    |
| Cancer        | MGUS    | 6794 |      562 | 1.78 | 1.26–2.53 | 0.0018  |
| Heart disease | MGIP    | 6794 |      712 | 1.02 | 0.84–1.23 | 0.86    |
| Heart disease | MGUS    | 6794 |      712 | 1.42 | 1.01–1.99 | 0.043   |

**largest peak ≥0.5 g/L:** MS-MGUS n = 473 (biomarker sample), 486 (mortality sample)

### D. Biomarkers — largest peak ≥0.5 g/L
| biomarker       | group   |    n |   % diff | 95% CI         |      p |
|:----------------|:--------|-----:|---------:|:---------------|-------:|
| hs-cTnT         | MGUS    | 6932 |     -3.5 | -9.2 to +2.6   | 0.25   |
| hs-cTnI Abbott  | MGUS    | 6937 |     -3.4 | -8.9 to +2.4   | 0.24   |
| hs-cTnI Siemens | MGUS    | 6805 |     -5.1 | -15.2 to +6.1  | 0.35   |
| hs-cTnI Ortho   | MGUS    | 6938 |      3.1 | -12.6 to +21.7 | 0.71   |
| NT-proBNP       | MGUS    | 6925 |     14.1 | +3.6 to +25.8  | 0.0089 |

### D. Mortality — largest peak ≥0.5 g/L
| outcome       | group   |    n |   events |   HR | 95% CI    |     p |
|:--------------|:--------|-----:|---------:|-----:|:----------|------:|
| All-cause     | MGIP    | 6959 |     2820 | 1.09 | 0.97–1.21 | 0.15  |
| All-cause     | MGUS    | 6959 |     2820 | 1.25 | 1.04–1.51 | 0.016 |
| Cancer        | MGIP    | 6959 |      585 | 1.08 | 0.87–1.35 | 0.46  |
| Cancer        | MGUS    | 6959 |      585 | 1.58 | 1.02–2.45 | 0.04  |
| Heart disease | MGIP    | 6959 |      754 | 1.01 | 0.83–1.23 | 0.91  |
| Heart disease | MGUS    | 6959 |      754 | 1.17 | 0.91–1.50 | 0.2   |

**single peak AND ≥0.5 g/L:** MS-MGUS n = 134 (biomarker sample), 138 (mortality sample)

### D. Biomarkers — single peak AND ≥0.5 g/L
| biomarker       | group   |    n |   % diff | 95% CI         |     p |
|:----------------|:--------|-----:|---------:|:---------------|------:|
| hs-cTnT         | MGUS    | 6595 |     -3.5 | -13.6 to +7.8  | 0.52  |
| hs-cTnI Abbott  | MGUS    | 6599 |    -10.8 | -17.5 to -3.6  | 0.005 |
| hs-cTnI Siemens | MGUS    | 6476 |      1.5 | -15.1 to +21.3 | 0.87  |
| hs-cTnI Ortho   | MGUS    | 6601 |      4.1 | -22.9 to +40.7 | 0.79  |
| NT-proBNP       | MGUS    | 6588 |      0.3 | -14.9 to +18.1 | 0.97  |

### D. Mortality — single peak AND ≥0.5 g/L
| outcome       | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause     | MGIP    | 6620 |     2579 | 1.08 | 0.97–1.21 | 0.17   |
| All-cause     | MGUS    | 6620 |     2579 | 1.49 | 1.14–1.94 | 0.0048 |
| Cancer        | MGIP    | 6620 |      534 | 1.08 | 0.86–1.34 | 0.5    |
| Cancer        | MGUS    | 6620 |      534 | 1.59 | 0.96–2.63 | 0.072  |
| Heart disease | MGIP    | 6620 |      685 | 1.01 | 0.83–1.23 | 0.9    |
| Heart disease | MGUS    | 6620 |      685 | 1.72 | 1.00–2.96 | 0.049  |

### D2. Single-peak MS-MGUS — Model 3 (+ ln NT-proBNP, ln hs-cTnT)
| outcome       | group   |    n |   events |   HR | 95% CI    |      p |
|:--------------|:--------|-----:|---------:|-----:|:----------|-------:|
| All-cause     | MGIP    | 6747 |     2666 | 1.07 | 0.96–1.20 | 0.21   |
| All-cause     | MGUS    | 6747 |     2666 | 1.33 | 1.11–1.60 | 0.0033 |
| Cancer        | MGIP    | 6747 |      560 | 1.06 | 0.85–1.31 | 0.59   |
| Cancer        | MGUS    | 6747 |      560 | 1.71 | 1.20–2.44 | 0.0037 |
| Heart disease | MGIP    | 6747 |      709 | 1.01 | 0.84–1.21 | 0.91   |
| Heart disease | MGUS    | 6747 |      709 | 1.35 | 0.95–1.93 | 0.094  |

### D3. Single-peak MS-MGUS — Model 2 + lifestyle
| outcome       | group   |    n |   events |   HR | 95% CI    |       p |
|:--------------|:--------|-----:|---------:|-----:|:----------|--------:|
| All-cause     | MGIP    | 6558 |     2514 | 1.04 | 0.93–1.17 | 0.45    |
| All-cause     | MGUS    | 6558 |     2514 | 1.36 | 1.15–1.62 | 0.00059 |
| Cancer        | MGIP    | 6558 |      533 | 1.03 | 0.82–1.29 | 0.81    |
| Cancer        | MGUS    | 6558 |      533 | 1.75 | 1.23–2.48 | 0.0024  |
| Heart disease | MGIP    | 6558 |      662 | 0.99 | 0.74–1.33 | 0.95    |
| Heart disease | MGUS    | 6558 |      662 | 1.42 | 0.96–2.12 | 0.081   |

### D4. Multi-peak MS-MGUS only (single-peak excluded) — Model 2
| outcome       | group   |    n |   events |   HR | 95% CI    |     p |
|:--------------|:--------|-----:|---------:|-----:|:----------|------:|
| All-cause     | MGIP    | 7257 |     3024 | 1.09 | 0.97–1.22 | 0.13  |
| All-cause     | MGUS    | 7257 |     3024 | 1.15 | 0.98–1.35 | 0.094 |
| Cancer        | MGIP    | 7257 |      630 | 1.09 | 0.87–1.35 | 0.44  |
| Cancer        | MGUS    | 7257 |      630 | 1.64 | 1.12–2.39 | 0.013 |
| Heart disease | MGIP    | 7257 |      810 | 1.01 | 0.83–1.22 | 0.95  |
| Heart disease | MGUS    | 7257 |      810 | 1.01 | 0.82–1.23 | 0.94  |

### D5. Single- vs multi-peak MS-MGUS in one model (Model 2) with heterogeneity test
| outcome       | HR single-peak   | HR multi-peak    | ratio of HRs     |   p heterogeneity |
|:--------------|:-----------------|:-----------------|:-----------------|------------------:|
| All-cause     | 1.38 (1.18–1.61) | 1.15 (0.98–1.36) | 1.19 (0.99–1.45) |             0.069 |
| Cancer        | 1.77 (1.24–2.52) | 1.62 (1.11–2.37) | 1.10 (0.72–1.67) |             0.67  |
| Heart disease | 1.41 (1.00–1.98) | 1.02 (0.83–1.25) | 1.38 (0.96–1.97) |             0.082 |

## E. Inter-assay ratios, MS-MGUS (and MGIP) vs MS-negative, survey-weighted
| pair                   | subset      | model                | group   |    n |   n group |   % diff | 95% CI         |       p |   q (BH, 6 pairs) |
|:-----------------------|:------------|:---------------------|:--------|-----:|----------:|---------:|:---------------|--------:|------------------:|
| TnI Abbott/TnT Roche   | all >0      | standard             | MGIP    | 7486 |      2604 |      5.8 | +1.7 to +10.1  | 0.0064  |            0.038  |
| TnI Abbott/TnT Roche   | all >0      | standard             | MGUS    | 7486 |      1070 |     -2.3 | -7.2 to +2.8   | 0.36    |            0.52   |
| TnI Abbott/TnT Roche   | all >0      | + mean log conc      | MGIP    | 7486 |      2604 |      5.1 | +0.9 to +9.5   | 0.017   |            0.1    |
| TnI Abbott/TnT Roche   | all >0      | + mean log conc      | MGUS    | 7486 |      1070 |     -2.4 | -7.3 to +2.8   | 0.35    |            0.52   |
| TnI Abbott/TnT Roche   | all >0      | IgG-dominant MS-MGUS | MGUS    | 7186 |       770 |     -1.1 | -6.8 to +5.0   | 0.71    |            0.77   |
| TnI Abbott/TnT Roche   | both ≥LoQ   | standard             | MGIP    | 3492 |      1342 |      4.3 | -1.3 to +10.3  | 0.13    |            0.22   |
| TnI Abbott/TnT Roche   | both ≥LoQ   | standard             | MGUS    | 3492 |       697 |     -2.8 | -8.4 to +3.2   | 0.35    |            0.52   |
| TnI Abbott/TnT Roche   | both ≥LoQ   | + mean log conc      | MGIP    | 3492 |      1342 |      3.5 | -1.7 to +9.0   | 0.19    |            0.37   |
| TnI Abbott/TnT Roche   | both ≥LoQ   | + mean log conc      | MGUS    | 3492 |       697 |     -2.4 | -8.5 to +4.1   | 0.45    |            0.64   |
| TnI Abbott/TnT Roche   | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 3292 |       497 |     -3.7 | -9.5 to +2.5   | 0.23    |            0.32   |
| TnI Abbott/TnT Roche   | both ≥2×LoQ | standard             | MGIP    | 1208 |       471 |      8.5 | -3.0 to +21.3  | 0.15    |            0.3    |
| TnI Abbott/TnT Roche   | both ≥2×LoQ | standard             | MGUS    | 1208 |       311 |      0.2 | -10.2 to +11.9 | 0.97    |            0.97   |
| TnI Abbott/TnT Roche   | both ≥2×LoQ | + mean log conc      | MGIP    | 1208 |       471 |      7.1 | -2.4 to +17.6  | 0.14    |            0.28   |
| TnI Abbott/TnT Roche   | both ≥2×LoQ | + mean log conc      | MGUS    | 1208 |       311 |      0.3 | -11.1 to +13.0 | 0.97    |            0.97   |
| TnI Abbott/TnT Roche   | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1121 |       224 |     -1.1 | -12.2 to +11.4 | 0.85    |            0.85   |
| TnI Siemens/TnT Roche  | all >0      | standard             | MGIP    | 7165 |      2498 |      0.8 | -6.0 to +8.0   | 0.82    |            0.92   |
| TnI Siemens/TnT Roche  | all >0      | standard             | MGUS    | 7165 |      1039 |    -11.2 | -16.5 to -5.5  | 0.00036 |            0.0022 |
| TnI Siemens/TnT Roche  | all >0      | + mean log conc      | MGIP    | 7165 |      2498 |      2.3 | -2.6 to +7.3   | 0.36    |            0.43   |
| TnI Siemens/TnT Roche  | all >0      | + mean log conc      | MGUS    | 7165 |      1039 |     -7.1 | -11.4 to -2.6  | 0.0033  |            0.02   |
| TnI Siemens/TnT Roche  | all >0      | IgG-dominant MS-MGUS | MGUS    | 6869 |       743 |    -12.1 | -18.6 to -5.0  | 0.0016  |            0.0097 |
| TnI Siemens/TnT Roche  | both ≥LoQ   | standard             | MGIP    | 3816 |      1430 |      5.4 | -1.7 to +12.9  | 0.13    |            0.22   |
| TnI Siemens/TnT Roche  | both ≥LoQ   | standard             | MGUS    | 3816 |       718 |     -3.4 | -9.7 to +3.4   | 0.31    |            0.52   |
| TnI Siemens/TnT Roche  | both ≥LoQ   | + mean log conc      | MGIP    | 3816 |      1430 |      1.8 | -3.1 to +7.0   | 0.47    |            0.7    |
| TnI Siemens/TnT Roche  | both ≥LoQ   | + mean log conc      | MGUS    | 3816 |       718 |     -4.3 | -10.5 to +2.4  | 0.2     |            0.4    |
| TnI Siemens/TnT Roche  | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 3601 |       503 |     -4.3 | -11.6 to +3.5  | 0.27    |            0.32   |
| TnI Siemens/TnT Roche  | both ≥2×LoQ | standard             | MGIP    | 1417 |       545 |     11.1 | -2.2 to +26.3  | 0.1     |            0.3    |
| TnI Siemens/TnT Roche  | both ≥2×LoQ | standard             | MGUS    | 1417 |       354 |     -6.4 | -18.7 to +7.9  | 0.35    |            0.53   |
| TnI Siemens/TnT Roche  | both ≥2×LoQ | + mean log conc      | MGIP    | 1417 |       545 |      7.1 | -2.0 to +16.9  | 0.13    |            0.28   |
| TnI Siemens/TnT Roche  | both ≥2×LoQ | + mean log conc      | MGUS    | 1417 |       354 |     -4.8 | -16.2 to +8.3  | 0.45    |            0.7    |
| TnI Siemens/TnT Roche  | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1318 |       255 |     -7.2 | -21.3 to +9.3  | 0.36    |            0.73   |
| TnI Ortho/TnT Roche    | all >0      | standard             | MGIP    | 6845 |      2416 |      0.7 | -6.6 to +8.5   | 0.85    |            0.92   |
| TnI Ortho/TnT Roche    | all >0      | standard             | MGUS    | 6845 |      1011 |      3.1 | -6.4 to +13.5  | 0.53    |            0.53   |
| TnI Ortho/TnT Roche    | all >0      | + mean log conc      | MGIP    | 6845 |      2416 |      2.9 | -1.8 to +7.8   | 0.22    |            0.33   |
| TnI Ortho/TnT Roche    | all >0      | + mean log conc      | MGUS    | 6845 |      1011 |     -0.1 | -7.1 to +7.5   | 0.99    |            0.99   |
| TnI Ortho/TnT Roche    | all >0      | IgG-dominant MS-MGUS | MGUS    | 6562 |       728 |     -1.5 | -11.6 to +9.7  | 0.77    |            0.77   |
| TnI Ortho/TnT Roche    | both ≥LoQ   | standard             | MGIP    | 2558 |       982 |      0.2 | -5.6 to +6.4   | 0.94    |            0.94   |
| TnI Ortho/TnT Roche    | both ≥LoQ   | standard             | MGUS    | 2558 |       549 |     -2.6 | -9.4 to +4.8   | 0.47    |            0.57   |
| TnI Ortho/TnT Roche    | both ≥LoQ   | + mean log conc      | MGIP    | 2558 |       982 |      0.8 | -4.5 to +6.4   | 0.76    |            0.83   |
| TnI Ortho/TnT Roche    | both ≥LoQ   | + mean log conc      | MGUS    | 2558 |       549 |     -1.9 | -8.6 to +5.3   | 0.59    |            0.64   |
| TnI Ortho/TnT Roche    | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 2395 |       386 |     -6.8 | -14.0 to +1.0  | 0.086   |            0.21   |
| TnI Ortho/TnT Roche    | both ≥2×LoQ | standard             | MGIP    | 1093 |       417 |      2.9 | -7.4 to +14.5  | 0.58    |            0.58   |
| TnI Ortho/TnT Roche    | both ≥2×LoQ | standard             | MGUS    | 1093 |       280 |      5.5 | -5.3 to +17.6  | 0.32    |            0.53   |
| TnI Ortho/TnT Roche    | both ≥2×LoQ | + mean log conc      | MGIP    | 1093 |       417 |      3.7 | -5.3 to +13.6  | 0.42    |            0.51   |
| TnI Ortho/TnT Roche    | both ≥2×LoQ | + mean log conc      | MGUS    | 1093 |       280 |      3.7 | -6.2 to +14.7  | 0.47    |            0.7    |
| TnI Ortho/TnT Roche    | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1010 |       197 |      2.3 | -7.0 to +12.6  | 0.63    |            0.8    |
| TnI Abbott/TnI Siemens | all >0      | standard             | MGIP    | 7145 |      2491 |      4.5 | -2.4 to +12.0  | 0.2     |            0.41   |
| TnI Abbott/TnI Siemens | all >0      | standard             | MGUS    | 7145 |      1036 |      9.5 | +1.6 to +18.1  | 0.019   |            0.038  |
| TnI Abbott/TnI Siemens | all >0      | + mean log conc      | MGIP    | 7145 |      2491 |      5   | -0.8 to +11.1  | 0.092   |            0.18   |
| TnI Abbott/TnI Siemens | all >0      | + mean log conc      | MGUS    | 7145 |      1036 |      6.9 | +0.0 to +14.2  | 0.05    |            0.099  |
| TnI Abbott/TnI Siemens | all >0      | IgG-dominant MS-MGUS | MGUS    | 6851 |       742 |     11.7 | +2.8 to +21.5  | 0.01    |            0.031  |
| TnI Abbott/TnI Siemens | both ≥LoQ   | standard             | MGIP    | 3707 |      1398 |     -1.8 | -6.2 to +2.7   | 0.41    |            0.49   |
| TnI Abbott/TnI Siemens | both ≥LoQ   | standard             | MGUS    | 3707 |       681 |      5.8 | +0.7 to +11.2  | 0.026   |            0.15   |
| TnI Abbott/TnI Siemens | both ≥LoQ   | + mean log conc      | MGIP    | 3707 |      1398 |     -0.4 | -4.0 to +3.4   | 0.83    |            0.83   |
| TnI Abbott/TnI Siemens | both ≥LoQ   | + mean log conc      | MGUS    | 3707 |       681 |      5.3 | +0.7 to +10.1  | 0.024   |            0.15   |
| TnI Abbott/TnI Siemens | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 3515 |       489 |      5.1 | -0.7 to +11.3  | 0.085   |            0.21   |
| TnI Abbott/TnI Siemens | both ≥2×LoQ | standard             | MGIP    | 1667 |       645 |     -2.2 | -8.9 to +4.9   | 0.52    |            0.58   |
| TnI Abbott/TnI Siemens | both ≥2×LoQ | standard             | MGUS    | 1667 |       351 |     11.9 | +2.8 to +21.9  | 0.011   |            0.066  |
| TnI Abbott/TnI Siemens | both ≥2×LoQ | + mean log conc      | MGIP    | 1667 |       645 |     -0.6 | -6.7 to +5.8   | 0.84    |            0.84   |
| TnI Abbott/TnI Siemens | both ≥2×LoQ | + mean log conc      | MGUS    | 1667 |       351 |     11.3 | +3.1 to +20.1  | 0.0073  |            0.044  |
| TnI Abbott/TnI Siemens | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1565 |       249 |     10.5 | +1.0 to +21.0  | 0.031   |            0.18   |
| TnI Abbott/TnI Ortho   | all >0      | standard             | MGIP    | 6846 |      2414 |      6.5 | -1.6 to +15.3  | 0.12    |            0.35   |
| TnI Abbott/TnI Ortho   | all >0      | standard             | MGUS    | 6846 |      1012 |     -3.5 | -11.9 to +5.7  | 0.43    |            0.52   |
| TnI Abbott/TnI Ortho   | all >0      | + mean log conc      | MGIP    | 6846 |      2414 |      7.2 | +0.4 to +14.5  | 0.038   |            0.11   |
| TnI Abbott/TnI Ortho   | all >0      | + mean log conc      | MGUS    | 6846 |      1012 |     -2   | -9.3 to +5.8   | 0.6     |            0.72   |
| TnI Abbott/TnI Ortho   | all >0      | IgG-dominant MS-MGUS | MGUS    | 6565 |       731 |      2   | -8.6 to +13.8  | 0.71    |            0.77   |
| TnI Abbott/TnI Ortho   | both ≥LoQ   | standard             | MGIP    | 2605 |       995 |      4.7 | -0.9 to +10.7  | 0.1     |            0.22   |
| TnI Abbott/TnI Ortho   | both ≥LoQ   | standard             | MGUS    | 2605 |       546 |      1.3 | -4.6 to +7.6   | 0.66    |            0.66   |
| TnI Abbott/TnI Ortho   | both ≥LoQ   | + mean log conc      | MGIP    | 2605 |       995 |      4.9 | -0.8 to +10.9  | 0.091   |            0.37   |
| TnI Abbott/TnI Ortho   | both ≥LoQ   | + mean log conc      | MGUS    | 2605 |       546 |      1.4 | -4.4 to +7.6   | 0.64    |            0.64   |
| TnI Abbott/TnI Ortho   | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 2449 |       390 |      5.8 | -1.2 to +13.3  | 0.11    |            0.21   |
| TnI Abbott/TnI Ortho   | both ≥2×LoQ | standard             | MGIP    | 1273 |       486 |      6.7 | -0.8 to +14.7  | 0.08    |            0.3    |
| TnI Abbott/TnI Ortho   | both ≥2×LoQ | standard             | MGUS    | 1273 |       298 |     -2.5 | -10.6 to +6.2  | 0.55    |            0.66   |
| TnI Abbott/TnI Ortho   | both ≥2×LoQ | + mean log conc      | MGIP    | 1273 |       486 |      6.8 | -0.8 to +15.0  | 0.078   |            0.28   |
| TnI Abbott/TnI Ortho   | both ≥2×LoQ | + mean log conc      | MGUS    | 1273 |       298 |     -2.2 | -10.1 to +6.5  | 0.61    |            0.73   |
| TnI Abbott/TnI Ortho   | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1183 |       208 |      1.7 | -6.1 to +10.2  | 0.67    |            0.8    |
| TnI Siemens/TnI Ortho  | all >0      | standard             | MGIP    | 6597 |      2326 |     -0.5 | -9.3 to +9.2   | 0.92    |            0.92   |
| TnI Siemens/TnI Ortho  | all >0      | standard             | MGUS    | 6597 |       987 |    -13.3 | -22.3 to -3.3  | 0.012   |            0.035  |
| TnI Siemens/TnI Ortho  | all >0      | + mean log conc      | MGIP    | 6597 |      2326 |     -0.6 | -9.5 to +9.1   | 0.89    |            0.89   |
| TnI Siemens/TnI Ortho  | all >0      | + mean log conc      | MGUS    | 6597 |       987 |    -13.7 | -22.6 to -3.7  | 0.0097  |            0.029  |
| TnI Siemens/TnI Ortho  | all >0      | IgG-dominant MS-MGUS | MGUS    | 6318 |       708 |    -10   | -20.4 to +1.8  | 0.092   |            0.18   |
| TnI Siemens/TnI Ortho  | both ≥LoQ   | standard             | MGIP    | 2587 |       980 |      5.5 | -1.9 to +13.3  | 0.15    |            0.22   |
| TnI Siemens/TnI Ortho  | both ≥LoQ   | standard             | MGUS    | 2587 |       538 |     -4.7 | -11.2 to +2.4  | 0.19    |            0.52   |
| TnI Siemens/TnI Ortho  | both ≥LoQ   | + mean log conc      | MGIP    | 2587 |       980 |      5.1 | -1.7 to +12.4  | 0.14    |            0.37   |
| TnI Siemens/TnI Ortho  | both ≥LoQ   | + mean log conc      | MGUS    | 2587 |       538 |     -4.4 | -10.9 to +2.5  | 0.2     |            0.4    |
| TnI Siemens/TnI Ortho  | both ≥LoQ   | IgG-dominant MS-MGUS | MGUS    | 2428 |       379 |      0.2 | -7.2 to +8.1   | 0.96    |            0.96   |
| TnI Siemens/TnI Ortho  | both ≥2×LoQ | standard             | MGIP    | 1348 |       513 |      3.8 | -5.0 to +13.4  | 0.4     |            0.58   |
| TnI Siemens/TnI Ortho  | both ≥2×LoQ | standard             | MGUS    | 1348 |       309 |    -10   | -19.3 to +0.4  | 0.058   |            0.17   |
| TnI Siemens/TnI Ortho  | both ≥2×LoQ | + mean log conc      | MGIP    | 1348 |       513 |      3.7 | -4.5 to +12.6  | 0.38    |            0.51   |
| TnI Siemens/TnI Ortho  | both ≥2×LoQ | + mean log conc      | MGUS    | 1348 |       309 |    -10.3 | -19.5 to +0.0  | 0.051   |            0.15   |
| TnI Siemens/TnI Ortho  | both ≥2×LoQ | IgG-dominant MS-MGUS | MGUS    | 1253 |       214 |     -6.1 | -15.7 to +4.5  | 0.24    |            0.72   |

## F. Analytically discordant hs-cTnI (Kavsak & Ma 2024): Ortho/Abbott AND Ortho/Siemens fold difference <0.33 or >2.0, each with ≥1 assay of the pair >10 ng/L (reproduces 1.30% in all 19 026 SSTROP_A samples)
| group                    |    n |   discordant n |   weighted % |   n with any hs-cTnI >10 |   % of those >10 (unweighted) |
|:-------------------------|-----:|---------------:|-------------:|-------------------------:|------------------------------:|
| Negative                 | 3753 |             82 |         1.43 |                      550 |                          14.9 |
| MGIP                     | 2555 |             64 |         2.07 |                      485 |                          13.2 |
| MGUS                     | 1049 |             22 |         1.23 |                      266 |                           8.3 |
| MS-MGUS IgG-dominant     |  752 |             15 |         1.34 |                      191 |                           7.9 |
| MS-MGUS IgA/IgM-dominant |  297 |              7 |         0.96 |                       75 |                           9.3 |
| MS-MGUS ≥0.5 g/L         |  460 |             11 |         1.69 |                      121 |                           9.1 |

Adjusted difference in discordance probability (percentage points, linear probability model, Model 2 covariates):
- MGIP: +0.40 (-0.43 to +1.23), p=0.33
- MGUS: -0.80 (-1.71 to +0.11), p=0.082

## G. Light chain of the dominant peak (unweighted n)
| grp      |   kappa |   lambda |   not reported |
|:---------|--------:|---------:|---------------:|
| Negative |      83 |      239 |           3646 |
| MGIP     |      81 |      183 |           2447 |
| MGUS     |     405 |      397 |            310 |