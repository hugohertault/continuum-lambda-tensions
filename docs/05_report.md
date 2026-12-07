# H₀ and S₈ tensions: which mechanisms remain possible for the closed dark clock?

Date: 6 December 2026. Follows the three papers (*The dark clock*, *The conformal mode as the trace sector*, *Closing the dark clock*) and the reports `01_mimetic_H0_S8.md`, `02_negative_well.md`, `03_higgs_fphi_R.md`, `04_symmetron.md`.

Scripts (in `passes/05_mechanisms_mcmc/`): `q_law.py`, `q_crit.py` (second law and H₀ solutions), `fphi_w.py` (varying G, approximate likelihood), `classlike2.py` + `fits_me.py` / `fits_x.py` / `prof_G.py` (full CLASS: m_e, curvature, varying G). `class/class_varG.patch` adds G(z) to CLASS (environment variables VARG_DELTA, VARG_ZT, VARG_W). Results: `.json` / `.jsonl` files with the same name.

## Verdict

1. **The second law of paper 3 is a simple geometric law.** With I = Rℓ²/30 and ℓ = 1/H, **I = (1 − q)/5**, where q is the deceleration parameter. dI/dt ≥ 0 means: **q never goes back up**. This applies to H(t) itself, whatever the content (matter, varying G, etc.).
2. **This law forbids the "early dark energy" family.** Any component that appears and then disappears faster than radiation makes q go back up. Threshold found: f_EDE ≤ 0.04–0.05 (axion-like EDE n = 3) and ≤ 0.025 (kinetic phase w → 1, AdS-EDE-like). EDE needs f ≈ 0.09 ± 0.03 for H₀ ≈ 71. **Falsifiable prediction: if an EDE with f ≳ 0.06 is confirmed, the closure is refuted.** The mimetic well is forbidden above Δω ≈ 0.012–0.017, which (independently) agrees with its rejection by CLASS.
3. **The law lets through the two natural couplings of the clock φ**: the electron mass (Higgs portal) and varying G (F(φ)R) if G returns slowly to its value (width ≥ 0.5 in ln a). **But in full CLASS, only one of the two works.**
   - **m_e: H₀ = 69.3 alone, 70.6 with SH0ES, tension reduced from 4.3σ to 2.7σ.** It is the only efficient lever of the framework.
   - **Varying G: rejected by the full CMB.** The fit returns G to +0.2 % (H₀ = 68.5); tension 4.0σ. The H₀ = 69.6 of `03_higgs_fphi_R.md` was, as for the well, an artefact of the approximate likelihood.
   - G + m_e together: the fit sets G back to zero. Curvature adds nothing either.
4. **The H₀–S₈ lock is confirmed by paper 2.** The entanglement equilibrium exists only at the horizon scale (ℓ_eq² = (2 + 2/D) L_dS²). I and V therefore have **no sub-horizon fluctuation**, and the "δV ≠ 0" door that would have unlocked the well is closed by the framework itself.
5. **S₈: no internal mechanism, and it is no longer really needed.** The clock cannot exchange momentum with the dust (the force ∂V is parallel to u), hence no "dark scattering". Growth stays that of w0wa within 1–2 %, with the −3 % signature in massive clusters. The 2026 data have nearly resolved the S₈ tension (KiDS-Legacy 0.815; DES Y6 at 2.6σ).
6. **Honest reading: the framework predicts H₀ ≈ 69–70, not 73.** The only mechanism that survives both the second law and the full CMB is the electron mass, with its two fine-tunings. A single-boson closure does not solve the Hubble tension. It takes sides: either part of the SH0ES gap is systematic (CCHP TRGB gives 70.4 ± 1.8, sound-horizon-free measurements about 69.4), or the closure is wrong. This is testable within two to three years.

## 1. The second law as a law on q(t)

