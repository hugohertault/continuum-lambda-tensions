"""Fits Planck-lite + DESI DR2 + Pantheon+ (± SH0ES) avec création de poussière par V après la recombinaison (patch VCREA).
Paramètre D = Δω_c/ω_c créé, borné par la deuxième loi (q_transfer2.json : z_t=300, s=0.5 -> D<=0.0786).
Option meP (m_e(I), n=1/2, avec prior BBN facteur 2.03). Checkpoints dans /tmp/fit/ckpt_<nom>.json."""
import sys, json, os, numpy as np
sys.path.insert(0,'/tmp/fit'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from scipy.optimize import minimize
ZT=float(os.environ.get('VCREA_ZT','300')); S=float(os.environ.get('VCREA_S','0.5')); DMAX=float(os.environ.get('DMAX','0.0786'))
MEP="varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 0\nvarying_me = {}\n"
STARTS={False:[1.04189,0.02256,0.12008,3.0454,0.9664,0.05625],True:[1.0419,0.02264,0.12086,3.04123,0.96626,0.05358]}
ST=np.array([3e-4,1.5e-4,1.2e-3,0.014,0.004,0.007])
def job(spec):
    import classlike2 as CL
    name,use_me,sh0es=spec
    os.environ.update(VCREA_ZT=str(ZT),VCREA_S=str(S),VARME_N='0.5',OMP_NUM_THREADS='1')
    ck='/tmp/fit/ckpt_%s.json'%name; best=[1e10,None]
    def f(q):
        D=q[6]
        if D<0 or D>DMAX: return 1e10
        os.environ['VCREA_D']=str(D)
        ex=MEP.format(q[7]) if use_me else ''
        c=CL.chi2(q[:6],sh0es=sh0es,extra=ex)
        if use_me: c+=((2.03*(q[7]-1)+0.002)/0.014)**2
        if c<best[0]:
            best[0]=c; best[1]=list(map(float,q)); json.dump(dict(chi2=c,params=best[1]),open(ck,'w'))
        return c
    if os.path.exists(ck): x0=np.array(json.load(open(ck))['params'])
    else: x0=np.array(STARTS[sh0es]+[0.04]+([1.007 if not sh0es else 1.010] if use_me else []))
    st=np.append(ST,[0.02]+([0.006] if use_me else []))
    sim=np.vstack([x0]+[x0+np.eye(len(x0))[i]*st[i]*(1 if i!=6 or x0[6]<DMAX/2 else -1) for i in range(len(x0))])
    r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=sim,fatol=0.1,xatol=2e-4,maxfev=150*len(x0),adaptive=True))
    q=np.array(best[1]); os.environ['VCREA_D']=str(q[6])
    d=CL.chi2(q[:6],sh0es=sh0es,ret=True,extra=MEP.format(q[7]) if use_me else ''); d={k:float(v) for k,v in d.items()}
    if use_me: d['bbn']=((2.03*(q[7]-1)+0.002)/0.014)**2; d['chi2']+=d['bbn']
    d.update(name=name,params=list(map(float,q)),D=float(q[6]),zt=ZT,s=S,sh0es=sh0es,nfev=r.nfev)
    print(json.dumps(d),flush=True)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fits_crea.jsonl'),'a').write(json.dumps(d)+'\n'); return d
if __name__=='__main__':
    tag='crea_z%d'%ZT
    specs=[(tag+m+('+SH0ES' if sh else ''),m=='_meBBN',sh) for m in ['','_meBBN'] for sh in [False,True]]
    with Pool(4) as p: p.map(job,specs,chunksize=1)
