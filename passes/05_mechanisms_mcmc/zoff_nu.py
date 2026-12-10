"""Switch-off redshift of the electron-mass coupling with massive neutrinos.
X = max(0, 3 w_tot) vanishes when the total pressure vanishes: p_gamma + p_nu(z) = rho_Lambda (dust has no pressure,
the potential of the clock is ~ rho_Lambda at z ~ 12). With massless neutrinos this is rho_r = 3 rho_Lambda and
1 + z_off = (3 Omega_Lambda/Omega_r)^(1/4) = 12.3 (z_off = 11.3). A neutrino of mass m contributes its Fermi-Dirac pressure,
which falls below rho/3 once T_nu(z) ~ m/3."""
import numpy as np, json
from scipy.optimize import brentq
h=0.68; OL=0.69                       # as in q_law.py and Sec. 6 of the paper
T0=2.7255*8.617333e-5                     # photon temperature today, eV
Tnu0=T0*(4/11)**(1/3)*(3.044/3)**(1/4)    # effective neutrino temperature (N_eff = 3.044)
rho_c=8.0992e-11*h**2                     # eV^4
rhoL=OL*rho_c
p_g=lambda z: (np.pi**2/15)*(T0*(1+z))**4/3
x=np.linspace(1e-6,40,40001); dx=x[1]-x[0]; occ=1/(np.exp(x)+1)
def p_nu(m,z):
    """pressure of one neutrino + antineutrino species (2 helicity states), Fermi-Dirac at T_nu."""
    T=Tnu0*(1+z); q=x*T; E=np.sqrt(q**2+m**2)
    return 2/(2*np.pi**2)*np.sum(q**4/(3*E)*occ)*dx*T
def zoff(masses):
    return brentq(lambda z: p_g(z)+sum(p_nu(m,z) for m in masses)-rhoL,5,40)
dm21,dm31=7.42e-5,2.515e-3                # eV^2 (NuFIT 5.3, normal ordering); |dm32| = 2.498e-3 inverted
def NO(m1): return [m1,np.sqrt(m1**2+dm21),np.sqrt(m1**2+dm31)]
def IO(m3): m2=np.sqrt(m3**2+2.498e-3); return [m3,np.sqrt(m2**2-dm21),m2]
def sum_to(f,S): m=brentq(lambda m0: sum(f(m0))-S,0,1); return f(m)
cases={'massless':[0,0,0],
       'one massive 0.06 eV (Boltzmann-code default)':[0,0,0.06],
       'normal ordering, m1 = 0 (sum 0.059 eV)':NO(0.0),
       'normal ordering, sum 0.10 eV':sum_to(NO,0.10),
       'inverted ordering, m3 = 0 (sum 0.099 eV)':IO(0.0),
       'degenerate, sum 0.30 eV':[0.1,0.1,0.1]}
out={}
for k,ms in cases.items():
    zo=zoff(ms); out[k]=dict(masses_eV=[round(float(m),4) for m in ms],z_off=round(zo,2)); print('%-48s z_off = %.2f'%(k,zo))
assert abs(out['massless']['z_off']-11.3)<0.15
# the dependence on the sum for normal ordering
grid={}
for S in (0.06,0.08,0.10,0.15,0.20,0.30):
    grid[S]=round(zoff(sum_to(NO,S)),2)
print('normal ordering, z_off vs sum m_nu:',grid); out['NO grid']=grid
json.dump(out,open('zoff_nu.json','w'),indent=1)
