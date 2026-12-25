# Causalité en économétrie : du hasard au choix

Article, didacticiel, do-files Stata 19.5 et série de trente-trois vidéos sur tableau blanc consacrés aux méthodes d'évaluation d'impact, de l'expérimentation randomisée aux méthodes quasi expérimentales les plus récentes.

Auteur : **Kossi Nevame AGBENU**, Ing. Agronome (UL), MSc. Économiste (UTS), MSc. Data Scientist (HEC Rabat) ; spécialiste en agronomie, économie et data science (Lomé, Togo).

L'article est une synthèse méthodologique originale en français, inspirée de la conférence Nobel de Guido Imbens (2021) ; il n'en constitue pas une traduction. Chaque méthode y est accompagnée de ses commandes Stata 19 et StataNow 19.5 et d'un cas d'application sur données simulées.

## Contenu du dossier

| Dossier | Contenu |
|---------|---------|
| [`videos/`](videos/) | 33 vidéos (durée totale : 108 minutes) : une vidéo d'ouverture historique (00) et 32 épisodes numérotés selon la chronologie des méthodes |
| [`documents/`](documents/) | Article (79 pages), didacticiel en 14 fiches (33 pages), texte de la voix off, note de vérification de la liste des modèles |
| [`dofiles/`](dofiles/) | 24 do-files d'application, fichier maître, deux fichiers de validation et journal d'exécution du 13 novembre 2026 |
| [`latex/`](latex/) | Sources LaTeX de l'article et du didacticiel, tableaux, figures et scripts de génération |
| [`sources_videos/`](sources_videos/) | Scripts Python qui produisent les vidéos (moteur de tableau blanc, dessins animés, épisodes, figures d'illustration) |

## Les vidéos, dans l'ordre chronologique

Le numéro de chaque vidéo suit la chronologie des méthodes. La vidéo 00 pose les fondements (principe de la cause commune et causalité probabiliste de Reichenbach, 1956 ; résultats potentiels de Rubin, 1974), raconte l'histoire des méthodes et annonce les épisodes. Chaque vidéo s'ouvre sur une carte de titre portant le nom de l'auteur.

| N° | Vidéo | Référence fondatrice | Commandes Stata | État d'exécution | Durée |
|----|-------|----------------------|-----------------|------------------|-------|
| | **Ouverture** | | | | |
| 00 | [Histoire de l'inférence causale et plan de la série](videos/00_histoire_et_plan_de_la_serie.mp4) | Reichenbach (1956), Rubin (1974) |  |  | 9 min 35 s |
| | **I. Les fondations (années 1920 à 1983)** | | | | |
| 01 | [Expérimentation randomisée](videos/01_experimentation_randomisee.mp4) | Neyman (1923), Fisher (1935) | `regress`, `dtable`, `permute`, `power` | Exécuté | 3 min 34 s |
| 02 | [Variable instrumentale et effet local](videos/02_variables_instrumentales.mp4) | Wright (1928) | `ivregress`, `estat firststage`, `estat weakrobust` | Exécuté | 3 min 28 s |
| 03 | [Effets fixes sur données de panel](videos/03_effets_fixes_panel.mp4) | Mundlak (1961) | `xtreg, fe`, option `absorb()`, `reghdfe` | Exécuté ; `reghdfe` à valider | 2 min 56 s |
| 04 | [Régression sur discontinuité](videos/04_regression_discontinuite.mp4) | Thistlethwaite et Campbell (1960) | `rdrobust`, `rdplot`, `rddensity` | Exécuté | 3 min 39 s |
| 05 | [Sélection de Heckman et traitement endogène](videos/05_selection_heckman_traitement_endogene.mp4) | Heckman (1976, 1979) | `heckman`, `etregress`, `cfregress` | `cfregress` exécuté ; `heckman`, `etregress` à valider | 2 min 53 s |
| 06 | [Appariement sur score de propension](videos/06_appariement_score_propension_psm.mp4) | Rosenbaum et Rubin (1983) | `teffects psmatch`, `teffects nnmatch`, `psmatch2` | Exécuté ; `psmatch2` à valider | 3 min 58 s |
| | **II. La révolution de la crédibilité (1985 à 2010)** | | | | |
| 07 | [Différence de différences](videos/07_difference_de_differences.mp4) | Ashenfelter et Card (1985), Card et Krueger (1994) | `didregress`, `estat ptrends`, `xthdidregress` | Exécuté | 3 min 10 s |
| 08 | [Pondération par l'inverse de la probabilité : IPW et IPWRA](videos/08_ponderation_ipw_ipwra.mp4) | Horvitz et Thompson (1952), Robins, Rotnitzky et Zhao (1994), Wooldridge (2007) | `teffects ipw`, `teffects ipwra`, `tebalance` | Exécuté | 4 min 00 s |
| 09 | [Sélection sur observables et double robustesse](videos/09_selection_observables_double_robustesse.mp4) | Robins, Rotnitzky et Zhao (1994) | `teffects ra`, `teffects aipw`, `tebalance`, `teoverlap` | Exécuté | 3 min 32 s |
| 10 | [Conformistes, pondération et fonction de contrôle](videos/10_conformistes_kappa_fonction_controle.mp4) | Imbens et Angrist (1994), Abadie (2003) | `lateffects`, `latebalance`, `cfregress` | Exécuté | 3 min 03 s |
| 11 | [Identification partielle : les bornes](videos/11_identification_partielle_bornes.mp4) | Manski (1990), Lee (2009) | `leebounds` | Exécuté | 2 min 40 s |
| 12 | [Régression à changement de régime endogène (ESR)](videos/12_regression_changement_regime_endogene_esr.mp4) | Lee (1978), Maddala (1983), Lokshin et Sajaia (2004) | `movestay`, `mspredict` | À valider | 4 min 03 s |
| 13 | [Effets marginaux du traitement](videos/13_effets_marginaux_traitement.mp4) | Heckman et Vytlacil (1999, 2005) | `mtefe` | À valider | 2 min 47 s |
| 14 | [Contrôle synthétique](videos/14_controle_synthetique.mp4) | Abadie et Gardeazabal (2003), Abadie, Diamond et Hainmueller (2010) | `synth`, `synth_runner`, `sdid` | Exécuté ; valeurs du cas à plusieurs unités non chiffrées | 3 min 53 s |
| 15 | [Traitement continu : la fonction dose-réponse](videos/15_traitement_continu_dose_reponse.mp4) | Hirano et Imbens (2004) | `regress` pondérée, `margins`, `marginsplot` | Exécuté | 2 min 53 s |
| 16 | [Discontinuité dans la pente](videos/16_discontinuite_dans_la_pente.mp4) | Nielsen, Sørensen et Taber (2010), Card, Lee, Pei et Weber (2015) | `rdrobust, deriv(1)` | À valider | 2 min 34 s |
| 17 | [Changements dans les changements](videos/17_changements_dans_les_changements.mp4) | Athey et Imbens (2006) | `cic` | À valider | 2 min 57 s |
| 18 | [Interférences et effets de débordement](videos/18_interferences_debordement.mp4) | Hudgens et Halloran (2008) | `regress, vce(cluster)`, `lincom` | Exécuté | 3 min 00 s |
| 19 | [Médiation causale](videos/19_mediation_causale.mp4) | Imai, Keele et Yamamoto (2010) | `mediate` | Exécuté | 3 min 10 s |
| | **III. La frontière récente (2018 à aujourd'hui)** | | | | |
| 20 | [Double apprentissage automatique](videos/20_double_apprentissage_automatique.mp4) | Chernozhukov et coauteurs (2018) | `dsregress`, `xporegress`, `poivregress`, `ddml` | Exécuté ; `ddml` à valider | 2 min 38 s |
| 21 | [Effets hétérogènes et ciblage](videos/21_effets_heterogenes_ciblage.mp4) | Chernozhukov et coauteurs (2018), Athey, Tibshirani et Wager (2019) | `cate`, `estat gatetest`, `estat policyeval` | Exécuté | 2 min 51 s |
| 22 | [Forêts causales](videos/22_forets_causales.mp4) | Wager et Athey (2018), Athey, Tibshirani et Wager (2019) | `cate`, `categraph`, `estat classification` | Exécuté | 2 min 39 s |
| 23 | [Analyse de sensibilité](videos/23_analyse_de_sensibilite.mp4) | Oster (2019), Cinelli et Hazlett (2020) | `sensemakr`, `psacalc` | Exécuté | 3 min 17 s |
| 24 | [Diagnostics et extensions de la différence de différences](videos/24_did_diagnostics_extensions.mp4) | Goodman-Bacon (2021) | `estat bdecomp`, `wildbootstrap()`, `xthdidlogit`, `xtswitchdid` | Exécuté | 3 min 36 s |
| 25 | [Différence de différences échelonnée : Callaway et Sant'Anna](videos/25_did_callaway_santanna.mp4) | Callaway et Sant'Anna (2021) | `csdid`, `xthdidregress` | Exécuté | 2 min 54 s |
| 26 | [Différence de différences échelonnée : Sun et Abraham](videos/26_did_sun_abraham.mp4) | Sun et Abraham (2021) | `eventstudyinteract` | À valider | 2 min 51 s |
| 27 | [Traitements réversibles : de Chaisemartin et D'Haultfœuille](videos/27_did_chaisemartin_dhaultfoeuille.mp4) | de Chaisemartin et D'Haultfœuille (2020, 2024) | `xtswitchdid`, `did_multiplegt_dyn` | Exécuté ; `did_multiplegt_dyn` à valider | 2 min 43 s |
| 28 | [Différence de différences par imputation : Borusyak, Jaravel et Spiess](videos/28_did_imputation_borusyak_jaravel_spiess.mp4) | Borusyak, Jaravel et Spiess (2024) | `did_imputation`, `event_plot` | À valider | 2 min 36 s |
| 29 | [Différence de différences synthétique](videos/29_did_synthetique.mp4) | Arkhangelsky et coauteurs (2021) | `sdid` | Exécuté | 2 min 42 s |
| 30 | [Contrôle synthétique augmenté](videos/30_controle_synthetique_augmente.mp4) | Ben-Michael, Feller et Rothstein (2021) | `allsynth`, `augsynth` (R) | À valider | 2 min 40 s |
| 31 | [Complétion de matrices](videos/31_completion_de_matrices.mp4) | Athey et coauteurs (2021), Liu, Wang et Xu (2024) | `fect` | À valider | 2 min 38 s |
| 32 | [Sensibilité aux tendances parallèles](videos/32_sensibilite_tendances_paralleles.mp4) | Rambachan et Roth (2023) | `honestdid` | À valider | 3 min 04 s |

Chaque épisode suit la même progression : question, hypothèse, forme des données, code Stata, lecture de la sortie, pièges à éviter. Après la scène d'introduction, une scène dessinée et animée, intitulée « L'idée en image », construit trait par trait le schéma de la méthode (graphe causal, pictogrammes, courbes, tableaux de panel) au rythme de la narration ; la vidéo d'ouverture en contient deux, consacrées à la cause commune et aux résultats potentiels.

## État d'exécution et limites

- **Exécuté** : la commande figure dans le journal Stata 19.5 du 13 novembre 2026 ([`dofiles/journal_execution_Stata_13nov2026.log`](dofiles/journal_execution_Stata_13nov2026.log)) ; la sortie montrée dans la vidéo en provient.
- **À valider** : la syntaxe a été vérifiée sur la documentation du module, mais la commande n'a pas encore été exécutée. Ces commandes sont réunies dans [`dofiles/26_validation_modeles_complementaires.do`](dofiles/26_validation_modeles_complementaires.do). La vidéo le signale à l'écran.
- Les données des cas pratiques sont **simulées** à des fins pédagogiques, de sorte que la valeur vraie de chaque effet est connue. Les jeux `akc`, `smoking` et `smallg` sont des exemples fournis avec Stata ou avec les modules.
- Les figures portant la mention « Illustration simulée (Python) » ou « Schéma de principe » ne sont pas des résultats Stata. Il en va de même des scènes dessinées « L'idée en image » : ce sont des schémas pédagogiques, dont les courbes et les proportions n'ont pas de valeur numérique, à l'exception des bornes de l'épisode 11, reprises du journal d'exécution.
- Dans l'épisode 14, les valeurs du contrôle synthétique à plusieurs unités traitées ne sont pas chiffrées : seuls les graphiques et le code sont présentés.
- La voix off est une voix de synthèse.
- La note [`documents/verification_liste_modeles.md`](documents/verification_liste_modeles.md) détaille, modèle par modèle, la vérification des syntaxes et les corrections apportées.

## Reproduire les résultats

1. Placer le contenu de `dofiles/` dans un dossier de travail et exécuter `00_master.do` sous Stata 19.5 (les modules communautaires nécessaires sont installés par ce fichier).
2. Exécuter `25_validation_didacticiel.do`, puis `26_validation_modeles_complementaires.do` après avoir mis la macro `installer` à 1 lors de la première exécution.
3. Les journaux sont écrits dans `resultats/journaux/` et les figures dans `resultats/figures/`.
