# Step 6 · IPW, Fine–Gray, negative-group sensitivity

## 6a. Inclusion model
SSMGMS records age ≥40: 9145; included in complete-case analytic sample: 7520 (82.2%).
Logistic model: age, age², sex, race/ethnicity, cycle, HTN, DM, CVD, ln creatinine (+ missing indicator). Odds ratios for inclusion:
|              |    OR |    lo |      hi |     p |
|:-------------|------:|------:|--------:|------:|
| C(race)[T.2] | 1.556 | 1.077 |   2.248 | 0.018 |
| C(race)[T.3] | 1.645 | 1.391 |   1.946 | 0     |
| C(race)[T.4] | 1.068 | 0.875 |   1.304 | 0.517 |
| C(race)[T.5] | 0.863 | 0.603 |   1.236 | 0.422 |
| C(cyc)[T.2]  | 1.832 | 1.561 |   2.15  | 0     |
| C(cyc)[T.3]  | 2.547 | 2.141 |   3.03  | 0     |
| age          | 1.045 | 0.995 |   1.099 | 0.079 |
| I(age ** 2)  | 1     | 0.999 |   1     | 0.123 |
| female       | 0.953 | 0.824 |   1.103 | 0.519 |
| htn          | 0.988 | 0.855 |   1.14  | 0.866 |
| dm           | 1.248 | 1.017 |   1.53  | 0.034 |
| cvd          | 0.894 | 0.735 |   1.087 | 0.261 |
| lncr         | 0.811 | 0.648 |   1.016 | 0.068 |
| cr_miss      | 0     | 0     | inf     | 0.998 |
Stabilised IPW: median 0.98, range 0.92–1.17 (truncated at 99th pct).

## 6b. Biomarker models: IPW and negative-group split
Truly negative (0 peaks): 3207; negative with sub-LLoQ peaks: 767.
| biomarker         | weights       | reference                   | group       |   % diff | 95% CI         |     p |
|:------------------|:--------------|:----------------------------|:------------|---------:|:---------------|------:|
| hs-cTnT (Roche)   | survey weight | vs all negative             | MGIP        |     -1.5 | -4.7 to +1.7   | 0.35  |
| hs-cTnT (Roche)   | survey weight | vs all negative             | MGUS        |      1.6 | -2.3 to +5.7   | 0.42  |
| hs-cTnT (Roche)   | survey × IPW  | vs all negative             | MGIP        |     -1.6 | -4.8 to +1.8   | 0.35  |
| hs-cTnT (Roche)   | survey × IPW  | vs all negative             | MGUS        |      1.5 | -2.4 to +5.6   | 0.45  |
| hs-cTnT (Roche)   | survey weight | vs truly negative (0 peaks) | Neg_subLLoQ |     -0.2 | -4.6 to +4.3   | 0.92  |
| hs-cTnT (Roche)   | survey weight | vs truly negative (0 peaks) | MGIP        |     -1.6 | -5.0 to +2.0   | 0.37  |
| hs-cTnT (Roche)   | survey weight | vs truly negative (0 peaks) | MGUS        |      1.6 | -2.6 to +5.9   | 0.47  |
| hs-cTnI (Abbott)  | survey weight | vs all negative             | MGIP        |      4.1 | +0.1 to +8.2   | 0.043 |
| hs-cTnI (Abbott)  | survey weight | vs all negative             | MGUS        |     -0.2 | -5.1 to +5.0   | 0.93  |
| hs-cTnI (Abbott)  | survey × IPW  | vs all negative             | MGIP        |      4.2 | +0.3 to +8.3   | 0.036 |
| hs-cTnI (Abbott)  | survey × IPW  | vs all negative             | MGUS        |     -0.3 | -5.2 to +4.9   | 0.91  |
| hs-cTnI (Abbott)  | survey weight | vs truly negative (0 peaks) | Neg_subLLoQ |     -0   | -6.4 to +6.9   | 1     |
| hs-cTnI (Abbott)  | survey weight | vs truly negative (0 peaks) | MGIP        |      4.1 | -0.3 to +8.6   | 0.068 |
| hs-cTnI (Abbott)  | survey weight | vs truly negative (0 peaks) | MGUS        |     -0.2 | -5.7 to +5.6   | 0.94  |
| hs-cTnI (Siemens) | survey weight | vs all negative             | MGIP        |      0.5 | -10.2 to +12.4 | 0.93  |
| hs-cTnI (Siemens) | survey weight | vs all negative             | MGUS        |     -6.1 | -16.7 to +5.9  | 0.3   |
| hs-cTnI (Siemens) | survey × IPW  | vs all negative             | MGIP        |      0.6 | -10.1 to +12.5 | 0.92  |
| hs-cTnI (Siemens) | survey × IPW  | vs all negative             | MGUS        |     -6.4 | -17.1 to +5.5  | 0.27  |
| hs-cTnI (Siemens) | survey weight | vs truly negative (0 peaks) | Neg_subLLoQ |     -7.6 | -24.3 to +12.8 | 0.43  |
| hs-cTnI (Siemens) | survey weight | vs truly negative (0 peaks) | MGIP        |     -1   | -12.3 to +11.9 | 0.87  |
| hs-cTnI (Siemens) | survey weight | vs truly negative (0 peaks) | MGUS        |     -7.5 | -18.2 to +4.5  | 0.2   |
| hs-cTnI (Ortho)   | survey weight | vs all negative             | MGIP        |     -4.2 | -14.4 to +7.3  | 0.45  |
| hs-cTnI (Ortho)   | survey weight | vs all negative             | MGUS        |     -2   | -15.8 to +14.1 | 0.79  |
| hs-cTnI (Ortho)   | survey × IPW  | vs all negative             | MGIP        |     -4.1 | -14.3 to +7.4  | 0.46  |
| hs-cTnI (Ortho)   | survey × IPW  | vs all negative             | MGUS        |     -2.3 | -16.3 to +14.0 | 0.76  |
| hs-cTnI (Ortho)   | survey weight | vs truly negative (0 peaks) | Neg_subLLoQ |     24.7 | +2.6 to +51.6  | 0.028 |
| hs-cTnI (Ortho)   | survey weight | vs truly negative (0 peaks) | MGIP        |     -0.2 | -12.0 to +13.2 | 0.97  |
| hs-cTnI (Ortho)   | survey weight | vs truly negative (0 peaks) | MGUS        |      2.4 | -13.4 to +21.2 | 0.77  |
| NT-proBNP         | survey weight | vs all negative             | MGIP        |      8.3 | +0.7 to +16.3  | 0.031 |
| NT-proBNP         | survey weight | vs all negative             | MGUS        |      8.7 | +0.8 to +17.2  | 0.031 |
| NT-proBNP         | survey × IPW  | vs all negative             | MGIP        |      8.4 | +0.7 to +16.6  | 0.032 |
| NT-proBNP         | survey × IPW  | vs all negative             | MGUS        |      8.6 | +0.6 to +17.3  | 0.035 |
| NT-proBNP         | survey weight | vs truly negative (0 peaks) | Neg_subLLoQ |     -2.8 | -12.5 to +8.0  | 0.59  |
| NT-proBNP         | survey weight | vs truly negative (0 peaks) | MGIP        |      7.7 | +0.5 to +15.4  | 0.036 |
| NT-proBNP         | survey weight | vs truly negative (0 peaks) | MGUS        |      8.1 | -0.1 to +17.0  | 0.054 |