Paper 2: I = Rℓ²/(2(D² − 1)) = Rℓ²/30 in D = 4. On the Hubble diamond, ℓ = 1/H and, in flat FLRW, R = 6(Ḣ + 2H²). Hence

  I = (2 + Ḣ/H²)/5 = (1 − q)/5,  q = −1 − Ḣ/H² = (1 + 3w_tot)/2.

We recover I = (1 − 3w_tot)/10 of paper 3, but in a form that no longer depends on how ρ and p are counted: **dI/dt ≥ 0 ⇔ dq/dt ≤ 0**. In ΛCDM, q goes down from 1 (radiation) to 1/2 (matter) and then towards −1: the law is satisfied (dq/d ln a ≤ −0.004 everywhere, `q_law.json`).

*Caveat*: with varying G, the geometric form I = Rℓ²/30 and the "matter" form 8πG(−T)ℓ²/30 differ by □F terms. I use the geometric form, which is the one stated in paper 2.

## 2. What the law forbids: early dark energy in all its forms

For EDE to reduce r_s, energy must be added before recombination and then disappear faster than radiation (w > 1/3). During the decay, H decreases faster and q rises. The rise is compensated by the natural fall of q at matter–radiation equality as long as the effect is small. Thresholds (`q_crit.py`):

| Family | z_c = 1500 | 3500 | 8000 | What the data require |
|---|---|---|---|---|
| Axion-like EDE n = 3 (w → 1/2) | f ≤ 0.040 | f ≤ 0.050 | f ≤ 0.046 | f = 0.09 ± 0.03, H₀ = 71.0 ± 1.1 (arXiv:2505.08051) |
| Kinetic phase w → 1 (AdS-EDE-like, without the well) | f ≤ 0.024 | f ≤ 0.028 | f ≤ 0.024 | AdS-EDE: H₀ ≈ 72.8 (arXiv:2509.11902), f ~ 0.1 |
| Mimetic well (s = 0.3) | — | Δω ≤ 0.012 (z_c = 2000) | Δω ≤ 0.017 (z_c = 5000) | already rejected by CLASS from Δω = 0.005 |

The H₀ gain of EDE is roughly proportional to f. With f ≤ 0.05, at best half of the gain is kept, i.e. H₀ ≈ 69.5. **The second law and EDE are therefore incompatible at about 1.5–2σ with current data.** This is a sharp prediction: the CMB surveys of 2027–2028 (full SPT-3G, Simons Observatory) will measure f to ±0.01–0.02.

Other families are allowed: dark radiation ΔN_eff (q stays monotone), a variation of m_e or α (H unchanged), massive neutrinos.

## 3. Varying G (F(φ)R): allowed by the law, rejected by the full CMB

**Second law.** The best fit of `03_higgs_fphi_R.md` switches off the G excess at z_t = 400 with a width 0.25 in ln a. This fast switch-off makes q rise (dq/d ln a = +0.003): it slightly violates the law. A width ≥ 0.5 is enough to respect it, for δ up to 0.05 (`q_law.json`). With the approximate likelihood of `03_higgs_fphi_R.md`, this change costs nothing (`fphi_w.py`):

| Width of the switch-off | H₀ without SH0ES | G_rec/G₀ | χ² | H₀ with SH0ES |
|---|---|---|---|---|
| 0.25 (violates the law) | 69.55 | 1.018 | 1418.72 | 70.55 |
| 0.5 (allowed) | 69.54 | 1.018 | 1418.75 | 70.55 |
| 1.0 (allowed) | 69.51 | 1.018 | 1418.83 | 70.51 |

**Full CLASS.** I added G(z) to CLASS (`class_varG.patch`): all background densities and their sources in the perturbed Einstein equations are multiplied by G(z)/G₀ = 1/(1 − δS), massive neutrinos included, with the Ġ term in H′. Validation: at equal parameters, δ = 0.018 gives r_d = 145.79 Mpc, against 145.80 in the approximate calculation. Profile B, z_t = 400, width 0.5 (allowed by the law):

