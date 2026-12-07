# Can the amplitude δ_* of the m_e(I) coupling be derived?

Date: 7 December 2026. Follows `05_me_saturation.md` §6.

## Verdict

**No, not within the current axioms.** The framework fixes the *form* of the coupling, but not its *amplitude*.
- The form: exponent n = 1/2 (mean field), predicted switch-off at z = 11.3 (ρ_r = 3ρ_Λ), BBN ratio 2.03.
- The amplitude δ_* depends on three microscopic constants that appear only through one combination. It therefore remains **a free parameter**, fitted to the data.

The obstacle is not only the lack of microphysics. The change of the electron zero-point energy is about 6·10²⁰ times the density of the universe at recombination. In the mimetic sector it would not be "forgotten": it would be converted into dust (§3). Any derivation of δ_* must therefore start from a mechanism that prevents the zero-point energy from gravitating. This problem is shared by all varying-constant models, but our framework makes it explicit.

## 1. What the data fix

δ_* is constrained between about 0.5 % and 1 % depending on the combination:
- P-ACT + DESI + Pantheon+: 0.53 % at the best fit;
- Planck-lite: 0.68 %;
- with SH0ES: 1.0 %.

The final MCMC posterior (P-ACT + SPT-3G + PR4 lensing + SPT-3G lensing + DESI + Pantheon+, HMcode) gives **δ_* = 0.53 ± 0.35 %** (`passes/05_mechanisms_mcmc/chains/summary_meBBN_pact_lens_spt_sptlens_nl.json`).

## 2. Mean field: the form is fixed, the amplitude is not

In the "phase transition" reading (`05_me_saturation.md` §1), I/I_m plays the role of a reduced temperature. A Landau free energy for the order parameter ψ:

  F(ψ) = A (I − I_m) ψ² + B ψ⁴  ⇒  ψ² = A I_m X / (2B)  for I < I_m,  X = 1 − I/I_m = 3 w_tot,

and a Yukawa coupling y ψ ē e. We get:

  δm_e/m_e = (y/m_e) √(A I_m / 2B) · X^{1/2} ≡ g · X^{1/2},  hence δ_* = g · X_*^{1/2}, with X_*^{1/2} = 0.49.

- **Fixed by the framework**: the exponent 1/2, the exact zero at I = I_m (z = 11.3), and the BBN/recombination ratio.
- **Not fixed**: g = (y/m_e)√(A I_m/2B). The data give g ≈ 0.011 ± 0.007.

"Natural" values the framework could provide without microphysics:
- **g ~ 1** (ψ is I itself, order-one coupling): δ_* ≈ 0.5. Excluded by a factor of about 70.
- **g ~ (m_e/M_P)^k** (gravitational coupling): δ_* ≈ 0. No effect.

The required value, g ~ 10⁻², is small without being tiny. It is of the same order as the fine-structure constant (2α = 0.0146), but nothing justifies the comparison: numerology, not to be used in the paper.

## 3. The zero-point energy: the real obstruction

A Dirac loop gives ρ_vac ∝ −m_e⁴ ln(m_e²/μ²)/(16π²). A change δ of m_e between z = 1090 and z = 11 therefore changes the vacuum energy by:

| δ_* | Δρ_vac | Δρ_vac / ρ(z = 1090) | Δρ_vac / ρ_Λ today |
|---|---|---|---|
| 0.5 % | 8.6·10¹⁸ eV⁴ | 4·10²⁰ | 3·10²⁹ |
| 0.7 % | 1.2·10¹⁹ eV⁴ | 6·10²⁰ | 5·10²⁹ |
| 1.0 % | 1.7·10¹⁹ eV⁴ | 9·10²⁰ | 7·10²⁹ |

(The order-one logarithm is omitted.)

**Mimetic specificity.** In general relativity a varying vacuum energy violates the Bianchi identity: one knows something is missing. In the mimetic framework φ = t, so any homogeneous time-dependent density is indistinguishable from a potential V(φ). The equation ε̇ + 3Hε = −V̇ then converts it into **mimetic dust**.

The decrease of m_e between recombination and z = 11 would thus create dust about 10²⁰ times the ambient density. The universe would close at once. There is neither a formal inconsistency nor a warning sign: the outcome is simply catastrophic. The framework does not hide the problem, it makes it observable.

**Necessary condition.** For any derivation of δ_*, the *time variation* of the electron zero-point energy must be decoupled from gravity to better than one part in ~10²¹. This is the same requirement as for the cosmological constant, applied here to a difference between two epochs rather than to an absolute value.

## 4. Possible ways out (none is a result yet)

1. **Vacuum-energy sequestering** (Kaloper and Padilla 2014). *Global* constraints (space-time averages) cancel the vacuum energy at all loops. The parallel with our framework is real: I is also a global quantity (paper 2). But sequestering cancels only the space-time *average*, and a variation during the history leaves a residual. One would need to show that the residual follows I and vanishes with it.
2. **The closure as a self-consistency condition.** The law I = (1 − 3w_tot)/10 relates I to the total trace. If Δρ_vac gravitated, w_tot would change by about 10²⁰ and the closure would be violated. The closure therefore *requires* that the zero point not gravitate, but provides no mechanism. A consistency argument, not a derivation.
3. **Unimodular gravity.** Close to the mimetic theory (Lagrange multiplier, Λ as an integration constant), it removes the *constant* vacuum energy. A varying vacuum energy must still be conserved by exchange with something else, which brings back §3.
4. **Varying α instead of m_e.** The problem is identical (electromagnetic zero point), and α is less efficient for H₀.

## 5. Implications for the paper

- Present δ_* as **a single phenomenological parameter**, with its posterior. The gain of the framework is structural: form of the coupling, predicted switch-off at z = 11.3, BBN ratio, H₀ ceiling ≈ 69–70. It is not a prediction of the amplitude.
- State the **zero-point-energy problem** explicitly as an open question, shared by all varying-m_e models, which usually ignore it. The mimetic framework has the merit of turning it into a quantitative constraint (created dust).
- Going further: the theoretical project is "global sequestering following I". A paper in itself, not a prerequisite for this one.

Calculation: the numbers of §3 can be reproduced with ρ_c0 = 1.0537·10⁻⁵ h² GeV/cm³, h = 0.68, ω_m = 0.142, and Δρ = m_e⁴ δ/(4π²).
