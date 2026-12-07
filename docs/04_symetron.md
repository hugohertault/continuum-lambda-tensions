# Un symétron porté par le mode conforme ?

Date : 6 décembre 2026. Code : `symetron.py`, sortie `symetron.json`. Suite de `../higgs/ECRANTAGE_COURBURE.md`, `../halos/RAPPORT.md` et `../tensions/puits-negatif/RAPPORT.md`.

## Question

Le champ qui porte l'espace-temps (φ, l'horloge mimétique) peut-il avoir une masse effective qui dépend de la densité ambiante, tachyonique dans le vide et stable dans la matière, comme un symétron ?

## Verdict

**Non, et l'échec est structurel, pas une affaire de paramètres.** Les trois façons de construire un symétron avec le mode conforme échouent pour trois raisons distinctes.

| Construction | Ce qui se passe | Chiffre clé |
|---|---|---|
| A. Potentiel symétron V(φ) + ρ φ²/2M² sur φ lui-même | φ n'a pas de masse : la contrainte linéarisée donne δφ̇ = Φ, sans V_eff'' ni ρ. Le potentiel effectif ne fait que transférer de l'énergie à la poussière. | m²_eff = −μ² + ρ/M² **n'apparaît nulle part** |
| B. Couplage à la matière A(φ) (le « symétron » des masses) | φ = temps propre, identique partout à |Φ|/c² près. A(φ) varie donc avec le temps cosmique **de la même façon dans la Terre et dans un vide** : aucun écrantage possible. | contraste de φ ≤ 10⁻⁵ contre O(1) requis ; |d ln A/d(H₀t)| < 2·10⁻³ (LLR) |
| C. Symétron en □φ = θ (la seule quantité locale qui distingue halos et vides) | Il faut un terme f(□φ). Le spectre des perturbations est alors soit un fantôme (f'' entre 0 et 2/3), soit instable par gradient (ailleurs). Changer de signe avec la densité fait seulement passer d'une maladie à l'autre. | dans le vide, |c_s| < 7·10⁻⁵ km/s si la théorie vaut jusqu'au parsec |

**La différence avec un vrai symétron.** L'instabilité tachyonique d'un symétron est bénigne : son taux est borné par μ ~ H₀, et elle s'arrête au minimum du potentiel. Le seul analogue disponible pour le mode conforme est l'instabilité de gradient, dont le taux k|c_s| croît sans limite aux petites échelles. Ce n'est pas un mécanisme, c'est la maladie connue depuis 2017.

## 1. Construction A : le mode conforme n'a pas de masse

Avec g^{μν}∂φ∂φ = −1 et φ = t + δφ en jauge newtonienne, l'ordre 1 de la contrainte donne (calcul sympy) :

  2Φ − 2 ∂_t δφ = 0, soit δφ̇ = Φ.

C'est une équation du premier ordre qui fixe δφ par la géométrie. Le potentiel V_eff(φ) = −μ²φ²/2 + λφ⁴/4 + ρφ²/2M² entre seulement dans l'équation de λ, donc dans la densité de la poussière :

  dε/dt + 3Hε = −dV/dt − ρ_m dA/dt.

Un symétron ordinaire a m² = −μ² + ρ/M² + 3λφ² : ce terme n'a aucun endroit où se loger ici. **Vérifié** : le point « pas d'onde, donc pas de tachyon » du message précédent est confirmé, y compris au sommet du cosinus.

## 2. Construction B : un couplage A(φ) ne peut pas être écranté

Un symétron écrante parce que la valeur du champ dans un objet dense est fixée par la densité **locale**. Ici, la valeur de φ est le temps propre, et les horloges ne se désynchronisent que de |Φ|/c² :

| Environnement | δφ / t₀ |
|---|---|
| surface de la Terre | 7·10⁻¹⁰ |
| Soleil à 1 UA | 10⁻⁸ |
| Voie lactée | 10⁻⁶ |
| centre d'amas | 10⁻⁵ |
| vide cosmique | −10⁻⁵ |

