"""NHANES 1999-2004: MS-detected monoclonal gammopathy vs hs-cTn / NT-proBNP.
Step 1: merge + descriptive + exploratory adjusted models (unweighted, HC3 SE)."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
R = sys.argv[1]; O = sys.argv[2]
rd = lambda f: pd.read_sas(f"{R}/{f}.xpt", format="xport")
def cat3(fs, cyc=None):
    out=[]
    for i,f in enumerate(fs):
        d=rd(f); 
        if cyc: d["cycle"]=cyc[i]
        out.append(d)
    return pd.concat(out, ignore_index=True)
CY=["1999-2000","2001-2002","2003-2004"]
mg  = cat3(["SSMGMS_A","SSMGMS_B","SSMGMS_C"], CY)
dem = cat3(["DEMO","DEMO_B","DEMO_C"])[["SEQN","RIAGENDR","RIDAGEYR","RIDRETH1","SDMVPSU","SDMVSTRA","WTMEC2YR","WTMEC4YR","DMDEDUC2","INDFMPIR"]]
trp = rd("SSTROP_A")
bnp = rd("SSBNP_A")[["SEQN","SSBNP","SSPRIS"]].rename(columns={"SSPRIS":"PRIS_BNP"})
crd = rd("SSCARD_A")[["SEQN","SSCYST","SSB2M"]]
cr  = pd.concat([rd("LAB18")[["SEQN","LBXSCR"]], rd("L40_B")[["SEQN","LBDSCR"]].rename(columns={"LBDSCR":"LBXSCR"}), rd("L40_C")[["SEQN","LBXSCR"]]])
mcq = cat3(["MCQ","MCQ_B","MCQ_C"])[["SEQN","MCQ160B","MCQ160C","MCQ160E","MCQ160F"]]
bpq = cat3(["BPQ","BPQ_B","BPQ_C"])[["SEQN","BPQ020"]]
diq = cat3(["DIQ","DIQ_B","DIQ_C"])[["SEQN","DIQ010"]]
# Yaşam tarzı / sosyoekonomik kovaryatlar (15 Kasım 2026): kotinin, sigara anketi, BMI
cot = pd.concat([rd("LAB06")[["SEQN","LBXCOT"]], rd("L06_B")[["SEQN","LBXCOT"]], rd("L06COT_C")[["SEQN","LBXCOT"]]])
smq = cat3(["SMQ","SMQ_B","SMQ_C"])[["SEQN","SMQ020","SMQ040"]]
bmx = cat3(["BMX","BMX_B","BMX_C"])[["SEQN","BMXBMI"]]
d = mg.merge(dem,on="SEQN",how="left")
for x in [trp,bnp,crd,cr,mcq,bpq,diq,cot,smq,bmx]: d=d.merge(x,on="SEQN",how="left")
d = d.mask(d.abs()<1e-60, 0) if False else d
num = d.select_dtypes("number").columns; d[num]=d[num].where(~(d[num].abs()<1e-60),0)

flow = {"SSMGMS records (age>=40)":len(d)}
d = d[d.SSMSDIAG.isin([1,2,3])].copy(); flow["valid MS classification"]=len(d)
d["grp"]=d.SSMSDIAG.map({3:"Negative",2:"MGIP",1:"MGUS"})
d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"])
d["female"]=(d.RIAGENDR==2).astype(int); d["age"]=d.RIDAGEYR
d["race"]=d.RIDRETH1.map({1:"MexAm",2:"OtherHisp",3:"NHWhite",4:"NHBlack",5:"Other"})
import os
c=d.SSCYST; k=0.8
d["egfr_cys2012"]=133*np.minimum(c/k,1)**-0.499*np.maximum(c/k,1)**-1.328*0.996**d.age*np.where(d.female==1,0.932,1)
# creatinine standardisation (NHANES/Selvin 2007): 1999-2000 Y=1.013X+0.147; 2001-2004 no correction
d["scr_std"]=np.where(d.cycle=="1999-2000",1.013*d.LBXSCR+0.147,d.LBXSCR)
f=d.female==1; kap=np.where(f,0.7,0.9); a=np.where(f,-0.219,-0.144); s=d.scr_std
d["egfr_crcys2021"]=135*np.minimum(s/kap,1)**a*np.maximum(s/kap,1)**-0.544*np.minimum(c/0.8,1)**-0.323*np.maximum(c/0.8,1)**-0.778*0.9961**d.age*np.where(f,0.963,1)
# CKD-EPI 2021 yalnızca kreatinin (duyarlılık: paraprotein sistatin C ölçümünü etkileyebilir)
d["egfr_cr2021"]=142*np.minimum(s/kap,1)**np.where(f,-0.241,-0.302)*np.maximum(s/kap,1)**-1.200*0.9938**d.age*np.where(f,1.012,1)
EG=os.environ.get("EGFR","crcys2021")
d["egfr"]=d["egfr_"+EG]
yn=lambda s:(s==1).astype(float).where(s.isin([1,2]))
d["htn"]=yn(d.BPQ020); d["dm"]=yn(d.DIQ010)
d["cvd"]=((d[["MCQ160B","MCQ160C","MCQ160E","MCQ160F"]]==1).any(axis=1)).astype(int)
# Sigara: anket (≥100 sigara + şimdi içiyor mu) + kotinin >10 ng/mL aktif içicilik olarak
sm=pd.Series(np.nan,index=d.index,dtype=object)
sm[d.SMQ020==2]="never"; sm[(d.SMQ020==1)&(d.SMQ040==3)]="former"; sm[(d.SMQ020==1)&d.SMQ040.isin([1,2])]="current"
sm[d.LBXCOT>10]="current"
d["smoke"]=sm
d["bmi"]=d.BMXBMI
d["educ"]=d.DMDEDUC2.map({1:"<HS",2:"<HS",3:"HS",4:">HS",5:">HS"})
d["pir"]=d.INDFMPIR
t=d.SSMSP1T
d["p1_heavy"]=t.map({1:"IgA",4:"IgA",5:"IgA",2:"IgG",6:"IgG",7:"IgG",3:"IgM",8:"IgM",9:"IgM",10:"LC only",11:"LC only"})
d["p1_light"]=t.map({4:"kappa",6:"kappa",8:"kappa",10:"kappa",5:"lambda",7:"lambda",9:"lambda",11:"lambda"})
d["lambda_any"]=0
for i in list(range(1,10))+["A","B"]:
    col=f"SSMSP{i}T"
    if col in d: d.loc[d[col].isin([5,7,9,11]),"lambda_any"]=1
d["mprot"]=d.SSMSMAX.fillna(0)
d["flc_abn"]=((d.SSMSFLC<0.26)|(d.SSMSFLC>1.65)).astype(int)
# 6-year surplus weight
d["w6"] = np.where(d.cycle.isin(CY[:2]), d.WTSSCB4Y * 2/3, d.WTSSCB2Y / 3)
d["wmec"] = np.where(d.cycle.isin(CY[:2]), d.WTMEC4YR * 2/3, d.WTMEC2YR / 3)
assert d.loc[d.WTSSCB2Y.notna(), "w6"].notna().all()
assert (d.w6.dropna() > 0).all()
bm={"SSTNT":"hs-cTnT (Roche)","SSTNIA":"hs-cTnI (Abbott)","SSTNIS":"hs-cTnI (Siemens)","SSTNIO":"hs-cTnI (Ortho)","SSBNP":"NT-proBNP"}
for v in bm:
    pos=d[v][d[v]>0]; fl=pos.min()/2 if len(pos) else 0.01
    d["ln_"+v]=np.log(d[v].clip(lower=fl))
flow["with hs-cTnT"]=d.SSTNT.notna().sum(); flow["with hs-cTnI Abbott"]=d.SSTNIA.notna().sum()
flow["with all 4 hs-cTn"]=d[list(bm)[:4]].notna().all(axis=1).sum(); flow["with NT-proBNP"]=d.SSBNP.notna().sum()
flow["with cystatin C"]=d.SSCYST.notna().sum(); flow["with eGFR ("+EG+")"]=d.egfr.notna().sum(); flow["pristine troponin sample"]=(d.SSPRISTP==1).sum()
d["elev_tnt"]=(d.SSTNT>=14).astype(float).where(d.SSTNT.notna())
d["elev_tnia"]=(d.SSTNIA>=np.where(d.female==1,16,34)).astype(float).where(d.SSTNIA.notna())
d["elev_bnp"]=(d.SSBNP>=125).astype(float).where(d.SSBNP.notna())
d.to_csv(f"{O}/analytic_dataset.csv",index=False)

L=[]; p=lambda *a: L.append(" ".join(str(x) for x in a))
p("# NHANES 1999–2004 · MS monoclonal gammopathy × cardiac biomarkers — step 1\n")
p("## Flow"); [p(f"- {k}: {v}") for k,v in flow.items()]
p("\n## Classification by cycle (n, unweighted %)")
p(pd.crosstab(d.cycle,d.grp,margins=True).to_markdown())
ww=d.dropna(subset=["w6"])
p("\nWeighted prevalence (combined 6-year surplus cardiac-biomarker weight, n with weight=%d):"%len(ww))
for g in ["MGIP","MGUS"]: p(f"- {g}: {np.average(ww.grp==g,weights=ww.w6)*100:.1f}%")
def mq(s): s=s.dropna(); return f"{s.median():.2f} ({s.quantile(.25):.2f}–{s.quantile(.75):.2f})" if len(s) else ""
p("\n## Characteristics by group")
rows={}
for g,x in d.groupby("grp",observed=True):
    rows[g]={"n":len(x),"age, mean":f"{x.age.mean():.1f}","female %":f"{x.female.mean()*100:.1f}",
     "eGFR median (IQR)":mq(x.egfr),"HTN %":f"{x.htn.mean()*100:.1f}","DM %":f"{x.dm.mean()*100:.1f}","CVD %":f"{x.cvd.mean()*100:.1f}",
     "M-protein g/L median (IQR)":mq(x.SSMSMAX),"FLC ratio median (IQR)":mq(x.SSMSFLC),"abnormal FLC ratio %":f"{x.flc_abn.mean()*100:.1f}"}
    for v,n in bm.items(): rows[g][n+" median (IQR)"]=mq(x[v])
    rows[g]["hs-cTnT >=14 ng/L %"]=f"{x.elev_tnt.mean()*100:.1f}"
    rows[g]["Abbott hs-cTnI > sex 99th %"]=f"{x.elev_tnia.mean()*100:.1f}"
    rows[g]["NT-proBNP >=125 %"]=f"{x.elev_bnp.mean()*100:.1f}"
p(pd.DataFrame(rows).to_markdown())
p("\n## Dominant-peak isotype (MG-positive)")
p(pd.crosstab(d.p1_heavy,d.grp).to_markdown()); p(pd.crosstab(d.p1_light,d.grp).to_markdown())

cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
res=[]
def fit(y,expo,data,label):
    m=smf.ols(f"{y} ~ {expo} + {cov}",data=data).fit(cov_type="HC3")
    for term in m.params.index:
        if term.startswith(expo.split("(")[0]) or term.startswith("C(grp") or term in ("lambda_any","np.log(mprot)"):
            if "race" in term or "cycle" in term: continue
            b,lo,hi=m.params[term],*m.conf_int().loc[term]
            res.append([label,y.replace("ln_",""),term,len(m.model.endog),f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{m.pvalues[term]:.3g}"])
for v in bm: fit("ln_"+v,"C(grp)",d,"All: group vs Negative")
pos=d[d.grp!="Negative"].copy(); pos["lnmp"]=np.log(pos.SSMSMAX.clip(lower=0.015))
for v in bm: fit("ln_"+v,"lambda_any",pos,"MG+: any lambda peak")
for v in bm:
    m=smf.ols(f"ln_{v} ~ lnmp + {cov}",data=pos).fit(cov_type="HC3"); b=m.params.lnmp; lo,hi=m.conf_int().loc["lnmp"]
    res.append(["MG+: per e-fold M-protein",v,"lnmp",len(m.model.endog),f"{(np.exp(b)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{m.pvalues['lnmp']:.3g}"])
p("\n## Exploratory adjusted models (OLS on ln biomarker, HC3 SE, unweighted)\nAdjusted for age, age², sex, race/ethnicity, ln eGFRcys, HTN, DM, CVD, cycle. Effect = % difference in geometric mean.")
p(pd.DataFrame(res,columns=["model","biomarker","term","n","% diff","95% CI","p"]).to_markdown(index=False))

# assay discordance: ln(TnI_x) - ln(TnT) and between TnI assays
res=[]
pairs=[("SSTNIA","SSTNT"),("SSTNIS","SSTNT"),("SSTNIO","SSTNT"),("SSTNIA","SSTNIS"),("SSTNIA","SSTNIO"),("SSTNIS","SSTNIO")]
for a,b in pairs:
    dd=d.copy(); dd["dr"]=dd["ln_"+a]-dd["ln_"+b]
    dd=dd[(dd[a]>0)&(dd[b]>0)]
    m=smf.ols(f"dr ~ C(grp) + {cov}",data=dd).fit(cov_type="HC3")
    for g in ["MGIP","MGUS"]:
        t=f"C(grp)[T.{g}]"; e=m.params[t]; lo,hi=m.conf_int().loc[t]
        res.append([f"{bm[a]} / {bm[b]}",g,len(m.model.endog),f"{(np.exp(e)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{m.pvalues[t]:.3g}"])
    # IgG-dominant peak among MG+
p("\n## Assay discordance: adjusted % difference in concentration ratio vs Negative (both assays > 0)")
p(pd.DataFrame(res,columns=["ratio","group","n","% diff","95% CI","p"]).to_markdown(index=False))
res=[]
pos2=d.copy(); pos2["igg_mg"]=((pos2.grp!="Negative")&(pos2.p1_heavy=="IgG")).astype(int); pos2["oth_mg"]=((pos2.grp!="Negative")&(pos2.p1_heavy!="IgG")).astype(int)
for a,b in pairs:
    dd=pos2[(pos2[a]>0)&(pos2[b]>0)].copy(); dd["dr"]=dd["ln_"+a]-dd["ln_"+b]
    m=smf.ols(f"dr ~ igg_mg + oth_mg + {cov}",data=dd).fit(cov_type="HC3")
    for t in ["igg_mg","oth_mg"]:
        e=m.params[t]; lo,hi=m.conf_int().loc[t]
        res.append([f"{bm[a]} / {bm[b]}","IgG-dominant MG" if t=="igg_mg" else "non-IgG MG",f"{(np.exp(e)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{m.pvalues[t]:.3g}"])
p("\n### By dominant heavy chain (vs Negative)")
p(pd.DataFrame(res,columns=["ratio","group","% diff","95% CI","p"]).to_markdown(index=False))
open(f"{O}/01_results.md","w").write("\n".join(L)); print("\n".join(L))