## 6c. Mortality: Fine–Gray, IPW, negative split
n=7565; events: heart 855, cancer 678, other 1664. Adjusted as M2; robust SE clustered on stratum×PSU.
| outcome             | model                        | weights       | term   |   HR | 95% CI    |       p |
|:--------------------|:-----------------------------|:--------------|:-------|-----:|:----------|--------:|
| Malignant neoplasms | Fine–Gray sHR                | survey weight | MGIP   | 1.06 | 0.85–1.33 | 0.61    |
| Malignant neoplasms | Fine–Gray sHR                | survey weight | MGUS   | 1.58 | 1.17–2.13 | 0.0025  |
| Malignant neoplasms | Fine–Gray sHR                | survey × IPW  | MGIP   | 1.06 | 0.84–1.32 | 0.64    |
| Malignant neoplasms | Fine–Gray sHR                | survey × IPW  | MGUS   | 1.58 | 1.17–2.12 | 0.0025  |
| Malignant neoplasms | cause-specific HR            | survey × IPW  | MGIP   | 1.08 | 0.88–1.33 | 0.47    |
| Malignant neoplasms | cause-specific HR            | survey × IPW  | MGUS   | 1.66 | 1.27–2.16 | 0.00018 |
| Heart disease       | Fine–Gray sHR                | survey weight | MGIP   | 0.97 | 0.77–1.22 | 0.78    |
| Heart disease       | Fine–Gray sHR                | survey weight | MGUS   | 1.02 | 0.77–1.36 | 0.88    |
| Heart disease       | Fine–Gray sHR                | survey × IPW  | MGIP   | 0.98 | 0.78–1.23 | 0.84    |
| Heart disease       | Fine–Gray sHR                | survey × IPW  | MGUS   | 1.02 | 0.76–1.36 | 0.91    |
| Heart disease       | cause-specific HR            | survey × IPW  | MGIP   | 1.02 | 0.84–1.25 | 0.82    |
| Heart disease       | cause-specific HR            | survey × IPW  | MGUS   | 1.11 | 0.88–1.39 | 0.37    |
| All-cause           | Cox HR                       | survey × IPW  | MGIP   | 1.09 | 0.98–1.21 | 0.099   |
| All-cause           | Cox HR                       | survey × IPW  | MGUS   | 1.21 | 1.07–1.36 | 0.0029  |
| All-cause           | Cox HR, ref = truly negative | survey weight | NEGsub | 0.93 | 0.80–1.08 | 0.34    |
| All-cause           | Cox HR, ref = truly negative | survey weight | MGIP   | 1.07 | 0.96–1.20 | 0.22    |
| All-cause           | Cox HR, ref = truly negative | survey weight | MGUS   | 1.19 | 1.05–1.35 | 0.0067  |
| Malignant neoplasms | Cox HR, ref = truly negative | survey weight | NEGsub | 0.92 | 0.66–1.28 | 0.63    |
| Malignant neoplasms | Cox HR, ref = truly negative | survey weight | MGIP   | 1.06 | 0.84–1.35 | 0.6     |
| Malignant neoplasms | Cox HR, ref = truly negative | survey weight | MGUS   | 1.63 | 1.23–2.16 | 0.00065 |