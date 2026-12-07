# Mimétique et tensions cosmologiques : H₀ et S₈

Date : 5 décembre 2026. Données : DESI DR2 BAO + Pantheon+ + priors CMB Planck 2018 (ΛCDM χ² = 1422,03), plus SH0ES H₀ = 73,04 ± 1,04 km/s/Mpc (Riess et al. 2022 ; la mise à jour JWST de 2025 donne 73,49 ± 0,93).

## Verdict

**Le boson mimétique explique bien le secteur sombre, mais ni la tension de Hubble ni une baisse de S₈.** La raison est structurelle :
- **H₀** : le fluide mimétique a toujours une pression comprise entre −ρ et 0 (p = −V, avec ε ≥ 0). Il ne peut donc jamais se diluer *plus vite* que le rayonnement, ce qui est indispensable à une « énergie noire précoce » qui raccourcit l'horizon sonore. Une phase précoce mimétique rend son énergie à la matière noire au lieu de la faire disparaître. Résultat : H₀ ≤ 68,4 même en imposant SH0ES. Les potentiels tardifs, aussi libres qu'on veut, plafonnent à H₀ = 69,2 (3,7σ de SH0ES).
- **S₈** : le terme γ(□φ)² donne bien une vitesse du son qui freine la croissance. Mais pour descendre à S₈ = 0,79 (DES Y6), il faut γ ≈ 3·10⁻⁷. Cela efface 99 % de la puissance à k ≥ 3 h/Mpc, ce qu'exclut la forêt Lyman‑α. Ce terme rend par ailleurs le modèle instable (fantôme ou instabilité de gradient).
- **Contexte 2026** : la tension S₈ s'est réduite. KiDS‑Legacy (0,815) est en accord avec Planck, et DES Y6 (0,789 ± 0,012) est à 2,6σ. La tension H₀, elle, persiste : 72,7 ± 0,4 pour l'ensemble des échelles de distances, contre environ 69,4 pour les mesures indépendantes de l'horizon sonore (Pantos & Perivolaropoulos 2026).

## A. Potentiel tardif libre + SH0ES

Le mimétique à potentiel libre peut reproduire *n'importe quel* H(z) tardif (`../RAPPORT.md`). On le représente donc par la forme la plus générale testable : une densité d'énergie noire libre en 4 nœuds (z = 0,5 ; 1 ; 1,5 ; 2,5), ainsi que par w0wa. Code : `h0_late.py`.

| Modèle | H₀ sans SH0ES | H₀ avec SH0ES | χ² données (avec SH0ES) | Tension restante |
|---|---|---|---|---|
| ΛCDM | 68,31 | 68,54 | 1423,0 | 4,3σ |
| w0wa | 67,76 | 69,10 | 1418,4 | 3,8σ |
| mimétique libre (4 nœuds) | 67,83 | **69,17** | 1416,2 | **3,7σ** |

C'est un résultat connu et indépendant du modèle : les supernovae fixent la forme de D_L(z), les BAO fixent H₀·r_s, et le CMB fixe r_s. Aucune modification tardive ne peut donc remonter H₀ au‑delà d'environ 69 sans réduire r_s.

## B. Phase précoce mimétique

On ajoute une bosse V(φ) autour de z_c (avec une fraction f de la densité totale et une largeur s en ln a). La solution est exacte en ln a :

  ε a³ = ω_c,tôt − ∫ a³ (dV/d ln a) d ln a ,  bilan net Δω_c = 3 ∫ a³ V d ln a > 0

L'énergie de la bosse finit dans la matière noire. Côté densité totale du secteur sombre, on a d(ε + V)/d ln a = −3ε : la bosse **n'ajoute pas** d'énergie, elle ne fait que ralentir la dilution. C'est le contraire de l'énergie noire précoce axionique, qui ajoute environ 10 % d'énergie puis disparaît en a⁻⁶. Code : `h0_early.py`.

| z_c | H₀ sans SH0ES | H₀ avec SH0ES | f | ω_c tôt → tard | χ² données (avec SH0ES) |
|---|---|---|---|---|---|
| 1500 | 67,75 | 68,39 | 0,012 | 0,117 → 0,118 | 1423,3 |
| 3500 | 68,01 | 68,25 | 0,041 | 0,113 → 0,118 | 1423,3 |
| 8000 | 67,32 | 68,20 | 0,082 | 0,103 → 0,118 | 1423,2 |

