# Combler les deux réglages fins du portail de Higgs

Date : 5 décembre 2026. Suite de `RAPPORT.md` (même dossier). Objectif : obtenir Δm_e/m_e ≈ +0,8 % à la recombinaison, et ≈ 0 ensuite, sans réglage.

## Verdict

**Aucun des quatre mécanismes ne supprime un réglage fin.**

| Réglage | Mécanisme testé | Résultat |
|---|---|---|
| (1) Énergie du vide | unimodulaire / mimétique | ✗ seule la partie **constante** est dégravitée ; une variation ΔV(t) gravite toujours |
| (1) Énergie du vide | séquestrage (Kaloper–Padilla) | ✗ il annule la **moyenne** sur tout l'espace‑temps, dominée par aujourd'hui, et non la valeur à la recombinaison |
| (2) Extinction | attracteur de Damour–Polyakov | ✗ Δm_e ne baisse que d'un facteur 10 à 100 avant z = 0,89, alors qu'il faut environ 3·10⁴ ; il faut aussi un second boson dynamique |
| (2) Extinction | couplage à la densité de matière | ✗ **décisif** : les nuages moléculaires où l'on mesure m_e à z = 0,89 ont la densité de l'univers à la recombinaison |

Le dernier point est le plus fort : tout mécanisme où m_e dépend de la densité locale est réfuté par les observations mêmes qui contraignent m_e.

## (1a) Unimodulaire (et donc mimétique) : ce qui est dégravité

En gravité unimodulaire, seule la partie sans trace des équations d'Einstein est imposée :

  R_μν − ¼R g_μν = 8πG (T_μν − ¼T g_μν)

