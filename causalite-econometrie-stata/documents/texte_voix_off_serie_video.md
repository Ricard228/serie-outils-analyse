# Texte de la voix off de la série vidéo

Narration des trente-trois vidéos, dans l'ordre chronologique de la série. Voix de synthèse, sous-titres incrustés.

## 00. Histoire de l'inférence causale et plan de la série

Fichier : `videos/00_histoire_et_plan_de_la_serie.mp4`

### 1. Une question vieille d'un siècle

Bonjour, et bienvenue. Un programme agricole a-t-il vraiment augmenté les rendements ? Ou les bénéficiaires auraient-ils fait aussi bien sans lui ? Cette question, celle de la causalité, occupe les statisticiens et les économistes depuis un siècle.

La difficulté est toujours la même. On voit ce qu'un ménage a obtenu avec le programme. On ne verra jamais ce qu'il aurait obtenu sans.

Chaque méthode de cette série est une réponse à cette difficulté : une façon de construire, de manière crédible, la situation que l'on n'observe pas.

Cette vidéo d'ouverture pose d'abord deux idées fondatrices, puis raconte l'histoire des méthodes en trois périodes, et annonce les trente-deux épisodes. Leur numéro suit la chronologie.

### 2. Première idée : la cause commune (Reichenbach, 1956)

Avant les méthodes, deux idées fondatrices. La première part d'un constat : une corrélation n'est pas une cause. Les ménages qui adoptent des semences améliorées ont de meilleurs rendements. Est-ce l'effet des semences ?

En 1956, le philosophe Hans Reichenbach formule le principe de la cause commune. Si deux phénomènes sont corrélés, et qu'aucun ne cause l'autre, alors ils ont une cause commune.

Cette cause commune a une propriété précise : dès qu'on en tient compte, la corrélation disparaît. À qualité de sol égale, adoption et rendement ne sont plus liés. On dit que la cause commune fait écran.

Reichenbach en tire une définition probabiliste de la causalité. Une cause augmente la probabilité de son effet, à condition qu'aucun autre facteur ne fasse écran entre les deux.

Toute l'évaluation d'impact est déjà là. Les variables de contrôle, l'appariement, les effets fixes neutralisent les causes communes que l'on observe. Le tirage au sort, les instruments et les seuils contournent celles que l'on n'observe pas.

### 3. En image : la cause commune fait écran (scène dessinée et animée)

Dessinons-le. Deux variables : l'adoption des semences, et le rendement. On les voit varier ensemble.

Ajoutons la qualité du sol. Elle pousse à adopter, et elle augmente le rendement. C'est la cause commune.

Comparons maintenant des ménages qui ont le même sol. Ce chemin se ferme : la cause commune fait écran. S'il n'existe aucune autre cause commune, le lien qui reste entre adoption et rendement est l'effet causal.

### 4. Seconde idée : les résultats potentiels (Rubin, 1974)

La seconde idée donne à la causalité une définition opérationnelle. En 1974, Donald Rubin généralise une notation que Neyman avait introduite en 1923 pour les expériences agricoles.

Chaque ménage a deux résultats potentiels : son rendement s'il est traité, et son rendement s'il ne l'est pas. L'effet causal, pour ce ménage, est leur différence.

Mais on n'observe jamais que l'un des deux. L'autre, le contrefactuel, manque toujours. C'est le problème fondamental de l'inférence causale.

On renonce donc à l'effet individuel, pour viser un effet moyen. Et tout dépend alors du mécanisme d'affectation : la façon dont le traitement a été attribué.

Les deux idées se rejoignent. Si le traitement est tiré au sort, aucune cause commune ne le relie aux résultats potentiels, et la simple différence de moyennes mesure l'effet. Sinon, il faut une méthode. C'est l'objet des trente-deux épisodes.

### 5. En image : deux résultats potentiels, un seul observé (scène dessinée et animée)

Voici un ménage, et ses deux mondes possibles. Avec le programme, son maïs monte jusqu'ici. Sans le programme, il s'arrête là.

L'effet causal, pour ce ménage, est l'écart entre les deux hauteurs.

Mais un ménage ne vit qu'un seul de ces deux mondes. S'il reçoit le programme, l'autre résultat reste caché pour toujours. C'est le contrefactuel.

### 6. Les fondations : des années 1920 à 1983

Tout commence dans les champs. Dans les années 1920, à la station agronomique de Rothamsted, Ronald Fisher tire au sort les parcelles qui recevront un engrais. Avec Neyman, il fonde l'expérimentation randomisée. C'est l'épisode 1.

En 1928, Philip Wright cherche à estimer l'offre et la demande de produits agricoles. Il invente pour cela les variables instrumentales. Épisode 2.

Dans les années 1960, Mundlak utilise des données de panel d'exploitations agricoles pour éliminer l'effet du savoir-faire du producteur : ce sont les effets fixes. Épisode 3.

À la même époque, Thistlethwaite et Campbell étudient des bourses attribuées au-dessus d'un seuil de note. C'est la régression sur discontinuité. Épisode 4.

En 1979, Heckman montre comment corriger un échantillon sélectionné. Épisode 5. Et en 1983, Rosenbaum et Rubin introduisent le score de propension, qui permet d'apparier des individus comparables. Épisode 6.

Entre-temps, les deux idées que nous venons de voir ont donné un cadre à l'ensemble : la cause commune de Reichenbach, en 1956, et les résultats potentiels de Rubin, en 1974.

### 7. La révolution de la crédibilité : de 1985 à 2010 (1)

En 1986, un article de LaLonde fait l'effet d'un choc. Il compare une vraie expérience aux méthodes statistiques de l'époque : celles-ci ne retrouvent pas le bon résultat. Les économistes exigent alors des stratégies d'identification plus crédibles.

La différence de différences s'impose, avec les travaux d'Ashenfelter et Card, puis de Card et Krueger sur le salaire minimum. Épisode 7.

En 1994, Robins et ses coauteurs développent la pondération par l'inverse de la probabilité, puis les estimateurs doublement robustes. Épisodes 8 et 9.

La même année, Imbens et Angrist montrent ce que mesure vraiment une variable instrumentale : un effet local, celui des conformistes. Épisode 10.

Manski, lui, propose de renoncer au chiffre unique quand les hypothèses sont fragiles, et de calculer des bornes. Épisode 11.

Deux modèles prolongent les travaux de Heckman : le changement de régime endogène, épisode 12, et les effets marginaux du traitement, épisode 13.

### 8. La révolution de la crédibilité : de 1985 à 2010 (2)

En 2003, Abadie et Gardeazabal veulent mesurer le coût économique d'un conflit dans une seule région. Ils inventent le contrôle synthétique. Épisode 14.

Hirano et Imbens étendent le score de propension aux traitements continus, comme une dose d'engrais. Épisode 15.

La discontinuité s'enrichit d'une variante, où la règle change de pente au lieu de sauter. Épisode 16.

Athey et Imbens généralisent la différence de différences à des distributions entières. Épisode 17.

Deux questions complètent le tableau. Que faire quand le traitement d'un ménage profite à ses voisins ? Épisode 18. Et par quel mécanisme un effet se produit-il ? Épisode 19.

En 2010, Angrist et Pischke donnent un nom à ce mouvement : la révolution de la crédibilité.

### 9. La frontière récente : de 2018 à aujourd'hui (1)

La période récente est marquée par deux mouvements. Le premier est la rencontre avec l'apprentissage automatique. En 2018, Chernozhukov et ses coauteurs montrent comment l'employer sans biaiser l'effet estimé. Épisode 20.

Athey, Wager et Tibshirani l'utilisent pour chercher à qui un programme profite le plus : ce sont les effets hétérogènes et les forêts causales. Épisodes 21 et 22.

En parallèle, Oster, puis Cinelli et Hazlett, proposent de mesurer la solidité d'un résultat face à une variable omise. Épisode 23.

Le second mouvement est une remise en cause. En 2021, Goodman-Bacon montre que la différence de différences classique se trompe quand les unités entrent dans un programme à des dates différentes. Épisode 24.

Quatre réponses suivent, presque en même temps. Chacune a son épisode, du numéro 25 au numéro 28.

### 10. La frontière récente : de 2018 à aujourd'hui (2)

Le contrôle synthétique se renouvelle lui aussi : il se combine à la différence de différences, épisode 29, il se corrige de son biais, épisode 30, et il se généralise par la complétion de matrices, épisode 31.

Enfin, en 2023, Rambachan et Roth apprennent à mesurer ce qu'il advient d'un résultat quand les tendances ne sont pas tout à fait parallèles. C'est le dernier épisode, le numéro 32.

Cette histoire a été reconnue par trois prix Nobel d'économie : Heckman en 2000 ; Banerjee, Duflo et Kremer en 2019, pour l'approche expérimentale ; Card, Angrist et Imbens en 2021.

### 11. Comment suivre la série

Tous les épisodes suivent le même chemin : la question, l'hypothèse, la forme des données, le code Stata, la lecture de la sortie, puis les pièges.

Les données sont simulées, pour que la valeur vraie soit connue. Et chaque épisode dit clairement si le code a été exécuté, ou s'il reste à valider.

Vous pouvez suivre la série dans l'ordre, ou aller droit à votre situation. Un tirage au sort est possible : épisode 1. Une règle à seuil : épisodes 4 et 16.

Des caractéristiques observées expliquent le traitement : épisodes 6, 8, 9, 20 et 23. Le traitement est choisi, et vous disposez d'un instrument : épisodes 2, 10 et 13.

Vous observez des traités et des témoins, avant et après : épisode 7, puis 24 à 28, et 32. Une seule unité est traitée : épisodes 14, et 29 à 31.

Commençons par le commencement : le tirage au sort. Rendez-vous dans l'épisode 1.

## 01. Expérimentation randomisée

Fichier : `videos/01_experimentation_randomisee.mp4`

### 1. Le problème de toute évaluation

Bonjour. Chaque épisode de cette série présente une méthode d'évaluation d'impact, de l'idée jusqu'à la lecture des résultats sous Stata. Nous commençons par la plus simple : l'expérimentation randomisée.

Prenons un ménage agricole. Avec le programme, il obtient un certain rendement. Sans le programme, il en aurait obtenu un autre. L'effet, c'est la différence entre les deux.

Le problème, c'est qu'on n'observe jamais les deux à la fois. Il faut donc un groupe de comparaison.

Le tirage au sort règle ce problème. Si le hasard décide qui reçoit le programme, les deux groupes se ressemblent en moyenne, sur tout : ce qu'on observe, et ce qu'on n'observe pas.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Au départ, une population de ménages, tous différents. Certains sont plus habiles que d'autres, et cela ne se voit pas dans les données.

Une pièce décide pour chacun. Pile, le programme. Face, le groupe témoin. Le hasard ne regarde pas l'habileté : en moyenne, il en place autant de chaque côté.

Les deux groupes se ressemblent donc, sur ce qu'on voit comme sur ce qu'on ne voit pas. La différence entre leurs rendements moyens mesure l'effet du programme.

### 3. La base, et le contrôle de l'équilibre

Notre base contient 4 000 ménages, une ligne par ménage. Le résultat est le rendement, rdt. Le traitement est le bon de subvention, tiré au sort.

Premier réflexe : vérifier que le tirage a bien équilibré les deux groupes. Cette commande compare les moyennes des caractéristiques, avec un test pour chacune.

L'âge et la superficie sont équilibrés. L'éducation diffère un peu : 3,86 années contre 4, avec une probabilité critique de 0,026.

Faut-il s'inquiéter ? Non. Avec cinq tests, il est fréquent qu'un écart apparaisse par hasard. Mais nous en tiendrons compte par un ajustement.

### 4. Estimer l'effet

L'estimation tient en une commande. On régresse le rendement sur le bon, avec une variance robuste.

Regardez la ligne du bon. Le coefficient vaut 119. Les ménages qui ont reçu le bon produisent en moyenne 119 kilos de plus par hectare.

L'intervalle de confiance va de 81 à 157. Il exclut zéro, et il contient la valeur vraie, qui est de 104.

La constante, 1 678, est le rendement moyen sans bon. L'effet représente donc environ 7 % de ce rendement.

### 5. Gagner en précision avec les covariables

On peut faire mieux en utilisant les caractéristiques des ménages. La méthode de Lin consiste à centrer chaque covariable, puis à l'interagir avec le traitement.

Le coefficient du bon devient 112, plus proche de la valeur vraie, et son erreur type diminue : 18,6 au lieu de 19,4.

L'ajustement corrige le petit déséquilibre de l'éducation, et il réduit la variance. Dans une expérience, il ne peut pas introduire de biais.

### 6. Permutation, puissance, et pièges

Pour vérifier le résultat sans aucune hypothèse, on redistribue le bon au hasard 2 000 fois. Aucun tirage n'atteint l'écart observé.

Avant l'enquête, calculez la taille de l'échantillon. Pour détecter 60 kilos, il faut 884 ménages par groupe. Si le tirage se fait par village, il en faut presque le double : 1 740.

Deux pièges pour finir. Cet effet est celui de l'offre du bon, pas celui des semences. Et si le tirage est fait par village, il faut grouper les erreurs types par village.

## 02. Variable instrumentale et effet local

