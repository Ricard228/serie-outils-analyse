# Série 15 : analyse intégrée des risques des exploitations agricoles et modélisation décisionnelle sous incertitude

**[Série-Outils d'analyse N°15] Outils d'analyse quantitative en économie agricole**

Approche systémique, probabiliste et économique : registre et matrice des risques, simulation de Monte Carlo, VaR et CVaR, programmation linéaire, frontière espérance-variance, analyse multicritère (AHP, TOPSIS). Cas pratique au Togo : exploitation maïs-soja de 10 hectares dans la région des Plateaux.

## Liens directs

- Vidéo (lecture dans le navigateur) : https://ricard228.github.io/serie-outils-analyse/serie15/
- Présentation PDF : https://ricard228.github.io/serie-outils-analyse/serie15/presentation.pdf
- Infographie 4K : https://ricard228.github.io/serie-outils-analyse/serie15/infographie.png

## Contenu du dossier

| Fichier | Description |
|---------|-------------|
| `Serie15_Analyse_integree_risques_STATA.pdf` | Présentation Beamer (24 pages) |
| `Serie15_Analyse_integree_risques_STATA.tex` | Source LaTeX de la présentation |
| `Serie15_infographie_4K.png` / `.pdf` | Infographie scientifique verticale (3840 × 5431 px, format A) en 12 parties |
| `Serie15_risques_mais_soja.do` | Do-file STATA complet : deux scénarios, tirages corrélés, VAN, TRI (Mata), VaR, CVaR, sensibilité, graphiques |
| `Serie15_video_risques_mais_soja.mp4` | Vidéo explicative (9 min 24 s) : personnages animés, formules et code STATA |
| `Serie15_video_texte_voix_off.txt` | Texte de la voix off de la vidéo |
| `code_python/` | Implémentation Python équivalente ayant produit les résultats affichés (modèle, registre, figures, infographie) |

## Principaux résultats (10 000 itérations sur 10 ans)

| Indicateur | Situation actuelle | Gestion intégrée des risques |
|---|---|---|
| VAN moyenne | −10,76 M FCFA | 1,87 M FCFA |
| P(VAN > 0) | 0,0 % | 83,2 % |
| TRI moyen | non défini (85 % des tirages) | 20,7 % |
| ROI annuel moyen | −20,3 % | 27,9 % |
| VaR 5 % / CVaR 5 % | −14,1 / −15,0 M FCFA | −1,3 / −2,0 M FCFA |

> Hypothèses et données simulées à des fins pédagogiques ; probabilités et impacts du registre fondés sur des évaluations expertes indicatives, à actualiser par des données de terrain avant toute décision. Les résultats proviennent de l'implémentation Python (mêmes lois et paramètres) ; sous STATA, les valeurs diffèrent légèrement selon le générateur aléatoire.

Auteur : Kossi Nevame AGBENU · agbeknekoss@gmail.com · [LinkedIn](https://www.linkedin.com/in/kossi-nevame-agbenu) · [ORCID 0009-0008-9729-619X](https://orcid.org/0009-0008-9729-619X)
