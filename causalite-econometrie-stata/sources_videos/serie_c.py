# -*- coding: utf-8 -*-
"""Seconde partie de la serie : episodes 15 a 22 (modeles de la liste collee sans episode propre)."""
from wb import *
from snips import grab, hl, raw, pick
def t(x, c='k', s=44, **k): return T(x, s, c, **k)
def ne(**k): return T("Code vérifié sur la documentation ; pas encore exécuté sur nos données", 32, 'gris', **k)
EPS = {}
panel = ["       |  id   annee   cohorte   traite        y |",
         " 1204. | 121    2018      2019        0   1098.0 |",
         " 1205. | 121    2019      2019        1   1124.7 |",
         " 1206. | 121    2020      2019        1   1120.0 |"]

# ============================================================ 15
did = grab(2884, ['Coefficient', '(1 vs 0)']); did[2] = did[2].replace('(1 vs 0) ', 'ATET     ')
ab = pick(1218, [8, 9, 10, 11], 60)
iva = grab(1218, ['Coefficient', '       adopt |'])
EPS[15] = ("Effets fixes sur données de panel", "effets_fixes_panel", [
S("Ce qui ne change pas, et qu'on ne voit pas", [
  B("Bonjour. Cette seconde partie de la série complète la première : elle couvre, un par un, les modèles qui n'avaient pas encore leur épisode. Nous commençons par le plus ancien et le plus utilisé : le modèle à effets fixes.",
    t("Seconde partie : les modèles qui n'avaient pas encore leur épisode", 'gris', 38)),
  B("Chaque exploitation a des caractéristiques propres, qui ne changent pas d'une année à l'autre et que l'on n'observe pas : la qualité du sol, le savoir-faire du producteur.",
    t("Qualité du sol, savoir-faire : fixes dans le temps, et inobservés", 'k', 46)),
  B("Si ces caractéristiques influencent à la fois le traitement et le résultat, la comparaison entre exploitations est biaisée. Sur ce schéma, la droite en pointillé monte, alors que, dans chaque unité, la relation descend.",
    I('ill_fe.png', 420)),
  B("La solution : suivre les mêmes unités dans le temps, et comparer chaque unité à elle-même.",
    M(r"y_{it} \;=\; \alpha_i \;+\; \lambda_t \;+\; \tau\, D_{it} \;+\; \varepsilon_{it}", 54, 'b')),
]),
S("La base et les commandes", [
  B("Il faut un panel en format long : une ligne par unité et par année. Le terme alpha absorbe tout ce qui est propre à l'unité, le terme lambda tout ce qui est commun à une année.",
    O(panel, 30, tag='p'), hl('p', panel, 0, 'id', 'b'), hl('p', panel, 0, 'annee', 'b')),
  B("Stata offre une commande native. On déclare le panel, puis on demande l'estimateur à effets fixes, avec des indicatrices d'année et des erreurs types groupées par unité.",
    C(["xtset id annee", "xtreg y traite i.annee if inlist(cohorte, 0, 2019), fe vce(cluster id)"], 28)),
  B("Une commande communautaire très répandue fait la même chose, plus vite, et accepte plusieurs dimensions d'effets fixes : unité, année, mais aussi village ou filière.",
    C(["ssc install ftools, replace", "ssc install reghdfe, replace", "reghdfe y traite if inlist(cohorte, 0, 2019), absorb(id annee) vce(cluster id)"], 27), ne()),
]),
S("Lire le résultat", [
  B("Sur ces mêmes données, la différence de différences de l'épisode 9 a donné un effet de 70.",
    O(did, 30, tag='d'), hl('d', did, 2, '70.15372')),
  B("Ce n'est pas un hasard : avec deux groupes et une seule date d'entrée, la différence de différences est exactement une régression à effets fixes d'unité et d'année. On attend donc le même coefficient. La validation sous Stata le confirmera.",
    t("Une date d'entrée : différence de différences = effets fixes d'unité et d'année", 'g', 40)),
  B("Les versions récentes de Stata acceptent aussi une option qui absorbe des effets fixes dans d'autres commandes. Ici, exécutée dans l'épisode 5, l'estimation par instrument avec des effets fixes de village.",
    C(["ivregress 2sls rdt educ lsup dist i.femme (adopt = bon), absorb(village) vce(cluster village)"], 24), O(ab, 26, tag='a', col='L'), O(iva, 26, tag='i', col='R')),
  B("Deux cents effets de village sont absorbés, sans être affichés, et l'effet de l'adoption vaut 433.",
    hl('a', ab, 3, '200', 'b'), hl('i', iva, 2, '433.3277')),
], split=0.3),
S("Les limites", [
  B("Trois limites à connaître. Les effets fixes n'éliminent que ce qui est constant dans le temps. Un facteur qui évolue, comme la santé du producteur, reste une source de biais.",
    t("1. Seuls les facteurs constants dans le temps sont éliminés", 'k', 44)),
  B("L'effet n'est identifié que par les unités dont le traitement change. Celles qui sont toujours traitées, ou jamais, n'apportent rien à son estimation.",
    t("2. Seules les unités qui changent de statut identifient l'effet", 'k', 44)),
  B("Enfin, quand les entrées sont échelonnées et que les effets diffèrent d'une cohorte à l'autre, ce modèle devient trompeur. C'est l'objet des épisodes 10, et 23 à 26.",
    t("3. Entrées échelonnées et effets hétérogènes  →  épisodes 10 et 23 à 26", 'r', 44, bold=True)),
]),
])