Fichier : `videos/02_variables_instrumentales.mp4`

### 1. Quand le traitement est choisi

Dans cet épisode, le traitement est l'adoption de semences améliorées. Ce sont les ménages qui décident. Et ceux qui adoptent sont aussi les plus habiles.

Cette aptitude, nous ne l'observons pas. Elle agit à la fois sur l'adoption et sur le rendement. Aucun ajustement sur les variables observées ne peut la corriger.

Résultat : la régression ordinaire donne 694 kilos, alors que l'effet vrai est de 460. Elle surestime de moitié.

La solution est une variable instrumentale : une variable qui pousse à adopter, mais qui n'agit pas autrement sur le rendement. Nous en avons une : le bon de subvention, tiré au sort.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. L'aptitude, que l'on n'observe pas, agit sur l'adoption et sur le rendement. Elle brouille le lien entre les deux.

Le bon de subvention, lui, est tiré au sort. Il pousse à adopter. Il n'a aucun lien avec l'aptitude, et il n'agit sur le rendement qu'à travers l'adoption.

On ne retient donc que la part de l'adoption déclenchée par le bon. L'effet se lit comme un rapport : ce que le bon change au rendement, divisé par ce qu'il change à l'adoption.

### 3. Les trois conditions

Un instrument doit remplir trois conditions. La première, la pertinence : il doit réellement modifier le traitement. Celle-ci se vérifie dans les données.

La deuxième, l'exclusion : l'instrument n'agit sur le résultat que par le traitement. Elle ne se teste pas. Elle se défend, par la connaissance du terrain.

La troisième, la monotonie : l'instrument ne doit décourager personne d'adopter. Un bon de subvention ne fait renoncer aucun ménage aux semences.

Ici, l'exclusion est plausible, car le bon ne peut servir qu'à acheter des semences.

### 4. Deux étapes, une commande

Première étape. Le bon fait-il vraiment adopter ? On régresse l'adoption sur le bon.

Oui : le bon augmente la probabilité d'adopter de 25 points.

Seconde étape. On estime l'effet de l'adoption, avec le bon pour instrument. Les deux variables se placent entre parenthèses, séparées par le signe égal.

Le coefficient vaut 470 kilos. C'est l'effet du bon sur le rendement, 119, divisé par son effet sur l'adoption, 0,25.

### 5. Pour qui cet effet vaut-il ?

Cet effet ne vaut pas pour tout le monde. Il existe trois types de ménages. Les toujours preneurs adoptent avec ou sans bon. Les jamais preneurs n'adoptent pas, même avec le bon.

Les conformistes adoptent seulement s'ils reçoivent le bon. Eux seuls changent de comportement. L'effet estimé est donc le leur : on l'appelle l'effet local.

Leur effet vrai est de 405. Sur ce graphique, les estimations par instrument, en bleu, encadrent cette valeur. La régression ordinaire, en rouge, en est très loin.

### 6. L'instrument est-il assez fort ?

Un instrument faible donne des résultats trompeurs. Après l'estimation, cette commande mesure sa force.

La statistique F vaut 326. La règle usuelle demande au moins 10. L'instrument est donc très fort.

Depuis Stata 19, une autre commande fournit un intervalle de confiance qui reste valable même si l'instrument est faible. Ici, il va de 312 à 563.

À retenir : l'instrument mesure l'effet pour les conformistes. Et la précision est plus faible : l'erreur type est quatre fois celle de la régression ordinaire.

## 03. Effets fixes sur données de panel

Fichier : `videos/03_effets_fixes_panel.mp4`

### 1. Ce qui ne change pas, et qu'on ne voit pas

Bonjour. Voici l'un des modèles les plus anciens et les plus utilisés de l'économétrie appliquée : le modèle à effets fixes sur données de panel.

Chaque exploitation a des caractéristiques propres, qui ne changent pas d'une année à l'autre et que l'on n'observe pas : la qualité du sol, le savoir-faire du producteur.

Si ces caractéristiques influencent à la fois le traitement et le résultat, la comparaison entre exploitations est biaisée. Sur ce schéma, la droite en pointillé monte, alors que, dans chaque unité, la relation descend.

La solution : suivre les mêmes unités dans le temps, et comparer chaque unité à elle-même.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Trois exploitations, suivies dans le temps. Chacune a son niveau propre, lié à son sol et à son savoir-faire.

L'effet fixe retire à chaque exploitation sa propre moyenne. Les écarts de niveau disparaissent.

Il ne reste que les variations dans le temps, à l'intérieur de chaque exploitation. C'est avec elles seules que l'on estime l'effet. Tout ce qui est fixe, observé ou non, est éliminé.

### 3. La base et les commandes

Il faut un panel en format long : une ligne par unité et par année. Le terme alpha absorbe tout ce qui est propre à l'unité, le terme lambda tout ce qui est commun à une année.

Stata offre une commande native. On déclare le panel, puis on demande l'estimateur à effets fixes, avec des indicatrices d'année et des erreurs types groupées par unité.

Une commande communautaire très répandue fait la même chose, plus vite, et accepte plusieurs dimensions d'effets fixes : unité, année, mais aussi village ou filière.

### 4. Lire le résultat

Sur ces mêmes données, la différence de différences, présentée dans l'épisode 7, donne un effet de 70.

Ce n'est pas un hasard : avec deux groupes et une seule date d'entrée, la différence de différences est exactement une régression à effets fixes d'unité et d'année. On attend donc le même coefficient. La validation sous Stata le confirmera.

Les versions récentes de Stata acceptent aussi une option qui absorbe des effets fixes dans d'autres commandes. Ici, exécutée dans l'épisode 2, l'estimation par instrument avec des effets fixes de village.

Deux cents effets de village sont absorbés, sans être affichés, et l'effet de l'adoption vaut 433.

### 5. Les limites

Trois limites à connaître. Les effets fixes n'éliminent que ce qui est constant dans le temps. Un facteur qui évolue, comme la santé du producteur, reste une source de biais.

L'effet n'est identifié que par les unités dont le traitement change. Celles qui sont toujours traitées, ou jamais, n'apportent rien à son estimation.

Enfin, quand les entrées sont échelonnées et que les effets diffèrent d'une cohorte à l'autre, ce modèle devient trompeur. C'est l'objet des épisodes 24 à 28.

## 04. Régression sur discontinuité

Fichier : `videos/04_regression_discontinuite.mp4`

### 1. Un seuil qui crée une expérience

Bonjour. Beaucoup de programmes sont attribués selon une règle : un score, et un seuil. En dessous, on est éligible. Au-dessus, non.

Cette règle crée une expérience naturelle. Un ménage juste sous le seuil et un ménage juste au-dessus sont presque identiques. Seule l'éligibilité les sépare.

Voici nos données. Chaque point est une moyenne de consommation, selon la distance au seuil. Au seuil, la courbe saute. Ce saut, c'est l'effet du programme.

L'hypothèse est simple : sans le programme, la consommation aurait évolué sans rupture au passage du seuil.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Sur l'axe, le score. Au milieu, le seuil. Deux ménages voisins : l'un juste en dessous, éligible ; l'autre juste au-dessus, non éligible.

De chaque côté, on ajuste une droite sur les ménages proches du seuil.

L'écart vertical entre les deux droites, exactement au seuil, est l'effet du programme. Il vaut pour les ménages proches du seuil, et pas forcément pour les autres.

### 3. La base et le plan flou

La base compte 5 000 ménages. Trois variables suffisent : le résultat, ici le logarithme de la consommation ; le score, centré sur le seuil ; et le transfert reçu.

Dans nos données, les éligibles ont un score négatif. On change donc son signe, pour les placer à droite du seuil.

Attention : la règle n'est pas appliquée à la lettre. 85 % des éligibles reçoivent le transfert, et 10 % des non-éligibles aussi.

On parle alors de plan flou. L'éligibilité sert d'instrument pour le transfert, exactement comme dans l'épisode sur les variables instrumentales.

### 4. Estimer et lire

Première commande, le graphique que nous venons de voir. Seconde commande, l'estimation, avec l'option fuzzy qui désigne le traitement réellement reçu.

La commande choisit elle-même la fenêtre autour du seuil : 0,56 de chaque côté. Elle garde 979 ménages à gauche et 1 134 à droite.

Première étape : au seuil, la probabilité de recevoir le transfert saute de 76 points.

Effet du transfert : 0,32 en logarithme. La consommation augmente donc d'un bon tiers.

Pour l'inférence, lisez la ligne Robust : l'intervalle va de 0,21 à 0,43. Il contient la valeur vraie, 0,25.

### 5. Trois contrôles de validité

Premier contrôle : les ménages ont-ils pu manipuler leur score pour passer du bon côté ? Si oui, on verrait un amas juste après le seuil.

Le test de densité donne une probabilité de 0,35. Aucun signe de manipulation.

Deuxième contrôle : une caractéristique fixée d'avance, comme la taille du ménage, ne doit pas sauter au seuil. Ici, le saut estimé est de 0,04 personne, non significatif.

Troisième contrôle : faire varier la fenêtre. Avec 0,2, puis 0,4, puis 0,6, l'effet passe de 0,45 à 0,34, puis 0,32. Plus la fenêtre est étroite, plus l'estimation est imprécise.

### 6. Ce qu'il faut retenir

Trois points. L'effet est local : il vaut pour les ménages proches du seuil, et, dans un plan flou, pour ceux que l'éligibilité fait changer de statut.

Laissez la commande choisir la fenêtre, puis montrez que le résultat résiste à d'autres choix.

Enfin, commencez toujours par le graphique. Si le saut ne se voit pas à l'œil, méfiez-vous du chiffre.

## 05. Sélection de Heckman et traitement endogène

Fichier : `videos/05_selection_heckman_traitement_endogene.mp4`

### 1. Deux problèmes à ne pas confondre

Bonjour. Le nom de Heckman recouvre deux situations différentes, que l'on confond souvent. Stata a une commande pour chacune.

Premier cas : la sélection de l'échantillon. Le résultat n'est observé que pour une partie des individus. Par exemple, on ne connaît le prix de vente que pour les producteurs qui ont vendu.

Second cas : le traitement endogène. Le résultat est observé pour tous, mais le traitement est choisi, pour des raisons inobservées.

Le danger du premier cas se voit ici. Les points bleus sont les seuls observés. La droite rouge, ajustée sur eux, s'écarte de la relation vraie, en vert.

### 2. L'idée en image (scène dessinée et animée)

Voyons le premier cas sur un dessin. Parmi tous les producteurs, seuls ceux qui ont vendu livrent un prix. Les autres restent dans l'ombre.

Or ce qui pousse à vendre influence aussi le prix obtenu. Les deux équations partagent une part d'inobservé. C'est la corrélation rho.

La correction ajoute à l'équation du résultat un terme qui mesure cette sélection. Pour l'identifier solidement, il faut une variable qui agit sur la sélection, mais pas sur le résultat.

### 3. Le principe de la correction

Le modèle comporte deux équations. Une équation de sélection, de type probit, explique qui est observé, ou qui est traité.

L'équation de résultat reçoit ensuite un terme de correction : l'inverse du ratio de Mills, calculé à partir de la première équation.

Le coefficient rho mesure le lien entre les facteurs inobservés des deux équations. S'il est nul, il n'y a pas de biais de sélection.

Une condition est essentielle : une variable qui explique la sélection, mais pas le résultat. Sans elle, la correction ne repose que sur la forme de la loi normale.

### 4. Les deux commandes

Pour la sélection de l'échantillon : le prix n'est observé que si le producteur vend. Le passage d'un collecteur dans le village explique la vente, et il est supposé sans effet sur le prix.

Pour le traitement endogène, on reprend l'adoption des semences. Le bon de subvention figure dans l'équation du traitement, et pas dans celle du rendement.

Dans la sortie, on lit trois choses : le coefficient du traitement, le coefficient rho, et le test d'indépendance des deux équations, en bas du tableau.

### 5. Ce que nos données disent déjà

La commande voisine, la fonction de contrôle, est présentée dans l'épisode 10. Elle repose sur la même idée : un probit pour l'adoption, puis un terme de correction dans l'équation du rendement.

L'effet de l'adoption vaut 427, et le terme de correction, 174, est nettement significatif : la sélection est bien réelle.

À retenir : ces modèles reposent sur la normalité des erreurs et sur la variable d'exclusion. Comparez toujours avec l'estimation par instrument de l'épisode 2, qui se passe de la normalité.

## 06. Appariement sur score de propension

Fichier : `videos/06_appariement_score_propension_psm.mp4`

### 1. Comparer des ménages qui se ressemblent

Bonjour. Dans cet épisode, le traitement est l'accès au crédit. Il n'est pas tiré au sort : les ménages plus éduqués, mieux dotés en terre et plus proches du marché l'obtiennent plus souvent.

La comparaison simple donne 267 kilos par hectare en faveur des bénéficiaires. L'effet vrai, connu parce que les données sont simulées, est de 199.

L'idée de l'appariement est très intuitive : pour chaque bénéficiaire, trouver un non-bénéficiaire qui lui ressemble, et comparer leurs rendements.

