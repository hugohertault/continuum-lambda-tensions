# Can a new property of the field close the gap of the tensions?

Literature review (December 2026) confronted with the structural constraints of the mimetic clock.
See also `05_report.md` (map of mechanisms) and `05_me_saturation.md` (m_e(I)).

## 1. Starting point: where the gap stands

| Data | Model | H₀ (without → with SH0ES) | Tension |
|---|---|---|---|
| Planck-lite + DESI DR2 + Pantheon+ | ΛCDM | 68.30 → 68.70 | 4.3σ |
| same | m_e(I) + BBN | 69.14 → 69.82 | 3.4σ |
| same | w0wa + m_e(I) + BBN | 68.04 → 69.59 | 4.0σ |
| P-ACT + DESI DR2 + Pantheon+ | ΛCDM | 68.34 → 68.62 | 4.4σ |
| same | m_e(I) + BBN | 69.01 → 69.93 | 3.4σ |

The remaining gap is about 3.5 km/s/Mpc (69.5 against 73). For S₈ our field has done nothing so far: the H₀–S₈ lock (δV = 0 on the slices φ = t) prevents any momentum exchange.

## 2. Specification: what the field allows and forbids

Any "new" property must respect what the three papers have fixed.

1. **φ = t, V(φ) depends only on proper time.** δV = 0 on the synchronous slices, and ∂V is parallel to u. Consequence: no momentum transfer to matter, hence no dark scattering and no fifth force below the horizon.
2. **Second law dI/dt ≥ 0, i.e. q non-increasing** (I = (1−q)/5). It forbids any phase in which the expansion decelerates again.
3. **I has no sub-horizon fluctuations** (paper 2). No property can therefore be local. §3 of `05_me_saturation.md` also shows that a local version relights the effects in voids.
4. **Closure I = (1−3w_tot)/10.** Any dependence on I is a dependence on the global w_tot, hence a known function of redshift once the background is fixed.

## 3. Review: candidates from the literature

| Candidate (2025–2026 literature) | What it gives | Verdict for our field |
|---|---|---|
| EDE / NEDE / AdS-EDE | H₀ ≈ 71–72 pre-DESI; tension ~2.5σ in the "H₀ world cup" (2607.13283) | **Forbidden**: the second law bounds f < 0.04–0.05 (n = 3) and f < 0.025 for w → 1 phases (`05_report.md` §2). |
| Sign-switching Λ (ΛsCDM, 2602.12347), CPL → −Λ (2602.21169) | H₀ ≈ 69, z† ≈ 3 | **Closed by DESI**: negative density forbidden in the DESI range. A negative V at z > 3 would also make q rise. |
| DE–DM dark scattering (2512.17684) | A_ds compatible with 0, S₈ increases (0.831) | **Impossible** (∂V parallel to u) and **useless** (wrong sign for S₈). |
| Varying m_e, free form (2606.06495) | 73 with P-ACT-L alone, but ≤ 69.5 with DESI | **Already exploited**: our m_e(I) sits at the post-DESI ceiling (69.1–69.9). |
| Varying G / early modified gravity (EMG) | 2.4–2.7σ | **Rejected** by full CLASS (+1 % on G costs Δχ² = +5.3). |
| Primordial magnetic fields (2503.09599) | inhomogeneous recombination, H₀ ≈ 70 | Outside the field, no link with I. |
| Extra dark radiation (N_eff) | disfavoured by ACT DR6 | Outside the field; the closure allows no free radiation. |
| S₈: 2026 review (2602.12238), KiDS-Legacy | tension 2–3σ, mostly systematic; KiDS-Legacy compatible with the CMB | The H₀–S₈ lock is no longer a major handicap. |

## 4. The H₀–Ω_m bottleneck: why all early solutions are capped

Two recent works (2606.06495 and "Deus ex H₀", 2608.07654) converge:
- with DESI BAO, an early solution (smaller r_d) pushes towards h·r_d ≈ 103 and Ω_m ≈ 0.285;
- supernovae want Ω_m ≈ 0.31;
- the conflict caps H₀ near 69.5 and weakens the DDE preference from 2.5σ to 1.3σ.

Our m_e(I) result is an exact instance: H₀ = 69.1, Ω_m decreases, χ²_SN increases.

**Apparent way out**: a late Ω_m larger than ω_c(recombination)/h². Matter would have to be **created after recombination**, about +6 % for H₀ = 71 and +13 % for H₀ = 73. §5.2 shows that this way out is closed: the created matter also shortens the distance to last scattering, which lowers h at fixed θ_*.

## 5. The candidate property: V releases dust after recombination

It is the only property that follows from the field without adding anything. In the mimetic sector, ε̇ + θε = −V̇: if V decreases, the energy goes to the mimetic dust. This is already in the equations (ρ = ε + V, p = −V). The only novelty is that V is transient around z_t ~ 100–1000.

Three distinctive properties:
1. **The created dust carries no δ.** V is homogeneous on the slices φ = t, so in synchronous gauge δ̇_c = −θ_m − Γ δ_c with Γ = d ln(εa³)/dτ. The pre-existing contrast is diluted. This **lowers S₈** without momentum exchange, so the lock is respected.
2. **Late Ω_m > ω_c,rec/h²**: exactly what the bottleneck of §4 asks for.
3. **No new degree of freedom**: the same V(t), with a different shape.

### 5.1 What the second law allows (`q_transfer2.py`, `q_transfer2.json`)

