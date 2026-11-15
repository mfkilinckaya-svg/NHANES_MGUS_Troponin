# Step 2 · discordance restricted to quantifiable results (comment code 0 in both assays)

Comment-code distribution (MS cohort):
- cTnT Roche: {0.0: 7315, 1.0: 412, nan: 59, 2.0: 20}; min value with code 0 = 3.0
- cTnI Abbott: {0.0: 5614, 1.0: 2140, nan: 52}; min value with code 0 = 1.7000000000000002
- cTnI Siemens: {0.0: 5056, 1.0: 2538, nan: 204, 2.0: 8}; min value with code 0 = 2.5
- cTnI Ortho: {0.0: 5499, 1.0: 2256, nan: 48, 2.0: 3}; min value with code 0 = 0.39

| ratio                      | subset                 | exposure   |    n |   n MGUS |   % diff vs Neg | 95% CI        |       p |
|:---------------------------|:-----------------------|:-----------|-----:|---------:|----------------:|:--------------|--------:|
| cTnI Abbott / cTnT Roche   | all >0                 | MGIP       | 7503 |     1100 |             4   | +0.6 to +7.5  | 0.02    |
| cTnI Abbott / cTnT Roche   | all >0                 | MGUS       | 7503 |     1100 |             1   | -3.6 to +5.8  | 0.67    |
| cTnI Abbott / cTnT Roche   | all >0                 | igg_mg     | 7503 |     1100 |             3.9 | -0.8 to +8.8  | 0.11    |
| cTnI Abbott / cTnT Roche   | all >0                 | oth_mg     | 7503 |     1100 |             3   | -0.4 to +6.4  | 0.083   |
| cTnI Abbott / cTnT Roche   | both code 0            | MGIP       | 5325 |      910 |             2.8 | -0.8 to +6.5  | 0.13    |
| cTnI Abbott / cTnT Roche   | both code 0            | MGUS       | 5325 |      910 |             1.5 | -3.3 to +6.5  | 0.55    |
| cTnI Abbott / cTnT Roche   | both code 0            | igg_mg     | 5325 |      910 |             2.7 | -2.1 to +7.7  | 0.27    |
| cTnI Abbott / cTnT Roche   | both code 0            | oth_mg     | 5325 |      910 |             2.3 | -1.3 to +5.9  | 0.22    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | MGIP       | 5325 |      910 |             2.8 | -0.8 to +6.5  | 0.13    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | MGUS       | 5325 |      910 |             1.5 | -3.3 to +6.5  | 0.55    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | igg_mg     | 5325 |      910 |             2.7 | -2.1 to +7.7  | 0.27    |
| cTnI Abbott / cTnT Roche   | both code 0 & pristine | oth_mg     | 5325 |      910 |             2.3 | -1.3 to +5.9  | 0.22    |
| cTnI Siemens / cTnT Roche  | all >0                 | MGIP       | 7180 |     1067 |            -0.6 | -5.2 to +4.2  | 0.8     |
| cTnI Siemens / cTnT Roche  | all >0                 | MGUS       | 7180 |     1067 |            -7   | -12.7 to -0.9 | 0.025   |
| cTnI Siemens / cTnT Roche  | all >0                 | igg_mg     | 7180 |     1067 |            -5   | -11.0 to +1.3 | 0.12    |
| cTnI Siemens / cTnT Roche  | all >0                 | oth_mg     | 7180 |     1067 |            -1.4 | -5.9 to +3.3  | 0.56    |
| cTnI Siemens / cTnT Roche  | both code 0            | MGIP       | 4819 |      818 |             2.3 | -2.5 to +7.3  | 0.36    |
| cTnI Siemens / cTnT Roche  | both code 0            | MGUS       | 4819 |      818 |            -2.4 | -8.2 to +3.7  | 0.43    |
| cTnI Siemens / cTnT Roche  | both code 0            | igg_mg     | 4819 |      818 |            -1.7 | -7.7 to +4.6  | 0.58    |
| cTnI Siemens / cTnT Roche  | both code 0            | oth_mg     | 4819 |      818 |             1.9 | -2.8 to +6.8  | 0.43    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | MGIP       | 4819 |      818 |             2.3 | -2.5 to +7.3  | 0.36    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | MGUS       | 4819 |      818 |            -2.4 | -8.2 to +3.7  | 0.43    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | igg_mg     | 4819 |      818 |            -1.7 | -7.7 to +4.6  | 0.58    |
| cTnI Siemens / cTnT Roche  | both code 0 & pristine | oth_mg     | 4819 |      818 |             1.9 | -2.8 to +6.8  | 0.43    |
| cTnI Ortho / cTnT Roche    | all >0                 | MGIP       | 6860 |     1042 |             1.1 | -3.8 to +6.2  | 0.67    |
| cTnI Ortho / cTnT Roche    | all >0                 | MGUS       | 6860 |     1042 |             7.8 | +0.9 to +15.1 | 0.026   |
| cTnI Ortho / cTnT Roche    | all >0                 | igg_mg     | 6860 |     1042 |             6.1 | -0.8 to +13.5 | 0.084   |
| cTnI Ortho / cTnT Roche    | all >0                 | oth_mg     | 6860 |     1042 |             1.7 | -3.2 to +6.8  | 0.5     |
| cTnI Ortho / cTnT Roche    | both code 0            | MGIP       | 5229 |      900 |            -0.6 | -4.7 to +3.7  | 0.78    |
| cTnI Ortho / cTnT Roche    | both code 0            | MGUS       | 5229 |      900 |             2.8 | -3.2 to +9.3  | 0.37    |
| cTnI Ortho / cTnT Roche    | both code 0            | igg_mg     | 5229 |      900 |             2.1 | -3.9 to +8.5  | 0.5     |
| cTnI Ortho / cTnT Roche    | both code 0            | oth_mg     | 5229 |      900 |            -0.3 | -4.4 to +4.1  | 0.9     |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | MGIP       | 5229 |      900 |            -0.6 | -4.7 to +3.7  | 0.78    |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | MGUS       | 5229 |      900 |             2.8 | -3.2 to +9.3  | 0.37    |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | igg_mg     | 5229 |      900 |             2.1 | -3.9 to +8.5  | 0.5     |
| cTnI Ortho / cTnT Roche    | both code 0 & pristine | oth_mg     | 5229 |      900 |            -0.3 | -4.4 to +4.1  | 0.9     |
| cTnI Abbott / cTnI Siemens | all >0                 | MGIP       | 7160 |     1063 |             4.5 | +0.7 to +8.5  | 0.019   |
| cTnI Abbott / cTnI Siemens | all >0                 | MGUS       | 7160 |     1063 |             8.3 | +2.9 to +14.0 | 0.0022  |
| cTnI Abbott / cTnI Siemens | all >0                 | igg_mg     | 7160 |     1063 |             8.7 | +3.2 to +14.4 | 0.0015  |
| cTnI Abbott / cTnI Siemens | all >0                 | oth_mg     | 7160 |     1063 |             4.5 | +0.7 to +8.4  | 0.021   |
| cTnI Abbott / cTnI Siemens | both code 0            | MGIP       | 4320 |      761 |            -0.5 | -3.7 to +2.8  | 0.74    |
| cTnI Abbott / cTnI Siemens | both code 0            | MGUS       | 4320 |      761 |             4.8 | +0.4 to +9.4  | 0.034   |
| cTnI Abbott / cTnI Siemens | both code 0            | igg_mg     | 4320 |      761 |             5.6 | +1.0 to +10.3 | 0.015   |
| cTnI Abbott / cTnI Siemens | both code 0            | oth_mg     | 4320 |      761 |            -0.8 | -3.9 to +2.5  | 0.64    |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | MGIP       | 4320 |      761 |            -0.5 | -3.7 to +2.8  | 0.74    |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | MGUS       | 4320 |      761 |             4.8 | +0.4 to +9.4  | 0.034   |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | igg_mg     | 4320 |      761 |             5.6 | +1.0 to +10.3 | 0.015   |
| cTnI Abbott / cTnI Siemens | both code 0 & pristine | oth_mg     | 4320 |      761 |            -0.8 | -3.9 to +2.5  | 0.64    |
| cTnI Abbott / cTnI Ortho   | all >0                 | MGIP       | 6861 |     1041 |             3.7 | -0.7 to +8.3  | 0.098   |
| cTnI Abbott / cTnI Ortho   | all >0                 | MGUS       | 6861 |     1041 |            -5.5 | -10.6 to -0.1 | 0.046   |
| cTnI Abbott / cTnI Ortho   | all >0                 | igg_mg     | 6861 |     1041 |            -1.4 | -6.9 to +4.4  | 0.63    |
| cTnI Abbott / cTnI Ortho   | all >0                 | oth_mg     | 6861 |     1041 |             2.1 | -2.2 to +6.6  | 0.35    |
| cTnI Abbott / cTnI Ortho   | both code 0            | MGIP       | 4680 |      835 |             3.7 | +0.1 to +7.4  | 0.044   |
| cTnI Abbott / cTnI Ortho   | both code 0            | MGUS       | 4680 |      835 |            -0.9 | -5.3 to +3.7  | 0.69    |
| cTnI Abbott / cTnI Ortho   | both code 0            | igg_mg     | 4680 |      835 |             1.9 | -2.6 to +6.7  | 0.42    |
| cTnI Abbott / cTnI Ortho   | both code 0            | oth_mg     | 4680 |      835 |             2.4 | -1.1 to +6.1  | 0.18    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | MGIP       | 4680 |      835 |             3.7 | +0.1 to +7.4  | 0.044   |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | MGUS       | 4680 |      835 |            -0.9 | -5.3 to +3.7  | 0.69    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | igg_mg     | 4680 |      835 |             1.9 | -2.6 to +6.7  | 0.42    |
| cTnI Abbott / cTnI Ortho   | both code 0 & pristine | oth_mg     | 4680 |      835 |             2.4 | -1.1 to +6.1  | 0.18    |
| cTnI Siemens / cTnI Ortho  | all >0                 | MGIP       | 6611 |     1014 |            -2   | -7.2 to +3.6  | 0.48    |
| cTnI Siemens / cTnI Ortho  | all >0                 | MGUS       | 6611 |     1014 |           -13.8 | -19.7 to -7.5 | 3.6e-05 |
| cTnI Siemens / cTnI Ortho  | all >0                 | igg_mg     | 6611 |     1014 |           -10.5 | -16.9 to -3.7 | 0.0029  |
| cTnI Siemens / cTnI Ortho  | all >0                 | oth_mg     | 6611 |     1014 |            -3.5 | -8.6 to +1.9  | 0.21    |
| cTnI Siemens / cTnI Ortho  | both code 0            | MGIP       | 4186 |      754 |             3.1 | -2.1 to +8.6  | 0.24    |
| cTnI Siemens / cTnI Ortho  | both code 0            | MGUS       | 4186 |      754 |            -5.8 | -11.4 to +0.2 | 0.057   |
| cTnI Siemens / cTnI Ortho  | both code 0            | igg_mg     | 4186 |      754 |            -4.1 | -10.1 to +2.3 | 0.2     |
| cTnI Siemens / cTnI Ortho  | both code 0            | oth_mg     | 4186 |      754 |             2.2 | -2.9 to +7.5  | 0.4     |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | MGIP       | 4186 |      754 |             3.1 | -2.1 to +8.6  | 0.24    |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | MGUS       | 4186 |      754 |            -5.8 | -11.4 to +0.2 | 0.057   |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | igg_mg     | 4186 |      754 |            -4.1 | -10.1 to +2.3 | 0.2     |
| cTnI Siemens / cTnI Ortho  | both code 0 & pristine | oth_mg     | 4186 |      754 |             2.2 | -2.9 to +7.5  | 0.4     |