Un terme d'énergie du vide −V(t) g_μν disparaît de cette équation. Mais l'identité de Bianchi, combinée à la conservation totale ∇^μT^{matière}_μν = ∂_ν V (la matière échange de l'énergie avec V quand la vev varie), donne

  R + 8πG T^{matière} − 32πG V(t) = 4Λ_c  ⇒  G_μν + [Λ_c + 8πG V(t)] g_μν = 8πG T^{matière}_μν

**Une constante est absorbée dans Λ_c, mais toute variation de V réapparaît intégralement.** C'est le même mécanisme que chez Josset–Perez–Sudarsky (Λ_eff = Λ_c + ∫J). Le mimétique, qui fixe lui aussi le mode conforme, hérite du même comportement. ΔV ≈ 3,7·10⁶ GeV⁴ à la recombinaison reste donc environ 2·10⁴⁴ fois la densité de l'univers à cette époque.

## (1b) Séquestrage

Dans le séquestrage (Kaloper & Padilla 2014 ; version locale 2016), la contrainte globale impose Λ_eff = ¼⟨T⟩, où ⟨…⟩ est la moyenne sur **tout** l'espace‑temps. On en déduit que l'énergie du vide effective vaut V(t) − ⟨V⟩.
- Pour les transitions de phase précoces (électrofaible, QCD), le résidu tardif est petit, car l'avant‑transition occupe un 4‑volume minuscule. C'est l'argument « les transitions de phase sont automatiquement petites » des auteurs.
- Pour notre cas, la moyenne est dominée par les époques tardives, où ΔV = 0. À la recombinaison, l'énergie effective vaut ΔV(t_rec) − ⟨V⟩ ≈ ΔV, **non compensée**. Le séquestrage traite la valeur moyenne, pas une bosse transitoire.

(Il s'agit de ma dérivation à partir de la structure Λ_eff = ¼⟨T⟩. Les résumés consultés ne détaillent pas ce cas.)

**Cas plus favorable, mais insuffisant** : faire varier directement le couplage de Yukawa de l'électron plutôt que la vev. On évite alors le terme électrofaible (10⁸ GeV⁴). Il reste la variation de l'énergie de point zéro de l'électron, ~ m_e⁴ δ/(16π²) ~ 10⁻¹⁷ GeV⁴, encore environ **10²⁰ fois** ρ(z_*). C'est vrai de *tout* modèle à m_e variable ; la littérature cosmologique le passe sous silence.

## (2a) Attracteur de Damour–Polyakov

Il faut un scalaire χ (en unités de M_P) couplé à la trace de la matière, avec A(χ) = e^{κχ²/2}, plus un couplage non universel à l'électron δ ln m_e = ξχ. L'équation de Damour–Nordtvedt, en N = ln a, s'écrit :

  (2/3)χ'' + (1 − w)χ' = −(1 − 3w) κ χ ,  avec (1 − 3w)ρ = ρ_m + 4ρ_Λ (le rayonnement ne source pas)

Intégration de z = 10⁶ à 0 pour κ ∈ [0,1 ; 100], en normalisant δ(1100) = 0,8 % (`dp_attractor.py`) :

| κ | δ(0,89)/δ(1100) | max sur z < 1 | δ(0,89) | dérive aujourd'hui |
|---|---|---|---|---|
| 0,1 | 0,53 | 0,53 | 4·10⁻³ | 4·10⁻¹⁴ /an |
| 1 | 8·10⁻³ | 9·10⁻³ | 6,5·10⁻⁵ | 4·10⁻¹⁵ /an |
| 3 | 7·10⁻³ | 7·10⁻³ | 5,5·10⁻⁵ | 5·10⁻¹⁵ /an |
| 30 | 3·10⁻³ | 6·10⁻³ | 2,5·10⁻⁵ | 2·10⁻¹⁴ /an |
| 100 | 0,12 | 0,17 | 9·10⁻⁴ | 2·10⁻¹³ /an |
| **Bornes** | | | **\|Δμ/μ\| ≲ 3·10⁻⁷** (méthanol, 2σ) | **1,1·10⁻¹⁶ /an** (horloges) |

L'amortissement maximal est ∝ a^{−3/4} en ère de matière, soit un facteur (1,89/1101)^{3/4} ≈ 10⁻². Il manque **un facteur 100 au moins** pour les quasars et 40 pour les horloges. Il faut de plus un scalaire dynamique, alors que le boson mimétique (φ = t) n'a pas de dynamique propre : on sort du cadre « un seul boson ».

## (2b) Couplage à la densité de matière (trace)

C'est l'idée la plus naturelle : m_e dépend de la densité ambiante (δ ∝ ρ^n), forte à la recombinaison et nulle aujourd'hui. Ordres de grandeur :

| Milieu | Densité (g/cm³) |
|---|---|
| Univers à z = 1100 (matière totale) | 3,6·10⁻²¹ |
| **Nuage moléculaire, n(H₂) = 10²–10⁴ cm⁻³** (là où l'on mesure le méthanol à z = 0,89) | **3·10⁻²² – 3·10⁻²⁰** |
| Milieu intergalactique aujourd'hui | ~ 10⁻³⁰ |
| Terre (horloges atomiques) | 5,5, soit 1,5·10²¹ × ρ(z = 1100) |

- Si δ croît avec la densité, il est maximal sur Terre : m_e changerait de façon absurde dans les laboratoires.
- Si δ décroît avec la densité (caméléon), il est plus grand aujourd'hui qu'à la recombinaison : c'est le sens inverse de ce qu'on veut.
- Une « bande passante » centrée sur ρ ~ 10⁻²¹ g/cm³ toucherait précisément les nuages moléculaires de la galaxie absorbante de PKS 1830−211. Elle y donnerait δ ≈ 0,8 %, alors que la mesure impose Δμ/μ = (−1,0 ± 1,3)·10⁻⁷ (Bagdonaite et al. 2015). **Exclu d'un facteur 3·10⁴.**

**Aucune fonction de la densité locale ne passe.** Il faudrait une dépendance au *temps cosmique*, ce que fait justement le mimétique (φ = t), mais celle‑ci exige une fonction g(t) réglée à la main.

## Conclusion

| Ingrédient | Statut |
|---|---|
| Δm_e/m_e ≈ +0,8 % → H₀ ≈ 69,4 (3,4σ) | possible avec le portail mimétique |
| Énergie du vide de la variation | **non résolu** (10⁴⁴ via la vev, 10²⁰ via le Yukawa) ; ni l'unimodulaire ni le séquestrage n'agissent sur une variation transitoire |
| Extinction automatique avant z ≈ 1 | **non résolu** ; l'attracteur est trop lent (facteur ≥ 100), le couplage à la densité est réfuté par les nuages moléculaires |

Le portail de Higgs du boson mimétique reste une **paramétrisation** cohérente d'une m_e variable, et non une explication. Les deux réglages fins sont ceux de toute la classe « m_e variable » : ils ne viennent pas d'un défaut du boson en particulier.

## Références vérifiées

- Bagdonaite et al., « Robust constraint on a drifting proton‑to‑electron mass ratio at z = 0,89 from methanol », PRL 114, 071301 (2015) — arXiv:1311.3438 : Δμ/μ = (−1,0 ± 0,8_stat ± 1,0_sys)·10⁻⁷
- Kaloper & Padilla, « Sequestering the standard model vacuum energy », PRL 112, 091304 (2014) ; « Vacuum energy sequestering: the framework and its cosmological consequences » — arXiv:1406.0711
- Godun et al., PRL 113, 210801 (2014) (horloges : μ̇/μ = 0,2(1,1)·10⁻¹⁶ /an)
- Josset, Perez, Sudarsky, PRL 118, 021102 (2017) — arXiv:1604.04183
- Damour & Polyakov, Nucl. Phys. B 423, 532 (1994) ; Damour & Nordtvedt, PRL 70, 2217 (1993) (de mémoire, non revérifiés)
