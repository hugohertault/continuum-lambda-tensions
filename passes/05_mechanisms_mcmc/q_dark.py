"""Second law restricted to the dark sector (Book One ch.7, Book Two ch.7 of Dark Geometry).
The total law dI/dt >= 0 fails at the mass thresholds of the Standard Model (QCD crossover, e+e- annihilation):
I rises to 0.031 near 176 MeV and to 0.0100 near m_e/3 and falls back, Delta I = -0.045 over the radiation era.
The consistent form is dI_clock/dt >= 0 with I_clock = Theta_dark/(10 rho_tot), Theta_dark = eps + (1-3w_X) rho_X + 4V
(dust of the clock, any extra dark component X, potential). All the bounds of q_crit.py, q_law.py, q_transfer2.py and
q_w0wa.py are recomputed with it, on the same backgrounds."""
import numpy as np, json
lna=np.linspace(np.log(1e-6),0,200001); a=np.exp(lna); z=1/a-1
h=0.68; og=2.47e-5; omb=0.0224; omc=0.120
def orad(dN=0.0): return og*(1+0.2271*(3.046+dN))
def law(Td,rt,zmin=0.0,zmax=1e5,tol=1e-6):
    """True if I_clock = Td/(10 rt) never decreases on zmin<z<zmax (tol: relative numerical slack)."""
    I=Td/(10*rt); dI=np.gradient(I,lna); m=(z>zmin)&(z<zmax)
    return bool(dI[m].min()>=-tol*I[m].max()), float(dI[m].min())
def law_total(rt,pt,zmin=0.0,zmax=1e5):
    q=0.5*(1+3*pt/rt); dq=np.gradient(q,lna); m=(z>zmin)&(z<zmax); return bool(dq[m].max()<=1e-4)
def bg(dN=0.0,oc=omc):
    r=orad(dN)*a**-4; L=h**2-orad(dN)-omb-oc; return r,omb*a**-3,oc*a**-3,L
out={}
# 1. LCDM and Delta N_eff
for dN in (0.0,0.3):
    r,b,c,L=bg(dN); out[f'LCDM dNeff={dN}']=law(c+4*L,r+b+c+L)
# 2. fluid EDE, same model as q_crit.py
def ede_rho(f,zc,wn):
    r,b,c,L=bg(); ac=1/(1+zc); base=(r+b+c+L)[np.argmin(abs(a-ac))]; A=f*base/(1-f); x=(a/ac)**(3*(1+wn))
    return 2*A/(1+x), -1+(1+wn)*x/(1+x)
def fcrit(zc,wn,dark=True):
    r,b,c,L=bg(); lo,hi=0.0,0.3
    for _ in range(40):
        f=0.5*(lo+hi); rE,wE=ede_rho(f,zc,wn); rt=r+b+c+L+rE
        good=law(c+4*L+(1-3*wE)*rE,rt)[0] if dark else law_total(rt,r/3-L+wE*rE)
        lo,hi=(f,hi) if good else (lo,f)
    return round(lo,3)
for wn,nm in ((0.5,'EDE n=3'),(1.0,'EDE w->1')):
    for zc in (1500,3500,8000):
        out[f'{nm} zc={zc}']=dict(total=fcrit(zc,wn,False),dark=fcrit(zc,wn,True))
# 3. mimetic well (q_crit.py): extra dust dw*S*a^-3 that disappears around zc. q_crit.py puts it in H^2 alone; here the
#    dust that disappears goes into the potential, as the exchange eps' + 3H eps = -V' requires, which makes V < 0 before
#    the transition (the well). Total law from q(H) for both bookkeepings; dark-sector law for the consistent one.
def qH(rt):
    q=-1-0.5*np.gradient(np.log(rt),lna); dq=np.gradient(q,lna); m=(z>0)&(z<1e5); return bool(dq[m].max()<=1e-4)
for zc in (2000,5000):
    S=0.5*(1-np.tanh((lna+np.log(1+zc))/0.3)); r,b,c,L=bg(); res={}; d=lna[1]-lna[0]
    for nm in ('total, extra dust only (q_crit.py)','total, with the well','dark, with the well'):
        for dw in np.arange(0.001,0.2,0.001):
            E=dw*S; e=E*a**-3; g=-np.gradient(E,lna)*a**-3
            V=np.concatenate([[0],np.cumsum(0.5*(g[1:]+g[:-1])*d)]); V=-(V[-1]-V)
            if nm.startswith('total, extra'): good=qH(r+b+c+L+e)
            elif nm.startswith('total'): good=qH(r+b+c+L+e+V)
            else: good=law(c+e+4*(L+V),r+b+c+L+e+V)[0]
            if not good: res[nm]=round(float(dw),3); break
        else: res[nm]='>0.2'
    out[f'mimetic well s=0.3 zc={zc}: critical dw']=res
# 4. dust created by the potential after recombination (q_transfer2.py), law tested on 0.01<z<1e5
def crea(D,zt,s):
    d=lna[1]-lna[0]; omce=omc/(1+D); x=(lna+np.log(1+zt))/s; sig=0.5*(1+np.tanh(x)); C=D*omce*sig
    dC=D*omce*0.5/np.cosh(x)**2/s; g=dC/a**3; V=np.concatenate([[0],np.cumsum(0.5*(g[1:]+g[:-1])*d)]); V=V[-1]-V
    L=h**2-orad()-omb-omce; r=orad()*a**-4; eps=(omce+C)*a**-3; rt=r+omb*a**-3+eps+V+L
    return eps+4*(V+L), rt, r/3-V-L
for zt in (3,10,30,100,300,1000):
    for s in (0.25,0.5,1.0):
        res={}
        for nm in ('total','dark'):
            lo,hi=0.0,3.0
            def good(D):
                Td,rt,pt=crea(D,zt,s); return law(Td,rt,zmin=0.01)[0] if nm=='dark' else law_total(rt,pt,zmin=0.01)
            if good(hi): lo=hi
            else:
                for _ in range(40):
                    mid=0.5*(lo+hi); lo,hi=(mid,hi) if good(mid) else (lo,mid)
            res[nm]=round(lo,4)
        out[f'created dust zt={zt} s={s}: max Domega_c/omega_c']=res
# 5. w0wa (DESI-like), dark energy as a dark fluid
def w0wa(Om,w0,wa,dark=True):
    Or=orad()/h**2; Ob=omb/h**2; Oc=Om-Ob; Ode=1-Om-Or
    rde=Ode*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a)); wde=w0+wa*(1-a); rt=Or*a**-4+Om*a**-3+rde
    return law(Oc*a**-3+(1-3*wde)*rde,rt) if dark else law_total(rt,Or*a**-4/3+wde*rde)
out['w0wa (0.31,-0.85,-0.54)']=dict(total=w0wa(0.31,-0.85,-0.54,False),dark=w0wa(0.31,-0.85,-0.54)[0])
for k,v in out.items(): print(k,v)
json.dump(out,open('q_dark.json','w'),indent=1)
