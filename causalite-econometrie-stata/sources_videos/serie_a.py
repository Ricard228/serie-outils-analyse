# -*- coding: utf-8 -*-
"""Serie 'une methode, un episode' : episodes 1 a 7."""
from wb import *
from snips import grab, hl, raw
def t(x, c='k', s=44, **k): return T(x, s, c, **k)
base = ["     | id   village   educ   superf   bon   adopt   credit      rdt |",
        "  1. |  1         1      5     1.45     1       1        1   1629.9 |",
        "  2. |  2         2      4     5.02     0       1        1   2109.9 |",
        "  3. |  3         3      5     1.31     1       1        0   1715.0 |",
        "  4. |  4         4      2     1.56     0       1        0   2219.5 |"]
EPS = {}

# ============================================================ 1
reg = grab(332, ['Coefficient', '1.bon |', '_cons |'])
dt = grab(310, ['            0  ', 'age ', 'educ ', 'superf '], sep_after=0)
lin = grab(355, ['Coefficient', '       1.bon |'])
EPS[1] = ("Expérimentation randomisée", "experimentation", [
S("Le problème de toute évaluation", [
  B("Bonjour et bienvenue dans cette série. Chaque épisode présente une méthode d'évaluation d'impact, de l'idée jusqu'à la lecture des résultats sous Stata. Nous commençons par la plus simple : l'expérimentation randomisée.",
    t("Un programme a-t-il un effet ?  Et de combien ?", 'k', 50)),
  B("Prenons un ménage agricole. Avec le programme, il obtient un certain rendement. Sans le programme, il en aurait obtenu un autre. L'effet, c'est la différence entre les deux.",
    M(r"\tau_i \;=\; Y_i(1) \;-\; Y_i(0)", 64, 'b')),
  B("Le problème, c'est qu'on n'observe jamais les deux à la fois. Il faut donc un groupe de comparaison.",
    t("On n'observe qu'un seul des deux rendements !", 'r', 52, center=True)),
  B("Le tirage au sort règle ce problème. Si le hasard décide qui reçoit le programme, les deux groupes se ressemblent en moyenne, sur tout : ce qu'on observe, et ce qu'on n'observe pas.",
    t("Tirage au sort  →  deux groupes comparables en moyenne", 'g', 50), t("y compris sur les caractéristiques inobservées", 'g', 44, indent=310)),
]),
S("La base, et le contrôle de l'équilibre", [
  B("Notre base contient 4 000 ménages, une ligne par ménage. Le résultat est le rendement, rdt. Le traitement est le bon de subvention, tiré au sort.",
    O(base, 32, tag='b'), hl('b', base, 0, 'rdt'), hl('b', base, 0, 'bon', 'b')),
  B("Premier réflexe : vérifier que le tirage a bien équilibré les deux groupes. Cette commande compare les moyennes des caractéristiques, avec un test pour chacune.",
    C(["dtable age educ superf i.femme dist, by(bon, tests)"], 32), O(dt, 30, tag='d')),
  B("L'âge et la superficie sont équilibrés. L'éducation diffère un peu : 3,86 années contre 4, avec une probabilité critique de 0,026.",
    hl('d', dt, 3, '0.026')),
  B("Faut-il s'inquiéter ? Non. Avec cinq tests, il est fréquent qu'un écart apparaisse par hasard. Mais nous en tiendrons compte par un ajustement.",
    t("Un test significatif sur cinq : simple hasard, à corriger par ajustement", 'b', 42)),
]),
S("Estimer l'effet", [
  B("L'estimation tient en une commande. On régresse le rendement sur le bon, avec une variance robuste.",
    C(["regress rdt i.bon, vce(robust)"], 36), O(reg, 34, tag='r')),
  B("Regardez la ligne du bon. Le coefficient vaut 119. Les ménages qui ont reçu le bon produisent en moyenne 119 kilos de plus par hectare.",
    hl('r', reg, 2, '119.3006')),
  B("L'intervalle de confiance va de 81 à 157. Il exclut zéro, et il contient la valeur vraie, qui est de 104.",
    hl('r', reg, 2, '81.29356    157.3077', 'b'), t("Effet du bon : +119 kg/ha   (valeur vraie : 104)", 'r', 48)),
  B("La constante, 1 678, est le rendement moyen sans bon. L'effet représente donc environ 7 % de ce rendement.",
    hl('r', reg, 3, '1677.903', 'g'), t("soit environ 7 % du rendement sans bon (1 678)", 'g', 46)),
]),
S("Gagner en précision avec les covariables", [
  B("On peut faire mieux en utilisant les caractéristiques des ménages. La méthode de Lin consiste à centrer chaque covariable, puis à l'interagir avec le traitement.",
    C(["foreach v of varlist educ lsup dist femme {", "    summarize `v', meanonly", "    gen c_`v' = `v' - r(mean)", "}",
       "regress rdt i.bon##c.(c_educ c_lsup c_dist c_femme), vce(robust)"], 30)),
  B("Le coefficient du bon devient 112, plus proche de la valeur vraie, et son erreur type diminue : 18,6 au lieu de 19,4.",
    O(lin, 32, tag='l'), hl('l', lin, 2, lin[2].split('|')[1].split()[0]), hl('l', lin, 2, lin[2].split('|')[1].split()[1], 'b')),
  B("L'ajustement corrige le petit déséquilibre de l'éducation, et il réduit la variance. Dans une expérience, il ne peut pas introduire de biais.",
    t("Ajustement : corrige le déséquilibre et réduit la variance", 'g', 44)),
]),
S("Permutation, puissance, et pièges", [
  B("Pour vérifier le résultat sans aucune hypothèse, on redistribue le bon au hasard 2 000 fois. Aucun tirage n'atteint l'écart observé.",
    I('st_permutation.png', 400, col='L'), C(["permute bon diff = _b[1.bon], ///", "    reps(2000) seed(123): ///", "    regress rdt i.bon"], 28, col='R'),
    t("0 tirage sur 2 000 atteint 119", 'r', 40, col='R')),
  B("Avant l'enquête, calculez la taille de l'échantillon. Pour détecter 60 kilos, il faut 884 ménages par groupe. Si le tirage se fait par village, il en faut presque le double : 1 740.",
    I('cas_puissance.png', 330, col='L'), C(["power twomeans 1500 1560, ///", "    sd(450) power(0.8)"], 28, col='R'),
    t("Individuel : 884   ·   par village : 1 740", 'b', 38, col='R')),
  B("Deux pièges pour finir. Cet effet est celui de l'offre du bon, pas celui des semences. Et si le tirage est fait par village, il faut grouper les erreurs types par village.",
    t("Piège 1 : effet de l'offre, pas de l'usage", 'r', 38, col='R'), t("Piège 2 : tirage par village → vce(cluster village)", 'r', 38, col='R')),
], split=0.5),
])