Mais avec quatre ou cinq caractéristiques, les sosies parfaits deviennent rares. En 1983, Rosenbaum et Rubin montrent qu'il suffit d'apparier sur un seul nombre : la probabilité de recevoir le traitement, compte tenu des caractéristiques.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. On range chaque ménage sur un axe, selon son score de propension : sa probabilité d'obtenir le crédit, entre zéro et un. En haut, les bénéficiaires. En bas, les autres.

Pour chaque bénéficiaire, on cherche le non-bénéficiaire dont le score est le plus proche, et on les relie. On compare ensuite les rendements à l'intérieur de chaque paire.

À droite, des bénéficiaires au score très élevé ne trouvent aucun voisin. Ils sortent du support commun, et l'effet estimé ne les concerne pas.

### 3. Deux hypothèses, quatre étapes

La méthode repose sur deux hypothèses. La première : une fois les caractéristiques observées prises en compte, le crédit est comme tiré au sort. Aucun facteur caché n'intervient.

La seconde : pour chaque profil, on trouve à la fois des bénéficiaires et des non-bénéficiaires. C'est le recouvrement.

La démarche tient en quatre étapes. Estimer le score, par un modèle logit. Vérifier le recouvrement. Apparier chaque ménage à son plus proche voisin de l'autre groupe. Puis comparer.

Voici le recouvrement sur nos données. Les deux distributions du score, en bleu et en rouge, se superposent largement, entre 0,2 et 0,7. La condition est remplie.

### 4. La commande et sa lecture

Une seule commande réalise les quatre étapes. La première parenthèse contient le résultat. La seconde, le traitement, suivi des variables du score.

Deux options règlent l'appariement : le nombre de voisins, ici un seul, et l'écart maximal toléré entre deux scores, ici 0,1.

L'en-tête confirme que chaque ménage a trouvé exactement un voisin.

L'effet moyen du crédit est estimé à 226 kilos par hectare. L'intervalle de confiance, de 182 à 269, contient la valeur vraie, 199.

Remarquez la mention au-dessus des erreurs types. Elles suivent la méthode d'Abadie et Imbens, qui tient compte du fait que le score est lui-même estimé.

### 5. Variantes et vérifications

On peut aussi apparier directement sur les caractéristiques, avec une correction du biais. Sur nos données, l'effet vaut alors 217.

Pour obtenir l'effet sur les seuls bénéficiaires, on ajoute l'option atet. Et après l'estimation, deux commandes contrôlent l'équilibre et le recouvrement.

Beaucoup d'études utilisent un module communautaire plus ancien. Attention : ses erreurs types ne tiennent pas compte de l'estimation du score.

### 6. Ce qu'il faut retenir

Quatre points à retenir. L'appariement n'équilibre que les caractéristiques observées. Un facteur caché, comme l'aptitude du producteur, reste une source de biais.

Si certains ménages n'ont aucun voisin dans la limite fixée, la commande s'arrête et propose de les repérer. Les écarter change la population pour laquelle l'effet est estimé.

N'incluez dans le score que des variables antérieures au traitement. Une conséquence du crédit n'y a pas sa place.

Enfin, l'appariement écarte de l'information. Ici, son erreur type est de 22, contre 19 pour la pondération, que nous verrons dans l'épisode 8.

## 07. Différence de différences

Fichier : `videos/07_difference_de_differences.mp4`

### 1. Deux différences valent mieux qu'une

Bonjour. Dans cet épisode, c'est le temps qui nous fournit la comparaison. On observe des unités traitées et des unités témoins, avant et après le programme.

Comparer les traités avant et après ne suffit pas : tout évolue avec le temps. Comparer traités et témoins après ne suffit pas non plus : ils étaient différents dès le départ.

La solution : faire les deux différences. On retire de l'évolution des traités l'évolution des témoins.

L'hypothèse clé : sans le programme, les deux groupes auraient suivi des tendances parallèles.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Deux groupes suivis dans le temps. Avant le programme, les témoins et les traités évoluent du même pas.

Après, les traités décrochent vers le haut. En pointillé, la trajectoire qu'ils auraient suivie sans le programme : la même pente que les témoins.

L'effet est l'écart entre la trajectoire observée et cette trajectoire en pointillé. Tout repose sur le parallélisme des tendances.

### 3. La base : un panel en format long

La base est un panel : 300 unités suivies pendant dix ans. Une ligne par unité et par année.

La variable cohorte indique l'année d'entrée dans le programme. La variable traite passe de zéro à un cette année-là, et reste à un ensuite.

Commençons par le cas simple : une seule date d'entrée. On garde la cohorte de 2019 et les unités jamais traitées.

La première parenthèse contient le résultat, la seconde le traitement. L'option group indique le niveau auquel les erreurs types sont groupées.

### 4. Lire l'effet et tester l'hypothèse

Voici le résultat. L'effet moyen sur les traités vaut 70. L'intervalle va de 63 à 78, et contient la valeur vraie, 77,5.

Les tendances étaient-elles parallèles avant le programme ? Une commande le teste.

La probabilité vaut 0,14. On ne rejette pas le parallélisme.

Et le graphique confirme : avant le trait vertical, les deux courbes évoluent ensemble. Après, celle des traités décroche vers le haut.

### 5. Quand les entrées sont échelonnées

En pratique, les unités entrent rarement toutes en même temps. Ici, trois cohortes : 2019, 2020 et 2022. Et l'effet grandit avec les années.

Il faut alors un estimateur qui ne compare jamais une unité traitée à une autre déjà traitée. C'est le rôle de cette commande.

Elle estime un effet par cohorte et par année, puis les regroupe selon la durée d'exposition. C'est l'étude d'événement.

À droite de zéro, l'effet monte de 33 la première année à 98 après cinq ans. À gauche, les coefficients restent proches de zéro. Un seul sur six s'en écarte, ce qui peut arriver par hasard.

### 6. Ce qu'il faut retenir

Trois points à retenir. L'hypothèse de tendances parallèles ne se prouve pas. Le test porte sur le passé, pas sur ce qui se serait produit ensuite.

Groupez toujours les erreurs types au niveau où le traitement est décidé : le village, le district, et non le ménage.

Enfin, dès que les entrées sont échelonnées, abandonnez la régression classique à doubles effets fixes. L'épisode 24 montre pourquoi.

## 08. Pondération par l'inverse de la probabilité : IPW et IPWRA

Fichier : `videos/08_ponderation_ipw_ipwra.mp4`

### 1. Repondérer plutôt qu'apparier

Bonjour. L'appariement de l'épisode 6 écarte les ménages qui ne trouvent pas de voisin. La pondération garde tout le monde, et donne à chacun un poids.

L'idée vient des sondages, avec les travaux de Horvitz et Thompson en 1952. Un individu qui avait peu de chances d'être enquêté représente beaucoup de monde : on lui donne un poids élevé.

Ici, c'est la même logique. Un bénéficiaire qui avait peu de chances d'obtenir le crédit est rare. Il reçoit un poids élevé : l'inverse de son score de propension.

Une fois pondérés, les deux groupes ont les mêmes caractéristiques. Tout se passe comme si le crédit avait été tiré au sort.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Chez les bénéficiaires, les profils modestes sont rares. Chez les non-bénéficiaires, ce sont les profils favorisés qui sont rares. Les deux groupes ne se ressemblent pas.

La pondération grossit, dans chaque groupe, les profils rares. Le bénéficiaire modeste compte davantage. Le non-bénéficiaire favorisé aussi.

Une fois pondérés, les deux groupes ont la même composition, et l'on peut comparer leurs rendements moyens. La version doublement robuste ajoute un modèle du rendement : il suffit que l'un des deux modèles soit juste.

### 3. La commande IPW et sa lecture

La commande reprend la syntaxe de l'épisode précédent. La première parenthèse contient seulement le résultat. La seconde, le traitement et les variables du score.

L'effet moyen du crédit vaut 217 kilos par hectare. L'intervalle, de 180 à 254, contient la valeur vraie, 199.

La seconde ligne donne le rendement moyen que la population obtiendrait sans crédit : 1 647 kilos. Le crédit apporte donc environ 13 % de plus.

### 4. Vérifier que les poids font leur travail

Une pondération ne vaut que si elle équilibre réellement les deux groupes. Cette commande compare les écarts avant et après.

Avant pondération, les écarts atteignent 0,17 à 0,25 écart type. Après, ils sont tous inférieurs à 0,01.

Un test global confirme cette lecture : la probabilité vaut 0,18, on ne rejette pas l'équilibre.

Le graphique résume le tout : en rouge avant, en bleu après.

### 5. Le danger des poids extrêmes

La pondération a un point faible. Si un score est très proche de zéro ou de un, son inverse devient énorme. Quelques ménages peuvent alors dominer toute l'estimation.

Une règle courante consiste à ne garder que les ménages dont le score est compris entre 0,1 et 0,9.

Sur nos données, cette règle n'écarte personne : les 4 000 ménages sont conservés. Les scores sont loin des extrêmes, et les poids restent raisonnables.

### 6. IPWRA : la pondération et la régression ensemble

L'estimateur IPWRA, que l'on trouve parfois écrit IPWRE, ajoute une précaution. Il combine la pondération avec une régression du rendement sur les caractéristiques, estimée dans chaque groupe.

Son intérêt : il reste valable si l'un des deux modèles est mal spécifié, celui du score ou celui du rendement. On dit qu'il est doublement robuste.

La première parenthèse contient maintenant le rendement et ses déterminants. Ici, on demande l'effet sur les seuls bénéficiaires.

L'effet du crédit sur les bénéficiaires vaut 220 kilos. Sans crédit, ces mêmes ménages auraient obtenu 1 674 kilos en moyenne.

### 7. Ce qu'il faut retenir

Trois points à retenir. La pondération simple repose entièrement sur le modèle du score. Vérifiez toujours l'équilibre et la distribution des poids.

L'estimateur IPWRA offre une seconde protection. L'épisode suivant présente un autre estimateur doublement robuste, et compare tous les résultats.

Enfin, aucune pondération ne corrige un facteur que l'on n'observe pas. L'épisode 23 montre comment mesurer cette fragilité.

## 09. Sélection sur observables et double robustesse

Fichier : `videos/09_selection_observables_double_robustesse.mp4`

### 1. Quand le traitement n'est pas tiré au sort

Dans cet épisode, le traitement est l'accès au crédit. Rien n'est tiré au sort : les ménages plus éduqués, mieux dotés en terre et plus proches du marché obtiennent plus souvent un crédit.

Or ces mêmes caractéristiques augmentent aussi le rendement. La comparaison simple mélange donc l'effet du crédit et l'avantage de départ des bénéficiaires.

La méthode repose sur deux hypothèses. La première : une fois les caractéristiques observées prises en compte, le crédit est comme tiré au sort.

La seconde s'appelle le recouvrement : pour chaque profil de ménage, on doit trouver des bénéficiaires et des non-bénéficiaires.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. L'éducation, la terre et la distance au marché agissent sur l'accès au crédit, et sur le rendement. Elles ouvrent un chemin détourné entre les deux.

Ajuster sur ces caractéristiques ferme ce chemin. À profil égal, le crédit est comme tiré au sort.

Pour ajuster, deux modèles sont possibles : celui du rendement, et celui de l'accès au crédit. L'estimateur doublement robuste combine les deux, et reste valable si un seul est correct.

### 3. Trois façons d'ajuster

Stata propose trois estimateurs, dans la même famille de commandes. Le premier modélise le rendement : on prédit, pour chaque ménage, son rendement avec et sans crédit.

Le deuxième modélise l'accès au crédit. Chaque ménage est pondéré par l'inverse de sa probabilité d'être dans son groupe.

Le troisième combine les deux. Il est doublement robuste : il reste valable si l'un des deux modèles est mal spécifié.

Ici, les trois donnent presque le même résultat : 216,5, puis 217,0, puis 216,6. Cet accord est rassurant.

### 4. Lire la sortie

Voici la sortie de l'estimateur doublement robuste. La première ligne est l'effet moyen du crédit dans la population.

Il vaut 217 kilos par hectare. L'intervalle de confiance, de 179 à 254, contient la valeur vraie, 199.

La seconde ligne est le rendement moyen qu'aurait la population sans crédit : 1 647 kilos. L'effet représente donc 13 % de ce niveau.

Pour obtenir l'effet sur les seuls bénéficiaires, on ajoute une option à la commande. Ici, il vaut 220.

### 5. Contrôler l'équilibre

Une estimation ne vaut que si la pondération a rendu les deux groupes comparables. Cette commande le vérifie.

La colonne Raw donne les écarts avant pondération, en écarts types. Ils atteignent 0,17 à 0,25, bien au-delà du seuil de 0,1.

La colonne Weighted donne les écarts après pondération. Ils sont tous inférieurs à 0,01. Les groupes sont équilibrés.

Le graphique résume cette lecture : en rouge avant, en bleu après.

### 6. Recouvrement, appariement, et pièges

Second contrôle, le recouvrement. À gauche, les deux distributions du score de propension se superposent largement : chaque profil compte des traités et des non-traités.

À droite, tous les estimateurs se regroupent. L'appariement, qui associe à chaque ménage ses plus proches voisins de l'autre groupe, donne 217 sur les covariables et 226 sur le score.

Deux pièges. L'équilibre ne concerne que les variables observées : un facteur omis reste possible. Et il ne faut jamais ajuster sur une variable que le traitement a lui-même modifiée.

