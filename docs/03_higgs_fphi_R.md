# Direct F(φ)R coupling of the mimetic boson and the Hubble tension

Date: 6 December 2026. Scripts: `passes/03_higgs_portal/fphi_r.py` (fits), `fphi_r_profile.py` (likelihood profile in H₀). Results: `fphi_r.json`, `fphi_r_profile.json`.

## Verdict

**F(φ)R reduces the tension but does not solve it.** With Planck (approximate) + DESI DR2 + Pantheon+ we get **H₀ = 69.6 ± 0.8 km/s/Mpc**, against 68.2 ± 0.4 in ΛCDM. The tension with SH0ES goes from **4.4σ to 2.6σ**. This requires G to be **stronger by 1.8 % at recombination** (2.9 % if SH0ES is imposed).

- What blocks is **not** BBN. With a profile in which G varies only after nucleosynthesis, BBN no longer constrains anything. The real obstacle is the **CMB damping tail**: r_s ∝ G^-1/2 but the Silk scale r_D ∝ G^-1/4, so their ratio reveals any anomalous G. On top of that the peak heights fix ω_c.
- Forcing G stronger by +8 % (H₀ ≈ 75) costs Δχ² ≈ +83. Excluded.

**Update**: the full CLASS test (`05_report.md` §3) rejects this result: the fit returns G to +0.2 % (H₀ = 68.5), and +1 % costs Δχ² = +5.3. The approximate CMB likelihood used here overestimated the solution.

## 1. Model

Jordan-frame action, with 8πG₀ = 1:

  S = ∫√-g [ F(φ) R/2 + λ (g^{μν}∂φ∂φ + 1) − V(φ) ] + S_matter

The mimetic constraint imposes φ = t. F(φ) is therefore a **free function of cosmic time**, and G_eff(t) = G₀/F(t).

Background equations, derived by hand and checked by 00/ii consistency:
- 00: 3FH² + 3HḞ = ρ_b + ρ_r + ε + V
- φ equation (divergence of λ): **d(εa³)/dt = a³ (−V̇ + Ḟ R/2)**, with R = 6(Ḣ + 2H²)

Consequence specific to the mimetic theory: when F varies, the curvature **pours energy into, or removes it from, the mimetic dark matter**.
- In the radiation era R ≈ 0 and nothing is exchanged, up to the □F term.
- In the matter era, bringing G back to its present value adds about Δω_c ≈ δ ω_m/2.

At the best fit, ω_c is 0.1214 initially, 0.1197 at recombination and 0.1209 today. Late dark matter is therefore about 1 % more abundant than what the CMB sees. This is a testable signature, but too small to be useful today.

Profiles tested, with F = 1 − δ S(a) and G_early/G₀ = 1/(1−δ):
- **A "plateau"**: G is strong from the start, BBN included. BBN prior: G_BBN/G₀ = 0.98 ± 0.03 (Alvey et al. 1910.10730).
- **B "bump"**: G switches on only after BBN (z ≈ 10⁵, slow transition) and switches off at z_t.

For both profiles z_t ∈ {150, 400, 800}, always after recombination. G is frozen today, so Ġ/G (LLR) ≈ 0 and F′(φ₀) = 0.

## 2. Likelihood

Planck distance priors assume a standard G and are therefore unusable here. We replace them by an **approximate CMB**:
- θ* (100θ* = 1.04110 ± 0.00031), relative to the Planck ΛCDM computed with the same code;
- the ratio θ_D/θ_s, which measures the Silk tail. It is calibrated so that a uniform G of +2.2 % counts as 1σ, which reproduces the Planck TTTEEE-only result of Lamine et al. (2407.15553): G_CMB/G_lab = 1.014 ± 0.022;
- the priors ω_b = 0.02237 ± 0.00015 and ω_c(z = 1090) = 0.1200 ± 0.0012.

Plus DESI DR2 BAO, Pantheon+ (z > 0.01) and, optionally, SH0ES (73.04 ± 1.04).

## 3. Results

| Model | H₀ without SH0ES | G_rec/G₀ | χ² | H₀ with SH0ES | G_rec/G₀ | SH0ES tension (Q_DMAP) |
|---|---|---|---|---|---|---|
| ΛCDM | 68.22 | 1 | 1423.5 | 68.50 | 1 | 4.5σ |
| A, z_t = 400 | 69.36 | 1.016 | 1419.8 | 70.37 | 1.027 | 3.0σ |
| **B, z_t = 400** | **69.55** | **1.018** | **1418.7** | **70.55** | **1.029** | **2.8σ** |
| B, z_t = 800 | 69.48 | 1.017 | 1418.7 | 70.43 | 1.027 | 2.9σ |

The value of z_t between 150 and 800 changes the results very little (≤ 0.1 km/s/Mpc).

Likelihood profile in H₀ (profile B, without SH0ES): Δχ² = 1 gives **H₀ = 69.6 ± 0.8**. At H₀ = 73, Δχ² ≈ 26, i.e. about 5σ with these data alone.

Cost of an imposed δ (B, z_t = 400, without SH0ES):

| G_rec/G₀ | H₀ | Δχ² vs ΛCDM |
|---|---|---|
| 1.042 | 71.4 | +4.4 |
| 1.087 | 75.2 | +83 |

Without SH0ES the data slightly prefer δ > 0 (Δχ² = −4.8). This comes mostly from the mild disagreement between DESI and the CMB on Ω_m, as in Lamine et al. (CMB + DESI: G = 1.020 ± 0.022, H₀ = 69.1 ± 1.0).

## 4. Comparison with the literature

- **Early Modified Gravity** (ξσ²R with a λσ⁴ potential, Poulin et al. arXiv:2308.12345): H₀ = 68.9 with Planck + ACT + SPT + BAO + Pantheon+, and 71.6 ± 0.7 with SH0ES. The tension goes from 6.4σ to about 3.3σ. Same family as our model, same order of magnitude.
- **A different constant G at the CMB** (Lamine et al. 2407.15553): H₀ = 69.1 ± 1.0 (CMB + DESI DR1).
- **Axion-like early dark energy**, for comparison: H₀ = 71.0 ± 1.1 (arXiv:2505.08051).

Our result (69.6 ± 0.8) is consistent with these works.

## 5. What the mimetic framework brings, or not

- **+** No (□φ)² term: the dark matter stays cold (c_s = 0). The c_s² conflict of `03_higgs_weyl_G.md` disappears.
- **+** G is frozen today (F′ = 0), so LLR and Cassini are satisfied at first order: the coupling to δφ is proportional to F′(φ₀) = 0.
- **−** F(φ) is an **arbitrary** function of time. Placing the variation just around recombination is a choice made by hand, which nothing in the framework predicts. It is a coincidence of the same type as for early dark energy.
- **−** Even with this complete freedom, H₀ is capped at 69.5–70.5. The reason is the robustness of the CMB: an anomalous G shows up in the damping-to-sound-horizon ratio.

## Limitations

- The CMB is **approximate**: no Boltzmann code, a schematic ionisation history, and z* from a fitting formula with ω_m·G. The numbers are indicative to about ±0.5 km/s/Mpc. (Superseded by the full CLASS test of `05_report.md` §3.)
- Perturbations are not treated: ISW and effect of F on the Poisson equation during the transition.
- ACT DR6 and SPT are not included. They tighten the damping tail, so they would rather harden the constraint.
