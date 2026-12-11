# Article – Pauvreté monétaire, inégalités et ciblage des ménages au Togo (EHCVM 2021-2022)

**Économétrie, apprentissage automatique, apprentissage profond et cartographie SIG**
Kossi Nevame AGBENU – agbeknekoss@gmail.com – décembre 2026

Cet article mesure la pauvreté monétaire et les inégalités au Togo à partir de l'Enquête harmonisée sur les conditions de vie des ménages (EHCVM) 2021-2022, en tenant compte du plan de sondage. Il en identifie les déterminants et compare sept méthodes de ciblage des ménages pauvres en validation croisée par grappes : PMT, régression logistique, forêt aléatoire, XGBoost, LightGBM, perceptron multicouche et FT-Transformer. Les résultats sont spatialisés par région et par préfecture.

## Fichiers de l'article

| Rubrique | Fichier |
|---|---|
| 📄 Article (PDF, 46 pages) | [`Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.pdf`](Serie17_Article_Pauvrete_Inegalites_Ciblage_Togo_EHCVM2021-2022.pdf) |
| 🗄️ Base des résultats de l'article (Excel) | [`Serie17_base_resultats_agreges_EHCVM2021-2022.xlsx`](Serie17_base_resultats_agreges_EHCVM2021-2022.xlsx) |
| 🧱 Structure de la base de données (SQL) | [`Serie17_base_donnees_schema_SQL_EHCVM2021-2022.sql`](Serie17_base_donnees_schema_SQL_EHCVM2021-2022.sql) |
| 🧾 Log d'exécution | [`Serie17_log_execution_analyses_Python.log`](Serie17_log_execution_analyses_Python.log) |

## Programmes d'analyse

| N° | Programme | Rôle dans l'article |
|---|---|---|
| 01 | [`programme_01_construction_base_SQLite_EHCVM.ipynb`](Serie17_programme_01_construction_base_SQLite_EHCVM.ipynb) | Construction de la base relationnelle SQLite |
| 02 | [`programme_02_statistiques_pauvrete_FGT_graphiques.ipynb`](Serie17_programme_02_statistiques_pauvrete_FGT_graphiques.ipynb) | Indices FGT, Gini, statistiques descriptives |
| 03 | [`programme_03_machine_learning_ciblage_pauvrete.ipynb`](Serie17_programme_03_machine_learning_ciblage_pauvrete.ipynb) | Modèles d'apprentissage automatique, SHAP, typologie |
| 04 | [`programme_04_deep_learning_MLP_FT-Transformer.ipynb`](Serie17_programme_04_deep_learning_MLP_FT-Transformer.ipynb) | Réseaux de neurones (MLP, FT-Transformer) |
| 05 | [`programme_05_robustesse_plan_sondage_specifications.py`](Serie17_programme_05_robustesse_plan_sondage_specifications.py) | Précision (strates × grappes) et robustesse des déterminants |
| 06 | [`programme_06_machine_learning_validation_grappes_ciblage.py`](Serie17_programme_06_machine_learning_validation_grappes_ciblage.py) | Validation par grappes, PMT robuste, erreurs de ciblage |
| 07 | [`programme_07_deep_learning_validation_croisee_attention.py`](Serie17_programme_07_deep_learning_validation_croisee_attention.py) | Validation croisée des réseaux, poids d'attention |
| 08 | [`programme_08_synthese_modeles_intervalles_confiance.py`](Serie17_programme_08_synthese_modeles_intervalles_confiance.py) | Comparaison finale des modèles (IC bootstrap) |
| 09 | [`programme_09_cartographie_SIG_regions_prefectures.py`](Serie17_programme_09_cartographie_SIG_regions_prefectures.py) | Cartes de l'article |
| 10 | [`programme_10_extraction_resultats_logit.py`](Serie17_programme_10_extraction_resultats_logit.py) | Modèle logit et tableaux de résultats |

`utils_ehcvm.py` est le module commun importé par les programmes 01 à 04.

## Données

Les microdonnées de l'EHCVM 2021-2022 (INSEED, Commission de l'UEMOA, Banque mondiale) ne sont pas redistribuées, conformément aux conditions de la Microdata Library de la Banque mondiale. Elles s'obtiennent sur [microdata.worldbank.org/index.php/catalog/6279](https://microdata.worldbank.org/index.php/catalog/6279) (réf. TGO_2021_EHCVM-2_v02_M), puis se chargent avec le programme 01.