## 10. Conformistes, pondération et fonction de contrôle

Fichier : `videos/10_conformistes_kappa_fonction_controle.mp4`

### 1. Qui sont les conformistes ?

L'épisode 2 a montré que l'instrument mesure l'effet pour les conformistes. Mais qui sont-ils ? On ne peut pas les désigner un par un. On peut pourtant décrire leur profil moyen.

L'astuce est simple. On multiplie une caractéristique par l'adoption, puis on utilise ce produit comme résultat dans la même commande.

Résultat : les conformistes ont en moyenne 4,2 années d'éducation, contre 3,9 dans la population. Ils ressemblent donc à l'ensemble des ménages.

C'est important pour la portée du résultat : ici, l'effet local ne concerne pas un groupe atypique.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Face au bon, la population se partage en trois types. Ceux qui adoptent toujours. Ceux qui n'adoptent jamais. Et les conformistes, qui adoptent seulement s'ils reçoivent le bon.

Sans bon, seuls les premiers adoptent. Avec bon, les conformistes les rejoignent.

La différence entre les deux lignes isole donc les conformistes. C'est pour eux, et pour eux seuls, que l'instrument mesure l'effet.

### 3. Quand l'instrument dépend de caractéristiques

Jusqu'ici, le bon était tiré au sort avec la même probabilité pour tous. Supposons maintenant qu'il soit attribué trois fois plus souvent aux ménages éduqués.

L'estimateur simple devient faux. Il donne 824 kilos, le double de la valeur vraie. Le bon capte désormais l'avantage des ménages éduqués.

Une commande récente corrige ce défaut. Dans la troisième parenthèse, on indique l'instrument, suivi des variables qui déterminent son attribution.

Chaque ménage est pondéré selon sa probabilité de recevoir le bon. L'estimation redescend à 491, et son intervalle, de 360 à 622, contient de nouveau la valeur vraie.

### 4. Vérifier, puis tester l'endogénéité

Comme pour le score de propension, on vérifie l'équilibre. Avant pondération, l'écart d'éducation entre ménages avec et sans bon est de 0,84 écart type. Après, il est nul.

Autre outil : la fonction de contrôle. On estime d'abord l'adoption, puis on ajoute au modèle du rendement un terme qui représente la part inobservée de cette décision.

La première ligne donne l'effet de l'adoption : 427 kilos, proche des estimations précédentes.

La seconde est la plus intéressante. Le coefficient de la fonction de contrôle, 174, est nettement significatif. C'est un test direct : l'adoption est bien endogène.

### 5. Ce qu'il faut retenir

Trois idées à retenir. Après toute estimation par instrument, décrivez les conformistes : c'est à eux que le résultat s'applique.

Si la probabilité de recevoir l'instrument dépend de caractéristiques, modélisez-la explicitement, et vérifiez l'équilibre.

Enfin, la fonction de contrôle teste l'endogénéité. Mais elle repose sur une hypothèse supplémentaire sur la loi des erreurs, que l'instrument ne valide pas.

## 11. Identification partielle : les bornes

Fichier : `videos/11_identification_partielle_bornes.mp4`

### 1. Accepter de ne pas tout savoir

Toutes les méthodes vues jusqu'ici donnent un chiffre, au prix d'hypothèses. Et si ces hypothèses sont douteuses ? On peut alors renoncer au chiffre unique, et chercher un intervalle.

Prenons un résultat binaire : dépasser 1 600 kilos par hectare. Pour les adoptants, on ignore ce qu'ils auraient obtenu sans adopter. Cette probabilité inconnue est comprise entre zéro et un.

En remplaçant l'inconnu par zéro, puis par un, on obtient deux bornes. Sans aucune hypothèse, l'effet de l'adoption est compris entre moins 0,23 et plus 0,77.

C'est large : la largeur vaut toujours un. Mais c'est certain. Avec l'instrument, l'intervalle se resserre : de moins 0,06 à plus 0,68.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Sur cet axe, l'effet possible. Sans aucune hypothèse, on ne sait qu'une chose : il se trouve quelque part dans ce large intervalle.

Chaque hypothèse supplémentaire, si elle est crédible, resserre l'intervalle.

C'est un arbitrage. Plus on suppose, plus la réponse est précise, mais moins elle est sûre. Un chiffre unique n'est que le cas limite : celui où l'on suppose le plus.

### 3. L'attrition : un cas très fréquent

Voici une situation que tout enquêteur connaît. Entre l'enquête de base et l'enquête finale, des ménages disparaissent. Et ceux qui ont reçu le bon répondent davantage.

Pourquoi est-ce grave ? Le bon retient dans l'échantillon des ménages peu performants qui, sans lui, seraient partis. Les deux groupes de répondants ne sont plus comparables, alors même que le bon était tiré au sort.

Dans notre base, la variable repond vaut 1 si le ménage a répondu, et le rendement n'est observé que dans ce cas.

### 4. Les bornes de Lee

La méthode de Lee part d'un constat : le groupe avec bon compte trop de répondants. Elle en retire l'excédent, de deux façons.

Si l'on retire les meilleurs rendements, on obtient la borne basse. Si l'on retire les plus faibles, la borne haute.

L'effet est donc compris entre moins 53 et plus 219 kilos. L'intervalle contient zéro : avec cette attrition, on ne peut même plus affirmer le signe de l'effet.

### 5. Ce qu'il faut retenir

Trois leçons. D'abord, un intervalle large n'est pas un échec. C'est une information honnête sur ce que les données permettent de conclure.

Ensuite, chaque hypothèse ajoutée resserre l'intervalle. Les bornes montrent donc exactement ce que chaque hypothèse apporte.

Enfin, un écart de réponse d'une dizaine de points a suffi à rendre le signe incertain. Il vaut bien mieux prévenir l'attrition que la corriger.

## 12. Régression à changement de régime endogène (ESR)

Fichier : `videos/12_regression_changement_regime_endogene_esr.mp4`

### 1. Deux régimes, deux résultats potentiels

Bonjour. Cet épisode est consacré à la régression à changement de régime endogène, que la littérature désigne souvent par son sigle anglais : E, S, R.

Le point de départ est familier. Les ménages qui adoptent des semences améliorées diffèrent des autres par leur aptitude, que l'on n'observe pas. Elle agit à la fois sur la décision d'adopter et sur le rendement : c'est une cause commune, au sens de Reichenbach.

Le modèle de traitement endogène de l'épisode 5 corrige ce biais, mais il suppose que l'adoption ne fait que déplacer le rendement d'une constante. Or un adoptant ne valorise pas son éducation ou sa terre comme un non-adoptant.

On retrouve les deux résultats potentiels de Rubin : le rendement avec adoption, et le rendement sans. Chacun reçoit sa propre équation. Ce sont les deux régimes.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Chaque ménage arrive à un aiguillage : adopter, ou non. Selon son choix, son rendement suit l'une de deux équations.

L'aiguillage n'est pas neutre. L'aptitude inobservée oriente le choix, et pèse aussi sur le rendement dans chaque régime. Ce sont les deux corrélations du modèle.

Une fois les trois équations estimées ensemble, on peut placer chaque ménage sur l'autre voie : calculer ce qu'un adoptant aurait obtenu sans adopter, et l'inverse.

### 3. Trois équations, estimées ensemble

Une troisième équation décrit le choix du régime. Elle contient au moins une variable qui influence l'adoption sans agir directement sur le rendement : ici, le bon de subvention.

Les erreurs des trois équations suivent une loi normale, et peuvent être corrélées. C'est par ces deux corrélations que passe la cause commune.

Sur ce schéma, chaque régime a sa pente. Les traits pleins sont observés. Les pointillés sont les contrefactuels : ce que chaque groupe obtiendrait dans l'autre régime.

Les trois équations sont estimées ensemble, par maximum de vraisemblance. Ce modèle est très utilisé dans les études d'adoption en agriculture.

### 4. La commande

La commande est communautaire. Elle est ancienne : elle n'accepte pas la notation des variables catégorielles. Il faut donc fournir des indicatrices déjà construites.

L'option select contient l'équation de sélection, avec la variable exclue du rendement.

La sortie présente trois blocs de coefficients : un par régime, puis la sélection. Viennent ensuite les deux corrélations, et un test d'indépendance des équations.

Si une corrélation est significative, la sélection est bien endogène : estimer une régression séparée dans chaque groupe serait biaisé. Si aucune ne l'est, le modèle se ramène à deux régressions ordinaires.

### 5. Quatre espérances, deux effets

Le modèle permet de calculer quatre rendements attendus. Deux sont observés : celui des adoptants dans leur régime, et celui des non-adoptants dans le leur.

Deux sont contrefactuels : ce que les adoptants auraient obtenu sans adopter, et ce que les non-adoptants obtiendraient en adoptant.

L'effet sur les adoptants est la différence entre a et c. L'effet sur les non-adoptants, la différence entre d et b.

Après l'estimation, une commande fournit ces espérances pour chaque ménage. Il reste à faire les différences, puis les moyennes.

Comparer les deux effets est instructif. Si les adoptants gagnent plus que ne gagneraient les autres, ils se sont sélectionnés sur leur avantage.

### 6. Précautions

Quatre précautions. Le modèle suppose des erreurs normales dans les trois équations. C'est une hypothèse forte, qui ne se teste pas facilement.

La variable d'exclusion doit être défendue, exactement comme un instrument. Un contrôle simple : elle ne doit pas expliquer le rendement des non-adoptants.

La convergence peut être difficile. En cas d'échec, simplifiez le modèle.

Enfin, ce modèle compare deux régimes. Pour un effet qui varie continûment avec la résistance au traitement, voyez les effets marginaux du traitement, objet du prochain épisode.

## 13. Effets marginaux du traitement

Fichier : `videos/13_effets_marginaux_traitement.mp4`

### 1. Un effet qui dépend de la résistance

Bonjour. Tous les ménages ne décident pas d'adopter avec la même facilité. Certains adoptent au moindre encouragement. D'autres résistent, même fortement incités.

On classe cette résistance de zéro à un. L'effet marginal du traitement est l'effet moyen pour les ménages qui ont une résistance donnée.

Sur ce schéma, la courbe descend : ceux qui adoptent facilement gagnent le plus. C'est la sélection sur les gains.

Tous les effets usuels sont des moyennes de cette courbe. L'effet sur les traités donne plus de poids à gauche, l'effet sur les non-traités à droite, et l'effet local à un intervalle.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. On aligne les ménages selon leur résistance à adopter, de zéro à un. À gauche, ceux qui adoptent sans se faire prier. À droite, les plus réticents.

Un instrument plus généreux fait basculer des ménages de plus en plus réticents. Chaque cran supplémentaire révèle l'effet pour ceux qui viennent de basculer.

En relevant cet effet, cran après cran, on trace la courbe des effets marginaux. Sur ce schéma, elle descend : les premiers à adopter sont ceux qui y gagnent le plus.

### 3. Ce qu'il faut dans les données

Pour tracer la courbe, il faut un instrument qui fasse varier la probabilité d'adopter sur une large plage. Un instrument continu est l'idéal : par exemple, la distance au conseiller agricole.

Avec un instrument binaire seul, comme notre bon, on n'identifie qu'un point : l'effet local de l'épisode 2. La courbe entière reposerait alors sur la forme du modèle.

La commande reprend la syntaxe de l'estimation par instrument. Sans option, elle suppose des erreurs normales. Une option demande une courbe polynomiale, plus souple.

### 4. Une correction, et la lecture de la sortie

Attention à une erreur fréquente. L'option splines ne reçoit pas un degré : elle reçoit des points de rupture, compris entre zéro et un, et elle exige un polynôme de degré deux au moins.

La sortie donne les coefficients, puis les effets usuels : effet moyen, effet sur les traités, effet sur les non-traités, effet local. Elle teste aussi si la courbe est plate.

Deux graphiques accompagnent l'estimation : la courbe elle-même, avec son intervalle de confiance, et la répartition des probabilités d'adopter chez les traités et les non-traités.

### 5. Précautions

Trois précautions. La courbe n'est identifiée que sur la plage où l'on observe à la fois des adoptants et des non-adoptants. Au-delà, c'est une extrapolation.

Comparez plusieurs formes : normale, polynomiale, semi-paramétrique. Si la courbe change beaucoup, les données ne tranchent pas.

Et l'instrument doit toujours remplir ses trois conditions : pertinence, exclusion, monotonie. Aucun raffinement ne remplace un bon instrument.

## 14. Contrôle synthétique

Fichier : `videos/14_controle_synthetique.mp4`

### 1. Une seule unité traitée

Bonjour. Que faire quand le programme ne touche qu'une seule unité ? Un pays, une région, une filière ? Il n'y a pas de groupe traité, donc pas de moyenne à comparer.

L'exemple classique : en 1989, la Californie adopte une grande loi antitabac. A-t-elle réduit la consommation de cigarettes ?

Aucun autre État ne ressemble assez à la Californie. L'idée est alors de fabriquer un témoin sur mesure : une moyenne pondérée d'autres États, qui reproduit la Californie d'avant 1989.

