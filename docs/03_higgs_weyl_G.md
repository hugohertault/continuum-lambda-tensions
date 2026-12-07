# Universal Weyl rescaling: all masses vary together, M_Pl included

Script: `passes/03_higgs_portal/weyl_g.py`. Date: 5 December 2026.

## 1. Does the vacuum energy really cancel?

Starting point: in the Jordan frame all particle masses are fixed, and only M_Pl² depends on the boson, M_Pl²(φ) = M₀²(1+F). In the Einstein frame (g_E = (1+F) g_J), a constant vacuum energy V_J becomes

  V_E = V_J / (1+F)²

This quantity varies, but V_E / M_E⁴ = V_J / M_J⁴(φ) stays equal to the physical ratio. What is measurable is this dimensionless ratio, and it does not depend on the frame.

- **Truly universal rescaling** (masses AND M_Pl together): a change of units, a gauge. V/M_Pl⁴ is constant, the factor 10⁴⁴ disappears, but nothing observable happens at all. Neither H₀ nor the dark matter changes.
- **Physical version** (fixed masses, varying G): in the Jordan frame the vacuum energy is constant. It is therefore absorbed once and for all by the unimodular integration constant, without new tuning. **Yes, the 10⁴⁴ problem is avoided**, under three conditions:
  1. the coupling must be strictly universal (bare Λ, UV cutoff, Λ_QCD);
  2. the quantum trace anomaly breaks scale invariance, so universality is only approximate;
  3. one must accept that the observed cosmological constant remains a free parameter. The old Λ problem is not solved, only moved.

  The observable is then no longer a variation of m_e but a variation of G.

## 2. What ΔG/G is needed for H₀?

The script computes the effect of G_early = G_fac · G₀ before recombination, at fixed θ_s. The estimate H₀ ∝ 1/r_s is optimistic.

| G_rec/G₀ | r_s/r_s0 | H₀ (approx.) |
|---|---|---|
| 1.04 | 0.981 | 68.8 |
| 1.06 | 0.971 | 69.5 |
| 1.10 | 0.954 | 70.8 |
| 1.18 | 0.921 | 73.3 |

Reaching SH0ES (73) requires **G larger by 16 to 18 % at recombination**. This is the same degeneracy as dark radiation (ΔN_eff ≈ 1.2 to 1.4). The scenario is excluded by the CMB damping tail: r_s and the Silk diffusion scale do not vary in the same way.

The literature confirms that, with Planck + DESI, realistic scalar-tensor models do not go beyond H₀ ≈ 69 to 70:
- arXiv:2501.15298: the best case is Brans–Dicke Galileon, with the SH0ES tension reduced to 1.2σ, against 4.5σ in ΛCDM. The paper also compares induced gravity, but I could not read its result tables.
- For comparison, modified recombination with DESI gives 70.0 ± 1.1 (arXiv:2406.10202), and varying m_e gives 69.41 ± 0.68 (arXiv:2508.09025).

## 3. Constraints

- **BBN**: G_BBN/G₀ = 0.98 ± 0.06 (95 %, Alvey et al. 1910.10730), hence at most +4 %. And θ = 3H is about 10⁸ times larger at BBN than at recombination. A coupling F(□φ) growing with θ would therefore give an even more modified G_BBN. An exactly tuned saturation between the two epochs would be needed: a fine-tuning.
- **Ġ/G today (LLR)**: (7.1 ± 7.6)·10⁻¹⁴ /yr (Hofmann & Müller 2018). In the Earth–Moon system □φ ≈ 0, so G is frozen there and the LLR constraint is satisfied automatically. This is the good side of the □φ switch-off.
- **Mean cosmological Ġ/G**: going from 1.16 to 1 between z = 1090 and today gives about 10⁻¹¹ /yr. This is outside the BBN/CMB bound of 0.7(+3.8/−4.3)·10⁻¹² /yr. With +4 %, we get 3·10⁻¹² /yr, at the limit.
- **Fifth force (Cassini)**: a propagating universal scalar is excluded, but the mimetic φ does not propagate. However, the F(□φ)R term may add an extra degree of freedom, possibly a ghost. Open point to check.

## 4. Cost of the □φ switch-off

With F = δ(□φ/θ_rec)ⁿ, expanding M²F(□φ)R/2 produces an effective term γ(□φ)², with γ_eff ≈ n(n−1)δ/6. According to Chamseddine, Mukhanov and Vikman (2014), the mimetic dark matter then acquires a sound speed c_s² = γ/(2−3γ) ≈ δ/6 for n = 2.

- For δ = 0.16 (SH0ES case), c_s² ≈ 0.03.
- For δ = 0.04, c_s² ≈ 7·10⁻³.
- The Planck GDM bound is c_s² < 3.2·10⁻⁶ (99.7 %, Kopp, Skordis & Thomas 1601.05097).
- Hence δ ≲ 2·10⁻⁵, which gives ΔH₀ ≈ 0.

## Verdict

1. **Vacuum energy**: the universal rescaling does remove the 10⁴⁴ factor. But either it is pure gauge, with no effect, or it is a varying G, and the constant vacuum energy is absorbed once, which is a real conceptual gain (anomaly aside).
2. **H₀**: ΔG/G ≈ +17 % at recombination would be needed, which is excluded by BBN (≤ 4 %), by the CMB damping tail and by Ġ/G. A realistic ΔG/G of a few percent gives H₀ ≈ 68.5 to 69.5, at best comparable to other early solutions.
3. **□φ switch-off**: it protects LLR, but by turning the mimetic dark matter into a fluid with pressure. The CMB then forces δ ≲ 10⁻⁵, which kills the effect on H₀.

**Conclusion**: the Weyl / varying-G route is consistent and handles the vacuum-energy problem better than the Higgs portal. But with the same boson that makes the dark matter, it cannot explain H₀: the two roles contradict each other through c_s². The only way out would be a variation of G through a coupling that gives no (□φ)² term, for example F(φ) instead of F(□φ). But then the local switch-off is lost, and Cassini and LLR come back (this is the F(φ)R case of `03_higgs_fphi_R.md`).
