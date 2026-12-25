# Vérification de la liste des modèles quasi expérimentaux et correspondance avec les épisodes

Document de contrôle établi le 25 décembre 2026. Les numéros d'épisode suivent la numérotation chronologique de la série (00 à 32). Il reprend, modèle par modèle, la liste collée, indique l'épisode correspondant, le résultat de la vérification de la syntaxe Stata et l'état d'exécution.

Légende de l'état d'exécution :

- **Exécuté** : la commande figure dans le journal Stata 19.5 du 13 novembre 2026 (code retour 0) et la sortie montrée dans l'épisode en provient.
- **À valider** : la syntaxe a été vérifiée sur la documentation du module, mais la commande n'a pas été exécutée. Elle figure dans `26_validation_modeles_complementaires.do`.

## 1. Corrections apportées à la liste collée

1. **mtefe, option `splines(2)`** : syntaxe incorrecte. L'option `splines()` reçoit des points de rupture compris entre 0 et 1 et ne s'emploie qu'avec `polynomial()` de degré 2 ou plus. Forme correcte : `mtefe Y X (D = Z), polynomial(2) splines(0.33 0.67)`. Source : Andresen (2018), Stata Journal 18(1).
2. **« qdid (SSC) »** : il n'existe pas de module de ce nom. La différence de différences par quantile est une option du module `diff` (Villa, 2016) et elle est également rapportée par `cic`.
3. **« rforest (SSC) » pour les forêts causales** : `rforest` est une forêt aléatoire de prédiction, non une forêt causale. Depuis Stata 19, la commande native `cate` estime les effets individualisés par forêt aléatoire généralisée (Athey, Tibshirani et Wager, 2019). L'appel de `grf` sous R reste possible.
4. **« fect (SSC) »** : le module s'installe depuis le dépôt de ses auteurs (`net install fect, from(https://raw.githubusercontent.com/xuyiqing/fect_stata/master/)`), après `reghdfe`. Avec `method("mc")`, l'option `lambda()` doit être renseignée (une liste de valeurs déclenche la validation croisée).
5. **Contrôle synthétique augmenté** : outre l'appel de `augsynth` sous R, il existe un module Stata, `allsynth` (SSC), qui ajoute à `synth` la correction du biais d'Abadie et L'Hour (2021) et de Ben-Michael, Feller et Rothstein (2021). Il requiert `synth`, `distinct` et `elasticregress`.
6. **honestdid** : les options `pre()` et `post()` désignent des positions dans le vecteur des coefficients, et non des années. Après `csdid` puis `estat event`, les deux premières positions sont occupées par les moyennes `Pre_avg` et `Post_avg`.
7. **Heckman** : `heckman` traite la sélection de l'échantillon (résultat observé pour une partie des individus) ; `etregress` traite un traitement binaire endogène (résultat observé pour tous). Les deux situations sont distinguées dans l'épisode 05.
8. **Discontinuité dans la pente** : la syntaxe `rdrobust Y X, c(0) deriv(1)` est conforme ; il est recommandé de préciser `p(2)`. Dans un plan net, le coefficient est un changement de pente du résultat, à diviser par le changement de pente de la règle ; dans un plan flou, ajouter `fuzzy()`.
9. **Terminologie** : le modèle d'Athey et Imbens (2006) se traduit par « changements dans les changements » (changes-in-changes).
10. **ddml** : l'estimation se fait en quatre étapes (`ddml init`, déclaration des apprenants, `ddml crossfit`, `ddml estimate`). `pystacked` suppose Stata relié à Python avec scikit-learn.
11. **eventstudyinteract** : la variable de `cohort()` doit être manquante pour les unités jamais traitées ; `control_cohort()` est une indicatrice du groupe témoin ; les indicatrices de période relative sont à construire soi-même.
12. **did_imputation** : la variable de date d'entrée doit être manquante pour les unités jamais traitées.

## 2. Correspondance modèle par modèle

### Approches classiques

- **Variables instrumentales** (`ivregress`, `ivreg2`). Syntaxe collée conforme. Épisodes 02 et 10. Exécuté.
- **Effets fixes sur panel** (`xtreg, fe`, `reghdfe`). Syntaxe collée conforme. Épisode 03. `xtreg, fe` et l'option native `absorb()` : exécutés ; `reghdfe` : à valider.
- **Régression sur discontinuité** (`rdrobust`). Syntaxe collée conforme. Épisode 04. Exécuté.
- **Sélection de Heckman et traitement endogène** (`heckman`, `etregress`). Syntaxe collée conforme. Épisode 05. `cfregress` (fonction de contrôle) : exécuté ; `heckman` et `etregress` : à valider.
- **Appariement sur score de propension** (`teffects psmatch`, `psmatch2`). Syntaxe collée conforme. Épisode 06. `teffects psmatch` : exécuté ; `psmatch2` : à valider.

