# Une propriété nouvelle du champ peut-elle combler le gap des tensions ?

Revue de littérature (état décembre 2026) confrontée aux contraintes structurelles de l'horloge mimétique.
Dossier : `mimetique/tensions/mecanismes/`. Voir aussi `RAPPORT.md` (carte des mécanismes) et `ME_SATURATION.md` (m_e(I)).

## 1. Point de départ : où en est le gap

| Données | Modèle | H₀ (sans → avec SH0ES) | Tension |
|---|---|---|---|
| Planck-lite + DESI DR2 + Pantheon+ | ΛCDM | 68.30 → 68.70 | 4.3σ |
| idem | m_e(I) + BBN | 69.14 → 69.82 | 3.4σ |
| idem | w0wa + m_e(I) + BBN | 68.04 → 69.59 | 4.0σ |
| P-ACT + DESI DR2 + Pantheon+ | ΛCDM | 68.34 → 68.62 | 4.4σ |
| idem | m_e(I) + BBN | 69.01 → 69.93 | 3.4σ |

Le gap restant est d'environ 3.5 km/s/Mpc (69.5 contre 73). Pour S₈, notre champ n'a pour l'instant rien fait : le verrou H₀–S₈ (δV = 0 sur les tranches φ = t) empêche tout échange d'impulsion.

## 2. Cahier des charges : ce que le champ permet et interdit

Toute propriété « nouvelle » doit respecter ce que les trois papiers ont fixé.

1. **φ = t, V(φ) ne dépend que du temps propre.** δV = 0 sur les tranches synchrones, et ∂V est parallèle à u. Conséquence : aucun transfert d'impulsion vers la matière, donc pas de diffusion sombre ni de cinquième force sur les sous-horizons.
2. **Deuxième loi dI/dt ≥ 0, soit q non croissant** (I = (1−q)/5). Elle interdit toute phase où l'expansion décélère de nouveau.
3. **I n'a pas de fluctuations sous-horizon** (papier 2). Aucune propriété ne peut donc être locale. Le §3 de ME_SATURATION montre aussi qu'une version locale rallume les effets dans les vides.
4. **Fermeture I = (1−3w_tot)/10.** Toute dépendance en I est une dépendance en w_tot global, et donc une fonction connue du redshift une fois le fond fixé.

## 3. Revue : les candidats de la littérature passés au crible

| Candidat (littérature 2025-2026) | Ce qu'il donne | Verdict pour notre champ |
|---|---|---|
| EDE / NEDE / AdS-EDE | H₀ ≈ 71-72 pré-DESI ; tension ~2.5σ au « H₀ world cup » (2607.13283) | **Interdit** : la deuxième loi borne f < 0.04-0.05 (n = 3) et f < 0.025 pour les phases w → 1 (RAPPORT §2). |
| Λ à changement de signe (ΛsCDM, 2602.12347), CPL → −Λ (2602.21169) | H₀ ≈ 69, z† ≈ 3 | **Fermé par DESI** : densité négative interdite dans l'intervalle DESI. Un V négatif à z > 3 ferait aussi remonter q. |
| Diffusion sombre DE–DM (2512.17684) | A_ds compatible avec 0, S₈ augmente (0.831) | **Impossible** (∂V parallèle à u) et **inutile** (mauvais signe pour S₈). |
| m_e variable, forme libre (2606.06495) | 73 avec P-ACT-L seul, mais ≤ 69.5 avec DESI | **Déjà exploité** : notre m_e(I) est au plafond post-DESI (69.1-69.9). |
| G variable / gravité modifiée précoce (EMG) | 2.4-2.7σ | **Rejeté** par CLASS complet (+1 % de G coûte Δχ² = +5.3). |
| Champs magnétiques primordiaux (2503.09599) | recombinaison inhomogène, H₀ ≈ 70 | Hors du champ, aucun lien avec I. |
| Radiation sombre supplémentaire (N_eff) | défavorisée par ACT DR6 | Hors du champ ; la fermeture n'autorise pas de radiation libre. |
| S₈ : revue 2026 (2602.12238), KiDS-Legacy | tension 2-3σ, surtout systématique ; KiDS-Legacy est compatible avec le CMB | Le verrou H₀–S₈ n'est plus un handicap majeur. |

