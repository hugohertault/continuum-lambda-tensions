# Hubble tension: state of the art (December 2026) and what the dark clock can say

Date: 6 December 2026. Follows `01_mimetic_H0_S8.md` (pure mimetic: ceiling H₀ = 69.2) and the Higgs-portal and varying-G reports (`03_higgs_*.md`).

## Verdict

1. **The tension has not moved and has become more robust.** The local distance network gives H₀ = 73.50 ± 0.81, 7.1σ from ΛCDM + CMB. The three CMB experiments together (Planck + ACT + SPT-3G) give 67.19 ± 0.38. Only the CCHP TRGB (70.4 ± 1.9) lies in between.
2. **No solution stands out in 2026.** Late solutions are blocked near 69 by the inverse distance ladder. Axion-like early dark energy (EDE) reduces the tension to about 2–2.6σ. A varying electron mass gets down to 3.4σ. Dark radiation and primordial magnetic fields are disfavoured by ACT DR6. The best performance belongs to **AdS-EDE**, a field that crosses a **negative** potential well: H₀ ≈ 72.8 even without SH0ES (Peng et al. 2025), at the price of n_s ≈ 1.
3. **Our framework does contain an AdS-EDE analogue.** The previous report stated that the mimetic pressure is always between −ρ and 0. That is true only if V ≥ 0. With a **well V(φ) < 0**, the pressure p = −V becomes positive. The dark sector then dilutes faster than a⁻³: "excess" dark matter present before z_c disappears into the negative vacuum. With compressed priors, this mechanism reaches **H₀ ≈ 73 with a χ² better than ΛCDM (−2.4)**.
4. **But the perturbations kill it, and this is a structural result of the mimetic field.** When the background loses energy into V(φ), the density perturbation δε·a³ **does not lose it**: V depends only on φ, that is on proper time, and therefore cannot fluctuate on the slices φ = const. The dark matter that disappears leaves its potential wells behind. In CLASS, Δω = 0.01 already brings S₈ to 0.88, and Δω = 0.02 to 0.95, while H₀ does not exceed 68.5.
5. **This yields an H₀–S₈ lock specific to the framework.** Any energy exchange between V(φ) and the dust before recombination changes the background without touching the perturbations. A well (V < 0) raises H₀ and makes S₈ explode. A bump (V > 0) lowers S₈ and slightly H₀. The two tensions cannot be relieved in the same direction: the single boson does not solve H₀.
6. **Confirmed by CLASS (§6).** With Planck-lite + DESI DR2 + Pantheon+, the well brings **no gain on H₀**: from 68.3 one reaches at best 68.5. It is rejected from Δω = 0.005 (Δχ² = +7) and massively at Δω = 0.02 (Δχ² = +222). Even with SH0ES imposed, the fit returns the well to Δω ≈ 0.001, with H₀ = 68.7–68.9 as in ΛCDM. The values of 73 obtained with compressed priors (§2) were an artefact of the compression.

**Secondary result, overturned by CLASS:** the simplified calculation suggested that a small bump V > 0 near z ~ 2·10⁴ could lower S₈ by 2–5 % for free. In CLASS the effect is about 3 times weaker: S₈ goes from 0.812 to 0.799 for Δω = −0.006, with Δχ² = +3.2. It is not a solution for S₈ either.

## 1. State of the art (verified sources)

| Measurement | H₀ (km/s/Mpc) | Reference |
|---|---|---|
| SH0ES, HST + JWST Cepheids | 73.49 ± 0.93 | arXiv:2509.01667 |
| Cepheids + TRGB, 55 SNe Ia | 73.18 ± 0.88 | arXiv:2509.01667 |
| H0DN (local distance network) | 73.50 ± 0.81 (7.1σ against CMB) | arXiv:2510.23823 |
| CCHP, HST + JWST TRGB | 70.39 ± 1.22 (stat) ± 1.33 (syst) | arXiv:2408.06153 |
| CCHP, JWST JAGB alone | 67.80 ± 2.17 ± 1.64 | arXiv:2408.06153 |
| Time-delay lenses (TDCOSMO 2025) | 71.6 (+3.9 / −3.3) | arXiv:2506.03023 |
| Planck + ACT DR6 + SPT-3G | 67.19 ± 0.38 | arXiv:2506.20707 |
| SPT-3G alone | 66.66 ± 0.60 | arXiv:2506.20707 |

Measurements independent of the sound horizon: about 69.4 according to Pantos & Perivolaropoulos (arXiv:2601.00650). Review: Cai & Wang 2026, arXiv:2606.20434.