# ============================================================ 16
cf = grab(1555, ['Coefficient', '     1.adopt |', 'cf(1.adopt)|'])
EPS[16] = ("Sélection de Heckman et traitement endogène", "heckman_traitement_endogene", [
S("Deux problèmes à ne pas confondre", [
  B("Bonjour. Le nom de Heckman recouvre deux situations différentes, que l'on confond souvent. Stata a une commande pour chacune.",
    t("Un nom, deux problèmes, deux commandes", 'k', 50)),
  B("Premier cas : la sélection de l'échantillon. Le résultat n'est observé que pour une partie des individus. Par exemple, on ne connaît le prix de vente que pour les producteurs qui ont vendu.",
    t("1. Sélection : le résultat n'est observé que pour certains   →  heckman", 'b', 42)),
  B("Second cas : le traitement endogène. Le résultat est observé pour tous, mais le traitement est choisi, pour des raisons inobservées.",
    t("2. Traitement endogène : résultat observé pour tous   →  etregress", 'g', 42)),
  B("Le danger du premier cas se voit ici. Les points bleus sont les seuls observés. La droite rouge, ajustée sur eux, s'écarte de la relation vraie, en vert.",
    I('ill_heckman.png', 400)),
]),
S("Le principe de la correction", [
  B("Le modèle comporte deux équations. Une équation de sélection, de type probit, explique qui est observé, ou qui est traité.",
    t("Équation de sélection (probit) : qui est observé, ou traité ?", 'k', 42)),
  B("L'équation de résultat reçoit ensuite un terme de correction : l'inverse du ratio de Mills, calculé à partir de la première équation.",
    M(r"E[\,y \mid \mathrm{observ\acute{e}}\,] \;=\; x\beta \;+\; \rho\,\sigma\,\lambda(z\gamma)", 50, 'b')),
  B("Le coefficient rho mesure le lien entre les facteurs inobservés des deux équations. S'il est nul, il n'y a pas de biais de sélection.",
    t("rho = 0 : pas de biais de sélection", 'g', 44)),
  B("Une condition est essentielle : une variable qui explique la sélection, mais pas le résultat. Sans elle, la correction ne repose que sur la forme de la loi normale.",
    t("Indispensable : une variable qui agit sur la sélection, pas sur le résultat", 'r', 42, bold=True)),
]),
S("Les deux commandes", [
  B("Pour la sélection de l'échantillon : le prix n'est observé que si le producteur vend. Le passage d'un collecteur dans le village explique la vente, et il est supposé sans effet sur le prix.",
    C(["heckman lprix educ lsup, select(vend = educ lsup collecte) twostep"], 30)),
  B("Pour le traitement endogène, on reprend l'adoption des semences. Le bon de subvention figure dans l'équation du traitement, et pas dans celle du rendement.",
    C(["etregress rdt educ lsup dist i.femme, ///", "    treat(adopt = bon educ lsup dist i.femme) vce(robust)"], 30), ne()),
  B("Dans la sortie, on lit trois choses : le coefficient du traitement, le coefficient rho, et le test d'indépendance des deux équations, en bas du tableau.",
    t("À lire : effet du traitement  ·  rho  ·  test d'indépendance des équations", 'b', 42)),
]),
S("Ce que nos données disent déjà", [
  B("La commande voisine, la fonction de contrôle, a été exécutée dans l'épisode 6. Elle repose sur la même idée : un probit pour l'adoption, puis un terme de correction dans l'équation du rendement.",
    C(["cfregress rdt educ lsup dist i.femme (adopt = bon, probit), vce(robust)"], 28), O(cf, 30, tag='c')),
  B("L'effet de l'adoption vaut 427, et le terme de correction, 174, est nettement significatif : la sélection est bien réelle.",
    hl('c', cf, 2, '426.5005'), hl('c', cf, 3, '173.8698', 'b')),
  B("À retenir : ces modèles reposent sur la normalité des erreurs et sur la variable d'exclusion. Comparez toujours avec l'estimation par instrument de l'épisode 5, qui se passe de la normalité.",
    t("Hypothèses fortes : normalité et variable d'exclusion  →  comparer à l'épisode 5", 'r', 40, bold=True)),
]),
])

