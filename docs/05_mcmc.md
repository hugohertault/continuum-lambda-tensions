# MCMC: ΛCDM, m_e(I) + BBN, w0wa + m_e(I) + BBN

Date: 7 December 2026.

## Final results (reference version for the paper)

Data: P-ACT + SPT-3G D1 T&E + **Planck PR4 lensing + SPT-3G D1 lensing** + DESI DR2 + Pantheon+, with **non-linear lensing (HMcode)**.

| Model | H₀ | H₀ validated | H₀ with SH0ES | S₈ | χ²_min | Tension |
|---|---|---|---|---|---|---|
| ΛCDM | 68.19 ± 0.24 | 68.23 ± 0.24 | 68.45 ± 0.23 | 0.819 ± 0.006 | 1989.7 | **4.5σ** |
| **m_e(I) + BBN** | **68.97 ± 0.57** | 68.93 ± 0.56 | 69.93 ± 0.51 | 0.821 ± 0.007 | 1987.5 | **3.4σ** |
| w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 67.72 ± 0.77 | 69.53 ± 0.63 | 0.828 ± 0.007 | 1979.8 | 4.1σ |

Key parameters:
- m_e(I) + BBN: **δ_* = +0.53 ± 0.35 %** (1.5σ from zero), ω_c = 0.1194 ± 0.0012.
- Full model: δ_* = +0.11 ± 0.45 %, **w0 = −0.85 ± 0.06, wa = −0.54 ± 0.22**.
- Data preference: m_e(I) gains Δχ² = −2.2 over ΛCDM, and w0wa a further −7.7.

Validation: effective sample size 158 to 160 out of 160; rms χ² residual between 0.03 and 0.26. For the tensions, the Gaussian and Q_DMAP metrics agree within 0.07σ. Files: `passes/05_mechanisms_mcmc/chains/*_sptlens_nl*`, `chains/tensions_pact_lens_spt_sptlens_nl.json`.

**Why these numbers replace those of the table below.**
- The first series used a **linear** lensing spectrum. This has no effect for Planck PR4 (L ≤ 400), but is wrong by 20 to 50 % at the L > 1000 measured by SPT. With SPT-3G lensing, χ² went from 29 (linear) to 13.9 (HMcode) for 17 points.
- SPT-3G lensing is implemented in `spt_lens.py`, from the official spt_candl_data repository, GMV "withcmb" variant:
  - noCMBmarg covariance, Hartlap correction;
  - systematics emulator re-evaluated in numpy;
  - foregrounds marginalised analytically;
  - Tcal and Ecal tied to the primary SPT likelihood.
- The conclusions do not change. H₀ drops by 0.2 for m_e(I) and δ_* goes from 0.73 % to 0.53 %, because SPT lensing favours a slightly lower ω_c.

---

## First series (linear lensing, no SPT lensing) — kept for the record

### Data

- **CMB**: ACT DR6 CMB-only + Planck plik-lite cut (TT ℓ ≤ 1000, TE/EE ℓ ≤ 600), i.e. P-ACT. Plus **SPT-3G D1 T&E "SPTlite"** (Camphuis et al. 2025, re-implemented in `spt.py`, with Tcal ~ N(1, 0.0036) and Ecal profiled). This corresponds to the "SPA" combination of the literature.
- **CMB lensing**: **Planck PR4** (Carron et al. 2022), CMB-marginalised version, re-implemented in `plens.py`. ACT DR6 lensing could not be used (data file unreadable).
- **BAO**: DESI DR2. **SN**: Pantheon+. **τ**: prior 0.0544 ± 0.0073. **BBN**: prior on m_e (factor 2.03, n = 1/2).
- **SH0ES** (73.04 ± 1.04): only in the "with SH0ES" chains.

### Method (`mcmc_emu.py`, `post_mcmc.py`)

1. **Design**: 570 to 1150 points depending on the dimension, evaluated exactly with CLASS. Two rounds: a Gaussian around the best fit, then the estimated covariance.
2. **Emulator**: third-degree polynomial fitted on χ², H₀, S₈ and r_d. The rms residual on χ² is 0.04 to 0.11 in the useful region.
3. **emcee on the emulator**: 32 to 36 walkers, 12 000 steps, autocorrelation times of 75 to 110 steps.
4. **Validation**: 160 posterior points are re-evaluated exactly with CLASS, then reweighted by importance. The effective size is 158–160 out of 160 and the mean χ² offset is below 0.03, so the emulator is faithful. The reweighted H₀ are given in the "validated" column.

Tension: Gaussian (73.04 − H₀)/√(σ² + 1.04²), and Q_DMAP = √(χ²_min with SH0ES − χ²_min without). The two agree within 0.06σ.

### Results (P-ACT + SPT-3G + PR4 lensing + DESI DR2 + Pantheon+, linear lensing)

| Model | H₀ | H₀ validated | H₀ with SH0ES | S₈ | χ²_min | Tension |
|---|---|---|---|---|---|---|
| ΛCDM | 68.11 ± 0.25 | 68.07 ± 0.24 | 68.39 ± 0.24 | 0.824 ± 0.007 | 1978.0 | **4.6σ** |
| **m_e(I) + BBN** | **69.14 ± 0.58** | 69.17 ± 0.59 | 70.06 ± 0.51 | 0.829 ± 0.008 | 1974.1 | **3.3σ** |
| w0wa + m_e(I) + BBN | 67.87 ± 0.70 | 67.88 ± 0.75 | 69.63 ± 0.62 | 0.837 ± 0.008 | 1965.7 | 4.0σ |

