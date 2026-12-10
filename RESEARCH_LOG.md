# Log of all directions tested: mimetic dark clock and the tensions (H₀, S₈)

Reference for the paper and the repository. Each direction is listed with its verdict, key numbers and the location of its codes. Last update: 7 December 2026.

## Common data and tools

- **Data**:
  - CMB: compressed Planck 2018 priors (first passes), then Planck plik-lite (planck-lite-py), then P-ACT (ACT DR6 CMB-only `dr6_data_cmbonly.fits` + cut Planck plik-lite), then SPT-3G D1 T&E and CMB lensing (Planck PR4, SPT-3G D1).
  - BAO: DESI DR2. SN: Pantheon+.
  - SH0ES: 73.04 ± 1.04. BBN: prior on δm_e.
- **Boltzmann code**: CLASS v3 with in-house patches (mimetic fluid, well, G(z), m_e(z) as a function of I, dust creation VCREA).
- **Tension metric**: Q_DMAP = √(χ²_with SH0ES − χ²_without), and the Gaussian tension.

## Chronology

| # | Direction | Verdict | Key numbers | Files |
|---|---|---|---|---|
| 1 | Free late potential (4 nodes) and w0wa | ✗ late-time ceiling | H₀ ≤ 69.2 with SH0ES (3.7σ) | `passes/01_mimetic_late_early/h0_late.py`, `docs/01_mimetic_H0_S8.md` §A |
| 2 | Early mimetic bump V > 0 | ✗ returns the energy to the dark matter | H₀ ≈ 68.2–68.4 | `passes/01_mimetic_late_early/h0_early.py`, §B |
| 3 | γ(□φ)² term (sound speed) for S₈ | ✗ excluded by Lyman-α | S₈ = 0.79 requires γ ≈ 3·10⁻⁷; bound γ ≲ 10⁻⁹ | `passes/01_mimetic_late_early/cs_s8.py`, §C |
| 4 | Well V < 0 (AdS-EDE analogue) | ✗ H₀–S₈ lock | 73 with compressed priors (artefact); CLASS: H₀ ≤ 68.5, S₈ up to 0.95 | `passes/02_negative_well/` |
| 5 | Early bump to lower S₈ (CLASS) | ✗ effect too small | S₈ 0.812 → 0.799, Δχ² = +3.2 | `passes/02_negative_well/s8_bump.py`, `fits.py` |
| 6 | Higgs portal, m_e coupled to density or to R | ✗ molecular clouds at z = 0.89 | local R ≈ cosmic R(z = 1100) | `docs/03_higgs_fine_tuning.md`, `docs/03_higgs_screening_curvature.md` |
| 7 | Screening (chameleon, symmetron, Vainshtein), m_e(□φ) | ✗ vacuum energy made worse (γ_eff ~ 10²⁰–10⁴⁴) | — | `docs/03_higgs_screening_curvature.md`, `passes/04_symmetron/` |
| 8 | F(φ)R coupling, varying G (approximate) | ~ | H₀ = 69.6, 2.6σ (approximate CMB) | `docs/03_higgs_fphi_R.md` |
| 9 | Varying G in full CLASS | ✗ | H₀ = 68.5 (69.2 with SH0ES), 4.0σ; +1 % on G costs Δχ² = +5.3 | `passes/05_mechanisms_mcmc/prof_G.py`, `docs/05_report.md` §3 |
| 10 | Second law dI/dt ≥ 0 ⇔ q non-increasing | ✓ exclusion tool | EDE f < 0.04–0.05; w → 1 f < 0.025; well Δω < 0.012–0.017 | `q_law.py`, `q_crit.py`, `q_w0wa.py` |
| 11 | **Saturating m_e(I)**, global, n = 1/2, + BBN | **✓ best direction** | Planck: 69.14 → 69.82, 3.4σ; P-ACT: 69.01 → 69.93, 3.4σ | `docs/05_me_saturation.md`, `fits_bbn.py`, `fits_pact.py` |
| 12 | Local m_e(I) (10 I = 3R/(□φ)²) | ✗ relights the effect in voids at z ≈ 3 (Lyman-α) | — | `docs/05_me_saturation.md` §3 |
| 13 | m_e(I) with n = 1 | ✗ BBN | δ_BBN = 4.12 δ_* | `docs/05_me_saturation.md` §5 |
| 14 | m_e + curvature Ω_k | ✗ no gain | 69.07 | `fits_x.py` |
| 15 | w0wa + m_e(I) + BBN (full model) | ✓ compatible, no gain on H₀ | Planck: 68.04 → 69.59, 4.0σ; P-ACT: 4.1σ; second law OK | `fits_full.jsonl`, `fits_pact.jsonl` |
| 16 | Dark scattering, momentum exchange for S₈ | ✗ forbidden (∂V ∥ u) | — | `docs/05_report.md` §5 |
| 17 | Sub-horizon fluctuations of I | ✗ (paper 2: equilibrium at horizon scale only) | — | `docs/05_report.md` §6 |
| 18 | Literature review 2025–2026 (ΛsCDM, negative Λ, free m_e, PMF, N_eff, S₈) | no compatible new property | post-DESI ceiling ≈ 69.5 for every early solution | `docs/05_property_review.md` |
| 19 | V releases dust after recombination (VCREA) | ✗ anti-H₀ | second law: D ≤ 8 % at z_t = 300; fits: D → 0; D = 3 % costs Δχ² ≈ +15 | `class/class_vcrea.patch`, `fits_crea.py`, `prof_crea.py`, `q_transfer2.py` |
| 20 | Final MCMC (SPA + PR4 + SPT-3G lensing, HMcode) | ✓ confirms the ceiling | m_e(I) + BBN: 68.97 ± 0.57, 3.4σ | `docs/05_mcmc.md`, `mcmc_emu.py` |

