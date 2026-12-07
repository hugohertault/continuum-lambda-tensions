# Tension de Hubble : état de l'art (décembre 2026) et ce que l'horloge sombre peut en dire

Date : 6 décembre 2026. Suite de `../RAPPORT.md` (mimétique pur : plafond H₀ = 69,2) et de `../../higgs/` (portail de Higgs, G variable).

## Verdict

1. **La tension n'a pas bougé et elle est devenue plus robuste.** Le réseau de distances local donne H₀ = 73,50 ± 0,81, soit 7,1σ de ΛCDM + CMB. Les trois CMB réunis (Planck + ACT + SPT-3G) donnent 67,19 ± 0,38. Seul le TRGB du CCHP (70,4 ± 1,9) se trouve entre les deux.
2. **Aucune solution ne s'impose en 2026.** Les solutions tardives sont bloquées vers 69 par l'échelle inverse des distances. L'énergie noire précoce (EDE) axionique réduit la tension à environ 2 à 2,6σ. La masse d'électron variable descend à 3,4σ. Le rayonnement sombre et les champs magnétiques primordiaux sont défavorisés par ACT DR6. La meilleure performance revient à l'**AdS-EDE**, un champ qui traverse un puits de potentiel **négatif** : H₀ ≈ 72,8 même sans SH0ES (Peng et al. 2025), au prix de n_s ≈ 1.
3. **Notre cadre contient bien un analogue de l'AdS-EDE.** Le rapport précédent affirmait que la pression mimétique est toujours entre −ρ et 0. C'est vrai seulement si V ≥ 0. Avec un **puits V(φ) < 0**, la pression p = −V devient positive. Le secteur sombre se dilue alors plus vite que a⁻³ : de la matière noire « en trop » avant z_c disparaît dans le vide négatif. Avec les priors compressés, ce mécanisme atteint **H₀ ≈ 73 avec un χ² meilleur que ΛCDM (−2,4)**.
4. **Mais les perturbations le tuent, et c'est un résultat structurel du mimétique.** Quand le fond perd de l'énergie dans V(φ), la perturbation de densité δε·a³ **ne la perd pas** : V ne dépend que de φ, c'est-à-dire du temps propre, et ne peut donc pas avoir de fluctuation sur les tranches φ = cte. La matière noire qui disparaît laisse derrière elle ses puits de potentiel. Dans CLASS, Δω = 0,01 suffit déjà à porter S₈ à 0,88 et Δω = 0,02 à 0,95, sans que H₀ dépasse 68,5.
5. **Il en sort une loi de verrouillage H₀–S₈ propre au cadre.** Tout échange d'énergie entre V(φ) et la poussière avant la recombinaison modifie le fond sans toucher aux perturbations. Un puits (V < 0) fait monter H₀ et fait exploser S₈. Une bosse (V > 0) fait baisser S₈ et légèrement H₀. Les deux tensions ne peuvent pas être résolues dans le même sens : le boson unique ne résout pas H₀.

6. **Confirmé par CLASS (§6).** Avec Planck-lite + DESI DR2 + Pantheon+, le puits n'apporte **aucun gain sur H₀** : de 68,3 on passe au mieux à 68,5. Il est rejeté dès Δω = 0,005 (Δχ² = +7) et massivement à Δω = 0,02 (Δχ² = +222). Même en imposant SH0ES, l'ajustement ramène le puits à Δω ≈ 0,001, avec H₀ = 68,7–68,9 comme en ΛCDM. Les valeurs de 73 obtenues avec les priors compressés (§2) étaient un artefact de la compression.

**Résultat secondaire, infirmé par CLASS :** le calcul simplifié laissait espérer qu'une petite bosse V > 0 vers z ~ 2·10⁴ abaisse S₈ de 2 à 5 % gratuitement. Dans CLASS, l'effet est environ 3 fois plus faible : S₈ passe de 0,812 à 0,799 pour Δω = −0,006, avec Δχ² = +3,2. Pour S₈ non plus, ce n'est pas une solution.

## 1. État de l'art (sources vérifiées)