| Solution | Best 2025–2026 result | Reference |
|---|---|---|
| Axion-like EDE | f = 0.09 ± 0.03; H₀ = 71.0 ± 1.1; tension 2σ (Planck + ACT + DESI) | arXiv:2505.08051 |
| Axion-like EDE, SPT-3G D1 | 3 CMB: f < 0.070 (3.6σ); 3 CMB + DESI: 2.6σ | arXiv:2507.23355 |
| **AdS-EDE** | H₀ = 72.76 ± 0.36 without SH0ES, n_s ≈ 0.996 | Peng, Jiang, Wang, Piao, arXiv:2509.11902 |
| Varying m_e | H₀ = 69.4 ± 0.7; 3.4σ | arXiv:2508.09025 |
| Modified recombination | 70.0 ± 1.1 | arXiv:2406.10202 |
| Dark radiation | N_eff = 2.89 ± 0.11 (ACT DR6), disfavoured | review 2606.20434 |
| Late (phantom, ΛsCDM, G-step) | blocked near 69 by the inverse ladder; side effects for the G-step | review 2606.20434 |

Note: the very narrow error bar of AdS-EDE comes partly from the depth of the well, fixed by hand. It is therefore not a "detection".

The complete 2026 review of mimetic gravity (arXiv:2602.14082) covers neither H₀ nor mimetic EDE, and does not consider a negative V. I found no work on a negative mimetic well for H₀.

## 2. The negative mimetic well

The chosen profile is ρ_dark·a³ = ω_c,late + Δω·S(x), with S = ½[1 − tanh((x − x_c)/s)] and x = ln a. Conservation gives:

  p = −V = −Δω a⁻³ S′/3 > 0,  w_X = (1 + tanh u)/(3s),  ε = ρ + p ≥ 0

The dark sector loses Δω around z_c, and dilutes as a^(−3−2/s) after the well (w_X → 2/(3s), i.e. 2.2 for s = 0.3). This is the mimetic equivalent of the "kinetic" phase of AdS-EDE.

**Background only**, with compressed CMB priors, DESI DR2 and Pantheon+ (`mimwell.py`; ΛCDM: χ² = 1422.03, H₀ = 68.3):

| z_c | s | H₀ without SH0ES | late ω_c | Δω | data χ² |
|---|---|---|---|---|---|
| 2000 | 0.3 | 77.3 | 0.160 (bound) | 0.078 | 1418.3 |
| 2000 | 0.3 | 73.3 (with SH0ES) | 0.141 | 0.041 | 1419.7 |
| 5000 | 0.3 | 73.5 | 0.142 | 0.150 (bound) | 1419.6 |
| 10⁴ | 0.3 | 70.1 | 0.127 | 0.150 (bound) | 1421.1 |
| 3·10⁴ | 0.3 | 68.6 | 0.121 | 0.150 (bound) | 1421.9 |

As for m_e, these numbers are **not quantitatively reliable**. The compressed priors let ω_c rise to 0.14–0.16, which the full CMB forbids. They only show that the degeneracy direction is the right one.

## 3. Why the perturbations kill it

Use the comoving synchronous gauge with φ = t. Since V = V(φ), δV = 0 and δp = 0. The conservation ∇_μ(ε u^μ) = −V′(φ) then gives:

  (δε·a³)˙ = −ε a³ · δθ

The absolute perturbation δε·a³ is never reduced by the transfer into V; it is fed only by the metric. The contrast δ = δε/ε is therefore multiplied by about ω_early/ω_late for every mode already inside the horizon at z_c, i.e. k ≳ 0.015 Mpc⁻¹, which covers the whole σ₈ scale. On top of that, ε·a³ peaks during the well (S − S′/3 > S).

Sub-horizon linear growth (`growth_well.py`), with the same primordial normalisation, baryons tied to photons until z = 1060, compared with the best-fit ΛCDM:

| Model | δ_m / δ_ΛCDM today | P(k) |
|---|---|---|
| ΛCDM with ω_c = 0.141 and h = 0.733 (no well) | 1.19 | × 1.4 |
| well, z_c = 2000, fitted with SH0ES | 1.81 | × 3.3 |
| well, z_c = 5000, fitted (H₀ = 73) | **3.42** | × 12 |
| well, z_c = 5000, Δω = 0.03 | 1.36 | × 1.8 |

Planck, ACT, CMB lensing and DES/KiDS fix σ₈ to a few percent. The well must therefore stay at Δω/ω ≲ 3·10⁻³, and its effect on H₀ becomes negligible. Ordinary AdS-EDE escapes this problem because its field does not cluster. Mimetic matter clusters, and it keeps the memory of its fluctuations.

## 4. The other side: a bump V > 0 and S₈

The same mechanism works in the other direction (`s8_bump.py`, late parameters refitted):

| z_c | Δω | H₀ | compressed χ² | δ_m / δ_ΛCDM |
|---|---|---|---|---|
| 5000 | −0.005 | 68.1 | 1422.13 | 0.937 |
| 2·10⁴ | −0.002 | 68.3 | 1422.03 | 0.982 |
| 2·10⁴ | −0.005 | 68.3 | 1422.04 | 0.955 |
| 2·10⁴ | −0.010 | 68.3 | 1422.05 | 0.910 |

Going from S₈ = 0.83 (Planck) to 0.79 (DES Y6) requires −5 %, hence Δω ≈ −0.005 near z ~ 2·10⁴. The suppression is **uniform in k** above k_c, unlike the γ(□φ)² term, which erased small scales and was excluded by Lyman-α. Two caveats remain: (i) the CMB also sees shallower wells at recombination, equivalent to about −4 % on ω_c for the perturbations, while Planck measures ω_c to 1 %; (ii) Planck and ACT CMB lensing prefer σ₈ ≈ 0.81, without tension. This point is therefore not kept as a solution without a CLASS calculation (§6 does it).

