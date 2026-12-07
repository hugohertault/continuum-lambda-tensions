import numpy as np, json
exec(open('q_law.py').read().split("out=[]")[0])
def ede(f,zc,wn):
    ac=1/(1+zc); base=H2()[np.argmin(abs(a-ac))]
    rc=f*base/(1-f)
    return 2*rc/(1+(a/ac)**(3*(1+wn)))
res={}
for wn,nm in [(0.5,'EDE n=3'),(1.0,'EDE w->1 (n infini, ~AdS-EDE sans puits)')]:
  for zc in [1500,3500,8000]:
    fs=np.arange(0.002,0.20,0.002)
    crit=None
    for f in fs:
        r=report('',qof(H2(ede(f,zc,wn))))
        if r['violates']: crit=float(f); break
    res[f'{nm} zc={zc}']=crit
for zc in [2000,5000]:
    for dw in np.arange(0.001,0.05,0.001):
        S=0.5*(1-np.tanh((lna+np.log(1+zc))/0.3))
        if report('',qof(H2(extra=dw*S*a**-3)))['violates']: res[f'puits mimetique s=0.3 zc={zc}: dw critique']=float(dw); break
for k,v in res.items(): print(k,v)
json.dump(res,open('q_crit.json','w'),indent=1,ensure_ascii=False)
