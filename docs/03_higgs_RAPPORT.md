# Portail de Higgs avec le boson mimétique : une solution à H₀ ?

Date : 5 décembre 2026.

## Verdict

**Un portail de Higgs peut réduire la tension, sans la résoudre, et il coûte un réglage fin extrême.**
- **Le seul mécanisme efficace** est de rendre la masse de l'électron un peu plus grande à la recombinaison, via la valeur dans le vide (vev) du Higgs. C'est un mécanisme connu, et le meilleur « simple » pour H₀. L'analyse complète ACT DR6 + Planck + DESI DR2 + Pantheon+ (arXiv:2508.09025) donne m_e/m_e0 = 1,0078 ± 0,0047 et **H₀ = 69,4 ± 0,7**. La tension avec SH0ES passe de 5,4σ à **3,4σ** : elle diminue, mais elle reste.
- **Dans le cadre mimétique** (φ = temps cosmique), le portail g(φ)|H|² fait du Higgs une fonction du temps. Ce cadre a un vrai avantage : φ ne se propage pas, donc **pas de 5ᵉ force et pas de nouvelle particule au LHC**. Un scalaire léger ordinaire serait, lui, exclu par MICROSCOPE.
- **Mais** décaler la vev de 0,8 % change l'énergie du vide électrofaible de 3,7·10⁶ GeV⁴, soit **2·10⁴⁴ fois** la densité totale de l'univers à la recombinaison. Il faut que le potentiel mimétique annule cette énergie à 1 partie sur 10⁴⁴ près, à chaque instant. C'est le problème de la constante cosmologique en version dépendante du temps.
- En plus, la variation doit s'éteindre avant z ≈ 1 : les quasars imposent |Δμ/μ| ≲ 4·10⁻⁷ à z = 0,89, et les horloges atomiques imposent |μ̇/μ| ≲ 10⁻¹⁶ par an aujourd'hui. Cela introduit une seconde fonction réglée, avec l'échelle de temps de la recombinaison.
- **L'autre voie, de l'énergie libérée à la transition électrofaible, ne peut pas marcher.** Elle a lieu à z ~ 10¹⁵, beaucoup trop tôt pour raccourcir l'horizon sonore (il faudrait z ~ 10³–10⁴). Elle ne laisserait que du rayonnement sombre (ΔN_eff), que le mimétique ne contient pas et que Planck limite.

## 1. Construction

Action mimétique avec portail :

  S ⊃ ∫ √−g [ λ(g^{μν}∂φ∂φ + 1) − V(φ) − g(φ)|H|² ] + S_SM

La contrainte impose φ = t, d'où μ²_eff(t) = μ² − g(t), puis v(t)² = μ²_eff/λ_H et m_f(t) = y_f v(t)/√2.

- **Ce qui varie** : m_e, m_μ, les masses des quarks légers, m_W, m_Z et G_F, tous ∝ v. Le proton change très peu, car sa masse vient surtout de la QCD. On a donc δm_e/m_e ≈ δv/v et δμ/μ ≈ (1 − f_N) δv/v (`../../../boson-conforme/higgs.py`).
- **Effet sur le CMB** : les énergies atomiques sont ∝ m_e, donc 1 + z_* ∝ m_e. La recombinaison a lieu plus tôt, l'horizon sonore est plus court, et H₀ monte à θ_* fixé. S'y ajoutent σ_T ∝ m_e⁻² (amortissement) et les hauteurs de pics, que seul le CMB complet capte.

## 2. Test numérique : ce que nos données compressées peuvent et ne peuvent pas dire

J'ai ajouté 1 + z_* ∝ m_e et 1 + z_drag ∝ m_e à notre vraisemblance (`h0_me.py`, `like_k.py`).

| Modèle | H₀ sans SH0ES | H₀ avec SH0ES | δm_e/m_e (avec SH0ES) | χ² données |
|---|---|---|---|---|
| ΛCDM | 68,3 | 68,5 | — | 1423,0 |
| ΛCDM + m_e | 83,8 (!) | 73,3 | +5,1 % | 1418,8 |
| ΛCDM + m_e + Ω_k | 65,1 | 73,0 | +4,4 % | 1416,0 |
| w0wa + m_e | 78,1 (!) | 73,1 | +5,7 % | 1412,0 |

