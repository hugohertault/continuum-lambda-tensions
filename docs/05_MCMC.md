# MCMC : ΛCDM, m_e(I) + BBN, w0wa + m_e(I) + BBN

Date : 7 décembre 2026. Point 1 et point 2 (lensing, SPT-3G) de la consolidation avant le papier.

## Résultats finaux (version de référence pour le papier)

Données : P-ACT + SPT-3G D1 T&E + **lensing Planck PR4 + lensing SPT-3G D1** + DESI DR2 + Pantheon+, avec **lensing non linéaire (HMcode)**.

| Modèle | H₀ | H₀ validé | H₀ avec SH0ES | S₈ | χ²_min | Tension |
|---|---|---|---|---|---|---|
| ΛCDM | 68.19 ± 0.24 | 68.23 ± 0.24 | 68.45 ± 0.23 | 0.819 ± 0.006 | 1989.7 | **4.5σ** |
| **m_e(I) + BBN** | **68.97 ± 0.57** | 68.93 ± 0.56 | 69.93 ± 0.51 | 0.821 ± 0.007 | 1987.5 | **3.4σ** |
| w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 67.72 ± 0.77 | 69.53 ± 0.63 | 0.828 ± 0.007 | 1979.8 | 4.1σ |

Paramètres clés :
- m_e(I) + BBN : **δ_* = +0.53 ± 0.35 %** (1.5σ de zéro), ω_c = 0.1194 ± 0.0012.
- Modèle complet : δ_* = +0.11 ± 0.45 %, **w0 = −0.85 ± 0.06, wa = −0.54 ± 0.22**.
- Préférence par les données : m_e(I) gagne Δχ² = −2.2 sur ΛCDM, et w0wa encore −7.7.

Validation : taille effective de 158 à 160 sur 160 ; rms du résidu de χ² entre 0.03 et 0.26. Pour les tensions, les métriques gaussienne et Q_DMAP concordent à 0.07σ près. Fichiers : `chains/*_sptlens_nl*`, `chains/tensions_pact_lens_spt_sptlens_nl.json`.

**Pourquoi ces chiffres remplacent ceux du tableau plus bas.**
- La première série utilisait un spectre de lensing **linéaire**. C'est sans effet pour Planck PR4 (L ≤ 400), mais faux de 20 à 50 % aux L > 1000 mesurés par SPT. Avec le lensing SPT-3G, le χ² passait de 29 (linéaire) à 13.9 (HMcode) pour 17 points.
- Le lensing SPT-3G est implémenté dans `spt_lens.py`, d'après le dépôt officiel spt_candl_data, variante GMV « withcmb » :
  - covariance noCMBmarg, correction de Hartlap ;
  - émulateur de systématiques réévalué en numpy ;
  - avant-plans marginalisés analytiquement ;
  - Tcal et Ecal liés au SPT primaire.
- Les conclusions ne changent pas. H₀ baisse de 0.2 pour m_e(I) et δ_* passe de 0.73 % à 0.53 %, parce que le lensing SPT favorise un ω_c légèrement plus bas.

---

## Première série (lensing linéaire, sans lensing SPT) — conservée pour mémoire

## Données

