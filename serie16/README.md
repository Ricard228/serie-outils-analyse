# Série 16 : modèles VAR, VECM et ARDL sous STATA

**[Série-Outils d'analyse N°16] Outils d'analyse quantitative en économie agricole**

Didacticiel complet sur les trois modèles de référence de l'économétrie des séries temporelles multivariées : le modèle vectoriel autorégressif (VAR), le modèle vectoriel à correction d'erreur (VECM) et le modèle autorégressif à retards échelonnés (ARDL). Concepts, hypothèses, équations, codes STATA, résultats et interprétation du court terme, du long terme et de la vitesse d'ajustement. Application : transmission du prix mondial à l'inflation alimentaire, et relation de long terme entre consommation et revenu, sur une base trimestrielle simulée (1990-2024) dont le processus générateur est connu.

## Liens directs

- Vidéo (lecture dans le navigateur) : https://ricard228.github.io/serie-outils-analyse/serie16/
- Didacticiel PDF : https://ricard228.github.io/serie-outils-analyse/serie16/didacticiel.pdf
- Base de données STATA : https://ricard228.github.io/serie-outils-analyse/serie16/base.dta
- Do-file STATA : [`Serie16_dofile_VAR_VECM_ARDL.do`](Serie16_dofile_VAR_VECM_ARDL.do)
- Log d'exécution STATA : [`Serie16_log_execution_Stata_VAR_VECM_ARDL.log`](Serie16_log_execution_Stata_VAR_VECM_ARDL.log)

## Contenu du dossier

| Fichier | Description |
|---------|-------------|
| `Serie16_video_VAR_VECM_ARDL_Stata.mp4` | Vidéo explicative en tableau blanc (8 min 58 s, voix off en français) |
| `Serie16_video_texte_voix_off.txt` | Texte de la voix off, minuté par scène |
| `Serie16_Didacticiel_VAR_VECM_ARDL_Stata.pdf` | Didacticiel écrit (46 pages) |
| `Serie16_base_trimestrielle_VAR_VECM_ARDL.dta` | Base trimestrielle simulée, 140 observations (1990T1-2024T4) |
| `Serie16_dofile_VAR_VECM_ARDL.do` | Do-file reproductible (Stata 17 ou ultérieur) : stationnarité, VAR, VECM, ARDL, graphiques |
| `Serie16_log_execution_Stata_VAR_VECM_ARDL.log` | Journal complet de l'exécution du do-file sous StataNow 19.5 |

## La démarche

1. Graphiques et corrélogrammes (ACF, PACF) ; tests de racine unitaire ADF, Phillips-Perron et KPSS
2. VAR : choix des retards, estimation, autocorrélation des résidus, stabilité, causalité de Granger, réponses impulsionnelles, décomposition de la variance
3. VECM : test de cointégration de Johansen, vecteur de long terme, vitesse d'ajustement, exogénéité faible
4. ARDL : forme à correction d'erreur, test des bornes de Pesaran, Shin et Smith, diagnostics, CUSUM
5. Traduction de la vitesse d'ajustement en délai moyen et en demi-vie ; choix du bon modèle

## Pour reproduire

Placer la base et le do-file dans le même dossier, adapter la ligne `cd` du do-file, puis exécuter `do Serie16_dofile_VAR_VECM_ARDL.do`. Les commandes communautaires `kpss` et `ardl` sont installées automatiquement si elles manquent.

> Données simulées à des fins pédagogiques : le processus générateur étant connu, on vérifie que les estimateurs retrouvent les vraies valeurs. À remplacer par des séries réelles avant toute analyse appliquée.

Auteur : Kossi Nevame AGBENU · Ing. Agronome (UL) · MSc Économiste (UTS) · MSc Data Scientist (HEC Rabat) · agbeknekoss@gmail.com · [LinkedIn](https://www.linkedin.com/in/kossi-nevame-agbenu) · [ORCID 0009-0008-9729-619X](https://orcid.org/0009-0008-9729-619X)