Profil (ΛCDM + m_e, sans SH0ES) : chaque +1 % sur m_e fait monter H₀ d'environ 1 km/s/Mpc, presque sans coût en χ².

**Ces chiffres ne sont pas fiables, et je ne les retiens pas.** Nos priors de distance CMB (R, l_A, ω_b) ne voient que la géométrie. Ils laissent libre la dégénérescence m_e–H₀–ω_c (ω_c monte à 0,14–0,19), que le CMB complet casse grâce à la queue d'amortissement et à σ_T. Ce test illustre seulement *pourquoi* le mécanisme marche (la direction de dégénérescence est la bonne). La réponse quantitative est celle de l'analyse complète : δm_e/m_e = +0,78 ± 0,47 % et H₀ = 69,4 ± 0,7, soit **3,4σ de SH0ES**. Avec ACT seul + DESI, on obtient +1,7 % et H₀ = 70,5 ± 0,9.

## 3. Contraintes sur le portail

| Contrainte | Exigence | Portail mimétique | Scalaire léger ordinaire |
|---|---|---|---|
| LHC, Higgs → invisible | BR < 0,107 (ATLAS 2023) | ✓ aucune particule φ | dépend de la masse |
| LHC, mélange Higgs–scalaire | force du signal μ ≈ 1 à ~6 % près | ✓ pas de mélange (φ ne se propage pas) | sin²θ ≲ 0,1 |
| 5ᵉ force, principe d'équivalence (MICROSCOPE) | couplage aux électrons β ≲ 10⁻⁵ | ✓ pas de force, car φ = temps propre ; variation spatiale ~ Φ × δ ~ 10⁻⁷ | ✗ un décalage de v de 1 % exige β ≫ 10⁻⁵ |
| Quasars (méthanol, z = 0,89) | \|Δv/v\| ≲ 4·10⁻⁷ | à imposer : g(t) doit s'éteindre entre z ~ 1000 et z ~ 1 | idem |
| Horloges atomiques | \|μ̇/μ\| ≲ 1,1·10⁻¹⁶ /an (Godun et al. 2014) | à imposer : g'(t) ≈ 0 aujourd'hui | idem |
| BBN | \|δv/v\| ≲ 1–2 % à z ~ 10⁹ | compatible si g reste petit ou s'allume après | idem |
| **Énergie du vide** | ΔV_H ≈ 4 δ V_EW = 3,7·10⁶ GeV⁴ contre ρ(z_*) = 2·10⁻³⁸ GeV⁴ | ✗ compensation par V(φ) à 10⁻⁴⁴ près, à tout instant | ✗ idem |

## 4. Bilan

- **Ce que le portail apporte** : la seule voie « un seul boson » qui fasse bouger H₀. La version mimétique échappe élégamment au LHC et à la 5ᵉ force, parce que le boson est l'horloge de l'espace‑temps et non une particule.
- **Ce qu'il coûte** :
  1. une fonction g(t) qui s'allume avant la recombinaison et s'éteint avant z ~ 1, avec une échelle de temps réglée à la main ;
  2. une compensation de l'énergie du vide électrofaible à 10⁻⁴⁴ près ;
  3. un gain limité : la tension descend à environ 3,4σ (et à environ 2σ avec ACT seul), sans disparaître.
- **État de l'art** : c'est cohérent avec la littérature. La masse d'électron variable est parmi les meilleures extensions simples pour H₀, mais aucune ne ramène la tension sous 2σ avec les données de 2025–2026. Le portail de Higgs explique d'où *pourrait* venir la variation de m_e, sans lever ses deux réglages fins.

## Références vérifiées

- « Constraints on the varying electron mass and early dark energy in light of ACT DR6 and DESI DR2 » — arXiv:2508.09025
- ATLAS Collaboration, « Combination of searches for invisible decays of the Higgs boson », PLB (2023) — arXiv:2301.10731 (BR < 0,107)
- Godun et al., PRL 113, 210801 (2014) — arXiv:1407.0164 (μ̇/μ = 0,2(1,1)·10⁻¹⁶ /an)
- SH0ES 73,04 ± 1,04 (2022) ; 73,17 utilisé par arXiv:2508.09025
- Valeurs électrofaibles et bornes MICROSCOPE/méthanol : `../../../boson-conforme/results_higgs.json` (calcul antérieur du projet)
