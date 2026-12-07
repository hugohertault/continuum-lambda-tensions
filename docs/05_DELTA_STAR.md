# Peut-on dériver l'amplitude δ_* du couplage m_e(I) ?

Date : 7 décembre 2026. Suite de `ME_SATURATION.md` §6. Point 3 de la consolidation avant le papier.

## Verdict

**Non, pas dans les axiomes actuels.** Le cadre fixe la *forme* du couplage, mais pas son *amplitude*.
- La forme : exposant n = 1/2 (champ moyen), extinction prédite à z = 11.3 (ρ_r = 3ρ_Λ), rapport BBN 2.03.
- L'amplitude δ_* dépend de trois constantes microscopiques qui n'apparaissent qu'à travers une seule combinaison. Elle reste donc **un paramètre libre**, ajusté par les données.

L'obstacle n'est pas seulement l'absence de microphysique. La variation de l'énergie de point zéro de l'électron vaut environ 6·10²⁰ fois la densité de l'univers à la recombinaison. Dans le secteur mimétique, elle ne serait pas « oubliée » : elle serait convertie en poussière (§3). Toute dérivation de δ_* doit donc commencer par un mécanisme qui empêche l'énergie de point zéro de graviter. C'est un problème commun à tous les modèles de constantes variables, mais notre cadre le rend explicite.

## 1. Ce que fixent les données

δ_* est contraint entre environ 0.5 % et 1 % selon la combinaison :
- P-ACT + DESI + Pantheon+ : 0.53 % au meilleur ajustement ;
- Planck-lite : 0.68 % ;
- avec SH0ES : 1.0 %.

Le postérieur MCMC final (P-ACT + SPT-3G + lensing PR4 + lensing SPT-3G + DESI + Pantheon+, HMcode) donne **δ_* = 0.53 ± 0.35 %** (`chains/summary_meBBN_pact_lens_spt_sptlens_nl.json`).

## 2. Champ moyen : la forme est fixée, l'amplitude non

Dans la lecture « transition de phase » (ME_SATURATION §1), I/I_m joue le rôle d'une température réduite. On écrit une énergie libre de Landau pour le paramètre d'ordre ψ :

  F(ψ) = A (I − I_m) ψ² + B ψ⁴  ⇒  ψ² = A I_m X / (2B)  pour I < I_m,  X = 1 − I/I_m = 3 w_tot,

et un couplage de Yukawa y ψ ē e. On obtient :

  δm_e/m_e = (y/m_e) √(A I_m / 2B) · X^{1/2} ≡ g · X^{1/2},  donc δ_* = g · X_*^{1/2}, avec X_*^{1/2} = 0.49.

- **Fixé par le cadre** : l'exposant 1/2, le zéro exact à I = I_m (z = 11.3), et le rapport BBN/recombinaison.
- **Non fixé** : g = (y/m_e)√(A I_m/2B). Les données donnent g ≈ 0.011 ± 0.007.

