# An electron mass fixed by the entanglement saturation I

Date: 6 December 2026. Follows `05_report.md`, which concluded that the electron mass is the only H₀ lever that survives the second law and the full CMB, and `03_higgs_fine_tuning.md`, which showed that its two fine-tunings resist the known mechanisms.

Code: `class/class_varG.patch` (also contains the change to `background_varconst_of_z`, environment variable VARME_N), `fits_x.py`, `fits_bbn.py`. Results: `fits_meP*.jsonl`.

## Verdict

1. **The switch-off fine-tuning disappears.** If m_e depends on the departure of the saturation I from its "matter" value (I_m = 0.1), on the radiation side only, then m_e returns to its present value exactly when w_tot = 0, i.e. when ρ_radiation = 3ρ_Λ: at **z = 11.3**, with no parameter. The quasar (z = 0.89) and atomic-clock constraints are satisfied identically.
2. **I must stay global, as paper 2 says.** I is the saturation of the Hubble diamond: a single number at each cosmic time, without sub-horizon fluctuation. With this reading, m_e(t) is uniform and strictly constant since z = 11.3: no local effect, no fifth force. *Correction of the first version*: the local rewriting 10 I = 3R/(□φ)² gives X = Ω_k − 3Ω_Λ locally. It would relight the effect in underdense regions at z ≳ 2, where the local curvature exceeds 3Ω_Λ, which the Lyman-α forest very probably excludes (§3).
3. **In full CLASS it gives the same H₀ as the instantaneous jump**: 69.25 (70.6 with SH0ES), tension 2.8σ.
4. **BBN chooses the exponent.** The electron is 2 times (n = 1/2) or 4 times (n = 1) more shifted at nucleosynthesis than at recombination. With the BBN constraint, n = 1 is excluded (H₀ falls back to 68.7); **n = 1/2 survives with H₀ = 69.1 and a tension of 3.4σ**, against 4.3σ in ΛCDM.
5. **ACT DR6 (P-ACT) confirms everything to within 0.2**: m_e(I) + BBN gives H₀ = 69.0 and 3.4σ; the full model 67.8 and 4.1σ (§5 ter).
6. **With the DESI signal (full model), the gain melts**: H₀ = 68.0 (69.6 with SH0ES), tension 4.0σ. Evolving dark energy and the electron mass pull H₀ in opposite directions (§5 bis).
7. **What remains**: the electron zero-point energy (about 10²⁰ times too large, as for any varying m_e), and an ansatz that is motivated but not yet derived. The testable prediction is Y_P slightly above standard, with δ_BBN ≈ 2 δ_rec.

## 1. The idea: m_e follows the saturation of the Hubble diamond

The m_e portal needs a function of time that is about +1 % at recombination and vanishes before z ≈ 1 (quasars: |Δμ/μ| ≲ 3·10⁻⁷ at z = 0.89; clocks: |μ̇/μ| ≲ 10⁻¹⁶ per year). Earlier attempts looked for it in the local density, refuted by molecular clouds, or in a dynamical attractor, too slow by a factor 100.

The framework of papers 2 and 3 provides a ready-made global clock: the saturation I = (1 − q)/5 = (1 − 3w_tot)/10. Its history is fixed by the content of the universe:

- radiation: I = 0;
- dust: I = 0.1 ("matter" value, I_m);
- de Sitter: I = 0.4.

**Ansatz**: the electron mass depends on the departure from the matter value, and only on the "radiation" side:

  m_e/m_e0 = 1 + δ_* [X/X_*]^n,  X = max(0, 1 − I/I_m) = max(0, 3 w_tot),

where X_* = X(z = 1090) = 0.243 and δ_* is the shift at recombination, the only free parameter.

"Phase transition" reading: I/I_m plays the role of a reduced temperature. For I < I_m (universe still partly conformal, w_tot > 0), an order parameter ψ ∝ (1 − I/I_m)^{1/2} is non-zero (mean field). For I ≥ I_m it vanishes exactly.
- A **linear** Yukawa coupling ψ ē e gives n = 1/2.
- A **quadratic** coupling ψ² ē e (or ψ²|H|², Higgs-portal type) gives n = 1.