Files without a path are in `passes/05_mechanisms_mcmc/`.

## Reference results

| Data | Model | H₀ (without SH0ES) | H₀ (with SH0ES) | Tension |
|---|---|---|---|---|
| Planck-lite + DESI + Pantheon+ | ΛCDM | 68.30 | 68.70 | 4.3σ |
| same | m_e(I) + BBN | 69.14 | 69.82 | 3.4σ |
| P-ACT + DESI + Pantheon+ | ΛCDM | 68.34 | 68.62 | 4.4σ |
| same | m_e(I) + BBN | 69.01 | 69.93 | 3.4σ |
| P-ACT + SPT-3G + PR4 and SPT-3G lensing + DESI + Pantheon+ (MCMC) | ΛCDM | 68.19 ± 0.24 | 68.45 ± 0.23 | 4.5σ |
| same | m_e(I) + BBN | 68.97 ± 0.57 | 69.93 ± 0.51 | 3.4σ |
| same | w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 69.53 ± 0.63 | 4.2σ |

Detailed χ² are in `docs/05_me_saturation.md` §4–5 ter, `docs/05_report.md` §7 and `docs/05_mcmc.md`.

## Structural results (the conceptual core of the paper)

1. **H₀–S₈ lock**: δV = 0 on the slices φ = t. Any V ↔ dust exchange changes the background without touching δ.
2. **Second law = q non-increasing**. It excludes EDE and its variants independently of the data.
3. **I is defined only at the horizon scale**. Any property must therefore be global.
4. **Prediction**: H₀ ceiling ≈ 69–70, and a weaker DDE preference if m_e(I) is present.

## Consolidation before the paper (done)

- [x] Final emulated and validated MCMC (`docs/05_mcmc.md`) on P-ACT + SPT-3G + PR4 lensing + SPT-3G lensing + DESI DR2 + Pantheon+, with HMcode:
  - ΛCDM: 68.19 ± 0.24, 4.5σ;
  - **m_e(I) + BBN: 68.97 ± 0.57, 3.4σ, δ_* = 0.53 ± 0.35 %**;
  - w0wa + m_e(I) + BBN: 67.72 ± 0.72, 4.1σ, w0 = −0.85 ± 0.06.
- [x] Planck PR4 lensing and SPT-3G D1 lite integrated (`plens.py`, `spt.py`).
- [x] SPT-3G D1 lensing (`spt_lens.py`) in place of ACT DR6, whose file could not be read. Correction: non-linear lensing (HMcode) everywhere.
- [x] δ_*: not derivable within the current axioms; the obstruction is the zero-point energy (`docs/05_delta_star.md`).
- [x] Paper: `paper/dark_clock_tensions.pdf`, [doi:10.5281/zenodo.24956075](https://doi.org/10.5281/zenodo.24956075).

## After the paper

- [x] Check with the full Planck likelihood (Planck PR4 CamSpec TTTEEE + 2018 low-ℓ TT via cobaya, + PR4 lensing + DESI DR2 + Pantheon+; `docs/05_mcmc.md`):
  - ΛCDM: 68.04 ± 0.28, 4.6σ;
  - **m_e(I) + BBN: 69.02 ± 0.58, 3.4σ, δ_* = 0.73 ± 0.37 %**, Δχ² = −4.0.
  - Same result as P-ACT + SPT; added to the paper (Sec. 7, Table 10, appendix C).

- [x] Second law restricted to the dark sector (`q_dark.py`): the total law fails at the Standard Model thresholds (ΔI = −0.045 in the radiation era, Dark Geometry Book Two ch. 7). With I_clock = Θ_dark/(10ρ_tot): EDE n=3 f ≤ 0.033 / 0.041 / 0.038 (z_c = 1500 / 3500 / 8000), w → 1 f ≤ 0.019 / 0.023 / 0.020; total-law values reproduced to 0.002. Mimetic well with the removed dust put into V: Δω ≤ 0.029–0.038 (total), 0.024–0.032 (restricted); the earlier 0.012–0.017 counted the extra dust alone. Created dust: within 20 %. w0wa (−0.85, −0.54): both forms satisfied. Added to the paper (Sec. 2.3, 4.1).
- [x] Switch-off with massive neutrinos (`zoff_nu.py`, Fermi–Dirac, condition p_γ + p_ν = ρ_Λ): z_off = 11.3 (massless), 11.7 (one 0.06 eV), 11.8 (NO, m1 = 0), 12.1 (IO, m3 = 0), 12.4 (NO, Σ = 0.10 eV), 12.8 (Σ = 0.30 eV); limit 13.0. Added to the paper (Sec. 6.2).
- [x] BBN ratio with the exact e± equation of state: 2.02 at neutron freeze-out instead of 2.03 (Book Two ch. 7). Added to the paper (Sec. 6.5).