Key parameters:
- m_e(I) + BBN: **δ_* = m_e − 1 = +0.73 ± 0.36 %** (2.0σ from zero), ω_c = 0.1203 ± 0.0013, n_s = 0.971 ± 0.003.
- Full model: δ_* = +0.25 ± 0.45 %, **w0 = −0.84 ± 0.06, wa = −0.59 ± 0.22**.
- Data preference: m_e(I) gains Δχ² = −3.9 over ΛCDM (1 more parameter). w0wa gains a further Δχ² = −8.4 over m_e(I) alone (2 more parameters).

## Reading

1. **The best fits are confirmed by clean posteriors.**
   - m_e(I) + BBN gives H₀ = 69.0 ± 0.6. The tension goes from 4.5σ to 3.4σ.
   - The ceiling predicted by the framework (69–70) is exactly what is observed. Even with SH0ES imposed, H₀ does not exceed 69.9 ± 0.5.
2. **SPT-3G and the lensing data do not change the picture.** Compared with the earlier P-ACT fits, H₀ stays at 69.0–69.1.
3. **The predicted competition between m_e and dynamical dark energy is visible.** When w0wa is freed, δ_* drops from 0.53 % to 0.11 % and H₀ falls back to 67.7.
   - This is the H₀–Ω_m bottleneck of the literature: DESI + SN prefer dynamical dark energy, which prefers a low H₀.
   - The DDE preference remains clear: w0 is about 2.7σ from −1.
   - The two signals (high H₀ through m_e, DDE through w0wa) do not add up. A testable prediction of the framework for DESI DR3.
4. **S₈**: 0.82–0.83 in the three models. The H₀–S₈ lock prevents the framework from lowering it. Compatible with KiDS-Legacy and about 2σ from DES Y6.

## Files

- `chains/`: emulated chains (npz), summaries (`summary_*.json`), tensions (`tensions_*.json`), caches of exact CLASS evaluations (`chains/cache/`).
- `plens.py` + `data_pr4/`: Planck PR4 lensing (files from the carronj/planck_PR4_lensing repository, fetched by `setup.sh`).
- `spt.py`, `spt_lens.py` + `data_spt3g/`, `data_spt3g_kk/`: SPT-3G D1 lite and lensing (from the SouthPoleTelescope/spt_candl_data repository, fetched by `setup.sh`).

## Check with the full Planck likelihood (8 December 2026)

Same pipeline with the CMB replaced by the full Planck likelihood: Planck PR4 (NPIPE) CamSpec TTTEEE high-ℓ (30 ≤ ℓ ≤ 2500, 9915 points) + Planck 2018 low-ℓ TT, both from cobaya 3.6 (called directly on the CLASS spectra), + τ prior + Planck PR4 lensing + DESI DR2 + Pantheon+ (`classlike_camspec.py`, data option `camspec`, run with `SPT=0`). The nine CamSpec nuisance parameters (A_planck, power-law residuals amp/n at 143, 217, 143×217, calTE, calEE) are profiled at each point by bounded least squares with their official priors. About 3 s per point.

| Model | H₀ | H₀ (validated) | H₀ with SH0ES | S₈ | χ²_min | Tension (Gaussian / Q_DMAP) |
|---|---|---|---|---|---|---|
| ΛCDM | 68.04 ± 0.28 | 68.04 ± 0.29 | 68.36 ± 0.27 | 0.817 ± 0.008 | 11999.0 | 4.6σ / 4.6σ |
| **m_e(I) + BBN** | **69.02 ± 0.58** | 69.10 ± 0.55 | 69.96 ± 0.50 | 0.822 ± 0.008 | 11994.9 | **3.3σ / 3.4σ** |

- m_e(I) + BBN: δ_* = +0.73 ± 0.37 % (2.0σ), with SH0ES +1.26 ± 0.34 %; ω_c = 0.1202 ± 0.0013; Δχ² = −4.0 against ΛCDM.
- Emulator: 568 (ΛCDM) and 737 (m_e) exact points, χ² residual rms 0.25 and 0.33; importance validation ESS 155–158 / 160.
- Shift relative to the final P-ACT + SPT series: −0.15 in H₀ for ΛCDM, +0.05 for m_e(I). The gain of m_e(I), ΔH₀ ≈ +0.8 to +1.0, and the 3.4σ tension are the same.
- Files: `chains/summary_*_camspec_lens.json`, `chains/tensions_camspec_lens.json`, caches in `chains/cache/`.

## Possible extensions

- Full model (w0wa + m_e(I)) with the full Planck likelihood: not run (same script, `python3 mcmc_emu.py full camspec`).
- ACT DR6 lensing: could be added later if a readable copy of the data is obtained.
- Optional: a short Metropolis–Hastings chain with exact CLASS for the m_e(I) + BBN model, as an independent check of the emulator. The importance validation makes it hardly necessary.