Si ce témoin synthétique suit bien la Californie pendant vingt ans avant la loi, on peut croire qu'il indique ce qu'elle serait devenue sans la loi.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. En trait épais, l'unité traitée. En gris, les unités témoins disponibles : aucune ne lui ressemble vraiment.

On cherche des poids, positifs et de somme un, tels que la moyenne pondérée des témoins colle à l'unité traitée avant le traitement. C'est le témoin synthétique, en pointillé.

Après le traitement, le témoin synthétique prolonge la trajectoire sans le programme. L'écart entre les deux courbes est l'effet.

### 3. La base et la commande

La base est un panel d'États américains, de 1970 à 2000. Une ligne par État et par année : les ventes de cigarettes par habitant, et quelques déterminants, comme le prix.

La commande demande le résultat, puis les variables à reproduire avant le traitement, dont les ventes passées à quelques dates.

Deux options sont essentielles : l'unité traitée, ici la Californie, qui porte le numéro 3, et l'année du traitement, 1989.

### 4. Les poids et l'effet

La commande renvoie les poids. Sur 38 États disponibles, cinq seulement sont utilisés.

L'Utah pèse 34 %, le Nevada 24 %, le Montana 22 %, le Colorado 14 % et le Connecticut 6 %.

À droite, le résultat. Jusqu'en 1988, la Californie, en trait plein, et son témoin synthétique, en pointillé, sont presque confondus. L'écart moyen est inférieur à 2 paquets.

Après 1989, les deux courbes se séparent. En 2000, la Californie consomme 24 paquets de moins par habitant que son témoin.

### 5. Est-ce significatif ? Les placebos

Avec une seule unité traitée, pas d'erreur type classique. On procède autrement : on applique la même méthode à chaque État témoin, comme si c'était lui qui avait adopté la loi.

Si l'écart de la Californie est plus grand que presque tous ces écarts fictifs, il n'est pas dû au hasard.

Le graphique donne, année après année, la proportion d'États fictifs qui font aussi bien que la Californie. Elle reste entre 0 et 3 %.

### 6. Plusieurs unités traitées

Et si plusieurs unités sont traitées ? La même commande accepte une autre syntaxe. On crée une variable qui vaut un pour chaque unité traitée, à partir de sa date de traitement.

Chaque unité traitée reçoit son propre témoin synthétique. Les effets sont ensuite moyennés. Les dates peuvent même être différentes d'une unité à l'autre.

Précision importante : dans cette illustration, seule la Californie a réellement adopté une loi. Les deux autres traitements sont fictifs. L'exemple montre la mécanique, pas un effet réel.

### 7. Variante et précautions

Une variante récente combine le contrôle synthétique et la différence de différences. Elle pondère à la fois les États et les années.

Elle donne moins 15,6 paquets en moyenne après la loi. Le contrôle synthétique seul donne moins 19,6, et la différence de différences simple, moins 27,3.

Deux précautions. Il faut une longue période avant le traitement, et un bon ajustement sur cette période. Et les unités témoins ne doivent pas être touchées, même indirectement, par le programme.

## 15. Traitement continu : la fonction dose-réponse

Fichier : `videos/15_traitement_continu_dose_reponse.mp4`

### 1. Quand le traitement est une quantité

Jusqu'ici, le traitement était binaire : on le reçoit, ou non. Mais souvent, c'est une quantité. Par exemple, la dose d'engrais appliquée par hectare.

La question change. On ne cherche plus un effet, mais une courbe : le rendement moyen que l'on obtiendrait à chaque dose.

Le piège est le même qu'avant. Les ménages qui mettent beaucoup d'engrais sont aussi plus éduqués et mieux dotés en terre. Une comparaison simple attribuerait à l'engrais une partie de leur avantage.

Dans nos données simulées, nous connaissons la réponse : chaque kilo d'engrais ajoute 2,5 kilos de maïs.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. En abscisse, la dose d'engrais. En ordonnée, le rendement. Chaque point est un ménage.

Mais les ménages qui dosent fort sont aussi les mieux dotés. La pente du nuage brut est trop raide : elle mêle l'effet de l'engrais et leur avantage de départ.

Après pondération, on obtient la fonction dose-réponse : le rendement moyen que l'on aurait à chaque dose, si tous les ménages la recevaient. Sa pente est l'effet d'un kilo de plus.

### 3. Construire les poids

La solution généralise le score de propension. On modélise la dose en fonction des caractéristiques du ménage. Ici, on travaille sur le logarithme de la dose.

Puis on construit un poids pour chaque ménage. Au numérateur, la densité de sa dose dans l'ensemble de la population. Au dénominateur, la densité de sa dose compte tenu de ses caractéristiques.

Ces poids sont dits stabilisés. Ils donnent plus d'importance aux ménages dont la dose est inattendue au vu de leur profil.

Examinez toujours leur distribution. Ici, leur moyenne vaut 1 et leur maximum 9 : aucun ménage ne domine l'estimation.

### 4. Estimer et lire la courbe

On estime ensuite une relation souple entre le rendement et la dose, avec ces poids. Puis on demande le rendement prédit à quatre doses.

La première ligne correspond à 15 kilos d'engrais : le rendement prédit est de 1 690 kilos par hectare.

La dernière correspond à 60 kilos : 1 804 kilos par hectare. Le gain est de 114 kilos pour 45 kilos d'engrais en plus, soit environ 2,5 kilos de maïs par kilo d'engrais.

### 5. La courbe, et les précautions

Une dernière commande trace la courbe, avec ses intervalles de confiance.

Remarquez que les intervalles sont plus étroits au milieu, autour de 30 kilos, là où se trouvent la plupart des ménages. Aux doses extrêmes, on sait moins de choses.

Deux précautions. Ne lisez pas la courbe en dehors des doses réellement observées. Et les erreurs types affichées ignorent que les poids sont estimés.

Pour une inférence rigoureuse, placez les trois étapes dans un programme, et soumettez-le à la commande bootstrap.

## 16. Discontinuité dans la pente

Fichier : `videos/16_discontinuite_dans_la_pente.mp4`

### 1. Pas de saut, mais une cassure

Bonjour. Dans l'épisode 4, le traitement sautait au passage d'un seuil. Mais beaucoup de règles ne créent pas de saut : elles changent de pente.

Exemple : une subvention proportionnelle à la superficie, puis plafonnée au-delà d'un seuil. À gauche, la règle. Au seuil, sa pente passe de 50 à zéro.

Si la subvention agit sur le résultat, la courbe du résultat doit présenter, elle aussi, une cassure de pente au même endroit. C'est ce que montre le panneau de droite.

L'effet est le rapport des deux changements de pente.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. D'abord la règle : la subvention augmente avec la superficie, puis elle plafonne. Au seuil, pas de saut, mais un coude.

Ensuite le résultat. Si la subvention agit, sa courbe doit se casser au même endroit.

On mesure l'angle de chaque coude. L'effet est un rapport : le changement de pente du résultat, divisé par le changement de pente de la subvention.

### 3. La commande

La commande est celle de la régression sur discontinuité. Une seule option change : on demande la dérivée première au lieu du niveau, avec un polynôme local de degré deux.

Si la règle est appliquée à la lettre, le résultat est le changement de pente du résultat. On le divise ensuite par le changement de pente de la règle, qui est connu : ici, moins 50.

Si la subvention réellement reçue s'écarte de la règle, on l'indique avec l'option fuzzy. La commande calcule alors directement le rapport.

### 4. Lire la sortie

La sortie a exactement la forme de celle de l'épisode 4, que voici pour rappel. Une ligne conventionnelle pour l'estimation, une ligne robuste pour l'inférence.

La seule différence tient à l'interprétation : le coefficient n'est plus un saut de niveau, mais un changement de pente, ou un rapport de pentes dans le plan flou.

Les contrôles restent les mêmes : pas d'amas d'observations au seuil, et pas de cassure pour les caractéristiques fixées d'avance.

### 5. Précautions

Une précaution domine toutes les autres. Estimer une pente demande beaucoup plus de données qu'estimer un niveau. Avec le même échantillon, l'intervalle de confiance sera bien plus large.

Vérifiez que la relation n'est pas simplement courbe. Une courbure régulière peut être prise pour une cassure. Le graphique, là encore, est le premier juge.

Enfin, la règle doit être connue, et les individus ne doivent pas pouvoir se placer précisément d'un côté du seuil.

## 17. Changements dans les changements

Fichier : `videos/17_changements_dans_les_changements.mp4`

### 1. Aller au-delà des moyennes

Bonjour. La différence de différences compare des moyennes, et suppose des tendances parallèles en niveau. Deux limites en découlent.

D'abord, l'hypothèse dépend de l'unité de mesure. Des tendances parallèles en kilos ne le sont plus en logarithme. Ensuite, on n'apprend rien sur la distribution : qui gagne, les petits ou les grands ?

Le modèle des changements dans les changements, proposé par Athey et Imbens en 2006, compare des distributions entières.

Son hypothèse : sans traitement, le résultat dépend d'un facteur inobservé, de façon croissante, et la répartition de ce facteur dans chaque groupe reste stable dans le temps.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Voici la distribution du résultat chez les témoins, avant puis après. Entre les deux dates, elle s'est déplacée, et pas de la même façon à chaque rang.

On retient ce déplacement rang par rang. Sur ce schéma, le ménage du bas de la distribution avance un peu, celui du haut avance davantage.

On applique ensuite le même déplacement aux traités, selon leur rang. On obtient leur distribution sans programme, en pointillé. L'écart avec leur distribution observée donne l'effet, à chaque niveau de la distribution.

### 3. Reconstruire le contrefactuel

Voici la mécanique. On prend un ménage traité, avant le programme. On cherche son rang parmi les témoins de la même période.

Puis on lui attribue le résultat du témoin qui occupe le même rang, après le programme. C'est ce qu'il aurait obtenu sans traitement.

En répétant l'opération, on obtient toute la distribution contrefactuelle des traités : la courbe en pointillé.

L'effet se lit alors à chaque niveau : sur la moyenne, sur la médiane, sur le premier ou le dernier décile.

### 4. La commande

Les données sont simples : le résultat, une indicatrice de groupe traité, une indicatrice de période. Deux groupes, deux périodes.

La commande est communautaire. On choisit l'estimateur continu, puis le résultat, le groupe, la période. Une option fixe les quantiles, une autre demande des erreurs types par rééchantillonnage.

Une précision sur la liste des commandes : la différence de différences par quantile n'est pas un module séparé. Elle est fournie par cette même commande, et par une option du module diff.

La sortie donne l'effet moyen, puis l'effet à chaque quantile demandé. Avec l'option did, elle ajoute l'estimation classique, pour comparaison.

### 5. Précautions

Trois précautions. Les résultats des traités, avant le programme, doivent se situer dans la plage de ceux des témoins. Sinon, le rang n'a pas de correspondant.

Si le résultat prend peu de valeurs distinctes, l'estimateur continu ne convient plus. La commande propose une version discrète, et des bornes.

Enfin, l'effet obtenu est celui des traités. Et l'inférence par rééchantillonnage demande du temps de calcul : prévoyez-le.

## 18. Interférences et effets de débordement

Fichier : `videos/18_interferences_debordement.mp4`

### 1. Quand les voisins en profitent aussi

Bonjour. Toutes les méthodes vues jusqu'ici supposent une chose, sans le dire : le traitement d'un ménage n'a aucun effet sur les autres.

En agriculture, c'est souvent faux. Un ménage formé montre la technique à ses voisins. Une subvention change les prix du village. Les témoins du même village sont contaminés.

La conséquence est grave. Si les témoins profitent eux aussi du programme, la comparaison traités contre témoins sous-estime l'effet.

La solution se prépare avant la collecte, par un plan d'expérience à deux niveaux.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Un village, et ses ménages. Certains reçoivent le programme : ils sont en bleu.

Mais les traités parlent à leurs voisins. Le savoir circule, les prix du village changent. Les témoins du même village sont touchés à leur tour.

Il faut donc un témoin pur : un village où personne n'est traité. Comparer les trois situations sépare l'effet direct de l'effet de débordement.

### 3. Le plan à deux niveaux

Premier niveau : on tire au sort, pour chaque village, une intensité de traitement. Zéro, 25 %, ou 75 % des ménages.

Second niveau : dans chaque village, on tire au sort les ménages traités, selon cette proportion.

Voici le code qui construit ces données : 300 villages de 20 ménages.

On obtient trois types de ménages : les traités ; les témoins exposés, non traités mais voisins de traités ; et les témoins purs, dans les villages sans aucun traité.

### 4. Mesurer le débordement

La première régression compare ces trois groupes. La référence, c'est le témoin pur.

Les témoins purs produisent 1 486 kilos par hectare. Les témoins exposés, 96 kilos de plus, sans avoir rien reçu. C'est l'effet de débordement.

Les traités gagnent 269 kilos par rapport aux témoins purs. Mais si on les avait comparés à leurs voisins, on n'aurait trouvé que 173. Plus d'un tiers de l'effet aurait disparu.

### 5. L'effet dépend de la saturation

La seconde régression distingue les deux intensités.

Les deux premières lignes donnent le débordement sur les non-traités : 64 kilos quand un quart du village est traité, 191 quand ce sont les trois quarts.

Les deux suivantes donnent l'écart entre traités et non-traités d'un même village : 181, puis seulement 86. Plus le village est saturé, plus les voisins rattrapent les traités.

