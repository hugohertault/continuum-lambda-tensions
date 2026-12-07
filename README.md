# continuum-lambda-tensions

Horloge sombre mimétique (φ = t, saturation d'intrication I) face aux tensions cosmologiques **H₀** et **S₈** : codes, patches CLASS, vraisemblances, chaînes et journal complet des pistes testées.

Ce dépôt accompagne le papier « continuum λ + tensions » (en préparation).

## Résultat principal

Données : ACT DR6 + Planck plik-lite (P-ACT), SPT-3G D1 T&E, lensing Planck PR4 et SPT-3G D1 (HMcode), DESI DR2 BAO, Pantheon+. Les postérieurs viennent de MCMC émulées et validées.

| Modèle | H₀ (km/s/Mpc) | H₀ avec SH0ES | S₈ | Tension avec SH0ES |
|---|---|---|---|---|
| ΛCDM | 68.19 ± 0.24 | 68.45 ± 0.23 | 0.819 ± 0.006 | 4.5σ |
| **m_e(I) + BBN** | **68.97 ± 0.57** | 69.93 ± 0.51 | 0.821 ± 0.007 | **3.4σ** |
| w0wa + m_e(I) + BBN | 67.72 ± 0.72 | 69.53 ± 0.63 | 0.828 ± 0.007 | 4.1σ |

Dans le modèle m_e(I) + BBN, δ_* = +0.53 ± 0.35 %. Dans le modèle complet, w0 = −0.85 ± 0.06 et wa = −0.54 ± 0.22.

**Lecture.**
- La deuxième loi (dI/dt ≥ 0, c'est-à-dire q non croissant) et le verrou H₀–S₈ (δV = 0 sur les tranches φ = t) excluent la plupart des solutions connues : EDE, puits négatif, diffusion sombre, création tardive de matière.
- Ce qui reste, une masse de l'électron qui suit I, réduit la tension à 3.4σ et **plafonne H₀ à 69–70**. C'est une prédiction falsifiable.
- Le détail est dans `docs/05_MCMC.md`, et la liste complète des pistes dans [`JOURNAL_PISTES.md`](JOURNAL_PISTES.md).

## Organisation

```
JOURNAL_PISTES.md        20 pistes testées : verdict, chiffres, fichiers
docs/                    rapports détaillés (un par étape)
class/                   patches CLASS (v3, commit amont dans UPSTREAM_COMMIT)
  class_full.patch       build principal : G(z) [VARG_*], m_e(I) [VARME_N], poussière créée par V [VCREA_*]
  class_mim.patch        fluide mimétique (passe 02 seulement, build séparé)
  class_varG.patch, class_vcrea.patch   patches unitaires (historique)
common/                  vraisemblance compressée et modèle des premières passes (ex-/tmp/ev), fetch_data.py
passes/
  01_mimetique_tardif_precoce/   potentiel tardif libre, bosse précoce, terme γ(□φ)² pour S₈
  02_puits_negatif/              puits V < 0 (analogue AdS-EDE), verrou H₀–S₈, CLASS
  03_portail_higgs/              m_e via Higgs, écrantage, F(φ)R, Weyl
  04_symetron/                   symétron porté par le mode conforme
  05_mecanismes_mcmc/            deuxième loi, G variable, m_e(I), BBN, P-ACT, VCREA, MCMC finales
    classlike2.py                Planck-lite + DESI + Pantheon+ (+ SH0ES)
    classlike_pact.py            P-ACT (+ SPT-3G, lensing PR4 et SPT-3G, HMcode via variables d'env)
    plens.py, spt.py, spt_lens.py   lensing Planck PR4, SPT-3G D1 lite, lensing SPT-3G D1 GMV (sans cobaya/candl)
    mcmc_emu.py, post_mcmc.py    MCMC émulée + validation par importance ; tensions
    chains/                      chaînes (npz), résumés, tensions, caches d'évaluations CLASS exactes
setup/setup.sh           installation : CLASS patché, données, dépôts publics
```

## Reproduire

```bash
pip install -r requirements.txt
bash setup/setup.sh            # CLASS patché, DESI/Pantheon+, planck-lite-py, lensing PR4 et SPT-3G
# ACT DR6 CMB-only : télécharger dr6_data_cmbonly.tar.gz depuis NASA LAMBDA et l'extraire dans /tmp/actdata
#   (sha256 du .fits utilisé : c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29)

# MCMC finales (environ 1 h à 1 h 30 par modèle sur 4 cœurs ; reprennent depuis le cache si interrompues)
cd passes/05_mecanismes_mcmc
for m in meBBN LCDM full; do LENS=1 SPT=1 SPTLENS=1 NONLIN=1 python3 mcmc_emu.py $m pact; done
SUFFIX=_sptlens_nl python3 post_mcmc.py LCDM meBBN full
```

Les scripts gardent les chemins de travail utilisés pendant l'étude (`/tmp/fit`, `/tmp/dl`, `/tmp/planck-lite-py`, `/tmp/class_public`, `/tmp/ev`). `setup.sh` les crée. L'exécutable CLASS peut être changé avec `CLASS_EXE`.

Variables d'environnement utiles :
- `VARME_N=0.5` : profil m_e(I), à utiliser avec `varying_transition_redshift = 0`.
- `VARG_DELTA`, `VARG_ZT`, `VARG_W` : G(z).
- `VCREA_D`, `VCREA_ZT`, `VCREA_S` : poussière créée par V.
- `LENS`, `SPT`, `SPTLENS`, `NONLIN` : jeux de données pour P-ACT.

## Méthode MCMC

Une MCMC directe sur CLASS (environ 10 s par point) aurait demandé plusieurs jours. On procède donc en quatre étapes :
1. Plan d'expérience de 570 à 1150 points CLASS exacts.
2. Émulateur polynomial de degré 3 sur χ², H₀, S₈ et r_d.
3. emcee sur l'émulateur.
4. **Validation** : 160 points du postérieur par chaîne sont recalculés avec CLASS exact, puis repondérés par importance. La taille effective vaut 158–160 sur 160, et le rms du résidu de χ² est entre 0.03 et 0.26.

Les caches d'évaluations exactes sont dans `chains/cache/`.

## Limites connues

- Le lensing ACT DR6 n'est pas inclus (données non récupérées). Le lensing SPT-3G D1 et Planck PR4 le remplacent.
- `common/like.py` (priors CMB compressés) sert aux premières passes. Les résultats compressés de la passe 02 ont été infirmés par CLASS complet (voir `docs/02_puits_negatif.md`).
- L'amplitude δ_* n'est pas dérivée de la théorie : la variation de l'énergie de point zéro de l'électron reste un problème ouvert (`docs/05_DELTA_STAR.md`).

## Données et codes tiers (à citer)

- CLASS : Lesgourgues 2011 ; Blas, Lesgourgues & Tram 2011.
- Planck 2018 plik-lite via planck-lite-py (Prince & Dunkley 2019).
- ACT DR6 CMB-only (Louis et al. 2025) via DR6-ACT-lite.
- SPT-3G D1 T&E (Camphuis et al. 2025) et lensing SPT-3G D1 (Omori, Wu et al. 2026), via spt_candl_data.
- Lensing Planck PR4 (Carron, Mirmelstein & Lewis 2022).
- DESI DR2 BAO (DESI Collaboration 2025).
- Pantheon+ (Scolnic et al. 2022 ; Brout et al. 2022).
- SH0ES (Riess et al. 2022).