# ============================================================ 17
EPS[17] = ("Régression à changement de régime endogène", "changement_regime_endogene", [
S("Deux régimes, deux fonctions de production", [
  B("Bonjour. Le modèle de l'épisode précédent suppose que le traitement ne fait que déplacer le rendement d'une constante. C'est souvent trop simple.",
    t("Et si le traitement changeait toute la fonction de production ?", 'k', 46)),
  B("Un adoptant ne valorise pas son éducation ou sa terre de la même façon qu'un non-adoptant. Il y a deux régimes, chacun avec ses propres coefficients.",
    M(r"y_{1i} = x_i\beta_1 + \varepsilon_{1i}\ \ (\mathrm{adoptants}) \qquad y_{0i} = x_i\beta_0 + \varepsilon_{0i}\ \ (\mathrm{non\ adoptants})", 40, 'b')),
  B("Et l'appartenance à un régime est choisie. Une troisième équation, de sélection, la décrit. Ses erreurs peuvent être corrélées avec celles des deux régimes.",
    M(r"D_i = 1 \ \ \mathrm{si}\ \ z_i\gamma + u_i > 0", 44, 'g')),
  B("Les trois équations sont estimées ensemble, par maximum de vraisemblance. Ce modèle est très utilisé dans les études d'adoption en agriculture.",
    t("Trois équations estimées ensemble, par maximum de vraisemblance", 'k', 42)),
]),
S("La commande", [
  B("La commande est communautaire. Elle est ancienne : elle n'accepte pas la notation des variables catégorielles. Il faut donc fournir des indicatrices déjà construites.",
    C(["ssc install movestay, replace", "movestay rdt educ lsup dist femme, ///", "    select(adopt = bon educ lsup dist femme)"], 30), ne()),
  B("L'option select contient l'équation de sélection. Elle doit inclure au moins une variable absente des équations de rendement : ici, le bon.",
    t("select() : la sélection, avec une variable exclue du rendement (bon)", 'r', 42)),
  B("La sortie présente trois blocs de coefficients, puis les corrélations entre la sélection et chaque régime, et un test d'indépendance des équations.",
    t("Sortie : régime 1  ·  régime 2  ·  sélection  ·  corrélations  ·  test", 'b', 42)),
]),
S("Du modèle aux effets", [
  B("L'intérêt du modèle est de construire des contrefactuels. Pour un adoptant, on prédit son rendement attendu avec adoption, puis celui qu'il aurait eu sans.",
    C(["mspredict y11, yc1_1", "mspredict y21, yc2_1", "gen double att_i = y11 - y21 if adopt == 1", "summarize att_i"], 30)),
  B("La moyenne de cette différence est l'effet sur les adoptants. Le même calcul, sur les non-adoptants, donne l'effet qu'ils obtiendraient en adoptant.",
    t("Adoptants :        observé  −  contrefactuel  =  effet sur les traités", 'g', 40), t("Non-adoptants :  contrefactuel  −  observé  =  effet sur les non-traités", 'b', 40)),
  B("Comparer ces deux effets est instructif : si les adoptants gagnent plus que ne gagneraient les autres, ils se sont sélectionnés sur leur avantage.",
    t("Effet des adoptants > effet des autres  →  sélection sur l'avantage", 'k', 42)),
]),
S("Précautions", [
  B("Trois précautions. Le modèle suppose des erreurs normales dans les trois équations. C'est une hypothèse forte, et elle ne se teste pas facilement.",
    t("1. Normalité conjointe des trois erreurs", 'k', 46)),
  B("La variable d'exclusion doit être défendue, exactement comme un instrument. Vérifiez qu'elle n'explique pas le rendement des non-adoptants.",
    t("2. Variable d'exclusion à défendre comme un instrument", 'k', 46)),
  B("Enfin, la convergence peut être difficile. En cas d'échec, simplifiez le modèle, ou passez aux effets marginaux du traitement, objet du prochain épisode.",
    t("3. Convergence parfois difficile  →  voir l'épisode 18", 'r', 46, bold=True)),
]),
])