### 6. Vue d'ensemble et précautions

Ce graphique résume tout, par rapport aux témoins purs. En rouge, les non-traités. En bleu, les traités. Les losanges noirs sont les valeurs vraies.

À 75 % de saturation, un ménage non traité gagne 191 kilos, et un ménage traité 277.

Trois précautions. Gardez toujours des villages entièrement témoins. Groupez les erreurs types par village. Et prévoyez un grand nombre de villages : c'est lui qui fait la précision.

## 19. Médiation causale

Fichier : `videos/19_mediation_causale.mp4`

### 1. Par quel chemin l'effet passe-t-il ?

Bonjour. Nous savons mesurer un effet. Reste une question que tout bailleur finit par poser : par quel mécanisme le programme agit-il ?

Reprenons le bon de subvention. Il peut augmenter le rendement parce qu'il fait adopter les semences améliorées. C'est le chemin indirect, qui passe par un médiateur.

Il peut aussi agir par d'autres voies. C'est le chemin direct.

L'analyse de médiation décompose l'effet total en ces deux parts.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. À gauche, le bon de subvention. À droite, le rendement.

Premier chemin : le bon fait adopter les semences améliorées, et les semences augmentent le rendement. C'est l'effet indirect, qui passe par le médiateur.

Second chemin : tout ce que le bon change sans passer par les semences. C'est l'effet direct. La somme des deux donne l'effet total. Attention : le médiateur, lui, n'est pas tiré au sort.

### 3. La commande, et un résultat troublant

La commande prend trois parenthèses : le modèle du résultat, le modèle du médiateur, puis le traitement.

L'effet total vaut 112 kilos. C'est correct : le bon est tiré au sort, et la valeur vraie est de 104.

Mais regardez la décomposition. L'effet indirect vaut 189, et l'effet direct, moins 78. Or, dans nos données, tout l'effet passe par l'adoption : l'effet direct vrai est nul.

Que s'est-il passé ? Le bon est tiré au sort, mais pas l'adoption. Ce sont les ménages les plus habiles qui adoptent. Le médiateur est choisi, et la décomposition est biaisée.

### 4. L'hypothèse qui fait tout

C'est la leçon centrale de cet épisode. La médiation exige deux hypothèses. La première porte sur le traitement : il doit être comme tiré au sort.

La seconde est bien plus exigeante. À traitement et caractéristiques donnés, le médiateur doit lui aussi être comme tiré au sort.

Une expérience garantit la première, jamais la seconde. Il faut donc mesurer tout ce qui influence à la fois le médiateur et le résultat.

Voyons maintenant un cas où cette hypothèse est vérifiée.

### 5. Deux médiateurs en parallèle

Une formation agricole peut agir par deux canaux : de meilleures pratiques culturales, et un usage accru d'engrais. On ajoute simplement une parenthèse par médiateur.

L'effet direct vaut 95 kilos. Le premier effet indirect, celui de l'engrais, 30 kilos. Le second, celui des pratiques, 71 kilos.

L'effet total, 197, est bien la somme des trois. Et chaque part est proche de sa valeur vraie : 100, 32 et 75.

### 6. Vue d'ensemble

Ce graphique oppose les deux cas. À gauche, le médiateur choisi : l'estimation, en bleu, s'écarte de la valeur vraie, en vert. À droite, l'hypothèse est vérifiée : les deux coïncident.

Retenez donc ceci : l'effet total est solide dès que le traitement est bien identifié. Sa décomposition demande une hypothèse de plus, qu'il faut défendre.

Ici s'achève la deuxième période de notre chronologie. Les épisodes suivants abordent les méthodes les plus récentes, à commencer par le double apprentissage automatique.

## 20. Double apprentissage automatique

Fichier : `videos/20_double_apprentissage_automatique.mp4`

### 1. Trop de variables de contrôle possibles

Bonjour. Dans l'épisode 9, nous avons ajusté sur quatre caractéristiques. Mais pourquoi quatre ? Et pourquoi sans leurs carrés, ni leurs interactions ?

Trop peu de contrôles, et un biais subsiste. Trop de contrôles, et l'estimation devient instable. Et si l'on choisit à la main, on risque de retenir la spécification qui arrange.

L'apprentissage automatique sait sélectionner et prédire. Mais employé naïvement, il biaise l'effet estimé. Deux idées corrigent ce défaut.

La première : prédire séparément le résultat et le traitement, puis régresser un résidu sur l'autre. La seconde : estimer les prédictions sur une partie de l'échantillon, et l'effet sur l'autre.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. On coupe l'échantillon en blocs. Les algorithmes apprennent sur certains blocs, et prédisent sur le bloc restant. Puis on tourne.

Deux prédictions sont faites : celle du résultat, et celle du traitement. On ne garde que ce que les contrôles n'expliquent pas : les deux résidus.

On régresse enfin un résidu sur l'autre. La pente de cette droite est l'effet du traitement, nettoyé de l'influence des contrôles.

### 3. Les commandes natives, exécutées

On propose seize contrôles : quatre caractéristiques, leurs carrés, leurs interactions, et le sexe. La première commande laisse le lasso choisir.

Sur seize contrôles, six sont retenus. L'effet du crédit vaut 217, tout près des estimations de l'épisode 9.

La seconde commande ajoute le découpage croisé, en cinq parts. L'effet vaut 214.

### 4. Avec un instrument, et avec d'autres algorithmes

La même logique s'applique à l'estimation par instrument. L'effet de l'adoption vaut alors 436, proche des 441 obtenus avec les contrôles choisis à la main.

Pour utiliser d'autres algorithmes, comme les forêts aléatoires, un module communautaire procède en quatre étapes : déclarer le modèle, indiquer les algorithmes, découper, estimer.

Ce module s'appuie sur Python. Il faut donc que Stata soit relié à une installation de Python disposant de la bibliothèque scikit-learn.

### 5. Ce que la méthode ne fait pas

Une mise en garde essentielle. Ces méthodes choisissent mieux parmi les variables observées. Elles ne font rien contre une variable non observée.

Les contrôles proposés doivent tous être antérieurs au traitement. Un algorithme ne distingue pas une cause d'une conséquence.

Enfin, fixez la graine aléatoire, et comparez plusieurs algorithmes. Si l'effet change beaucoup de l'un à l'autre, dites-le.

## 21. Effets hétérogènes et ciblage

Fichier : `videos/21_effets_heterogenes_ciblage.mp4`

### 1. Pour qui le programme fonctionne-t-il ?

Bonjour. Jusqu'ici, nous avons cherché un effet moyen. Mais une moyenne peut cacher de grandes différences. Le crédit profite-t-il autant à tous les ménages ?

La question est très concrète. Si l'on connaît les ménages qui en profitent le plus, on peut mieux cibler un budget limité.

On cherche donc l'effet moyen conditionnel : l'effet du crédit pour les ménages qui ont un profil donné.

Stata 19 l'estime avec des outils d'apprentissage automatique : le lasso pour les modèles de base, et une forêt aléatoire pour les effets individuels.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. L'effet moyen est une seule ligne horizontale : le même gain supposé pour tous.

L'effet conditionnel, lui, varie avec le profil. Sur ce schéma, il monte : certains ménages gagnent beaucoup, d'autres presque rien.

Ajoutons le coût du crédit par ménage. La règle de ciblage s'en déduit : servir d'abord les profils dont le gain dépasse le coût.

### 3. Estimer des effets par groupe

On forme d'abord trois groupes d'éducation. Puis on demande l'effet du crédit dans chacun.

Dans les deux premiers groupes, les moins éduqués, l'effet est de 188 et 180 kilos par hectare.

Dans le troisième, les plus éduqués, il atteint 273. L'effet moyen d'ensemble, 215, masquait donc un écart d'environ 90 kilos.

### 4. Cette différence est-elle réelle ?

Prudence. En découpant un échantillon, on trouve toujours des différences. Il faut les tester.

Le test d'égalité des trois effets donne une probabilité de 0,083. L'indication est réelle, mais elle n'est pas significative au seuil de 5 %.

Sur le graphique, les intervalles de confiance se chevauchent largement. C'est le même message.

### 5. Des effets individuels à la règle de ciblage

On peut aussi projeter les effets individuels sur les caractéristiques. Chaque année d'éducation ajoute environ 20 kilos à l'effet du crédit.

Dernière étape, la plus utile pour un décideur : évaluer une règle d'attribution. Par exemple, réserver le crédit aux ménages qui ont au moins cinq années d'éducation.

Avec cette règle, le rendement moyen attendu dans la population serait de 1 744 kilos, contre 1 647 si personne ne recevait de crédit.

### 6. Ce qu'il faut retenir

Trois précautions. L'analyse de l'hétérogénéité est exploratoire. Annoncez vos groupes avant de regarder les résultats.

Testez toujours les différences. Un écart de 90 kilos entre deux groupes peut ne pas être significatif, comme ici.

Enfin, ces méthodes reposent sur la même hypothèse que la sélection sur observables. L'apprentissage automatique ne remplace pas une bonne stratégie d'identification.

## 22. Forêts causales

Fichier : `videos/22_forets_causales.mp4`

### 1. Laisser les données chercher l'hétérogénéité

Bonjour. Dans l'épisode précédent, nous avions choisi nous-mêmes les groupes à comparer. Une forêt causale cherche seule les profils pour lesquels l'effet diffère.

Un arbre découpe l'échantillon en groupes, de façon à rendre les effets aussi différents que possible d'un groupe à l'autre. Une forêt fait la moyenne de centaines d'arbres.

Pour rester honnête, chaque arbre utilise une moitié des données pour se construire, et l'autre moitié pour estimer les effets.

Une correction s'impose ici. Le module communautaire de forêt aléatoire prédit un résultat : ce n'est pas une forêt causale. Depuis Stata 19, la commande native cate en fournit une.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Un arbre pose des questions successives. Éducation élevée, ou non ? Grande exploitation, ou petite ? Chaque réponse sépare l'échantillon.

Au bout de chaque branche, une feuille : un groupe de ménages semblables, avec son propre effet estimé.

Un seul arbre est instable. La forêt en construit des centaines, sur des sous-échantillons différents, et fait la moyenne. Chaque ménage reçoit ainsi son effet individuel estimé.

### 3. La commande, exécutée

La commande estime un effet pour chaque ménage. On lui demande ici de former quatre groupes, selon l'effet prédit.

Premier graphique : la répartition des effets individuels prédits. Second graphique : ces effets en fonction de l'éducation, avec leur intervalle de confiance.

La courbe monte légèrement avec l'éducation, mais la bande de confiance est très large. Prudence.

### 4. La forêt a-t-elle trouvé quelque chose ?

Voici les effets moyens des quatre groupes. Si la forêt avait repéré une vraie hétérogénéité, ces effets seraient nettement ordonnés.

Ce n'est pas le cas : 266, 200, 182, puis 217. Aucun ordre net. Et le test d'égalité entre les groupes extrêmes donne une probabilité de 0,37.

La conclusion honnête : sur ces données, les effets individuels prédits sont surtout du bruit. L'effet moyen, 216, reste le résultat solide.

### 5. Décrire les groupes, et rester prudent

Une dernière commande compare les caractéristiques des groupes extrêmes. Ici, ils diffèrent d'une année d'éducation en moyenne.

Mais attention : décrire des groupes dont les effets ne diffèrent pas significativement, c'est risquer de raconter une histoire sur du bruit.

Retenez enfin que ces forêts demandent de grands échantillons, et qu'elles reposent sur la même hypothèse d'identification que l'épisode 9. Hors de Stata, la référence est le module grf, sous R.

## 23. Analyse de sensibilité

Fichier : `videos/23_analyse_de_sensibilite.mp4`

### 1. Et si une variable importante manquait ?

L'épisode 9 supposait que toutes les variables importantes étaient observées. Cette hypothèse ne se teste pas. Alors, que faire ?

Au lieu d'affirmer que rien ne manque, on pose une question plus utile : quelle force devrait avoir un facteur omis pour annuler notre résultat ?

Un facteur omis ne biaise l'estimation que s'il est lié à la fois au traitement et au résultat. On mesure donc ces deux liens, par des R deux partiels.

Si le facteur nécessaire est invraisemblablement puissant, le résultat est solide. Sinon, il faut rester prudent.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Notre estimation suppose qu'aucun facteur caché ne relie le traitement au résultat.

Imaginons-en un. Plus ses deux liens sont forts, avec le traitement et avec le résultat, plus il ronge l'effet estimé.

On cherche le point de rupture : la force qu'il lui faudrait pour ramener l'effet à zéro. On la compare ensuite à celle d'une variable connue, comme l'éducation.

### 3. La valeur de robustesse

La commande demande le modèle, la variable de traitement, et une variable de référence pour la comparaison. Nous prenons l'éducation.

Le coefficient du crédit vaut 217. La colonne RV q donne la valeur de robustesse : 0,165.

Lecture : un facteur omis devrait expliquer 16,5 % de la variance résiduelle du rendement, et autant de celle du crédit, pour ramener l'effet à zéro.

La dernière colonne indique ce qu'il faudrait pour rendre l'effet non significatif : 13,9 %.

### 4. Comparer à une variable connue