Valeurs « naturelles » que le cadre pourrait fournir sans microphysique :
- **g ~ 1** (ψ est I lui-même, couplage d'ordre 1) : δ_* ≈ 0.5. C'est exclu par un facteur environ 70.
- **g ~ (m_e/M_P)^k** (couplage gravitationnel) : δ_* ≈ 0. Aucun effet.

La valeur requise, g ~ 10⁻², est petite sans être minuscule. Elle est du même ordre que la constante de structure fine (2α = 0.0146), mais rien ne justifie ce rapprochement : c'est de la numérologie, à ne pas utiliser dans le papier.

## 3. L'énergie de point zéro : le vrai verrou

Une boucle de Dirac donne ρ_vac ∝ −m_e⁴ ln(m_e²/μ²)/(16π²). Une variation δ de m_e entre z = 1090 et z = 11 change donc l'énergie du vide de :

| δ_* | Δρ_vac | Δρ_vac / ρ(z = 1090) | Δρ_vac / ρ_Λ aujourd'hui |
|---|---|---|---|
| 0.5 % | 8.6·10¹⁸ eV⁴ | 4·10²⁰ | 3·10²⁹ |
| 0.7 % | 1.2·10¹⁹ eV⁴ | 6·10²⁰ | 5·10²⁹ |
| 1.0 % | 1.7·10¹⁹ eV⁴ | 9·10²⁰ | 7·10²⁹ |

(Le logarithme d'ordre 1 est omis.)

**Spécificité mimétique.** En relativité générale, une énergie du vide qui varie viole l'identité de Bianchi : on sait qu'il manque quelque chose. Dans le cadre mimétique, φ = t, donc toute densité homogène qui dépend du temps est indiscernable d'un potentiel V(φ). L'équation ε̇ + 3Hε = −V̇ la convertit alors en **poussière mimétique**.

La baisse de m_e entre la recombinaison et z = 11 créerait ainsi une poussière d'environ 10²⁰ fois la densité ambiante. L'univers serait immédiatement fermé. Il n'y a ni incohérence formelle ni signal d'alarme : le résultat est simplement catastrophique. Le cadre ne cache pas le problème, il le rend observable.

**Condition nécessaire.** Pour toute dérivation de δ_*, la *variation temporelle* de l'énergie de point zéro de l'électron doit être découplée de la gravité à mieux qu'une partie sur ~10²¹. C'est la même exigence que pour la constante cosmologique, appliquée ici à une différence entre deux époques et non à une valeur absolue.

## 4. Pistes de sortie (aucune n'est encore un résultat)

1. **Séquestration de l'énergie du vide** (Kaloper et Padilla 2014). Des contraintes *globales* (moyennes sur l'espace-temps) annulent l'énergie du vide à toutes les boucles. Le parallèle avec notre cadre est réel : I est lui aussi une grandeur globale (papier 2). Mais la séquestration n'annule que la *moyenne* d'espace-temps, et une variation qui a lieu pendant l'histoire laisse un résidu. Il faudrait montrer que le résidu suit I et s'annule avec lui.
2. **La fermeture comme condition d'auto-cohérence.** La loi I = (1 − 3w_tot)/10 relie I à la trace totale. Si Δρ_vac gravitait, w_tot changerait d'environ 10²⁰ et la fermeture serait violée. La fermeture *exige* donc que le point zéro ne gravite pas, mais elle ne fournit pas de mécanisme. C'est un argument de cohérence, pas une dérivation (ME_SATURATION §6 le notait déjà).
3. **Gravité unimodulaire.** Elle est proche du mimétique (multiplicateur de Lagrange, Λ comme constante d'intégration) et retire l'énergie du vide *constante*. Une énergie du vide qui varie doit encore être conservée par échange avec autre chose, ce qui ramène au §3.
4. **Variation de α au lieu de m_e.** Le problème est identique (point zéro électromagnétique), et α est moins efficace pour H₀.

## 5. Ce que cela implique pour le papier

- Présenter δ_* comme **un paramètre phénoménologique unique**, avec son postérieur. Le gain du cadre est structurel : forme du couplage, extinction prédite à z = 11.3, rapport BBN, plafond H₀ ≈ 69–70. Ce n'est pas une prédiction d'amplitude.
- Énoncer explicitement le **problème de l'énergie de point zéro** comme question ouverte, partagée par tous les modèles de m_e variable, qui l'ignorent en général. Le cadre mimétique a le mérite de la transformer en contrainte quantitative (poussière créée).
- Si l'on veut aller plus loin : le chantier théorique est « séquestration globale suivant I ». C'est un papier en soi, pas un prérequis de celui-ci.

Calcul : chiffres du §3 reproductibles avec ρ_c0 = 1.0537·10⁻⁵ h² GeV/cm³, h = 0.68, ω_m = 0.142, et Δρ = m_e⁴ δ/(4π²).