# ============================================================ 18
EPS[18] = ("Effets marginaux du traitement", "effets_marginaux_traitement", [
S("Un effet qui dépend de la résistance", [
  B("Bonjour. Tous les ménages ne décident pas d'adopter avec la même facilité. Certains adoptent au moindre encouragement. D'autres résistent, même fortement incités.",
    t("Chaque ménage a une résistance inobservée au traitement", 'k', 46)),
  B("On classe cette résistance de zéro à un. L'effet marginal du traitement est l'effet moyen pour les ménages qui ont une résistance donnée.",
    M(r"MTE(u) \;=\; E\,[\,Y_1 - Y_0 \ \mid\ U = u\,]", 54, 'b')),
  B("Sur ce schéma, la courbe descend : ceux qui adoptent facilement gagnent le plus. C'est la sélection sur les gains.",
    I('ill_mte.png', 400)),
  B("Tous les effets usuels sont des moyennes de cette courbe. L'effet sur les traités donne plus de poids à gauche, l'effet sur les non-traités à droite, et l'effet local à un intervalle.",
    t("ATT, ATE, ATUT, LATE : des moyennes pondérées de la même courbe", 'g', 42)),
]),
S("Ce qu'il faut dans les données", [
  B("Pour tracer la courbe, il faut un instrument qui fasse varier la probabilité d'adopter sur une large plage. Un instrument continu est l'idéal : par exemple, la distance au conseiller agricole.",
    t("Idéal : un instrument continu (distance au conseiller agricole)", 'b', 44)),
  B("Avec un instrument binaire seul, comme notre bon, on n'identifie qu'un point : l'effet local de l'épisode 5. La courbe entière reposerait alors sur la forme du modèle.",
    t("Instrument binaire seul : un seul point, l'effet local", 'r', 44)),
  B("La commande reprend la syntaxe de l'estimation par instrument. Sans option, elle suppose des erreurs normales. Une option demande une courbe polynomiale, plus souple.",
    C(["ssc install mtefe, replace", "mtefe rdt educ lsup (adopt = dvulg), polynomial(2)"], 30), ne()),
]),
S("Une correction, et la lecture de la sortie", [
  B("Attention à une erreur fréquente. L'option splines ne reçoit pas un degré : elle reçoit des points de rupture, compris entre zéro et un, et elle exige un polynôme de degré deux au moins.",
    t("Incorrect :", 'r', 38), C(["mtefe rdt educ lsup (adopt = dvulg), splines(2)"], 28),
    t("Correct :", 'g', 38), C(["mtefe rdt educ lsup (adopt = dvulg), polynomial(2) splines(0.33 0.67)"], 28)),
  B("La sortie donne les coefficients, puis les effets usuels : effet moyen, effet sur les traités, effet sur les non-traités, effet local. Elle teste aussi si la courbe est plate.",
    t("Sortie : ATE · ATT · ATUT · LATE  +  test d'hétérogénéité essentielle", 'b', 42)),
  B("Deux graphiques accompagnent l'estimation : la courbe elle-même, avec son intervalle de confiance, et la répartition des probabilités d'adopter chez les traités et les non-traités.",
    t("Graphiques : la courbe MTE, et le support commun", 'k', 42)),
]),
S("Précautions", [
  B("Trois précautions. La courbe n'est identifiée que sur la plage où l'on observe à la fois des adoptants et des non-adoptants. Au-delà, c'est une extrapolation.",
    t("1. Courbe identifiée sur le support commun seulement", 'k', 46)),
  B("Comparez plusieurs formes : normale, polynomiale, semi-paramétrique. Si la courbe change beaucoup, les données ne tranchent pas.",
    t("2. Comparer plusieurs formes de courbe", 'k', 46)),
  B("Et l'instrument doit toujours remplir ses trois conditions : pertinence, exclusion, monotonie. Aucun raffinement ne remplace un bon instrument.",
    t("3. Les conditions de l'instrument restent entières", 'r', 46, bold=True)),
]),
])

