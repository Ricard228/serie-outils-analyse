# -*- coding: utf-8 -*-
"""Courbes complementaires des cas, tracees a partir des sorties Stata du 13 novembre 2026."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm
plt.rcParams.update({"font.family":"serif","font.size":9,"axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.alpha":.25,"mathtext.fontset":"cm"})
B="#1f4e79"; R="#c0503a"; G="#7f7f7f"; V="#4a7c59"
def save(f,n):
    f.tight_layout(); f.savefig(f"figs/{n}.pdf"); f.savefig(f"figs/{n}.png",dpi=200); plt.close(f)
# 1 puissance
n=np.arange(100,2600,10); d=60; sd=450
pw=lambda n,deff: norm.cdf(d/(sd*np.sqrt(2*deff/n))-1.96)
f,ax=plt.subplots(figsize=(5.6,3.1))
ax.plot(n,pw(n,1),color=B,label="Tirage individuel"); ax.plot(n,pw(n,1.95),color=R,label="Tirage par village (20 ménages, $\\rho$ = 0,05)")
ax.axhline(.8,color=G,ls="--",lw=.8); ax.plot([884],[.8],"o",color=B); ax.plot([1740],[.8],"o",color=R)
ax.annotate("884",(884,.8),(700,.87),color=B,fontsize=8); ax.annotate("1 740",(1740,.8),(1780,.72),color=R,fontsize=8)
ax.set_xlabel("Ménages par groupe"); ax.set_ylabel("Puissance"); ax.set_ylim(0,1); ax.legend(frameon=False,fontsize=8,loc="lower right")
save(f,"cas_puissance")
# 2 love plot
lab=["Éducation","Superficie (log)","Distance au marché","Chef de ménage femme"]; raw=[.175,.206,-.246,.020]; wt=[.001,.001,-.000,-.006]
f,ax=plt.subplots(figsize=(5.4,2.6)); y=np.arange(4)[::-1]
ax.plot(raw,y,"o",color=R,label="Avant pondération"); ax.plot(wt,y,"s",color=B,label="Après pondération")
for a,b,yy in zip(raw,wt,y): ax.plot([a,b],[yy,yy],color=G,lw=.6)
ax.axvline(0,color="k",lw=.6); ax.axvline(.1,color=G,ls=":"); ax.axvline(-.1,color=G,ls=":")
ax.set_yticks(y); ax.set_yticklabels(lab); ax.set_xlabel("Différence standardisée"); ax.legend(frameon=False,fontsize=8,loc="lower right"); ax.set_ylim(-.6,3.5)
save(f,"cas_equilibre")
# 3 sensibilite
est=217.088; se=18.9789; df=3994
x=np.linspace(0,.25,200); y=np.linspace(0,.25,200); X,Y=np.meshgrid(x,y)
Z=est-se*np.sqrt(df)*np.sqrt(Y*X/(1-X))
f,ax=plt.subplots(figsize=(4.9,3.8))
cs=ax.contour(X,Y,Z,levels=[-100,-50,50,100,150,200],colors=G,linewidths=.7); ax.clabel(cs,fmt="%d",fontsize=7)
c0=ax.contour(X,Y,Z,levels=[0],colors=R,linewidths=1.6); ax.clabel(c0,fmt="0",fontsize=8)
for k,(a,b) in {1:(.0083,.0454),2:(.0166,.0908),3:(.0249,.1353)}.items():
    ax.plot(a,b,"D",color=B,ms=5); ax.annotate(f"{k} × éducation",(a,b),(a+.008,b-.004),fontsize=7.5,color=B)
ax.plot(0,0,"^",color="k",ms=6); ax.annotate("Estimation : 217",(0,0),(.006,.006),fontsize=7.5)
ax.plot(.1654,.1654,"o",color=R,ms=5); ax.annotate("Valeur de robustesse\n(16,5 %)",(.1654,.1654),(.172,.185),fontsize=7.5,color=R)
ax.set_xlabel("$R^2$ partiel du facteur omis avec le traitement"); ax.set_ylabel("$R^2$ partiel du facteur omis avec le résultat"); ax.grid(False)
save(f,"cas_sensibilite")
# 4 conformistes
f,axs=plt.subplots(1,3,figsize=(7.2,2.5))
for ax,(t,v) in zip(axs,[("Éducation (années)",(3.93,4.20,3.86)),("Superficie (ha)",(1.86,1.96,1.84)),("Distance au marché (km)",(10.05,11.14,10.40))]):
    ax.bar(range(3),v,color=[G,B,V],width=.62); ax.set_xticks(range(3)); ax.set_xticklabels(["Population","Conform.\n(estimé)","Conform.\n(vrai)"],fontsize=7); ax.set_title(t,fontsize=8.5)
    for i,x in enumerate(v): ax.text(i,x,f"{x:.2f}".replace(".",","),ha="center",va="bottom",fontsize=7.5)
    ax.set_ylim(0,max(v)*1.18); ax.grid(axis="x",visible=False)
save(f,"cas_conformistes")
# 5 Lee
f,ax=plt.subplots(figsize=(5.6,2.4))
ax.plot([-53.2,218.6],[1,1],color=B,lw=7,solid_capstyle="butt"); ax.plot([-91.6,257.2],[1,1],color=B,lw=1.2); 
for v in (-91.6,257.2): ax.plot([v,v],[.9,1.1],color=B,lw=1.2)
ax.errorbar(84.8,0,xerr=1.96*20.2,fmt="o",color=R,capsize=3)
ax.axvline(0,color="k",lw=.7); ax.axvline(104.1,color=V,ls="--",lw=1); ax.text(104.1,1.62,"Effet dans la population : 104,1",color=V,ha="center",fontsize=7.5)
ax.set_yticks([0,1]); ax.set_yticklabels(["Répondants\n(comparaison naïve)","Bornes de Lee\net intervalle à 95 %"]); ax.set_ylim(-.6,1.9); ax.set_xlabel("Effet du bon sur le rendement (kg/ha)"); ax.grid(axis="y",visible=False)
ax.text(-53.2,1.25,"−53,2",ha="center",fontsize=7.5,color=B); ax.text(218.6,1.25,"218,6",ha="center",fontsize=7.5,color=B)
save(f,"cas_lee")
# 6 fenetre RDD
h=[.2,.4,.564,.6]; e=[.450,.341,.316,.318]; lo=[.348,.281,.211,.219]; hi=[.792,.604,.433,.495]
f,ax=plt.subplots(figsize=(5.2,2.9))
for hh,ee,l,u in zip(h,e,lo,hi):
    c=R if hh==.564 else B; ax.plot([hh,hh],[l,u],color=c,lw=1.5); ax.plot(hh,ee,"o",color=c,ms=5)
ax.axhline(.25,color=V,ls="--",lw=1); ax.text(.21,.262,"Effet vrai : 0,25",color=V,fontsize=7.5)
ax.annotate("fenêtre optimale\n(0,564)",(.564,.316),(.47,.56),fontsize=7.5,color=R,arrowprops=dict(arrowstyle="-",color=R,lw=.6))
ax.set_xlabel("Demi-largeur de la fenêtre $h$"); ax.set_ylabel("Effet estimé du transfert"); ax.set_xlim(.12,.68); ax.set_ylim(.1,.85)
save(f,"cas_fenetre")
# 7 grappes
f,ax=plt.subplots(figsize=(5.6,2.3)); labs=["Bootstrap sauvage","Agrégation, variance HC2","Donald et Lang"]; es=[-.939,-.996,-.996]; lo=[-1.249,-1.566,-1.249]; hi=[-.555,-.425,-.743]
for i,(l_,e_,a,b) in enumerate(zip(labs,es,lo,hi)):
    yy=2-i; ax.plot([a,b],[yy,yy],color=B,lw=1.8); ax.plot(e_,yy,"o",color=B,ms=5)
ax.axvline(0,color="k",lw=.7); ax.set_yticks([2,1,0]); ax.set_yticklabels(labs); ax.set_xlim(-1.75,.15); ax.set_ylim(-.6,2.6); ax.set_xlabel("Effet estimé (ATET) et intervalle de confiance à 95 %"); ax.grid(axis="y",visible=False)
save(f,"cas_grappes")
# 8 mediation
f,axs=plt.subplots(1,2,figsize=(7.2,2.9))
def bars(ax,labs,est,se,vr,title):
    x=np.arange(len(labs)); ax.bar(x-.18,est,.36,color=B,label="Estimation Stata",yerr=1.96*np.array(se),capsize=2,error_kw=dict(lw=.8)); ax.bar(x+.18,vr,.36,color=V,label="Valeur vraie")
    ax.axhline(0,color="k",lw=.6); ax.set_xticks(x); ax.set_xticklabels(labs,fontsize=7.5); ax.set_title(title,fontsize=8.5); ax.grid(axis="x",visible=False)
bars(axs[0],["Indirect","Direct","Total"],[189.4,-77.6,111.8],[12.3,16.0,18.6],[104.1,0,104.1],"(a) Médiateur endogène : décomposition biaisée")
bars(axs[1],["Indirect\n(engrais)","Indirect\n(pratiques)","Direct","Total"],[30.4,71.5,94.8,196.7],[2.9,4.8,6.6,8.2],[32,75,100,207],"(b) Ignorabilité séquentielle vérifiée")
axs[0].set_ylabel("kg/ha"); axs[0].legend(frameon=False,fontsize=7.5,loc="upper right")
save(f,"cas_mediation")
print("ok")
