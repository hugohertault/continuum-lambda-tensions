# continuum-lambda-tensions

The mimetic dark clock (φ = t, entanglement saturation I) confronted with the cosmological tensions **H₀** and **S₈**. This repository gathers the codes, CLASS patches, likelihoods, chains, figures and the complete log of the 20 directions tested.

It accompanies the paper [*The dark clock and the cosmological tensions: a second law, an electron mass that follows the entanglement of the horizon, and a ceiling on H₀*](paper/dark_clock_tensions.pdf), archived at [doi:10.5281/zenodo.24956075](https://doi.org/10.5281/zenodo.24956075). The LaTeX source and the figures are in `paper/`; the figures can be regenerated with `python3 paper/make_paper_figures.py`. MIT licence.

---

## 1. The result in one figure

![H₀ per model](figures/fig1_H0_models.png)

**Data**:
- CMB: ACT DR6 + Planck plik-lite (P-ACT) and SPT-3G D1 T&E;
- CMB lensing: Planck PR4 and SPT-3G D1, with HMcode;
- BAO: DESI DR2; supernovae: Pantheon+.

The posteriors come from emulated and validated MCMCs (§5). A check with the **full Planck likelihood** (Planck PR4 CamSpec TTTEEE) gives the same answer, see below.

| Model | H₀ (km/s/Mpc) | H₀ with SH0ES | S₈ | χ²_min | Tension (Gaussian / Q_DMAP) |
|---|---|---|---|---|---|
| ΛCDM | 68.19 ± 0.24 | 68.45 ± 0.23 | 0.819 ± 0.006 | 1989.7 | 4.5σ / 4.5σ |
| **m_e(I) + BBN** | **68.97 ± 0.57** | 69.93 ± 0.51 | 0.821 ± 0.007 | 1987.5 | **3.5σ / 3.4σ** |
| w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 69.53 ± 0.63 | 0.828 ± 0.007 | 1979.8 | 4.1σ / 4.2σ |

Parameters:
- **m_e(I) + BBN**: δ_* = Δm_e/m_e(recombination) = **+0.53 ± 0.35 %**, ω_c = 0.1194 ± 0.0012.
- **Full model**: δ_* = +0.11 ± 0.45 %, **w0 = −0.85 ± 0.06, wa = −0.54 ± 0.22**.

**Key points**
1. The structural constraints of the framework exclude most known solutions to the Hubble tension.
   - The **second law** dI/dt ≥ 0 is equivalent to "q never increases". The mass thresholds of the Standard Model break this total form in the radiation era; the consistent form is restricted to the dark sector, I_clock = Θ_dark/(10ρ_tot) non-decreasing (`q_dark.py`).
   - The **H₀–S₈ lock** comes from δV = 0 on the slices φ = t.
   - The **absence of sub-horizon fluctuations of I** forbids any local version.
2. The only surviving direction is an electron mass that follows I: m_e = 1 + δ_*·(X/X_*)^½, with X = max(0, 3w_tot). It switches itself off at z = 11.3 for massless neutrinos, up to 12.8 for Σm_ν = 0.3 eV (`zoff_nu.py`).
3. It reduces the tension from 4.5σ to 3.4σ and **caps H₀ at 69–70**, even with SH0ES imposed. This is a falsifiable prediction.
4. The dynamical dark energy preferred by DESI **absorbs** the m_e effect: the two signals do not add up. This is testable with DESI DR3.

**Check with the full Planck likelihood.** The ΛCDM and m_e(I) + BBN chains were rerun with Planck PR4 (NPIPE) CamSpec TTTEEE + Planck 2018 low-ℓ TT (official cobaya likelihoods, nuisance parameters profiled) + τ prior + PR4 lensing + DESI DR2 + Pantheon+, in place of P-ACT and SPT-3G (`classlike_camspec.py`, `chains/tensions_camspec_lens.json`):

| Model | H₀ | H₀ (validated) | H₀ with SH0ES | S₈ | Tension (Gaussian / Q_DMAP) |
|---|---|---|---|---|---|
| ΛCDM | 68.04 ± 0.28 | 68.04 ± 0.29 | 68.36 ± 0.27 | 0.817 ± 0.008 | 4.6σ / 4.6σ |
| **m_e(I) + BBN** | **69.02 ± 0.58** | 69.10 ± 0.55 | 69.96 ± 0.50 | 0.822 ± 0.008 | **3.3σ / 3.4σ** |

δ_* = +0.73 ± 0.37 % (+1.26 ± 0.34 % with SH0ES) and Δχ² = −4.0 against ΛCDM. The result does not depend on plik-lite or on the ACT/SPT combination.

## 2. Posteriors

![Posteriors](figures/fig2_posteriors.png)

Left: posteriors of H₀ without SH0ES. Right: the H₀–δ_* correlation in the m_e(I) + BBN model; each +0.5 % on m_e gives about +0.8 km/s/Mpc.

![w0–wa](figures/fig3_w0wa.png)

In the full model the preference for dynamical dark energy remains clear: w0 is about 2.7σ from −1.

## 3. All directions tested

![Mechanisms](figures/fig4_mechanisms.png)

The details of the 20 directions (verdict, numbers and files) are in [`RESEARCH_LOG.md`](RESEARCH_LOG.md). Summary by pass:

### Pass 01: pure mimetic, late and early (compressed CMB priors)

| Model | H₀ without SH0ES | H₀ with SH0ES | Verdict |
|---|---|---|---|
| ΛCDM | 68.31 | 68.54 | reference (4.3σ) |
| w0wa | 67.76 | 69.10 | 3.8σ |
| Free late potential (4 nodes) | 67.83 | 69.17 | late-time ceiling: 3.7σ |
| Early bump, z_c = 1500 / 3500 / 8000 | 67.75 / 68.01 / 67.32 | 68.39 / 68.25 / 68.20 | the energy returns to the dark matter |

The γ(□φ)² term cannot help with S₈: reaching S₈ = 0.786 requires γ = 3·10⁻⁷, which erases 99 % of the power at k ≥ 3 h/Mpc and is excluded by Lyman-α (γ ≲ 10⁻⁹).
Details: `docs/01_mimetic_H0_S8.md`.

### Pass 02: negative well V < 0, AdS-EDE analogue (full CLASS, Planck-lite + DESI + Pantheon+)

| Model | H₀ | χ² | S₈ |
|---|---|---|---|
| ΛCDM | 68.30 | 2009.6 | 0.812 |
| Well Δω = 0.002 / 0.005 / 0.01 / 0.02 (z_c = 5000) | 68.38 / 68.32 / 68.46 / 68.48 | 2008.7 / 2017.0 / 2056.3 / 2231.8 | 0.823 / 0.843 / 0.879 / 0.947 |
| Free well + SH0ES (z_c = 5000 / 2000) | 68.71 / 68.89 | Δω → 0.0015 / 0.0012 | 0.815 / 0.811 |
| Bump Δω = −0.006 (z_c = 20 000) | 68.27 | 2012.8 | 0.799 |

This is the **H₀–S₈ lock**: the dark matter that disappears into V leaves its potential wells behind. The values of 73 obtained with compressed priors were an artefact.
Details: `docs/02_negative_well.md`.

### Pass 03: Higgs portal, screening, F(φ)R

- **m_e coupled to density or to R**: refuted by the molecular clouds at z = 0.89.
- **Screening** (chameleon, symmetron, Vainshtein) and **m_e(□φ)**: the vacuum energy gets worse, with γ_eff ~ 10²⁰–10⁴⁴.
- **F(φ)R with approximate CMB**: H₀ = 69.6 ± 0.8 (2.6σ). In full CLASS, varying G gives 68.52 (69.18 with SH0ES); +1 % on G costs Δχ² = +5.3.

Details: `docs/03_higgs_*.md`.

### Pass 04: symmetron carried by the conformal mode

Structural failure in three independent ways. Details: `docs/04_symmetron.md`.

### Pass 05: second law, m_e(I), P-ACT, dust creation

| Data | Model | H₀ | H₀ with SH0ES | Tension |
|---|---|---|---|---|
| Planck-lite + DESI + Pantheon+ | ΛCDM | 68.30 | 68.70 | 4.3σ |
| same | varying G | 68.52 | 69.18 | 4.0σ |
| same | m_e(I) + BBN (n = ½) | 69.14 | 69.82 | 3.4σ |
| same | w0wa | 67.66 | 68.99 | 4.5σ |
| same | w0wa + m_e(I) + BBN | 68.04 | 69.59 | 4.0σ |
| P-ACT + DESI + Pantheon+ | ΛCDM | 68.34 | 68.62 | 4.4σ |
| same | m_e(I) + BBN | 69.01 | 69.93 | 3.4σ |
| same | w0wa + m_e(I) + BBN | 67.81 | 69.58 | 4.1σ |

- **Second law**: it excludes EDE above f = 0.04–0.05, phases with w → 1 above f = 0.025. The restricted form is stricter: f = 0.033–0.041 and 0.019–0.023. The well is bounded by Δω ≈ 0.024–0.032 when the dust it removes is put into the potential, as the exchange equation requires (0.012–0.017 if the extra dust alone is counted).
- **m_e(I) with n = 1**: excluded by BBN.
- **Local version of m_e(I)**: excluded, because it relights the effect in voids at z ≈ 3.
- **Dust created by V after recombination**: allowed by the second law, up to about 8 % for z_t = 300 (figure below). But it **lowers** H₀, and the fits send it back to 0.

Details: `docs/05_report.md`, `docs/05_me_saturation.md`, `docs/05_property_review.md`.

![Second law](figures/fig5_second_law.png)

### Open theoretical question: the amplitude δ_*

The framework fixes the form of the coupling: exponent ½, switch-off at z = 11.3, BBN ratio of 2.03. It does not fix its amplitude.

The change of the electron zero-point energy is about 6·10²⁰ times ρ(z = 1090). The mimetic sector would convert it into dust, and this is the real obstruction.
Details: `docs/05_delta_star.md`.

## 4. Repository layout

```
RESEARCH_LOG.md          20 directions: verdict, numbers, files
docs/                    detailed reports (one per pass)
paper/                   paper (LaTeX, PDF, PDF figures and make_paper_figures.py)
figures/                 README figures + make_figures.py (regenerates everything from the stored results)
class/                   CLASS v3 patches (upstream commit: class/UPSTREAM_COMMIT)
  class_full.patch       main build: G(z) [VARG_*], m_e(I) [VARME_N], dust created by V [VCREA_*]
  class_mim.patch        mimetic fluid (pass 02, separate build)
common/                  compressed likelihood, model and utilities of the first passes
passes/
  01_mimetic_late_early/  h0_late.py, h0_early.py, cs_s8.py
  02_negative_well/       mimwell.py, growth_well.py, s8_bump.py, fits.py (CLASS MIM)
  03_higgs_portal/        h0_me.py, dp_attractor.py, screening_curvature.py, fphi_r*.py, weyl_g.py
  04_symmetron/           symmetron.py
  05_mechanisms_mcmc/     second law (q_*.py), CLASS fits (fits_*.py, prof_*.py), MCMC (mcmc_emu.py, post_mcmc.py)
    classlike2.py                Planck-lite + DESI + Pantheon+ (+ SH0ES)
    classlike_pact.py            P-ACT (+ SPT-3G, PR4/SPT-3G lensing, HMcode: environment variables)
    classlike_camspec.py         full Planck check: PR4 CamSpec TTTEEE + 2018 low-ℓ TT (cobaya likelihoods) + PR4 lensing + DESI + Pantheon+
    plens.py, spt.py, spt_lens.py   Planck PR4 lensing, SPT-3G D1 lite, SPT-3G D1 GMV lensing (re-implemented without cobaya/candl)
    chains/                      chains (npz), summaries, tensions, caches of exact CLASS evaluations
setup/setup.sh           full installation
```

## 5. MCMC method

A direct MCMC on CLASS (about 10 s per point) would have taken several days. We proceed in four steps:
1. **Design**: 570 to 1150 exact CLASS points depending on the dimension.
2. **Emulator**: third-degree polynomial for χ², H₀, S₈ and r_d. The rms residual on χ² is between 0.03 and 0.10.
3. **emcee** on the emulator: 32 to 36 walkers, 12 000 steps, autocorrelation times of 75 to 110 steps.
4. **Validation**: for each chain, 160 posterior points are recomputed with exact CLASS and reweighted by importance. The effective sample size is 158–160 out of 160, and the reweighted H₀ agree to 0.05.

## 6. Reproduce

```bash
pip install -r requirements.txt
bash setup/setup.sh     # patched CLASS (2 builds), DESI/Pantheon+, planck-lite-py, PR4 and SPT-3G lensing
# ACT DR6 CMB-only: download dr6_data_cmbonly.tar.gz from NASA LAMBDA
#   https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html  ->  extract into /tmp/actdata
#   (sha256 of the .fits used: c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29)

# First passes (a few minutes each)
cd passes/01_mimetic_late_early && python3 h0_late.py && python3 h0_early.py && python3 cs_s8.py

# Pass 02 (CLASS MIM)
cd passes/02_negative_well && CLASS_EXE=/tmp/class_mim/class python3 fits.py

# Final MCMCs (about 1 h to 1 h 30 per model on 4 cores; automatic restart from the cache)
cd passes/05_mechanisms_mcmc
for m in meBBN LCDM full; do LENS=1 SPT=1 SPTLENS=1 NONLIN=1 python3 mcmc_emu.py $m pact; done
SUFFIX=_sptlens_nl python3 post_mcmc.py LCDM meBBN full

# Full Planck check (about 1 h per model; needs cobaya and the step 8 of setup.sh)
for m in LCDM meBBN; do LENS=1 SPT=0 python3 mcmc_emu.py $m camspec; done
DATA=camspec python3 post_mcmc.py LCDM meBBN

# Figures
python3 figures/make_figures.py
python3 paper/make_paper_figures.py
```

The scripts use the working paths of the study (`/tmp/fit`, `/tmp/dl`, `/tmp/planck-lite-py`, `/tmp/class_public`), which `setup.sh` creates. The CLASS executable can be changed with `CLASS_EXE`.

Environment variables:
- `VARME_N=0.5`: m_e(I) profile, to be used with `varying_transition_redshift = 0`.
- `VARG_DELTA`, `VARG_ZT`, `VARG_W`: G(z).
- `VCREA_D`, `VCREA_ZT`, `VCREA_S`: dust created by V.
- `LENS`, `SPT`, `SPTLENS`, `NONLIN`: data sets for P-ACT.
- `COBAYA_PACKAGES` (default `/tmp/cpk`): where the cobaya Planck likelihood data are installed.

### Verification from this repository (7 December 2026)

All scripts were rerun from the repository and compared with the stored results:
- **Passes 01 to 04** (12 scripts): results reproduced to better than 0.2 %, with |ΔH₀| < 10⁻⁴. `cs_s8`, `dp_attractor`, `symmetron` and `fphi_r_profile` are bit-identical.
- **Pass 05**:
  - `q_law`, `q_crit`, `q_transfer2` and `fphi_w` are identical;
  - the CLASS χ² recomputed at the best fits are identical (Planck-lite m_e(I) + BBN: 2007.980; P-ACT + SPT + lensing: 1988.169 and 1991.079; MIM well: 2009.608, 2056.349, 2012.798).
- **CLASS patches**: they apply without conflict on the upstream commit.

Some keys inside the stored JSON results are in French (they are written by the scripts and kept as they are so that the stored results stay comparable).

## 7. Known limitations

- ACT DR6 lensing is not included, because the data could not be retrieved. SPT-3G D1 and Planck PR4 lensing replace it.
- Passes 01 and 03 use compressed CMB priors (`common/like.py`, `like_k.py`). The conclusions of pass 02 obtained with these priors were overturned by full CLASS.
- The dust-creation profile (`prof_crea`) did not converge: its χ² are upper bounds, as stated in `docs/05_property_review.md`.
- The full Planck likelihood (PR4 CamSpec) is used only as a check of ΛCDM and m_e(I) + BBN, with its nuisance parameters profiled rather than marginalised and low-ℓ EE replaced by a τ prior. The scan of mechanisms uses plik-lite.
- δ_* is not derived from the theory (§3).

## 8. Third-party data and codes (to cite)

- **CLASS**: Lesgourgues 2011; Blas, Lesgourgues & Tram 2011.
- **Planck 2018 plik-lite** via planck-lite-py (Prince & Dunkley 2019).
- **Planck PR4 CamSpec** (Rosenberg, Gratton & Efstathiou 2022) and **Planck 2018 low-ℓ TT** (Planck 2018 V), via cobaya (Torrado & Lewis 2021).
- **ACT DR6 CMB-only** (Louis et al. 2025) via DR6-ACT-lite.
- **SPT-3G D1 T&E** (Camphuis et al. 2025) and **SPT-3G D1 lensing** (Omori, Wu et al. 2026), via spt_candl_data.
- **Planck PR4 lensing** (Carron, Mirmelstein & Lewis 2022).
- **DESI DR2 BAO** (DESI Collaboration 2025).
- **Pantheon+** (Scolnic et al. 2022; Brout et al. 2022).
- **SH0ES** (Riess et al. 2022).

## Citation

H. Hertault, *The dark clock and the cosmological tensions: a second law, an electron mass that follows the entanglement of the horizon, and a ceiling on H₀*, Zenodo (2026), [doi:10.5281/zenodo.24956075](https://doi.org/10.5281/zenodo.24956075).
