# continuum-lambda-tensions

Horloge sombre mimétique (φ = t, saturation d'intrication I) face aux tensions cosmologiques **H₀** et **S₈**. Ce dépôt réunit les codes, les patches CLASS, les vraisemblances, les chaînes, les figures et le journal complet des 20 pistes testées.

Il accompagne le papier [*The dark clock and the cosmological tensions*](paper/dark_clock_tensions.pdf) (source LaTeX et figures dans `paper/`, figures régénérables avec `python3 paper/make_paper_figures.py`). Licence MIT.

---

## 1. Résultat en une figure

![H₀ par modèle](figures/fig1_H0_modeles.png)

**Données** :
- CMB : ACT DR6 + Planck plik-lite (P-ACT) et SPT-3G D1 T&E ;
- lensing CMB : Planck PR4 et SPT-3G D1, avec HMcode ;
- BAO : DESI DR2 ; supernovae : Pantheon+.

Les postérieurs viennent de MCMC émulées et validées (§5).

| Modèle | H₀ (km/s/Mpc) | H₀ avec SH0ES | S₈ | χ²_min | Tension (gaussienne / Q_DMAP) |
|---|---|---|---|---|---|
| ΛCDM | 68.19 ± 0.24 | 68.45 ± 0.23 | 0.819 ± 0.006 | 1989.7 | 4.5σ / 4.5σ |
| **m_e(I) + BBN** | **68.97 ± 0.57** | 69.93 ± 0.51 | 0.821 ± 0.007 | 1987.5 | **3.5σ / 3.4σ** |
| w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 69.53 ± 0.63 | 0.828 ± 0.007 | 1979.8 | 4.1σ / 4.2σ |

Paramètres :
- **m_e(I) + BBN** : δ_* = Δm_e/m_e(recombinaison) = **+0.53 ± 0.35 %**, ω_c = 0.1194 ± 0.0012.
- **Modèle complet** : δ_* = +0.11 ± 0.45 %, **w0 = −0.85 ± 0.06, wa = −0.54 ± 0.22**.

**Ce qu'il faut retenir**
1. Les contraintes structurelles du cadre excluent la plupart des solutions connues de la tension de Hubble.
   - La **deuxième loi** dI/dt ≥ 0 équivaut à « q non croissant ».
   - Le **verrou H₀–S₈** vient de δV = 0 sur les tranches φ = t.
   - L'**absence de fluctuations sous-horizon de I** interdit toute version locale.
2. La seule piste qui survit est une masse de l'électron qui suit I : m_e = 1 + δ_*·(X/X_*)^½, avec X = max(0, 3w_tot). Elle s'éteint d'elle-même à z = 11.3.
3. Elle réduit la tension de 4.5σ à 3.4σ et **plafonne H₀ à 69–70**, même en imposant SH0ES. C'est une prédiction falsifiable.
4. L'énergie noire dynamique préférée par DESI **absorbe** l'effet m_e : les deux signaux ne s'additionnent pas. C'est testable avec DESI DR3.

## 2. Postérieurs

![Postérieurs](figures/fig2_posterieurs.png)

À gauche, les postérieurs de H₀ sans SH0ES. À droite, la corrélation H₀–δ_* dans le modèle m_e(I) + BBN : chaque +0.5 % sur m_e vaut environ +0.8 km/s/Mpc.

![w0–wa](figures/fig3_w0wa.png)

Dans le modèle complet, la préférence pour l'énergie noire dynamique reste nette : w0 est à environ 2.7σ de −1.

## 3. Toutes les pistes testées

![Mécanismes](figures/fig4_mecanismes.png)

Le détail des 20 pistes (verdict, chiffres et fichiers) est dans [`JOURNAL_PISTES.md`](JOURNAL_PISTES.md). Résumé par étape :

### Passe 01 : mimétique pur, tardif et précoce (priors CMB compressés)

| Modèle | H₀ sans SH0ES | H₀ avec SH0ES | Verdict |
|---|---|---|---|
| ΛCDM | 68.31 | 68.54 | référence (4.3σ) |
| w0wa | 67.76 | 69.10 | 3.8σ |
| Potentiel tardif libre (4 nœuds) | 67.83 | 69.17 | plafond tardif : 3.7σ |
| Bosse précoce, z_c = 1500 / 3500 / 8000 | 67.75 / 68.01 / 67.32 | 68.39 / 68.25 / 68.20 | l'énergie retourne à la matière noire |

Le terme γ(□φ)² ne peut pas servir pour S₈ : atteindre S₈ = 0.786 demande γ = 3·10⁻⁷, ce qui efface 99 % de la puissance à k ≥ 3 h/Mpc et est exclu par Lyman-α (γ ≲ 10⁻⁹).
Détails : `docs/01_mimetique_H0_S8.md`.

### Passe 02 : puits V < 0, analogue AdS-EDE (CLASS complet, Planck-lite + DESI + Pantheon+)

| Modèle | H₀ | χ² | S₈ |
|---|---|---|---|
| ΛCDM | 68.30 | 2009.6 | 0.812 |
| Puits Δω = 0.002 / 0.005 / 0.01 / 0.02 (z_c = 5000) | 68.38 / 68.32 / 68.46 / 68.48 | 2008.7 / 2017.0 / 2056.3 / 2231.8 | 0.823 / 0.843 / 0.879 / 0.947 |
| Puits libre + SH0ES (z_c = 5000 / 2000) | 68.71 / 68.89 | Δω → 0.0015 / 0.0012 | 0.815 / 0.811 |
| Bosse Δω = −0.006 (z_c = 20 000) | 68.27 | 2012.8 | 0.799 |

C'est le **verrou H₀–S₈** : la matière noire qui disparaît dans V laisse ses puits de potentiel derrière elle. Les valeurs de 73 obtenues avec les priors compressés étaient un artefact.
Détails : `docs/02_puits_negatif.md`.

### Passe 03 : portail de Higgs, écrantage, F(φ)R

- **m_e couplé à la densité ou à R** : réfuté par les nuages moléculaires à z = 0.89.
- **Écrantage** (caméléon, symétron, Vainshtein) et **m_e(□φ)** : l'énergie du vide est aggravée, avec γ_eff ~ 10²⁰–10⁴⁴.
- **F(φ)R avec CMB approximé** : H₀ = 69.6 ± 0.8 (2.6σ). En CLASS complet, G variable donne 68.52 (69.18 avec SH0ES) ; +1 % sur G coûte Δχ² = +5.3.

Détails : `docs/03_higgs_*.md`.

### Passe 04 : symétron porté par le mode conforme

Échec structurel par trois voies indépendantes. Détails : `docs/04_symetron.md`.

### Passe 05 : deuxième loi, m_e(I), P-ACT, création de poussière

| Données | Modèle | H₀ | H₀ avec SH0ES | Tension |
|---|---|---|---|---|
| Planck-lite + DESI + Pantheon+ | ΛCDM | 68.30 | 68.70 | 4.3σ |
| idem | G variable | 68.52 | 69.18 | 4.0σ |
| idem | m_e(I) + BBN (n = ½) | 69.14 | 69.82 | 3.4σ |
| idem | w0wa | 67.66 | 68.99 | 4.5σ |
| idem | w0wa + m_e(I) + BBN | 68.04 | 69.59 | 4.0σ |
| P-ACT + DESI + Pantheon+ | ΛCDM | 68.34 | 68.62 | 4.4σ |
| idem | m_e(I) + BBN | 69.01 | 69.93 | 3.4σ |
| idem | w0wa + m_e(I) + BBN | 67.81 | 69.58 | 4.1σ |

- **Deuxième loi** : elle exclut l'EDE au-delà de f = 0.04–0.05, les phases w → 1 au-delà de f = 0.025, et le puits au-delà de Δω ≈ 0.015.
- **m_e(I) avec n = 1** : exclu par la BBN.
- **Version locale de m_e(I)** : exclue, car elle rallume l'effet dans les vides à z ≈ 3.
- **Poussière créée par V après la recombinaison** : la deuxième loi l'autorise, à environ 8 % pour z_t = 300 (figure ci-dessous). Mais elle fait **baisser** H₀, et les fits la ramènent à 0.

Détails : `docs/05_RAPPORT.md`, `docs/05_ME_SATURATION.md`, `docs/05_REVUE_PROPRIETE.md`.

![Deuxième loi](figures/fig5_deuxieme_loi.png)

### Question théorique ouverte : l'amplitude δ_*

Le cadre fixe la forme du couplage : exposant ½, extinction à z = 11.3, rapport BBN de 2.03. Il ne fixe pas son amplitude.

La variation de l'énergie de point zéro de l'électron vaut environ 6·10²⁰ fois ρ(z = 1090). Le secteur mimétique la convertirait en poussière, et c'est le vrai verrou.
Détails : `docs/05_DELTA_STAR.md`.

## 4. Organisation du dépôt

```
JOURNAL_PISTES.md        20 pistes : verdict, chiffres, fichiers
docs/                    rapports détaillés (un par étape)
figures/                 figures du README + make_figures.py (régénère tout depuis les résultats stockés)
class/                   patches CLASS v3 (commit amont : class/UPSTREAM_COMMIT)
  class_full.patch       build principal : G(z) [VARG_*], m_e(I) [VARME_N], poussière créée par V [VCREA_*]
  class_mim.patch        fluide mimétique (passe 02, build séparé)
common/                  vraisemblance compressée, modèle et utilitaires des premières passes
passes/
  01_mimetique_tardif_precoce/   h0_late.py, h0_early.py, cs_s8.py
  02_puits_negatif/              mimwell.py, growth_well.py, s8_bump.py, fits.py (CLASS MIM)
  03_portail_higgs/              h0_me.py, dp_attractor.py, ecrantage_courbure.py, fphi_r*.py, weyl_g.py
  04_symetron/                   symetron.py
  05_mecanismes_mcmc/            deuxième loi (q_*.py), fits CLASS (fits_*.py, prof_*.py), MCMC (mcmc_emu.py, post_mcmc.py)
    classlike2.py                Planck-lite + DESI + Pantheon+ (+ SH0ES)
    classlike_pact.py            P-ACT (+ SPT-3G, lensing PR4/SPT-3G, HMcode : variables d'environnement)
    plens.py, spt.py, spt_lens.py   lensing Planck PR4, SPT-3G D1 lite, lensing SPT-3G D1 GMV (réimplémentés sans cobaya/candl)
    chains/                      chaînes (npz), résumés, tensions, caches d'évaluations CLASS exactes
setup/setup.sh           installation complète
paper/                   papier (LaTeX, PDF, figures PDF et make_paper_figures.py)
```

## 5. Méthode MCMC

Une MCMC directe sur CLASS (environ 10 s par point) aurait demandé plusieurs jours. On procède en quatre étapes :
1. **Plan d'expérience** : 570 à 1150 points CLASS exacts selon la dimension.
2. **Émulateur** : polynôme de degré 3 sur χ², H₀, S₈ et r_d. Le rms du résidu sur χ² est entre 0.03 et 0.10.
3. **emcee** sur l'émulateur : 32 à 36 marcheurs, 12 000 pas, temps d'autocorrélation de 75 à 110 pas.
4. **Validation** : par chaîne, 160 points du postérieur sont recalculés avec CLASS exact, puis repondérés par importance. La taille effective vaut 158–160 sur 160, et les H₀ repondérés coïncident à 0.05 près.

## 6. Reproduire

```bash
pip install -r requirements.txt
bash setup/setup.sh     # CLASS patché (2 builds), DESI/Pantheon+, planck-lite-py, lensing PR4 et SPT-3G
# ACT DR6 CMB-only : télécharger dr6_data_cmbonly.tar.gz depuis NASA LAMBDA
#   https://lambda.gsfc.nasa.gov/product/act/actadv_prod_table.html  ->  extraire dans /tmp/actdata
#   (sha256 du .fits utilisé : c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29)

# Premières passes (quelques minutes chacune)
cd passes/01_mimetique_tardif_precoce && python3 h0_late.py && python3 h0_early.py && python3 cs_s8.py

# Passe 02 (CLASS MIM)
cd passes/02_puits_negatif && CLASS_EXE=/tmp/class_mim/class python3 fits.py

# MCMC finales (environ 1 h à 1 h 30 par modèle sur 4 cœurs ; reprise automatique depuis le cache)
cd passes/05_mecanismes_mcmc
for m in meBBN LCDM full; do LENS=1 SPT=1 SPTLENS=1 NONLIN=1 python3 mcmc_emu.py $m pact; done
SUFFIX=_sptlens_nl python3 post_mcmc.py LCDM meBBN full

# Figures
python3 figures/make_figures.py
```

Les scripts utilisent les chemins de travail de l'étude (`/tmp/fit`, `/tmp/dl`, `/tmp/planck-lite-py`, `/tmp/class_public`), que `setup.sh` crée. L'exécutable CLASS se change avec `CLASS_EXE`.

Variables d'environnement :
- `VARME_N=0.5` : profil m_e(I), à utiliser avec `varying_transition_redshift = 0`.
- `VARG_DELTA`, `VARG_ZT`, `VARG_W` : G(z).
- `VCREA_D`, `VCREA_ZT`, `VCREA_S` : poussière créée par V.
- `LENS`, `SPT`, `SPTLENS`, `NONLIN` : jeux de données pour P-ACT.

### Vérification depuis ce dépôt (7 décembre 2026)

Tous les scripts ont été relancés depuis le dépôt et comparés aux résultats stockés :
- **Passes 01 à 04** (12 scripts) : résultats reproduits à mieux que 0.2 %, avec |ΔH₀| < 10⁻⁴. `cs_s8`, `dp_attractor`, `symetron` et `fphi_r_profil` sont identiques au bit près.
- **Passe 05** :
  - `q_law`, `q_crit`, `q_transfer2` et `fphi_w` sont identiques ;
  - les χ² CLASS recalculés aux meilleurs ajustements sont identiques (Planck-lite m_e(I) + BBN : 2007.980 ; P-ACT + SPT + lensing : 1988.169 et 1991.079 ; puits MIM : 2009.608, 2056.349, 2012.798).
- **Patches CLASS** : ils s'appliquent sans conflit sur le commit amont.

## 7. Limites connues

- Le lensing ACT DR6 n'est pas inclus, car les données n'ont pas pu être récupérées. Les lensings SPT-3G D1 et Planck PR4 le remplacent.
- Les passes 01 et 03 utilisent des priors CMB compressés (`common/like.py`, `like_k.py`). Les conclusions de la passe 02 obtenues avec ces priors ont été infirmées par CLASS complet.
- Le profil de création de poussière (`prof_crea`) n’a pas convergé : ses χ² sont des bornes supérieures, comme indiqué dans `docs/05_REVUE_PROPRIETE.md`.
- δ_* n'est pas dérivé de la théorie (§3).

## 8. Données et codes tiers (à citer)

- **CLASS** : Lesgourgues 2011 ; Blas, Lesgourgues & Tram 2011.
- **Planck 2018 plik-lite** via planck-lite-py (Prince & Dunkley 2019).
- **ACT DR6 CMB-only** (Louis et al. 2025) via DR6-ACT-lite.
- **SPT-3G D1 T&E** (Camphuis et al. 2025) et **lensing SPT-3G D1** (Omori, Wu et al. 2026), via spt_candl_data.
- **Lensing Planck PR4** (Carron, Mirmelstein & Lewis 2022).
- **DESI DR2 BAO** (DESI Collaboration 2025).
- **Pantheon+** (Scolnic et al. 2022 ; Brout et al. 2022).
- **SH0ES** (Riess et al. 2022).
