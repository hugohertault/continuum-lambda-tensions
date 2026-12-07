# Tensions H₀ et S₈ : quels mécanismes restent possibles pour l'horloge sombre fermée ?

Date : 6 décembre 2026. Fait suite aux trois articles (*The dark clock*, *The conformal mode as the trace sector*, *Closing the dark clock*) et aux rapports `../RAPPORT.md`, `../puits-negatif/RAPPORT.md`, `../../higgs/FPHI_R.md`, `../../symetron/RAPPORT.md`.

Scripts de ce dossier : `q_law.py`, `q_crit.py` (deuxième loi et solutions H₀), `fphi_w.py` (G variable, vraisemblance approchée), `classlike2.py` + `fits_me.py` / `fits_x.py` / `prof_G.py` (CLASS complet : m_e, courbure, G variable). `class_varG.patch` ajoute G(z) à CLASS (variables d'environnement VARG_DELTA, VARG_ZT, VARG_W). Résultats : `.json` / `.jsonl` du même nom.

## Verdict

1. **La deuxième loi de l'article 3 est une loi géométrique simple.** Avec I = Rℓ²/30 et ℓ = 1/H, on a **I = (1 − q)/5**, où q est le paramètre de décélération. dI/dt ≥ 0 veut dire : **q ne remonte jamais**. Cela s'applique à H(t) lui-même, quel que soit le contenu (matière, G variable, etc.).
2. **Cette loi interdit la famille « énergie noire précoce ».** Toute composante qui apparaît puis disparaît plus vite que le rayonnement fait remonter q. Seuil trouvé : f_EDE ≤ 0,04–0,05 (EDE axionique n = 3) et ≤ 0,025 (phase cinétique w → 1, type AdS-EDE). Or l'EDE a besoin de f ≈ 0,09 ± 0,03 pour H₀ ≈ 71. **Prédiction falsifiable : si une EDE à f ≳ 0,06 est confirmée, la fermeture est réfutée.** Le puits mimétique est interdit au-delà de Δω ≈ 0,012–0,017, ce qui rejoint (indépendamment) son rejet par CLASS.
3. **La loi laisse passer les deux couplages naturels de l'horloge φ** : la masse de l'électron (portail de Higgs) et G variable (F(φ)R) si G revient lentement à sa valeur (largeur ≥ 0,5 en ln a). **Mais dans CLASS complet, un seul des deux travaille.**
   - **m_e : H₀ = 69,3 seul, 70,6 avec SH0ES, tension réduite de 4,3σ à 2,7σ.** C'est le seul levier efficace du cadre.
   - **G variable : rejeté par le CMB complet.** L'ajustement ramène G à +0,2 % (H₀ = 68,5) ; tension 4,0σ. Le H₀ = 69,6 de `FPHI_R.md` était, comme pour le puits, un artefact de la vraisemblance approchée.
   - G + m_e ensemble : l'ajustement remet G à zéro. La courbure n'ajoute rien non plus.
4. **Le verrou H₀–S₈ est confirmé par l'article 2.** L'équilibre d'intrication n'existe qu'à l'échelle de l'horizon (ℓ_eq² = (2 + 2/D) L_dS²). I et V n'ont donc **aucune fluctuation sous l'horizon**, et la porte « δV ≠ 0 » qui aurait débloqué le puits est fermée par le cadre lui-même.
5. **S₈ : aucun mécanisme interne, et ce n'est plus vraiment nécessaire.** L'horloge ne peut pas échanger d'impulsion avec la poussière (la force ∂V est parallèle à u), donc pas de « diffusion sombre ». La croissance reste celle de w0wa à 1–2 % près, avec la signature de −3 % d'amas massifs. Les données 2026 ont presque résorbé la tension S₈ (KiDS‑Legacy 0,815 ; DES Y6 à 2,6σ).
6. **Lecture honnête : le cadre prédit H₀ ≈ 69–70 et pas 73.** Le seul mécanisme qui survit à la fois à la deuxième loi et au CMB complet est la masse de l'électron, avec ses deux réglages fins. Une fermeture à un seul boson ne résout pas la tension de Hubble. Elle prend parti : soit une partie de l'écart SH0ES est systématique (le TRGB du CCHP donne 70,4 ± 1,8, les mesures sans horizon sonore environ 69,4), soit la fermeture est fausse. C'est testable dans les deux à trois ans.

## 1. La deuxième loi comme loi sur q(t)

Article 2 : I = Rℓ²/(2(D² − 1)) = Rℓ²/30 en D = 4. Sur le diamant de Hubble, ℓ = 1/H et, en FLRW plat, R = 6(Ḣ + 2H²). D'où

  I = (2 + Ḣ/H²)/5 = (1 − q)/5,  q = −1 − Ḣ/H² = (1 + 3w_tot)/2.

On retrouve I = (1 − 3w_tot)/10 de l'article 3, mais sous une forme qui ne dépend plus de la façon de compter ρ et p : **dI/dt ≥ 0 ⇔ dq/dt ≤ 0**. En ΛCDM, q descend de 1 (rayonnement) à 1/2 (matière) puis vers −1 : la loi est satisfaite (dq/d ln a ≤ −0,004 partout, `q_law.json`).

*Réserve* : avec G variable, la forme géométrique I = Rℓ²/30 et la forme « matière » 8πG(−T)ℓ²/30 diffèrent par des termes en □F. J'utilise la forme géométrique, qui est celle énoncée dans l'article 2.

## 2. Ce que la loi interdit : l'énergie noire précoce sous toutes ses formes

Pour qu'une EDE réduise r_s, il faut une énergie qui s'ajoute avant la recombinaison puis disparaît plus vite que le rayonnement (w > 1/3). Pendant cette disparition, H décroît plus vite et q remonte. La remontée est compensée par la descente naturelle de q à l'égalité matière–rayonnement tant que l'effet est petit. Seuils (`q_crit.py`) :

| Famille | z_c = 1500 | 3500 | 8000 | Ce que demandent les données |
|---|---|---|---|---|
| EDE axionique n = 3 (w → 1/2) | f ≤ 0,040 | f ≤ 0,050 | f ≤ 0,046 | f = 0,09 ± 0,03, H₀ = 71,0 ± 1,1 (arXiv:2505.08051) |
| Phase cinétique w → 1 (type AdS-EDE, sans le puits) | f ≤ 0,024 | f ≤ 0,028 | f ≤ 0,024 | AdS-EDE : H₀ ≈ 72,8 (arXiv:2509.11902), f ~ 0,1 |
| Puits mimétique (s = 0,3) | — | Δω ≤ 0,012 (z_c = 2000) | Δω ≤ 0,017 (z_c = 5000) | déjà rejeté par CLASS dès Δω = 0,005 |

Le gain en H₀ de l'EDE est à peu près proportionnel à f. Avec f ≤ 0,05, on garde au mieux la moitié du gain, soit H₀ ≈ 69,5. **La deuxième loi et l'EDE sont donc incompatibles à environ 1,5–2σ avec les données actuelles.** C'est une prédiction nette : les relevés CMB de 2027–2028 (SPT-3G complet, Simons Observatory) mesureront f à ±0,01–0,02.

Les autres familles sont permises : rayonnement sombre ΔN_eff (q reste monotone), variation de m_e ou de α (H inchangé), neutrinos massifs.

## 3. G variable (F(φ)R) : permis par la loi, rejeté par le CMB complet

**Deuxième loi.** Le meilleur ajustement de `FPHI_R.md` éteint l'excès de G à z_t = 400 avec une largeur 0,25 en ln a. Cette extinction rapide fait remonter q (dq/d ln a = +0,003) : elle viole légèrement la loi. Une largeur ≥ 0,5 suffit à la respecter, pour δ jusqu'à 0,05 (`q_law.json`). Avec la vraisemblance approchée de `FPHI_R.md`, ce changement ne coûte rien (`fphi_w.py`) :

| Largeur de l'extinction | H₀ sans SH0ES | G_rec/G₀ | χ² | H₀ avec SH0ES |
|---|---|---|---|---|
| 0,25 (viole la loi) | 69,55 | 1,018 | 1418,72 | 70,55 |
| 0,5 (permise) | 69,54 | 1,018 | 1418,75 | 70,55 |
| 1,0 (permise) | 69,51 | 1,018 | 1418,83 | 70,51 |

**CLASS complet.** J'ai ajouté G(z) à CLASS (`class_varG.patch`) : toutes les densités du fond et leurs sources dans les équations d'Einstein perturbées sont multipliées par G(z)/G₀ = 1/(1 − δS), neutrinos massifs compris, avec le terme Ġ dans H′. Validation : à paramètres égaux, δ = 0,018 donne r_d = 145,79 Mpc, contre 145,80 dans le calcul approché. Profil B, z_t = 400, largeur 0,5 (permise par la loi) :

| Modèle | δ (G_rec/G₀ − 1) | H₀ | χ² | Δχ² vs ΛCDM | S₈ |
|---|---|---|---|---|---|
| ΛCDM | 0 | 68,30 | 2009,6 | 0 | 0,812 |
| G libre | +0,2 % | 68,52 | 2009,1 | −0,5 (bruit) | 0,813 |
| G imposé | +1 % | 69,24 | 2014,9 | +5,3 | 0,820 |
| G imposé | +2 % | 70,26 | 2039,8 | +30,2 | 0,829 |
| G libre + SH0ES | +0,6 % | 69,18 | 2025,0 | — | 0,810 |
| G + m_e | G → 0, m_e = 1,012 | 69,83 | 2007,3 | −2,3 | 0,825 |
| G + m_e + SH0ES | G → 0, m_e = 1,016 | 70,53 | 2014,2 | — | 0,824 |

**Le CMB complet rejette l'excès de G que demandait le calcul approché.** Le coût vient presque entièrement du CMB (+6,7 sur plik-lite pour δ = 1 %). La vraisemblance approchée ne retenait que θ*, le rapport θ_D/θ_s, ω_b et ω_c ; le spectre complet voit aussi la hauteur relative des pics et l'effet de G sur l'amortissement par diffusion, que ce résumé ne capturait pas. C'est la même leçon que pour le puits : les vraisemblances compressées surestiment les solutions précoces.

*Limites* : le patch traite G(t) comme uniforme. Il néglige les termes en δF (la perturbation de F(φ) le long de δφ) et le petit transfert d'énergie vers la poussière mimétique (Δω_c ≈ 1 %, `FPHI_R.md`). Ces effets sont d'ordre δ × (petite correction) et ne peuvent pas compenser un Δχ² de +5 à δ = 1 %.

## 4. Masse de l'électron (portail de Higgs) et courbure, dans CLASS complet

Vraisemblance complète du projet (`classlike2.py`) : CLASS v3 (5 décembre 2026), Planck 2018 plik-lite TTTEEE + 2 bins TT bas-ℓ + prior τ, DESI DR2 BAO, Pantheon+ (M marginalisé), SH0ES 73,04 ± 1,04 en option. m_e varie avec le module natif de CLASS (`varying_fundamental_constants = instantaneous`, retour à la valeur actuelle à z = 50). Ajustement Nelder-Mead des 6 paramètres ΛCDM + extensions (précision ≈ ±0,3 sur χ²). Tension : Q_DMAP = √(χ²_avec SH0ES − χ²_sans).

| Modèle | H₀ sans SH0ES | m_e/m_e0 | Ω_k | χ² | S₈ | H₀ avec SH0ES | χ² (avec) | Tension |
|---|---|---|---|---|---|---|---|---|
| ΛCDM (`../puits-negatif/fits.json`) | 68,30 | 1 | 0 | 2009,6 | 0,812 | 68,70 | 2028,5 | 4,3σ |
| m_e | 69,26 | 1,0079 | 0 | 2006,5 | 0,820 | 70,60 (m_e = 1,0176) | 2013,9 | **2,7σ** |
| m_e + Ω_k | 69,07 | 1,0051 | +0,0012 | 2005,8 | 0,824 | 70,61 (m_e = 1,0184, Ω_k = −0,0008) | 2013,4 | 2,8σ |

- **La masse de l'électron est le seul levier qui réduise vraiment la tension dans notre cadre** : de 4,3σ à 2,7σ, avec un électron 0,8 % plus lourd à la recombinaison (1,8 % si on impose SH0ES). C'est cohérent avec la littérature (arXiv:2508.09025 ; arXiv:2508.19081 obtient 69,6–70,5 avec Ω_k et A_lens).
- **La courbure n'apporte rien** avec plik-lite + DESI DR2 : Ω_k reste compatible avec 0 et H₀ ne bouge pas.
- **S₈ monte légèrement** (0,812 → 0,820–0,830) : c'est la règle « H₀ et S₈ montent ensemble » déjà vue, ici modérée. Avec SH0ES, S₈ = 0,83 reste à environ 2σ de DES Y6 (0,789 ± 0,012) et compatible avec KiDS‑Legacy (0,815).
- Rappel des deux réglages fins du portail de Higgs (`../../higgs/RAPPORT.md`) : annulation de l'énergie du vide du Higgs à 10⁻⁴⁴ près, et extinction de l'effet avant z ≈ 50. La deuxième loi ne contraint pas m_e, puisque H(t) n'est pas modifié.

## 5. Pourquoi l'horloge ne peut rien pour S₈

- **Pas d'échange d'impulsion.** V = V(φ) et u_μ ∝ ∂_μφ, donc ∂_μV = V′∂_μφ est parallèle à u : le potentiel ne fait qu'ajouter ou retirer de l'énergie à la poussière dans son propre référentiel. Une « diffusion sombre » (Simpson 2010 ; Pourtsidou & Tram 2016), qui freine la croissance tardive sans toucher au fond, demande un second référentiel (un vecteur), absent du cadre.
- **Pas de fluctuation de V sous l'horizon** (§ verdict 4). L'échange d'énergie touche le fond, pas δ, et la règle « H₀ et S₈ montent ensemble » reste vraie.
- **Pas de pression utile.** Le terme γ(□φ)² coupe les petites échelles, exclu par Lyman‑α (`../RAPPORT.md`).
- **Ce qui reste** : la croissance est celle de w0wa (1–2 %), et le nombre d'amas massifs baisse d'environ 3 % à H(z) fixé (`../../AMAS.md`), dans le bon sens pour les comptages d'amas. Les neutrinos massifs restent le levier standard, permis par la loi.

## 6. Fluctuations de I : une piste qui se referme

L'idée d'un I(t, x) local qui débloquerait le puits ne tient pas dans le cadre de l'article 2 : l'équilibre n'existe que pour ℓ ≈ L_dS. Sous l'horizon, I est un nombre unique. Au‑dessus de l'horizon, une fluctuation de I agit comme un univers séparé avec un autre V, ce qui est absorbé dans les paramètres moyens et ne crée pas de différence entre le H₀ local (z < 0,15) et celui inféré du CMB. Une dynamique propre de I(t) n'ajoute rien non plus : se donner I(t) revient à se donner V(t) (article 3).

## 7. Bilan des pistes et suite proposée

| Mécanisme | Deuxième loi | CMB complet (CLASS) | H₀ (sans / avec SH0ES) | Tension | S₈ |
|---|---|---|---|---|---|
| Potentiel tardif V(t) libre | permis | priors compressés | 67,8 / 69,2 | 3,7σ | = w0wa |
| Puits V < 0 (EDE mimétique) | interdit au-delà de Δω ≈ 0,015 | ✗ (Δχ² = +7 dès Δω = 0,005) | 68,5 / 68,9 | ≈ 4σ | explose |
| EDE axionique (second champ) | interdit au-delà de f ≈ 0,05 | (littérature : 71,0) | — | — | — |
| G variable F(φ)R | permis si extinction lente | ✗ (Δχ² = +5 pour +1 %) | 68,5 / 69,2 | 4,0σ | 0,81 |
| **m_e (portail de Higgs)** | **permis** | **✓ (Δχ² ≈ −3)** | **69,3 / 70,6** | **2,7σ** | 0,82–0,83 |
| m_e + courbure | permis | ✓ | 69,1 / 70,6 | 2,8σ | 0,82 |

Suite possible, par ordre d'intérêt :
1. **Rendre le portail m_e naturel** (fait depuis : voir `ME_SATURATION.md`, m_e couplée à la saturation I, extinction automatique à z = 11,3, H₀ = 69,1 avec la contrainte BBN). C'est le seul levier qui reste. Ses deux réglages fins (énergie du vide du Higgs, extinction avant z ≈ 50) sont le vrai problème. Piste : le couplage à la trace de la matière, qui s'éteint tout seul quand la matière devient non relativiste puis se dilue (`../../higgs/REGLAGES_FINS.md`). Calculer m_e(z) qu'il produit et le passer dans CLASS (le module natif accepte un profil en z si on modifie `background_varconst_of_z`).
2. **Écrire la prédiction f_EDE ≤ 0,05.** C'est le résultat le plus net de cette étude, et il est falsifiable par SPT-3G et Simons Observatory.
3. **Assumer H₀ ≈ 69–70** et le confronter aux mesures indépendantes de SH0ES (TRGB/JAGB JWST, lentilles temporelles, sirènes gravitationnelles).

## Références vérifiées

- EDE avec ACT DR6 + DESI DR2 : arXiv:2505.08051 (f = 0,09 ± 0,03 ; H₀ = 71,0 ± 1,1)
- AdS-EDE : Peng, Jiang, Wang, Piao, arXiv:2509.11902
- m_e variable, ACT DR6 + DESI DR2 : arXiv:2508.09025
- m_e + Ω_k + A_lens, DESI DR2 : arXiv:2508.19081 (H₀ = 69,6–70,5 ; tension 2,4–3,3σ)
- Énergie noire dynamique + m_e : arXiv:2510.21931
- Concours H₀ II (classement 2026) : arXiv:2607.13283
- Mesures H₀ : voir `../puits-negatif/RAPPORT.md` §1


> Mise à jour (déc. 2026) : la revue de littérature et le test de la poussière créée par V après la recombinaison sont dans `REVUE_PROPRIETE.md`. Cette piste est autorisée par la deuxième loi mais rejetée par les données (anti-H₀) ; m_e(I) reste la meilleure piste.
