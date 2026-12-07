# Une masse de l'électron fixée par la saturation d'intrication I

Date : 6 décembre 2026. Suite de `RAPPORT.md` (même dossier), qui concluait que la masse de l'électron est le seul levier H₀ qui survive à la deuxième loi et au CMB complet, et de `../../higgs/REGLAGES_FINS.md`, qui montrait que ses deux réglages fins résistent aux mécanismes connus.

Code : `class_varG.patch` (contient aussi la modification de `background_varconst_of_z`, variable d'environnement VARME_N), `fits_x.py`, `fits_bbn.py`. Résultats : `fits_meP*.jsonl`.

## Verdict

1. **Le réglage fin de l'extinction disparaît.** Si m_e dépend de l'écart de la saturation I à sa valeur « matière » (I_m = 0,1), du seul côté rayonnement, alors m_e reprend sa valeur actuelle exactement quand w_tot = 0, c'est‑à‑dire quand ρ_rayonnement = 3ρ_Λ : à **z = 11,3**, sans paramètre. Les contraintes des quasars (z = 0,89) et des horloges atomiques sont satisfaites identiquement.
2. **I doit rester global, comme le dit l'article 2.** I est la saturation du diamant de Hubble : un seul nombre à chaque instant cosmique, sans fluctuation sous l'horizon. Avec cette lecture, m_e(t) est uniforme et rigoureusement constant depuis z = 11,3 : aucun effet local, aucune 5ᵉ force. *Correction de la première version* : la réécriture locale 10 I = 3R/(□φ)² vaut X = Ω_k − 3Ω_Λ localement. Elle rallumerait l'effet dans les régions sous‑denses à z ≳ 2, où la courbure locale dépasse 3Ω_Λ, ce que la forêt Lyman‑α exclut très probablement (§3).
3. **Dans CLASS complet, il donne le même H₀ que le saut instantané** : 69,25 (70,6 avec SH0ES), tension 2,8σ.
4. **La BBN choisit l'exposant.** L'électron est 2 fois (n = 1/2) ou 4 fois (n = 1) plus décalé à la nucléosynthèse qu'à la recombinaison. Avec la contrainte BBN : n = 1 est exclu (H₀ retombe à 68,7) ; **n = 1/2 survit avec H₀ = 69,1 et une tension de 3,4σ**, contre 4,3σ en ΛCDM.
5. **ACT DR6 (P-ACT) confirme tout à 0,2 près** : m_e(I) + BBN donne H₀ = 69,0 et 3,4σ ; le modèle complet 67,8 et 4,1σ (§5 ter).
6. **Avec le signal DESI (modèle complet), le gain fond** : H₀ = 68,0 (69,6 avec SH0ES), tension 4,0σ. L'énergie noire évolutive et la masse de l'électron tirent H₀ en sens contraire (§5 bis).
7. **Ce qui reste** : l'énergie de point zéro de l'électron (environ 10²⁰ fois trop grande, comme pour toute m_e variable), et un ansatz motivé mais pas encore dérivé. La prédiction testable est Y_P légèrement au‑dessus du standard, avec δ_BBN ≈ 2 δ_rec.

## 1. L'idée : m_e suit la saturation du diamant de Hubble

Le portail m_e demande une fonction du temps qui vaut environ +1 % à la recombinaison et qui s'annule avant z ≈ 1 (quasars : |Δμ/μ| ≲ 3·10⁻⁷ à z = 0,89 ; horloges : |μ̇/μ| ≲ 10⁻¹⁶ par an). Les essais précédents la cherchaient dans la densité locale, ce qui est réfuté par les nuages moléculaires, ou dans un attracteur dynamique, trop lent d'un facteur 100.

Le cadre des articles 2 et 3 fournit une horloge globale prête à l'emploi : la saturation I = (1 − q)/5 = (1 − 3w_tot)/10. Son histoire est fixée par le contenu de l'univers :

- rayonnement : I = 0 ;
- poussière : I = 0,1 (valeur « matière », notée I_m) ;
- de Sitter : I = 0,4.

**Ansatz** : la masse de l'électron dépend de l'écart à la valeur matière, et seulement du côté « rayonnement » :

  m_e/m_e0 = 1 + δ_* [X/X_*]^n,  X = max(0, 1 − I/I_m) = max(0, 3 w_tot),

où X_* = X(z = 1090) = 0,243 et δ_* est l'écart à la recombinaison, seul paramètre libre.

Lecture « transition de phase » : I/I_m joue le rôle d'une température réduite. Pour I < I_m (univers encore partiellement conforme, w_tot > 0), un paramètre d'ordre ψ ∝ (1 − I/I_m)^{1/2} est non nul (champ moyen). Pour I ≥ I_m il s'annule exactement.
- Un couplage de Yukawa **linéaire** ψ ē e donne n = 1/2.
- Un couplage **quadratique** ψ² ē e (ou ψ²|H|², type portail de Higgs) donne n = 1.

## 2. L'extinction est automatique, et l'instant est prédit

X s'annule quand w_tot = 0, c'est‑à‑dire quand ρ_rayonnement = 3ρ_Λ. Avec les paramètres de Planck, cela arrive à **z = 11,3**, sans aucun réglage : c'est le seul instant où la pression du rayonnement compense celle du vide. La deuxième loi garantit que I ne redescend jamais sous I_m ensuite, donc m_e reste exactement égal à sa valeur actuelle pour toujours.

| z | 10⁹ (BBN) | 3400 | 1500 | **1090** | 300 | 50 | 20 | 11,3 | 0,89 (quasars) | 0 (horloges) |
|---|---|---|---|---|---|---|---|---|---|---|
| X | 1 | 0,50 | 0,31 | 0,243 | 0,081 | 0,015 | 0,005 | 0 | 0 | 0 |
| δ/δ_*, n = 1/2 | 2,03 | 1,44 | 1,12 | 1 | 0,58 | 0,25 | 0,15 | 0 | **0 exactement** | **0 exactement** |
| δ/δ_*, n = 1 | 4,12 | 2,06 | 1,26 | 1 | 0,33 | 0,06 | 0,02 | 0 | 0 | 0 |

Le second réglage fin de `REGLAGES_FINS.md` disparaît : les contraintes des quasars et des horloges sont satisfaites identiquement, et non par un facteur d'amortissement.

## 3. Global et non local : pourquoi la forme locale ne marche pas

**Forme globale (retenue).** Dans le mimétique, φ = t, et y_e(φ) est une fonction du temps cosmique. Le principe de saturation choisit cette fonction : y_e(t) = 1 + δ_* [X(t)/X_*]^{1/2}, où X(t) est lu sur l'expansion moyenne. Conséquences :
- m_e est uniforme sur chaque tranche φ = cte, à |Φ|/c² près (10⁻⁵), et y_e′ = 0 exactement depuis z = 11,3. Il n'y a donc ni 5ᵉ force, ni violation du principe d'équivalence, ni dérive des horloges, ni effet dans les nuages moléculaires : pas « petits », nuls.
- L'énergie électronique perdue ou gagnée quand m_e change est échangée avec le potentiel mimétique (même mécanisme que V(t)) ; elle vaut δ × ρ_e ~ 10⁻⁵ δ ρ_b, négligeable.
- Au passage par z = 11,3, dy_e/dt diverge comme (t_c − t)^{-1/2} pour n = 1/2. C'est sans conséquence observable (m_e ne fait que rejoindre sa valeur, pendant les âges sombres), mais une version lissée (largeur ≪ 1 en ln a) serait plus propre.
- C'est une loi **non locale** au sens de la théorie des champs, comme le séquestrage ou l'unimodulaire. C'est cohérent avec l'article 2, où l'équilibre n'existe qu'à l'échelle de l'horizon, mais il faut l'assumer.

**Forme locale (rejetée).** Avec □φ = θ (expansion de la congruence de l'horloge), on peut écrire 10 I = 3R/(□φ)². Pour une région de poussière + Λ de courbure locale k, cela donne X_local = Ω_k,loc − 3Ω_Λ,loc. Aujourd'hui, même un vide profond (δ = −0,8) a Ω_k,loc ≈ 0,46 < 3Ω_Λ,loc ≈ 1,4, donc X = 0. Mais à z ≈ 3, Ω_Λ ≈ 0,03, et il suffit d'une sous‑densité modérée (Ω_k,loc ≳ 0,1) pour rallumer X ≈ 0,1–0,3, soit δm_e ≈ 0,5–0,9 δ_*. La raie Lyman‑α (∝ m_e) y serait décalée d'environ 0,5 %, soit un faux mouvement d'environ 1500 km/s corrélé à la densité, bien au‑delà de ce que tolèrent le spectre de la forêt Lyman‑α et ses BAO (estimation, non calculée en détail). La forme locale est aussi singulière aux caustiques des halos, où □φ diverge.

## 4. Ajustements CLASS complets

Même vraisemblance que `RAPPORT.md` §4 (plik-lite + DESI DR2 + Pantheon+, SH0ES en option). Le profil m_e(z) remplace le saut instantané (`VARME_N`, transition à z = 0, c'est X qui éteint l'effet).

| Modèle | δ_* sans SH0ES | H₀ | χ² | δ_* avec SH0ES | H₀ | χ² | Tension | S₈ |
|---|---|---|---|---|---|---|---|---|
| ΛCDM | 0 | 68,30 | 2009,6 | 0 | 68,70 | 2028,5 | 4,3σ | 0,81 |
| m_e, saut instantané à z = 50 | 0,79 % | 69,26 | 2006,5 | 1,76 % | 70,60 | 2013,9 | 2,7σ | 0,82–0,83 |
| **m_e ∝ X^{1/2}** | **0,78 %** | **69,25** | **2006,5** | **1,80 %** | **70,64** | **2014,4** | **2,8σ** | 0,82–0,83 |
| m_e ∝ X | 0,72 % | 69,16 | 2006,7 | 1,50 % | 70,38 | 2015,2 | 2,9σ | 0,82 |

Le profil ne coûte rien au CMB : à δ_* égal, il est indiscernable du saut instantané. Le gain sur H₀ est donc celui, connu, d'une masse d'électron variable (H₀ ≈ 69,3 ; 70,6 avec SH0ES), mais il est maintenant obtenu sans fonction du temps réglée à la main.

## 5. La nucléosynthèse, test décisif de l'exposant

À la BBN, X = 1, donc δ_BBN = δ_*/X_*^n : **2,03 δ_*** pour n = 1/2 et **4,12 δ_*** pour n = 1. Contrainte BBN sur m_e (arXiv:2602.05720, réseau PRIMAT) : m_e/m_e0 = 0,998 ± 0,014, soit δ_BBN ≤ +2,2 % à 2σ. L'hélium‑4 domine cette contrainte, car Y_P monte avec m_e.

Ajustements CLASS avec ce prior BBN ajouté au χ² (`fits_bbn.py`, χ²_BBN = ((δ_BBN + 0,002)/0,014)²) :

| Modèle + BBN | δ_* | δ_BBN | H₀ | χ² (dont BBN) | Tension SH0ES | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 0 | 0 | 68,30 | 2009,6 | 4,3σ | 0,81 |
| **n = 1/2** | 0,68 % | 1,4 % | **69,14** | 2008,0 (1,3) | **3,4σ** | 0,82 |
| n = 1/2 + SH0ES | 1,05 % | 2,1 % | 69,82 | 2019,7 (2,8) | — | 0,82 |
| n = 1 | 0,27 % | 1,1 % | 68,69 | 2008,9 (0,9) | — | 0,81 |

- **n = 1 (couplage quadratique, type portail de Higgs) est tué par la BBN** : l'électron serait 4 fois plus décalé à la nucléosynthèse, et le gain sur H₀ disparaît (68,7).
- **n = 1/2 (couplage de Yukawa linéaire au paramètre d'ordre) survit** : H₀ = 69,1, tension 3,4σ, avec un électron plus lourd de 0,7 % à la recombinaison et de 1,4 % à la nucléosynthèse.
- **Prédiction** : δ_BBN ≈ 2 δ_rec, rapport fixé par le seul exposant. Y_P doit être légèrement plus élevé que la prédiction standard : avec δ_BBN ≈ 1,4 %, l'écart est d'environ 1σ sur les mesures actuelles d'hélium. Les mesures de Y_P par le CMB (Simons Observatory, CMB‑S4) et les nouvelles abondances spectroscopiques le testeront.

*Limite* : CLASS calcule Y_P avec m_e standard. Le décalage de Y_P induit par δ_BBN modifie un peu la queue d'amortissement du CMB ; cet effet n'est pas inclus, et il va dans le sens d'un léger coût supplémentaire.

## 5 bis. Modèle complet : horloge (signal DESI) + m_e(I) + BBN

Le cadre complet a deux ingrédients : le potentiel tardif libre de l'horloge, représenté par w0wa (même fond et même croissance à 1–2 % près, `../../CROISSANCE_DENSITE.md`), et m_e(I) avec n = 1/2 et le prior BBN. Ajustement CLASS des 9 paramètres (`fits_bbn.py`).

| Modèle | H₀ sans SH0ES | χ² | H₀ avec SH0ES | χ² (avec) | Tension | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 68,30 | 2009,6 | 68,70 | 2028,5 | 4,3σ | 0,81 |
| w0wa (horloge seule) | 67,66 | 2001,0 | 68,99 | 2021,3 | 4,5σ | 0,83 |
| m_e(I) + BBN | 69,14 | 2008,0 | 69,82 | 2019,7 | 3,4σ | 0,82 |
| **w0wa + m_e(I) + BBN** | **68,04** | 2001,1 | **69,59** | 2017,3 | **4,0σ** | 0,83 |

Complet sans SH0ES : w0 = −0,87, wa = −0,43, m_e plus lourd de 0,52 % à la recombinaison. w0wa avec SH0ES : w0 = −0,92, wa = −0,46 ; complet avec SH0ES : w0 = −0,93, wa = −0,34, m_e plus lourd de 0,85 % à la recombinaison (1,7 % à la BBN).

- **Le signal DESI et la masse de l'électron tirent en sens contraire sur H₀.** L'énergie noire évolutive baisse H₀ d'environ 0,6 ; la masse de l'électron le remonte d'environ 0,4 sans SH0ES. Sans SH0ES, l'ajout de m_e(I) n'améliore presque pas l'ajustement (χ² 2001,1 contre 2001,0, donc dans le bruit). C'est ce que trouve aussi la littérature (arXiv:2510.21931).
- **Bilan du cadre complet : H₀ = 68,0 (69,6 avec SH0ES), tension 4,0σ.** C'est mieux que w0wa seul (4,5σ) et un peu mieux que ΛCDM (4,3σ), mais loin des 3,4σ de m_e(I) avec un Λ constant. **Le signal DESI et la tension de Hubble ne se résolvent pas ensemble dans ce cadre** : il faudrait choisir entre une énergie noire évolutive et un H₀ plus haut.
- Le modèle complet améliore l'ajustement global par rapport à ΛCDM (Δχ² = −8,5 pour 3 paramètres de plus), presque entièrement grâce au signal DESI.
- **La deuxième loi est respectée** par les ajustements w0wa sur toute l'histoire passée (dq/d ln a ≤ −0,003, `q_w0wa.py`) ; la violation éventuelle concerne le futur (article 3).

## 5 ter. Avec ACT DR6 (combinaison P-ACT)

Vraisemblance `classlike_pact.py` : ACT DR6 « CMB seul » (DR6-ACT-lite, 135 points, ℓ ≥ 600, calibration A_act ~ N(1 ; 0,0025) et efficacité de polarisation P_act profilées) + Planck plik-lite coupé à TT ℓ ≤ 1000 et TE/EE ℓ ≤ 600 (le découpage P-ACT de la collaboration) + 2 bins TT bas-ℓ + prior τ + DESI DR2 + Pantheon+. CLASS calcule jusqu'à ℓ = 4000 et un gabarit recalé prolonge jusqu'à ℓ = 8600 (erreur ≈ 0,1–0,2 sur χ², identique entre modèles). Fichier ACT vérifié par son empreinte SHA-256.

| Modèle (P-ACT + DESI + Pantheon+) | H₀ sans SH0ES | χ² | H₀ avec SH0ES | χ² (avec) | Tension | S₈ |
|---|---|---|---|---|---|---|
| ΛCDM | 68,34 | 1803,6 | 68,62 | 1822,8 | 4,4σ | 0,81 |
| w0wa (horloge seule) | 67,63 | 1794,9 | 68,98 | 1815,1 | 4,5σ | 0,83 |
| **m_e(I) + BBN** | **69,01** (δ_* = 0,53 %) | 1802,4 | **69,93** (δ_* = 1,03 %) | 1814,2 | **3,4σ** | 0,82 |
| w0wa + m_e(I) + BBN | 67,81 | 1795,0 | 69,58 | 1812,1 | 4,1σ | 0,83 |

- **ACT ne change pas la conclusion.** Les chiffres sont à 0,1–0,2 près ceux obtenus avec Planck seul (§5 et §5 bis). m_e(I) + BBN reste le meilleur cas, avec 3,4σ ; le modèle complet reste à 4,1σ.
- La préférence d'ACT pour un électron plus lourd, vue dans la littérature (+1,7 %, H₀ = 70,5), vient de l'analyse ACT seul + DESI. Dans la combinaison P-ACT, Planck à bas ℓ ramène le décalage vers 0,5–1 %, et la contrainte BBN de notre modèle (δ_BBN ≈ 2 δ_*) le limite encore.
- Le signal DESI reste significatif avec P-ACT : Δχ² = −8,7 pour w0wa contre ΛCDM.

## 6. Ce qui reste non résolu

- **L'énergie du vide de la variation.** En passant par le Yukawa (n = 1/2) plutôt que par la vev du Higgs, on évite les 10⁴⁴ du vide électrofaible. Il reste l'énergie de point zéro de l'électron, environ 10²⁰ fois ρ(z_*) (`REGLAGES_FINS.md`). La fermeture par la loi de trace ne l'absorbe pas : elle fixe la trace *totale*, mais I(t) est lui‑même lu sur les données, donc la compensation reste à la main.
- **La non‑localité.** Le couplage suit une grandeur globale (le diamant de Hubble). C'est la lecture de l'article 2, mais une théorie locale qui la reproduise reste à trouver ; la version locale naïve est exclue (§3).
- **L'ansatz lui‑même.** La forme max(0, 1 − I/I_m)^n est motivée (transition de phase de champ moyen à I = I_m), pas dérivée. Il faudrait une dynamique microscopique du paramètre d'ordre.
- **Le gain sur H₀ est celui de toute masse d'électron variable** : le profil change très peu le CMB (à δ_* égal, H₀ et χ² sont identiques à ±1 près à ceux du saut instantané). L'apport est théorique (extinction naturelle et prédite), pas un H₀ plus élevé.
