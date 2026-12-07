# Mimetic field and the cosmological tensions: H₀ and S₈

Date: 5 December 2026. Data: DESI DR2 BAO + Pantheon+ + Planck 2018 CMB priors (ΛCDM χ² = 1422.03), plus SH0ES H₀ = 73.04 ± 1.04 km/s/Mpc (Riess et al. 2022; the 2025 JWST update gives 73.49 ± 0.93).

## Verdict

**The mimetic boson explains the dark sector well, but neither the Hubble tension nor a lower S₈.** The reason is structural:
- **H₀**: the mimetic fluid always has a pressure between −ρ and 0 (p = −V, with ε ≥ 0). It can therefore never dilute *faster* than radiation, which is essential for an "early dark energy" that shortens the sound horizon. An early mimetic phase returns its energy to the dark matter instead of making it disappear. Result: H₀ ≤ 68.4 even with SH0ES imposed. Late potentials, as free as one likes, are capped at H₀ = 69.2 (3.7σ from SH0ES).
- **S₈**: the γ(□φ)² term does give a sound speed that slows growth. But reaching S₈ = 0.79 (DES Y6) requires γ ≈ 3·10⁻⁷. This erases 99 % of the power at k ≥ 3 h/Mpc, which the Lyman-α forest excludes. The term also makes the model unstable (ghost or gradient instability).
- **2026 context**: the S₈ tension has shrunk. KiDS-Legacy (0.815) agrees with Planck, and DES Y6 (0.789 ± 0.012) is at 2.6σ. The H₀ tension persists: 72.7 ± 0.4 for the combined distance ladders, against about 69.4 for measurements independent of the sound horizon (Pantos & Perivolaropoulos 2026).

## A. Free late potential + SH0ES

The mimetic field with a free potential can reproduce *any* late H(z). We therefore represent it by the most general testable form: a free dark-energy density at 4 nodes (z = 0.5, 1, 1.5, 2.5), as well as by w0wa. Code: `passes/01_mimetic_late_early/h0_late.py`.

| Model | H₀ without SH0ES | H₀ with SH0ES | data χ² (with SH0ES) | Remaining tension |
|---|---|---|---|---|
| ΛCDM | 68.31 | 68.54 | 1423.0 | 4.3σ |
| w0wa | 67.76 | 69.10 | 1418.4 | 3.8σ |
| free mimetic (4 nodes) | 67.83 | **69.17** | 1416.2 | **3.7σ** |

This is a known, model-independent result: supernovae fix the shape of D_L(z), BAO fix H₀·r_s, and the CMB fixes r_s. No late modification can raise H₀ beyond about 69 without reducing r_s.

## B. Early mimetic phase

We add a bump of V(φ) around z_c (with a fraction f of the total density and a width s in ln a). The solution is exact in ln a:

  ε a³ = ω_c,early − ∫ a³ (dV/d ln a) d ln a,  net balance Δω_c = 3 ∫ a³ V d ln a > 0

The energy of the bump ends up in the dark matter. For the total density of the dark sector, d(ε + V)/d ln a = −3ε: the bump **does not add** energy, it only slows the dilution. This is the opposite of axion-like early dark energy, which adds about 10 % of energy and then disappears as a⁻⁶. Code: `h0_early.py`.

| z_c | H₀ without SH0ES | H₀ with SH0ES | f | ω_c early → late | data χ² (with SH0ES) |
|---|---|---|---|---|---|
| 1500 | 67.75 | 68.39 | 0.012 | 0.117 → 0.118 | 1423.3 |
| 3500 | 68.01 | 68.25 | 0.041 | 0.113 → 0.118 | 1423.3 |
| 8000 | 67.32 | 68.20 | 0.082 | 0.103 → 0.118 | 1423.2 |

The early mimetic phase does no better than ΛCDM: H₀ ≈ 68.2–68.4 with SH0ES. The fit pushes the width to its minimum, which means the data prefer that nothing happens. For comparison, axion-like early dark energy reaches H₀ = 71.0 ± 1.1 with ACT DR6 + Planck + DESI DR2 (arXiv:2505.08051).

