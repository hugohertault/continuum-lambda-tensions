# Écrantage et courbure pour éteindre Δm_e

Date : 5 décembre 2026. Suite de `REGLAGES_FINS.md`. Calculs : `ecrantage_courbure.py`.

## Verdict

- **Ricci : non.** En relativité générale, R = 8πG(ρ − 3p) suit la densité locale. Dans les nuages moléculaires mesurés à z = 0,89, R vaut 0,1 à 10 fois sa valeur cosmique à la recombinaison. C'est le même échec que le couplage à la densité.
- **Écrantage (caméléon, symmetron, Vainshtein) : non.** Un objet écranté voit un champ fixé par sa densité locale, ce qui échoue sur les nuages. Un objet non écranté subit une 5ᵉ force, à moins que le couplage ne s'éteigne, ce qui renvoie à l'attracteur, trop lent. Avec Vainshtein, □π suit √ρ local dans les régions écrantées.
- **□φ mimétique (= taux d'expansion θ = 3H) : oui pour l'extinction, mais le coût est catastrophique.** C'est la seule quantité qui ne suit pas la densité locale : θ ≈ 0 dans les systèmes liés, et 3H en cosmologie. Avec δ ∝ θ² (ou plus), les quasars, les horloges et la Terre sont satisfaits.

  Cependant, un couplage f(□φ)|H|² transforme l'énergie du vide en terme d'ordre supérieur, avec γ_eff ~ 10⁴⁴ (via la vev) ou ~ 10²⁰ (via le Yukawa), alors que γ doit rester sous 2·10⁻⁹. Le problème d'énergie du vide n'est pas résolu : il est **aggravé**, et il casse désormais la croissance des structures. S'y ajoute le problème des caustiques dans les halos.

## 1. Couplage à la courbure de Ricci

| Milieu | R / R_cosmique(z = 1100) |
|---|---|
| nuage moléculaire, n(H₂) = 10² cm⁻³ | 0,09 |
| nuage moléculaire, n(H₂) = 10³ cm⁻³ | **0,94** |
| nuage moléculaire, n(H₂) = 10⁴ cm⁻³ | 9,4 |
| Terre | 1,5·10²¹ |

Le rayonnement ne contribue pas à R (p = ρ/3). Cela réduit un peu R à la recombinaison, mais ne change rien à la conclusion : m_e(R) donnerait Δm_e ≈ 0,8 % dans les nuages de PKS 1830−211, exclu d'un facteur 3·10⁴ (Δμ/μ = (−1,0 ± 1,3)·10⁻⁷).

## 2. Écrantage

| Type | Valeur du champ dans un nuage ou sur Terre | Conséquence |
|---|---|---|
| Caméléon (écranté) | minimum pour la densité **locale** | même échec qu'au §1 ; de plus, φ_min décroît avec ρ, donc Δm_e serait plus grand aujourd'hui qu'à la recombinaison (sens inverse) |
| Symmetron (écranté) | φ = 0 au‑dessus de ρ* | Δm_e = 0 aux fortes densités, y compris à la recombinaison (sens inverse) |
| N'importe lequel, **non écranté** | valeur cosmique | correct pour l'extinction, mais le couplage aux électrons crée une 5ᵉ force (MICROSCOPE : β_e ≲ 10⁻⁵) ; pour produire 0,8 % il faut ξ ≳ 10⁻², donc un couplage qui s'éteint, c'est‑à‑dire l'attracteur, trop lent d'un facteur ≥ 100 |
| Vainshtein | fond cosmique conservé, mais □π ~ √(Λ³ρ/M_P) dans le rayon de Vainshtein | m_e(□π) suit √ρ local et échoue ; m_e(π) varie avec le temps cosmique partout, ce qui exige une fonction réglée, comme dans le mimétique |

Le schéma est général : **toute quantité locale construite avec un champ qui se propage (R, ρ, □π, φ_min) finit par suivre la densité locale.** Or les nuages moléculaires où l'on mesure m_e ont justement la densité de l'univers à la recombinaison.

## 3. Le □φ mimétique : la seule quantité « cosmique »

Dans le mimétique, φ est le temps propre de l'écoulement de la poussière sombre, et □φ = ∇·u = θ en est le **taux d'expansion**. En cosmologie θ = 3H. Dans un système lié (galaxie, nuage, Terre), il n'y a pas d'expansion, donc θ ≈ 0, quelle que soit la densité. C'est exactement la propriété recherchée.

Avec δ = 0,008 · (θ/θ_rec)ⁿ, où θ_rec = 4,8·10⁶ km/s/Mpc :

| n | δ cosmique à z = 0,89 | δ dans un flux d'accrétion galactique (θ ~ 6·10⁴) | δ aujourd'hui | borne quasars 3·10⁻⁷ |
|---|---|---|---|---|
| 1 | 5,7·10⁻⁷ | 1·10⁻⁴ | 3,4·10⁻⁷ | ✗ |
| **2** | 4·10⁻¹¹ | 1,3·10⁻⁶ | 1,5·10⁻¹¹ | ✓ cosmique ; limite dans les flux |
| 3 | 3·10⁻¹⁵ | 1,6·10⁻⁸ | 6·10⁻¹⁶ | ✓ |

Les horloges sur Terre (θ local ≈ 0) donnent δ ≈ 0, sans dérive. **Pour n ≥ 2 à 3, l'extinction est automatique.** C'est le premier mécanisme du projet qui passe les quasars et les horloges sans fonction du temps réglée à la main.

### Les deux obstacles

1. **Caustiques.** Dans un halo virialisé, l'écoulement mimétique se croise, φ devient multivalué et θ → ±∞ aux caustiques (`../RAPPORT.md`, partie 2 de `../../boson-espace-temps/`). Avec δ ∝ θⁿ, m_e exploserait aux caustiques. Le mécanisme suppose une complétion du mimétique dans les halos, qui n'existe pas.
2. **L'énergie du vide devient un terme cinétique.** Le terme F(□φ) = −ΔV(□φ) joue le rôle du terme γ(□φ)² de Chamseddine–Mukhanov–Vikman, avec γ_eff ~ ΔV/(M_P² (□φ)²) :

| Source de ΔV | γ_eff à la recombinaison | Limite (Lyman‑α / stabilité) |
|---|---|---|
| vev du Higgs (4 δ V_EW) | **6·10⁴³** | 2·10⁻⁹ / 2/3 |
| Yukawa (point zéro de l'électron) | **6·10¹⁹** | 2·10⁻⁹ / 2/3 |

Le rapport γ_eff est, à un facteur 3 près, le rapport ΔV/ρ_crit(z_rec) déjà trouvé. **La même énergie du vide, au lieu de seulement peser, rend la matière noire mimétique raide et instable**, et efface toute structure. Il faudrait la compenser à 10⁻⁴⁴ près, pour V *et* pour ses dérivées en □φ.

## Conclusion

| Réglage | Statut après ce test |
|---|---|
| Extinction de Δm_e avant z ≈ 1 | **résolue en principe** par m_e ∝ (□φ)ⁿ, n ≥ 2, propre au mimétique, sous réserve des caustiques |
| Énergie du vide | **aggravée** : elle doit être annulée à 10⁻⁴⁴ (vev) ou 10⁻²⁰ (Yukawa) près, y compris dans sa dépendance en □φ, faute de quoi la croissance des structures est détruite |

L'intuition « courbure / taux d'expansion » est la bonne pour l'extinction : le □φ mimétique est la variable naturelle. Mais elle se heurte au même mur que tout le projet : **l'énergie du vide**. Tant qu'un mécanisme ne la neutralise pas, y compris dans ses variations, aucune variation de m_e d'origine physique n'est viable.

## Références

- Bagdonaite et al., PRL 114, 071301 (2015) — arXiv:1311.3438 (méthanol, z = 0,89)
- Chamseddine, Mukhanov, Vikman, JCAP 06 (2014) 017 — arXiv:1403.3961 (terme γ, éq. 77 et 82)
- Écrantage caméléon, symmetron et Vainshtein : résultats standard de la littérature des gravités modifiées, rappelés de mémoire