| Model | δ (G_rec/G₀ − 1) | H₀ | χ² | Δχ² vs ΛCDM | S₈ |
|---|---|---|---|---|---|
| ΛCDM | 0 | 68.30 | 2009.6 | 0 | 0.812 |
| free G | +0.2 % | 68.52 | 2009.1 | −0.5 (noise) | 0.813 |
| imposed G | +1 % | 69.24 | 2014.9 | +5.3 | 0.820 |
| imposed G | +2 % | 70.26 | 2039.8 | +30.2 | 0.829 |
| free G + SH0ES | +0.6 % | 69.18 | 2025.0 | — | 0.810 |
| G + m_e | G → 0, m_e = 1.012 | 69.83 | 2007.3 | −2.3 | 0.825 |
| G + m_e + SH0ES | G → 0, m_e = 1.016 | 70.53 | 2014.2 | — | 0.824 |

**The full CMB rejects the G excess the approximate calculation asked for.** The cost comes almost entirely from the CMB (+6.7 on plik-lite for δ = 1 %). The approximate likelihood kept only θ*, the ratio θ_D/θ_s, ω_b and ω_c; the full spectrum also sees the relative peak heights and the effect of G on diffusion damping, which this summary did not capture. Same lesson as for the well: compressed likelihoods overestimate early solutions.

*Limitations*: the patch treats G(t) as uniform. It neglects the δF terms (the perturbation of F(φ) along δφ) and the small energy transfer to the mimetic dust (Δω_c ≈ 1 %, `03_higgs_fphi_R.md`). These effects are of order δ × (small correction) and cannot compensate Δχ² of +5 at δ = 1 %.

## 4. Electron mass (Higgs portal) and curvature, in full CLASS

Full likelihood (`classlike2.py`): CLASS v3, Planck 2018 plik-lite TTTEEE + 2 low-ℓ TT bins + τ prior, DESI DR2 BAO, Pantheon+ (M marginalised), SH0ES 73.04 ± 1.04 optional. m_e varies with the native CLASS module (`varying_fundamental_constants = instantaneous`, return to the present value at z = 50). Nelder–Mead fit of the 6 ΛCDM parameters + extensions (precision ≈ ±0.3 on χ²). Tension: Q_DMAP = √(χ²_with SH0ES − χ²_without).

| Model | H₀ without SH0ES | m_e/m_e0 | Ω_k | χ² | S₈ | H₀ with SH0ES | χ² (with) | Tension |
|---|---|---|---|---|---|---|---|---|
| ΛCDM | 68.30 | 1 | 0 | 2009.6 | 0.812 | 68.70 | 2028.5 | 4.3σ |
| m_e | 69.26 | 1.0079 | 0 | 2006.5 | 0.820 | 70.60 (m_e = 1.0176) | 2013.9 | **2.7σ** |
| m_e + Ω_k | 69.07 | 1.0051 | +0.0012 | 2005.8 | 0.824 | 70.61 (m_e = 1.0184, Ω_k = −0.0008) | 2013.4 | 2.8σ |

- **The electron mass is the only lever that really reduces the tension in our framework**: from 4.3σ to 2.7σ, with an electron 0.8 % heavier at recombination (1.8 % if SH0ES is imposed). Consistent with the literature (arXiv:2508.09025; arXiv:2508.19081 obtains 69.6–70.5 with Ω_k and A_lens).
- **Curvature brings nothing** with plik-lite + DESI DR2: Ω_k stays compatible with 0 and H₀ does not move.
- **S₈ rises slightly** (0.812 → 0.820–0.830): the "H₀ and S₈ rise together" rule seen before, here moderate. With SH0ES, S₈ = 0.83 is about 2σ from DES Y6 (0.789 ± 0.012) and compatible with KiDS-Legacy (0.815).
- The two fine-tunings of the Higgs portal (`03_higgs_report.md`): cancellation of the Higgs vacuum energy to 10⁻⁴⁴, and switch-off before z ≈ 50. The second law does not constrain m_e, since H(t) is not modified.

## 5. Why the clock can do nothing for S₈