# ============================================================ 2
aipw = grab(558, ['Coefficient', '(1 vs 0)', '   0  |'])
aipw[2] = aipw[2].replace('(1 vs 0) ', 'ATE crédit'); aipw[3] = aipw[3].replace('       0  ', 'Sans crédit')
teb = raw(661, 666, 66)
EPS[2] = ("Sélection sur observables", "selection_observables", [
S("Quand le traitement n'est pas tiré au sort", [
  B("Dans cet épisode, le traitement est l'accès au crédit. Rien n'est tiré au sort : les ménages plus éduqués, mieux dotés en terre et plus proches du marché obtiennent plus souvent un crédit.",
    t("Le crédit va plus souvent aux ménages éduqués, dotés en terre, proches du marché", 'k', 44)),
  B("Or ces mêmes caractéristiques augmentent aussi le rendement. La comparaison simple mélange donc l'effet du crédit et l'avantage de départ des bénéficiaires.",
    C(["regress rdt i.credit, vce(robust)"], 34), t("Comparaison naïve : +267        Effet vrai : +199", 'r', 50, center=True)),
  B("La méthode repose sur deux hypothèses. La première : une fois les caractéristiques observées prises en compte, le crédit est comme tiré au sort.",
    t("Hypothèse 1 : à caractéristiques égales, le crédit est comme tiré au sort", 'b', 42)),
  B("La seconde s'appelle le recouvrement : pour chaque profil de ménage, on doit trouver des bénéficiaires et des non-bénéficiaires.",
    t("Hypothèse 2 : chaque profil compte des traités et des non-traités", 'b', 42)),
]),
S("Trois façons d'ajuster", [
  B("Stata propose trois estimateurs, dans la même famille de commandes. Le premier modélise le rendement : on prédit, pour chaque ménage, son rendement avec et sans crédit.",
    C(["teffects ra   (rdt educ lsup dist i.femme) (credit)"], 30), t("ra : on modélise le rendement", 'k', 40)),
  B("Le deuxième modélise l'accès au crédit. Chaque ménage est pondéré par l'inverse de sa probabilité d'être dans son groupe.",
    C(["teffects ipw  (rdt) (credit educ lsup dist i.femme, logit)"], 30), t("ipw : on modélise le traitement, puis on pondère", 'k', 40)),
  B("Le troisième combine les deux. Il est doublement robuste : il reste valable si l'un des deux modèles est mal spécifié.",
    C(["teffects aipw (rdt educ lsup dist i.femme) ///", "              (credit educ lsup dist i.femme, logit)"], 30), t("aipw : les deux à la fois, doublement robuste", 'g', 40, bold=True)),
  B("Ici, les trois donnent presque le même résultat : 216,5, puis 217,0, puis 216,6. Cet accord est rassurant.",
    t("216,5   ·   217,0   ·   216,6", 'r', 50, center=True)),
]),
S("Lire la sortie", [
  B("Voici la sortie de l'estimateur doublement robuste. La première ligne est l'effet moyen du crédit dans la population.",
    C(["teffects aipw (rdt educ lsup dist i.femme) (credit educ lsup dist i.femme, logit)"], 26), O(aipw, 32, tag='a')),
  B("Il vaut 217 kilos par hectare. L'intervalle de confiance, de 179 à 254, contient la valeur vraie, 199.",
    hl('a', aipw, 2, '216.6406'), hl('a', aipw, 2, '179.2    254.0811', 'b')),
  B("La seconde ligne est le rendement moyen qu'aurait la population sans crédit : 1 647 kilos. L'effet représente donc 13 % de ce niveau.",
    hl('a', aipw, 3, '1646.598', 'g'), t("Effet : +217, soit 13 % du rendement sans crédit (1 647)", 'g', 44)),
  B("Pour obtenir l'effet sur les seuls bénéficiaires, on ajoute une option à la commande. Ici, il vaut 220.",
    t("Option atet : effet sur les bénéficiaires = 220", 'b', 44)),
]),
S("Contrôler l'équilibre", [
  B("Une estimation ne vaut que si la pondération a rendu les deux groupes comparables. Cette commande le vérifie.",
    C(["tebalance summarize"], 32), O(teb, 30, tag='t')),
  B("La colonne Raw donne les écarts avant pondération, en écarts types. Ils atteignent 0,17 à 0,25, bien au-delà du seuil de 0,1.",
    hl('t', teb, 3, '.1748711'), hl('t', teb, 4, '.2063727'), hl('t', teb, 5, '-.2463757')),
  B("La colonne Weighted donne les écarts après pondération. Ils sont tous inférieurs à 0,01. Les groupes sont équilibrés.",
    hl('t', teb, 3, '.0007858', 'g'), hl('t', teb, 4, '.0005415', 'g'), hl('t', teb, 5, '-.000456', 'g')),
  B("Le graphique résume cette lecture : en rouge avant, en bleu après.", I('cas_equilibre.png', 300)),
]),
S("Recouvrement, appariement, et pièges", [
  B("Second contrôle, le recouvrement. À gauche, les deux distributions du score de propension se superposent largement : chaque profil compte des traités et des non-traités.",
    I('st_observables.png', 400)),
  B("À droite, tous les estimateurs se regroupent. L'appariement, qui associe à chaque ménage ses plus proches voisins de l'autre groupe, donne 217 sur les covariables et 226 sur le score.",
    C(["teoverlap", "teffects nnmatch (rdt educ lsup dist i.femme) (credit), nneighbor(4)", "teffects psmatch (rdt) (credit educ lsup dist i.femme, logit)"], 26)),
  B("Deux pièges. L'équilibre ne concerne que les variables observées : un facteur omis reste possible. Et il ne faut jamais ajuster sur une variable que le traitement a lui-même modifiée.",
    t("Piège 1 : un facteur non observé reste possible  (épisode 3)", 'r', 40), t("Piège 2 : ne pas ajuster sur une conséquence du traitement", 'r', 40)),
]),
])

