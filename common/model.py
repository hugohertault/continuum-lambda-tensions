import numpy as np
C=2997.92458  # c/100 km/s in Mpc -> H[1/Mpc] = h/C*... (H = 100h/c)
TCMB=2.7255; NEFF=3.044
OMG=2.4728e-5*(TCMB/2.7255)**4
OMR=OMG*(1+0.2271*NEFF)
def sim_sorkin(alpha, omc, omb=0.02236, nseed=1000, N=6000, lna0=np.log(1e-8), seed=0, xi=None, zon=None):
    """Everpresent Lambda: Lambda = alpha*S/V, S brownian in V (past-cone 4-volume). Units Mpc, c=1.
       returns lna grid, H [1/Mpc] array (N, nseed), ok mask"""
    rng=np.random.default_rng(seed)
    if xi is None: xi=rng.standard_normal((N,nseed))
    lna=np.linspace(lna0,0,N); d=lna[1]-lna[0]
    a=np.exp(lna); om=omc+omb
    rho=(om*a**-3+OMR*a**-4)/C**2
    H=np.zeros((N,nseed)); ok=np.ones(nseed,bool)
    chi=np.zeros(nseed); M=[np.zeros(nseed) for _ in range(4)]
    S=np.zeros(nseed); V=np.zeros(nseed); Lam=np.zeros(nseed)
    for i in range(N):
        on=(lna[i]>lna0+4) and (zon is None or lna[i]>-np.log1p(zon))
        H2=rho[i]+(Lam/3 if on else 0.)
        bad=H2<=0; ok&=~bad
        Hi=np.sqrt(np.where(bad,rho[i],H2)); H[i]=Hi
        dt=d/Hi; w=a[i]**3*dt
        chi=chi+dt/a[i]
        M[0]+=w; M[1]+=w*chi; M[2]+=w*chi**2; M[3]+=w*chi**3
        Vn=4*np.pi/3*(chi**3*M[0]-3*chi**2*M[1]+3*chi*M[2]-M[3])
        Vn=np.maximum(Vn,V)
        S=S+xi[i]*np.sqrt(Vn-V); V=Vn
        Lam=np.where(V>0,alpha*S/np.where(V>0,V,1),0.)
    return lna,H,ok