| Mesure | H₀ (km/s/Mpc) | Référence |
|---|---|---|
| SH0ES, Céphéides HST + JWST | 73,49 ± 0,93 | arXiv:2509.01667 |
| Céphéides + TRGB, 55 SN Ia | 73,18 ± 0,88 | arXiv:2509.01667 |
| H0DN (réseau de distances local) | 73,50 ± 0,81 (7,1σ contre CMB) | arXiv:2510.23823 |
| CCHP, TRGB HST + JWST | 70,39 ± 1,22 (stat) ± 1,33 (syst) | arXiv:2408.06153 |
| CCHP, JAGB JWST seul | 67,80 ± 2,17 ± 1,64 | arXiv:2408.06153 |
| Lentilles temporelles (TDCOSMO 2025) | 71,6 (+3,9 / −3,3) | arXiv:2506.03023 |
| Planck + ACT DR6 + SPT-3G | 67,19 ± 0,38 | arXiv:2506.20707 |
| SPT-3G seul | 66,66 ± 0,60 | arXiv:2506.20707 |

Mesures indépendantes de l'horizon sonore : environ 69,4 selon Pantos & Perivolaropoulos (arXiv:2601.00650, déjà cité dans `../RAPPORT.md`). Revue de synthèse : Cai & Wang 2026, arXiv:2606.20434.

| Solution | Meilleur résultat 2025-2026 | Référence |
|---|---|---|
| EDE axionique | f = 0,09 ± 0,03 ; H₀ = 71,0 ± 1,1 ; tension 2σ (Planck + ACT + DESI) | arXiv:2505.08051 |
| EDE axionique, SPT-3G D1 | 3 CMB : f < 0,070 (3,6σ) ; 3 CMB + DESI : 2,6σ | arXiv:2507.23355 |
| **AdS-EDE** | H₀ = 72,76 ± 0,36 sans SH0ES, n_s ≈ 0,996 | Peng, Jiang, Wang, Piao, arXiv:2509.11902 |
| m_e variable | H₀ = 69,4 ± 0,7 ; 3,4σ | arXiv:2508.09025 |
| Recombinaison modifiée | 70,0 ± 1,1 | arXiv:2406.10202 |
| Rayonnement sombre | N_eff = 2,89 ± 0,11 (ACT DR6), défavorisé | revue 2606.20434 |
| Tardif (phantom, ΛsCDM, G-step) | bloqué vers 69 par l'échelle inverse ; effets secondaires pour le G-step | revue 2606.20434 |

À noter : la barre d'erreur très étroite de l'AdS-EDE vient en partie de la profondeur du puits, fixée à la main. Ce n'est donc pas une « détection ».

La revue complète de la gravité mimétique de 2026 (arXiv:2602.14082) ne traite ni H₀ ni d'EDE mimétique, et n'envisage pas de V négatif. Je n'ai trouvé aucun travail sur un puits mimétique négatif pour H₀.

## 2. Le puits mimétique négatif

Le profil choisi est ρ_sombre·a³ = ω_c,tard + Δω·S(x), avec S = ½[1 − tanh((x − x_c)/s)] et x = ln a. La conservation donne :

  p = −V = −Δω a⁻³ S′/3 > 0,  w_X = (1 + tanh u)/(3s),  ε = ρ + p ≥ 0

Le secteur sombre perd Δω vers z_c, et il se dilue en a^(−3−2/s) une fois le puits passé (w_X → 2/(3s), soit 2,2 pour s = 0,3). C'est l'équivalent mimétique de la phase « cinétique » de l'AdS-EDE.

**Fond seul**, avec priors CMB compressés, DESI DR2 et Pantheon+ (`mimwell.py`, ΛCDM : χ² = 1422,03, H₀ = 68,3) :

| z_c | s | H₀ sans SH0ES | ω_c tard | Δω | χ² données |
|---|---|---|---|---|---|
| 2000 | 0,3 | 77,3 | 0,160 (borne) | 0,078 | 1418,3 |
| 2000 | 0,3 | 73,3 (avec SH0ES) | 0,141 | 0,041 | 1419,7 |
| 5000 | 0,3 | 73,5 | 0,142 | 0,150 (borne) | 1419,6 |
| 10⁴ | 0,3 | 70,1 | 0,127 | 0,150 (borne) | 1421,1 |
| 3·10⁴ | 0,3 | 68,6 | 0,121 | 0,150 (borne) | 1421,9 |

Comme pour m_e, ces chiffres ne sont **pas fiables quantitativement**. Les priors compressés laissent ω_c monter à 0,14–0,16, ce que le CMB complet interdit. Ils montrent seulement que la direction de dégénérescence est la bonne.

