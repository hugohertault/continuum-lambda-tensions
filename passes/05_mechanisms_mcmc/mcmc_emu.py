"""Emulator-accelerated MCMC for the dark-clock models (P-ACT or Planck-lite + DESI DR2 + Pantheon+).

Method (three steps, each restartable from a cache of exact evaluations):
  1. Design: points drawn around the best fit (Gaussian), exact χ² from CLASS.
     A second round is drawn from the covariance estimated in the first round (widened 1.4x).
  2. Emulator: third-degree polynomial (in normalised coordinates) fitted on χ², H0, S8, rd for Δχ² < DCUT.
  3. emcee on the emulator (without then with SH0ES), then validation by importance sampling:
     N_VAL posterior points re-evaluated exactly; weights w = exp(-(χ²_exact - χ²_emu)/2).
Env: LENS=1 (Planck PR4 lensing), SPT=1 (SPT-3G D1 lite) by default; SPTLENS=1 (SPT-3G D1 GMV lensing), NONLIN=1 (HMcode) optional.
Usage: python3 mcmc_emu.py <model> <data: pact|plite|camspec>   (camspec: full Planck PR4 CamSpec, run with SPT=0)   models: LCDM, meBBN, full
"""
import sys, os, json, itertools, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,'/tmp/fit'); sys.path.insert(0,HERE)
from multiprocessing import Pool

MEP="varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 0\nvarying_me = {}\n"
WAT="Omega_Lambda = 0\nw0_fld = {}\nwa_fld = {}\nuse_ppf = yes\n"
BASEN=['theta_s100','omega_b','omega_cdm','ln10As','n_s','tau']
SIG0=dict(theta_s100=3e-4,omega_b=1.4e-4,omega_cdm=1.2e-3,ln10As=0.013,n_s=0.004,tau=0.007,me=0.005,w0=0.06,wa=0.25)
BEST={ # best fits without SH0ES (fits_pact.jsonl / fits_bbn.jsonl, fits_full.jsonl, fits_w0wa.jsonl)
 'pact':{'LCDM':[1.0418,0.02255,0.11764,3.05322,0.97413,0.06198],
         'meBBN':[1.04172,0.02261,0.11942,3.04706,0.97233,0.05726,1.00533],
         'full':[1.04171,0.02255,0.11943,3.04531,0.97139,0.0561,1.00253,-0.8453,-0.52638]},
 'plite':{'LCDM':[1.04190,0.02240,0.1190,3.046,0.967,0.0570],
         'meBBN':[1.04189,0.02256,0.12008,3.0454,0.9664,0.05625,1.00682],
         'full':[1.04191,0.02251,0.12017,3.04358,0.96602,0.05512,1.00518,-0.86539,-0.42595]}}
BEST['camspec']=BEST['plite']   # full Planck (CamSpec NPIPE) runs start from the Planck-lite best fits
NAMES={'LCDM':BASEN,'meBBN':BASEN+['me'],'full':BASEN+['me','w0','wa']}
BBN_FACTOR=2.03   # n = 1/2 : δ_BBN = 2.03 δ_*

def extra_of(model,q):
    s=''
    if model in ('meBBN','full'): s+=MEP.format(q[6])
    if model=='full': s+=WAT.format(q[7],q[8])
    return s
def prior_ok(model,q):
    if q[5]<0.01: return False
    if model in ('meBBN','full') and not (0.95<q[6]<1.08): return False
    if model=='full' and (q[7]+q[8]>-0.01 or q[7]<-2 or q[7]>0 or q[8]<-3 or q[8]>2): return False
    return True
def bbn(model,q): return ((BBN_FACTOR*(q[6]-1)+0.002)/0.014)**2 if model in ('meBBN','full') else 0.0

