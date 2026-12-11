"""Step 3: survey-weighted biomarker models (Taylor linearisation, strata/PSU) + linked mortality (weighted Cox, PSU-clustered robust SE)."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
from patsy import dmatrices
from lifelines import CoxPHFitter
from nhanes_tools import svy_ols, read_mortality   # ortak yapı taşları
A, RAW, O = sys.argv[1:4]
d=pd.read_csv(A); d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"])
L=[]; p=L.append
# ---------- design-based OLS ----------
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
assert "wmec" in d
bm={"SSTNT":"hs-cTnT (Roche)","SSTNIA":"hs-cTnI (Abbott)","SSTNIS":"hs-cTnI (Siemens)","SSTNIO":"hs-cTnI (Ortho)","SSBNP":"NT-proBNP"}
p("# Step 3 · survey-weighted models and mortality\n")
p("## 3a. Weighted prevalence of elevated biomarkers (%, combined six-year cardiac biomarker weight)")
rows={}
for g,x in d.groupby("grp",observed=True):
    r={}
    for v,lab in [("elev_tnt","hs-cTnT ≥14 ng/L"),("elev_tnia","Abbott hs-cTnI > sex-specific 99th"),("elev_bnp","NT-proBNP ≥125 ng/L")]:
        xx=x.dropna(subset=[v,"w6"]); r[lab]=f"{np.average(xx[v],weights=xx.w6)*100:.1f}"
    rows[g]=r
p(pd.DataFrame(rows).to_markdown())
p("\n## 3b. Survey-weighted adjusted models: % difference in geometric mean vs Negative\nTaylor linearisation with strata/PSU. Covariates: age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle.")
res=[]
for wname in ["w6","wmec"]:
  for v,lab in bm.items():
    for spec,f in [("age+sex",f"ln_{v} ~ C(grp) + age + I(age**2) + female + C(race) + C(cycle)"),("full",f"ln_{v} ~ C(grp) + {cov}")]:
        r=svy_ols(f,d,wname); n=r.attrs["n"]
        for g in ["MGIP","MGUS"]:
            t=f"C(grp)[T.{g}]"; b,lo,hi,pv=r.loc[t]
            res.append([wname,lab,spec,g,n,f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{pv:.2g}"])
p(pd.DataFrame(res,columns=["weight","biomarker","model","group","n","% diff","95% CI","p"]).to_markdown(index=False))
# ---------- mortality ----------
m=read_mortality(RAW, extra=True)
d=d.merge(m,on="SEQN",how="left")
s=d[(d.elig==1)&d.permth_exm.notna()].copy()
s["t"]=s.permth_exm/12; s["death"]=s.mortstat; s["cvdeath"]=((s.mortstat==1)&(s.ucod==1)).astype(int)
s["MGIP"]=(s.grp=="MGIP").astype(int); s["MGUS"]=(s.grp=="MGUS").astype(int)
s["lnegfr"]=np.log(s.egfr); s["age2"]=s.age**2
s=pd.get_dummies(s,columns=["race","cycle"],drop_first=True,dtype=int)
racec=[c for c in s if c.startswith("race_")]; cycc=[c for c in s if c.startswith("cycle_")]
s["clu"]=s.SDMVSTRA*10+s.SDMVPSU
base=["age","age2","female"]+racec+cycc; clin=base+["lnegfr","htn","dm","cvd"]
s["ln_bnp"]=s.ln_SSBNP; s["ln_tnt"]=s.ln_SSTNT
p(f"\n## 3c. Linked mortality (NDI through 31 Dec 2019)\nEligible with follow-up: {len(s)}; median follow-up {s.t.median():.1f} y; deaths {int(s.death.sum())}; heart-disease deaths {int(s.cvdeath.sum())}.")
p(pd.crosstab(s.grp,[s.death],margins=True).rename(columns={0:"alive",1:"dead"}).to_markdown())
p("\nWeighted Cox (combined six-year cardiac biomarker weight), robust SE clustered on stratum×PSU. HR vs Negative.")
res=[]
for out,lab in [("death","All-cause"),("cvdeath","Heart disease")]:
    for spec,cv in [("M1 age/sex/race/cycle",base),("M2 + eGFRcys, HTN, DM, CVD",clin),("M3 + ln NT-proBNP + ln hs-cTnT",clin+["ln_bnp","ln_tnt"])]:
        cols=["t",out,"w6","clu","MGIP","MGUS"]+cv
        dd=s[cols].dropna(); dd=dd[dd.t>0]
        c=CoxPHFitter(penalizer=0.0).fit(dd,"t",out,weights_col="w6",cluster_col="clu",robust=True)
        sm=c.summary
        for g in ["MGIP","MGUS"]+(["ln_bnp","ln_tnt"] if "M3" in spec else []):
            r=sm.loc[g]; res.append([lab,spec,g,len(dd),int(dd[out].sum()),f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
p(pd.DataFrame(res,columns=["outcome","model","term","n","events","HR","95% CI","p"]).to_markdown(index=False))
# joint MG x NT-proBNP
s["bnp_hi"]=(s.SSBNP>=125).astype(float).where(s.SSBNP.notna())
s["mgpos"]=(s.grp!="Negative").astype(int)
for a in [0,1]:
    for b in [0,1]: s[f"j{a}{b}"]=((s.mgpos==a)&(s.bnp_hi==b)).astype(int)
res=[]
for out,lab in [("death","All-cause"),("cvdeath","Heart disease")]:
    cols=["t",out,"w6","clu","j01","j10","j11"]+clin; dd=s.dropna(subset=["bnp_hi"])[cols].dropna(); dd=dd[dd.t>0]
    c=CoxPHFitter().fit(dd,"t",out,weights_col="w6",cluster_col="clu",robust=True); sm=c.summary
    for g,nm in [("j01","MG− / NT-proBNP ≥125"),("j10","MG+ / NT-proBNP <125"),("j11","MG+ / NT-proBNP ≥125")]:
        r=sm.loc[g]; res.append([lab,nm,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
    # interaction test
    dd2=s.dropna(subset=["bnp_hi"])[["t",out,"w6","clu","mgpos","bnp_hi"]+clin].dropna(); dd2=dd2[dd2.t>0]; dd2["ix"]=dd2.mgpos*dd2.bnp_hi
    ci=CoxPHFitter().fit(dd2,"t",out,weights_col="w6",cluster_col="clu",robust=True)
    res.append([lab,"interaction MG+ × NT-proBNP≥125 (ratio of HRs)",f"{ci.summary.loc['ix','exp(coef)']:.2f}",f"{ci.summary.loc['ix','exp(coef) lower 95%']:.2f}–{ci.summary.loc['ix','exp(coef) upper 95%']:.2f}",f"{ci.summary.loc['ix','p']:.2g}"])
p("\n### Joint MG status × NT-proBNP (ref: MG− / NT-proBNP <125; adjusted as M2)")
p(pd.DataFrame(res,columns=["outcome","category","HR","95% CI","p"]).to_markdown(index=False))
open(f"{O}/03_weighted_mortality.md","w").write("\n".join(L)); print("\n".join(L))