## 4. Le goulot H₀–Ω_m : pourquoi toutes les solutions précoces plafonnent

Deux travaux récents (2606.06495 et « Deus ex H₀ », 2608.07654) convergent :
- avec la BAO de DESI, une solution précoce (r_d plus petit) pousse vers h·r_d ≈ 103 et Ω_m ≈ 0.285 ;
- les supernovae, elles, veulent Ω_m ≈ 0.31 ;
- le conflit plafonne H₀ vers 69.5 et affaiblit la préférence DDE de 2.5σ à 1.3σ.

Notre résultat m_e(I) en est une instance exacte : H₀ = 69.1, Ω_m baisse, χ²_SN augmente.

**Sortie apparente** : que Ω_m tardif soit plus grand que ω_c(recombinaison)/h². Il faudrait donc **créer de la matière après la recombinaison**, à raison d'environ +6 % pour H₀ = 71 et +13 % pour H₀ = 73. Le §5.2 montre que cette sortie est fermée : la matière créée raccourcit aussi la distance jusqu'à la dernière diffusion, ce qui fait baisser h à θ_* fixé.

## 5. La propriété candidate : V cède de la poussière après la recombinaison

C'est la seule propriété qui découle du champ sans rien lui ajouter. Dans le secteur mimétique, ε̇ + θε = −V̇ : si V décroît, l'énergie passe à la poussière mimétique. C'est déjà dans les équations (ρ = ε + V, p = −V). La nouveauté est seulement que V soit transitoire autour de z_t ~ 100-1000.

Trois propriétés distinctives :
1. **La poussière créée ne porte pas de δ.** V est homogène sur les tranches φ = t, donc dans la jauge synchrone δ̇_c = −θ_m − Γ δ_c avec Γ = d ln(εa³)/dτ. Le contraste préexistant est dilué. Cela **abaisse S₈** sans échange d'impulsion, donc le verrou est respecté.
2. **Ω_m tardif > ω_c,rec/h²** : c'est exactement ce que demande le goulot du §4.
3. **Aucun nouveau degré de liberté** : c'est le même V(t), avec une forme différente.

### 5.1 Ce que la deuxième loi autorise (`q_transfer2.py`, `q_transfer2.json`)

Le modèle prend une poussière créée C(a) = D·sig((ln a + ln(1+z_t))/s), avec V reconstruit de façon à s'annuler aujourd'hui. On impose dq/d ln a ≤ 0 sur 0.01 < z < 10⁵.

| z_t | s = 0.25 | s = 0.5 | s = 1 |
|---|---|---|---|
| 10 | 0.7 % | 2.4 % | 11 % |
| 30 | 0.3 % | 0.9 % | 3.1 % |
| 100 | 1.0 % | 2.6 % | 6.2 % |
| 300 | 2.9 % | 7.9 % | 20 % |
| 1000 | 9 % | 30 % | 122 % |

Note : la première version (`q_transfer.py`) donnait des créations > 100 %. C'était un artefact : la queue en tanh de V décroît en a⁻²/ˢ, ce qui crée de la poussière à z < 1 et persiste aujourd'hui comme une fausse Λ. La version transitoire corrige cela.

**Lecture.** La deuxième loi ferme la fenêtre 10 < z < 100, où q est presque plat. Elle laisse de la place juste après la recombinaison (z_t ≈ 300-1000), parce que q chute là fortement à la transition radiation → matière. Aux grands s, la création déborde sur la recombinaison et devient une forme de V précoce : c'est le même problème que l'EDE. Le cas propre est donc **z_t ≈ 300, s ≤ 0.5, D ≤ 8 %**.

### 5.2 Test CLASS (`fits_crea.py`, patch VCREA dans background.c et perturbations.c)

Effet brut, à ω_c tardif fixé, avec D = 8 % : σ₈ passe de 0.825 à 0.753 et 100θ_s de 1.0422 à 1.0582 (ω_c précoce plus bas).

**À ω_c précoce et θ_s fixés, sans m_e** : D = 5 % fait passer H₀ de 67.9 à 62.4 et Ω_m de 0.309 à 0.381. Le sens est sans ambiguïté : la matière ajoutée entre z ≈ 300 et aujourd'hui augmente H(z), donc raccourcit D_M(z_*). Pour garder θ_* = r_s/D_M, il faut baisser h. La création de matière tardive est donc **anti-H₀**.

