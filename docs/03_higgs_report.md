# Higgs portal with the mimetic boson: a solution for H₀?

Date: 5 December 2026.

## Verdict

**A Higgs portal can reduce the tension without solving it, and it costs an extreme fine-tuning.**
- **The only efficient mechanism** is to make the electron mass slightly larger at recombination, through the Higgs vacuum expectation value (vev). This is a known mechanism, and the best "simple" one for H₀. The full analysis ACT DR6 + Planck + DESI DR2 + Pantheon+ (arXiv:2508.09025) gives m_e/m_e0 = 1.0078 ± 0.0047 and **H₀ = 69.4 ± 0.7**. The tension with SH0ES goes from 5.4σ to **3.4σ**: it decreases, but remains.
- **In the mimetic framework** (φ = cosmic time), the portal g(φ)|H|² makes the Higgs a function of time. This framework has a real advantage: φ does not propagate, so **no fifth force and no new particle at the LHC**. An ordinary light scalar would be excluded by MICROSCOPE.
- **But** shifting the vev by 0.8 % changes the electroweak vacuum energy by 3.7·10⁶ GeV⁴, i.e. **2·10⁴⁴ times** the total density of the universe at recombination. The mimetic potential would have to cancel this energy to 1 part in 10⁴⁴, at every instant. This is the cosmological-constant problem in a time-dependent version.
- In addition, the variation must switch off before z ≈ 1: quasars impose |Δμ/μ| ≲ 4·10⁻⁷ at z = 0.89, and atomic clocks |μ̇/μ| ≲ 10⁻¹⁶ per year today. This introduces a second tuned function, with the time scale of recombination.
- **The other route, energy released at the electroweak transition, cannot work.** It happens at z ~ 10¹⁵, far too early to shorten the sound horizon (z ~ 10³–10⁴ would be needed). It would only leave dark radiation (ΔN_eff), which the mimetic field does not contain and Planck limits.

## 1. Construction

Mimetic action with portal:

  S ⊃ ∫ √−g [ λ(g^{μν}∂φ∂φ + 1) − V(φ) − g(φ)|H|² ] + S_SM

The constraint imposes φ = t, hence μ²_eff(t) = μ² − g(t), then v(t)² = μ²_eff/λ_H and m_f(t) = y_f v(t)/√2.

- **What varies**: m_e, m_μ, light quark masses, m_W, m_Z and G_F, all ∝ v. The proton changes very little, since its mass comes mostly from QCD. Hence δm_e/m_e ≈ δv/v and δμ/μ ≈ (1 − f_N) δv/v.
- **Effect on the CMB**: atomic energies are ∝ m_e, so 1 + z_* ∝ m_e. Recombination happens earlier, the sound horizon is shorter, and H₀ rises at fixed θ_*. On top of that, σ_T ∝ m_e⁻² (damping) and the peak heights, which only the full CMB captures.

## 2. Numerical test: what our compressed data can and cannot say

We added 1 + z_* ∝ m_e and 1 + z_drag ∝ m_e to our likelihood (`passes/03_higgs_portal/h0_me.py`, `like_k.py`).

| Model | H₀ without SH0ES | H₀ with SH0ES | δm_e/m_e (with SH0ES) | data χ² |
|---|---|---|---|---|
| ΛCDM | 68.3 | 68.5 | — | 1423.0 |
| ΛCDM + m_e | 83.8 (!) | 73.3 | +5.1 % | 1418.8 |
| ΛCDM + m_e + Ω_k | 65.1 | 73.0 | +4.4 % | 1416.0 |
| w0wa + m_e | 78.1 (!) | 73.1 | +5.7 % | 1412.0 |

Profile (ΛCDM + m_e, without SH0ES): each +1 % on m_e raises H₀ by about 1 km/s/Mpc, almost without χ² cost.

**These numbers are not reliable, and we do not keep them.** Our CMB distance priors (R, l_A, ω_b) see only geometry. They leave free the m_e–H₀–ω_c degeneracy (ω_c rises to 0.14–0.19), which the full CMB breaks through the damping tail and σ_T. The test only illustrates *why* the mechanism works (the degeneracy direction is the right one). The quantitative answer is that of the full analysis: δm_e/m_e = +0.78 ± 0.47 % and H₀ = 69.4 ± 0.7, i.e. **3.4σ from SH0ES**. With ACT alone + DESI, one gets +1.7 % and H₀ = 70.5 ± 0.9.

## 3. Constraints on the portal

| Constraint | Requirement | Mimetic portal | Ordinary light scalar |
|---|---|---|---|
| LHC, Higgs → invisible | BR < 0.107 (ATLAS 2023) | ✓ no φ particle | depends on the mass |
| LHC, Higgs–scalar mixing | signal strength μ ≈ 1 to ~6 % | ✓ no mixing (φ does not propagate) | sin²θ ≲ 0.1 |
| Fifth force, equivalence principle (MICROSCOPE) | electron coupling β ≲ 10⁻⁵ | ✓ no force, since φ = proper time; spatial variation ~ Φ × δ ~ 10⁻⁷ | ✗ a 1 % shift of v needs β ≫ 10⁻⁵ |
| Quasars (methanol, z = 0.89) | \|Δv/v\| ≲ 4·10⁻⁷ | to be imposed: g(t) must switch off between z ~ 1000 and z ~ 1 | same |
| Atomic clocks | \|μ̇/μ\| ≲ 1.1·10⁻¹⁶ /yr (Godun et al. 2014) | to be imposed: g'(t) ≈ 0 today | same |
| BBN | \|δv/v\| ≲ 1–2 % at z ~ 10⁹ | compatible if g stays small or switches on later | same |
| **Vacuum energy** | ΔV_H ≈ 4 δ V_EW = 3.7·10⁶ GeV⁴ against ρ(z_*) = 2·10⁻³⁸ GeV⁴ | ✗ compensation by V(φ) to 10⁻⁴⁴, at all times | ✗ same |

## 4. Balance

- **What the portal brings**: the only "single boson" route that moves H₀. The mimetic version elegantly escapes the LHC and fifth forces, because the boson is the clock of space-time and not a particle.
- **What it costs**:
  1. a function g(t) that switches on before recombination and off before z ~ 1, with a hand-tuned time scale;
  2. a compensation of the electroweak vacuum energy to 10⁻⁴⁴;
  3. a limited gain: the tension goes down to about 3.4σ (about 2σ with ACT alone), without disappearing.
- **State of the art**: consistent with the literature. A varying electron mass is among the best simple extensions for H₀, but none brings the tension below 2σ with the 2025–2026 data. The Higgs portal explains where the variation of m_e *could* come from, without removing its two fine-tunings.

## Verified references

- "Constraints on the varying electron mass and early dark energy in light of ACT DR6 and DESI DR2", arXiv:2508.09025
- ATLAS Collaboration, "Combination of searches for invisible decays of the Higgs boson", PLB (2023), arXiv:2301.10731 (BR < 0.107)
- Godun et al., PRL 113, 210801 (2014), arXiv:1407.0164 (μ̇/μ = 0.2(1.1)·10⁻¹⁶ /yr)
- SH0ES 73.04 ± 1.04 (2022); 73.17 used by arXiv:2508.09025