# ============================================================ 19
rd = grab(1919, ['Method', 'Conventional', 'Robust'], maxw=82, start='Treatment effect estimates')
EPS[19] = ("Discontinuité dans la pente", "discontinuite_pente", [
S("Pas de saut, mais une cassure", [
  B("Bonjour. Dans l'épisode 8, le traitement sautait au passage d'un seuil. Mais beaucoup de règles ne créent pas de saut : elles changent de pente.",
    t("La règle ne saute pas au seuil : elle change de pente", 'k', 48)),
  B("Exemple : une subvention proportionnelle à la superficie, puis plafonnée au-delà d'un seuil. À gauche, la règle. Au seuil, sa pente passe de 50 à zéro.",
    I('ill_rkd.png', 420)),
  B("Si la subvention agit sur le résultat, la courbe du résultat doit présenter, elle aussi, une cassure de pente au même endroit. C'est ce que montre le panneau de droite.",
    t("Si la subvention agit, la pente du résultat casse au même endroit", 'g', 42)),
  B("L'effet est le rapport des deux changements de pente.",
    M(r"\tau \;=\; \frac{\mathrm{changement\ de\ pente\ du\ r\acute{e}sultat}}{\mathrm{changement\ de\ pente\ de\ la\ r\grave{e}gle}}", 44, 'b')),
]),
S("La commande", [
  B("La commande est celle de la régression sur discontinuité. Une seule option change : on demande la dérivée première au lieu du niveau, avec un polynôme local de degré deux.",
    C(["rdrobust y v, c(0) deriv(1) p(2)"], 34), ne()),
  B("Si la règle est appliquée à la lettre, le résultat est le changement de pente du résultat. On le divise ensuite par le changement de pente de la règle, qui est connu : ici, moins 50.",
    C(["display \"Effet = \" e(tau_cl) / (-50)"], 30)),
  B("Si la subvention réellement reçue s'écarte de la règle, on l'indique avec l'option fuzzy. La commande calcule alors directement le rapport.",
    C(["rdrobust y v, c(0) deriv(1) p(2) fuzzy(b_obs)"], 34)),
]),
S("Lire la sortie", [
  B("La sortie a exactement la forme de celle de l'épisode 8, que voici pour rappel. Une ligne conventionnelle pour l'estimation, une ligne robuste pour l'inférence.",
    O(rd, 30, tag='d'), t("Rappel : sortie exécutée dans l'épisode 8 (plan flou classique)", 'gris', 34)),
  B("La seule différence tient à l'interprétation : le coefficient n'est plus un saut de niveau, mais un changement de pente, ou un rapport de pentes dans le plan flou.",
    t("Ici, le coefficient est un changement de pente, pas un saut", 'r', 44)),
  B("Les contrôles restent les mêmes : pas d'amas d'observations au seuil, et pas de cassure pour les caractéristiques fixées d'avance.",
    C(["rddensity v, c(0)", "rdrobust taille v, c(0) deriv(1) p(2)"], 30)),
]),
S("Précautions", [
  B("Une précaution domine toutes les autres. Estimer une pente demande beaucoup plus de données qu'estimer un niveau. Avec le même échantillon, l'intervalle de confiance sera bien plus large.",
    t("1. Estimer une pente exige beaucoup plus d'observations près du seuil", 'r', 44, bold=True)),
  B("Vérifiez que la relation n'est pas simplement courbe. Une courbure régulière peut être prise pour une cassure. Le graphique, là encore, est le premier juge.",
    t("2. Ne pas confondre courbure et cassure : regarder le graphique", 'k', 44)),
  B("Enfin, la règle doit être connue, et les individus ne doivent pas pouvoir se placer précisément d'un côté du seuil.",
    t("3. Règle connue, et pas de manipulation de la variable de classement", 'k', 44)),
]),
])

