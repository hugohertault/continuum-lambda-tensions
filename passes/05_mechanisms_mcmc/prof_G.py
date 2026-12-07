import os,sys,json,numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
P0=np.array([1.04190,0.02237,0.1200,3.044,0.9649,0.0544]); ST=np.array([3e-4,1.5e-4,1.2e-3,0.014,0.004,0.007])
def job(dG):
    import classlike2 as CL
    os.environ['VARG_DELTA']=str(dG); os.environ['VARG_W']='0.5'; os.environ['VARG_ZT']='400'
    f=lambda q: CL.chi2(q)
    x0=P0.copy(); sim=np.vstack([x0]+[x0+np.eye(6)[i]*ST[i] for i in range(6)])
    r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=sim,fatol=0.15,xatol=1e-6,maxfev=1200,adaptive=True))
    d=CL.chi2(r.x,ret=True); d={k:float(v) for k,v in d.items()}; d.update(dG=dG,params=list(map(float,r.x)),nfev=r.nfev)
    print(json.dumps(d),flush=True); return d
if __name__=='__main__':
    with Pool(2) as p: res=p.map(job,[0.01,0.02])
    json.dump(res,open('prof_G.json','w'),indent=1)
