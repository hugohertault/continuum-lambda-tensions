import json,os,sys
os.environ.setdefault('CL_LMAX','4000')
import classlike_pact as CL, fits_pact as F
res=[]
for name,names,sh in [('w0wa',['w0','wa'],False),('w0wa+SH0ES',['w0','wa'],True),('full_meP05_w0wa_BBN',['meP','w0','wa'],False),('full_meP05_w0wa_BBN+SH0ES',['meP','w0','wa'],True)]:
    q=json.load(open(f'/tmp/fit/ckpt_{name}.json'))['params']
    d=CL.chi2(q[:6],sh0es=sh,ret=True,extra=F.build(names,q[6:])); d={k:float(v) for k,v in d.items()}
    if 'meP' in names: d['bbn']=((2.03*(q[6]-1)+0.002)/0.014)**2; d['chi2']+=d['bbn']
    d.update(name=name,params=q,extra=dict(zip(names,q[6:])),sh0es=sh); res.append(d)
    print(name,round(d['H0'],2),round(d['chi2'],2),round(d['cmb'],2),round(d['S8'],3),d['extra'],flush=True)
json.dump(res,open('/tmp/fit/pact_final_AB.json','w'),indent=1)