# ============================================================ 20
EPS[20] = ("Changements dans les changements", "changements_dans_changements", [
S("Aller au-delà des moyennes", [
  B("Bonjour. La différence de différences compare des moyennes, et suppose des tendances parallèles en niveau. Deux limites en découlent.",
    t("La différence de différences compare des moyennes", 'k', 48)),
  B("D'abord, l'hypothèse dépend de l'unité de mesure. Des tendances parallèles en kilos ne le sont plus en logarithme. Ensuite, on n'apprend rien sur la distribution : qui gagne, les petits ou les grands ?",
    t("Hypothèse sensible à l'échelle (niveau ou logarithme)", 'r', 42), t("Rien sur la répartition des gains", 'r', 42)),
  B("Le modèle des changements dans les changements, proposé par Athey et Imbens en 2006, compare des distributions entières.",
    t("Changements dans les changements : comparer des distributions", 'g', 46, bold=True)),
  B("Son hypothèse : sans traitement, le résultat dépend d'un facteur inobservé, de façon croissante, et la répartition de ce facteur dans chaque groupe reste stable dans le temps.",
    t("Hypothèse : dans chaque groupe, le facteur inobservé garde la même répartition", 'b', 40)),
]),
S("Reconstruire le contrefactuel", [
  B("Voici la mécanique. On prend un ménage traité, avant le programme. On cherche son rang parmi les témoins de la même période.",
    I('ill_cic.png', 450, col='L'), t("1. Rang du traité parmi les témoins, avant", 'k', 38, col='R')),
  B("Puis on lui attribue le résultat du témoin qui occupe le même rang, après le programme. C'est ce qu'il aurait obtenu sans traitement.",
    t("2. Résultat du témoin de même rang, après", 'k', 38, col='R')),
  B("En répétant l'opération, on obtient toute la distribution contrefactuelle des traités : la courbe en pointillé.",
    M(r"F^{-1}_{01}\left(F_{00}(y)\right)", 44, 'b', col='R')),
  B("L'effet se lit alors à chaque niveau : sur la moyenne, sur la médiane, sur le premier ou le dernier décile.",
    t("Effet sur la moyenne et sur chaque quantile", 'g', 38, col='R')),
], split=0.56),
S("La commande", [
  B("Les données sont simples : le résultat, une indicatrice de groupe traité, une indicatrice de période. Deux groupes, deux périodes.",
    t("Variables : y   ·   traite (0 ou 1)   ·   post (0 ou 1)", 'b', 44)),
  B("La commande est communautaire. On choisit l'estimateur continu, puis le résultat, le groupe, la période. Une option fixe les quantiles, une autre demande des erreurs types par rééchantillonnage.",
    C(["ssc install cic, replace", "cic continuous y traite post, at(10 25 50 75 90) vce(bootstrap, reps(200))"], 28), ne()),
  B("Une précision sur la liste des commandes : la différence de différences par quantile n'est pas un module séparé. Elle est fournie par cette même commande, et par une option du module diff.",
    t("« qdid » n'est pas une commande : c'est une option de diff, incluse aussi dans cic", 'r', 38)),
  B("La sortie donne l'effet moyen, puis l'effet à chaque quantile demandé. Avec l'option did, elle ajoute l'estimation classique, pour comparaison.",
    C(["cic continuous y traite post, did at(50)"], 28)),
]),
S("Précautions", [
  B("Trois précautions. Les résultats des traités, avant le programme, doivent se situer dans la plage de ceux des témoins. Sinon, le rang n'a pas de correspondant.",
    t("1. Les traités doivent se situer dans la plage des témoins", 'k', 44)),
  B("Si le résultat prend peu de valeurs distinctes, l'estimateur continu ne convient plus. La commande propose une version discrète, et des bornes.",
    t("2. Résultat discret  →  estimateur discret ou bornes", 'k', 44)),
  B("Enfin, l'effet obtenu est celui des traités. Et l'inférence par rééchantillonnage demande du temps de calcul : prévoyez-le.",
    t("3. Effet sur les traités ; rééchantillonnage coûteux en calcul", 'k', 44)),
]),
])

