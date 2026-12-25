# -*- coding: utf-8 -*-
"""Figures construites a partir des sorties Stata (journal du 13 nov. 2026) et de menages_sim.dta."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"serif","font.size":9,"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.alpha":.25,"mathtext.fontset":"cm"})
B="#1f4e79"; R="#c0503a"; G="#7f7f7f"
d=pd.read_stata('/mnt/user-data/uploads/dofiles_causalite_stata/menages_sim.dta',convert_categoricals=False)
# 1 permutation
perm=np.load('/tmp/perm.npy')
f,ax=plt.subplots(figsize=(5.2,2.9)); ax.hist(perm,bins=45,color=B,alpha=.85)
ax.axvline(119.3,color=R,lw=1.5); ax.text(117,ax.get_ylim()[1]*.85,"Effet observé :\n119,3 kg/ha",color=R,ha="right",fontsize=8)
ax.set_xlabel("Différence de moyennes sous réaffectation aléatoire du bon (kg/ha)"); ax.set_ylabel("Nombre de permutations")
f.tight_layout(); f.savefig("figs/st_permutation.pdf"); plt.close(f)
def forest(ax,labs,est,lo,hi,cols,vlines):
    y=np.arange(len(labs))[::-1]
    for yi,e,l,h,c in zip(y,est,lo,hi,cols):
        ax.plot([l,h],[yi,yi],color=c,lw=1.6); ax.plot(e,yi,"o",color=c,ms=4.5)
    ax.set_yticks(y); ax.set_yticklabels(labs); ax.grid(axis="y",visible=False)
    for v,lab,c in vlines:
        ax.axvline(v,color=c,ls="--",lw=1); ax.text(v,len(labs)-.45,lab,color=c,ha="center",fontsize=7.5)
    ax.set_ylim(-.6,len(labs)-.2)
# 2 observables
ps=1/(1+np.exp(-(-.5046485+.0933128*d.educ+.4298331*d.lsup-.044331*d.dist+.0532032*d.femme)))
f,(a,b)=plt.subplots(1,2,figsize=(7.4,3.0),gridspec_kw={"width_ratios":[1,1.25]})
a.hist(ps[d.credit==0],bins=35,alpha=.6,color=B,density=True,label="Sans crédit"); a.hist(ps[d.credit==1],bins=35,alpha=.6,color=R,density=True,label="Avec crédit")
a.set_xlabel("Score de propension estimé"); a.set_ylabel("Densité"); a.legend(frameon=False,fontsize=8); a.set_title("(a) Recouvrement",fontsize=9)
labs=["Comparaison naïve","Ajustement par régression","Pondération inverse","Doublement robuste","Appariement (covariables)","Appariement (score)","Lasso (telasso)"]
est=[267.3,216.5,217.0,216.6,216.9,225.5,220.2]; lo=[229.2,179.1,179.6,179.2,177.3,182.2,182.7]; hi=[305.3,253.8,254.5,254.1,256.4,268.9,257.7]
forest(b,labs,est,lo,hi,[R]+[B]*6,[(198.6,"Valeur vraie",G)]); b.set_xlabel("Effet estimé du crédit (kg/ha)"); b.set_title("(b) Estimateurs",fontsize=9)
f.tight_layout(); f.savefig("figs/st_observables.pdf"); plt.close(f)
# 3 IV
f,ax=plt.subplots(figsize=(5.6,2.9))
labs=["Moindres carrés ordinaires","Estimateur de Wald","Doubles moindres carrés\navec covariables","Effets fixes de village","Pondération kappa","Fonction de contrôle"]
forest(ax,labs,[694.5,470.5,440.7,433.3,441.0,426.5],[664.4,340.7,315.8,318.0,316.1,308.1],[724.6,600.3,565.6,548.7,565.9,544.9],[R]+[B]*5,[(405.0,"LATE vrai",G),(459.9,"ATE vrai","#2e7d32")])
ax.set_xlabel("Effet estimé de l'adoption (kg/ha)"); f.tight_layout(); f.savefig("figs/st_iv.pdf"); plt.close(f)
# 4 ACR
w=[0,.0356,.0792,.1542,.2715,.4270,.5792,-.0068,-.0039,-.0082,-.0061,.0028,.0029]; lv=list(range(4,17))
f,ax=plt.subplots(figsize=(5.2,2.8)); ax.bar(lv,w,color=[B if x<=10 else G for x in lv]); ax.axhline(0,color="k",lw=.6)
ax.set_xticks(lv); ax.set_xlabel("Année de scolarité $j$"); ax.set_ylabel("Poids non normalisé"); f.tight_layout(); f.savefig("figs/st_acr.pdf"); plt.close(f)
# 5 bornes
f,ax=plt.subplots(figsize=(5.4,2.2))
for y,(l,h,lab) in enumerate([(-.064,.682,"Avec instrument"),(-.232,.768,"Sans hypothèse")]):
    ax.plot([l,h],[y,y],color=B,lw=7,solid_capstyle="butt"); ax.text(l-.02,y,f"{l:.3f}".replace(".",","),ha="right",va="center",fontsize=8); ax.text(h+.02,y,f"{h:.3f}".replace(".",","),ha="left",va="center",fontsize=8)
ax.set_yticks([0,1]); ax.set_yticklabels(["Avec instrument","Sans hypothèse"]); ax.axvline(0,color="k",lw=.7)
ax.axvline(.367,color=R,ls="--",lw=1); ax.text(.367,1.42,"ATE vrai",color=R,ha="center",fontsize=7.5); ax.set_ylim(-.5,1.6); ax.set_xlim(-.4,.95)
ax.set_xlabel("Effet de l'adoption sur la probabilité de dépasser 1 600 kg/ha"); ax.grid(axis="y",visible=False); f.tight_layout(); f.savefig("figs/st_bornes.pdf"); plt.close(f)
# 6 DID non lineaire
e=np.arange(5); lin=[-.0088,-.0591,-.1248,-.1191,-.1562]; sl=[.0082,.0078,.0093,.0126,.0123]; lg=[.0611,.0550,.0470,.0493,.0449]; sg=[.0052,.0041,.0035,.0046,.0038]; vr=[.0635,.0549,.0456,.0544,.0431]
f,ax=plt.subplots(figsize=(5.4,3.0))
ax.errorbar(e-.07,lin,yerr=1.96*np.array(sl),fmt="s",color=R,ms=4,capsize=2,label="DID linéaire (xthdidregress twfe)")
ax.errorbar(e+.07,lg,yerr=1.96*np.array(sg),fmt="o",color=B,ms=4,capsize=2,label="DID logistique (xthdidlogit)")
ax.plot(e,vr,"k--",lw=1,label="Effet vrai"); ax.axhline(0,color="k",lw=.6); ax.set_xticks(e)
ax.set_xlabel("Périodes écoulées depuis le traitement"); ax.set_ylabel("Effet sur la probabilité"); ax.legend(frameon=False,fontsize=7.5,loc="lower left")
f.tight_layout(); f.savefig("figs/st_didnl.pdf"); plt.close(f)
# 7 debordements
f,ax=plt.subplots(figsize=(5.6,3.0))
labs=["Non traités\n(25 %)","Non traités\n(75 %)","Traités\n(25 %)","Traités\n(75 %)"]; v=[63.6,190.6,63.6+181.3,190.6+86.5]; se=[10.0,15.6,None,None]; tr=[60,180,220,260]
ax.bar(range(4),v,color=[R,R,B,B],width=.6)
for i in (0,1): ax.errorbar(i,v[i],yerr=1.96*se[i],color="k",capsize=3,lw=1)
ax.plot(range(4),tr,"D",color="k",ms=4,label="Valeur vraie"); ax.set_xticks(range(4)); ax.set_xticklabels(labs)
for i,x in enumerate(v): ax.text(i+.33,x,f"{x:.0f}",fontsize=8,va="bottom",ha="left")
ax.set_ylabel("Écart de rendement aux témoins purs (kg/ha)"); ax.legend(frameon=False,fontsize=8,loc="upper left"); ax.grid(axis="x",visible=False)
f.tight_layout(); f.savefig("figs/st_debord.pdf"); plt.close(f)
print("ok")
