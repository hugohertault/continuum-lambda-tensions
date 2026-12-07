# Couplage direct F(φ)R du boson mimétique et tension de Hubble

Date : 6 décembre 2026. Scripts : `fphi_r.py` (ajustements), `fphi_r_profil.py` (profil de vraisemblance en H₀). Résultats : `fphi_r.json`, `fphi_r_profil.json`.

## Verdict

**F(φ)R réduit la tension mais ne la résout pas.** Avec Planck (approximé) + DESI DR2 + Pantheon+, on obtient **H₀ = 69,6 ± 0,8 km/s/Mpc**, contre 68,2 ± 0,4 en ΛCDM. La tension avec SH0ES descend de **4,4σ à 2,6σ**. Pour cela, G doit être **plus fort de 1,8 % à la recombinaison** (2,9 % si on impose SH0ES).

- Ce qui bloque n'est **pas** la BBN. Avec un profil où G ne varie qu'après la nucléosynthèse, la BBN ne contraint plus rien. Le vrai verrou est la **queue d'amortissement du CMB** : r_s ∝ G^-1/2 mais l'échelle de Silk r_D ∝ G^-1/4, donc leur rapport trahit tout G anormal. S'y ajoute la hauteur des pics, qui fixe ω_c.
- Imposer G plus fort de +8 % (H₀ ≈ 75) coûte Δχ² ≈ +83. C'est exclu.
- L'estimation du coordinateur (plafond vers 69,5) était juste en valeur, mais pour une autre raison : le verrou est le CMB, pas la BBN.

## 1. Modèle

Action dans le repère de Jordan, avec 8πG₀ = 1 :

  S = ∫√-g [ F(φ) R/2 + λ (g^{μν}∂φ∂φ + 1) − V(φ) ] + S_matière

La contrainte mimétique impose φ = t. F(φ) est donc une **fonction libre du temps cosmique**, et G_eff(t) = G₀/F(t).

Équations de fond, dérivées à la main et vérifiées par cohérence 00/ii :
- 00 : 3FH² + 3HḞ = ρ_b + ρ_r + ε + V
- équation de φ (divergence de λ) : **d(εa³)/dt = a³ (−V̇ + Ḟ R/2)**, avec R = 6(Ḣ + 2H²)

Conséquence propre au mimétique : quand F varie, la courbure **verse ou retire de l'énergie à la matière noire mimétique**.
- Pendant l'ère de rayonnement, R ≈ 0 et rien n'est échangé, au terme en □F près.
- Pendant l'ère de matière, ramener G à sa valeur actuelle ajoute environ Δω_c ≈ δ ω_m/2.

Dans le meilleur ajustement, ω_c vaut 0,1214 au départ, 0,1197 à la recombinaison et 0,1209 aujourd'hui. La matière noire tardive est donc d'environ 1 % plus abondante que celle vue par le CMB. C'est une signature testable, mais trop petite pour être utile aujourd'hui.

Profils testés, avec F = 1 − δ S(a) et G_tôt/G₀ = 1/(1−δ) :
- **A « plateau »** : G est fort depuis le début, BBN comprise. Prior BBN : G_BBN/G₀ = 0,98 ± 0,03 (Alvey et al. 1910.10730).
- **B « bosse »** : G ne s'allume qu'après la BBN (z ≈ 10⁵, transition lente) et s'éteint à z_t.

Pour les deux profils, z_t ∈ {150, 400, 800}, toujours après la recombinaison. G est figé aujourd'hui, donc Ġ/G (LLR) ≈ 0 et F′(φ₀) = 0.

## 2. Vraisemblance

Les priors de distance de Planck supposent un G standard, ils sont donc inutilisables ici. On les remplace par un **CMB approché** :
- θ* (100θ* = 1,04110 ± 0,00031), relatif au ΛCDM de Planck calculé avec le même code ;
- le rapport θ_D/θ_s, qui mesure la queue de Silk. Il est calibré pour qu'un G uniforme de +2,2 % compte pour 1σ, ce qui reproduit le résultat Planck TTTEEE seul de Lamine et al. (2407.15553) : G_CMB/G_lab = 1,014 ± 0,022 ;
- les priors ω_b = 0,02237 ± 0,00015 et ω_c(z = 1090) = 0,1200 ± 0,0012.

