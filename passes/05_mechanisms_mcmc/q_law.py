"""Second law dI/dt>=0 with I = R l^2/30, l=1/H  <=>  I=(1-q)/5 ... check: I=R/(30H^2), R=6(Hdot+2H^2) => I=(2+Hdot/H^2)/5=(1-q)/5
=> law <=> q(t) non-increasing. The families of H0 solutions are tested."""
import numpy as np, json
lna=np.linspace(np.log(1/1e6),0,200001); a=np.exp(lna)
h=0.68; om_r=4.18e-5*(1+0.2271*3.046)/ (1+0.2271*3.046) # photons+nu
om_g=2.47e-5; om_nu=om_g*0.2271*3.046; omr=om_g+om_nu
omb=0.0224; omc=0.120; omm=omb+omc
def H2(extra=0, dNeff=0.0, oc=omc):
    rr=(om_g+om_g*0.2271*(3.046+dNeff))*a**-4
    rm=(omb+oc)*a**-3
    L=h**2-(om_g+om_g*0.2271*(3.046+dNeff))-(omb+oc)
    return rr+rm+L+extra
def qof(H2v, Gfac=None):
    # H^2 = G*rho: multiplied by Gfac
    if Gfac is not None: H2v=H2v*Gfac
    dlnH=0.5*np.gradient(np.log(H2v),lna)
    return -1-dlnH
def report(name,q,zmin=0):
    dq=np.gradient(q,lna); z=1/a-1
    m=(z>zmin)&(z<1e5)
    i=np.argmax(dq[m]); 
    return dict(model=name,max_dq_dlna=float(dq[m][i]),z_at=float(z[m][i]),violates=bool(dq[m][i]>1e-4))
out=[]
q0=qof(H2()); out.append(report('LCDM',q0))
out.append(report('m_e variable (H inchange)',q0))
out.append(report('DeltaNeff=0.3',qof(H2(dNeff=0.3))))
# fluid EDE (Poulin et al. 2018): rho = 2 rho_c/(1+(a/ac)^{3(1+wn)}), f = fraction at zc
def ede(f,zc,wn):
    ac=1/(1+zc); base=H2()[np.argmin(abs(a-ac))]
    rc=f*base/(1-f)
    return 2*rc/(1+(a/ac)**(3*(1+wn)))*0.5*2/2
for f,zc,wn,nm in [(0.10,3500,0.5,'EDE n=3 (f=0.10, zc=3500)'),(0.05,3500,0.5,'EDE n=3 (f=0.05)'),(0.02,3500,0.5,'EDE n=3 (f=0.02)'),(0.10,3500,1.0,'EDE cinetique w->1 (type AdS-EDE)')]:
    out.append(report(nm,qof(H2(ede(f,zc,wn)))))
# mimetic well: rho_dark a^3 = omc + dw*S, S=0.5(1-tanh((x-xc)/s))
for dw,zc in [(0.04,2000),(0.01,5000),(0.002,5000)]:
    S=0.5*(1-np.tanh((lna+np.log(1+zc))/0.3))
    out.append(report(f'puits mimetique dw={dw} zc={zc}',qof(H2(extra=dw*S*a**-3))))
# varying G: profile B of docs/03_higgs_fphi_R.md (G=1/F, F=1-delta*S, switch-off at zt with width w in ln a)
def step(x,x0,w): return 0.5*(1+np.tanh((x-x0)/w))
res_G=[]
for delta in [0.018,0.029]:
    for w in [0.25,0.5,1.0,2.0,3.0]:
        for zt in [400]:
            S=step(-lna,np.log1p(zt),w)*(1-step(-lna,np.log1p(1e5),1.0))
            G=1/(1-delta*S)
            r=report(f'G variable profil B delta={delta} zt={zt} w={w}',qof(H2(),G),zmin=0); res_G.append(r); out.append(r)
# minimal allowed width for delta=0.018: fine scan
for delta in [0.018,0.029,0.05]:
    for w in np.arange(0.25,6.01,0.25):
        S=step(-lna,np.log1p(400),w)*(1-step(-lna,np.log1p(1e5),1.0))
        r=report('',qof(H2(),1/(1-delta*S)))
        if not r['violates']:
            out.append(dict(model=f'G profil B delta={delta}: largeur minimale permise w={w:.2f}')); break
# matter era alone: slope of q
for r in out: print(r)
json.dump(out,open('q_law.json','w'),indent=1,ensure_ascii=False)
