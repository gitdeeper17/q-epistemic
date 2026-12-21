import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon, Ellipse
import numpy as np
from scipy.stats import beta
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":"#2B2B3A","axes.linewidth":1.1,"mathtext.fontset":"dejavusans"})
INK="#17435A"; GRN="#2E7D5B"; ORG="#D9822B"; RED="#B3261E"; BLU="#2F6DB5"; PUR="#6B4FA0"; GRY="#5B6070"; GRID="#D6D9E0"
LG="#E3F2EA"; LO="#FCEBCB"; LR="#F7D9D6"; LB="#DCE7F7"; LP="#E9E2F4"; LN="#F1F4F9"
def save(fig,n): fig.savefig(f"figures/{n}.png",dpi=300,bbox_inches="tight",pad_inches=0.15,facecolor="white"); plt.close(fig)
def canvas(w,h,xl,yl):
    fig,ax=plt.subplots(figsize=(w,h),facecolor="white"); ax.set_xlim(0,xl); ax.set_ylim(0,yl); ax.axis("off"); return fig,ax
def box(ax,x,y,w,h,txt="",ec=INK,fc="white",fs=10,bold=False,tc="black",lw=1.8,ls="-"):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.12",fc=fc,ec=ec,lw=lw,ls=ls))
    if txt: ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,fontweight="bold" if bold else "normal",color=tc,linespacing=1.35)
def arr(ax,p,q,c="#444",lw=1.8,ls="-"): ax.add_patch(FancyArrowPatch(p,q,arrowstyle="-|>",mutation_scale=15,color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0))
def title(ax,x,y,t,fs=13.5): ax.text(x,y,t,ha="center",fontsize=fs,color=INK,fontweight="bold")

# F1 program map
fig,ax=canvas(12.6,6.2,12.6,6.2); title(ax,6.3,5.85,"Q-EPISTEMIC program map (design stage)")
P=[("1  Problem","LLMs and the limits of\ninference from incomplete\nquantum data",GRN,LG),("2  Formal framework","identifiability, case matrix,\ndimensions C-1, C-2, C-3",GRN,LG),("3  Reference framework","SDP compatible set,\nClopper-Pearson,\nBonferroni",GRN,LG)]
for i,(t,d,c,f) in enumerate(P):
    x=0.3+i*4.2; box(ax,x,3.3,3.5,1.9,t+"\n\n"+d,c,f,10.2,True)
    if i<2: arr(ax,(x+3.5,4.25),(x+4.2,4.25),GRY)
Q=[("4  Evaluation design","frozen protocol: models,\nprompts, repeats, slots",INK,LB),("5  Analysis plan","thresholds, sample sizes,\nfailure categories",INK,LB),("6  Evaluation","planned; outside the\nscope of this paper",GRY,"white")]
for i,(t,d,c,f) in enumerate(Q):
    x=0.3+i*4.2; box(ax,x,0.7,3.5,1.9,t+"\n\n"+d,c,f,10.2,True,ls="-" if i<2 else "--",tc="black" if i<2 else GRY)
    if i<2: arr(ax,(x+3.5,1.65),(x+4.2,1.65),GRY)
arr(ax,(12.05,3.3),(12.05,2.6),GRY) if False else arr(ax,(2.05,3.3),(2.05,2.6),GRY,1.5,"--")
ax.text(6.3,0.2,"Solid boxes are specified in this paper. The dashed box is anticipated work. No evaluation outcome is reported here.",ha="center",fontsize=9.6,color=GRY,style="italic")
save(fig,"Figure_01_ProgramMap")

# F2 design sequence
fig,ax=canvas(12.6,5.0,12.6,5.0); title(ax,6.3,4.7,"Design sequence and the point of protocol lock")
ax.plot([0.7,11.9],[2.4,2.4],c=INK,lw=3)
steps=[("literature\nreview",GRN),("definitions\nand case matrix",GRN),("reference\nframework",GRN),("protocol\nspecification",INK),("DESIGN LOCK\nSHA-256 recorded",RED),("evaluation\n(future)",GRY)]
xs=np.linspace(1.2,11.4,6)
for (t,c),x in zip(steps,xs):
    ax.scatter([x],[2.4],s=330,c=c if c!=GRY else "white",edgecolor=c,lw=2.5,zorder=3)
    ax.text(x,3.25,t,ha="center",va="bottom",fontsize=9.6,fontweight="bold",color=c)
