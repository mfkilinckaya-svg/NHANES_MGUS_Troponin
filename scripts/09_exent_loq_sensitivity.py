"""Step 9: sensitivity analyses motivated by EXENT verification (Nevejan, CCLM 2026):
(a) MGIP split by dominant-peak isotype (IgM = most reliably quantified; IgG LOQ ~0.07-0.175 g/L),
(b) exclusion of participants with any mass-shifted (glycosylated) light-chain peak (comment code 2/3)."""
import sys, numpy as np, pandas as pd
from patsy import dmatrices
from scipy import stats
from lifelines import CoxPHFitter
from nhanes_tools import svy_ols as svy, read_mortality   # ortak yapı taşı
A,RAW,O=sys.argv[1:4]
d=pd.read_csv(A); d["w6"]=d.WTSSCB2Y/3
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
bm={"SSTNT":"hs-cTnT (Roche)","SSTNIA":"hs-cTnI (Abbott)","SSTNIS":"hs-cTnI (Siemens)","SSTNIO":"hs-cTnI (Ortho)","SSBNP":"NT-proBNP"}
# (a) groups
d["g5"]=d.grp
d.loc[(d.grp=="MGIP")&(d.p1_heavy=="IgM"),"g5"]="MGIP_IgM"
d.loc[(d.grp=="MGIP")&(d.p1_heavy!="IgM"),"g5"]="MGIP_nonIgM"
d["g5"]=pd.Categorical(d.g5,["Negative","MGIP_IgM","MGIP_nonIgM","MGUS"])
# (b) any MSL peak
lc=[c for c in d.columns if c.startswith("SSMSP") and c.endswith("LC")]
d["msl"]=d[lc].round().isin([2,3]).any(axis=1).astype(int)
L=[f"# Step 9 · EXENT-motivated sensitivity analyses\n\nMGIP IgM-dominant: {(d.g5=='MGIP_IgM').sum()}; MGIP non-IgM: {(d.g5=='MGIP_nonIgM').sum()}; participants with any mass-shifted (glycosylated) light-chain peak: {d.msl.sum()} (MGIP {d[d.grp=='MGIP'].msl.sum()}, MS-MGUS {d[d.grp=='MGUS'].msl.sum()}).\n"]
rows=[]
for v,lab in bm.items():
    r=svy(f"ln_{v} ~ C(g5) + {cov}",d)
    for g in ["MGIP_IgM","MGIP_nonIgM","MGUS"]:
        b,lo,hi,p=r.loc[f"C(g5)[T.{g}]"]; rows.append([lab,"(a) MGIP by isotype",g,f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{p:.2g}"])
    x=d[d.msl==0].copy(); x["grp"]=pd.Categorical(x.grp,["Negative","MGIP","MGUS"])
    r=svy(f"ln_{v} ~ C(grp) + {cov}",x)
    for g in ["MGIP","MGUS"]:
        b,lo,hi,p=r.loc[f"C(grp)[T.{g}]"]; rows.append([lab,"(b) MSL excluded",g,f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{p:.2g}"])
L.append("## Biomarkers (survey-weighted, design-based; % difference vs MS-negative)\n"+pd.DataFrame(rows,columns=["biomarker","analysis","group","% diff","95% CI","p"]).to_markdown(index=False))
mo=read_mortality(RAW)
s=d.merge(mo,on="SEQN"); s=s[(s.elig==1)&(s.permth_exm>0)].copy()
s["t"]=s.permth_exm/12; s["lnegfr"]=np.log(s.egfr); s["age10"]=s.age/10; s["age2"]=(s.age-60)**2/100; s["clu"]=s.SDMVSTRA*10+s.SDMVPSU
for g in ["MGIP_IgM","MGIP_nonIgM","MGUS"]: s[g]=(s.g5==g).astype(int)
s["MGIP"]=(s.grp=="MGIP").astype(int)
s=pd.get_dummies(s,columns=["race","cycle"],drop_first=True,dtype=int)
cv=["age10","age2","female","lnegfr","htn","dm","cvd"]+[c for c in s if c.startswith(("race_","cycle_"))]
s=s.dropna(subset=cv+["w6"])
rows=[]
for out,lab in [("all","All-cause"),(2,"Malignant neoplasms"),(1,"Heart disease")]:
    s["ev"]=((s.mortstat==1) if out=="all" else ((s.mortstat==1)&(s.ucod==out))).astype(int)
    c=CoxPHFitter().fit(s[["t","ev","w6","clu","MGIP_IgM","MGIP_nonIgM","MGUS"]+cv],"t","ev",weights_col="w6",cluster_col="clu",robust=True)
    for g in ["MGIP_IgM","MGIP_nonIgM","MGUS"]:
        r=c.summary.loc[g]; rows.append([lab,"(a) MGIP by isotype",g,int(s.ev.sum()),f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
    x=s[s.msl==0]
    c=CoxPHFitter().fit(x[["t","ev","w6","clu","MGIP","MGUS"]+cv],"t","ev",weights_col="w6",cluster_col="clu",robust=True)
    for g in ["MGIP","MGUS"]:
        r=c.summary.loc[g]; rows.append([lab,"(b) MSL excluded",g,int(x.ev.sum()),f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
L.append("\n## Mortality (weighted Cox, M2, robust SE clustered on stratum×PSU)\n"+pd.DataFrame(rows,columns=["outcome","analysis","group","events","HR","95% CI","p"]).to_markdown(index=False))
open(f"{O}/09_exent_loq_sensitivity.md","w").write("\n".join(L)); print("\n".join(L))
