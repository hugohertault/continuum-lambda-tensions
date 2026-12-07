"""Profil sur D (poussière créée à z_t=300, s=0.5) avec m_e(I) n=1/2 + BBN libres : D fixé, autres paramètres ajustés."""
import sys, json, os, numpy as np
sys.path.insert(0,'/tmp/fit'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from multiprocessing import Pool
from scipy.optimize import minimize
MEP="varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 0\nvarying_me = {}\n"
STARTS={False:[1.04189,0.02256,0.12008,3.0454,0.9664,0.05625,1.00682],True:[1.0419,0.02264,0.12086,3.04123,0.96626,0.05358,1.01045]}
ST=np.array([3e-4,1.5e-4,1.2e-3,0.014,0.004,0.007,0.006])
def job(spec):
    import classlike2 as CL
    D,sh0es=spec; name='profcrea_D%.3f%s'%(D,'+SH0ES' if sh0es else '')
    os.environ.update(VCREA_ZT='300',VCREA_S='0.5',VARME_N='0.5',OMP_NUM_THREADS='1',VCREA_D=str(D))
    ck='/tmp/fit/ckpt_%s.json'%name; best=[1e10,None]
    def f(q):
        c=CL.chi2(q[:6],sh0es=sh0es,extra=MEP.format(q[6]))+((2.03*(q[6]-1)+0.002)/0.014)**2
        if c<best[0]: best[0]=c; best[1]=list(map(float,q)); json.dump(dict(chi2=c,params=best[1]),open(ck,'w'))
        return c
    if os.path.exists(ck): x0=np.array(json.load(open(ck))['params'])
    else: x0=np.array(STARTS[sh0es]); x0[2]*=(1+D)   # garder ω_c précoce
    sim=np.vstack([x0]+[x0+np.eye(7)[i]*ST[i] for i in range(7)])
    r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=sim,fatol=0.1,xatol=2e-4,maxfev=1000,adaptive=True))
    q=np.array(best[1]); d=CL.chi2(q[:6],sh0es=sh0es,ret=True,extra=MEP.format(q[6])); d={k:float(v) for k,v in d.items()}
    d['bbn']=((2.03*(q[6]-1)+0.002)/0.014)**2; d['chi2']+=d['bbn']
    d.update(name=name,params=list(map(float,q)),D=D,sh0es=sh0es,nfev=r.nfev)
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'prof_crea.jsonl'),'a').write(json.dumps(d)+'\n'); return d
if __name__=='__main__':
    with Pool(4) as p: p.map(job,[(D,sh) for D in [0.03,0.07] for sh in [False,True]],chunksize=1)