**Limitation**: the CMB distance priors assume standard early physics. This test is indicative. The negative result is nevertheless robust, since it follows from the equation of state (w_dark ≤ 0) and not from the details of the likelihood.

## C. The γ(□φ)² term and S₈

The sound speed of the mimetic dust is c_s² = γ/(2 − 3γ) (Chamseddine, Mukhanov, Vikman 2014, eq. 82). We compute the growth for each k (dust with pressure, baryons without), then σ₈ with the Eisenstein–Hu spectrum. Code: `cs_s8.py`.

| γ | c_s / c | S₈ | P/P_ΛCDM at z = 3, k = 1 / 3 / 5 / 10 h/Mpc |
|---|---|---|---|
| 0 | 0 | 0.817 | 1 / 1 / 1 / 1 |
| 10⁻⁹ | 2·10⁻⁵ | 0.817 | 1.00 / 0.99 / 0.96 / 0.85 |
| 10⁻⁸ | 7·10⁻⁵ | 0.816 | 0.98 / 0.86 / 0.66 / 0.17 |
| 10⁻⁷ | 2·10⁻⁴ | 0.806 | 0.85 / 0.21 / 0.01 / 0.004 |
| **3·10⁻⁷** | 4·10⁻⁴ | **0.786 (≈ DES Y6)** | **0.60 / 0.008 / 0.006 / 0.001** |
| 10⁻⁶ | 7·10⁻⁴ | 0.729 | 0.17 / 0.005 / 0.002 / 0.001 |

A Jeans pressure cuts the small scales first. To lower σ₈ by 3 %, it must erase almost all structure at k ≳ 2 h/Mpc, whereas the Lyman-α forest at z ≈ 2–4 requires the power to be kept to better than a few tens of percent up to k ~ 10 h/Mpc. γ is therefore limited to about 10⁻⁹, and the effect on S₈ then vanishes. Lowering S₈ without touching small scales would instead require a *late, large-scale* suppression. The DESI-fitted mimetic model does not produce it: δρ is identical to ΛCDM within 0–2 %.

## Balance sheet of the mimetic boson

| Goal | Status |
|---|---|
| Space-time: conformal mode = field | ✓ by construction (g = (g̃^{αβ}∂φ∂φ) g̃) |
| Dark matter | ✓ like cold dark matter, with a caustic problem in haloes |
| DESI dark energy | ✓ exactly, without instability, but the value of Λ is put into the potential |
| Growth (fσ₈, lensing, clusters) | ✓ identical to w0wa; signature of about −3 % in clusters |
| S₈ tension | ✗ (γ term excluded by Lyman-α; tension otherwise reduced in 2026) |
| H₀ tension | ✗ (w_dark ≤ 0 forbids early dark energy; late-time capped at 69.2) |

Going further on H₀ would need a *second* early ingredient with positive pressure (w > 1/3), which the pure mimetic field does not contain: the kinetic phase of an axion-like field, interacting extra neutrinos, or a varying electron mass. One would then leave the "single boson" idea. This is the honest conclusion at this stage.

## Verified references

- Riess et al. 2022 (SH0ES, 73.04 ± 1.04); JWST 2025 value 73.49 ± 0.93 quoted by Pantos & Perivolaropoulos, arXiv:2601.00650
- DES Collaboration, "Year 6 results: galaxy clustering and weak lensing", arXiv:2601.14559 (S₈ = 0.789 ± 0.012; 2.6σ)
- Wright et al., KiDS-Legacy, arXiv:2503.19441 (S₈ = 0.815)
- "Impact of ACT DR6 and DESI DR2 for Early Dark Energy and the Hubble tension", arXiv:2505.08051
- Chamseddine, Mukhanov, Vikman, "Cosmology with mimetic matter", JCAP 06 (2014) 017, arXiv:1403.3961 (eqs. 77 and 82)
