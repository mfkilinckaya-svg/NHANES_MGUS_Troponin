"""Step 4: cause-specific mortality by UCOD_LEADING (weighted cause-specific Cox, model M2)."""
import sys, numpy as np, pandas as pd
from lifelines import CoxPHFitter
from nhanes_tools import read_mortality
A,RAW,O=sys.argv[1:4]
d=pd.read_csv(A)
m=read_mortality(RAW)
s=d.merge(m,on="SEQN"); s=s[(s.elig==1)&s.permth_exm.notna()&(s.permth_exm>0)].copy()
s["t"]=s.permth_exm/12; s["MGIP"]=(s.grp=="MGIP").astype(int); s["MGUS"]=(s.grp=="MGUS").astype(int)
s["lnegfr"]=np.log(s.egfr); s["age2"]=(s.age-60)**2/100; s["age"]=s.age/10;   # ölçekli yaş: seyrek nedenlerde yakınsama için şart
s["w6"]=s.WTSSCB2Y/3; s["clu"]=s.SDMVSTRA*10+s.SDMVPSU
s=pd.get_dummies(s,columns=["race","cycle"],drop_first=True,dtype=int)
cv=["age","age2","female","lnegfr","htn","dm","cvd"]+[c for c in s if c.startswith(("race_","cycle_"))]
causes={1:"Heart disease",2:"Malignant neoplasms",3:"Chronic lower respiratory",5:"Cerebrovascular",6:"Alzheimer",7:"Diabetes",8:"Influenza & pneumonia",9:"Kidney disease",10:"All other causes"}
rows=[]
for k,lab in causes.items():
    s["ev"]=((s.mortstat==1)&(s.ucod==k)).astype(int)
    dd=s[["t","ev","w6","clu","MGIP","MGUS"]+cv].dropna()
    ne={g:int(dd.loc[dd[g]==1,"ev"].sum()) for g in ["MGIP","MGUS"]}; n0=int(dd.loc[(dd.MGIP==0)&(dd.MGUS==0),"ev"].sum())
    try:
        c=CoxPHFitter().fit(dd,"t","ev",weights_col="w6",cluster_col="clu",robust=True); sm=c.summary
        for g in ["MGIP","MGUS"]:
            r=sm.loc[g]; rows.append([lab,f"{n0}/{ne['MGIP']}/{ne['MGUS']}",g,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
    except Exception as e: rows.append([lab,"","fail",str(e)[:40],"",""])
t=pd.DataFrame(rows,columns=["cause","deaths Neg/MGIP/MGUS","group","HR","95% CI","p"])
txt="# Step 4 · cause-specific mortality (weighted cause-specific Cox, adjusted as M2)\n\n"+t.to_markdown(index=False)
open(f"{O}/04_cause_specific.md","w").write(txt); print(txt)