# ============================================================ 3
sens = grab(913, ['Coef.', 'credit |'], sep_after=0)[:3]
psa = grab(990, ['delta  ', 'Uncontrolled', 'Controlled  '])
EPS[3] = ("Analyse de sensibilité", "sensibilite", [
S("Et si une variable importante manquait ?", [
  B("L'épisode précédent supposait que toutes les variables importantes étaient observées. Cette hypothèse ne se teste pas. Alors, que faire ?",
    t("Hypothèse non testable : aucune variable importante n'est omise", 'k', 46)),
  B("Au lieu d'affirmer que rien ne manque, on pose une question plus utile : quelle force devrait avoir un facteur omis pour annuler notre résultat ?",
    t("Quelle force devrait avoir un facteur omis pour annuler l'effet ?", 'r', 46, bold=True)),
  B("Un facteur omis ne biaise l'estimation que s'il est lié à la fois au traitement et au résultat. On mesure donc ces deux liens, par des R deux partiels.",
    t("facteur omis  →  crédit", 'b', 46, center=True), t("facteur omis  →  rendement", 'b', 46, center=True)),
  B("Si le facteur nécessaire est invraisemblablement puissant, le résultat est solide. Sinon, il faut rester prudent.",
    t("Facteur nécessaire très puissant  →  résultat solide", 'g', 44)),
]),
S("La valeur de robustesse", [
  B("La commande demande le modèle, la variable de traitement, et une variable de référence pour la comparaison. Nous prenons l'éducation.",
    C(["sensemakr rdt credit educ lsup dist femme, treat(credit) ///", "    benchmark(educ) kd(1 2 3)"], 30), O(sens, 30, tag='s')),
  B("Le coefficient du crédit vaut 217. La colonne RV q donne la valeur de robustesse : 0,165.",
    hl('s', sens, 2, '217.0880'), hl('s', sens, 2, '0.1654', 'b')),
  B("Lecture : un facteur omis devrait expliquer 16,5 % de la variance résiduelle du rendement, et autant de celle du crédit, pour ramener l'effet à zéro.",
    t("Il faudrait 16,5 % des deux variances pour annuler l'effet", 'r', 44)),
  B("La dernière colonne indique ce qu'il faudrait pour rendre l'effet non significatif : 13,9 %.",
    hl('s', sens, 2, '0.1391', 'g'), t("13,9 % suffiraient à le rendre non significatif", 'g', 42)),
]),
S("Comparer à une variable connue", [
  B("16,5 %, est-ce beaucoup ? Pour en juger, on compare à l'éducation, qui est un déterminant majeur du rendement.",
    I('cas_sensibilite.png', 660, col='L'), t("Référence : l'éducation", 'k', 42, col='R')),
  B("L'éducation n'explique que 4,5 % de la variance du rendement, et 0,8 % de celle du crédit. C'est le losange le plus bas du graphique.",
    t("Éducation : 4,5 % et 0,8 %", 'b', 42, col='R')),
  B("Un facteur omis aussi puissant que l'éducation laisserait l'effet à 194. Trois fois plus puissant, à 147. On reste loin de la courbe rouge, qui marque un effet nul.",
    t("1 × éducation  →  effet de 194", 'b', 40, col='R'), t("3 × éducation  →  effet de 147", 'b', 40, col='R'), t("Courbe rouge : effet nul", 'r', 40, col='R')),
], split=0.5),
S("Deux vérifications complémentaires", [
  B("Autre mesure, celle d'Oster. Elle compare le coefficient sans variables de contrôle, 267, au coefficient avec contrôles, 217.",
    C(["regress rdt credit educ lsup dist femme", "local rmax = min(1, 1.3*e(r2))", "psacalc delta credit, rmax(`rmax')"], 30), O(psa, 30, tag='p')),
  B("Le delta vaut 4,75. La sélection sur les variables non observées devrait être presque cinq fois plus forte que la sélection sur les variables observées pour annuler l'effet.",
    hl('p', psa, 0, '4.75358'), t("delta = 4,75 : il faudrait une sélection cachée 5 fois plus forte", 'r', 42)),
  B("Dernière vérification : un test de falsification. On estime l'effet du crédit sur l'âge du chef de ménage, que le crédit ne peut pas avoir modifié.",
    C(["teffects aipw (age educ lsup dist) (credit educ lsup dist i.femme, logit)"], 28)),
  B("On trouve 0,25 année, non significatif. Si l'on avait trouvé un effet, cela aurait signalé un problème de comparabilité.",
    t("Effet sur l'âge : 0,25 an, p = 0,45  →  rien à signaler", 'g', 42)),
]),
S("Ce qu'il faut retenir", [
  B("Retenons trois choses. Une analyse de sensibilité ne prouve pas l'absence de biais. Elle dit ce qu'il faudrait pour renverser la conclusion.",
    t("1. Elle ne prouve pas l'absence de biais : elle en fixe le prix", 'k', 44)),
  B("La variable de référence doit être un déterminant reconnu, et choisie avant de voir les résultats.",
    t("2. Choisir la variable de référence à l'avance", 'k', 44)),
  B("Enfin, présentez toujours cette analyse à côté de l'estimation. Un effet accompagné de sa valeur de robustesse est bien plus convaincant qu'un effet seul.",
    t("3. Toujours présenter l'effet avec sa valeur de robustesse", 'k', 44), Sp(20),
    t("Effet : 217    ·    valeur de robustesse : 16,5 %", 'r', 52, bold=True, center=True)),
]),
])

