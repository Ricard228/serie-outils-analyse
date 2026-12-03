import numpy as np, json
from model import *
R={}
ob=sim(BASE); oB=sim(SCB)
R['base']=summ(ob); R['B']=summ(oB)
for k,o in [('base',ob),('B',oB)]:
    v=o['van']/1e6
    h,e=np.histogram(v,bins=np.arange(-18,8.01,0.5)); R[k]['hist']=(h.tolist(),e.tolist())
    tri=o['tri'][~np.isnan(o['tri'])]
    R[k]['tri_q']=[float(np.percentile(tri,q)) for q in range(1,100)] if len(tri) else []
    R[k]['van_q']=[float(np.percentile(v,q)) for q in range(1,100)]
    R[k]['rev_mean']=float(o['F']['rev'].mean()); R[k]['cost_mean']=float(o['F']['cost'].mean())
    R[k]['parts']={c:float(np.mean(o['F'][c])) for c in ['rev_m','rev_s','c_fe','c_se','c_mo','c_ot']}
    R[k]['cv_rev']=float((o['F']['rev'].std(axis=1)/o['F']['rev'].mean(axis=1)).mean())
    R[k]['p_bad_year']=float((o['F']['cf']<0).mean())
# scatter VAN vs TRI (echantillon) et VAN vs rendement moyen maïs
idx=np.arange(0,10000,10)
R['scatter']=dict(van=(oB['van'][idx]/1e6).tolist(),tri=np.nan_to_num(oB['tri'][idx]).tolist(),ym=oB['d']['ym'].mean(1)[idx].tolist(),pm=(oB['d']['pm'].mean(1)[idx]/1000).tolist())
# deterministe aux moyennes (scenario B)
def det(S,mult={}):
    g=lambda k,v: v*mult.get(k,1.0)
    ym=g('ym',3.0); pm=g('pm',220000); ys=g('ys',1.5); ps=g('ps',350000); fe=g('fe',325000); loss=S['beta_a']/(S['beta_a']+S['beta_b'])
    lab=g('lab',S['lab']); seedm=g('seed',S['seed_m']); seeds=g('seed',S['seed_s']); r=g('r',0.12); I=g('I0',I0)
    rev=S['am']*ym*pm*(1+S['prem'])*(1-loss)+S['as_']*ys*ps
    cost=S['am']*fe+S['as_']*fe*S['fert_soja_share']+S['am']*seedm+S['as_']*seeds+(S['am']+S['as_'])*lab+S['other']
    cf=rev-cost; fl=np.r_[-I,np.full(T,cf)]
    if S['renew']: fl[S['renew_t']]-=S['renew']
    fl[-1]+=S['rv']
    van=float((fl*(1+r)**-np.arange(T+1)).sum())
    return van,fl,rev,cost
vB,flB,revB,costB=det(SCB); R['det']=dict(van=vB,tri=float(irr_vec(flB[None,:])[0]),rev=revB,cost=costB,cf=revB-costB)
vb,flb,revb,costb=det(BASE); R['det_base']=dict(van=vb,rev=revb,cost=costb,cf=revb-costb)
# cascade (scenario B, année type, aux moyennes)
S=SCB; loss=S['beta_a']/(S['beta_a']+S['beta_b'])
ca_m=6*3*220000*(1+S['prem'])*(1-loss); ca_s=4*1.5*350000
R['waterfall']=[('CA maïs',ca_m),('CA soja',ca_s),('Engrais',-(6*325000+4*325000*S['fert_soja_share'])),('Semences',-(6*120000+4*60000)),
                ('Main-d\'œuvre',-10*150000),('Entretien, carburant',-350000),('Amortissements',-S['amort'])]
# tornade et araignee (VAN deterministe B)
var={'ym':'Rendement maïs','pm':'Prix maïs','ys':'Rendement soja','ps':'Prix soja','fe':'Coût engrais','lab':'Main-d\'œuvre','seed':'Semences','I0':'Investissement','r':'Taux d\'actualisation'}
R['tornado']={var[k]:(det(SCB,{k:0.8})[0],det(SCB,{k:1.2})[0]) for k in var}
R['spider']={var[k]:[det(SCB,{k:1+p/100})[0] for p in range(-30,31,10)] for k in ['ym','pm','ys','ps','fe','lab']}
from scipy.optimize import brentq
R['sv']={var[k]:brentq(lambda m:det(SCB,{k:m})[0],0.2,3.0)-1 for k in ['ym','pm','ys','ps','fe','lab','I0']}
# sensibilite globale : VAN ~ moyennes actualisees des variables par simulation
d=oB['d']; w=(1.12)**-np.arange(1,T+1); w=w/w.sum()
X=np.column_stack([(d[k]*w).sum(1) for k in ['ym','pm','ys','ps','fe','sm','loss']]+[d['r']])
names=['Rendement maïs','Prix maïs','Rendement soja','Prix soja','Coût engrais','Coût semences','Pertes post-récolte','Taux d\'actualisation']
A=np.column_stack([np.ones(len(X)),X]); b=np.linalg.lstsq(A,oB['van'],rcond=None)[0]
pred=A@b; r2=1-np.var(oB['van']-pred)/np.var(oB['van'])
R['gsa']=dict(r2=float(r2),share={n:float(np.var(b[i+1]*X[:,i])/np.var(oB['van'])) for i,n in enumerate(names)},
              src={n:float(b[i+1]*X[:,i].std()/oB['van'].std()) for i,n in enumerate(names)},
              group={'Maïs (rendement × prix)':float(np.var(b[1]*X[:,0]+b[2]*X[:,1])/np.var(oB['van'])),
                     'Soja (rendement × prix)':float(np.var(b[3]*X[:,2]+b[4]*X[:,3])/np.var(oB['van'])),
                     'Coût engrais':float(np.var(b[5]*X[:,4])/np.var(oB['van'])),'Taux d\'actualisation':float(np.var(b[8]*X[:,7])/np.var(oB['van'])),
                     'Pertes post-récolte':float(np.var(b[7]*X[:,6])/np.var(oB['van'])),'Coût semences':float(np.var(b[6]*X[:,5])/np.var(oB['van']))})