La phase précoce mimétique ne fait pas mieux que ΛCDM : H₀ ≈ 68,2–68,4 avec SH0ES. Le fit pousse la largeur à sa borne minimale, ce qui veut dire que les données préfèrent qu'il ne se passe rien. Pour comparaison, l'énergie noire précoce axionique atteint H₀ = 71,0 ± 1,1 avec ACT DR6 + Planck + DESI DR2 (arXiv:2505.08051).

**Limite** : les priors de distance CMB supposent une physique précoce standard. Ce test est indicatif. Le résultat négatif est cependant robuste, car il découle de l'équation d'état (w_sombre ≤ 0) et non du détail de la vraisemblance.

## C. Le terme γ(□φ)² et S₈

La vitesse du son de la poussière mimétique vaut c_s² = γ/(2 − 3γ) (Chamseddine, Mukhanov, Vikman 2014, éq. 82). On calcule la croissance pour chaque k (poussière avec pression, baryons sans), puis σ₈ avec le spectre d'Eisenstein–Hu. Code : `cs_s8.py`.

| γ | c_s / c | S₈ | P/P_ΛCDM à z = 3, k = 1 / 3 / 5 / 10 h/Mpc |
|---|---|---|---|
| 0 | 0 | 0,817 | 1 / 1 / 1 / 1 |
| 10⁻⁹ | 2·10⁻⁵ | 0,817 | 1,00 / 0,99 / 0,96 / 0,85 |
| 10⁻⁸ | 7·10⁻⁵ | 0,816 | 0,98 / 0,86 / 0,66 / 0,17 |
| 10⁻⁷ | 2·10⁻⁴ | 0,806 | 0,85 / 0,21 / 0,01 / 0,004 |
| **3·10⁻⁷** | 4·10⁻⁴ | **0,786 (≈ DES Y6)** | **0,60 / 0,008 / 0,006 / 0,001** |
| 10⁻⁶ | 7·10⁻⁴ | 0,729 | 0,17 / 0,005 / 0,002 / 0,001 |

Une pression de Jeans coupe d'abord les petites échelles. Pour baisser σ₈ de 3 %, elle doit effacer presque toute la structure à k ≳ 2 h/Mpc, alors que la forêt Lyman‑α à z ≈ 2–4 exige de garder la puissance à mieux que quelques dizaines de pour cent jusqu'à k ~ 10 h/Mpc. γ est donc limité à environ 10⁻⁹, et l'effet sur S₈ est alors nul. Pour baisser S₈ sans toucher aux petites échelles, il faudrait au contraire une suppression *tardive et à grande échelle*. Le mimétique‑DESI ne la produit pas : δρ est identique à ΛCDM à 0–2 % près (`../CROISSANCE_DENSITE.md`).

## Bilan du boson mimétique

| Objectif | État |
|---|---|
| Espace‑temps : mode conforme = champ | ✓ par construction (g = (g̃^{αβ}∂φ∂φ) g̃) |
| Matière noire | ✓ comme la matière noire froide, avec un problème de caustiques dans les halos |
| Énergie noire de DESI | ✓ exactement, sans instabilité, mais la valeur de Λ est mise dans le potentiel |
| Croissance (fσ₈, lentilles, amas) | ✓ identique au w0wa ; signature d'environ −3 % d'amas |
| Tension S₈ | ✗ (terme γ exclu par Lyman‑α ; tension par ailleurs réduite en 2026) |
| Tension H₀ | ✗ (w_sombre ≤ 0 interdit l'énergie noire précoce ; tardif plafonné à 69,2) |

Pour aller plus loin sur H₀, il faudrait un *second* ingrédient précoce, à pression positive (w > 1/3), que le mimétique pur ne contient pas. On peut citer le cinétique d'un champ axionique, des neutrinos supplémentaires en interaction ou une variation de la masse de l'électron. On sortirait alors de l'idée « un seul boson ». C'est la conclusion honnête à ce stade.

## Références vérifiées

- Riess et al. 2022 (SH0ES, 73,04 ± 1,04) ; valeur JWST 2025 de 73,49 ± 0,93 citée par Pantos & Perivolaropoulos, arXiv:2601.00650
- DES Collaboration, « Year 6 results: galaxy clustering and weak lensing » — arXiv:2601.14559 (S₈ = 0,789 ± 0,012 ; 2,6σ)
- Wright et al., KiDS‑Legacy — arXiv:2503.19441 (S₈ = 0,815)
- « Impact of ACT DR6 and DESI DR2 for Early Dark Energy and the Hubble tension » — arXiv:2505.08051
- Chamseddine, Mukhanov, Vikman, « Cosmology with mimetic matter », JCAP 06 (2014) 017 — arXiv:1403.3961 (éq. 77 et 82)
