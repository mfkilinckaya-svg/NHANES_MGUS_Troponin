"""Step 6: (a) IPW for inclusion in the analytic sample, (b) survey-weighted Fine-Gray (Geskus IPCW
expansion; robust SE clustered on stratum x PSU), (c) sensitivity with truly-negative (0 peaks) reference."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf, statsmodels.api as sm
from lifelines import CoxPHFitter, KaplanMeierFitter
from nhanes_tools import svy_ols, read_mortality   # ortak yapı taşları
RAW,A,O=sys.argv[1:4]; L=[]; p=L.append
rd=lambda f: pd.read_sas(f"{RAW}/{f}.xpt",format="xport")
cat=lambda fs: pd.concat([rd(f) for f in fs],ignore_index=True)
# ---------- (a) inclusion model on all age>=40 SSMGMS records ----------
mg=cat(["SSMGMS_A","SSMGMS_B","SSMGMS_C"])[["SEQN","SSMSDIAG"]]
dem=cat(["DEMO","DEMO_B","DEMO_C"])[["SEQN","RIAGENDR","RIDAGEYR","RIDRETH1","SDDSRVYR"]]
cr=pd.concat([rd("LAB18")[["SEQN","LBXSCR"]],rd("L40_B")[["SEQN","LBDSCR"]].rename(columns={"LBDSCR":"LBXSCR"}),rd("L40_C")[["SEQN","LBXSCR"]]])
q=cat(["BPQ","BPQ_B","BPQ_C"])[["SEQN","BPQ020"]].merge(cat(["DIQ","DIQ_B","DIQ_C"])[["SEQN","DIQ010"]],on="SEQN",how="outer").merge(cat(["MCQ","MCQ_B","MCQ_C"])[["SEQN","MCQ160B","MCQ160C","MCQ160E","MCQ160F"]],on="SEQN",how="outer")
a=pd.read_csv(A)
full=mg.merge(dem,on="SEQN",how="left").merge(cr,on="SEQN",how="left").merge(q,on="SEQN",how="left")
cov="age + I(age**2) + female + C(race) + C(cyc) + htn + dm + cvd"
need=["egfr","htn","dm","cvd","SSTNT","SSBNP","WTSSCB2Y"]
inc=set(a.dropna(subset=need).SEQN)
full["included"]=full.SEQN.isin(inc).astype(int)
full["age"]=full.RIDAGEYR; full["female"]=(full.RIAGENDR==2).astype(int); full["race"]=full.RIDRETH1.astype(int).astype(str); full["cyc"]=full.SDDSRVYR.astype(int).astype(str)
yn=lambda s:(s==1).astype(float)
full["htn"]=yn(full.BPQ020); full["dm"]=yn(full.DIQ010); full["cvd"]=(full[["MCQ160B","MCQ160C","MCQ160E","MCQ160F"]]==1).any(axis=1).astype(int)
full["lncr"]=np.log(full.LBXSCR.clip(lower=0.2)); full["cr_miss"]=full.LBXSCR.isna().astype(int); full["lncr"]=full.lncr.fillna(full.lncr.median())
m=smf.glm(f"included ~ {cov} + lncr + cr_miss",data=full,family=sm.families.Binomial()).fit()
full["p_inc"]=m.predict(full)
p(f"# Step 6 · IPW, Fine–Gray, negative-group sensitivity\n\n## 6a. Inclusion model\nSSMGMS records age ≥40: {len(full)}; included in complete-case analytic sample: {full.included.sum()} ({full.included.mean()*100:.1f}%).")
p("Logistic model: age, age², sex, race/ethnicity, cycle, HTN, DM, CVD, ln creatinine (+ missing indicator). Odds ratios for inclusion:")
orr=pd.DataFrame({"OR":np.exp(m.params),"lo":np.exp(m.conf_int()[0]),"hi":np.exp(m.conf_int()[1]),"p":m.pvalues}).drop("Intercept")
p(orr.round(3).to_markdown())
pinc=full[["SEQN","p_inc"]]
d=a.merge(pinc,on="SEQN",how="left")
d["ipw"]=1/d.p_inc; d["ipw"]=d.ipw.clip(upper=d.ipw.quantile(.99)); d["ipw"]/=d.ipw.mean()
d["w6"]=d.WTSSCB2Y/3; d["w6ipw"]=d.w6*d.ipw
p(f"Stabilised IPW: median {d.ipw.median():.2f}, range {d.ipw.min():.2f}–{d.ipw.max():.2f} (truncated at 99th pct).")
# ---------- design-based OLS (copied from step 3) ----------
from patsy import dmatrices
from scipy import stats
covf="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
bm={"SSTNT":"hs-cTnT (Roche)","SSTNIA":"hs-cTnI (Abbott)","SSTNIS":"hs-cTnI (Siemens)","SSTNIO":"hs-cTnI (Ortho)","SSBNP":"NT-proBNP"}
d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"])
# negative split
d["grp4"]=np.where((d.grp=="Negative")&(d.SSMSPN>0),"Neg_subLLoQ",d.grp.astype(str))
d["grp4"]=pd.Categorical(d.grp4,["Negative","Neg_subLLoQ","MGIP","MGUS"])
rows=[]
for v,lab in bm.items():
    for wn,wl in [("w6","survey weight"),("w6ipw","survey × IPW")]:
        r=svy_ols(f"ln_{v} ~ C(grp) + {covf}",d,wn)
        for g in ["MGIP","MGUS"]:
            b,lo,hi,pv=r.loc[f"C(grp)[T.{g}]"]; rows.append([lab,wl,"vs all negative",g,f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{pv:.2g}"])
    r=svy_ols(f"ln_{v} ~ C(grp4) + {covf}",d,"w6")
    for g in ["Neg_subLLoQ","MGIP","MGUS"]:
        b,lo,hi,pv=r.loc[f"C(grp4)[T.{g}]"]; rows.append([lab,"survey weight","vs truly negative (0 peaks)",g,f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{pv:.2g}"])
p(f"\n## 6b. Biomarker models: IPW and negative-group split\nTruly negative (0 peaks): {(d.grp4=='Negative').sum()}; negative with sub-LLoQ peaks: {(d.grp4=='Neg_subLLoQ').sum()}.")
p(pd.DataFrame(rows,columns=["biomarker","weights","reference","group","% diff","95% CI","p"]).to_markdown(index=False))
# ---------- mortality ----------
mo=read_mortality(RAW)
s=d.merge(mo,on="SEQN"); s=s[(s.elig==1)&(s.permth_exm>0)].copy()
s["t"]=s.permth_exm/12; s["MGIP"]=(s.grp=="MGIP").astype(int); s["MGUS"]=(s.grp=="MGUS").astype(int)
s["NEGsub"]=(s.grp4=="Neg_subLLoQ").astype(int)
s["lnegfr"]=np.log(s.egfr); s["age10"]=s.age/10; s["age2"]=(s.age-60)**2/100; s["clu"]=s.SDMVSTRA*10+s.SDMVPSU
s=pd.get_dummies(s,columns=["race","cycle"],drop_first=True,dtype=int)
cv=["age10","age2","female","lnegfr","htn","dm","cvd"]+[c for c in s if c.startswith(("race_","cycle_"))]
s["cause"]=np.where(s.mortstat==1,np.where(s.ucod==2,2,np.where(s.ucod==1,1,3)),0)  # 1 heart, 2 cancer, 3 other
s=s.dropna(subset=cv+["w6","w6ipw"]).reset_index(drop=True)
# censoring distribution G(t) (KM of censoring, all subjects)
km=KaplanMeierFitter().fit(s.t,(s.cause==0).astype(int))
G=lambda t: km.survival_function_at_times(t).values
def fg_data(cause_of_interest, step=0.25):
    base=s[["t","cause","w6","w6ipw","clu","MGIP","MGUS","NEGsub"]+cv].copy()
    ev=(base.cause==cause_of_interest).astype(int)
    comp=((base.cause>0)&(base.cause!=cause_of_interest)).values
    a=base[~comp].copy(); a["start"]=0.0; a["stop"]=a.t; a["ev"]=ev[~comp].values; a["gw"]=1.0
    c=base[comp].copy(); tmax=s.t.max()
    tc0=s.t[s.cause==0].min()                      # G(t)=1 before first censoring time
    ti=c.t.values; b0=np.maximum(ti,tc0)
    nst=np.ceil((tmax-b0)/step).astype(int)+1
    idx=np.repeat(np.arange(len(c)),nst); k=np.concatenate([np.arange(n) for n in nst])
    st=np.where(k==0,0.0,b0[idx]+(k-1)*step); sp=np.minimum(b0[idx]+k*step,tmax); sp=np.where(k==0,b0[idx],sp)
    g0=G(ti); gst=G(st)
    gw=np.where(k==0,1.0,np.clip(gst/g0[idx],0,1))
    cc=c.iloc[idx].reset_index(drop=True); cc["start"]=st; cc["stop"]=sp; cc["ev"]=0; cc["gw"]=gw
    out=pd.concat([a.reset_index(drop=True),cc],ignore_index=True)
    out=out[out.stop>out.start].copy()
    for col in ["start","stop","ev","gw","w6","w6ipw","MGIP","MGUS","NEGsub","clu"]+cv: out[col]=out[col].astype(float)
    return out
res=[]
for k,lab in [(2,"Malignant neoplasms"),(1,"Heart disease")]:
    fd=fg_data(k)
    for wn,wl in [("w6","survey weight"),("w6ipw","survey × IPW")]:
        fd["wt"]=fd[wn]*fd.gw
        X=fd[["start","stop","ev","wt","clu","MGIP","MGUS"]+cv]
        c=CoxPHFitter().fit(X,"stop","ev",entry_col="start",weights_col="wt",cluster_col="clu",robust=True)
        for g in ["MGIP","MGUS"]:
            r=c.summary.loc[g]; res.append([lab,"Fine–Gray sHR",wl,g,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
    # cause-specific with IPW for comparison
    s["ev"]=(s.cause==k).astype(int)
    for wn,wl in [("w6ipw","survey × IPW")]:
        X=s[["t","ev",wn,"clu","MGIP","MGUS"]+cv]
        c=CoxPHFitter().fit(X,"t","ev",weights_col=wn,cluster_col="clu",robust=True)
        for g in ["MGIP","MGUS"]:
            r=c.summary.loc[g]; res.append([lab,"cause-specific HR",wl,g,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
s["ev"]=(s.cause>0).astype(int)
for wn,wl in [("w6ipw","survey × IPW")]:
    c=CoxPHFitter().fit(s[["t","ev",wn,"clu","MGIP","MGUS"]+cv],"t","ev",weights_col=wn,cluster_col="clu",robust=True)
    for g in ["MGIP","MGUS"]:
        r=c.summary.loc[g]; res.append(["All-cause","Cox HR",wl,g,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
# truly-negative reference, all-cause and cancer (survey weight)
for k,lab in [(0,"All-cause"),(2,"Malignant neoplasms")]:
    s["ev"]=((s.cause>0) if k==0 else (s.cause==k)).astype(int)
    c=CoxPHFitter().fit(s[["t","ev","w6","clu","NEGsub","MGIP","MGUS"]+cv],"t","ev",weights_col="w6",cluster_col="clu",robust=True)
    for g in ["NEGsub","MGIP","MGUS"]:
        r=c.summary.loc[g]; res.append([lab,"Cox HR, ref = truly negative","survey weight",g,f"{r['exp(coef)']:.2f}",f"{r['exp(coef) lower 95%']:.2f}–{r['exp(coef) upper 95%']:.2f}",f"{r['p']:.2g}"])
p(f"\n## 6c. Mortality: Fine–Gray, IPW, negative split\nn={len(s)}; events: heart {int((s.cause==1).sum())}, cancer {int((s.cause==2).sum())}, other {int((s.cause==3).sum())}. Adjusted as M2; robust SE clustered on stratum×PSU.")
p(pd.DataFrame(res,columns=["outcome","model","weights","term","HR","95% CI","p"]).to_markdown(index=False))
d.drop(columns=[c for c in d.columns if c=="ev"],errors="ignore").to_csv(f"{O}/analytic_dataset_ipw.csv",index=False)
open(f"{O}/06_finegray_ipw.md","w").write("\n".join(L)); print("\n".join(L))
