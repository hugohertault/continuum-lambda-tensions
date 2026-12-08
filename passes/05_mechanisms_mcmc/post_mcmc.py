"""Post-processing of the emulated MCMCs: tensions with SH0ES (Gaussian on the posterior, and Q_DMAP through the emulator).
Usage: [DATA=pact|camspec] [SUFFIX=...] python3 post_mcmc.py LCDM meBBN full"""
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import mcmc_emu as M
from scipy.optimize import minimize
def qdmap(model,tag):
    P=M.load(f'/tmp/fit/mcmc_cache_{tag}.jsonl'); E,co,info=M.build_emu(P,45)
    best=min(P,key=lambda p:p['chi2'])['q']
    out={}
    for sh in [False,True]:
        def f(x):
            if not M.prior_ok(model,x): return 1e10
            c=E(co['chi2'],x)[0]
            return c+(((E(co['H0'],x)[0]-73.04)/1.04)**2 if sh else 0)
        r=minimize(f,best,method='Nelder-Mead',options=dict(xatol=1e-8,fatol=1e-5,maxfev=40000,adaptive=True))
        out['SH0ES' if sh else 'no']=dict(chi2=float(r.fun),H0=float(E(co['H0'],r.x)[0]))
    out['Q_DMAP']=float(np.sqrt(max(out['SH0ES']['chi2']-out['no']['chi2'],0)))
    return out
if __name__=='__main__':
    res={}; DT=os.environ.get('DATA','pact'); BASE=f'{DT}_lens'+('_spt' if DT=='pact' else '')
    for model in sys.argv[1:]:
        tag=f'{model}_{BASE}'+os.environ.get('SUFFIX',''); S=json.load(open(f'{HERE}/chains/summary_{tag}.json'))
        h,s=S['noSH0ES']['validation']['H0_reweighted']
        r=dict(H0=S['noSH0ES']['H0'],H0_val=[h,s],H0_SH0ES=S['SH0ES']['H0'],S8=S['noSH0ES']['S8'],
               params=S['noSH0ES']['params'],ess=S['noSH0ES']['validation']['ess'],emu=S['emu'],
               tension_gauss=float((73.04-h)/np.hypot(s,1.04)))
        r.update(qdmap(model,tag)); res[model]=r
        print(model,json.dumps(r))
    json.dump(res,open(f'{HERE}/chains/tensions_{BASE}'+os.environ.get('SUFFIX','')+'.json','w'),indent=1)