**Fits complets** (Planck-lite + DESI DR2 + Pantheon+, D libre dans [0, 7.9 %], départ D = 4 %) :

| Fit | D au meilleur point | χ² | Commentaire |
|---|---|---|---|
| création seule | → 0 | 2017.4 (non convergé) | revient vers ΛCDM (2009.6) |
| création seule + SH0ES | → 0 | 2028.9 (non convergé) | idem |
| création + m_e(I) + BBN | → 0 | 2009.3 | ≈ m_e(I) + BBN seul (2008.0) |
| création + m_e(I) + BBN + SH0ES | → 0 | 2020.1 | ≈ 2019.7 sans création |

Même SH0ES ne tire pas D vers le haut. Les fits ont été arrêtés une fois D ≈ 0 atteint (checkpoints dans `fits_crea.jsonl`).

**Profil à D fixé** (m_e(I) + BBN libres, `prof_crea.jsonl`, Nelder-Mead non convergé, donc χ² = borne supérieure) :
- D = 3 % : χ² ≤ 2023.4, soit Δχ² ≈ +15. H₀ baisse à 68.8 contre 69.1. Le coût se répartit entre CMB (+7), BAO (+7) et BBN (m_e est poussé à +1.7 % pour compenser).
- D = 7 % : χ² ≤ 2104.9, soit Δχ² > +90.

L'effet sur S₈ est réel (σ₈ baisse de 0.825 à 0.75 à D = 8 %), mais Ω_m augmente en même temps, si bien que S₈ ne baisse presque pas au meilleur point (0.81).

## 6. Conclusion

**Réponse courte : non. Aucune propriété nouvelle compatible avec la structure du champ ne comble le gap.** La seule propriété intrinsèque non encore testée (V qui cède de la poussière après la recombinaison) est autorisée par la deuxième loi, mais elle va dans le mauvais sens pour H₀ et elle est rejetée par les données.

Classement final des pistes du champ :

| Piste | Statut | H₀ (avec SH0ES) | Tension |
|---|---|---|---|
| m_e(I), n = 1/2, + BBN | **meilleure piste, retenue** | 69.1 (69.8) | 3.4σ |
| w0wa + m_e(I) + BBN | compatible (deuxième loi OK) | 68.0 (69.6) | 4.0σ |
| G variable | rejeté par CLASS | 68.5 (69.2) | 4.0σ |
| EDE, phases w → 1, puits mimétique | interdits par la deuxième loi | — | — |
| ΛsCDM, Λ négatif | fermés par DESI et la deuxième loi | — | — |
| Diffusion sombre, cinquième force | interdites (∂V ∥ u) | — | — |
| Poussière créée par V après la recombinaison | permise par la deuxième loi, **rejetée par les données** (anti-H₀) | < 69.1 | — |

Ce que cela veut dire pour le programme :
1. **Le cadre fait une prédiction falsifiable** : H₀ ≈ 69-70 au maximum, ce qui coïncide avec le plafond post-DESI que la littérature trouve pour toutes les solutions précoces (2606.06495, 2608.07654). Si l'échelle des distances locales converge vers 73, le cadre est en tension au niveau 3.4σ. Si elle converge vers 69-70 (comme le suggèrent certaines calibrations TRGB et JAGB), le cadre est confortable.
2. **Prédiction secondaire** : avec m_e(I), la préférence DDE de DESI doit s'affaiblir, puisque les solutions précoces poussent Ω_m vers le bas et h·r_d vers le haut.
3. **S₈** : le verrou H₀–S₈ n'est plus un handicap. La tension S₈ est tombée à 2-3σ et elle est surtout systématique (KiDS-Legacy est compatible avec le CMB).
4. **Pistes encore ouvertes, mais hors de la structure actuelle** : l'origine de δ_* (énergie de point zéro, ME_SATURATION §6) et une non-localité de I au-delà du papier 2. Les deux demanderaient de modifier les axiomes plutôt que d'ajouter une propriété.

Fichiers : `q_transfer2.py`/`.json` (deuxième loi), `class_vcrea.patch` (CLASS), `fits_crea.py`, `prof_crea.py`, `fits_crea.jsonl`, `prof_crea.jsonl`.
