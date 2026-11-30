# Série 14 : analyse de sensibilité et simulation de Monte Carlo sous STATA

**Cas pratique au Togo : unité de transformation de l'ananas en jus**

## Vidéo explicative (10 min 20 s, voix off en français)

▶️ [Regarder la vidéo](Serie14_video_Monte_Carlo.mp4)

Lien direct : https://github.com/Ricard228/serie-outils-analyse/raw/main/serie14/Serie14_video_Monte_Carlo.mp4

Contenu de la vidéo :

1. Le cas de base et ses limites (VAN de 319,8 M FCFA, TRI de 19,15 %)
2. Le modèle de flux de trésorerie et ses équations
3. Le code Mata : flux, VAN et TRI par bissection
4. La sensibilité déterministe : tornade, élasticités, valeurs de basculement
5. Les six étapes de la simulation de Monte Carlo
6. Les lois normale, triangulaire, uniforme et log-normale, avec leurs formules
7. La méthode de l'inverse et la copule gaussienne
8. Le code STATA des tirages corrélés et la boucle de simulation
9. La construction des graphiques sous STATA (histogramme, courbe en S, convergence)
10. Les indicateurs de risque (VaR, CVaR) et l'écart entre cas de base et espérance
11. La sensibilité globale par régression et parts de variance
12. Les mesures d'atténuation : agriculture contractuelle et maîtrise du calendrier

## Fichiers

| Fichier | Description |
|---------|-------------|
| `Serie14_video_Monte_Carlo.mp4` | Vidéo explicative animée |
| `Serie14_video_texte_voix_off.txt` | Texte de la voix off, minuté par séquence |
| `Serie14_Analyse_Sensibilite_Monte_Carlo_STATA.pdf` | Présentation (24 pages) |
| `Serie14_Analyse_Sensibilite_Monte_Carlo_STATA.tex` | Source LaTeX (Beamer) de la présentation |
| `Serie14_Monte_Carlo_ananas.do` | Do-file STATA complet (fonctions Mata, sensibilité, Monte Carlo, graphiques) |

## Principaux résultats (10 000 tirages)

| Indicateur | Valeur |
|------------|--------|
| VAN du cas de base (12 %) | 319,8 M FCFA |
| Espérance de la VAN | 61,5 M FCFA |
| Probabilité de VAN négative | 40,9 % |
| VaR à 5 % / CVaR à 5 % | −341,4 / −437,2 M FCFA |
| Probabilité de VAN négative avec contrat d'approvisionnement et délai maîtrisé | 23,2 % |

> Données et hypothèses simulées à des fins pédagogiques. Les résultats ont été calculés avec une implémentation équivalente en Python du même algorithme ; le code STATA donne les mêmes valeurs à l'erreur de Monte Carlo près.