## 2. The switch-off is automatic, and its time is predicted

X vanishes when w_tot = 0, i.e. when ρ_radiation = 3ρ_Λ. With Planck parameters this happens at **z = 11.3**, without any tuning: it is the only time at which the radiation pressure balances that of the vacuum. The second law guarantees that I never goes back below I_m afterwards, so m_e stays exactly at its present value forever.

| z | 10⁹ (BBN) | 3400 | 1500 | **1090** | 300 | 50 | 20 | 11.3 | 0.89 (quasars) | 0 (clocks) |
|---|---|---|---|---|---|---|---|---|---|---|
| X | 1 | 0.50 | 0.31 | 0.243 | 0.081 | 0.015 | 0.005 | 0 | 0 | 0 |
| δ/δ_*, n = 1/2 | 2.03 | 1.44 | 1.12 | 1 | 0.58 | 0.25 | 0.15 | 0 | **exactly 0** | **exactly 0** |
| δ/δ_*, n = 1 | 4.12 | 2.06 | 1.26 | 1 | 0.33 | 0.06 | 0.02 | 0 | 0 | 0 |

The second fine-tuning of `03_higgs_fine_tuning.md` disappears: quasar and clock constraints are satisfied identically, not by a damping factor.

## 3. Global, not local: why the local form does not work

**Global form (kept).** In the mimetic theory φ = t, and y_e(φ) is a function of cosmic time. The saturation principle chooses this function: y_e(t) = 1 + δ_* [X(t)/X_*]^{1/2}, where X(t) is read on the mean expansion. Consequences:
- m_e is uniform on each slice φ = const, up to |Φ|/c² (10⁻⁵), and y_e′ = 0 exactly since z = 11.3. Hence no fifth force, no violation of the equivalence principle, no clock drift, no effect in molecular clouds: not "small", zero.
- The electronic energy lost or gained when m_e changes is exchanged with the mimetic potential (same mechanism as V(t)); it is δ × ρ_e ~ 10⁻⁵ δ ρ_b, negligible.
- At z = 11.3, dy_e/dt diverges as (t_c − t)^{-1/2} for n = 1/2. This has no observable consequence (m_e only rejoins its value during the dark ages), but a smoothed version (width ≪ 1 in ln a) would be cleaner.
- It is a **non-local** law in the field-theory sense, like sequestering or unimodular gravity. This is consistent with paper 2, where the equilibrium exists only at the horizon scale, but it must be assumed.

**Local form (rejected).** With □φ = θ (expansion of the clock congruence), one can write 10 I = 3R/(□φ)². For a region of dust + Λ with local curvature k, this gives X_local = Ω_k,loc − 3Ω_Λ,loc. Today even a deep void (δ = −0.8) has Ω_k,loc ≈ 0.46 < 3Ω_Λ,loc ≈ 1.4, so X = 0. But at z ≈ 3, Ω_Λ ≈ 0.03, and a moderate underdensity (Ω_k,loc ≳ 0.1) is enough to relight X ≈ 0.1–0.3, i.e. δm_e ≈ 0.5–0.9 δ_*. The Lyman-α line (∝ m_e) would be shifted there by about 0.5 %, a fake motion of about 1500 km/s correlated with density, far beyond what the Lyman-α forest power spectrum and BAO tolerate (estimate, not computed in detail). The local form is also singular at halo caustics, where □φ diverges.

## 4. Full CLASS fits

Same likelihood as `05_report.md` §4 (plik-lite + DESI DR2 + Pantheon+, SH0ES optional). The m_e(z) profile replaces the instantaneous jump (`VARME_N`, transition at z = 0; X switches the effect off).

| Model | δ_* without SH0ES | H₀ | χ² | δ_* with SH0ES | H₀ | χ² | Tension | S₈ |
|---|---|---|---|---|---|---|---|---|
| ΛCDM | 0 | 68.30 | 2009.6 | 0 | 68.70 | 2028.5 | 4.3σ | 0.81 |
| m_e, instantaneous jump at z = 50 | 0.79 % | 69.26 | 2006.5 | 1.76 % | 70.60 | 2013.9 | 2.7σ | 0.82–0.83 |
| **m_e ∝ X^{1/2}** | **0.78 %** | **69.25** | **2006.5** | **1.80 %** | **70.64** | **2014.4** | **2.8σ** | 0.82–0.83 |
| m_e ∝ X | 0.72 % | 69.16 | 2006.7 | 1.50 % | 70.38 | 2015.2 | 2.9σ | 0.82 |

