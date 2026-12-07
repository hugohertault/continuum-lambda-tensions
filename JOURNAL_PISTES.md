# Journal de toutes les pistes testées : horloge sombre mimétique et tensions (H₀, S₈)

Référence pour le futur papier « continuum λ + tensions » et pour le repo. Ce fichier tient lieu de mémoire du projet : chaque piste est listée avec son verdict, ses chiffres clés et l'endroit où se trouvent les codes.
Racine : `continuum-lambda/mimetique/`. Dernière mise à jour : 7 décembre 2026.

## Données et outils communs

- **Données** :
  - CMB : priors compressés Planck 2018 (premières passes), puis Planck plik-lite (planck-lite-py), puis P-ACT (ACT DR6 CMB-only `dr6_data_cmbonly.fits` + Planck plik-lite coupé).
  - BAO : DESI DR2. SN : Pantheon+.
  - SH0ES : 73.04 ± 1.04. BBN : prior sur δm_e.
- **Code Boltzmann** : CLASS v3, avec patches maison (fluide mimétique, puits, G(z), m_e(z) en fonction de I, création de poussière VCREA).
- **Mesure de tension** : Q_DMAP = √(χ²_avec SH0ES − χ²_sans).

## Chronologie des pistes

| # | Piste | Verdict | Chiffres clés | Dossier / fichiers |
|---|---|---|---|---|
| 1 | Potentiel tardif libre (4 nœuds) et w0wa | ✗ plafond tardif | H₀ ≤ 69.2 avec SH0ES (3.7σ) | `tensions/h0_late.py`, `RAPPORT.md` §A |
| 2 | Bosse mimétique précoce V > 0 | ✗ rend l'énergie à la matière noire | H₀ ≈ 68.2–68.4 | `tensions/h0_early.py`, §B |
| 3 | Terme γ(□φ)² (vitesse du son) pour S₈ | ✗ exclu par Lyman-α | S₈ = 0.79 exige γ ≈ 3·10⁻⁷ ; limite γ ≲ 10⁻⁹ | `tensions/cs_s8.py`, §C |
| 4 | Puits V < 0 (analogue AdS-EDE) | ✗ verrou H₀–S₈ | 73 avec priors compressés (artefact) ; CLASS : H₀ ≤ 68.5, S₈ jusqu'à 0.95 | `tensions/puits-negatif/` |
| 5 | Bosse précoce pour baisser S₈ (CLASS) | ✗ effet trop faible | S₈ 0.812 → 0.799, Δχ² = +3.2 | `puits-negatif/s8_bump.py` |
| 6 | Portail de Higgs, m_e couplé à la densité ou à R | ✗ nuages moléculaires à z = 0.89 | R local ≈ R cosmique(z = 1100) | `higgs/REGLAGES_FINS.md`, `ECRANTAGE_COURBURE.md` |
| 7 | Écrantage (caméléon, symétron, Vainshtein), m_e(□φ) | ✗ énergie du vide aggravée (γ_eff ~ 10²⁰–10⁴⁴) | — | `higgs/ECRANTAGE_COURBURE.md`, `symetron/` |
| 8 | Couplage F(φ)R, G variable (approximé) | ~ | H₀ = 69.6, 2.6σ (CMB approximé) | `higgs/FPHI_R.md` |
| 9 | G variable dans CLASS complet | ✗ | H₀ = 68.5 (69.2 avec SH0ES), 4.0σ ; +1 % de G coûte Δχ² = +5.3 | `tensions/mecanismes/prof_G.py`, `RAPPORT.md` §3 |
| 10 | Deuxième loi dI/dt ≥ 0 ⇔ q non croissant | ✓ outil d'exclusion | EDE f < 0.04–0.05 ; w → 1 f < 0.025 ; puits Δω < 0.012–0.017 | `mecanismes/q_law.py`, `q_crit.py`, `q_w0wa.py` |
| 11 | **m_e(I) saturant**, global, n = 1/2, + BBN | **✓ meilleure piste** | Planck : 69.14 → 69.82, 3.4σ ; P-ACT : 69.01 → 69.93, 3.4σ | `mecanismes/ME_SATURATION.md`, `fits_bbn.py`, `fits_pact.py` |
| 12 | m_e(I) local (10I = 3R/(□φ)²) | ✗ rallume l'effet dans les vides à z ≈ 3 (Lyman-α) | — | `ME_SATURATION.md` §3 |
| 13 | m_e(I) avec n = 1 | ✗ BBN | δ_BBN = 4.12 δ_* | `ME_SATURATION.md` §5 |
| 14 | m_e + courbure Ω_k | ✗ aucun gain | 69.07 | `fits_x.py` |
| 15 | w0wa + m_e(I) + BBN (modèle complet) | ✓ compatible, sans gain sur H₀ | Planck : 68.04 → 69.59, 4.0σ ; P-ACT : 4.1σ ; deuxième loi OK | `fits_full.jsonl`, `fits_pact.jsonl` |
| 16 | Diffusion sombre, échange d'impulsion pour S₈ | ✗ interdit (∂V ∥ u) | — | `mecanismes/RAPPORT.md` §5 |
| 17 | Fluctuations sous-horizon de I | ✗ (papier 2 : équilibre à l'échelle de l'horizon seulement) | — | `RAPPORT.md` §6 |
| 18 | Revue de littérature 2025–2026 (ΛsCDM, Λ négatif, m_e libre, PMF, N_eff, S₈) | aucune propriété nouvelle compatible | plafond post-DESI ≈ 69.5 pour toutes les solutions précoces | `mecanismes/REVUE_PROPRIETE.md` |
| 19 | V cède de la poussière après la recombinaison (VCREA) | ✗ anti-H₀ | deuxième loi : D ≤ 8 % à z_t = 300 ; fits : D → 0 ; D = 3 % coûte Δχ² ≈ +15 | `class_vcrea.patch`, `fits_crea.py`, `prof_crea.py`, `q_transfer2.py` |
| 20 | MCMC finale (SPA + lensing PR4 + SPT-3G, HMcode) | ✓ confirme le plafond | m_e(I) + BBN : 68.97 ± 0.57, 3.4σ | `mecanismes/MCMC.md`, `mcmc_emu.py` |