## 3. Pourquoi les perturbations le tuent

On écrit la jauge synchrone comobile avec φ = t. Comme V = V(φ), on a δV = 0 et δp = 0. La conservation ∇_μ(ε u^μ) = −V′(φ) donne alors :

  (δε·a³)˙ = −ε a³ · δθ

La perturbation absolue δε·a³ n'est jamais réduite par le transfert vers V. Elle n'est alimentée que par la métrique. Le contraste δ = δε/ε est donc multiplié par environ ω_tôt/ω_tard pour tous les modes déjà sous l'horizon à z_c, soit k ≳ 0,015 Mpc⁻¹, ce qui couvre toute l'échelle de σ₈. S'y ajoute un pic de ε·a³ pendant le puits (S − S′/3 > S).

Calcul de croissance linéaire sous l'horizon (`growth_well.py`). On prend la même normalisation primordiale, on suppose les baryons liés aux photons jusqu'à z = 1060, et on compare au ΛCDM de meilleur ajustement :

| Modèle | δ_m / δ_ΛCDM aujourd'hui | P(k) |
|---|---|---|
| ΛCDM avec ω_c = 0,141 et h = 0,733 (sans puits) | 1,19 | × 1,4 |
| puits, z_c = 2000, ajusté avec SH0ES | 1,81 | × 3,3 |
| puits, z_c = 5000, ajusté (H₀ = 73) | **3,42** | × 12 |
| puits, z_c = 5000, Δω = 0,03 | 1,36 | × 1,8 |

Planck, ACT, la lentille CMB et DES/KiDS fixent σ₈ à quelques % près. Le puits doit donc rester au niveau Δω/ω ≲ 3·10⁻³, et son effet sur H₀ devient négligeable. L'AdS-EDE ordinaire échappe à ce problème parce que son champ ne s'agrège pas. La matière mimétique, elle, s'agrège, et elle garde la mémoire de ses fluctuations.

## 4. Le revers : une bosse V > 0 et S₈

Le même mécanisme joue dans l'autre sens (`s8_bump.py`, paramètres tardifs réajustés) :

| z_c | Δω | H₀ | χ² compressé | δ_m / δ_ΛCDM |
|---|---|---|---|---|
| 5000 | −0,005 | 68,1 | 1422,13 | 0,937 |
| 2·10⁴ | −0,002 | 68,3 | 1422,03 | 0,982 |
| 2·10⁴ | −0,005 | 68,3 | 1422,04 | 0,955 |
| 2·10⁴ | −0,010 | 68,3 | 1422,05 | 0,910 |

Pour passer de S₈ = 0,83 (Planck) à 0,79 (DES Y6), il faut −5 %, donc Δω ≈ −0,005 vers z ~ 2·10⁴. La suppression est **uniforme en k** au-dessus de k_c, contrairement au terme γ(□φ)², qui effaçait les petites échelles et que Lyman-α excluait. Restent deux réserves : (i) le CMB voit aussi des puits plus faibles à la recombinaison, l'équivalent d'environ −4 % sur ω_c pour les perturbations, alors que Planck mesure ω_c à 1 % ; (ii) la lentille CMB de Planck et d'ACT préfère σ₈ ≈ 0,81, sans tension. Je ne retiens donc pas ce point comme une solution sans un calcul CLASS.

## 5. Limites

- Les §2 à §4 reposent sur le fond et sur la croissance sous l'horizon. Le §6 les remplace par un calcul complet. Le calcul simplifié surestimait l'amplification : pour Δω = 0,03 à paramètres fixés, il donnait σ₈ × 1,37, contre × 1,175 dans CLASS. Le sens et l'ordre de grandeur sont corrects.

## 6. Test complet avec CLASS

**Implémentation** (`class_mim.patch`, CLASS v3 du 5 décembre 2026). Le patch ajoute `fluid_equation_of_state = MIM`, avec les paramètres `omega_mim` (Δω), `zc_mim` et `s_mim`, et les réglages `cs2_fld = 0` et `use_ppf = no`. Le fluide X porte l'excédent ρ_X = Δω a⁻³ S et la pression p_X = −V. Avec c_s² = 0 au repos, θ_X = θ_CDM = 0, et la somme vérifie exactement (δρ_sombre a³)′ = −ε a³ h′/2. Au début, X prend les conditions initiales du CDM adiabatique (formule générique de CLASS avec w = 0 et c_s² = 0). Contrôle ΛCDM : r_d = 147,10 Mpc et σ₈ = 0,81.