The profile costs nothing in the CMB: at equal δ_* it is indistinguishable from the instantaneous jump. The gain on H₀ is therefore the known gain of a varying electron mass (H₀ ≈ 69.3; 70.6 with SH0ES), but it is now obtained without a hand-tuned function of time.

## 5. Nucleosynthesis, the decisive test of the exponent

At BBN X = 1, so δ_BBN = δ_*/X_*^n: **2.03 δ_*** for n = 1/2 and **4.12 δ_*** for n = 1. BBN constraint on m_e (arXiv:2602.05720, PRIMAT network): m_e/m_e0 = 0.998 ± 0.014, i.e. δ_BBN ≤ +2.2 % at 2σ. Helium-4 dominates this constraint, since Y_P rises with m_e.

CLASS fits with this BBN prior added to χ² (`fits_bbn.py`, χ²_BBN = ((δ_BBN + 0.002)/0.014)²):

| Model + BBN | δ_* | δ_BBN | H₀ | χ² (of which BBN) | SH0ES tension | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 0 | 0 | 68.30 | 2009.6 | 4.3σ | 0.81 |
| **n = 1/2** | 0.68 % | 1.4 % | **69.14** | 2008.0 (1.3) | **3.4σ** | 0.82 |
| n = 1/2 + SH0ES | 1.05 % | 2.1 % | 69.82 | 2019.7 (2.8) | — | 0.82 |
| n = 1 | 0.27 % | 1.1 % | 68.69 | 2008.9 (0.9) | — | 0.81 |

- **n = 1 (quadratic coupling, Higgs-portal type) is killed by BBN**: the electron would be 4 times more shifted at nucleosynthesis, and the gain on H₀ disappears (68.7).
- **n = 1/2 (linear Yukawa coupling to the order parameter) survives**: H₀ = 69.1, tension 3.4σ, with an electron heavier by 0.7 % at recombination and 1.4 % at nucleosynthesis.
- **Prediction**: δ_BBN ≈ 2 δ_rec, a ratio fixed by the exponent alone. Y_P must be slightly higher than the standard prediction: with δ_BBN ≈ 1.4 %, the difference is about 1σ on current helium measurements. CMB measurements of Y_P (Simons Observatory, CMB-S4) and new spectroscopic abundances will test it.

*Limitation*: CLASS computes Y_P with the standard m_e. The shift of Y_P induced by δ_BBN slightly changes the CMB damping tail; this effect is not included, and it would add a slight extra cost.

## 5 bis. Full model: clock (DESI signal) + m_e(I) + BBN

The full framework has two ingredients: the free late potential of the clock, represented by w0wa (same background and same growth within 1–2 %), and m_e(I) with n = 1/2 and the BBN prior. CLASS fit of the 9 parameters (`fits_bbn.py`).

| Model | H₀ without SH0ES | χ² | H₀ with SH0ES | χ² (with) | Tension | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 68.30 | 2009.6 | 68.70 | 2028.5 | 4.3σ | 0.81 |
| w0wa (clock alone) | 67.66 | 2001.0 | 68.99 | 2021.3 | 4.5σ | 0.83 |
| m_e(I) + BBN | 69.14 | 2008.0 | 69.82 | 2019.7 | 3.4σ | 0.82 |
| **w0wa + m_e(I) + BBN** | **68.04** | 2001.1 | **69.59** | 2017.3 | **4.0σ** | 0.83 |

Full without SH0ES: w0 = −0.87, wa = −0.43, m_e heavier by 0.52 % at recombination. w0wa with SH0ES: w0 = −0.92, wa = −0.46; full with SH0ES: w0 = −0.93, wa = −0.34, m_e heavier by 0.85 % at recombination (1.7 % at BBN).