16,5 %, est-ce beaucoup ? Pour en juger, on compare à l'éducation, qui est un déterminant majeur du rendement.

L'éducation n'explique que 4,5 % de la variance du rendement, et 0,8 % de celle du crédit. C'est le losange le plus bas du graphique.

Un facteur omis aussi puissant que l'éducation laisserait l'effet à 194. Trois fois plus puissant, à 147. On reste loin de la courbe rouge, qui marque un effet nul.

### 5. Deux vérifications complémentaires

Autre mesure, celle d'Oster. Elle compare le coefficient sans variables de contrôle, 267, au coefficient avec contrôles, 217.

Le delta vaut 4,75. La sélection sur les variables non observées devrait être presque cinq fois plus forte que la sélection sur les variables observées pour annuler l'effet.

Dernière vérification : un test de falsification. On estime l'effet du crédit sur l'âge du chef de ménage, que le crédit ne peut pas avoir modifié.

On trouve 0,25 année, non significatif. Si l'on avait trouvé un effet, cela aurait signalé un problème de comparabilité.

### 6. Ce qu'il faut retenir

Retenons trois choses. Une analyse de sensibilité ne prouve pas l'absence de biais. Elle dit ce qu'il faudrait pour renverser la conclusion.

La variable de référence doit être un déterminant reconnu, et choisie avant de voir les résultats.

Enfin, présentez toujours cette analyse à côté de l'estimation. Un effet accompagné de sa valeur de robustesse est bien plus convaincant qu'un effet seul.

## 24. Diagnostics et extensions de la différence de différences

Fichier : `videos/24_did_diagnostics_extensions.mp4`

### 1. Le piège des doubles effets fixes

Bonjour. L'épisode 7 s'est terminé sur un avertissement : quand les entrées sont échelonnées, la régression classique devient trompeuse. Voyons-le de près. Sur notre panel à entrées échelonnées, estimons la régression classique à doubles effets fixes.

Elle donne 55. Or l'effet moyen vrai est de 70. D'où vient cet écart ?

Cette régression est une moyenne de nombreuses comparaisons deux à deux. Certaines sont saines. D'autres utilisent comme témoins des unités déjà traitées, dont l'effet continue de grandir.

Une commande décompose l'estimation, comparaison par comparaison.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Trois groupes : une cohorte entrée tôt, une cohorte entrée tard, et des unités jamais traitées.

Deux comparaisons sont saines. Chaque cohorte contre les jamais traités. Et la cohorte précoce contre la cohorte tardive, tant que celle-ci n'est pas encore traitée.

La troisième est le piège. Après l'entrée de la cohorte tardive, c'est la cohorte précoce qui sert de témoin, alors que son effet continue de grandir. Cette croissance est retranchée à tort, et l'estimation est tirée vers le bas.

### 3. La décomposition de Goodman-Bacon

Le tableau donne, pour chaque type de comparaison, son estimation et son poids.

Les comparaisons aux unités jamais traitées sont saines. Elles pèsent 75 % et donnent 62.

Regardez la dernière ligne : les unités traitées tard, comparées aux unités traitées tôt. Elles pèsent 11 % et donnent seulement 14. Ce sont elles qui tirent l'estimation vers le bas.

Sur le graphique, ce sont les triangles gris, en bas à gauche. Si ces comparaisons pèsent lourd, changez d'estimateur.

### 4. Peu de grappes : attention à l'inférence

Deuxième difficulté, très fréquente : le programme touche peu de zones. Dans cet exemple du manuel, six comtés seulement, dont deux traités.

Avec si peu de grappes, les erreurs types groupées habituelles ne sont plus fiables. Stata propose trois remèdes. Le premier : le bootstrap sauvage.

L'effet vaut moins 0,94, avec une probabilité de 0,02.

Les deux autres agrègent les données par comté et par période. Les trois méthodes s'accordent sur l'effet, mais pas sur la précision. Présentez-en au moins deux.

### 5. Quand le résultat est binaire

Troisième situation : le résultat est une variable oui ou non, par exemple adopter une technologie. Le modèle linéaire suppose des tendances parallèles sur les probabilités.

Mais une probabilité est bornée entre zéro et un. Si un groupe part de plus haut, sa progression ralentit mécaniquement. Le modèle linéaire prend ce ralentissement pour un effet négatif.

La version logistique suppose des tendances parallèles sur l'indice, et non sur la probabilité. Elle retrouve l'effet vrai, autour de plus 0,05.

### 6. Quand le traitement s'allume et s'éteint

Dernière situation : le traitement n'est pas définitif. Une subvention peut être accordée, puis retirée. Et son effet peut persister une année de plus.

Une commande de Stata 19 traite ce cas. Elle compare les unités qui changent de statut à celles qui gardent leur statut initial.

L'effet total par unité de traitement vaut 43,8, tout près de la valeur vraie, 45. La régression statique donnait 36,6 : elle ignore l'effet retardé.

Pour résumer cet épisode : quatre difficultés, quatre outils. La décomposition, l'inférence à peu de grappes, le modèle logistique, et le traitement réversible.

## 25. Différence de différences échelonnée : Callaway et Sant'Anna

Fichier : `videos/25_did_callaway_santanna.mp4`

### 1. Une brique élémentaire : l'effet par cohorte et par date

Bonjour. Quand les unités entrent dans un programme à des dates différentes, la régression classique mélange de bonnes et de mauvaises comparaisons. Nous l'avons vu dans l'épisode 24.

Callaway et Sant'Anna proposent de tout décomposer. Pour chaque cohorte, c'est-à-dire chaque année d'entrée, et pour chaque date, on calcule une différence de différences simple.

La référence est toujours la dernière année avant l'entrée de la cohorte. Et les témoins sont des unités jamais traitées, ou pas encore traitées.

Aucune unité déjà traitée ne sert de témoin. Ensuite seulement, on agrège ces briques, selon la question posée.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Un tableau : une ligne par cohorte, une colonne par année. Les cases bleues sont les années traitées.

Prenons une cohorte, et une date. On compare son évolution, depuis sa dernière année sans traitement, à celle des unités encore non traitées à cette date. C'est une brique.

On répète pour chaque cohorte et chaque date. Puis on assemble les briques : par durée d'exposition, par cohorte, ou en un seul effet moyen.

### 3. La base et la commande

Nous utilisons un jeu de données d'exemple, fictif, fourni avec Stata : 141 races de chiens suivies dix ans, et l'effet de la sortie d'un film sur les enregistrements de chiots.

La commande communautaire demande une variable qui donne, pour chaque unité, son année d'entrée, et zéro pour les unités jamais traitées.

Stata propose aussi une commande native, depuis la version 18, qui n'a pas besoin de cette variable : elle la déduit de l'indicatrice de traitement.

### 4. Lire les briques, puis l'étude d'événement

Voici un extrait de la sortie, pour la cohorte entrée en 2034. Chaque ligne compare deux années.

L'année de l'entrée, l'effet est de 701. Un an plus tard, 1 099. Puis 1 368. L'effet grandit.

Une commande regroupe ensuite toutes les cohortes selon le temps écoulé depuis l'entrée.

Avant l'entrée, la moyenne des écarts est proche de zéro : moins 29, non significatif. Après, l'effet moyen est de 2 309, et il passe de 1 434 la première année à 3 111 la septième.

### 5. Commande native, et précautions

La commande native donne exactement les mêmes estimations : 1 434 la première année, 3 111 la septième. Les deux outils se valident mutuellement.

Première précaution : un effet moyen dépend de la façon d'agréger. La même commande donne 2 093 en pondérant par cohorte et par date, contre 2 309 en moyenne simple des durées.

Seconde précaution : avant l'entrée, chaque coefficient compare une année à la précédente. Il ne se lit donc pas comme dans une étude d'événement classique.

## 26. Différence de différences échelonnée : Sun et Abraham

Fichier : `videos/26_did_sun_abraham.mp4`

### 1. Le défaut de l'étude d'événement classique

Bonjour. L'étude d'événement classique est une régression à effets fixes, avec une indicatrice pour chaque période avant et après l'entrée dans le programme.

Sun et Abraham ont montré son défaut. Quand les effets diffèrent d'une cohorte à l'autre, le coefficient d'une période est contaminé par les effets d'autres périodes.

Cette simulation l'illustre. Trois cohortes aux effets très différents. Les carrés rouges sont l'estimation classique. Regardez à gauche : elle affiche un écart de plus de 40, quatre périodes avant le traitement, alors que l'effet vrai est nul.

Un lecteur conclurait, à tort, que les tendances n'étaient pas parallèles. Les ronds bleus, eux, suivent la courbe vraie.

### 2. L'idée en image (scène dessinée et animée)

Voyons la correction sur un dessin. On réaligne les cohortes sur leur date d'entrée : zéro, c'est l'année du traitement.

Chaque cohorte a sa propre courbe d'effets. Sur ce schéma, la première réagit fortement, la deuxième modérément, la troisième à peine.

L'estimateur de Sun et Abraham estime ces courbes séparément, puis en fait la moyenne, pondérée par la taille des cohortes. Aucune période ne déborde plus sur une autre.

### 3. La correction en trois étapes

La correction tient en trois étapes. D'abord, estimer un effet pour chaque cohorte et chaque période relative, en interagissant les deux.

Ensuite, calculer la part de chaque cohorte parmi les unités observées à cette période relative.

Enfin, faire la moyenne des effets, pondérée par ces parts. Les poids sont alors connus, positifs, et interprétables.

Les témoins sont les unités jamais traitées ou, à défaut, la dernière cohorte traitée, à condition d'écarter les années où elle l'est.

### 4. Préparer les variables et lancer la commande

Il faut construire soi-même les indicatrices de période relative. On omet la période qui précède l'entrée : c'est la référence. Et l'on regroupe les périodes lointaines dans une seule indicatrice.

Il faut aussi une variable de cohorte, manquante pour les jamais traités, et une indicatrice qui désigne le groupe témoin.

La commande ressemble alors à une régression à effets fixes : le résultat, les indicatrices, les effets fixes à absorber, et les deux variables de cohorte.

### 5. Lecture et précautions

La sortie se lit comme une étude d'événement. Les coefficients d'avant l'entrée testent les tendances. Ceux d'après donnent l'effet, période par période.

Première précaution : les périodes relatives que vous n'incluez pas sont supposées sans effet. Regroupez les périodes lointaines dans une indicatrice, plutôt que de les oublier.

Seconde précaution : sans unité jamais traitée, les dernières années ne sont plus identifiées.

Enfin, Stata propose en natif une approche voisine, celle de Wooldridge, que nous avons exécutée dans l'article.

## 27. Traitements réversibles : de Chaisemartin et D'Haultfœuille

Fichier : `videos/27_did_chaisemartin_dhaultfoeuille.mp4`

### 1. Quand le traitement va et vient

Bonjour. Les épisodes précédents supposaient un traitement définitif : une fois entré dans le programme, on y reste. La réalité est souvent différente.

Une subvention est accordée, puis retirée. Un prix garanti change de niveau. Un crédit est renouvelé, ou non. Le traitement s'allume, s'éteint, ou varie en intensité.

Les travaux de de Chaisemartin et D'Haultfœuille traitent ce cas. L'idée : comparer les unités dont le traitement change à celles qui avaient le même traitement au départ, et qui le conservent.

On mesure alors l'effet d'avoir quitté son traitement de départ depuis une, deux, trois périodes. Les effets retardés sont pris en compte.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Chaque ligne est une unité, chaque colonne une période. Une case pleine : la subvention est active. Elle s'allume, et parfois s'éteint.

À une date donnée, on repère les unités dont le traitement change.

On les compare aux unités qui avaient le même traitement au départ, et qui le conservent. Puis on suit l'écart, une, deux, trois périodes plus tard.

### 3. Les données et les deux commandes

Nos données : 600 unités suivies huit périodes. La subvention commence à des dates variées et, pour la moitié des unités, s'arrête après deux périodes. Son effet dure une période de plus.

La commande communautaire attend quatre variables, dans cet ordre : le résultat, l'unité, la période, le traitement.

StataNow propose désormais une commande native pour le même estimateur. C'est elle que nous avons exécutée.

### 4. Lire la sortie

Voici les effets par durée d'exposition. Ils sont normalisés : rapportés à une unité de traitement.

Après une période, l'effet vaut 31. Il décroît ensuite, à mesure que certaines subventions s'arrêtent : 23, puis 13, puis 8.

L'effet total par unité de traitement, effets retardés compris, vaut 43,8. La valeur vraie est de 45.

La régression classique à effets fixes donnait 36,6. Elle ignore l'effet retardé, et sous-estime donc l'effet total.

### 5. Vérifications et précautions

Le graphique résume les effets par durée. La commande teste aussi les tendances avant le changement : ici, la probabilité vaut 0,17, on ne rejette pas le parallélisme.

Première précaution : il faut, à chaque période, des unités qui conservent leur traitement de départ. Sans elles, aucune comparaison n'est possible.

Seconde précaution : quand les trajectoires sont très variées, l'effet moyen mélange des situations différentes. Une commande décrit ces trajectoires : consultez-la avant d'interpréter.

## 28. Différence de différences par imputation : Borusyak, Jaravel et Spiess

