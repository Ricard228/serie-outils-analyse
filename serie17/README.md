# Série 17 – Pauvreté monétaire, inégalités et ciblage des ménages au Togo (EHCVM 2021-2022)

**Économétrie, apprentissage automatique, apprentissage profond et cartographie SIG**
Kossi Nevame AGBENU – agbeknekoss@gmail.com – décembre 2026

Article scientifique complet (46 pages, 22 tableaux, 27 figures dont 9 cartes SIG, 25 équations) construit à partir de l'Enquête harmonisée sur les conditions de vie des ménages (EHCVM) 2021-2022 du Togo : mesure de la pauvreté avec prise en compte du plan de sondage, déterminants, comparaison de sept méthodes de ciblage (PMT, régression logistique, forêt aléatoire, XGBoost, LightGBM, perceptron multicouche à plongements, FT-Transformer) en validation croisée par grappes, et cartographie régionale et préfectorale.

## Contenu du dossier

| Rubrique | Fichier |
|---|---|
| 📄 Article (PDF) | [`Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.pdf`](Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.pdf) |
| 📝 Article (Word modifiable) | [`Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.docx`](Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.docx) |
| 🗄️ Base des résultats agrégés (19 feuilles Excel) | [`Serie17_base_resultats_agreges_EHCVM2021-2022.xlsx`](Serie17_base_resultats_agreges_EHCVM2021-2022.xlsx) |
| 🧱 Schéma de la base SQLite (6 tables, 2 vues) | [`Serie17_base_donnees_schema_SQL_EHCVM2021-2022.sql`](Serie17_base_donnees_schema_SQL_EHCVM2021-2022.sql) |
| 🧾 Log d'exécution | [`Serie17_log_execution_analyses_Python.log`](Serie17_log_execution_analyses_Python.log) |
| 🗺️ Figures, cartes SIG et schémas des réseaux | [`Serie17_figures_cartes_SIG_reseaux_neurones.zip`](Serie17_figures_cartes_SIG_reseaux_neurones.zip) |

## Programmes d'analyse

| N° | Programme | Rôle |
|---|---|---|
| 01 | [`programme_01_construction_base_SQLite_EHCVM.ipynb`](Serie17_programme_01_construction_base_SQLite_EHCVM.ipynb) | Fichiers Stata → base SQLite relationnelle, requêtes SQL |
| 02 | [`programme_02_statistiques_pauvrete_FGT_graphiques.ipynb`](Serie17_programme_02_statistiques_pauvrete_FGT_graphiques.ipynb) | Indices FGT, Gini, Lorenz, graphiques |
| 03 | [`programme_03_machine_learning_ciblage_pauvrete.ipynb`](Serie17_programme_03_machine_learning_ciblage_pauvrete.ipynb) | Logistique, forêt aléatoire, XGBoost, LightGBM, SHAP, k-moyennes |
| 04 | [`programme_04_deep_learning_MLP_FT-Transformer.ipynb`](Serie17_programme_04_deep_learning_MLP_FT-Transformer.ipynb) | Réseaux de neurones PyTorch |
| 05 | [`programme_05_pilotage_direct_Jupyter_MCP.ipynb`](Serie17_programme_05_pilotage_direct_Jupyter_MCP.ipynb) | Démonstration de pilotage en direct de JupyterLab |
| 06 | [`programme_06_robustesse_plan_sondage_specifications.py`](Serie17_programme_06_robustesse_plan_sondage_specifications.py) | Linéarisation (strates × grappes), bootstrap, six spécifications |
| 07 | [`programme_07_machine_learning_validation_grappes_ciblage.py`](Serie17_programme_07_machine_learning_validation_grappes_ciblage.py) | Validation par grappes, PMT robuste, transférabilité, ciblage |
| 08 | [`programme_08_deep_learning_validation_croisee_attention.py`](Serie17_programme_08_deep_learning_validation_croisee_attention.py) | Grille MLP, FT-Transformer en CV, poids d'attention |
| 09 | [`programme_09_synthese_modeles_intervalles_confiance.py`](Serie17_programme_09_synthese_modeles_intervalles_confiance.py) | Ensemble, IC bootstrap des AUC |
| 10 | [`programme_10_cartographie_SIG_regions_prefectures.py`](Serie17_programme_10_cartographie_SIG_regions_prefectures.py) | Cartes (carroyage UTM, graticule, échelle, légende) |
| 11 | [`programme_11_schemas_reseaux_neurones.py`](Serie17_programme_11_schemas_reseaux_neurones.py) | Schémas des architectures |
| 12 | [`programme_12_extraction_resultats_logit.py`](Serie17_programme_12_extraction_resultats_logit.py) | Extraction des résultats, modèle logit |
| 13 | [`programme_13_mise_en_page_article_Word.js`](Serie17_programme_13_mise_en_page_article_Word.js) | Génération automatique de l'article Word |
| 14 | [`programme_14_verification_references.py`](Serie17_programme_14_verification_references.py) | Vérification des références (Crossref, arXiv) |

`utils_ehcvm.py` est le module commun importé par les notebooks.

## Données

Les microdonnées de l'EHCVM 2021-2022 (INSEED, Commission de l'UEMOA, Banque mondiale) **ne sont pas redistribuées ici**, conformément aux conditions d'utilisation de la Microdata Library de la Banque mondiale. Elles s'obtiennent gratuitement sur [microdata.worldbank.org/index.php/catalog/6279](https://microdata.worldbank.org/index.php/catalog/6279) (réf. TGO_2021_EHCVM-2_v02_M), puis se chargent avec le programme 01. Les scripts contiennent des chemins Windows absolus à adapter.

> Contrairement aux séries précédentes, les résultats reposent sur des données d'enquête réelles ; les estimations préfectorales sont indicatives (échantillons réduits).