- **The DESI signal and the electron mass pull H₀ in opposite directions.** Evolving dark energy lowers H₀ by about 0.6; the electron mass raises it by about 0.4 without SH0ES. Without SH0ES, adding m_e(I) barely improves the fit (χ² 2001.1 against 2001.0, within noise). The literature finds the same (arXiv:2510.21931).
- **Full framework: H₀ = 68.0 (69.6 with SH0ES), tension 4.0σ.** Better than w0wa alone (4.5σ) and slightly better than ΛCDM (4.3σ), but far from the 3.4σ of m_e(I) with a constant Λ. **The DESI signal and the Hubble tension are not resolved together in this framework**: one would have to choose between evolving dark energy and a higher H₀.
- The full model improves the global fit relative to ΛCDM (Δχ² = −8.5 for 3 more parameters), almost entirely thanks to the DESI signal.
- **The second law is respected** by the w0wa fits over the whole past history (dq/d ln a ≤ −0.003, `q_w0wa.py`); a possible violation concerns the future (paper 3).

## 5 ter. With ACT DR6 (P-ACT combination)

Likelihood `classlike_pact.py`: ACT DR6 "CMB only" (DR6-ACT-lite, 135 points, ℓ ≥ 600, calibration A_act ~ N(1; 0.0025) and polarisation efficiency P_act profiled) + Planck plik-lite cut at TT ℓ ≤ 1000 and TE/EE ℓ ≤ 600 (the collaboration's P-ACT cut) + 2 low-ℓ TT bins + τ prior + DESI DR2 + Pantheon+. CLASS computes up to ℓ = 4000 and a rescaled template extends to ℓ = 8600 (error ≈ 0.1–0.2 on χ², identical between models). ACT file checked by its SHA-256 fingerprint.

| Model (P-ACT + DESI + Pantheon+) | H₀ without SH0ES | χ² | H₀ with SH0ES | χ² (with) | Tension | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 68.34 | 1803.6 | 68.62 | 1822.8 | 4.4σ | 0.81 |
| w0wa (clock alone) | 67.63 | 1794.9 | 68.98 | 1815.1 | 4.5σ | 0.83 |
| **m_e(I) + BBN** | **69.01** (δ_* = 0.53 %) | 1802.4 | **69.93** (δ_* = 1.03 %) | 1814.2 | **3.4σ** | 0.82 |
| w0wa + m_e(I) + BBN | 67.81 | 1795.0 | 69.58 | 1812.1 | 4.1σ | 0.83 |

- **ACT does not change the conclusion.** The numbers agree to 0.1–0.2 with those obtained with Planck alone (§5 and §5 bis). m_e(I) + BBN remains the best case, at 3.4σ; the full model stays at 4.1σ.
- The ACT preference for a heavier electron seen in the literature (+1.7 %, H₀ = 70.5) comes from ACT alone + DESI. In the P-ACT combination, low-ℓ Planck brings the shift back to 0.5–1 %, and the BBN constraint of our model (δ_BBN ≈ 2 δ_*) limits it further.
- The DESI signal remains significant with P-ACT: Δχ² = −8.7 for w0wa against ΛCDM.

## 6. What remains unsolved

- **The vacuum energy of the variation.** Going through the Yukawa (n = 1/2) rather than the Higgs vev avoids the 10⁴⁴ of the electroweak vacuum. What remains is the electron zero-point energy, about 10²⁰ times ρ(z_*) (`03_higgs_fine_tuning.md`). The closure by the trace law does not absorb it: it fixes the *total* trace, but I(t) is itself read from the data, so the compensation remains by hand. See `05_delta_star.md`.
- **Non-locality.** The coupling follows a global quantity (the Hubble diamond). This is the reading of paper 2, but a local theory that reproduces it remains to be found; the naive local version is excluded (§3).
- **The ansatz itself.** The form max(0, 1 − I/I_m)^n is motivated (mean-field phase transition at I = I_m), not derived. A microscopic dynamics of the order parameter would be needed.
- **The gain on H₀ is that of any varying electron mass**: the profile changes the CMB very little (at equal δ_*, H₀ and χ² are identical within ±1 to those of the instantaneous jump). The contribution is theoretical (natural, predicted switch-off), not a higher H₀.
