# Screening and curvature to switch off Δm_e

Date: 5 December 2026. Follows `03_higgs_fine_tuning.md`. Calculations: `passes/03_higgs_portal/screening_curvature.py`.

## Verdict

- **Ricci: no.** In general relativity R = 8πG(ρ − 3p) follows the local density. In the molecular clouds measured at z = 0.89, R is 0.1 to 10 times its cosmic value at recombination. Same failure as the density coupling.
- **Screening (chameleon, symmetron, Vainshtein): no.** A screened object sees a field fixed by its local density, which fails on the clouds. An unscreened object feels a fifth force, unless the coupling switches off, which brings back the attractor, too slow. With Vainshtein, □π follows the local √ρ in screened regions.
- **Mimetic □φ (= expansion rate θ = 3H): yes for the switch-off, but at a catastrophic cost.** It is the only quantity that does not follow the local density: θ ≈ 0 in bound systems, and 3H in cosmology. With δ ∝ θ² (or higher), quasars, clocks and the Earth are satisfied.

  However, a coupling f(□φ)|H|² turns the vacuum energy into a higher-order term, with γ_eff ~ 10⁴⁴ (via the vev) or ~ 10²⁰ (via the Yukawa), while γ must stay below 2·10⁻⁹. The vacuum-energy problem is not solved: it is **made worse**, and now it breaks structure growth. The caustic problem in haloes comes on top.

## 1. Coupling to the Ricci curvature

| Medium | R / R_cosmic(z = 1100) |
|---|---|
| molecular cloud, n(H₂) = 10² cm⁻³ | 0.09 |
| molecular cloud, n(H₂) = 10³ cm⁻³ | **0.94** |
| molecular cloud, n(H₂) = 10⁴ cm⁻³ | 9.4 |
| Earth | 1.5·10²¹ |

Radiation does not contribute to R (p = ρ/3). This slightly reduces R at recombination but changes nothing to the conclusion: m_e(R) would give Δm_e ≈ 0.8 % in the clouds of PKS 1830−211, excluded by a factor 3·10⁴ (Δμ/μ = (−1.0 ± 1.3)·10⁻⁷).

## 2. Screening

| Type | Field value in a cloud or on Earth | Consequence |
|---|---|---|
| Chameleon (screened) | minimum for the **local** density | same failure as §1; moreover φ_min decreases with ρ, so Δm_e would be larger today than at recombination (wrong direction) |
| Symmetron (screened) | φ = 0 above ρ* | Δm_e = 0 at high density, including at recombination (wrong direction) |
| Any, **unscreened** | cosmic value | correct for the switch-off, but the electron coupling creates a fifth force (MICROSCOPE: β_e ≲ 10⁻⁵); producing 0.8 % needs ξ ≳ 10⁻², hence a coupling that switches off, i.e. the attractor, too slow by a factor ≥ 100 |
| Vainshtein | cosmic background preserved, but □π ~ √(Λ³ρ/M_P) inside the Vainshtein radius | m_e(□π) follows the local √ρ and fails; m_e(π) varies with cosmic time everywhere, which needs a tuned function, as in the mimetic case |

The pattern is general: **every local quantity built from a propagating field (R, ρ, □π, φ_min) ends up following the local density.** And the molecular clouds where m_e is measured have precisely the density of the universe at recombination.

## 3. The mimetic □φ: the only "cosmic" quantity

In the mimetic theory φ is the proper time of the dark-dust flow, and □φ = ∇·u = θ is its **expansion rate**. In cosmology θ = 3H. In a bound system (galaxy, cloud, Earth) there is no expansion, so θ ≈ 0 whatever the density. This is exactly the property sought.

With δ = 0.008 · (θ/θ_rec)ⁿ, where θ_rec = 4.8·10⁶ km/s/Mpc:

| n | cosmic δ at z = 0.89 | δ in a galactic accretion flow (θ ~ 6·10⁴) | δ today | quasar bound 3·10⁻⁷ |
|---|---|---|---|---|
| 1 | 5.7·10⁻⁷ | 1·10⁻⁴ | 3.4·10⁻⁷ | ✗ |
| **2** | 4·10⁻¹¹ | 1.3·10⁻⁶ | 1.5·10⁻¹¹ | ✓ cosmic; marginal in flows |
| 3 | 3·10⁻¹⁵ | 1.6·10⁻⁸ | 6·10⁻¹⁶ | ✓ |

Clocks on Earth (local θ ≈ 0) give δ ≈ 0, without drift. **For n ≥ 2 to 3 the switch-off is automatic.** This was the first mechanism of the project to pass quasars and clocks without a hand-tuned function of time.

### The two obstacles

1. **Caustics.** In a virialised halo the mimetic flow crosses itself, φ becomes multivalued and θ → ±∞ at caustics. With δ ∝ θⁿ, m_e would blow up at caustics. The mechanism assumes a completion of the mimetic theory in haloes, which does not exist.
2. **The vacuum energy becomes a kinetic term.** The term F(□φ) = −ΔV(□φ) plays the role of the Chamseddine–Mukhanov–Vikman γ(□φ)² term, with γ_eff ~ ΔV/(M_P² (□φ)²):

| Source of ΔV | γ_eff at recombination | Bound (Lyman-α / stability) |
|---|---|---|
| Higgs vev (4 δ V_EW) | **6·10⁴³** | 2·10⁻⁹ / 2/3 |
| Yukawa (electron zero point) | **6·10¹⁹** | 2·10⁻⁹ / 2/3 |

γ_eff is, up to a factor 3, the ratio ΔV/ρ_crit(z_rec) already found. **The same vacuum energy, instead of just weighing, makes the mimetic dark matter stiff and unstable**, and erases all structure. It would have to be compensated to 10⁻⁴⁴, for V *and* for its □φ derivatives.

## Conclusion

| Tuning | Status after this test |
|---|---|
| Switch-off of Δm_e before z ≈ 1 | **solved in principle** by m_e ∝ (□φ)ⁿ, n ≥ 2, specific to the mimetic theory, caustics aside |
| Vacuum energy | **made worse**: it must be cancelled to 10⁻⁴⁴ (vev) or 10⁻²⁰ (Yukawa), including its □φ dependence, otherwise structure growth is destroyed |

The "curvature / expansion rate" intuition is right for the switch-off: the mimetic □φ is the natural variable. But it hits the same wall as the whole project: **the vacuum energy**. Until a mechanism neutralises it, including its variations, no physically motivated variation of m_e is viable.

## References

- Bagdonaite et al., PRL 114, 071301 (2015), arXiv:1311.3438 (methanol, z = 0.89)
- Chamseddine, Mukhanov, Vikman, JCAP 06 (2014) 017, arXiv:1403.3961 (γ term, eqs. 77 and 82)
- Chameleon, symmetron and Vainshtein screening: standard results of the modified-gravity literature, recalled from memory