## Résultats de référence pour le papier

| Données | Modèle | H₀ (sans SH0ES) | H₀ (avec SH0ES) | Tension |
|---|---|---|---|---|
| Planck-lite + DESI + Pantheon+ | ΛCDM | 68.30 | 68.70 | 4.3σ |
| idem | m_e(I) + BBN | 69.14 | 69.82 | 3.4σ |
| P-ACT + DESI + Pantheon+ | ΛCDM | 68.34 | 68.62 | 4.4σ |
| idem | m_e(I) + BBN | 69.01 | 69.93 | 3.4σ |

Les χ² détaillés sont dans `ME_SATURATION.md` §4–5 ter et dans `mecanismes/RAPPORT.md` §7.

## Résultats structurels (le cœur conceptuel du papier)

1. **Verrou H₀–S₈** : δV = 0 sur les tranches φ = t. Tout échange V ↔ poussière modifie le fond sans toucher δ.
2. **Deuxième loi = q non croissant**. Elle exclut l'EDE et ses variantes indépendamment des données.
3. **I n'est défini qu'à l'échelle de l'horizon**. Toute propriété doit donc être globale.
4. **Prédiction** : plafond H₀ ≈ 69–70, et préférence DDE affaiblie si m_e(I) est présent.

## Consolidation en cours (avant le papier)

- [x] MCMC finale émulée et validée (`mecanismes/MCMC.md`), sur P-ACT + SPT-3G + lensing PR4 + lensing SPT-3G + DESI DR2 + Pantheon+, avec HMcode :
  - ΛCDM : 68.19 ± 0.24, 4.5σ ;
  - **m_e(I) + BBN : 68.97 ± 0.57, 3.4σ, δ_* = 0.53 ± 0.35 %** ;
  - w0wa + m_e(I) + BBN : 67.72 ± 0.72, 4.1σ, w0 = −0.85 ± 0.06.
- [x] Lensing Planck PR4 et SPT-3G D1 lite intégrés (`plens.py`, `spt.py`).
- [x] Lensing SPT-3G D1 (`spt_lens.py`) à la place d'ACT DR6, dont le fichier est illisible. Correction : lensing non linéaire (HMcode) partout.
- [x] δ_* : non dérivable dans les axiomes actuels ; le verrou est l'énergie de point zéro (`mecanismes/DELTA_STAR.md`).
