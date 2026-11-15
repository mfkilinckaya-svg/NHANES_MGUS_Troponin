"""Step 5: (a) design-based (strata+PSU) Taylor-linearised variance for weighted Cox,
(b) proportional-hazards tests, (c) BH-FDR for cause-specific deaths, (d) true-LoQ discordance analysis."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.multitest import multipletests
from lifelines import CoxPHFitter
from lifelines.statistics import proportional_hazard_test
from nhanes_tools import design_vcov, read_mortality
A,RAW,O=sys.argv[1:4]; L=[]; p=L.append
d=pd.read_csv(A)
m=read_mortality(RAW)
s=d.merge(m,on="SEQN"); s=s[(s.elig==1)&s.permth_exm.notna()&(s.permth_exm>0)].copy()
s["t"]=s.permth_exm/12; s["MGIP"]=(s.grp=="MGIP").astype(int); s["MGUS"]=(s.grp=="MGUS").astype(int)
s["lnegfr"]=np.log(s.egfr); s["age2"]=(s.age-60)**2/100; s["age"]=s.age/10; s["w6"]=s.WTSSCB2Y/3; s["clu"]=s.SDMVSTRA*10+s.SDMVPSU
s["death"]=s.mortstat
s=pd.get_dummies(s,columns=["race","cycle"],drop_first=True,dtype=int)
cv=["age","age2","female","lnegfr","htn","dm","cvd"]+[c for c in s if c.startswith(("race_","cycle_"))]

def svy_cox(dd,ev,terms):
    """Ağırlıklı Cox + tasarıma dayalı varyans (nhanes_tools.design_vcov); yalnız-küme SE de raporlanır."""
    X=dd[["t",ev,"w6","MGIP","MGUS"]+cv]
    try: c=CoxPHFitter().fit(X,"t",ev,weights_col="w6")
    except Exception: c=CoxPHFitter(penalizer=1e-4).fit(X,"t",ev,weights_col="w6")
    V,cols,dfree,Vcl=design_vcov(c,X,dd); q=stats.t.ppf(.975,dfree)
    out=[]
    for tm in terms:
        i=cols.index(tm); b=c.params_[tm]; se=np.sqrt(V[i,i]); secl=np.sqrt(Vcl[i,i])
        out.append([tm,int(X[ev].sum()),np.exp(b),np.exp(b-q*se),np.exp(b+q*se),2*stats.t.sf(abs(b/se),dfree),secl,se])
    return out,c,X
p("# Step 5 · robustness\n## 5a. Weighted Cox with design-based variance (Taylor linearisation, strata + PSU; df = #PSU − #strata)\nAdjusted as M2 (age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle).")
rows=[]; ph=[]
s["cvdeath"]=((s.mortstat==1)&(s.ucod==1)).astype(int); s["cancer"]=((s.mortstat==1)&(s.ucod==2)).astype(int)
for ev,lab in [("death","All-cause"),("cvdeath","Heart disease"),("cancer","Malignant neoplasms")]:
    dd=s.dropna(subset=["t",ev,"w6"]+cv)
    out,c,X=svy_cox(dd,ev,["MGIP","MGUS"])
    for r in out: rows.append([lab,r[0],r[1],f"{r[2]:.2f}",f"{r[3]:.2f}–{r[4]:.2f}",f"{r[5]:.2g}",f"{r[6]:.3f}",f"{r[7]:.3f}"])
    # PH test (unweighted fit, rank time)
    cu=CoxPHFitter().fit(X.drop(columns=["w6"]),"t",ev)
    pt=proportional_hazard_test(cu,X.drop(columns=["w6"]),time_transform="rank").summary
    for tm in ["MGIP","MGUS"]: ph.append([lab,tm,f"{pt.loc[tm,'test_statistic']:.2f}",f"{pt.loc[tm,'p']:.2g}"])
    ph.append([lab,"global (all covariates, min p)","",f"{pt.p.min():.2g} ({pt.p.idxmin()})"])
p(pd.DataFrame(rows,columns=["outcome","term","events","HR","95% CI (design)","p (design)","SE cluster-only","SE strata+PSU"]).to_markdown(index=False))
p("\n## 5b. Proportional-hazards test (Schoenfeld, rank time; unweighted M2)")
p(pd.DataFrame(ph,columns=["outcome","term","chi2","p"]).to_markdown(index=False))
# time-split HR for MGUS if useful
rows=[]
for ev,lab in [("death","All-cause"),("cancer","Malignant neoplasms"),("cvdeath","Heart disease")]:
    for lo,hi in [(0,10),(10,25)]:
        dd=s.dropna(subset=["t",ev,"w6"]+cv).copy()
        dd=dd[dd.t>lo].copy(); dd[ev]=np.where(dd.t>hi,0,dd[ev]); dd["t"]=dd.t.clip(upper=hi)
        dd=dd.copy(); 
        X=dd[["t",ev,"w6","MGIP","MGUS"]+cv].copy()
        c=CoxPHFitter().fit(X.assign(entry=lo),"t",ev,weights_col="w6",entry_col="entry",robust=True)
        for tm in ["MGIP","MGUS"]:
            r=c.summary.loc[tm]; rows.append([lab,f"{lo}–{hi} y",tm,int(X[ev].sum()),f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}"])
p("\n### Period-specific HRs (landmark split at 10 y; robust SE)")
p(pd.DataFrame(rows,columns=["outcome","period","term","events","HR","95% CI"]).to_markdown(index=False))

# 5c FDR on cause-specific
causes={1:"Heart disease",2:"Malignant neoplasms",3:"Chronic lower respiratory",5:"Cerebrovascular",6:"Alzheimer",7:"Diabetes",8:"Influenza & pneumonia",9:"Kidney disease",10:"All other causes"}
rows=[]
for k,lab in causes.items():
    s["ev"]=((s.mortstat==1)&(s.ucod==k)).astype(int)
    dd=s.dropna(subset=["t","w6"]+cv)
    try: out,_,_=svy_cox(dd,"ev",["MGIP","MGUS"])
    except Exception as e:
        L.append(f"- {lab}: model not estimable (only {int(dd.ev.sum())} events, sparse covariate cells); omitted"); continue
    for r in out: rows.append([lab,r[0],r[1],r[2],r[3],r[4],r[5]])
t=pd.DataFrame(rows,columns=["cause","term","events","HR","lo","hi","p"])
t["q (BH, 14 tests)"]=multipletests(t.p,method="fdr_bh")[1]
t["HR (95% CI)"]=t.apply(lambda r:f"{r.HR:.2f} ({r.lo:.2f}–{r.hi:.2f})",axis=1)
p("\n## 5c. Cause-specific mortality, design-based variance, Benjamini–Hochberg FDR")
p(t[["cause","term","events","HR (95% CI)","p","q (BH, 14 tests)"]].to_markdown(index=False,floatfmt=".3g"))

# 5d true LoQ (NHANES documentation): TnT 6, Abbott 2.3, Siemens 2.5, Ortho 1.23 ng/L
loq={"SSTNT":6,"SSTNIA":2.3,"SSTNIS":2.5,"SSTNIO":1.23}
nm={"SSTNT":"cTnT Roche","SSTNIA":"cTnI Abbott","SSTNIS":"cTnI Siemens","SSTNIO":"cTnI Ortho"}
d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"])
d["igg_mg"]=((d.grp!="Negative")&(d.p1_heavy=="IgG")).astype(int); d["oth_mg"]=((d.grp!="Negative")&(d.p1_heavy!="IgG")).astype(int)
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
pairs=[("SSTNIA","SSTNT"),("SSTNIS","SSTNT"),("SSTNIO","SSTNT"),("SSTNIA","SSTNIS"),("SSTNIA","SSTNIO"),("SSTNIS","SSTNIO")]
rows=[]
for a,b in pairs:
  for lab,mult in [("≥ LoQ",1),("≥ 2×LoQ",2)]:
    dd=d[(d[a]>=loq[a]*mult)&(d[b]>=loq[b]*mult)].copy(); dd["dr"]=np.log(dd[a])-np.log(dd[b])
    for expo,terms in [("C(grp)",["C(grp)[T.MGIP]","C(grp)[T.MGUS]"]),("igg_mg + oth_mg",["igg_mg"])]:
      mm=smf.ols(f"dr ~ {expo} + {cov}",data=dd).fit(cov_type="HC3")
      for tm in terms:
        e=mm.params[tm]; lo_,hi_=mm.conf_int().loc[tm]
        rows.append([f"{nm[a]} / {nm[b]}",lab,tm.replace("C(grp)[T.","").replace("]","").replace("igg_mg","IgG-dominant MG"),int(mm.nobs),f"{(np.exp(e)-1)*100:+.1f}",f"{(np.exp(lo_)-1)*100:+.1f} to {(np.exp(hi_)-1)*100:+.1f}",mm.pvalues[tm]])
t=pd.DataFrame(rows,columns=["ratio","subset","exposure","n","% diff vs Neg","95% CI","p"])
t["q (BH within subset)"]=t.groupby("subset").p.transform(lambda x: multipletests(x,method="fdr_bh")[1])
p("\n## 5d. Assay discordance restricted to documented LoQ (TnT 6, Abbott 2.3, Siemens 2.5, Ortho 1.23 ng/L)")
p(t.to_markdown(index=False,floatfmt=".3g"))
open(f"{O}/05_robustness.md","w").write("\n".join(L)); print("\n".join(L))
