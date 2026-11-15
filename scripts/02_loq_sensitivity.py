"""Step 2: assay-discordance restricted to results above blinding/LoD threshold (comment code 0) in both assays."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
d=pd.read_csv(sys.argv[1]); O=sys.argv[2]
d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"])
for c in ["SSTNTLC","SSTNIALC","SSTNISLC","SSTNIOLC"]: d[c]=d[c].round()
lc={"SSTNT":"SSTNTLC","SSTNIA":"SSTNIALC","SSTNIS":"SSTNISLC","SSTNIO":"SSTNIOLC"}
nm={"SSTNT":"cTnT Roche","SSTNIA":"cTnI Abbott","SSTNIS":"cTnI Siemens","SSTNIO":"cTnI Ortho"}
L=["# Step 2 · discordance restricted to quantifiable results (comment code 0 in both assays)\n"]
L.append("Comment-code distribution (MS cohort):")
for v,c in lc.items(): L.append(f"- {nm[v]}: "+str(d[c].value_counts(dropna=False).to_dict())+f"; min value with code 0 = {d.loc[d[c]==0,v].min()}")
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
d["igg_mg"]=((d.grp!="Negative")&(d.p1_heavy=="IgG")).astype(int); d["oth_mg"]=((d.grp!="Negative")&(d.p1_heavy!="IgG")).astype(int)
pairs=[("SSTNIA","SSTNT"),("SSTNIS","SSTNT"),("SSTNIO","SSTNT"),("SSTNIA","SSTNIS"),("SSTNIA","SSTNIO"),("SSTNIS","SSTNIO")]
rows=[]
for a,b in pairs:
  for restr in ["all >0","both code 0","both code 0 & pristine"]:
    dd=d[(d[a]>0)&(d[b]>0)].copy()
    if restr!="all >0": dd=dd[(dd[lc[a]]==0)&(dd[lc[b]]==0)]
    if "pristine" in restr: dd=dd[dd.SSPRISTP==1]
    dd["dr"]=np.log(dd[a])-np.log(dd[b])
    for expo,terms in [("C(grp)",["C(grp)[T.MGIP]","C(grp)[T.MGUS]"]),("igg_mg + oth_mg",["igg_mg","oth_mg"])]:
      m=smf.ols(f"dr ~ {expo} + {cov}",data=dd).fit(cov_type="HC3")
      for t in terms:
        e=m.params[t]; lo,hi=m.conf_int().loc[t]
        rows.append([f"{nm[a]} / {nm[b]}",restr,t.replace("C(grp)[T.","").replace("]",""),int(m.nobs),int((dd.grp=="MGUS").sum()),f"{(np.exp(e)-1)*100:+.1f}",f"{(np.exp(lo)-1)*100:+.1f} to {(np.exp(hi)-1)*100:+.1f}",f"{m.pvalues[t]:.2g}"])
L.append("\n"+pd.DataFrame(rows,columns=["ratio","subset","exposure","n","n MGUS","% diff vs Neg","95% CI","p"]).to_markdown(index=False))
open(f"{O}/02_loq_sensitivity.md","w").write("\n".join(L)); print("\n".join(L))