# ============================================================ 4
mar = grab(870, ['Margin', '1  |', '2  |', '3  |', '4  |'])
EPS[4] = ("Traitement continu : la fonction dose-réponse", "dose_reponse", [
S("Quand le traitement est une quantité", [
  B("Jusqu'ici, le traitement était binaire : on le reçoit, ou non. Mais souvent, c'est une quantité. Par exemple, la dose d'engrais appliquée par hectare.",
    t("Traitement : la dose d'engrais (kg/ha), et non plus oui ou non", 'k', 46)),
  B("La question change. On ne cherche plus un effet, mais une courbe : le rendement moyen que l'on obtiendrait à chaque dose.",
    M(r"\mu(t) \;=\; E\,[\,Y_i(t)\,]", 60, 'b'), t("la fonction dose-réponse", 'b', 44, center=True)),
  B("Le piège est le même qu'avant. Les ménages qui mettent beaucoup d'engrais sont aussi plus éduqués et mieux dotés en terre. Une comparaison simple attribuerait à l'engrais une partie de leur avantage.",
    t("Forte dose  ↔  ménages plus éduqués, mieux dotés  →  comparaison biaisée", 'r', 44, center=True)),
  B("Dans nos données simulées, nous connaissons la réponse : chaque kilo d'engrais ajoute 2,5 kilos de maïs.",
    t("Valeur vraie : +2,5 kg de maïs par kg d'engrais", 'g', 46, center=True)),
]),
S("Construire les poids", [
  B("La solution généralise le score de propension. On modélise la dose en fonction des caractéristiques du ménage. Ici, on travaille sur le logarithme de la dose.",
    C(["gen double leng = ln(engrais)", "regress leng educ lsup", "predict double mu_e, xb", "scalar s_c = e(rmse)"], 30)),
  B("Puis on construit un poids pour chaque ménage. Au numérateur, la densité de sa dose dans l'ensemble de la population. Au dénominateur, la densité de sa dose compte tenu de ses caractéristiques.",
    M(r"w_i \;=\; \frac{f(T_i)}{f(T_i \mid X_i)}", 58, 'b')),
  B("Ces poids sont dits stabilisés. Ils donnent plus d'importance aux ménages dont la dose est inattendue au vu de leur profil.",
    C(["quietly summarize leng", "gen double w = normalden(leng, r(mean), r(sd)) / normalden(leng, mu_e, s_c)", "summarize w, detail"], 26)),
  B("Examinez toujours leur distribution. Ici, leur moyenne vaut 1 et leur maximum 9 : aucun ménage ne domine l'estimation.",
    t("Poids : moyenne 1, maximum 9  →  pas de valeur extrême", 'g', 42)),
]),
S("Estimer et lire la courbe", [
  B("On estime ensuite une relation souple entre le rendement et la dose, avec ces poids. Puis on demande le rendement prédit à quatre doses.",
    C(["regress rdt c.engrais##c.engrais [pweight = w], vce(robust)", "margins, at(engrais = (15(15)60))"], 30), O(mar, 30, tag='m')),
  B("La première ligne correspond à 15 kilos d'engrais : le rendement prédit est de 1 690 kilos par hectare.",
    hl('m', mar, 2, '1690.212')),
  B("La dernière correspond à 60 kilos : 1 804 kilos par hectare. Le gain est de 114 kilos pour 45 kilos d'engrais en plus, soit environ 2,5 kilos de maïs par kilo d'engrais.",
    hl('m', mar, 5, '1804.03'), t("+114 kg/ha pour 45 kg d'engrais  →  environ 2,5 par kg (valeur vraie : 2,5)", 'r', 42)),
]),
S("La courbe, et les précautions", [
  B("Une dernière commande trace la courbe, avec ses intervalles de confiance.",
    I('04_dose_reponse.png', 520, col='L'), C(["marginsplot"], 32, col='R')),
  B("Remarquez que les intervalles sont plus étroits au milieu, autour de 30 kilos, là où se trouvent la plupart des ménages. Aux doses extrêmes, on sait moins de choses.",
    t("Plus précis là où les données sont nombreuses", 'b', 40, col='R')),
  B("Deux précautions. Ne lisez pas la courbe en dehors des doses réellement observées. Et les erreurs types affichées ignorent que les poids sont estimés.",
    t("Ne pas extrapoler hors des doses observées", 'r', 40, col='R')),
  B("Pour une inférence rigoureuse, placez les trois étapes dans un programme, et soumettez-le à la commande bootstrap.",
    t("Inférence rigoureuse : bootstrap des trois étapes", 'r', 40, col='R')),
], split=0.54),
])