- **CMB** : ACT DR6 CMB-only + Planck plik-lite coupé (TT ℓ ≤ 1000, TE/EE ℓ ≤ 600), c'est-à-dire P-ACT. On y ajoute **SPT-3G D1 T&E « SPTlite »** (Camphuis et al. 2025, réimplémenté dans `spt.py`, avec Tcal ~ N(1, 0.0036) et Ecal profilés). Cela correspond à la combinaison « SPA » de la littérature.
- **Lensing CMB** : **Planck PR4** (Carron et al. 2022), version marginalisée sur le CMB, réimplémentée dans `plens.py`. Le lensing ACT DR6 est en attente du fichier de données (serveur NASA inaccessible d'ici).
- **BAO** : DESI DR2. **SN** : Pantheon+. **τ** : prior 0.0544 ± 0.0073. **BBN** : prior sur m_e (facteur 2.03, n = 1/2).
- **SH0ES** (73.04 ± 1.04) : seulement dans les chaînes « avec SH0ES ».

## Méthode (`mcmc_emu.py`, `post_mcmc.py`)

1. **Plan d'expérience** : 570 à 1150 points selon la dimension, évalués exactement avec CLASS. Deux tours : une gaussienne autour du meilleur ajustement, puis la covariance estimée.
2. **Émulateur** : polynôme de degré 3 ajusté sur χ², H₀, S₈ et r_d. Le résidu rms sur χ² vaut 0.04 à 0.11 dans la région utile.
3. **emcee sur l'émulateur** : 32 à 36 marcheurs, 12 000 pas, temps d'autocorrélation de 75 à 110 pas.
4. **Validation** : 160 points du postérieur sont réévalués exactement avec CLASS, puis repondérés par importance. La taille effective vaut 158–160 sur 160 et l'écart moyen sur χ² est inférieur à 0.03, donc l'émulateur est fidèle. Les H₀ repondérés sont donnés dans la colonne « validé ».

Tension : gaussienne (73.04 − H₀)/√(σ² + 1.04²), et Q_DMAP = √(χ²_min avec SH0ES − χ²_min sans). Les deux concordent à 0.06σ près.

### Résultats (P-ACT + SPT-3G + lensing PR4 + DESI DR2 + Pantheon+, lensing linéaire)

| Modèle | H₀ | H₀ validé | H₀ avec SH0ES | S₈ | χ²_min | Tension |
|---|---|---|---|---|---|---|
| ΛCDM | 68.11 ± 0.25 | 68.07 ± 0.24 | 68.39 ± 0.24 | 0.824 ± 0.007 | 1978.0 | **4.6σ** |
| **m_e(I) + BBN** | **69.14 ± 0.58** | 69.17 ± 0.59 | 70.06 ± 0.51 | 0.829 ± 0.008 | 1974.1 | **3.3σ** |
| w0wa + m_e(I) + BBN | 67.87 ± 0.70 | 67.88 ± 0.75 | 69.63 ± 0.62 | 0.837 ± 0.008 | 1965.7 | 4.0σ |

Paramètres clés :
- m_e(I) + BBN : **δ_* = m_e − 1 = +0.73 ± 0.36 %** (2.0σ de zéro), ω_c = 0.1203 ± 0.0013, n_s = 0.971 ± 0.003.
- Modèle complet : δ_* = +0.25 ± 0.45 %, **w0 = −0.84 ± 0.06, wa = −0.59 ± 0.22**.
- Préférence par les données : m_e(I) gagne Δχ² = −3.9 sur ΛCDM (1 paramètre de plus). w0wa gagne encore Δχ² = −8.4 sur m_e(I) seul (2 paramètres de plus).

## Lecture

1. **Les meilleurs ajustements sont confirmés par des postérieurs propres.**
   - m_e(I) + BBN donne H₀ = 69.1 ± 0.6. La tension passe de 4.6σ à 3.3σ.
   - Le plafond prédit par le cadre (69–70) est exactement ce que l'on observe. Même avec SH0ES imposé, H₀ ne dépasse pas 70.1 ± 0.5.
2. **SPT-3G et le lensing PR4 ne changent pas le tableau.** Par rapport aux ajustements P-ACT précédents, H₀ reste à 69.0–69.1. La barre d'erreur est maintenant de ±0.6.
3. **La concurrence prédite entre m_e et l'énergie noire dynamique se voit.** Quand w0wa est libéré, δ_* chute de 0.73 % à 0.25 % et H₀ retombe à 67.9.
   - C'est la manifestation du goulot H₀–Ω_m de la littérature : DESI + SN préfèrent l'énergie noire dynamique, qui préfère un H₀ bas.
   - La préférence DDE reste nette : w0 est à environ 2.9σ de −1.
   - Les deux signaux (H₀ haut via m_e, DDE via w0wa) ne s'additionnent pas. C'est une prédiction testable du cadre pour DESI DR3.
4. **S₈** : 0.82–0.84 dans les trois modèles. Le verrou H₀–S₈ empêche le cadre de le baisser. C'est compatible avec KiDS-Legacy et à environ 2σ de DES Y6.

## Fichiers

- `chains/` : chaînes émulées (npz), résumés (`summary_*.json`), tensions (`tensions_pact_lens_spt.json`).
- `plens.py` + `data_pr4/` : lensing Planck PR4 (copie des fichiers du dépôt carronj/planck_PR4_lensing).
- `spt.py` + `data_spt3g/` : SPT-3G D1 lite (copie du dépôt SouthPoleTelescope/spt_candl_data).
- Les caches d'évaluations exactes sont dans `/tmp/fit/mcmc_cache_*.jsonl` (temporaires). Ils sont à copier dans le repo au moment de le construire.

## Reste à faire

- Lensing ACT DR6 : le fichier téléchargé par Hugo est illisible, et le lensing SPT-3G le remplace. On pourra l'ajouter plus tard si on obtient une copie saine.
- Optionnel : chaîne MH courte avec CLASS exact pour le modèle m_e(I) + BBN, comme contrôle indépendant de l'émulateur. La validation par importance le rend peu nécessaire.
