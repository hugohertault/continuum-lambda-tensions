import numpy as np, sys, json
def check(Om, w0, wa, h=0.68):
    lna=np.linspace(np.log(1/1e5),0,20001); a=np.exp(lna)
    Or=4.15e-5/h**2; Ode=1-Om-Or
    rde=Ode*a**(-3*(1+w0+wa))*np.exp(-3*wa*(1-a))
    H2=Or*a**-4+Om*a**-3+rde
    q=-1-0.5*np.gradient(np.log(H2),lna); dq=np.gradient(q,lna); z=1/a-1
    i=np.argmax(dq); return dict(max_dq=float(dq[i]),z_at=float(z[i]),ok=bool(dq.max()<=1e-4))
if __name__=='__main__':
    print(check(*map(float,sys.argv[1:4])))