# ============================================================ 21
ds = grab(4264, ['Number of controls', 'Number of selected', 'Coefficient', '      credit |'], sep_after=None)
xpo = grab(4286, ['Coefficient', '      credit |'])
poiv = grab(4327, ['Coefficient', '       adopt |'])
EPS[21] = ("Double apprentissage automatique", "double_apprentissage_automatique", [
S("Trop de variables de contrôle possibles", [
  B("Bonjour. Dans l'épisode 2, nous avons ajusté sur quatre caractéristiques. Mais pourquoi quatre ? Et pourquoi sans leurs carrés, ni leurs interactions ?",
    t("Quelles variables de contrôle, et sous quelle forme ?", 'k', 48)),
  B("Trop peu de contrôles, et un biais subsiste. Trop de contrôles, et l'estimation devient instable. Et si l'on choisit à la main, on risque de retenir la spécification qui arrange.",
    t("Trop peu : biais     ·     trop : instabilité     ·     à la main : arbitraire", 'r', 42)),
  B("L'apprentissage automatique sait sélectionner et prédire. Mais employé naïvement, il biaise l'effet estimé. Deux idées corrigent ce défaut.",
    t("L'apprentissage automatique prédit bien, mais biaise l'effet s'il est employé seul", 'k', 40)),
  B("La première : prédire séparément le résultat et le traitement, puis régresser un résidu sur l'autre. La seconde : estimer les prédictions sur une partie de l'échantillon, et l'effet sur l'autre.",
    M(r"Y - \hat\ell(X) \;=\; \theta\,\left(D - \hat m(X)\right) \;+\; \varepsilon", 50, 'b'), t("+ découpage croisé de l'échantillon", 'b', 40, center=True)),
]),
S("Les commandes natives, exécutées", [
  B("On propose seize contrôles : quatre caractéristiques, leurs carrés, leurs interactions, et le sexe. La première commande laisse le lasso choisir.",
    C(["local W c.(educ lsup dist age)##c.(educ lsup dist age) i.femme", "dsregress rdt credit, controls(`W')"], 27), O(ds, 27, tag='d')),
  B("Sur seize contrôles, six sont retenus. L'effet du crédit vaut 217, tout près des estimations de l'épisode 2.",
    hl('d', ds, 1, '6', 'b'), hl('d', ds, 3, '216.5461')),
  B("La seconde commande ajoute le découpage croisé, en cinq parts. L'effet vaut 214.",
    C(["xporegress rdt credit, controls(`W') xfolds(5) rseed(123)"], 27), O(xpo, 27, tag='x'), hl('x', xpo, 2, '214.1661')),
]),
S("Avec un instrument, et avec d'autres algorithmes", [
  B("La même logique s'applique à l'estimation par instrument. L'effet de l'adoption vaut alors 436, proche des 441 obtenus avec les contrôles choisis à la main.",
    C(["poivregress rdt (adopt = bon), controls(`W')"], 28), O(poiv, 28, tag='p'), hl('p', poiv, 2, '435.981')),
  B("Pour utiliser d'autres algorithmes, comme les forêts aléatoires, un module communautaire procède en quatre étapes : déclarer le modèle, indiquer les algorithmes, découper, estimer.",
    C(["ddml init partial, kfolds(5)", "ddml E[Y|X]: pystacked rdt $X, type(reg) method(rf)", "ddml E[D|X]: pystacked credit $X, type(reg) method(rf)", "ddml crossfit", "ddml estimate, robust"], 26), ne()),
  B("Ce module s'appuie sur Python. Il faut donc que Stata soit relié à une installation de Python disposant de la bibliothèque scikit-learn.",
    t("Prérequis : Stata relié à Python, avec scikit-learn", 'r', 40)),
]),
S("Ce que la méthode ne fait pas", [
  B("Une mise en garde essentielle. Ces méthodes choisissent mieux parmi les variables observées. Elles ne font rien contre une variable non observée.",
    t("1. Aucune protection contre un facteur non observé", 'r', 46, bold=True)),
  B("Les contrôles proposés doivent tous être antérieurs au traitement. Un algorithme ne distingue pas une cause d'une conséquence.",
    t("2. Ne proposer que des variables antérieures au traitement", 'k', 46)),
  B("Enfin, fixez la graine aléatoire, et comparez plusieurs algorithmes. Si l'effet change beaucoup de l'un à l'autre, dites-le.",
    t("3. Fixer la graine, comparer plusieurs algorithmes", 'k', 46)),
]),
])