- **No momentum exchange.** V = V(φ) and u_μ ∝ ∂_μφ, so ∂_μV = V′∂_μφ is parallel to u: the potential only adds or removes energy from the dust in its own rest frame. A "dark scattering" (Simpson 2010; Pourtsidou & Tram 2016), which slows late growth without touching the background, requires a second rest frame (a vector), absent from the framework.
- **No sub-horizon fluctuation of V** (verdict 4). The energy exchange touches the background, not δ, and the "H₀ and S₈ rise together" rule holds.
- **No useful pressure.** The γ(□φ)² term cuts small scales, excluded by Lyman-α (`01_mimetic_H0_S8.md`).
- **What remains**: growth is that of w0wa (1–2 %), and the number of massive clusters is about 3 % lower at fixed H(z), in the right direction for cluster counts. Massive neutrinos remain the standard lever, allowed by the law.

## 6. Fluctuations of I: a direction that closes

The idea of a local I(t, x) unlocking the well does not hold in the framework of paper 2: the equilibrium exists only for ℓ ≈ L_dS. Below the horizon, I is a single number. Above the horizon, a fluctuation of I acts as a separate universe with a different V, which is absorbed in the mean parameters and creates no difference between the local H₀ (z < 0.15) and the one inferred from the CMB. A proper dynamics of I(t) adds nothing either: giving I(t) is giving V(t) (paper 3).

## 7. Balance of the directions and proposed next steps

| Mechanism | Second law | Full CMB (CLASS) | H₀ (without / with SH0ES) | Tension | S₈ |
|---|---|---|---|---|---|
| Free late potential V(t) | allowed | compressed priors | 67.8 / 69.2 | 3.7σ | = w0wa |
| Well V < 0 (mimetic EDE) | forbidden above Δω ≈ 0.015 | ✗ (Δχ² = +7 from Δω = 0.005) | 68.5 / 68.9 | ≈ 4σ | explodes |
| Axion-like EDE (second field) | forbidden above f ≈ 0.05 | (literature: 71.0) | — | — | — |
| Varying G, F(φ)R | allowed if slow switch-off | ✗ (Δχ² = +5 for +1 %) | 68.5 / 69.2 | 4.0σ | 0.81 |
| **m_e (Higgs portal)** | **allowed** | **✓ (Δχ² ≈ −3)** | **69.3 / 70.6** | **2.7σ** | 0.82–0.83 |
| m_e + curvature | allowed | ✓ | 69.1 / 70.6 | 2.8σ | 0.82 |

Next steps, by order of interest:
1. **Make the m_e portal natural** (done since: see `05_me_saturation.md`, m_e coupled to the saturation I, automatic switch-off at z = 11.3, H₀ = 69.1 with the BBN constraint).
2. **Write down the prediction f_EDE ≤ 0.05.** The sharpest result of this study, falsifiable by SPT-3G and Simons Observatory.
3. **Accept H₀ ≈ 69–70** and confront it with measurements independent of SH0ES (JWST TRGB/JAGB, time-delay lenses, gravitational-wave sirens).

## Verified references

- EDE with ACT DR6 + DESI DR2: arXiv:2505.08051 (f = 0.09 ± 0.03; H₀ = 71.0 ± 1.1)
- AdS-EDE: Peng, Jiang, Wang, Piao, arXiv:2509.11902
- Varying m_e, ACT DR6 + DESI DR2: arXiv:2508.09025
- m_e + Ω_k + A_lens, DESI DR2: arXiv:2508.19081 (H₀ = 69.6–70.5; tension 2.4–3.3σ)
- Dynamical dark energy + m_e: arXiv:2510.21931
- H₀ Olympics II (2026 ranking): arXiv:2607.13283
- H₀ measurements: see `02_negative_well.md` §1

> Update (Dec. 2026): the literature review and the test of dust created by V after recombination are in `05_property_review.md`. That direction is allowed by the second law but rejected by the data (anti-H₀); m_e(I) remains the best direction.
