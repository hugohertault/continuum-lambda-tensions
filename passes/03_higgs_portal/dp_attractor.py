import os as _os
"""Damour-Polyakov / Damour-Nordtvedt attractor: scalar χ (in units of M_P) coupled to the trace of matter,
A(χ) = exp(κ χ^2/2); equation (Einstein frame, N = ln a, 3 - χ'^2 ≈ 3):
  χ'' + (3/2)(1 - w_tot) χ' + 3 (ρ_m/ρ_tot)... more precisely  (2/3)χ'' + (1-w)χ' = -(1-3w) κ χ
with w = p_tot/ρ_tot (radiation does not source: 1-3w counts only matter and Λ (1-3w = 4 for Λ!)).
Matter and Λ are followed separately:  (1-3w)ρ_tot = ρ_m + 4ρ_Λ.
Non-universal coupling to the electron: δ ln m_e = ξ χ (linear) => δ(z) ∝ χ(z). We require δ(1100) = 0.008."""
import numpy as np, json
from scipy.integrate import solve_ivp
Om,Or=0.304,9.0e-5; OL=1-Om-Or
def rhs(N,y,k):
    x,v=y; a=np.exp(N); rm=Om*a**-3; rr=Or*a**-4; rl=OL; rt=rm+rr+rl
    w=(rr/3-rl)/rt; src=(rm+4*rl)/rt
    return [v,1.5*(-(1-w)*v-src*k*x)]
res={}
for k in [0.1,1,3,10,30,100]:
    s=solve_ivp(rhs,[np.log(1e-6),0],[1.0,0.0],args=(k,),rtol=1e-10,atol=1e-14,dense_output=True,max_step=0.01)
    x=lambda z: s.sol(-np.log1p(z))[0]; v=lambda z: s.sol(-np.log1p(z))[1]
    d_rec=x(1100); r089=abs(x(0.89)/d_rec); r0=abs(x(0)/d_rec)
    # drift today: d ln m_e/dt = ξ χ' H0; with δ(1100)=0.008
    H0yr=1/14.38e9; drift=abs(v(0)/d_rec)*0.008*H0yr
    # envelope (max |χ| over z<1)
    zz=np.linspace(0,1,200); env=max(abs(x(z)) for z in zz)/abs(d_rec)
    res[k]=dict(ratio_z089=r089,ratio_z0=r0,env_z_lt1=env,derive_par_an=drift)
    print('κ=%5g  δ(0.89)/δ(1100)=%.2e  δ(0)/δ(1100)=%.2e  max_{z<1}=%.2e  => δ(0.89)=%.1e (bound 1.6e-7*)  drift=%.1e /yr (bound 1.1e-16)'%(k,r089,r0,env,0.008*r089,drift))
json.dump(res,open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'dp_attractor.json'),'w'),indent=1)
print('(*) Bagdonaite et al. 2014 : Δμ/μ = (-1.0 ± 1.3)e-7; we take |Δμ/μ| < ~3e-7 at 2σ, δm_e/m_e ≈ Δμ/μ')
