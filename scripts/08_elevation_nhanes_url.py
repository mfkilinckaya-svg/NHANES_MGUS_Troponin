"""Step 8: elevation above NHANES-derived sex-specific 99th percentile URLs (McEvoy et al., JACC 2023)
for all four hs-cTn assays; weighted prevalence and adjusted prevalence difference (linear probability model,
Taylor-linearised design-based variance)."""
import sys, numpy as np, pandas as pd
from patsy import dmatrices
from scipy import stats
from nhanes_tools import svy_ols as svy   # ortak yapı taşı
A,O=sys.argv[1:3]
d=pd.read_csv(A); d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"]); d["w6"]=d.WTSSCB2Y/3
url={"SSTNT":(14,21),"SSTNIA":(6,19),"SSTNIS":(19,74),"SSTNIO":(2,7)}   # (female, male) ng/L, NHANES healthy reference
nm={"SSTNT":"hs-cTnT (Roche)","SSTNIA":"hs-cTnI (Abbott)","SSTNIS":"hs-cTnI (Siemens)","SSTNIO":"hs-cTnI (Ortho)"}
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
rows=[]
for v,(f,m) in url.items():
    d["el"]=np.where(d[v].isna(),np.nan,(d[v]>np.where(d.female==1,f,m)).astype(float))
    x=d.dropna(subset=["el","egfr","htn","dm","cvd"])
    prev={}
    for g in ["Negative","MGIP","MGUS"]:
        r=svy("el ~ 1",x[x.grp==g]); prev[g]=f"{r.b.iloc[0]*100:.1f} ({r.lo.iloc[0]*100:.1f}–{r.hi.iloc[0]*100:.1f})"
    ra=svy(f"el ~ C(grp) + {cov}",x)
    for g in ["MGIP","MGUS"]:
        b,lo,hi,p=ra.loc[f"C(grp)[T.{g}]"]
        rows.append([nm[v],f"{f}/{m}",prev["Negative"],prev["MGIP"],prev["MGUS"],g,f"{b*100:+.1f} ({lo*100:+.1f} to {hi*100:+.1f})",f"{p:.2g}"])
t=pd.DataFrame(rows,columns=["assay","URL F/M (ng/L)","Negative %","MGIP %","MS-MGUS %","group","adjusted prevalence difference, %-points (95% CI)","p"])
txt="# Step 8 · elevation above NHANES sex-specific 99th percentile URLs (McEvoy 2023)\n\nWeighted prevalence % (95% CI); adjusted difference from linear probability model, design-based variance, adjusted as main model.\n\n"+t.to_markdown(index=False)
open(f"{O}/08_elevation_nhanes_url.md","w").write(txt); print(txt)