The model takes created dust C(a) = D·sig((ln a + ln(1+z_t))/s), with V reconstructed so that it vanishes today. We impose dq/d ln a ≤ 0 on 0.01 < z < 10⁵.

| z_t | s = 0.25 | s = 0.5 | s = 1 |
|---|---|---|---|
| 10 | 0.7 % | 2.4 % | 11 % |
| 30 | 0.3 % | 0.9 % | 3.1 % |
| 100 | 1.0 % | 2.6 % | 6.2 % |
| 300 | 2.9 % | 7.9 % | 20 % |
| 1000 | 9 % | 30 % | 122 % |

Note: a first version (`q_transfer.py`, not kept) gave creations > 100 %. This was an artefact: the tanh tail of V decays as a⁻²/ˢ, which creates dust at z < 1 that persists today as a fake Λ. The transient version corrects it.

**Reading.** The second law closes the window 10 < z < 100, where q is nearly flat. It leaves room just after recombination (z_t ≈ 300–1000), because q falls strongly there at the radiation → matter transition. At large s the creation spills over recombination and becomes a form of early V: the same problem as EDE. The clean case is therefore **z_t ≈ 300, s ≤ 0.5, D ≤ 8 %**.

### 5.2 CLASS test (`fits_crea.py`, VCREA patch in background.c and perturbations.c)

Raw effect, at fixed late ω_c, with D = 8 %: σ₈ goes from 0.825 to 0.753 and 100θ_s from 1.0422 to 1.0582 (lower early ω_c).

**At fixed early ω_c and θ_s, without m_e**: D = 5 % takes H₀ from 67.9 to 62.4 and Ω_m from 0.309 to 0.381. The direction is unambiguous: the matter added between z ≈ 300 and today raises H(z), hence shortens D_M(z_*). To keep θ_* = r_s/D_M, h must decrease. Late matter creation is therefore **anti-H₀**.

**Full fits** (Planck-lite + DESI DR2 + Pantheon+, D free in [0, 7.9 %], start D = 4 %):

| Fit | D at best point | χ² | Comment |
|---|---|---|---|
| creation alone | → 0 | 2017.4 (not converged) | goes back to ΛCDM (2009.6) |
| creation alone + SH0ES | → 0 | 2028.9 (not converged) | same |
| creation + m_e(I) + BBN | → 0 | 2009.3 | ≈ m_e(I) + BBN alone (2008.0) |
| creation + m_e(I) + BBN + SH0ES | → 0 | 2020.1 | ≈ 2019.7 without creation |

Even SH0ES does not pull D up. The fits were stopped once D ≈ 0 was reached (checkpoints in `fits_crea.jsonl`).

**Profile at fixed D** (m_e(I) + BBN free, `prof_crea.jsonl`, Nelder–Mead not converged, so χ² = upper bound):
- D = 3 %: χ² ≤ 2023.4, i.e. Δχ² ≈ +15. H₀ drops to 68.8 against 69.1. The cost is split between CMB (+7), BAO (+7) and BBN (m_e is pushed to +1.7 % to compensate).
- D = 7 %: χ² ≤ 2104.9, i.e. Δχ² > +90.

The effect on S₈ is real (σ₈ drops from 0.825 to 0.75 at D = 8 %), but Ω_m increases at the same time, so S₈ barely decreases at the best point (0.81).

## 6. Conclusion

**Short answer: no. No new property compatible with the structure of the field closes the gap.** The only intrinsic property not yet tested (V releasing dust after recombination) is allowed by the second law, but goes the wrong way for H₀ and is rejected by the data.

Final ranking:

| Direction | Status | H₀ (with SH0ES) | Tension |
|---|---|---|---|
| m_e(I), n = 1/2, + BBN | **best direction, kept** | 69.1 (69.8) | 3.4σ |
| w0wa + m_e(I) + BBN | compatible (second law OK) | 68.0 (69.6) | 4.0σ |
| Varying G | rejected by CLASS | 68.5 (69.2) | 4.0σ |
| EDE, w → 1 phases, mimetic well | forbidden by the second law | — | — |
| ΛsCDM, negative Λ | closed by DESI and the second law | — | — |
| Dark scattering, fifth force | forbidden (∂V ∥ u) | — | — |
| Dust created by V after recombination | allowed by the second law, **rejected by the data** (anti-H₀) | < 69.1 | — |

What this means for the programme:
1. **The framework makes a falsifiable prediction**: H₀ ≈ 69–70 at most, which coincides with the post-DESI ceiling found in the literature for all early solutions (2606.06495, 2608.07654). If the local distance ladder converges on 73, the framework is in 3.4σ tension. If it converges on 69–70 (as some TRGB and JAGB calibrations suggest), the framework is comfortable.
2. **Secondary prediction**: with m_e(I), the DESI DDE preference must weaken, since early solutions push Ω_m down and h·r_d up.
3. **S₈**: the H₀–S₈ lock is no longer a handicap. The S₈ tension has dropped to 2–3σ and is mostly systematic (KiDS-Legacy is compatible with the CMB).
4. **Directions still open, but outside the current structure**: the origin of δ_* (zero-point energy, `05_me_saturation.md` §6) and a non-locality of I beyond paper 2. Both would require changing the axioms rather than adding a property.

Files (in `passes/05_mechanisms_mcmc/`): `q_transfer2.py`/`.json` (second law), `fits_crea.py`, `prof_crea.py`, `fits_crea.jsonl`, `prof_crea.jsonl`; CLASS patch `class/class_vcrea.patch`.
