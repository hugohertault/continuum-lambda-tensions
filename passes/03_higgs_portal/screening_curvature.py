"""Orders of magnitude: coupling of m_e to R, to □φ (mimetic, = θ = 3H in cosmology), and cost as an effective γ term."""
import numpy as np
h=0.683; Om=0.304; Or=9.0e-5; OL=1-Om-Or
E=lambda z: np.sqrt(Om*(1+z)**3+Or*(1+z)**4+OL)
H0_kms=100*h; H0_GeV=2.133e-42*h; MP2=(2.435e18)**2   # reduced Planck mass squared
d_rec=0.008; borne_q=3e-7       # target Δm_e/m_e at z=1100; |Δμ/μ| at z=0.89 (2σ)
# 1) Ricci: R = 8πG(ρ - 3p); ratio R(cloud)/R(cosmo, z=1100) = ρ_cloud/ρ_m(1100) (radiation: p = ρ/3 does not contribute)
rc=1.878e-29*h**2; rho_rec=rc*Om*1101**3
for n in [1e2,1e3,1e4]:
    print('Ricci : nuage n(H2)=%.0e cm^-3 -> R_nuage/R_rec = %.2f'%(n,2*1.6726e-24*n/rho_rec))
print('Ricci : Terre -> R/R_rec = %.1e'%(5.5/rho_rec))
# 2) □φ = θ: cosmic 3H; bound galaxies: θ ≈ 0 on average; accretion flow θ ~ 3 v/r
th_rec=3*H0_kms*E(1100); th_089=3*H0_kms*E(0.89); th_0=3*H0_kms
th_inf=3*200/0.010   # 200 km/s over 10 kpc, in km/s/Mpc
print('θ(1100)=%.2e, θ(0.89)=%.2e, θ(0)=%.2e, galactic accretion ~%.1e km/s/Mpc'%(th_rec,th_089,th_0,th_inf))
for n in [1,2,3]:
    r=lambda th:(th/th_rec)**n*d_rec
    print(' n=%d : δ(cosmic z=0.89)=%.1e  δ(accretion flow)=%.1e  δ(today)=%.1e  bound %.0e'%(n,r(th_089),r(th_inf),r(th_0),borne_q))
# 3) cost: a term F(□φ) = -ΔV(□φ) is equivalent to γ_eff ~ ΔV / (M_P^2 (□φ)^2) (Chamseddine-Mukhanov-Vikman normalisation)
box=3*H0_GeV*E(1100)
for nom,dV in [('vev (V_EW)',4*d_rec*1.1888e8),('Yukawa (electron zero point)',(5.11e-4)**4/(16*np.pi**2)*d_rec)]:
    print('γ_eff via %s : %.1e   (Lyman-α: γ < 2e-9; stability: γ < 2/3)'%(nom,dV/(MP2*box**2)))