# ============================================================ 22
gates = grab(4511, ['Coefficient', 'GATES', '  1  |', '  2  |', '  3  |', '  4  |', '(1 vs 0)'], start='CATE model')
gates = [l.replace('GATES        |', 'GATES (rang) |').replace('   (1 vs 0)  |', 'ATE (1 vs 0) |') for l in gates]
cls = pick(4612, [4, 5, 6, 7, 10, 11], 78)
EPS[22] = ("Forêts causales", "forets_causales", [
S("Laisser les données chercher l'hétérogénéité", [
  B("Bonjour. Dans l'épisode 13, nous avions choisi nous-mêmes les groupes à comparer. Une forêt causale cherche seule les profils pour lesquels l'effet diffère.",
    t("L'algorithme cherche lui-même où l'effet diffère", 'k', 48)),
  B("Un arbre découpe l'échantillon en groupes, de façon à rendre les effets aussi différents que possible d'un groupe à l'autre. Une forêt fait la moyenne de centaines d'arbres.",
    t("Un arbre : des découpages qui séparent au mieux les effets", 'b', 44), t("Une forêt : la moyenne de centaines d'arbres", 'b', 44)),
  B("Pour rester honnête, chaque arbre utilise une moitié des données pour se construire, et l'autre moitié pour estimer les effets.",
    t("Arbres « honnêtes » : une moitié pour découper, l'autre pour estimer", 'g', 44)),
  B("Une correction s'impose ici. Le module communautaire de forêt aléatoire prédit un résultat : ce n'est pas une forêt causale. Depuis Stata 19, la commande native cate en fournit une.",
    t("rforest (SSC) : forêt de prédiction, non causale", 'r', 40), t("Stata 19 : cate, forêt aléatoire généralisée, en natif", 'g', 40, bold=True)),
]),
S("La commande, exécutée", [
  B("La commande estime un effet pour chaque ménage. On lui demande ici de former quatre groupes, selon l'effet prédit.",
    C(["cate aipw (rdt educ lsup dist i.femme) (credit), group(4) rseed(123)", "categraph histogram", "categraph iateplot educ"], 27)),
  B("Premier graphique : la répartition des effets individuels prédits. Second graphique : ces effets en fonction de l'éducation, avec leur intervalle de confiance.",
    I('23_iate_histogramme.png', 360, col='L'), I('23_iate_educ.png', 360, col='R')),
  B("La courbe monte légèrement avec l'éducation, mais la bande de confiance est très large. Prudence.",
    t("Pente légère, bande très large : indication fragile", 'r', 40, center=True)),
], split=0.5),
S("La forêt a-t-elle trouvé quelque chose ?", [
  B("Voici les effets moyens des quatre groupes. Si la forêt avait repéré une vraie hétérogénéité, ces effets seraient nettement ordonnés.",
    O(gates, 27, tag='g')),
  B("Ce n'est pas le cas : 266, 200, 182, puis 217. Aucun ordre net. Et le test d'égalité entre les groupes extrêmes donne une probabilité de 0,37.",
    hl('g', gates, 3, '266.4664'), hl('g', gates, 4, '199.7288', 'b'), hl('g', gates, 5, '182.4049', 'b'), hl('g', gates, 6, '217.2906'),
    C(["estat gatetest 1 4"], 27), t("Test d'égalité des groupes 1 et 4 : p = 0,37", 'r', 40)),
  B("La conclusion honnête : sur ces données, les effets individuels prédits sont surtout du bruit. L'effet moyen, 216, reste le résultat solide.",
    hl('g', gates, 7, '216.4727', 'g'), t("Hétérogénéité non établie ; effet moyen : 216", 'g', 42, bold=True)),
]),
S("Décrire les groupes, et rester prudent", [
  B("Une dernière commande compare les caractéristiques des groupes extrêmes. Ici, ils diffèrent d'une année d'éducation en moyenne.",
    C(["estat classification educ"], 27), O(cls, 25, tag='c'), hl('c', cls, 5, '1.037')),
  B("Mais attention : décrire des groupes dont les effets ne diffèrent pas significativement, c'est risquer de raconter une histoire sur du bruit.",
    t("Ne pas bâtir un récit sur des groupes que le test ne distingue pas", 'r', 42, bold=True)),
  B("Retenez enfin que ces forêts demandent de grands échantillons, et qu'elles reposent sur la même hypothèse d'identification que l'épisode 2. Hors de Stata, la référence est le module grf, sous R.",
    t("Grands échantillons  ·  même hypothèse que l'épisode 2  ·  sous R : grf", 'k', 40)),
]),
])