# ============================================================ 5
fs = grab(1101, ['Coefficient', '1.bon |'])
iv = grab(1121, ['Coefficient', 'adopt |', '_cons |'])
fst = grab(1165, ['R-sq.', 'adopt |'], sep_after=0, maxw=78)
EPS[5] = ("Variable instrumentale et effet local", "variable_instrumentale", [
S("Quand le traitement est choisi", [
  B("Dans cet épisode, le traitement est l'adoption de semences améliorées. Ce sont les ménages qui décident. Et ceux qui adoptent sont aussi les plus habiles.",
    t("Adoption de semences améliorées : un choix du ménage", 'k', 48)),
  B("Cette aptitude, nous ne l'observons pas. Elle agit à la fois sur l'adoption et sur le rendement. Aucun ajustement sur les variables observées ne peut la corriger.",
    t("aptitude (inobservée)   →   adoption   →   rendement", 'b', 50, center=True), t("…et l'aptitude agit aussi directement sur le rendement", 'r', 44, center=True)),
  B("Résultat : la régression ordinaire donne 694 kilos, alors que l'effet vrai est de 460. Elle surestime de moitié.",
    t("Régression ordinaire : +694        Effet vrai : +460", 'r', 50, center=True)),
  B("La solution est une variable instrumentale : une variable qui pousse à adopter, mais qui n'agit pas autrement sur le rendement. Nous en avons une : le bon de subvention, tiré au sort.",
    t("bon (tiré au sort)   →   adoption   →   rendement", 'g', 50, center=True)),
]),
S("Les trois conditions", [
  B("Un instrument doit remplir trois conditions. La première, la pertinence : il doit réellement modifier le traitement. Celle-ci se vérifie dans les données.",
    t("1. Pertinence : l'instrument modifie le traitement", 'g', 46), t("→ se vérifie (première étape)", 'g', 38, indent=60)),
  B("La deuxième, l'exclusion : l'instrument n'agit sur le résultat que par le traitement. Elle ne se teste pas. Elle se défend, par la connaissance du terrain.",
    t("2. Exclusion : aucun autre chemin vers le résultat", 'r', 46), t("→ ne se teste pas, se défend", 'r', 38, indent=60)),
  B("La troisième, la monotonie : l'instrument ne doit décourager personne d'adopter. Un bon de subvention ne fait renoncer aucun ménage aux semences.",
    t("3. Monotonie : l'instrument ne décourage personne", 'b', 46)),
  B("Ici, l'exclusion est plausible, car le bon ne peut servir qu'à acheter des semences.",
    t("Le bon ne sert qu'à acheter des semences  →  exclusion plausible", 'k', 40)),
]),
S("Deux étapes, une commande", [
  B("Première étape. Le bon fait-il vraiment adopter ? On régresse l'adoption sur le bon.",
    C(["regress adopt i.bon, vce(robust)"], 34), O(fs, 31, tag='f')),
  B("Oui : le bon augmente la probabilité d'adopter de 25 points.",
    hl('f', fs, 2, '.2535491'), t("Le bon augmente l'adoption de 25 points", 'r', 42)),
  B("Seconde étape. On estime l'effet de l'adoption, avec le bon pour instrument. Les deux variables se placent entre parenthèses, séparées par le signe égal.",
    C(["ivregress 2sls rdt (adopt = bon), vce(robust)"], 34), O(iv, 31, tag='i')),
  B("Le coefficient vaut 470 kilos. C'est l'effet du bon sur le rendement, 119, divisé par son effet sur l'adoption, 0,25.",
    hl('i', iv, 2, '470.5228'), M(r"\frac{119{,}3}{0{,}2535} \;=\; 470{,}5\ \ \mathrm{kg/ha}", 48, 'r')),
]),
S("Pour qui cet effet vaut-il ?", [
  B("Cet effet ne vaut pas pour tout le monde. Il existe trois types de ménages. Les toujours preneurs adoptent avec ou sans bon. Les jamais preneurs n'adoptent pas, même avec le bon.",
    t("Toujours preneurs (56 %) : adoptent avec ou sans bon", 'k', 42), t("Jamais preneurs (18 %) : n'adoptent pas, même avec le bon", 'k', 42)),
  B("Les conformistes adoptent seulement s'ils reçoivent le bon. Eux seuls changent de comportement. L'effet estimé est donc le leur : on l'appelle l'effet local.",
    t("Conformistes (26 %) : adoptent grâce au bon  →  effet local", 'r', 44, bold=True)),
  B("Leur effet vrai est de 405. Sur ce graphique, les estimations par instrument, en bleu, encadrent cette valeur. La régression ordinaire, en rouge, en est très loin.",
    I('st_iv.png', 470)),
]),
S("L'instrument est-il assez fort ?", [
  B("Un instrument faible donne des résultats trompeurs. Après l'estimation, cette commande mesure sa force.",
    C(["ivregress 2sls rdt educ lsup dist i.femme (adopt = bon), vce(robust)", "estat firststage"], 28), O(fst, 30, tag='s')),
  B("La statistique F vaut 326. La règle usuelle demande au moins 10. L'instrument est donc très fort.",
    hl('s', fst, 2, '326.24'), t("F = 326, très au-dessus du seuil de 10", 'g', 42)),
  B("Depuis Stata 19, une autre commande fournit un intervalle de confiance qui reste valable même si l'instrument est faible. Ici, il va de 312 à 563.",
    C(["estat weakrobust, ci"], 30), t("Intervalle robuste aux instruments faibles : de 312 à 563", 'b', 42)),
  B("À retenir : l'instrument mesure l'effet pour les conformistes. Et la précision est plus faible : l'erreur type est quatre fois celle de la régression ordinaire.",
    t("À retenir : effet local  ·  précision quatre fois moindre", 'r', 44, bold=True)),
]),
])