## 5. Limitations

- §2 to §4 rely on the background and sub-horizon growth. §6 replaces them with a full calculation. The simplified calculation overestimated the amplification: for Δω = 0.03 at fixed parameters, it gave σ₈ × 1.37, against × 1.175 in CLASS. The direction and order of magnitude are correct.

## 6. Full CLASS test

**Implementation** (`class/class_mim.patch`, CLASS v3). The patch adds `fluid_equation_of_state = MIM`, with parameters `omega_mim` (Δω), `zc_mim` and `s_mim`, and settings `cs2_fld = 0` and `use_ppf = no`. The fluid X carries the excess ρ_X = Δω a⁻³ S and the pressure p_X = −V. With c_s² = 0 in its rest frame, θ_X = θ_CDM = 0, and the sum satisfies exactly (δρ_dark a³)′ = −ε a³ h′/2. X starts with adiabatic CDM initial conditions (CLASS generic formula with w = 0 and c_s² = 0). ΛCDM check: r_d = 147.10 Mpc and σ₈ = 0.81.

**Likelihood** (`classlike.py`): Planck 2018 plik-lite TTTEEE, 2 low-ℓ TT bins, a prior τ = 0.0544 ± 0.0073 (instead of lowE), DESI DR2 BAO and Pantheon+ (M marginalised). SH0ES (73.04 ± 1.04) optional. The 6 ΛCDM parameters are refitted at each point by Nelder–Mead, to about ±0.5 on χ². The width s is fixed at 0.3. Code: `fits.py`. Results: `fits.json`.

| Model | Δω | χ² | Δχ² | H₀ | S₈ |
|---|---|---|---|---|---|
| ΛCDM | — | 2009.6 | 0 | 68.30 | 0.812 |
| well, z_c = 5000 | 0.002 | 2008.7 | −0.9 (noise) | 68.38 | 0.823 |
| well, z_c = 5000 | 0.005 | 2017.0 | +7.4 | 68.32 | 0.843 |
| well, z_c = 5000 | 0.01 | 2056.3 | +46.7 | 68.46 | 0.879 |
| well, z_c = 5000 | 0.02 | 2231.8 | +222 | 68.48 | 0.947 |
| ΛCDM + SH0ES | — | 2028.5 | 0 | 68.70 | 0.804 |
| well, z_c = 5000, free Δω + SH0ES | 0.0015 | 2026.9 | −1.6 | 68.71 | 0.815 |
| well, z_c = 2000, free Δω + SH0ES | 0.0012 | 2025.8 | −2.7 | 68.89 | 0.811 |
| bump V > 0, z_c = 2·10⁴ | −0.003 | 2011.1 | +1.4 | 68.30 | 0.805 |
| bump V > 0, z_c = 2·10⁴ | −0.006 | 2012.8 | +3.2 | 68.27 | 0.799 |

Δχ² relative to ΛCDM, or to ΛCDM + SH0ES for the lines with SH0ES.

- **The degradation comes from the CMB.** Its share of χ² goes from 591 to 815 for Δω = 0.02, while BAO and SN barely move. The potential wells left by the vanished matter modify the acoustic peaks and CMB lensing.
- **The gain with SH0ES is not significant.** The fit brings Δω back to about 10⁻³, and the χ² gain (−1.6 to −2.7) is paid with one extra parameter. The tension with SH0ES stays at about 4σ.
- **Limits of the test.** plik-lite rather than the full Planck likelihood; ACT and SPT not included; s fixed; profiles in Δω rather than an MCMC. None of these can overturn Δχ² = +47 at Δω = 0.01 while the effect on H₀ is zero.
- **The H₀–S₈ lock does not depend on the chosen profile.** It follows only from δV = 0, that is from φ being the clock. Escaping it requires V to depend on something other than proper time, such as V(φ, □φ). But this brings back the sound speed and the instabilities already excluded (`03_higgs_weyl_G.md`), or a second field.

## References

- Cai & Wang, "The Hubble tension: A decade review", arXiv:2606.20434
- Riess et al. (SH0ES + JWST), arXiv:2509.01667; H0DN, arXiv:2510.23823
- Freedman et al. (CCHP), arXiv:2408.06153
- SPT-3G D1, Camphuis et al., arXiv:2506.20707; SPT-3G D1 AEDE, arXiv:2507.23355
- "Impact of ACT DR6 and DESI DR2 for Early Dark Energy", arXiv:2505.08051
- Peng, Jiang, Wang & Piao, "Testing n_s = 1 in light of the latest ACT and SPT data", arXiv:2509.11902 (AdS-EDE)
- Varying m_e, arXiv:2508.09025; modified recombination, arXiv:2406.10202
- Mimetic review 2026, arXiv:2602.14082; Chamseddine, Mukhanov & Vikman, arXiv:1403.3961