**Vraisemblance** (`classlike.py`). Elle combine Planck 2018 plik-lite TTTEEE, 2 bins TT à bas ℓ, un prior τ = 0,0544 ± 0,0073 (à la place de lowE), DESI DR2 BAO et Pantheon+ (M marginalisé). SH0ES (73,04 ± 1,04) est en option. Les 6 paramètres ΛCDM sont réajustés à chaque point par Nelder-Mead, avec une précision d'environ ±0,5 sur χ². La largeur s est fixée à 0,3. Code : `fits.py`. Résultats : `fits.json`.

| Modèle | Δω | χ² | Δχ² | H₀ | S₈ |
|---|---|---|---|---|---|
| ΛCDM | — | 2009,6 | 0 | 68,30 | 0,812 |
| puits, z_c = 5000 | 0,002 | 2008,7 | −0,9 (bruit) | 68,38 | 0,823 |
| puits, z_c = 5000 | 0,005 | 2017,0 | +7,4 | 68,32 | 0,843 |
| puits, z_c = 5000 | 0,01 | 2056,3 | +46,7 | 68,46 | 0,879 |
| puits, z_c = 5000 | 0,02 | 2231,8 | +222 | 68,48 | 0,947 |
| ΛCDM + SH0ES | — | 2028,5 | 0 | 68,70 | 0,804 |
| puits, z_c = 5000, Δω libre + SH0ES | 0,0015 | 2026,9 | −1,6 | 68,71 | 0,815 |
| puits, z_c = 2000, Δω libre + SH0ES | 0,0012 | 2025,8 | −2,7 | 68,89 | 0,811 |
| bosse V > 0, z_c = 2·10⁴ | −0,003 | 2011,1 | +1,4 | 68,30 | 0,805 |
| bosse V > 0, z_c = 2·10⁴ | −0,006 | 2012,8 | +3,2 | 68,27 | 0,799 |

Les Δχ² sont calculés par rapport à ΛCDM, ou à ΛCDM + SH0ES pour les lignes avec SH0ES.

- **La dégradation vient du CMB.** Sa part du χ² passe de 591 à 815 pour Δω = 0,02, alors que les BAO et les SN bougent à peine. Les puits de potentiel laissés par la matière disparue modifient les pics acoustiques et la lentille CMB.
- **Le gain avec SH0ES n'est pas significatif.** L'ajustement ramène Δω vers 10⁻³, et le gain de χ² (−1,6 à −2,7) se paie d'un paramètre supplémentaire. La tension avec SH0ES reste d'environ 4σ.
- **Limites du test.** On utilise plik-lite et non la vraisemblance Planck complète. ACT et SPT ne sont pas inclus, s est fixé, et on trace des profils en Δω plutôt qu'un MCMC. Aucune de ces limites ne peut renverser un Δχ² de +47 à Δω = 0,01, alors que l'effet sur H₀ est nul.
- **Le verrou H₀–S₈ est indépendant du profil choisi.** Il découle seulement de δV = 0, c'est-à-dire du fait que φ est l'horloge. Pour en sortir, il faut que V dépende d'autre chose que du temps propre, comme V(φ, □φ). Mais on retombe alors sur la vitesse du son et les instabilités déjà exclues (`../../higgs/WEYL_G.md`), ou sur un second champ.

## Références

- Cai & Wang, « The Hubble tension: A decade review », arXiv:2606.20434
- Riess et al. (SH0ES + JWST), arXiv:2509.01667 ; H0DN, arXiv:2510.23823
- Freedman et al. (CCHP), arXiv:2408.06153
- SPT-3G D1, Camphuis et al., arXiv:2506.20707 ; SPT-3G D1 AEDE, arXiv:2507.23355
- « Impact of ACT DR6 and DESI DR2 for Early Dark Energy », arXiv:2505.08051
- Peng, Jiang, Wang & Piao, « Testing n_s = 1 in light of the latest ACT and SPT data », arXiv:2509.11902 (AdS-EDE)
- Varying m_e, arXiv:2508.09025 ; recombinaison modifiée, arXiv:2406.10202
- Revue mimétique 2026, arXiv:2602.14082 ; Chamseddine, Mukhanov & Vikman, arXiv:1403.3961