À cela s'ajoutent DESI DR2 BAO, Pantheon+ (z > 0,01) et, en option, SH0ES (73,04 ± 1,04).

## 3. Résultats

| Modèle | H₀ sans SH0ES | G_rec/G₀ | χ² | H₀ avec SH0ES | G_rec/G₀ | Tension SH0ES (Q_DMAP) |
|---|---|---|---|---|---|---|
| ΛCDM | 68,22 | 1 | 1423,5 | 68,50 | 1 | 4,5σ |
| A, z_t = 400 | 69,36 | 1,016 | 1419,8 | 70,37 | 1,027 | 3,0σ |
| **B, z_t = 400** | **69,55** | **1,018** | **1418,7** | **70,55** | **1,029** | **2,8σ** |
| B, z_t = 800 | 69,48 | 1,017 | 1418,7 | 70,43 | 1,027 | 2,9σ |

La valeur de z_t entre 150 et 800 change très peu les résultats (≤ 0,1 km/s/Mpc).

Profil de vraisemblance en H₀ (profil B, sans SH0ES) : Δχ² = 1 donne **H₀ = 69,6 ± 0,8**. À H₀ = 73, on trouve Δχ² ≈ 26, donc environ 5σ, avec ces seules données.

Coût de δ imposé (B, z_t = 400, sans SH0ES) :

| G_rec/G₀ | H₀ | Δχ² vs ΛCDM |
|---|---|---|
| 1,042 | 71,4 | +4,4 |
| 1,087 | 75,2 | +83 |

Sans SH0ES, les données préfèrent légèrement δ > 0 (Δχ² = −4,8). Cela vient surtout du léger désaccord entre DESI et le CMB sur Ω_m, comme chez Lamine et al. (CMB + DESI : G = 1,020 ± 0,022, H₀ = 69,1 ± 1,0).

## 4. Comparaison avec la littérature

- **Early Modified Gravity** (ξσ²R avec potentiel λσ⁴, Poulin et al. arXiv:2308.12345) : H₀ = 68,9 avec Planck + ACT + SPT + BAO + Pantheon+, et 71,6 ± 0,7 avec SH0ES. La tension passe de 6,4σ à environ 3,3σ. C'est la même famille que notre modèle, et le même ordre de grandeur.
- **G constant différent au CMB** (Lamine et al. 2407.15553) : H₀ = 69,1 ± 1,0 (CMB + DESI DR1).
- **Énergie noire précoce axionique**, pour comparaison : H₀ = 71,0 ± 1,1 (arXiv:2505.08051).

Notre résultat (69,6 ± 0,8) est cohérent avec ces travaux.

## 5. Ce que le cadre mimétique apporte ou non

- **+** Pas de terme (□φ)² : la matière noire reste froide (c_s = 0). Le conflit c_s² de `WEYL_G.md` disparaît.
- **+** G est figé aujourd'hui (F′ = 0), donc la LLR et Cassini sont satisfaits au premier ordre : le couplage à δφ est proportionnel à F′(φ₀) = 0.
- **−** F(φ) est une fonction **arbitraire** du temps. Placer la variation juste autour de la recombinaison est un choix fait à la main, que rien dans le cadre ne prédit. C'est une coïncidence du même type que pour l'énergie noire précoce.
- **−** Même avec cette liberté totale, H₀ plafonne vers 69,5–70,5. La raison est l'invariance du CMB : un G anormal se voit dans le rapport amortissement/horizon sonore.

## Limites

- Le CMB est **approché** : pas de code de Boltzmann, une histoire d'ionisation schématique, et z* par formule d'ajustement avec ω_m·G. Les chiffres sont indicatifs à environ ±0,5 km/s/Mpc. Un vrai test demanderait hi_class avec F(t) imposé, plus ACT DR6.
- Les perturbations ne sont pas traitées : ISW et effet de F sur l'équation de Poisson pendant la transition.
- ACT DR6 et SPT ne sont pas inclus. Ils resserrent la queue d'amortissement, donc ils durciraient plutôt la contrainte.
