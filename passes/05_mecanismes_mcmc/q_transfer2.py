"""Version transitoire propre : poussière créée C(lna)=Δ·omc_e·sig((lna-lnat)/s) ; V(lna)=∫_lna^0 C'/a^3 (V>0 décroissant, V(a=1)=0).
Deuxième loi : dq/dlna <= 1e-4 sur 0.01<z<1e5. Retourne Δ max (fraction de ω_c créée)."""
import numpy as np, json
lna=np.linspace(np.log(1e-6),0,200001); a=np.exp(lna); d=lna[1]-lna[0]
h=0.68; og=2.47e-5; orad=og*(1+0.2271*3.046); omb=0.0224; omc0=0.120; L=h**2-orad-omb-omc0
z=1/a-1; m=(z<1e5)&(z>0.01)
def dqmax(D,zt,s):
    omce=omc0/(1+D)
    x=(lna+np.log(1+zt))/s; sig=0.5*(1+np.tanh(x)); C=D*omce*sig
    dC=D*omce*0.5/np.cosh(x)**2/s
    g=dC/a**3; V=np.concatenate([[0],np.cumsum(0.5*(g[1:]+g[:-1])*d)]); V=V[-1]-V
    rho=orad*a**-4+omb*a**-3+(omce+C)*a**-3+V+L
    p=orad*a**-4/3-V-L
    q=0.5*(1+3*p/rho); dq=np.gradient(q,lna)
    return dq[m].max(), V[np.argmin(abs(z-zt))]/rho[np.argmin(abs(z-zt))]
out={}
for zt in [3,10,30,100,300,1000]:
  for s in [0.25,0.5,1.0]:
    lo,hi=0.0,3.0
    if dqmax(hi,zt,s)[0]<=1e-4: lo=hi
    else:
      for _ in range(40):
        mid=0.5*(lo+hi)
        if dqmax(mid,zt,s)[0]<=1e-4: lo=mid
        else: hi=mid
    fV=dqmax(lo,zt,s)[1]
    out[f'{zt}_{s}']=dict(D_max=lo,V_frac_at_zt=fV)
    print(zt,s,'Δω_c/ω_c max = %.4f'%lo,' V/ρ à z_t = %.4f'%fV)
json.dump(out,open('/tmp/w/q_transfer2.json','w'),indent=1)