Fichier : `videos/28_did_imputation_borusyak_jaravel_spiess.mp4`

### 1. L'idée la plus simple de toutes

Bonjour. Parmi les estimateurs récents, celui de Borusyak, Jaravel et Spiess est sans doute le plus facile à expliquer. Il tient en trois étapes.

Première étape. On estime un modèle du résultat sans traitement, avec des effets fixes d'unité et de période, en n'utilisant que les observations non traitées.

Deuxième étape. Avec ce modèle, on prédit, pour chaque observation traitée, le résultat qu'elle aurait eu sans traitement. C'est l'imputation.

Troisième étape. L'effet de chaque observation est la différence entre le résultat observé et le résultat imputé. Il ne reste qu'à faire les moyennes voulues.

### 2. L'idée en image (scène dessinée et animée)

Reprenons ces trois étapes en image. Le tableau du panel : les unités en lignes, les années en colonnes. En gris, les observations non traitées. En bleu, les observations traitées.

On apprend le modèle sur les seules cases grises : un niveau propre à chaque unité, un niveau propre à chaque année.

Puis on remplit chaque case bleue avec le résultat qu'elle aurait eu sans traitement. L'effet est la différence entre l'observé et l'imputé, case par case.

### 3. La commande

Il faut une variable qui donne l'année d'entrée de chaque unité, et qui reste manquante pour les unités jamais traitées.

La commande attend, dans l'ordre : le résultat, l'unité, la période, et cette année d'entrée. On précise les horizons voulus, et le nombre de coefficients d'avant l'entrée.

Un module complémentaire trace l'étude d'événement à partir des résultats.

### 4. Lire les résultats

La sortie liste un coefficient par horizon : l'effet l'année de l'entrée, un an après, et ainsi de suite. Puis les coefficients d'avant l'entrée.

Dans cette simulation, les triangles verts sont l'estimation par imputation. Ils suivent la courbe vraie, là où l'estimation classique, en rouge, s'en écarte.

Un point technique utile : les coefficients d'avant l'entrée sont estimés à part, sur les seules observations non traitées. Le test des tendances n'est donc pas pollué par les effets du traitement.

### 5. Précautions

Trois précautions. Pour imputer, il faut des observations non traitées à la même période. Quand toutes les unités sont traitées, l'effet n'est plus identifié.

L'option autosample écarte automatiquement les observations concernées. Vérifiez combien sont exclues.

Enfin, plus l'horizon est lointain, plus l'imputation repose sur le modèle. Les effets à long terme sont les moins sûrs.

## 29. Différence de différences synthétique

Fichier : `videos/29_did_synthetique.mp4`

### 1. Le meilleur de deux méthodes

Bonjour. Deux méthodes s'opposent quand peu d'unités sont traitées. La différence de différences donne le même poids à tous les témoins, et à toutes les années.

Le contrôle synthétique choisit des poids pour les témoins, mais il exige que le témoin reproduise le niveau même de l'unité traitée.

La différence de différences synthétique combine les deux. Elle pondère les témoins pour que leur tendance soit parallèle à celle de l'unité traitée, sans exiger le même niveau.

Et elle pondère aussi les années, pour donner plus d'importance à celles qui ressemblent à la période traitée.

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Le tableau du panel : les témoins en haut, l'unité traitée en bas ; les années d'avant à gauche, les années d'après à droite.

Premiers poids, sur les lignes. On privilégie les témoins dont la tendance ressemble à celle de l'unité traitée.

Seconds poids, sur les colonnes. On privilégie les années d'avant qui ressemblent à la période traitée. On calcule alors une différence de différences pondérée.

### 3. La commande, exécutée

On reprend la loi antitabac de Californie. Il faut un panel complet, sans valeur manquante, et une indicatrice qui vaut un pour l'unité traitée, à partir de la date du traitement.

La commande attend le résultat, l'unité, la période et le traitement. Avec une seule unité traitée, l'inférence se fait par placebos.

Le graphique montre les deux trajectoires. En bas, la zone grise indique les années qui reçoivent du poids : ce sont les dernières avant la loi.

### 4. Lire et comparer

La même commande estime aussi les deux méthodes d'origine. Les trois résultats, exécutés, sont réunis ici.

La différence de différences synthétique donne moins 15,6 paquets par habitant. Le contrôle synthétique, moins 19,6. La différence de différences simple, moins 27,3.

L'écart entre les trois vient des tendances : avant la loi, les ventes baissaient déjà plus vite en Californie. La méthode simple attribue cette baisse à la loi.

Regardez aussi l'incertitude. L'erreur type est de 10, et l'intervalle va de moins 36 à plus 5. Avec une seule unité traitée, la prudence s'impose.

### 5. Précautions

Trois précautions. Avec une seule unité traitée, seule l'inférence par placebos est possible. Elle suppose que les témoins ont la même variabilité que l'unité traitée.

Avec plusieurs unités traitées, préférez le rééchantillonnage, ou le jackknife. La commande accepte aussi des entrées échelonnées.

Enfin, le panel doit être complet. Une seule valeur manquante suffit à arrêter la commande.

## 30. Contrôle synthétique augmenté

Fichier : `videos/30_controle_synthetique_augmente.mp4`

### 1. Quand le témoin synthétique ne colle pas

Bonjour. Le contrôle synthétique de l'épisode 14 repose sur une condition : le témoin doit bien reproduire l'unité traitée avant le traitement.

Or les poids sont positifs, et leur somme vaut un. Si l'unité traitée est plus extrême que tous les témoins, aucune combinaison ne peut la reproduire.

Cette simulation le montre. Le témoin classique, en rouge, décroche avant même le traitement. Après, il sous-estime ce que l'unité serait devenue, en pointillé vert.

La version augmentée, en bleu, reste proche de cette trajectoire. Voyons comment.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. L'unité traitée, en trait épais, est au-dessus de tous les témoins. Le témoin synthétique classique, en pointillé rouge, reste sous elle avant même le traitement.

Cet écart d'avant est un biais visible. Un modèle du résultat l'estime, à partir des trajectoires passées.

La version augmentée remonte le témoin de ce biais estimé. Le prix à payer : des poids qui peuvent devenir négatifs, donc une part d'extrapolation.

### 3. Le principe de la correction

L'idée, due à Ben-Michael, Feller et Rothstein : estimer le biais du témoin classique à l'aide d'un modèle de prédiction, puis le retrancher.

Le premier terme est le contrôle synthétique habituel. Le second corrige l'écart qui subsiste entre l'unité traitée et son témoin, sur les variables d'avant le traitement.

Le modèle de prédiction est en général une régression pénalisée. La correction revient à autoriser des poids légèrement négatifs, donc une extrapolation, mais de façon contrôlée.

### 4. Les outils

La référence est un module du logiciel R. On peut l'appeler depuis Stata, à condition d'avoir installé R et le module de liaison.

Sous Stata, un module communautaire reprend la commande de l'épisode 14 et lui ajoute une option de correction du biais.

Ce module a besoin de trois autres : la commande de contrôle synthétique, et deux utilitaires. L'installation avec l'option all les signale.

### 5. Lecture et précautions

Le résultat se lit en comparant deux courbes d'écart : la classique, et la corrigée. Si elles se superposent, le contrôle synthétique simple suffisait.

Pour la Californie, l'ajustement classique était déjà bon : l'écart moyen avant la loi est inférieur à deux paquets. On s'attend donc à une correction faible. La validation le dira.

Deux précautions. La correction extrapole : plus elle est forte, plus le résultat dépend du modèle. Et elle ne remplace pas une longue période d'observation avant le traitement.

## 31. Complétion de matrices

Fichier : `videos/31_completion_de_matrices.mp4`

### 1. Un panel vu comme un tableau à trous

Bonjour. Voici une autre façon de regarder un panel. On range les résultats dans un tableau : une ligne par unité, une colonne par période.

On s'intéresse au résultat sans traitement. Pour les cases traitées, il est inconnu : ce sont les points d'interrogation.

Estimer l'effet du programme revient alors à remplir ces cases. C'est un problème de valeurs manquantes.

Cette idée, proposée par Athey et ses coauteurs, vient des systèmes de recommandation : prédire la note qu'un spectateur donnerait à un film qu'il n'a pas vu.

### 2. L'idée en image (scène dessinée et animée)

Reprenons l'idée en image. Le tableau des résultats sans traitement. Les cases marquées d'un point sont connues. Les points d'interrogation sont les observations traitées : leur résultat sans traitement est inconnu.

On suppose que le tableau obéit à quelques facteurs seulement : des tendances communes, que chaque unité suit avec sa propre intensité.

Ces facteurs, appris sur les cases connues, permettent de remplir les cases manquantes. L'effet est la différence entre le résultat observé et la valeur ainsi complétée.

### 3. L'hypothèse : peu de facteurs cachés

Pour remplir le tableau, on suppose qu'il a une structure simple : quelques facteurs communs dans le temps, auxquels chaque unité réagit plus ou moins.

Les effets fixes habituels en sont un cas particulier. Le contrôle synthétique aussi. La méthode les généralise tous les deux.

Le nombre de facteurs n'est pas fixé à l'avance. Une pénalité limite la complexité du tableau, et son intensité est choisie par validation croisée.

### 4. La commande

Le module s'installe depuis le dépôt de ses auteurs, et non depuis l'archive habituelle. Il s'appuie sur un autre module, qu'il faut installer d'abord.

On indique le résultat, le traitement, l'unité, la période, et la méthode. En donnant plusieurs valeurs de la pénalité, on laisse la commande choisir la meilleure.

La sortie donne l'effet moyen sur les traités, et un graphique des effets selon le temps écoulé depuis le traitement, avec le nombre d'unités traitées à chaque période.

### 5. Tests et précautions

La commande propose deux tests. Un test placebo : on fait comme si le traitement commençait quelques périodes plus tôt, et on vérifie qu'aucun effet n'apparaît.

Et un test d'équivalence, qui vérifie que les écarts d'avant le traitement restent dans une marge étroite autour de zéro.

Trois précautions. Il faut assez de périodes avant le traitement. Le calcul peut être long. Et le résultat est moins transparent qu'un contrôle synthétique : on ne voit pas de quels témoins il est fait.

## 32. Sensibilité aux tendances parallèles

Fichier : `videos/32_sensibilite_tendances_paralleles.mp4`

### 1. Un test rassurant ne prouve rien

Bonjour, et bienvenue dans ce dernier épisode. Toute la famille des différences de différences repose sur les tendances parallèles. Et l'on se rassure, en général, par un test sur la période d'avant.

Ce test a deux faiblesses. Il manque souvent de puissance : ne pas rejeter ne prouve pas que les tendances sont parallèles.

Et ne publier que les études qui passent le test introduit lui-même un biais.

Rambachan et Roth proposent de changer de question. Non plus : les tendances sont-elles parallèles ? Mais : de combien peuvent-elles s'écarter avant que ma conclusion ne tombe ?

### 2. L'idée en image (scène dessinée et animée)

Voyons-le sur un dessin. Une étude d'événement : avant le traitement, des coefficients proches de zéro ; après, un effet positif.

Mais une légère dérive a pu exister avant, sans être détectée. Si elle se prolonge après, une partie de l'effet apparent lui revient.

On autorise donc un écart, borné par un paramètre. Plus ce paramètre est grand, plus l'intervalle robuste s'élargit. La valeur de rupture est celle à partir de laquelle il contient zéro.

### 3. Deux façons de borner l'écart

Il faut dire ce qu'est un écart plausible. Première façon, la plus intuitive : l'écart après le traitement ne dépasse pas un certain multiple du plus grand écart observé avant.

Avec un multiple égal à un, on suppose que la période traitée ne se comporte pas plus mal que la pire des périodes précédentes.

Seconde façon : on suppose que la différence de tendance évolue régulièrement, et que sa pente ne change que peu d'une période à l'autre.

Pour chaque valeur de la borne, la méthode calcule un intervalle de confiance qui reste valide malgré l'écart.

### 4. La commande

La commande s'emploie après une étude d'événement. Reprenons celle de l'épisode 25. On enregistre d'abord ses résultats.

Point délicat : on désigne les coefficients par leur position, et non par leur année. Dans notre sortie, les deux premières lignes sont des moyennes. Les cinq coefficients d'avant occupent donc les positions 3 à 7, et ceux d'après, les positions 8 à 14.

On indique ces positions, puis les valeurs du multiple à examiner.

### 5. Lecture, précautions, et fin de la série

La sortie donne, pour chaque valeur du multiple, les bornes de l'intervalle robuste. On cherche la valeur de rupture : le plus grand multiple pour lequel l'intervalle exclut encore zéro.

Une valeur de rupture de 2 se lit ainsi : la conclusion tient tant que l'écart après le traitement ne dépasse pas le double du pire écart d'avant. Au lecteur de juger si c'est plausible.

Deux précautions. Par défaut, l'analyse porte sur le premier effet après le traitement : une option permet de viser une moyenne. Et la méthode ne corrige rien : elle mesure la solidité du résultat.

Cette série s'achève ici. Trente-deux épisodes, du tirage au sort aux méthodes les plus récentes, et une même discipline : dire l'hypothèse, montrer le code, lire le résultat, et en mesurer la fragilité. Merci de l'avoir suivie.