# ============================================================ 6
late = grab(1502, ['Coefficient', '(1 vs 0)']); late[2] = late[2].replace('(1 vs 0) ', 'LATE     ')
cf = grab(1555, ['Coefficient', '     1.adopt |', 'cf(1.adopt)|'])
EPS[6] = ("Conformistes, pondération et fonction de contrôle", "conformistes_kappa", [
S("Qui sont les conformistes ?", [
  B("L'épisode précédent a montré que l'instrument mesure l'effet pour les conformistes. Mais qui sont-ils ? On ne peut pas les désigner un par un. On peut pourtant décrire leur profil moyen.",
    t("On ne sait pas qui est conformiste, mais on peut décrire le groupe", 'k', 44)),
  B("L'astuce est simple. On multiplie une caractéristique par l'adoption, puis on utilise ce produit comme résultat dans la même commande.",
    C(["foreach v of varlist educ superf dist {", "    gen double `v'_D = `v'*adopt", "    quietly ivregress 2sls `v'_D (adopt = bon)",
       "    display \"`v' : conformistes = \" %7.3f _b[adopt]", "    drop `v'_D", "}"], 28)),
  B("Résultat : les conformistes ont en moyenne 4,2 années d'éducation, contre 3,9 dans la population. Ils ressemblent donc à l'ensemble des ménages.",
    I('cas_conformistes.png', 300)),
  B("C'est important pour la portée du résultat : ici, l'effet local ne concerne pas un groupe atypique.",
    t("Profil proche de la population  →  résultat plus facile à généraliser", 'g', 40)),
]),
S("Quand l'instrument dépend de caractéristiques", [
  B("Jusqu'ici, le bon était tiré au sort avec la même probabilité pour tous. Supposons maintenant qu'il soit attribué trois fois plus souvent aux ménages éduqués.",
    t("Probabilité de recevoir le bon : 75 % si éduqué, 25 % sinon", 'k', 44)),
  B("L'estimateur simple devient faux. Il donne 824 kilos, le double de la valeur vraie. Le bon capte désormais l'avantage des ménages éduqués.",
    C(["ivregress 2sls rdt2 (adopt2 = bon2), vce(robust)"], 30), t("Estimateur simple : 824     (valeur vraie : 405)", 'r', 46, center=True)),
  B("Une commande récente corrige ce défaut. Dans la troisième parenthèse, on indique l'instrument, suivi des variables qui déterminent son attribution.",
    C(["lateffects kappa (rdt2) (adopt2) (bon2 educ i.haut)"], 30), O(late, 30, tag='l')),
  B("Chaque ménage est pondéré selon sa probabilité de recevoir le bon. L'estimation redescend à 491, et son intervalle, de 360 à 622, contient de nouveau la valeur vraie.",
    hl('l', late, 2, '490.7311'), hl('l', late, 2, '359.6327    621.8294', 'b')),
]),
S("Vérifier, puis tester l'endogénéité", [
  B("Comme pour le score de propension, on vérifie l'équilibre. Avant pondération, l'écart d'éducation entre ménages avec et sans bon est de 0,84 écart type. Après, il est nul.",
    C(["latebalance summarize"], 30), t("Éducation : écart de 0,84 avant, 0,00 après pondération", 'g', 44)),
  B("Autre outil : la fonction de contrôle. On estime d'abord l'adoption, puis on ajoute au modèle du rendement un terme qui représente la part inobservée de cette décision.",
    C(["cfregress rdt educ lsup dist i.femme (adopt = bon, probit), vce(robust)"], 28), O(cf, 30, tag='c')),
  B("La première ligne donne l'effet de l'adoption : 427 kilos, proche des estimations précédentes.", hl('c', cf, 2, '426.5005')),
  B("La seconde est la plus intéressante. Le coefficient de la fonction de contrôle, 174, est nettement significatif. C'est un test direct : l'adoption est bien endogène.",
    hl('c', cf, 3, '173.8698', 'b'), t("Terme de contrôle significatif  →  l'adoption est endogène", 'r', 42)),
]),
S("Ce qu'il faut retenir", [
  B("Trois idées à retenir. Après toute estimation par instrument, décrivez les conformistes : c'est à eux que le résultat s'applique.",
    t("1. Toujours décrire les conformistes", 'k', 46)),
  B("Si la probabilité de recevoir l'instrument dépend de caractéristiques, modélisez-la explicitement, et vérifiez l'équilibre.",
    t("2. Instrument conditionnel  →  lateffects, puis latebalance", 'k', 46)),
  B("Enfin, la fonction de contrôle teste l'endogénéité. Mais elle repose sur une hypothèse supplémentaire sur la loi des erreurs, que l'instrument ne valide pas.",
    t("3. Fonction de contrôle : utile, mais hypothèse de plus", 'k', 46)),
]),
])