Un symétron demande que φ passe de 0 (dense) à sa valeur du vide, soit un contraste d'ordre 1. Il manque **un facteur 10⁵**. Toute fonction A(φ) agit donc comme une variation universelle des masses dans le temps, contrainte par la télémétrie laser lunaire : |Ġ/G| ≲ 1,5·10⁻¹³ par an (2σ, Hofmann & Müller 2018), soit |d ln A/d(H₀t)| < 2·10⁻³ aujourd'hui.

**Le seul effet « environnemental » réel** : la poussière mimétique reçoit localement −ρ_m dA/dt, proportionnel à la densité de matière ambiante. C'est bien un comportement qui suit la densité, mais sans seuil ni changement de phase, et borné à 0,2 % de la masse baryonique par temps de Hubble. C'est négligeable.

## 3. Construction C : un symétron en □φ alterne fantôme et instabilité

□φ = θ, le taux d'expansion local, vaut 3H dans les vides et ≈ 0 ou négatif dans les halos (ce qui correspond bien à la « contraction » de la question). Un symétron qui en dépend s'écrit avec un terme f(□φ). L'action quadratique des perturbations (Firouzjahi, Gorji, Hosseini Mansoori 2017, éq. 24-26) est

  S₂ = ∫ a³ [ (3 − 2/f'') Ṙ² + (∂R)²/a² ],  c_s² = f''/(2 − 3f'').

| f''(θ) | terme cinétique | c_s² | diagnostic |
|---|---|---|---|
| −0,5 | +7 | −0,14 | instabilité de gradient |
| −10⁻³ | +2003 | −5·10⁻⁴ | instabilité de gradient |
| +10⁻¹⁰ | −2·10¹⁰ | +5·10⁻¹¹ | fantôme |
| +10⁻³ | −1997 | +5·10⁻⁴ | fantôme |
| +0,5 | −1 | +1 | fantôme |
| +1 | +1 | −1 | instabilité de gradient |

Il n'existe aucune valeur saine. Un f'' qui change de signe avec θ (« tachyonique dans le vide, stable dans la matière ») place les vides dans le régime instable par gradient et les halos dans le régime fantôme. Zheng, Shen, Mou & Li (2017) confirment que les extensions f(□φ) ne guérissent pas le problème.

Dans le vide, il faudrait que l'instabilité fasse moins d'un e-fold en un temps de Hubble jusqu'à la plus petite échelle k où la théorie s'applique : |c_s| < aH/k.

| k_max | |c_s| maximal |
|---|---|
| 1 Mpc⁻¹ | 67 km/s |
| 1 kpc⁻¹ | 0,07 km/s |
| 1 pc⁻¹ | 7·10⁻⁵ km/s |
| 1 UA⁻¹ | 3·10⁻¹⁰ km/s |

Sans coupure physique, c_s doit être nul, ce qui ramène au mimétique pur.

## 4. Remarque de littérature

Même un symétron **indépendant** (un second scalaire, sans lien avec le mode conforme) ne peut pas produire l'énergie noire : les théorèmes de Wang, Hui & Khoury (2012) montrent que les champs écrantés de ce type (caméléon, symétron, dilaton) ont une portée ≲ Mpc et ne peuvent pas accélérer l'expansion. Ils ne peuvent qu'ajouter une 5ᵉ force à petite échelle.

## Ce qui reste vrai dans l'intuition de départ

- Le mode conforme réagit bien à la densité ambiante, mais **par la gravité ordinaire** : sa poussière se contracte vers les régions denses, θ devient négatif, et c'est ce qui mène aux caustiques des halos.
- Le comportement le plus proche d'une « amplification » se trouve dans le puits négatif (`../tensions/puits-negatif/`), qui est rejeté par le CMB.

## Sources

- Firouzjahi, Gorji, Hosseini Mansoori, *Instabilities in mimetic matter perturbations*, arXiv:1703.02923
- Zheng, Shen, Mou, Li, *On (in)stabilities of perturbations in mimetic models with higher derivatives*, arXiv:1704.06834
- Ijjas, Ripley, Steinhardt, *NEC violation in mimetic cosmology revisited*, arXiv:1604.08586
- Wang, Hui, Khoury, *No-go theorems for generalized chameleon field theories*, arXiv:1208.4612
- Hofmann & Müller, *Relativistic tests with lunar laser ranging*, CQG 35, 035015 (2018) (valeur Ġ/G de mémoire, non revérifiée en ligne)