# programmation lineaire
from scipy.optimize import linprog
loss=S['beta_a']/(S['beta_a']+S['beta_b'])
mm=3*220000*(1+S['prem'])*(1-loss)-(325000+120000+150000); ms=1.5*350000-(50000+60000+150000)
res=linprog([-mm,-ms],A_ub=[[1,1],[0,1],[-1,0],[60,50]],b_ub=[10,5,-4,560],bounds=[(0,None),(0,None)],method='highs')
R['lp']=dict(mm=mm,ms=ms,x=res.x.tolist(),z=-res.fun-350000,z_cur=6*mm+4*ms-350000,duals=(-res.ineqlin.marginals).tolist())
# Markowitz : marge annuelle selon la part de soja (tirages B)
F=oB['F']; mpha=(F['rev_m']/6-(d['fe']+120000*d['sm']+150000)); spha=(F['rev_s']/4-(d['fe']*S['fert_soja_share']+60000*d['sm']+150000))
front=[]
for xs in np.arange(0,5.01,0.5):
    tot=(10-xs)*mpha+xs*spha-350000
    front.append((float(xs),float(tot.mean()),float(tot.std())))
R['markowitz']=front
# AHP (critères) et TOPSIS (stratégies)
crit=['Réduction du risque','Coût','Effet sur le revenu','Faisabilité','Durabilité']
M=np.array([[1,3,2,3,2],[1/3,1,1/2,1,1],[1/2,2,1,2,1],[1/3,1,1/2,1,1/2],[1/2,1,1,2,1]])
ev,evec=np.linalg.eig(M); i=np.argmax(ev.real); wv=np.abs(evec[:,i].real); wv/=wv.sum(); lam=ev.real[i]
CI=(lam-5)/4; CR=CI/1.12
strat=['Assurance indicielle','Diversification maïs-soja','Warrantage et stockage','Contrats d\'achat','Irrigation d\'appoint','Mécanisation']
Sc=np.array([[8,4,5,6,6],[6,8,6,9,8],[7,6,8,7,7],[7,8,7,6,6],[9,2,7,3,6],[6,5,8,6,5]],dtype=float)   # coût : note élevée = coût faible
Nn=Sc/np.sqrt((Sc**2).sum(0)); V=Nn*wv; best=V.max(0); worst=V.min(0)
dp=np.sqrt(((V-best)**2).sum(1)); dm=np.sqrt(((V-worst)**2).sum(1)); cc=dm/(dp+dm)
R['ahp']=dict(crit=crit,w=wv.tolist(),lam=float(lam),CR=float(CR),M=M.tolist())
R['topsis']=dict(strat=strat,scores=Sc.tolist(),cc=cc.tolist())
json.dump(R,open('res15.json','w'),indent=1,default=float)
P=lambda x:round(100*x,1)
for k in ['base','B']:
    s=R[k]; print(k,'VAN',round(s['van_mean']/1e6,2),'P+',P(s['p_pos']),'TRI',P(s['tri_mean']),'nan',P(s['tri_nan']),'ROI',P(s['roi']),'BCR',round(s['bcr'],3),'BN',round(s['bn']/1e6,3),
          'VaR',round(s['var5']/1e6,2),'CVaR',round(s['cvar5']/1e6,2),'PMP',round(s['pmp']/1e6,2),'cv',round(s['cv_rev'],3),'badyr',P(s['p_bad_year']))
print('det',{k:round(v/1e6,3) if abs(v)>10 else round(v,4) for k,v in R['det'].items()},'det_base',{k:round(v/1e6,3) for k,v in R['det_base'].items()})
print('waterfall',[(a,round(b/1e6,3)) for a,b in R['waterfall']])
print('tornado',{k:(round(a/1e6,2),round(b/1e6,2)) for k,(a,b) in R['tornado'].items()})
print('sv',{k:P(v) for k,v in R['sv'].items()})
print('gsa',round(R['gsa']['r2'],3),{k:P(v) for k,v in R['gsa']['group'].items()})
print('lp',{k:(v if not isinstance(v,float) else round(v)) for k,v in R['lp'].items()})
print('markowitz',[(a,round(b/1e6,3),round(c/1e6,3)) for a,b,c in front])
print('ahp',[round(x,3) for x in wv],round(lam,3),round(CR,3)); print('topsis',[(s,round(c,3)) for s,c in zip(strat,cc)])