# ============================================================ 7
lee = grab(1800, ['Coefficient', 'lower |', 'upper |'])
EPS[7] = ("Identification partielle : les bornes", "bornes", [
S("Accepter de ne pas tout savoir", [
  B("Toutes les méthodes vues jusqu'ici donnent un chiffre, au prix d'hypothèses. Et si ces hypothèses sont douteuses ? On peut alors renoncer au chiffre unique, et chercher un intervalle.",
    t("Au lieu d'un chiffre fragile : un intervalle sûr", 'k', 48)),
  B("Prenons un résultat binaire : dépasser 1 600 kilos par hectare. Pour les adoptants, on ignore ce qu'ils auraient obtenu sans adopter. Cette probabilité inconnue est comprise entre zéro et un.",
    t("Résultat : dépasser 1 600 kg/ha (oui ou non)", 'b', 42), t("Probabilité inconnue : entre 0 et 1, rien de plus", 'b', 42)),
  B("En remplaçant l'inconnu par zéro, puis par un, on obtient deux bornes. Sans aucune hypothèse, l'effet de l'adoption est compris entre moins 0,23 et plus 0,77.",
    I('st_bornes.png', 330)),
  B("C'est large : la largeur vaut toujours un. Mais c'est certain. Avec l'instrument, l'intervalle se resserre : de moins 0,06 à plus 0,68.",
    t("Sans hypothèse : de −0,23 à 0,77      avec instrument : de −0,06 à 0,68", 'r', 40)),
]),
S("L'attrition : un cas très fréquent", [
  B("Voici une situation que tout enquêteur connaît. Entre l'enquête de base et l'enquête finale, des ménages disparaissent. Et ceux qui ont reçu le bon répondent davantage.",
    t("Taux de réponse : environ 90 % avec bon, 80 % sans", 'k', 46)),
  B("Pourquoi est-ce grave ? Le bon retient dans l'échantillon des ménages peu performants qui, sans lui, seraient partis. Les deux groupes de répondants ne sont plus comparables, alors même que le bon était tiré au sort.",
    t("Les répondants des deux groupes ne sont plus comparables", 'r', 44)),
  B("Dans notre base, la variable repond vaut 1 si le ménage a répondu, et le rendement n'est observé que dans ce cas.",
    C(["gen double rdt_obs = rdt if repond", "regress rdt_obs i.bon, vce(robust)"], 30),
    t("Comparaison des seuls répondants : 85 kg/ha (non fiable)", 'gris', 40)),
]),
S("Les bornes de Lee", [
  B("La méthode de Lee part d'un constat : le groupe avec bon compte trop de répondants. Elle en retire l'excédent, de deux façons.",
    C(["leebounds rdt_obs bon, select(repond) cieffect"], 32), t("Proportion retirée du groupe avec bon : 12,2 %", 'b', 42)),
  B("Si l'on retire les meilleurs rendements, on obtient la borne basse. Si l'on retire les plus faibles, la borne haute.",
    O(lee, 31, tag='e'), hl('e', lee, 2, '-53.18646'), hl('e', lee, 3, '218.6205')),
  B("L'effet est donc compris entre moins 53 et plus 219 kilos. L'intervalle contient zéro : avec cette attrition, on ne peut même plus affirmer le signe de l'effet.",
    I('cas_lee.png', 270)),
]),
S("Ce qu'il faut retenir", [
  B("Trois leçons. D'abord, un intervalle large n'est pas un échec. C'est une information honnête sur ce que les données permettent de conclure.",
    t("1. Un intervalle large est une information honnête", 'k', 46)),
  B("Ensuite, chaque hypothèse ajoutée resserre l'intervalle. Les bornes montrent donc exactement ce que chaque hypothèse apporte.",
    t("2. Chaque hypothèse resserre l'intervalle : on voit ce qu'elle apporte", 'k', 46)),
  B("Enfin, un écart de réponse d'une dizaine de points a suffi à rendre le signe incertain. Il vaut bien mieux prévenir l'attrition que la corriger.",
    t("3. Mieux vaut prévenir l'attrition que la corriger", 'r', 48, bold=True)),
]),
])
