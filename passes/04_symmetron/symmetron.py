"""Symmetron carried by the mimetic conformal mode: structural tests and orders of magnitude.
Output: symmetron.json (keys kept in French, as in the stored results)"""
import sympy as sp, numpy as np, json
out = {}
# --- 1) The linearised constraint contains no mass term ------------------------------------
t, x, eps = sp.symbols('t x epsilon')
a = sp.Function('a')(t); Phi = sp.Function('Phi')(t, x); Psi = sp.Function('Psi')(t, x)
dphi = sp.Function('dphi')(t, x)
mu, lam, M, rho = sp.symbols('mu lambda_s M rho', positive=True)
ginv_tt = -1/(1 + 2*eps*Phi); ginv_xx = 1/(a**2*(1 - 2*eps*Psi))
phi = t + eps*dphi
C = ginv_tt*sp.diff(phi, t)**2 + ginv_xx*sp.diff(phi, x)**2 + 1
C1 = sp.simplify(sp.diff(C, eps).subs(eps, 0))
out['contrainte_ordre1'] = str(C1)          # -> 2*Phi - 2*dphi_t : dphi_t = Phi
# effective symmetron potential V_eff = -mu^2 phi^2/2 + lam phi^4/4 + rho phi^2/(2M^2)
p = sp.Symbol('p')
Veff = -mu**2*p**2/2 + lam*p**4/4 + rho*p**2/(2*M**2)
m2 = sp.diff(Veff, p, 2)
# The only place where V_eff enters: the dust source (through lambda), not the dphi equation
out['equation_dphi'] = "d(dphi)/dt = Phi  (aucune dépendance en V_eff, V_eff'' ou rho)"
out['masse_symetron_ordinaire'] = str(m2)
out['ou_entre_Veff'] = "d eps/dt + 3H eps = -dV/dt - rho_m dA/dt : échange d'énergie, pas de masse"

# --- 2) Contrast of phi between environments: phi = proper time ---------------------------
# delta phi / t0 ~ |Phi| (desynchronisation of clocks)
env = {'surface de la Terre': 7e-10, 'Soleil a 1 UA': 1e-8, 'Voie lactee (Soleil)': 1e-6,
       'centre d amas': 1e-5, 'vide cosmique': -1e-5}
out['contraste_phi'] = {k: v for k, v in env.items()}
out['contraste_requis_symetron'] = 1.0   # phi goes from 0 (dense) to v (void)
out['deficit'] = 1.0/1e-5

# --- 3) Matter coupling A(phi): necessarily universal in time -> G-dot bound ----------------
H0_yr = 67.4/977.8e9          # H0 in 1/yr
Gdot = 1.5e-13                # |d ln(GM)/dt| / an, 2 sigma ~ LLR (Hofmann & Müller 2018)
beta_max = Gdot/H0_yr         # |d ln A / d(H0 t)| aujourd'hui
out['H0_par_an'] = H0_yr
out['beta_eff_max'] = beta_max
out['fraction_masse_baryons_vers_poussiere_par_temps_Hubble'] = beta_max

# --- 4) Symmetron in □phi (= theta): f(□phi) -> ghost or gradient instability ---------------
# Firouzjahi, Gorji, Hosseini Mansoori 2017 : S2 = a^3[(3-2/f'')R'^2 + (dR)^2/a^2], cs2 = f''/(2-3f'')
fpp = sp.Symbol('f2')
kin = 3 - 2/fpp; cs2 = fpp/(2 - 3*fpp)
regimes = {}
for v in [-0.5, -1e-3, 1e-10, 1e-3, 0.5, 1.0]:
    regimes[str(v)] = dict(cinetique=float(kin.subs(fpp, v)), cs2=float(cs2.subs(fpp, v)),
                           diagnostic=('ghost' if kin.subs(fpp, v) < 0 else 'sain') + ' / ' +
                           ('gradient instable' if cs2.subs(fpp, v) < 0 else 'gradient stable'))
out['f_box_phi_regimes'] = regimes
# maximal |cs| tolerated in voids (cs2<0): < 1 e-fold in a Hubble time
c_kms = 299792.458; L_H = c_kms/67.4   # Mpc
kmax = {'1 Mpc^-1 (amas)': 1.0, '1 kpc^-1 (galaxies)': 1e3, '1 pc^-1': 1e6, '1 UA^-1': 2.06e11}
out['cs_max_vide'] = {k: 1/(kv*L_H) for k, kv in kmax.items()}
out['cs_max_vide_kms'] = {k: c_kms/(kv*L_H) for k, kv in kmax.items()}
json.dump(out, open('symmetron.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
