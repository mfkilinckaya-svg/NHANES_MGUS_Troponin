# Step 2 · discordance restricted to quantifiable results (comment code 0 in both assays)

Comment-code distribution (MS cohort):
- cTnT Roche: {0.0: 7315, 1.0: 412, nan: 59, 2.0: 20}; min value with code 0 = 3.0
- cTnI Abbott: {0.0: 5614, 1.0: 2140, nan: 52}; min value with code 0 = 1.7000000000000002
- cTnI Siemens: {0.0: 5056, 1.0: 2538, nan: 204, 2.0: 8}; min value with code 0 = 2.5
- cTnI Ortho: {0.0: 5499, 1.0: 2256, nan: 48, 2.0: 3}; min value with code 0 = 0.39

| ratio                      | subset                 | exposure   |    n |   n MGUS |   % diff vs Neg | 95% CI        |       p |
|:---------------------------|:-----------------------|:-----------|-----:|---------:|----------------:|:--------------|--------:|
| cTnI Abbott / cTnT Roche   | all >0                 | MGIP       | 7486 |     1100 |             3.9 | +0.5 to +7.4  | 0.023   |
| cTnI Abbott / cTnT Roche   | all >0                 | MGUS       | 7486 |     1100 |             1   | -3.6 to +5.8  | 0.68    |
| cTnI Abbott / cTnT Roche   | all >0                 | igg_mg     | 7486 |     1100 |             3.8 | -0.9 to +8.7  | 0.12    |
| cTnI Abbott / cTnT Roche   | all >0                 | oth_mg     | 7486 |     1100 |             2.9 | -0.5 to +6.4  | 0.092   |
| cTnI Abbott / cTnT Roche   | both code 0            | MGIP       | 5310 |      910 |             2.6 | -0.9 to +6.3  | 0.15    |
| cTnI Abbott / cTnT Roche   | both code 0            | MGUS       | 5310 |      910 |             1.4 | -3.4 to +6.5  | 0.57    |
| cTnI Abbott / cTnT Roche   | both code 0            | igg_mg     | 5310 |      910 |             2.6 | -2.2 to +7.6  | 0.29    |
| cTnI Abbott / cTnT Roche   | both code 0            | oth_mg     | 5310 |      910 |             2.1 | -1.4 to +5.8  | 0.24    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | MGIP       | 5310 |      910 |             2.6 | -0.9 to +6.3  | 0.15    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | MGUS       | 5310 |      910 |             1.4 | -3.4 to +6.5  | 0.57    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | igg_mg     | 5310 |      910 |             2.6 | -2.2 to +7.6  | 0.29    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | oth_mg     | 5310 |      910 |             2.1 | -1.4 to +5.8  | 0.24    |
| cTnI Siemens / cTnT Roche  | all >0                 | MGIP       | 7165 |     1067 |            -0.7 | -5.3 to +4.1  | 0.77    |
| cTnI Siemens / cTnT Roche  | all >0                 | MGUS       | 7165 |     1067 |            -7.1 | -12.8 to -1.0 | 0.023   |
| cTnI Siemens / cTnT Roche  | all >0                 | igg_mg     | 7165 |     1067 |            -5.2 | -11.1 to +1.2 | 0.11    |
| cTnI Siemens / cTnT Roche  | all >0                 | oth_mg     | 7165 |     1067 |            -1.5 | -6.0 to +3.3  | 0.53    |
| cTnI Siemens / cTnT Roche  | both code 0            | MGIP       | 4809 |      818 |             2.2 | -2.6 to +7.2  | 0.37    |
| cTnI Siemens / cTnT Roche  | both code 0            | MGUS       | 4809 |      818 |            -2.7 | -8.5 to +3.4  | 0.37    |
| cTnI Siemens / cTnT Roche  | both code 0            | igg_mg     | 4809 |      818 |            -2   | -7.9 to +4.3  | 0.52    |
| cTnI Siemens / cTnT Roche  | both code 0            | oth_mg     | 4809 |      818 |             1.8 | -2.9 to +6.7  | 0.46    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | MGIP       | 4809 |      818 |             2.2 | -2.6 to +7.2  | 0.37    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | MGUS       | 4809 |      818 |            -2.7 | -8.5 to +3.4  | 0.37    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | igg_mg     | 4809 |      818 |            -2   | -7.9 to +4.3  | 0.52    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | oth_mg     | 4809 |      818 |             1.8 | -2.9 to +6.7  | 0.46    |
| cTnI Ortho / cTnT Roche    | all >0                 | MGIP       | 6845 |     1042 |             1.1 | -3.8 to +6.2  | 0.67    |
| cTnI Ortho / cTnT Roche    | all >0                 | MGUS       | 6845 |     1042 |             8   | +1.1 to +15.4 | 0.022   |
| cTnI Ortho / cTnT Roche    | all >0                 | igg_mg     | 6845 |     1042 |             6.2 | -0.8 to +13.6 | 0.082   |
| cTnI Ortho / cTnT Roche    | all >0                 | oth_mg     | 6845 |     1042 |             1.8 | -3.1 to +6.9  | 0.49    |
| cTnI Ortho / cTnT Roche    | both code 0            | MGIP       | 5217 |      900 |            -0.6 | -4.8 to +3.7  | 0.77    |
| cTnI Ortho / cTnT Roche    | both code 0            | MGUS       | 5217 |      900 |             2.9 | -3.2 to +9.4  | 0.36    |
| cTnI Ortho / cTnT Roche    | both code 0            | igg_mg     | 5217 |      900 |             2.1 | -4.0 to +8.5  | 0.51    |
| cTnI Ortho / cTnT Roche    | both code 0            | oth_mg     | 5217 |      900 |            -0.3 | -4.4 to +4.1  | 0.9     |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | MGIP       | 5217 |      900 |            -0.6 | -4.8 to +3.7  | 0.77    |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | MGUS       | 5217 |      900 |             2.9 | -3.2 to +9.4  | 0.36    |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | igg_mg     | 5217 |      900 |             2.1 | -4.0 to +8.5  | 0.51    |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | oth_mg     | 5217 |      900 |            -0.3 | -4.4 to +4.1  | 0.9     |
| cTnI Abbott / cTnI Siemens | all >0                 | MGIP       | 7145 |     1063 |             4.5 | +0.7 to +8.5  | 0.02    |
| cTnI Abbott / cTnI Siemens | all >0                 | MGUS       | 7145 |     1063 |             8.4 | +3.0 to +14.1 | 0.0021  |
| cTnI Abbott / cTnI Siemens | all >0                 | igg_mg     | 7145 |     1063 |             8.8 | +3.3 to +14.5 | 0.0014  |
| cTnI Abbott / cTnI Siemens | all >0                 | oth_mg     | 7145 |     1063 |             4.4 | +0.6 to +8.4  | 0.022   |
| cTnI Abbott / cTnI Siemens | both code 0            | MGIP       | 4310 |      761 |            -0.6 | -3.8 to +2.7  | 0.73    |
| cTnI Abbott / cTnI Siemens | both code 0            | MGUS       | 4310 |      761 |             5   | +0.6 to +9.7  | 0.026   |
| cTnI Abbott / cTnI Siemens | both code 0            | igg_mg     | 4310 |      761 |             5.8 | +1.2 to +10.5 | 0.013   |
| cTnI Abbott / cTnI Siemens | both code 0            | oth_mg     | 4310 |      761 |            -0.8 | -4.0 to +2.5  | 0.63    |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | MGIP       | 4310 |      761 |            -0.6 | -3.8 to +2.7  | 0.73    |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | MGUS       | 4310 |      761 |             5   | +0.6 to +9.7  | 0.026   |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | igg_mg     | 4310 |      761 |             5.8 | +1.2 to +10.5 | 0.013   |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | oth_mg     | 4310 |      761 |            -0.8 | -4.0 to +2.5  | 0.63    |
| cTnI Abbott / cTnI Ortho   | all >0                 | MGIP       | 6846 |     1041 |             3.6 | -0.8 to +8.2  | 0.11    |
| cTnI Abbott / cTnI Ortho   | all >0                 | MGUS       | 6846 |     1041 |            -5.7 | -10.8 to -0.3 | 0.038   |
| cTnI Abbott / cTnI Ortho   | all >0                 | igg_mg     | 6846 |     1041 |            -1.5 | -7.0 to +4.3  | 0.6     |
| cTnI Abbott / cTnI Ortho   | all >0                 | oth_mg     | 6846 |     1041 |             1.9 | -2.4 to +6.4  | 0.39    |
| cTnI Abbott / cTnI Ortho   | both code 0            | MGIP       | 4668 |      835 |             3.6 | -0.0 to +7.3  | 0.052   |
| cTnI Abbott / cTnI Ortho   | both code 0            | MGUS       | 4668 |      835 |            -1   | -5.4 to +3.5  | 0.65    |
| cTnI Abbott / cTnI Ortho   | both code 0            | igg_mg     | 4668 |      835 |             1.8 | -2.7 to +6.6  | 0.44    |
| cTnI Abbott / cTnI Ortho   | both code 0            | oth_mg     | 4668 |      835 |             2.3 | -1.2 to +6.0  | 0.21    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | MGIP       | 4668 |      835 |             3.6 | -0.0 to +7.3  | 0.052   |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | MGUS       | 4668 |      835 |            -1   | -5.4 to +3.5  | 0.65    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | igg_mg     | 4668 |      835 |             1.8 | -2.7 to +6.6  | 0.44    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | oth_mg     | 4668 |      835 |             2.3 | -1.2 to +6.0  | 0.21    |
| cTnI Siemens / cTnI Ortho  | all >0                 | MGIP       | 6597 |     1014 |            -2   | -7.3 to +3.5  | 0.46    |
| cTnI Siemens / cTnI Ortho  | all >0                 | MGUS       | 6597 |     1014 |           -14.1 | -20.0 to -7.8 | 2.5e-05 |
| cTnI Siemens / cTnI Ortho  | all >0                 | igg_mg     | 6597 |     1014 |           -10.7 | -17.0 to -3.9 | 0.0026  |
| cTnI Siemens / cTnI Ortho  | all >0                 | oth_mg     | 6597 |     1014 |            -3.6 | -8.7 to +1.8  | 0.19    |
| cTnI Siemens / cTnI Ortho  | both code 0            | MGIP       | 4176 |      754 |             3   | -2.2 to +8.5  | 0.26    |
| cTnI Siemens / cTnI Ortho  | both code 0            | MGUS       | 4176 |      754 |            -6.2 | -11.8 to -0.2 | 0.043   |
| cTnI Siemens / cTnI Ortho  | both code 0            | igg_mg     | 4176 |      754 |            -4.4 | -10.4 to +2.1 | 0.18    |
| cTnI Siemens / cTnI Ortho  | both code 0            | oth_mg     | 4176 |      754 |             2   | -3.0 to +7.3  | 0.44    |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | MGIP       | 4176 |      754 |             3   | -2.2 to +8.5  | 0.26    |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | MGUS       | 4176 |      754 |            -6.2 | -11.8 to -0.2 | 0.043   |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | igg_mg     | 4176 |      754 |            -4.4 | -10.4 to +2.1 | 0.18    |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | oth_mg     | 4176 |      754 |             2   | -3.0 to +7.3  | 0.44    |