def _eval(args):
    model,data,q=args
    os.environ.update(OMP_NUM_THREADS='1',VARME_N='0.5',LENS=os.environ.get('LENS','1'),SPT=os.environ.get('SPT','1'),SPTLENS=os.environ.get('SPTLENS','0'),NONLIN=os.environ.get('NONLIN','0'))
    if data=='pact': import classlike_pact as CL
    elif data=='camspec': import classlike_camspec as CL
    else: import classlike2 as CL
    q=list(map(float,q))
    if not prior_ok(model,q): return None
    try: d=CL.chi2(q[:6],ret=True,extra=extra_of(model,q))
    except Exception: return None
    if not isinstance(d,dict): return None
    d={k:float(v) for k,v in d.items()}; d['bbn']=bbn(model,q); d['chi2']+=d['bbn']; d['q']=q
    return d

def evaluate(model,data,pts,cache):
    with Pool(4) as p:
        for d in p.imap_unordered(_eval,[(model,data,list(x)) for x in pts]):
            if d is None or not np.isfinite(d['chi2']) or d['chi2']>1e9: continue
            open(cache,'a').write(json.dumps(d)+'\n')
def load(cache):
    if not os.path.exists(cache): return []
    out=[]
    for l in open(cache):
        try: out.append(json.loads(l))
        except Exception: pass
    return out

class Emu:
    def __init__(self,X,deg):
        self.mu=X.mean(0); self.sd=X.std(0); self.deg=deg
        d=X.shape[1]; self.terms=[()]+[c for k in range(1,deg+1) for c in itertools.combinations_with_replacement(range(d),k)]
    def design(self,X):
        Z=(np.atleast_2d(X)-self.mu)/self.sd
        return np.column_stack([np.prod(Z[:,list(t)],axis=1) if t else np.ones(len(Z)) for t in self.terms])
    def fit(self,X,y,w=None):
        A=self.design(X); W=np.ones(len(y)) if w is None else w
        c,*_=np.linalg.lstsq(A*W[:,None],y*W,rcond=None); return c
    def __call__(self,c,X): return self.design(X)@c

def build_emu(P,dcut):
    X=np.array([p['q'] for p in P]); c2=np.array([p['chi2'] for p in P]); m=c2<c2.min()+dcut
    X,c2=X[m],c2[m]; d=X.shape[1]; nterm3=len(list(itertools.combinations_with_replacement(range(d),3)))
    deg=3 if len(X)>2.5*(1+d+d*(d+1)//2+nterm3) else 2
    E=Emu(X,deg); w=1/np.sqrt(1+(c2-c2.min())/10.)   # more weight near the maximum
    co={}
    Pm=[p for p,mm in zip(P,m) if mm]
    for k in ['chi2','H0','S8','rd','sigma8']: co[k]=E.fit(X,np.array([p[k] for p in Pm]),w)
    res=E(co['chi2'],X)-c2
    return E,co,dict(n=int(len(X)),deg=deg,rms_all=float(res.std()),rms_core=float(res[c2<c2.min()+12].std()))

def quad_cov(E,co,x0):
    # numerical Hessian of the emulator around the minimum -> covariance
    from scipy.optimize import minimize
    f=lambda x: float(E(co['chi2'],x)[0])
    r=minimize(f,x0,method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-4,maxfev=20000)); xm=r.x
    d=len(xm); h=E.sd*0.05; H=np.zeros((d,d))
    for i in range(d):
        for j in range(d):
            ei=np.eye(d)[i]*h[i]; ej=np.eye(d)[j]*h[j]
            H[i,j]=(f(xm+ei+ej)-f(xm+ei-ej)-f(xm-ei+ej)+f(xm-ei-ej))/(4*h[i]*h[j])
    C=np.linalg.inv(H/2.); return xm,C,float(r.fun)

