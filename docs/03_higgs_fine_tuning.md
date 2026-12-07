# Removing the two fine-tunings of the Higgs portal

Date: 5 December 2026. Follows `03_higgs_report.md`. Goal: obtain Δm_e/m_e ≈ +0.8 % at recombination, and ≈ 0 afterwards, without tuning.

## Verdict

**None of the four mechanisms removes a fine-tuning.**

| Tuning | Mechanism tested | Result |
|---|---|---|
| (1) Vacuum energy | unimodular / mimetic | ✗ only the **constant** part is degravitated; a variation ΔV(t) still gravitates |
| (1) Vacuum energy | sequestering (Kaloper–Padilla) | ✗ it cancels the **average** over all of space-time, dominated by today, not the value at recombination |
| (2) Switch-off | Damour–Polyakov attractor | ✗ Δm_e drops only by a factor 10 to 100 before z = 0.89, whereas about 3·10⁴ is needed; it also needs a second dynamical boson |
| (2) Switch-off | coupling to the matter density | ✗ **decisive**: the molecular clouds in which m_e is measured at z = 0.89 have the density of the universe at recombination |

The last point is the strongest: any mechanism in which m_e depends on the local density is refuted by the very observations that constrain m_e.

## (1a) Unimodular (and therefore mimetic): what is degravitated

In unimodular gravity only the traceless part of Einstein's equations is imposed:

  R_μν − ¼R g_μν = 8πG (T_μν − ¼T g_μν)

A vacuum-energy term −V(t) g_μν drops out of this equation. But the Bianchi identity, combined with total conservation ∇^μT^{matter}_μν = ∂_ν V (matter exchanges energy with V when the vev varies), gives

  R + 8πG T^{matter} − 32πG V(t) = 4Λ_c  ⇒  G_μν + [Λ_c + 8πG V(t)] g_μν = 8πG T^{matter}_μν

**A constant is absorbed in Λ_c, but any variation of V reappears in full.** This is the same mechanism as in Josset–Perez–Sudarsky (Λ_eff = Λ_c + ∫J). The mimetic field, which also fixes the conformal mode, inherits the same behaviour. ΔV ≈ 3.7·10⁶ GeV⁴ at recombination therefore remains about 2·10⁴⁴ times the density of the universe at that time.

## (1b) Sequestering

In sequestering (Kaloper & Padilla 2014; local version 2016), the global constraint imposes Λ_eff = ¼⟨T⟩, where ⟨…⟩ is the average over **all** of space-time. The effective vacuum energy is then V(t) − ⟨V⟩.
- For early phase transitions (electroweak, QCD) the late residual is small, because the pre-transition era occupies a tiny 4-volume. This is the authors' argument that "phase transitions are automatically small".
- In our case the average is dominated by late times, where ΔV = 0. At recombination the effective energy is ΔV(t_rec) − ⟨V⟩ ≈ ΔV, **not compensated**. Sequestering deals with the average value, not with a transient bump.

(This is my derivation from the structure Λ_eff = ¼⟨T⟩; the abstracts consulted do not detail this case.)

**More favourable but insufficient case**: vary the electron Yukawa directly instead of the vev. The electroweak term (10⁸ GeV⁴) is then avoided. What remains is the change of the electron zero-point energy, ~ m_e⁴ δ/(16π²) ~ 10⁻¹⁷ GeV⁴, still about **10²⁰** times ρ(z_*). This holds for *any* varying-m_e model; the cosmology literature is silent about it.

## (2a) Damour–Polyakov attractor

One needs a scalar χ (in Planck units) coupled to the trace of matter, with A(χ) = e^{κχ²/2}, plus a non-universal coupling to the electron δ ln m_e = ξχ. The Damour–Nordtvedt equation in N = ln a reads:

  (2/3)χ'' + (1 − w)χ' = −(1 − 3w) κ χ,  with (1 − 3w)ρ = ρ_m + 4ρ_Λ (radiation does not source)

Integration from z = 10⁶ to 0 for κ ∈ [0.1, 100], normalising δ(1100) = 0.8 % (`passes/03_higgs_portal/dp_attractor.py`):

