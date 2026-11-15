"""Figures 2 and 3 (journal style, 600 dpi TIFF + PNG preview).
Renkler Figure 4 ile aynı: mavi = ana (ayarlanmış / ≥LoQ) sonuç, gri = karşılaştırma.
Figure 3 artık survey ağırlıklı ve tasarıma dayalı varyansla (svy_ols); BH-FDR q değerleri fig3_data.csv içinde."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from patsy import dmatrices
from scipy import stats
from nhanes_tools import svy_ols
A,O=sys.argv[1:3]
BLUE="#0072B2"; GREY="#8C8C8C"      # Figure 4 ile aynı mavi
d=pd.read_csv(A); d["grp"]=pd.Categorical(d.grp,["Negative","MGIP","MGUS"]); d["w6"]=d.WTSSCB2Y/3
plt.rcParams.update({"font.family":["Arial","DejaVu Sans"],"font.size":8,"axes.linewidth":0.6,"xtick.major.width":0.6,"ytick.major.width":0.6})
cov="age + I(age**2) + female + C(race) + np.log(egfr) + htn + dm + cvd + C(cycle)"
bm=[("SSTNT","hs-cTnT (Roche)"),("SSTNIA","hs-cTnI (Abbott)"),("SSTNIS","hs-cTnI (Siemens)"),("SSTNIO","hs-cTnI (Ortho)"),("SSBNP","NT-proBNP")]
dd=d.dropna(subset=["egfr","htn","dm","cvd"])
rows=[]
for v,lab in bm:
    for spec,f in [("Unadjusted",f"ln_{v} ~ C(grp)"),("Adjusted",f"ln_{v} ~ C(grp) + {cov}")]:
        r=svy_ols(f,dd)
        for g in ["MGIP","MGUS"]:
            b,lo,hi=r.loc[f"C(grp)[T.{g}]",["b","lo","hi"]]; rows.append([lab,spec,g,np.exp(b),np.exp(lo),np.exp(hi)])
f2=pd.DataFrame(rows,columns=["biomarker","model","group","r","lo","hi"]); f2.to_csv(f"{O}/fig2_data.csv",index=False)
# ---- Figure 2 ----
fig,ax=plt.subplots(figsize=(6.93,4.2))
y=0; yt=[]; ylab=[]
gl={"MGIP":"MGIP","MGUS":"MS-MGUS"}
for v,lab in bm:
    for g in ["MGIP","MGUS"]:
        for spec,off,mk,fc,col in [("Unadjusted",0.17,"o","white",GREY),("Adjusted",-0.17,"o",BLUE,BLUE)]:
            r=f2[(f2.biomarker==lab)&(f2.model==spec)&(f2.group==g)].iloc[0]
            ax.plot([r.lo,r.hi],[y+off]*2,color=col,lw=1.4,solid_capstyle="round")
            ax.plot(r.r,y+off,marker=mk,ms=5,mfc=fc,mec=col,mew=1.2,ls="none")
        yt.append(y); ylab.append(f"{lab} — {gl[g]}"); y-=1
    y-=0.6
ax.axvline(1,color="0.4",lw=0.7,ls=(0,(3,2)))
ax.set_xscale("log"); ticks=[0.8,0.9,1,1.2,1.5,2,3]
ax.set_xticks(ticks); ax.set_xticklabels([f"{(t-1)*100:+.0f}%" if t!=1 else "0%" for t in ticks]); ax.minorticks_off()
ax.set_xlim(0.75,3.3); ax.set_yticks(yt); ax.set_yticklabels(ylab); ax.set_ylim(y+0.3,0.8)
ax.set_xlabel("Difference in geometric mean vs MS-negative (95% CI)")
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.tick_params(axis="y",length=0)
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([],[],marker="o",mfc="white",mec=GREY,mew=1.2,color=GREY,lw=1.4,label="Unadjusted"),
                   Line2D([],[],marker="o",mfc=BLUE,mec=BLUE,color=BLUE,lw=1.4,label="Adjusted*")],
          loc="upper right",frameon=False,handletextpad=0.3)
fig.tight_layout(); fig.savefig(f"{O}/Figure2.tiff",dpi=600,pil_kwargs={"compression":"tiff_lzw"}); fig.savefig(f"{O}/Figure2_preview.png",dpi=200); plt.close(fig)
# ---- Figure 3: inter-assay ratios in MS-MGUS vs negative, all >0 vs >=LoQ ----
loq={"SSTNT":6,"SSTNIA":2.3,"SSTNIS":2.5,"SSTNIO":1.23}; nm={"SSTNT":"TnT Roche","SSTNIA":"TnI Abbott","SSTNIS":"TnI Siemens","SSTNIO":"TnI Ortho"}
pairs=[("SSTNIA","SSTNT"),("SSTNIS","SSTNT"),("SSTNIO","SSTNT"),("SSTNIA","SSTNIS"),("SSTNIA","SSTNIO"),("SSTNIS","SSTNIO")]
rows=[]
for a,b in pairs:
    for sub in ["All results > 0","Both ≥ LoQ"]:
        x=dd[(dd[a]>0)&(dd[b]>0)].copy()
        if sub!="All results > 0": x=x[(x[a]>=loq[a])&(x[b]>=loq[b])]
        x["dr"]=np.log(x[a])-np.log(x[b])
        r=svy_ols(f"dr ~ C(grp) + {cov}",x)                # survey ağırlıklı, strata + PSU varyansı
        t="C(grp)[T.MGUS]"
        rows.append([f"{nm[a]} / {nm[b]}",sub,len(x),np.exp(r.loc[t,"b"]),np.exp(r.loc[t,"lo"]),np.exp(r.loc[t,"hi"]),r.loc[t,"p"]])
f3=pd.DataFrame(rows,columns=["ratio","subset","n","r","lo","hi","p"])
from statsmodels.stats.multitest import multipletests
f3["q_BH"]=np.nan
for sub in f3.subset.unique():                                # FDR, her alt küme içinde 6 oran
    m_=f3.subset==sub; f3.loc[m_,"q_BH"]=multipletests(f3.loc[m_,"p"],method="fdr_bh")[1]
f3.to_csv(f"{O}/fig3_data.csv",index=False)
fig,ax=plt.subplots(figsize=(6.93,3.3))
y=0; yt=[]; ylab=[]
for pr in f3.ratio.unique():
    for sub,off,fc,col in [("All results > 0",0.17,"white",GREY),("Both ≥ LoQ",-0.17,BLUE,BLUE)]:
        r=f3[(f3.ratio==pr)&(f3.subset==sub)].iloc[0]
        ax.plot([r.lo,r.hi],[y+off]*2,color=col,lw=1.4,solid_capstyle="round")
        ax.plot(r.r,y+off,marker="s",ms=4.8,mfc=fc,mec=col,mew=1.2,ls="none")
    yt.append(y); ylab.append(pr); y-=1
ax.axvline(1,color="0.4",lw=0.7,ls=(0,(3,2)))
ax.set_xscale("log"); ticks=[0.8,0.9,1,1.1,1.2]
ax.set_xticks(ticks); ax.set_xticklabels([f"{(t-1)*100:+.0f}%" if t!=1 else "0%" for t in ticks]); ax.minorticks_off()
ax.set_xlim(0.75,1.25); ticks=[0.8,0.9,1,1.1,1.2]; ax.set_yticks(yt); ax.set_yticklabels(ylab); ax.set_ylim(y+0.4,0.6)
ax.set_xlabel("Adjusted difference in assay ratio, MS-MGUS vs MS-negative (95% CI)")
for s in ["top","right"]: ax.spines[s].set_visible(False)
ax.tick_params(axis="y",length=0)
ax.legend(handles=[Line2D([],[],marker="s",mfc="white",mec=GREY,mew=1.2,color=GREY,lw=1.4,label="All results > 0"),
                   Line2D([],[],marker="s",mfc=BLUE,mec=BLUE,color=BLUE,lw=1.4,label="Both results ≥ LoQ")],
          loc="lower right",frameon=False,handletextpad=0.3)
fig.tight_layout(); fig.savefig(f"{O}/Figure3.tiff",dpi=600,pil_kwargs={"compression":"tiff_lzw"}); fig.savefig(f"{O}/Figure3_preview.png",dpi=200); plt.close(fig)
print(f2.round(3).to_string()); print(f3.round(3).to_string())