### Révolution de la crédibilité et extensions

- **Différence de différences 2x2** (`didregress`). Syntaxe collée conforme. Épisode 07. Exécuté.
- **Estimateurs doublement robustes** (`teffects ipw`, `teffects ipwra`, `teffects aipw`). Syntaxe collée conforme. Épisode 08 (IPW et IPWRA) et épisode 09 (AIPW). Exécuté.
- **Régression à changement de régime endogène, ESR** (`movestay`). Syntaxe collée conforme d'après l'article de Lokshin et Sajaia (2004) ; le fichier d'aide n'a pas pu être consulté directement. Épisode 12. À valider.
- **Effets marginaux du traitement** (`mtefe`, `margte`). Syntaxe collée corrigée (point 1). Épisode 13. À valider.
- **Contrôle synthétique** (`synth`, `synth_runner`). Syntaxe collée conforme, à compléter par `tsset` et les périodes des prédicteurs. Épisode 14. Exécuté.
- **Discontinuité dans la pente** (`rdrobust, deriv(1)`). Syntaxe collée conforme, précisée (point 8). Épisode 16. À valider.
- **Changements dans les changements** (`cic`). Syntaxe collée conforme d'après ma connaissance du module ; le fichier d'aide n'a pas pu être consulté directement. Épisode 17. À valider.

### Développements récents

- **Double apprentissage automatique** (`dsregress`, `xporegress`, `poivregress`, `ddml`). Syntaxe collée conforme. Épisode 20. Commandes natives : exécutées ; `ddml` : à valider.
- **Forêts causales** (`cate`). Liste corrigée (point 3). Épisodes 21 et 22. Exécuté.
- **Callaway et Sant'Anna** (`csdid`, `xthdidregress`, `hdidregress`). Syntaxe collée conforme. Épisode 25. Exécuté.
- **Sun et Abraham** (`eventstudyinteract`). Syntaxe collée conforme, précisée (point 11). Épisode 26. À valider.
- **de Chaisemartin et D'Haultfœuille** (`did_multiplegt_dyn`, et `xtswitchdid` en natif). Syntaxe collée conforme. Épisodes 24 et 27. `xtswitchdid` : exécuté ; `did_multiplegt_dyn` : à valider.
- **Borusyak, Jaravel et Spiess** (`did_imputation`). Syntaxe collée conforme, précisée (point 12). Épisode 28. À valider.
- **Différence de différences synthétique** (`sdid`). Syntaxe collée conforme. Épisodes 14 et 29. Exécuté.
- **Contrôle synthétique augmenté** (`allsynth`, ou `augsynth` sous R). Liste complétée (point 5). Épisode 30. À valider.
- **Complétion de matrices** (`fect`). Installation corrigée (point 4). Épisode 31. À valider.
- **Sensibilité aux tendances parallèles** (`honestdid`). Syntaxe collée conforme, précisée (point 6). Épisode 32. À valider.

## 3. Nature des figures

Les figures dont le nom commence par `ill_` sont des illustrations calculées en Python sur des données simulées ; elles portent la mention « Illustration simulée (Python), non issue de Stata » ou « Schéma de principe ». Elles ne constituent pas des résultats Stata. Les autres figures et toutes les sorties encadrées « Sortie Stata » proviennent de l'exécution du 13 novembre 2026.

## 4. Suite prévue

Après exécution de `26_validation_modeles_complementaires.do` et renvoi du journal `resultats/journaux/validation_modeles_complementaires.log` et des figures `26_*`, les commandes en échec seront corrigées et les sorties réelles seront intégrées aux épisodes concernés.

## 5. Méthodes de la série absentes de la liste collée

La série comprend en outre : l'expérimentation randomisée (épisode 01), les conformistes, la pondération kappa et la fonction de contrôle (épisode 10), l'identification partielle (épisode 11), le traitement continu (épisode 15), les interférences (épisode 18), la médiation causale (épisode 19), les effets hétérogènes et le ciblage (épisode 21), l'analyse de sensibilité (épisode 23) et les diagnostics de la différence de différences (épisode 24). Toutes ces commandes ont été exécutées le 13 novembre 2026.
