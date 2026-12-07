# A symmetron carried by the conformal mode?

Date: 6 December 2026. Code: `passes/04_symmetron/symmetron.py`, output `symmetron.json`. Follows `03_higgs_screening_curvature.md` and `02_negative_well.md`.

## Question

Can the field that carries space-time (φ, the mimetic clock) have an effective mass that depends on the ambient density, tachyonic in vacuum and stable in matter, like a symmetron?

## Verdict

**No, and the failure is structural, not a matter of parameters.** The three ways of building a symmetron with the conformal mode fail for three distinct reasons.

| Construction | What happens | Key number |
|---|---|---|
| A. Symmetron potential V(φ) + ρ φ²/2M² on φ itself | φ has no mass: the linearised constraint gives δφ̇ = Φ, with neither V_eff'' nor ρ. The effective potential only transfers energy to the dust. | m²_eff = −μ² + ρ/M² **appears nowhere** |
| B. Matter coupling A(φ) (the mass "symmetron") | φ = proper time, identical everywhere up to \|Φ\|/c². A(φ) therefore varies with cosmic time **in the same way inside the Earth and in a void**: no screening possible. | contrast of φ ≤ 10⁻⁵ against O(1) required; \|d ln A/d(H₀t)\| < 2·10⁻³ (LLR) |
| C. Symmetron in □φ = θ (the only local quantity that distinguishes haloes and voids) | A term f(□φ) is needed. The perturbation spectrum is then either a ghost (f'' between 0 and 2/3) or gradient-unstable (elsewhere). Changing sign with density only moves from one disease to the other. | in voids, \|c_s\| < 7·10⁻⁵ km/s if the theory holds down to the parsec |

**The difference with a real symmetron.** The tachyonic instability of a symmetron is benign: its rate is bounded by μ ~ H₀, and it stops at the minimum of the potential. The only analogue available for the conformal mode is the gradient instability, whose rate k|c_s| grows without bound at small scales. This is not a mechanism, it is the disease known since 2017.

## 1. Construction A: the conformal mode has no mass

With g^{μν}∂φ∂φ = −1 and φ = t + δφ in Newtonian gauge, the first-order constraint gives (sympy):

  2Φ − 2 ∂_t δφ = 0, i.e. δφ̇ = Φ.

This first-order equation fixes δφ by the geometry. The potential V_eff(φ) = −μ²φ²/2 + λφ⁴/4 + ρφ²/2M² enters only the λ equation, hence the dust density:

  dε/dt + 3Hε = −dV/dt − ρ_m dA/dt.

An ordinary symmetron has m² = −μ² + ρ/M² + 3λφ²: this term has nowhere to live here. **Checked**: "no wave, hence no tachyon" holds, including at the top of the cosine potential.

## 2. Construction B: a coupling A(φ) cannot be screened

A symmetron screens because the field value inside a dense object is fixed by the **local** density. Here the value of φ is proper time, and clocks desynchronise only by |Φ|/c²:

| Environment | δφ / t₀ |
|---|---|
| surface of the Earth | 7·10⁻¹⁰ |
| Sun at 1 AU | 10⁻⁸ |
| Milky Way | 10⁻⁶ |
| cluster centre | 10⁻⁵ |
| cosmic void | −10⁻⁵ |

A symmetron needs φ to go from 0 (dense) to its vacuum value, an order-one contrast. **A factor 10⁵** is missing. Any function A(φ) therefore acts as a universal time variation of masses, constrained by lunar laser ranging: |Ġ/G| ≲ 1.5·10⁻¹³ per year (2σ, Hofmann & Müller 2018), i.e. |d ln A/d(H₀t)| < 2·10⁻³ today.

**The only real "environmental" effect**: the mimetic dust locally receives −ρ_m dA/dt, proportional to the ambient matter density. This does follow the density, but without threshold or phase change, and it is bounded at 0.2 % of the baryonic mass per Hubble time. Negligible.

## 3. Construction C: a symmetron in □φ alternates ghost and instability

□φ = θ, the local expansion rate, is 3H in voids and ≈ 0 or negative in haloes. A symmetron that depends on it is written with a term f(□φ). The quadratic action of perturbations (Firouzjahi, Gorji, Hosseini Mansoori 2017, eqs. 24–26) is

  S₂ = ∫ a³ [ (3 − 2/f'') Ṙ² + (∂R)²/a² ],  c_s² = f''/(2 − 3f'').

| f''(θ) | kinetic term | c_s² | diagnosis |
|---|---|---|---|
| −0.5 | +7 | −0.14 | gradient instability |
| −10⁻³ | +2003 | −5·10⁻⁴ | gradient instability |
| +10⁻¹⁰ | −2·10¹⁰ | +5·10⁻¹¹ | ghost |
| +10⁻³ | −1997 | +5·10⁻⁴ | ghost |
| +0.5 | −1 | +1 | ghost |
| +1 | +1 | −1 | gradient instability |

There is no healthy value. An f'' that changes sign with θ ("tachyonic in voids, stable in matter") puts voids in the gradient-unstable regime and haloes in the ghost regime. Zheng, Shen, Mou & Li (2017) confirm that f(□φ) extensions do not cure the problem.

In voids, the instability must make less than one e-fold in a Hubble time down to the smallest scale k where the theory applies: |c_s| < aH/k.

| k_max | maximal \|c_s\| |
|---|---|
| 1 Mpc⁻¹ | 67 km/s |
| 1 kpc⁻¹ | 0.07 km/s |
| 1 pc⁻¹ | 7·10⁻⁵ km/s |
| 1 AU⁻¹ | 3·10⁻¹⁰ km/s |

Without a physical cutoff, c_s must vanish, which brings back pure mimetic gravity.

## 4. Literature remark

Even an **independent** symmetron (a second scalar, unrelated to the conformal mode) cannot produce dark energy: the theorems of Wang, Hui & Khoury (2012) show that screened fields of this type (chameleon, symmetron, dilaton) have a range ≲ Mpc and cannot accelerate the expansion. They can only add a fifth force at small scales.

## What remains true in the starting intuition

- The conformal mode does react to the ambient density, but **through ordinary gravity**: its dust contracts towards dense regions, θ becomes negative, and this leads to the caustics of haloes.
- The behaviour closest to an "amplification" is the negative well (`02_negative_well.md`), which the CMB rejects.

## Sources

- Firouzjahi, Gorji, Hosseini Mansoori, *Instabilities in mimetic matter perturbations*, arXiv:1703.02923
- Zheng, Shen, Mou, Li, *On (in)stabilities of perturbations in mimetic models with higher derivatives*, arXiv:1704.06834
- Ijjas, Ripley, Steinhardt, *NEC violation in mimetic cosmology revisited*, arXiv:1604.08586
- Wang, Hui, Khoury, *No-go theorems for generalized chameleon field theories*, arXiv:1208.4612
- Hofmann & Müller, *Relativistic tests with lunar laser ranging*, CQG 35, 035015 (2018) (Ġ/G value from memory, not re-checked online)