| κ | δ(0.89)/δ(1100) | max over z < 1 | δ(0.89) | drift today |
|---|---|---|---|---|
| 0.1 | 0.53 | 0.53 | 4·10⁻³ | 4·10⁻¹⁴ /yr |
| 1 | 8·10⁻³ | 9·10⁻³ | 6.5·10⁻⁵ | 4·10⁻¹⁵ /yr |
| 3 | 7·10⁻³ | 7·10⁻³ | 5.5·10⁻⁵ | 5·10⁻¹⁵ /yr |
| 30 | 3·10⁻³ | 6·10⁻³ | 2.5·10⁻⁵ | 2·10⁻¹⁴ /yr |
| 100 | 0.12 | 0.17 | 9·10⁻⁴ | 2·10⁻¹³ /yr |
| **Bounds** | | | **\|Δμ/μ\| ≲ 3·10⁻⁷** (methanol, 2σ) | **1.1·10⁻¹⁶ /yr** (clocks) |

The maximal damping is ∝ a^{−3/4} in the matter era, a factor (1.89/1101)^{3/4} ≈ 10⁻². **At least a factor 100** is missing for quasars and 40 for clocks. A dynamical scalar is also required, whereas the mimetic boson (φ = t) has no dynamics of its own: one leaves the "single boson" framework.

## (2b) Coupling to the matter density (trace)

The most natural idea: m_e depends on the ambient density (δ ∝ ρ^n), large at recombination and zero today. Orders of magnitude:

| Medium | Density (g/cm³) |
|---|---|
| Universe at z = 1100 (total matter) | 3.6·10⁻²¹ |
| **Molecular cloud, n(H₂) = 10²–10⁴ cm⁻³** (where methanol is measured at z = 0.89) | **3·10⁻²² – 3·10⁻²⁰** |
| Intergalactic medium today | ~ 10⁻³⁰ |
| Earth (atomic clocks) | 5.5, i.e. 1.5·10²¹ × ρ(z = 1100) |

- If δ grows with density, it is maximal on Earth: m_e would change absurdly in laboratories.
- If δ decreases with density (chameleon), it is larger today than at recombination: the opposite of what is wanted.
- A "band-pass" centred on ρ ~ 10⁻²¹ g/cm³ would hit precisely the molecular clouds of the absorber galaxy of PKS 1830−211. It would give δ ≈ 0.8 % there, while the measurement imposes Δμ/μ = (−1.0 ± 1.3)·10⁻⁷ (Bagdonaite et al. 2015). **Excluded by a factor 3·10⁴.**

**No function of the local density works.** A dependence on *cosmic time* is needed, which is exactly what the mimetic field provides (φ = t), but it requires a hand-tuned function g(t).

## Conclusion

| Ingredient | Status |
|---|---|
| Δm_e/m_e ≈ +0.8 % → H₀ ≈ 69.4 (3.4σ) | possible with the mimetic portal |
| Vacuum energy of the variation | **unsolved** (10⁴⁴ via the vev, 10²⁰ via the Yukawa); neither unimodular gravity nor sequestering acts on a transient variation |
| Automatic switch-off before z ≈ 1 | **unsolved**; the attractor is too slow (factor ≥ 100), the density coupling is refuted by molecular clouds |

The Higgs portal of the mimetic boson remains a consistent **parametrisation** of a varying m_e, not an explanation. The two fine-tunings are those of the whole "varying m_e" class; they do not come from a defect of this particular boson. (The switch-off was later solved by the saturation law, `05_me_saturation.md`.)

## Verified references

- Bagdonaite et al., "Robust constraint on a drifting proton-to-electron mass ratio at z = 0.89 from methanol", PRL 114, 071301 (2015), arXiv:1311.3438: Δμ/μ = (−1.0 ± 0.8_stat ± 1.0_sys)·10⁻⁷
- Kaloper & Padilla, "Sequestering the standard model vacuum energy", PRL 112, 091304 (2014); "Vacuum energy sequestering: the framework and its cosmological consequences", arXiv:1406.0711
- Godun et al., PRL 113, 210801 (2014) (clocks: μ̇/μ = 0.2(1.1)·10⁻¹⁶ /yr)
- Josset, Perez, Sudarsky, PRL 118, 021102 (2017), arXiv:1604.04183
- Damour & Polyakov, Nucl. Phys. B 423, 532 (1994); Damour & Nordtvedt, PRL 70, 2217 (1993) (from memory, not re-checked)
