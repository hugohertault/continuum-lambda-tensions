import sys, json, numpy as np
sys.path.insert(0,'/tmp/fit')
from multiprocessing import Pool
from scipy.optimize import minimize
P0=np.array([1.04190,0.02237,0.1200,3.044,0.9649,0.0544]); ST=np.array([3e-4,1.5e-4,1.2e-3,0.014,0.004,0.007])*0.6
START={}
# extra params: name -> (x0, step, template)
EX={'meP':(1.01,0.01,"varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 0\nvarying_me = {}\n"),'me':(1.01,0.01,"varying_fundamental_constants = instantaneous\nvarying_transition_redshift = 50\nvarying_me = {}\n"),
    'Ok':(0.0,0.003,"Omega_k = {}\n"),
    'dG':(0.018,0.006,None),'w0':(-0.9,0.05,None),'wa':(-0.3,0.2,None)}
def build(names,vals):
    s=''
    d=dict(zip(names,vals))
    for k in names:
        if EX[k][2]: s+=EX[k][2].format(d[k])
    if 'w0' in d:
        s+="Omega_Lambda = 0\nw0_fld = {}\nwa_fld = {}\nuse_ppf = yes\n".format(d['w0'],d['wa'])
    return s
def job(spec):
    import classlike_pact as CL
    name,names,sh0es=spec
    import os
    def f(q):
        v=q[6:]
        d0=dict(zip(names,v)); os.environ['VARG_DELTA']=str(d0.get('dG',0.0)); os.environ['VARG_W']='0.5'; os.environ['VARG_ZT']='400'
        if d0.get('dG',0)<0 or d0.get('dG',0)>0.3: return 1e10
        if 'w0' in names:
            d=dict(zip(names,v))
            if d['w0']+d['wa']>0: return 1e10
        c=CL.chi2(q[:6],sh0es=sh0es,extra=build(names,v))
        BF=float(os.environ.get('BBN_FACTOR','0'))
        if BF>0: c+=((BF*(d0.get('meP',1.0)-1)+0.002)/0.014)**2
        return c
    ck='/tmp/fit/ckpt_'+name+'.json'
    best=[1e99,None,0]
    f0=f
    def f(q):
        c=f0(q); best[2]+=1
        BF=float(os.environ.get('BBN_FACTOR','0'))
        if c<best[0]:
            best[0]=c; best[1]=list(map(float,q))
            json.dump(dict(chi2=c,params=best[1],nfev=best[2]),open(ck,'w'))
        return c
    if os.path.exists(ck):
        START[name]=json.load(open(ck))['params']
    x0=np.array(START.get(name, list(P0)+[EX[k][0] for k in names]),dtype=float); st=np.append(ST,[EX[k][1]*0.6 for k in names])
    sim=np.vstack([x0]+[x0+np.eye(len(x0))[i]*st[i] for i in range(len(x0))])
    r=minimize(f,x0,method='Nelder-Mead',options=dict(initial_simplex=sim,fatol=0.1,xatol=2e-4,maxfev=220*len(x0),adaptive=True))
    q=r.x
    os.environ['VARG_DELTA']=str(dict(zip(names,q[6:])).get('dG',0.0))
    d=CL.chi2(q[:6],sh0es=sh0es,ret=True,extra=build(names,q[6:])); d={k:float(v) for k,v in d.items()}
    BF=float(os.environ.get('BBN_FACTOR','0')); d['bbn']=((BF*(q[6]-1)+0.002)/0.014)**2 if BF>0 else 0.0; d['chi2']+=d['bbn']
    d.update(name=name,params=list(map(float,q)),extra=dict(zip(names,map(float,q[6:]))),sh0es=sh0es,nfev=r.nfev)
    print(json.dumps(d),flush=True); return d
SPECS=[('me',['me']),('me+Ok',['me','Ok'])]
if __name__=='__main__':
    import sys
    SPECS=eval(sys.argv[1]); NP=int(sys.argv[2]); OUT=sys.argv[3]
    if len(sys.argv)>4: START.update(json.load(open(sys.argv[4])))
    specs=[]
    for nm,names in SPECS:
        for sh in [False,True]: specs.append((nm+('+SH0ES' if sh else ''),names,sh))
    specs.sort(key=lambda s:-len(s[1]))
    with Pool(NP) as p: res=p.map(job,specs,chunksize=1)
    json.dump(res,open(OUT,'w'),indent=1)
