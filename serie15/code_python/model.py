import numpy as np
from scipy.stats import norm, beta as betad
T=10; I0=5.0e6
def tri_inv(U,a,c,b):
    Fc=(c-a)/(b-a); return np.where(U<Fc,a+np.sqrt(U*(b-a)*(c-a)),b-np.sqrt((1-U)*(b-a)*(b-c)))
SG=0.198
def draws(S,N,seed):
    rng=np.random.default_rng(seed)
    C=np.eye(5); C[0,1]=C[1,0]=S['rho_m']; C[2,3]=C[3,2]=S['rho_s']
    Z=rng.standard_normal((N,T,5))@np.linalg.cholesky(C).T
    U=norm.cdf(Z)
    d=dict(ym=tri_inv(U[...,0],1.8,2.7,4.5), pm=220000+30000*Z[...,1], ys=tri_inv(U[...,2],1.0,1.3,2.2), ps=350000+40000*Z[...,3],
           fe=np.exp(np.log(325000)-SG**2/2+SG*Z[...,4]), sm=rng.uniform(0.9,1.1,(N,T)), loss=rng.beta(S['beta_a'],S['beta_b'],(N,T)),
           r=rng.uniform(0.10,0.14,N) if S['r_rand'] else np.full(N,0.12))
    return d
def flows_from(S,d):
    am,as_=S['am'],S['as_']
    rev_m=am*d['ym']*d['pm']*(1+S['prem'])*(1-d['loss']); rev_s=as_*d['ys']*d['ps']
    rev=rev_m+rev_s
    c_fe=am*d['fe']+as_*d['fe']*S['fert_soja_share']
    c_se=(am*S['seed_m']+as_*S['seed_s'])*d['sm']
    c_mo=np.full_like(rev,(am+as_)*S['lab']); c_ot=np.full_like(rev,S['other'])
    cost=c_fe+c_se+c_mo+c_ot
    cf=rev-cost
    N=cf.shape[0]
    fl=np.concatenate([np.full((N,1),-I0),cf],axis=1)
    if S['renew']: fl[:,S['renew_t']]-=S['renew']
    fl[:,-1]+=S['rv']
    return dict(rev=rev,rev_m=rev_m,rev_s=rev_s,c_fe=c_fe,c_se=c_se,c_mo=c_mo,c_ot=c_ot,cost=cost,cf=cf,flows=fl)
def irr_vec(fl):
    N=fl.shape[0]; tt=np.arange(fl.shape[1])
    f=lambda r:(fl*(1+r[:,None])**-tt).sum(1)
    lo=np.full(N,-0.9); hi=np.full(N,2.0); flo=f(lo); ok=flo*f(hi)<0
    for _ in range(80):
        m=(lo+hi)/2; fm=f(m); left=flo*fm<=0
        hi=np.where(left,m,hi); lo=np.where(left,lo,m); flo=np.where(left,flo,fm)
    return np.where(ok,(lo+hi)/2,np.nan)
def sim(S,N=10000,seed=2026):
    d=draws(S,N,seed); F=flows_from(S,d)
    tt=np.arange(T+1); disc=(1+d['r'][:,None])**-tt
    van=(F['flows']*disc).sum(1)
    pvb=(F['rev']*disc[:,1:]).sum(1)
    pvc=(F['cost']*disc[:,1:]).sum(1)+I0+(S['renew']*disc[:,S['renew_t']] if S['renew'] else 0)-S['rv']*disc[:,-1]
    out=dict(van=van,tri=irr_vec(F['flows']),roi=F['cf'].mean(1)/I0,bcr=pvb/pvc,bn=F['cf'].mean(1)-S['amort'],d=d,F=F)
    return out
BASE=dict(am=6,as_=4,rho_m=-0.3,rho_s=-0.2,prem=0.0,fert_soja_share=1.0,seed_m=120000,seed_s=120000,lab=220000,other=0.0,renew=0.0,renew_t=5,rv=0.0,
          beta_a=2,beta_b=18,r_rand=True,amort=0.5e6)
SCB=dict(BASE,prem=0.14,fert_soja_share=50000/325000,seed_s=60000,lab=150000,other=350000,renew=2.5e6,rv=1.25e6,beta_a=2,beta_b=38,amort=0.625e6)
def summ(o):
    v=o['van']; p1,p5,p50,p95=np.percentile(v,[1,5,50,95])
    return dict(van_mean=v.mean(),van_sd=v.std(),p_pos=(v>0).mean(),p_loss=(v<0).mean(),tri_mean=np.nanmean(o['tri']),tri_med=np.nanmedian(o['tri']),
                tri_nan=float(np.isnan(o['tri']).mean()),roi=o['roi'].mean(),bcr=o['bcr'].mean(),bn=o['bn'].mean(),cf=o['roi'].mean()*I0,
                var5=p5,cvar5=v[v<=p5].mean(),pmp=p1,p50=p50,p95=p95)
if __name__=='__main__':
    print('BASE',{k:round(float(x),3) for k,x in summ(sim(BASE)).items()})
    print('SCB ',{k:round(float(x),3) for k,x in summ(sim(SCB)).items()})
