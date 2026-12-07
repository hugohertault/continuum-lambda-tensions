# Rescaling de Weyl universel : toutes les masses varient ensemble, M_Pl compris

Script : `weyl_g.py`. Date : 5 décembre 2026.

## 1. L'énergie du vide s'annule-t-elle vraiment ?

Point de départ : en repère de Jordan, toutes les masses de particules sont fixes, et seul M_Pl² dépend du boson, M_Pl²(φ) = M₀²(1+F). En repère d'Einstein (g_E = (1+F) g_J), une énergie du vide V_J constante devient

  V_E = V_J / (1+F)²

Cette quantité varie, mais V_E / M_E⁴ = V_J / M_J⁴(φ) reste égal au rapport physique. Ce qui est mesurable est ce rapport sans dimension, et il ne dépend pas du repère.

- **Rescaling vraiment universel** (masses ET M_Pl ensemble) : c'est un changement d'unités, une jauge. V/M_Pl⁴ est constant, le facteur 10⁴⁴ disparaît, mais il ne se passe rien d'observable du tout. Ni H0 ni la matière noire ne changent.
- **Version physique** (masses fixes, G varie) : en repère de Jordan, l'énergie du vide est constante. Elle est donc absorbée une fois pour toutes par la constante d'intégration unimodulaire, sans réglage nouveau. **Oui, le problème 10⁴⁴ est évité**, à trois conditions :
  1. le couplage doit être strictement universel (Λ nu, coupure UV, Λ_QCD) ;
  2. l'anomalie de trace quantique brise l'invariance d'échelle, donc l'universalité n'est qu'approchée ;
  3. on doit accepter que la constante cosmologique observée reste un paramètre libre. Le vieux problème de Λ n'est pas résolu, il est seulement déplacé.

  L'observable n'est alors plus une variation de m_e mais une variation de G.

## 2. Quel ΔG/G faut-il pour H0 ?

Le script calcule l'effet de G_early = G_fac · G₀ avant la recombinaison, avec θ_s fixé. L'estimation H0 ∝ 1/r_s est optimiste.

| G_rec/G₀ | r_s/r_s0 | H0 (approx.) |
|---|---|---|
| 1.04 | 0.981 | 68.8 |
| 1.06 | 0.971 | 69.5 |
| 1.10 | 0.954 | 70.8 |
| 1.18 | 0.921 | 73.3 |

Pour atteindre SH0ES (73), il faut **G plus grand de 16 à 18 % à la recombinaison**. C'est la même dégénérescence que pour une radiation sombre (ΔN_eff ≈ 1.2 à 1.4). Ce scénario est exclu par la queue d'amortissement du CMB : r_s et l'échelle de diffusion de Silk ne varient pas de la même façon.

La littérature confirme qu'avec Planck + DESI, les modèles tenseur-scalaire réalistes ne vont pas au-delà de H0 ≈ 69 à 70 :
- arXiv:2501.15298 : le meilleur cas est Brans-Dicke Galileon, avec une tension SH0ES réduite à 1.2σ, contre 4.5σ en ΛCDM. Ce papier compare aussi la gravité induite, mais je n'ai pas pu lire ses tableaux de résultats.
- Pour comparaison, la recombinaison modifiée avec DESI donne 70.0 ± 1.1 (arXiv:2406.10202), et m_e variable donne 69.41 ± 0.68 (arXiv:2508.09025).

## 3. Contraintes

- **BBN** : G_BBN/G₀ = 0.98 ± 0.06 (95 %, Alvey et al. 1910.10730), donc au plus +4 %. Or θ = 3H est environ 10⁸ fois plus grand à la BBN qu'à la recombinaison. Un couplage F(□φ) croissant avec θ donnerait donc un G_BBN encore plus modifié. Il faudrait une saturation exactement réglée entre les deux époques : c'est un réglage fin.
- **Ġ/G aujourd'hui (LLR)** : (7.1 ± 7.6)·10⁻¹⁴ /an (Hofmann & Müller 2018). Dans le système Terre-Lune, □φ ≈ 0, donc G y est figé et la contrainte LLR est satisfaite automatiquement. C'est le bon côté de l'extinction par □φ.
- **Ġ/G cosmologique moyen** : passer de 1.16 à 1 entre z = 1090 et aujourd'hui donne environ 10⁻¹¹ /an. C'est hors de la borne BBN/CMB de 0.7(+3.8/−4.3)·10⁻¹² /an. Avec +4 %, on obtient 3·10⁻¹² /an, à la limite.
- **5e force (Cassini)** : un scalaire universel propagatif est exclu, mais le φ mimétique ne se propage pas. En revanche, le terme F(□φ)R peut ajouter un degré de liberté supplémentaire, voire un fantôme. C'est un point ouvert à vérifier.

## 4. Coût de l'extinction par □φ

Avec F = δ(□φ/θ_rec)ⁿ, développer M²F(□φ)R/2 produit un terme effectif γ(□φ)², avec γ_eff ≈ n(n−1)δ/6. D'après Chamseddine, Mukhanov et Vikman (2014), la matière noire mimétique acquiert alors une vitesse du son c_s² = γ/(2−3γ) ≈ δ/6 pour n = 2.

- Pour δ = 0.16 (cas SH0ES), c_s² ≈ 0.03.
- Pour δ = 0.04, c_s² ≈ 7·10⁻³.
- La borne GDM de Planck est c_s² < 3.2·10⁻⁶ (99.7 %, Kopp, Skordis & Thomas 1601.05097).
- Il faut donc δ ≲ 2·10⁻⁵, ce qui donne ΔH0 ≈ 0.

## Verdict

1. **Énergie du vide** : le rescaling universel supprime bien le facteur 10⁴⁴. Mais soit c'est une pure jauge, et il n'a aucun effet ; soit c'est un G variable, et l'énergie du vide constante est absorbée une fois, ce qui est un vrai gain conceptuel (sous réserve de l'anomalie).
2. **H0** : il faudrait ΔG/G ≈ +17 % à la recombinaison, ce qui est exclu par la BBN (≤ 4 %), par la queue d'amortissement du CMB et par Ġ/G. Un ΔG/G réaliste de quelques % donne H0 ≈ 68.5 à 69.5, au mieux comparable aux autres solutions précoces.
3. **Extinction par □φ** : elle protège la LLR, mais en faisant de la matière noire mimétique un fluide avec pression. Le CMB force alors δ ≲ 10⁻⁵, ce qui tue l'effet sur H0.

**Conclusion** : la voie Weyl/G variable est cohérente et règle mieux le problème de l'énergie du vide que le portail de Higgs. Mais avec le même boson qui fait la matière noire, elle ne peut pas expliquer H0. Les deux rôles se contredisent via c_s². La seule issue serait que la variation de G passe par un couplage qui ne donne pas de terme (□φ)², par exemple F(φ) au lieu de F(□φ). Mais on perd alors l'extinction locale, et Cassini et la LLR reviennent.