def run(model,data,N0=None,N1=None,NVAL=160):
    import emcee
    names=NAMES[model]; d=len(names); tag=f'{model}_{data}'+('_lens' if os.environ.get('LENS','1')=='1' else '')+('_spt' if os.environ.get('SPT','1')=='1' else '')+('_sptlens' if os.environ.get('SPTLENS','0')=='1' else '')+('_nl' if os.environ.get('NONLIN','0')=='1' else '')
    cache=f'/tmp/fit/mcmc_cache_{tag}.jsonl'
    N0=N0 or 12*d*d//2+40; N1=N1 or 14*d*d//2+60
    rng=np.random.default_rng(1)
    x0=np.array(BEST[data][model]); s0=np.array([SIG0[n] for n in names])
    P=load(cache)
    if len(P)<N0:
        pts=x0+rng.standard_normal((N0-len(P),d))*s0*1.3; evaluate(model,data,pts,cache); P=load(cache)
    E,co,info=build_emu(P,60); xm,C,_=quad_cov(E,co,x0)
    np.save(f'/tmp/fit/mcmc_cov0_{tag}.npy',C)
    if len(P)<N0+N1:
        L=np.linalg.cholesky(C); pts=xm+(rng.standard_normal((N0+N1-len(P),d))@L.T)*1.5
        evaluate(model,data,pts,cache); P=load(cache)
    E,co,info=build_emu(P,45); xm,C,cmin=quad_cov(E,co,xm)
    print(tag,'emulator',info,flush=True)
    out=dict(model=model,data=data,names=names,emu=info,chi2_min_emu=cmin,best_emu=list(map(float,xm)))
    for sh in [False,True]:
        def lnp(x):
            if not prior_ok(model,x): return -np.inf
            # trust bound: stay inside the envelope of the design
            if np.any(np.abs((x-E.mu)/E.sd)>4.0): return -np.inf
            c=E(co['chi2'],x)[0]
            if sh: c+=((E(co['H0'],x)[0]-73.04)/1.04)**2
            return -0.5*c
        nw=max(4*d,32); p0=xm+(rng.standard_normal((nw,d))@np.linalg.cholesky(C).T)*0.3
        S=emcee.EnsembleSampler(nw,d,lnp); S.run_mcmc(p0,12000,progress=False)
        try: tau=float(np.max(S.get_autocorr_time(tol=0)))
        except Exception: tau=float('nan')
        ch=S.get_chain(discard=3000,thin=10,flat=True)
        H0e=E(co['H0'],ch); S8e=E(co['S8'],ch)
        # importance validation
        idx=rng.choice(len(ch),NVAL,replace=False); vc=f'/tmp/fit/mcmc_val_{tag}_{"sh" if sh else "no"}.jsonl'
        V=load(vc)
        if len(V)<NVAL: evaluate(model,data,ch[idx[len(V):]],vc); V=load(vc)
        Xv=np.array([v['q'] for v in V]); ce=np.array([v['chi2'] for v in V]); cm=E(co['chi2'],Xv)
        if sh:
            ce=ce+((np.array([v['H0'] for v in V])-73.04)/1.04)**2; cm=cm+((E(co['H0'],Xv)-73.04)/1.04)**2
        lw=-(ce-cm)/2; lw-=lw.max(); w=np.exp(lw); ess=float(w.sum()**2/(w**2).sum())
        def st(vals,ww=None):
            ww=np.ones(len(vals)) if ww is None else ww; m=np.average(vals,weights=ww); s=np.sqrt(np.average((vals-m)**2,weights=ww)); return [float(m),float(s)]
        r=dict(tau_autocorr=tau,n_samples=int(len(ch)),
               H0=st(H0e),S8=st(S8e),params={n:st(ch[:,i]) for i,n in enumerate(names)},
               validation=dict(n=int(len(V)),ess=ess,resid_mean=float((ce-cm).mean()),resid_rms=float((ce-cm).std()),
                               H0_reweighted=st(np.array([v['H0'] for v in V]),w),S8_reweighted=st(np.array([v['S8'] for v in V]),w),
                               H0_exact_unweighted=st(np.array([v['H0'] for v in V]))))
        out['SH0ES' if sh else 'noSH0ES']=r
        np.savez_compressed(os.path.join(HERE,'chains',f'chain_{tag}_{"SH0ES" if sh else "noSH0ES"}.npz'),chain=ch,H0=H0e,S8=S8e,names=np.array(names))
        print(tag,'SH0ES' if sh else 'no SH0ES',json.dumps(r),flush=True)
    json.dump(out,open(os.path.join(HERE,'chains',f'summary_{tag}.json'),'w'),indent=1)
    return out

if __name__=='__main__':
    os.makedirs(os.path.join(HERE,'chains'),exist_ok=True)
    run(sys.argv[1],sys.argv[2])