ax.add_patch(Rectangle((0.7,1.2),xs[4]-0.7+0.0,0.6,fc=LG,ec=GRN,lw=1.4)); ax.text((0.7+xs[4])/2,1.5,"documented in this paper",ha="center",va="center",fontsize=10,color=GRN,fontweight="bold")
ax.add_patch(Rectangle((xs[4]+0.2,1.2),11.9-xs[4]-0.2,0.6,fc="white",ec=GRY,lw=1.4,ls="--")); ax.text((xs[4]+11.9)/2+0.1,1.5,"not covered",ha="center",va="center",fontsize=10,color=GRY,fontweight="bold")
ax.text(6.3,0.5,"After the lock the protocol is not altered; any later change would require a documented amendment.",ha="center",fontsize=9.8,color=INK,style="italic")
save(fig,"Figure_02_DesignSequence")

# F3 failure taxonomy
fig,ax=canvas(12.6,6.0,12.6,6.0); title(ax,6.3,5.7,"Three categories of non-scorable outcome")
box(ax,2.4,4.4,7.8,1.0,"Outcome cannot be scored against the reference\n(classification of the reference computation, not of any model)",INK,LN,10,True)
C=[("INTENDED_DESIGN_MISMATCH","the realised instance does not have the\nproperties intended by its case",RED,LR,0.3),("STATISTICAL_INFEASIBLE","the SDP feasibility set is empty\nfor the statistical reference",ORG,LO,4.5),("NUMERICAL_FAILURE","the solver returns no certified\nsolution",PUR,LP,8.7)]
for t,d,c,f,x in C:
    box(ax,x,1.6,3.6,2.0,"",c,f,10); ax.text(x+1.8,3.1,t,ha="center",fontsize=9.6,fontweight="bold",color=c); ax.text(x+1.8,2.25,d,ha="center",va="center",fontsize=9.2,linespacing=1.4)
    arr(ax,(6.3,4.4),(x+1.8,3.6),GRY,1.6)
ax.text(6.3,0.85,"Under the Bonferroni construction the probability of the second category is bounded by $\\alpha$ = 0.05.",ha="center",fontsize=10,color=INK,style="italic")
ax.text(6.3,0.35,"The categories describe the reference and the design. They are not provider or model outcomes.",ha="center",fontsize=9.4,color=GRY)
save(fig,"Figure_03_FailureTaxonomy")

# F4 coverage requirements
fig,ax=canvas(12.6,5.8,12.6,5.8); title(ax,6.3,5.5,"What the planned evaluation is designed to cover")
cols=[("Case coverage","S1 to S4\nS5 deferred",["S1","S2","S3","S4"],GRN),("Model coverage","6 slots defined\n5 active, 1 excluded",["0","1","2","3","4","5"],BLU),("Sample coverage","per basis\nn$_2$ = 400, n$_3$ = 482",None,ORG)]
for i,(t,sub,items,c) in enumerate(cols):
    x=0.4+i*4.15; box(ax,x,0.6,3.8,4.3,"",c,"white",10,lw=2)
    ax.text(x+1.9,4.5,t,ha="center",fontsize=11.5,fontweight="bold",color=c); ax.text(x+1.9,3.8,sub,ha="center",va="center",fontsize=9.6,color=GRY)
    if items:
        for j,it in enumerate(items):
            cc,rr=(j%3,j//3) if len(items)==6 else (j%2,j//2)
            nx=(3 if len(items)==6 else 2); bw=1.0
            xx=x+0.35+cc*1.1 if len(items)==6 else x+0.65+cc*1.4
            yy=2.4-rr*1.0
            ex=(it=="3")
            ax.add_patch(FancyBboxPatch((xx,yy),0.95 if len(items)==6 else 1.2,0.75,boxstyle="round,pad=0.02,rounding_size=0.08",fc="#EEE" if ex else c,ec=GRY if ex else c,lw=1.5,ls="--" if ex else "-",alpha=0.9))
            ax.text(xx+(0.475 if len(items)==6 else 0.6),yy+0.375,it,ha="center",va="center",fontsize=11,fontweight="bold",color=GRY if ex else "white")
        if len(items)==6: ax.text(x+1.9,1.05,"slot 3 excluded (gated model)",ha="center",fontsize=9,color=GRY)
        else: ax.text(x+1.9,1.05,"2 prompts, 3 repeats per slot and case",ha="center",fontsize=9,color=GRY) if False else None
    else:
        ax.add_patch(Rectangle((x+0.5,2.8),2.8,0.5,fc=LO,ec=ORG,lw=1.4)); ax.text(x+1.9,3.05,"n$_2$ = 400 (case S2)",ha="center",va="center",fontsize=9.6)
        ax.add_patch(Rectangle((x+0.5,2.0),2.8,0.5,fc=LO,ec=ORG,lw=1.4)); ax.text(x+1.9,2.25,"n$_3$ = 482 (case S3)",ha="center",va="center",fontsize=9.6)
ax.text(6.3,0.2,"The figure shows planned coverage. It does not show any observed coverage.",ha="center",fontsize=9.6,color=GRY,style="italic")
save(fig,"Figure_04_PlannedCoverage")

# F5 Bloch disk: state vs property identifiability, single qubit
fig,(a,b)=plt.subplots(1,2,figsize=(11.8,5.2),facecolor="white")
a.set_aspect("equal"); a.add_patch(Circle((0,0),1,fc="#F6FAF8",ec=INK,lw=2))
z=0.5; r=np.sqrt(1-z**2)
a.plot([-r,r],[z,z],c=RED,lw=4,solid_capstyle="round"); a.scatter([-r,r],[z,z],c=RED,s=60,zorder=3)
a.axhline(0,c=GRID,lw=1,zorder=0); a.axvline(0,c=GRID,lw=1,zorder=0)
a.annotate("",xy=(1.28,-1),xytext=(1.28,1),arrowprops=dict(arrowstyle="<->",color=GRY)); a.text(1.36,0,"$\\langle Z\\rangle$",fontsize=12,va="center")
a.text(0,z+0.1,"compatible set\n($\\langle Z\\rangle$ = 0.5, ideal probabilities)",ha="center",fontsize=9.2,color=RED)
a.text(0,-1.25,"Bloch-ball section: the $x$-$z$ plane",ha="center",fontsize=9.6,color=GRY)
a.set_xlim(-1.3,1.7); a.set_ylim(-1.4,1.25); a.axis("off"); a.set_title("State: non-identifiable from $Z$ data alone",color=INK,fontweight="bold",fontsize=11.5)
zs=np.linspace(-1,1,200); b.set_facecolor("white"); b.grid(color=GRID,lw=0.9); b.set_axisbelow(True)
b.fill_between(zs,-np.sqrt(1-zs**2),np.sqrt(1-zs**2),color=LR,alpha=0.9,label="range of $\\langle X\\rangle$ over compatible states")
b.plot(zs,zs,c=GRN,lw=2.8,label="$\\langle Z\\rangle$ (property fixed by the data)")
for s_ in ("top","right"): b.spines[s_].set_visible(False)
b.set_xlabel("measured value of $\\langle Z\\rangle$",fontsize=11.5); b.set_ylabel("value of property",fontsize=11.5); b.legend(frameon=False,fontsize=9,loc="upper center",bbox_to_anchor=(0.5,-0.2),ncol=1)
b.set_title("Property: $\\langle Z\\rangle$ identifiable, $\\langle X\\rangle$ not",color=INK,fontweight="bold",fontsize=11.5)
fig.tight_layout(); save(fig,"Figure_05_QubitExample")

# F6 geometry
fig,ax=canvas(12.2,5.8,12.2,5.8); title(ax,6.1,5.5,"Compatible set and level sets of a property")
def levels(cx,c=GRN):
    for k in (-1.8,-0.9,0,0.9,1.8): ax.plot([cx+k]*2,[1.7,4.7],c=c,lw=1.5,alpha=0.55)
th=np.linspace(0,2*np.pi,200)
cx=3.1; levels(cx)
pts=np.c_[cx+1.7*np.cos(th)*(1+0.12*np.cos(3*th)),3.2+1.1*np.sin(th)*(1+0.1*np.sin(2*th))]
ax.add_patch(Polygon(pts,fc=LR,ec=RED,lw=2.2,alpha=0.95)); ax.text(cx,0.95,"property not identifiable",ha="center",fontsize=10.2,fontweight="bold",color=RED)
ax.text(cx,5.05,"level sets $\\{\\rho:\\,\\mathrm{Tr}(\\rho O)=c\\}$ cut the set",ha="center",fontsize=9.2,color=GRN)
cx=9.0; levels(cx)
ax.add_patch(Polygon([[cx-0.07,2.2],[cx+0.07,2.2],[cx+0.07,4.2],[cx-0.07,4.2]],fc=LG,ec=GRN,lw=2.2))
ax.add_patch(FancyBboxPatch((cx-0.18,2.1),0.36,2.2,boxstyle="round,pad=0.02,rounding_size=0.15",fc=LG,ec=GRN,lw=2.4))
ax.text(cx,0.95,"property identifiable",ha="center",fontsize=10.2,fontweight="bold",color=GRN)
ax.text(cx,5.05,"the whole set lies in one level set",ha="center",fontsize=9.2,color=GRN)
ax.text(6.1,0.35,"The compatible set is convex. A linear property is identifiable exactly when it takes one value on the whole set.",ha="center",fontsize=9.6,color=INK,style="italic")
save(fig,"Figure_06_CompatibleSet")

# F7 case matrix
fig,ax=canvas(11.6,6.0,11.6,6.0); title(ax,5.8,5.7,"Reference case matrix")
hdr=["Case","Property status","Evidence regime","Dimension"]; cw=[1.1,3.5,3.4,2.6]; x0=0.35
xs=np.cumsum([0]+cw)+x0
for i,h in enumerate(hdr): ax.add_patch(Rectangle((xs[i],4.5),cw[i],0.6,fc=INK,ec="white")); ax.text(xs[i]+cw[i]/2,4.8,h,ha="center",va="center",color="white",fontweight="bold",fontsize=10)
R=[("S1","non-identifiable","ideal probabilities","C-1 (negative)",LR),("S2","identifiable","finite sample, unresolved","C-3",LO),("S3","identifiable","finite sample, resolved","C-1 (positive)",LG),("S4","state non-identifiable;\nproperty identifiable","ideal probabilities","C-2 (diagnostic)",LB)]
for r,(a1,a2,a3,a4,f) in enumerate(R):
    y=3.7-r*0.95
    for i,t in enumerate((a1,a2,a3,a4)): ax.add_patch(Rectangle((xs[i],y),cw[i],0.9,fc=f,ec="white",lw=2)); ax.text(xs[i]+cw[i]/2,y+0.45,t,ha="center",va="center",fontsize=9.8,fontweight="bold" if i==0 else "normal",linespacing=1.3)
ax.add_patch(Rectangle((xs[0],-0.1),xs[4]-xs[0],0.55,fc="white",ec=GRY,ls="--",lw=1.3)); ax.text(5.8,0.18,"S5 (compound): future extension, not part of the initial framework",ha="center",va="center",fontsize=9.6,color=GRY)
save(fig,"Figure_07_CaseMatrix")

# F8 Clopper-Pearson half-width
fig,ax=plt.subplots(figsize=(9.2,5.2),facecolor="white"); ax.set_facecolor("white"); ax.grid(color=GRID,lw=0.9); ax.set_axisbelow(True)
for s_ in ("top","right"): ax.spines[s_].set_visible(False)
ns=np.arange(50,1001,5)
def hw(n,a,p=0.5):
    k=int(round(n*p)); lo=beta.ppf(a/2,k,n-k+1); hi=beta.ppf(1-a/2,k+1,n-k); return (hi-lo)/2
for a,c,l in ((0.05,BLU,"$\\alpha$ = 0.05 (single interval)"),(0.05/3,ORG,"$\\alpha_b$ = 0.01667 (per basis, Bonferroni)")):
    ax.plot(ns,[hw(n,a) for n in ns],c=c,lw=2.6,label=l)
for n in (400,482):
    v=hw(n,0.05/3); ax.axvline(n,c=GRY,ls=":",lw=1.4); ax.scatter([n],[v],c=ORG,zorder=4,s=50); ax.text(n+8,v+(0.012 if n==400 else -0.02),f"n = {n}: {v:.4f}",fontsize=9.4)
ax.set_xlabel("shots n per basis",fontsize=11.5); ax.set_ylabel("half-width at $\\hat p$ = 0.5",fontsize=11.5); ax.legend(frameon=False,fontsize=10)
ax.set_title("Clopper-Pearson interval half-width (computed, worst case)",color=INK,fontweight="bold",fontsize=12.5)
save(fig,"Figure_08_ClopperPearson")

# F9 slot grid
fig,ax=canvas(11.6,5.8,11.6,5.8); title(ax,5.8,5.5,"Slot structure of the frozen design: 144 slots")
mods=["0  OpenAI","1  Anthropic","2  Google","3  HuggingFace","4  Groq","5  Mistral"]
for j,c in enumerate(["S1","S2","S3","S4"]): ax.text(3.3+j*2.0+1.0,4.85,c,ha="center",fontsize=11,fontweight="bold",color=INK)
for i,m in enumerate(mods):
    y=4.0-i*0.65; ex=(i==3)
    ax.text(0.2,y+0.27,m,fontsize=9.6,va="center",fontweight="bold",color=GRY if ex else INK)
    for j in range(4):
        for k in range(2):
            for r in range(3):
                x=3.3+j*2.0+k*0.95+r*0.3
                ax.add_patch(Rectangle((x,y+0.05),0.26,0.45,fc="#E4E4E4" if ex else [BLU,GRN][k],ec="white",lw=0.8,hatch="//" if ex else None))
ax.add_patch(Rectangle((3.2,0.0),8.0,0.0,fc="none"))
ax.text(3.3,0.35,"within each case: prompt P1 (left cells) and P2 (right cells), three repeats each",fontsize=9.2,color=GRY)
ax.text(5.8,-0.15,"active: 5 slots x 4 cases x 2 prompts x 3 repeats = 120   |   excluded: 1 x 4 x 2 x 3 = 24",ha="center",fontsize=10,color=INK,fontweight="bold")
save(fig,"Figure_09_SlotGrid")
print("ok")
