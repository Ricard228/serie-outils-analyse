# -*- coding: utf-8 -*-
"""Seconde partie de la serie : episodes 23 a 30."""
from wb import *
from snips import grab, hl, raw, pick
def t(x, c='k', s=44, **k): return T(x, s, c, **k)
def ne(**k): return T("Code vérifié sur la documentation ; pas encore exécuté sur nos données", 32, 'gris', **k)
EPS = {}

# ============================================================ 23
cs = pick(2759, [8, 9, 10, 13, 14, 15, 16], 80)
ev = grab(2806, ['Coefficient', 'Pre_avg', 'Post_avg', 'Tm1 |', 'Tp0 |', 'Tp1 |', 'Tp6 |'])
nat = pick(2381, [7, 8, 14, 20], 80)
EPS[23] = ("Différence de différences échelonnée : Callaway et Sant'Anna", "did_callaway_santanna", [
S("Une brique élémentaire : l'effet par cohorte et par date", [
  B("Bonjour. Quand les unités entrent dans un programme à des dates différentes, la régression classique mélange de bonnes et de mauvaises comparaisons. Nous l'avons vu dans l'épisode 24.",
    t("Entrées échelonnées : la régression classique mélange tout", 'k', 46)),
  B("Callaway et Sant'Anna proposent de tout décomposer. Pour chaque cohorte, c'est-à-dire chaque année d'entrée, et pour chaque date, on calcule une différence de différences simple.",
    M(r"ATT(g,t) \;=\; E[\,Y_t - Y_{g-1} \mid G = g\,] \;-\; E[\,Y_t - Y_{g-1} \mid \mathrm{t\acute{e}moins}\,]", 44, 'b')),
  B("La référence est toujours la dernière année avant l'entrée de la cohorte. Et les témoins sont des unités jamais traitées, ou pas encore traitées.",
    t("Référence : l'année précédant l'entrée", 'g', 42), t("Témoins : jamais traités, ou pas encore traités", 'g', 42)),
  B("Aucune unité déjà traitée ne sert de témoin. Ensuite seulement, on agrège ces briques, selon la question posée.",
    t("Jamais de témoin déjà traité, puis agrégation au choix", 'r', 44, bold=True)),
]),
S("La base et la commande", [
  B("Nous utilisons un jeu de données d'exemple, fictif, fourni avec Stata : 141 races de chiens suivies dix ans, et l'effet de la sortie d'un film sur les enregistrements de chiots.",
    C(["webuse akc, clear"], 28), t("141 races × 10 années   ·   registered : enregistrements   ·   movie : 0 ou 1", 'b', 38)),
  B("La commande communautaire demande une variable qui donne, pour chaque unité, son année d'entrée, et zéro pour les unités jamais traitées.",
    C(["bysort breed: egen g = min(cond(movie == 1, year, .))", "replace g = 0 if missing(g)", "csdid registered best, ivar(breed) time(year) gvar(g) method(dripw)"], 27)),
  B("Stata propose aussi une commande native, depuis la version 18, qui n'a pas besoin de cette variable : elle la déduit de l'indicatrice de traitement.",
    C(["xthdidregress aipw (registered best) (movie best), group(breed)"], 27)),
]),
S("Lire les briques, puis l'étude d'événement", [
  B("Voici un extrait de la sortie, pour la cohorte entrée en 2034. Chaque ligne compare deux années.",
    O(cs, 26, tag='c')),
  B("L'année de l'entrée, l'effet est de 701. Un an plus tard, 1 099. Puis 1 368. L'effet grandit.",
    hl('c', cs, 3, '701.1318'), hl('c', cs, 4, '1099.044', 'b'), hl('c', cs, 5, '1367.632', 'b')),
  B("Une commande regroupe ensuite toutes les cohortes selon le temps écoulé depuis l'entrée.",
    C(["estat event"], 27, col='L'), O(ev, 24, tag='e', col='R')),
  B("Avant l'entrée, la moyenne des écarts est proche de zéro : moins 29, non significatif. Après, l'effet moyen est de 2 309, et il passe de 1 434 la première année à 3 111 la septième.",
    hl('e', ev, 2, '-28.52656', 'g'), hl('e', ev, 3, '2308.6'), hl('e', ev, 5, '1434.409', 'b'), hl('e', ev, 7, '3110.97', 'b')),
], split=0.18),
S("Commande native, et précautions", [
  B("La commande native donne exactement les mêmes estimations : 1 434 la première année, 3 111 la septième. Les deux outils se valident mutuellement.",
    C(["xthdidregress ra (registered best) (movie), group(breed)", "estat aggregation, dynamic graph"], 25, col='R'), O(nat, 22, tag='n', col='R'),
    I('15_evenement_akc.png', 430, col='L'), hl('n', nat, 2, '1434.409', 'b'), hl('n', nat, 3, '3110.97', 'b')),
  B("Première précaution : un effet moyen dépend de la façon d'agréger. La même commande donne 2 093 en pondérant par cohorte et par date, contre 2 309 en moyenne simple des durées.",
    t("Effet « moyen » : 2 093 ou 2 309 selon l'agrégation", 'r', 36, col='R')),
  B("Seconde précaution : avant l'entrée, chaque coefficient compare une année à la précédente. Il ne se lit donc pas comme dans une étude d'événement classique.",
    t("Avant l'entrée : comparaisons d'une année à la précédente", 'r', 36, col='R')),
], split=0.46),
])

# ============================================================ 24
EPS[24] = ("Différence de différences échelonnée : Sun et Abraham", "did_sun_abraham", [
S("Le défaut de l'étude d'événement classique", [
  B("Bonjour. L'étude d'événement classique est une régression à effets fixes, avec une indicatrice pour chaque période avant et après l'entrée dans le programme.",
    t("Étude d'événement classique : une indicatrice par période relative", 'k', 44)),
  B("Sun et Abraham ont montré son défaut. Quand les effets diffèrent d'une cohorte à l'autre, le coefficient d'une période est contaminé par les effets d'autres périodes.",
    t("Effets différents selon les cohortes  →  coefficients contaminés", 'r', 46, bold=True)),
  B("Cette simulation l'illustre. Trois cohortes aux effets très différents. Les carrés rouges sont l'estimation classique. Regardez à gauche : elle affiche un écart de plus de 40, quatre périodes avant le traitement, alors que l'effet vrai est nul.",
    I('ill_event.png', 460)),
  B("Un lecteur conclurait, à tort, que les tendances n'étaient pas parallèles. Les ronds bleus, eux, suivent la courbe vraie.",
    t("Fausse alerte sur les tendances : l'estimateur est en cause, pas les données", 'b', 40)),
]),
S("La correction en trois étapes", [
  B("La correction tient en trois étapes. D'abord, estimer un effet pour chaque cohorte et chaque période relative, en interagissant les deux.",
    t("1. Un effet par cohorte et par période relative (interactions)", 'k', 44)),
  B("Ensuite, calculer la part de chaque cohorte parmi les unités observées à cette période relative.",
    t("2. La part de chaque cohorte à chaque période relative", 'k', 44)),
  B("Enfin, faire la moyenne des effets, pondérée par ces parts. Les poids sont alors connus, positifs, et interprétables.",
    t("3. Moyenne pondérée par ces parts : poids positifs et lisibles", 'g', 44)),
  B("Les témoins sont les unités jamais traitées ou, à défaut, la dernière cohorte traitée, à condition d'écarter les années où elle l'est.",
    t("Témoins : jamais traités, ou dernière cohorte (avant son entrée)", 'b', 42)),
]),
S("Préparer les variables et lancer la commande", [
  B("Il faut construire soi-même les indicatrices de période relative. On omet la période qui précède l'entrée : c'est la référence. Et l'on regroupe les périodes lointaines dans une seule indicatrice.",
    C(["gen rel = annee - cohorte if cohorte > 0", "forvalues k = 2/5 {", "    gen byte av`k' = (rel == -`k')", "}", "gen byte av6p = (rel <= -6)", "forvalues k = 0/5 {", "    gen byte ap`k' = (rel == `k')", "}"], 26)),
  B("Il faut aussi une variable de cohorte, manquante pour les jamais traités, et une indicatrice qui désigne le groupe témoin.",
    C(["gen first = cohorte if cohorte > 0", "gen byte jamais = (cohorte == 0)"], 27)),
  B("La commande ressemble alors à une régression à effets fixes : le résultat, les indicatrices, les effets fixes à absorber, et les deux variables de cohorte.",
    C(["eventstudyinteract y av* ap*, cohort(first) control_cohort(jamais) ///", "    absorb(i.id i.annee) vce(cluster id)"], 27), ne()),
]),
S("Lecture et précautions", [
  B("La sortie se lit comme une étude d'événement. Les coefficients d'avant l'entrée testent les tendances. Ceux d'après donnent l'effet, période par période.",
    t("Avant l'entrée : test des tendances     ·     après : effet par période", 'b', 42)),
  B("Première précaution : les périodes relatives que vous n'incluez pas sont supposées sans effet. Regroupez les périodes lointaines dans une indicatrice, plutôt que de les oublier.",
    t("1. Regrouper les périodes lointaines, ne pas les omettre", 'k', 44)),
  B("Seconde précaution : sans unité jamais traitée, les dernières années ne sont plus identifiées.",
    t("2. Sans jamais traités : dernières années non identifiées", 'k', 44)),
  B("Enfin, Stata propose en natif une approche voisine, celle de Wooldridge, que nous avons exécutée dans l'article.",
    C(["xthdidregress twfe (registered best) (movie), group(breed)"], 27)),
]),
])

# ============================================================ 25
sw = grab(3714, ['effect   std. err.', '  1  |', '  2  |', '  3  |', '  4  |'])
tot = grab(3777, ['Effect', 'subv |'])
st = grab(3676, ['Coefficient', '1.subv |'])
EPS[25] = ("Traitements réversibles : de Chaisemartin et D'Haultfœuille", "did_chaisemartin_dhaultfoeuille", [
S("Quand le traitement va et vient", [
  B("Bonjour. Les épisodes précédents supposaient un traitement définitif : une fois entré dans le programme, on y reste. La réalité est souvent différente.",
    t("Jusqu'ici : un traitement définitif", 'k', 46)),
  B("Une subvention est accordée, puis retirée. Un prix garanti change de niveau. Un crédit est renouvelé, ou non. Le traitement s'allume, s'éteint, ou varie en intensité.",
    t("En pratique : le traitement s'allume, s'éteint, change d'intensité", 'b', 46)),
  B("Les travaux de de Chaisemartin et D'Haultfœuille traitent ce cas. L'idée : comparer les unités dont le traitement change à celles qui avaient le même traitement au départ, et qui le conservent.",
    t("Comparer ceux qui changent à ceux qui gardent le même traitement de départ", 'g', 42, bold=True)),
  B("On mesure alors l'effet d'avoir quitté son traitement de départ depuis une, deux, trois périodes. Les effets retardés sont pris en compte.",
    t("Effet après 1, 2, 3 périodes : les effets retardés sont comptés", 'k', 42)),
]),
S("Les données et les deux commandes", [
  B("Nos données : 600 unités suivies huit périodes. La subvention commence à des dates variées et, pour la moitié des unités, s'arrête après deux périodes. Son effet dure une période de plus.",
    t("600 unités × 8 périodes   ·   la subvention peut s'arrêter   ·   effet retardé", 'b', 40)),
  B("La commande communautaire attend quatre variables, dans cet ordre : le résultat, l'unité, la période, le traitement.",
    C(["ssc install did_multiplegt_dyn, replace", "did_multiplegt_dyn y id t subv, effects(4) placebo(2) cluster(id)"], 27), ne()),
  B("StataNow propose désormais une commande native pour le même estimateur. C'est elle que nous avons exécutée.",
    C(["xtswitchdid (y) (subv), group(id) neffects(4)", "estat total"], 27)),
]),
S("Lire la sortie", [
  B("Voici les effets par durée d'exposition. Ils sont normalisés : rapportés à une unité de traitement.",
    O(sw, 28, tag='s')),
  B("Après une période, l'effet vaut 31. Il décroît ensuite, à mesure que certaines subventions s'arrêtent : 23, puis 13, puis 8.",
    hl('s', sw, 2, '31.30762'), hl('s', sw, 5, '8.173818', 'b')),
  B("L'effet total par unité de traitement, effets retardés compris, vaut 43,8. La valeur vraie est de 45.",
    O(tot, 28, tag='o'), hl('o', tot, 2, '43.79383')),
  B("La régression classique à effets fixes donnait 36,6. Elle ignore l'effet retardé, et sous-estime donc l'effet total.",
    C(["xtreg y i.subv i.t, fe vce(cluster id)"], 26), O(st, 26, tag='x'), hl('x', st, 2, '36.55916', 'b')),
]),
S("Vérifications et précautions", [
  B("Le graphique résume les effets par durée. La commande teste aussi les tendances avant le changement : ici, la probabilité vaut 0,17, on ne rejette pas le parallélisme.",
    I('20_evenement_simulation.png', 400, col='L'), C(["estat eventplot", "estat ptrends"], 27, col='R'), t("Test des tendances : p = 0,17", 'g', 38, col='R')),
  B("Première précaution : il faut, à chaque période, des unités qui conservent leur traitement de départ. Sans elles, aucune comparaison n'est possible.",
    t("Il faut des unités qui ne changent pas", 'r', 38, col='R')),
  B("Seconde précaution : quand les trajectoires sont très variées, l'effet moyen mélange des situations différentes. Une commande décrit ces trajectoires : consultez-la avant d'interpréter.",
    C(["estat paths"], 27, col='R'), t("Décrire les trajectoires avant d'interpréter", 'r', 38, col='R')),
], split=0.5),
])

# ============================================================ 26
EPS[26] = ("Différence de différences par imputation : Borusyak, Jaravel et Spiess", "did_imputation_borusyak", [
S("L'idée la plus simple de toutes", [
  B("Bonjour. Parmi les estimateurs récents, celui de Borusyak, Jaravel et Spiess est sans doute le plus facile à expliquer. Il tient en trois étapes.",
    t("Trois étapes, et rien d'autre", 'k', 48)),
  B("Première étape. On estime un modèle du résultat sans traitement, avec des effets fixes d'unité et de période, en n'utilisant que les observations non traitées.",
    t("1. Modèle à effets fixes, estimé sur les seules observations non traitées", 'b', 42)),
  B("Deuxième étape. Avec ce modèle, on prédit, pour chaque observation traitée, le résultat qu'elle aurait eu sans traitement. C'est l'imputation.",
    t("2. Imputer le résultat sans traitement de chaque observation traitée", 'b', 42)),
  B("Troisième étape. L'effet de chaque observation est la différence entre le résultat observé et le résultat imputé. Il ne reste qu'à faire les moyennes voulues.",
    M(r"\hat\tau_{it} \;=\; Y_{it} \;-\; \hat Y_{it}(0)", 54, 'r')),
]),
S("La commande", [
  B("Il faut une variable qui donne l'année d'entrée de chaque unité, et qui reste manquante pour les unités jamais traitées.",
    C(["gen first = cohorte if cohorte > 0"], 28)),
  B("La commande attend, dans l'ordre : le résultat, l'unité, la période, et cette année d'entrée. On précise les horizons voulus, et le nombre de coefficients d'avant l'entrée.",
    C(["ssc install did_imputation, replace", "did_imputation y id annee first, horizons(0/5) pretrends(3) autosample"], 27), ne()),
  B("Un module complémentaire trace l'étude d'événement à partir des résultats.",
    C(["ssc install event_plot, replace", "event_plot, default_look stub_lag(tau#) stub_lead(pre#) together"], 27)),
]),
S("Lire les résultats", [
  B("La sortie liste un coefficient par horizon : l'effet l'année de l'entrée, un an après, et ainsi de suite. Puis les coefficients d'avant l'entrée.",
    t("tau0, tau1, … : effet par horizon          pre1, pre2, … : avant l'entrée", 'b', 42)),
  B("Dans cette simulation, les triangles verts sont l'estimation par imputation. Ils suivent la courbe vraie, là où l'estimation classique, en rouge, s'en écarte.",
    I('ill_event.png', 450)),
  B("Un point technique utile : les coefficients d'avant l'entrée sont estimés à part, sur les seules observations non traitées. Le test des tendances n'est donc pas pollué par les effets du traitement.",
    t("Test des tendances estimé séparément, sur les non-traités", 'g', 42)),
]),
S("Précautions", [
  B("Trois précautions. Pour imputer, il faut des observations non traitées à la même période. Quand toutes les unités sont traitées, l'effet n'est plus identifié.",
    t("1. Plus d'unité non traitée  →  plus d'imputation possible", 'k', 44)),
  B("L'option autosample écarte automatiquement les observations concernées. Vérifiez combien sont exclues.",
    t("2. Avec autosample, vérifier le nombre d'observations exclues", 'k', 44)),
  B("Enfin, plus l'horizon est lointain, plus l'imputation repose sur le modèle. Les effets à long terme sont les moins sûrs.",
    t("3. Horizons lointains : estimation plus fragile", 'r', 44, bold=True)),
]),
])

# ============================================================ 27
sd = grab(4077, ['ATT', 'traite |'])
sc_ = grab(4100, ['traite |'], sep_after=None)
dd = grab(4119, ['traite |'], sep_after=None)
cmp_ = [sd[0], sd[1], sd[2].replace(' traite ', ' sdid   '), '      sc     |' + sc_[0].split('|', 1)[1], '      did    |' + dd[0].split('|', 1)[1]]
EPS[27] = ("Différence de différences synthétique", "did_synthetique", [
S("Le meilleur de deux méthodes", [
  B("Bonjour. Deux méthodes s'opposent quand peu d'unités sont traitées. La différence de différences donne le même poids à tous les témoins, et à toutes les années.",
    t("Différence de différences : tous les témoins, toutes les années, même poids", 'k', 42)),
  B("Le contrôle synthétique choisit des poids pour les témoins, mais il exige que le témoin reproduise le niveau même de l'unité traitée.",
    t("Contrôle synthétique : des poids, mais il faut reproduire le niveau", 'k', 42)),
  B("La différence de différences synthétique combine les deux. Elle pondère les témoins pour que leur tendance soit parallèle à celle de l'unité traitée, sans exiger le même niveau.",
    t("Poids sur les témoins : même tendance, niveau libre", 'g', 44)),
  B("Et elle pondère aussi les années, pour donner plus d'importance à celles qui ressemblent à la période traitée.",
    t("Poids sur les années : celles qui ressemblent à l'après", 'g', 44),
    M(r"\min\ \sum_{i,t}\ \left(Y_{it} - \mu - \alpha_i - \beta_t - \tau\,W_{it}\right)^2\ \hat\omega_i\ \hat\lambda_t", 44, 'b')),
]),
S("La commande, exécutée", [
  B("On reprend la loi antitabac de Californie. Il faut un panel complet, sans valeur manquante, et une indicatrice qui vaut un pour l'unité traitée, à partir de la date du traitement.",
    C(["sysuse smoking, clear", "gen byte traite = (state == 3 & year >= 1989)"], 28)),
  B("La commande attend le résultat, l'unité, la période et le traitement. Avec une seule unité traitée, l'inférence se fait par placebos.",
    C(["sdid cigsale state year traite, vce(placebo) reps(200) seed(123) graph"], 28)),
  B("Le graphique montre les deux trajectoires. En bas, la zone grise indique les années qui reçoivent du poids : ce sont les dernières avant la loi.",
    I('21_sdid.png', 400)),
]),
S("Lire et comparer", [
  B("La même commande estime aussi les deux méthodes d'origine. Les trois résultats, exécutés, sont réunis ici.",
    C(["sdid cigsale state year traite, method(sc)  vce(placebo) reps(200) seed(123)", "sdid cigsale state year traite, method(did) vce(placebo) reps(200) seed(123)"], 25), O(cmp_, 26, tag='c')),
  B("La différence de différences synthétique donne moins 15,6 paquets par habitant. Le contrôle synthétique, moins 19,6. La différence de différences simple, moins 27,3.",
    hl('c', cmp_, 2, '-15.60383'), hl('c', cmp_, 3, '-19.61966', 'b'), hl('c', cmp_, 4, '-27.34911', 'b')),
  B("L'écart entre les trois vient des tendances : avant la loi, les ventes baissaient déjà plus vite en Californie. La méthode simple attribue cette baisse à la loi.",
    t("La méthode simple attribue à la loi une baisse déjà engagée", 'r', 42)),
  B("Regardez aussi l'incertitude. L'erreur type est de 10, et l'intervalle va de moins 36 à plus 5. Avec une seule unité traitée, la prudence s'impose.",
    hl('c', cmp_, 2, '-35.77611     4.56845', 'g')),
]),
S("Précautions", [
  B("Trois précautions. Avec une seule unité traitée, seule l'inférence par placebos est possible. Elle suppose que les témoins ont la même variabilité que l'unité traitée.",
    t("1. Une unité traitée : placebos seulement", 'k', 46)),
  B("Avec plusieurs unités traitées, préférez le rééchantillonnage, ou le jackknife. La commande accepte aussi des entrées échelonnées.",
    t("2. Plusieurs unités traitées : bootstrap ou jackknife", 'k', 46)),
  B("Enfin, le panel doit être complet. Une seule valeur manquante suffit à arrêter la commande.",
    t("3. Panel complet, sans valeur manquante", 'r', 46, bold=True)),
]),
])

# ============================================================ 28
EPS[28] = ("Contrôle synthétique augmenté", "controle_synthetique_augmente", [
S("Quand le témoin synthétique ne colle pas", [
  B("Bonjour. Le contrôle synthétique de l'épisode 14 repose sur une condition : le témoin doit bien reproduire l'unité traitée avant le traitement.",
    t("Condition du contrôle synthétique : un bon ajustement avant", 'k', 46)),
  B("Or les poids sont positifs, et leur somme vaut un. Si l'unité traitée est plus extrême que tous les témoins, aucune combinaison ne peut la reproduire.",
    t("Unité traitée plus extrême que tous les témoins  →  ajustement impossible", 'r', 44)),
  B("Cette simulation le montre. Le témoin classique, en rouge, décroche avant même le traitement. Après, il sous-estime ce que l'unité serait devenue, en pointillé vert.",
    I('ill_ascm.png', 430)),
  B("La version augmentée, en bleu, reste proche de cette trajectoire. Voyons comment.",
    t("En bleu : la version augmentée", 'b', 44)),
]),
S("Le principe de la correction", [
  B("L'idée, due à Ben-Michael, Feller et Rothstein : estimer le biais du témoin classique à l'aide d'un modèle de prédiction, puis le retrancher.",
    M(r"\hat Y^{\,aug} \;=\; \sum_j w_j Y_j \;+\; \left(\hat m(X_1) - \sum_j w_j\,\hat m(X_j)\right)", 44, 'b')),
  B("Le premier terme est le contrôle synthétique habituel. Le second corrige l'écart qui subsiste entre l'unité traitée et son témoin, sur les variables d'avant le traitement.",
    t("Témoin classique  +  correction de l'écart restant", 'g', 46)),
  B("Le modèle de prédiction est en général une régression pénalisée. La correction revient à autoriser des poids légèrement négatifs, donc une extrapolation, mais de façon contrôlée.",
    t("Régression pénalisée : une extrapolation limitée et assumée", 'k', 44)),
]),
S("Les outils", [
  B("La référence est un module du logiciel R. On peut l'appeler depuis Stata, à condition d'avoir installé R et le module de liaison.",
    C(["rcall: library(augsynth); ///", "    augsynth(cigsale ~ traite, state, year, data, progfunc = \"Ridge\", scm = TRUE)"], 25)),
  B("Sous Stata, un module communautaire reprend la commande de l'épisode 14 et lui ajoute une option de correction du biais.",
    C(["ssc install allsynth, replace all", "allsynth cigsale beer(1984(1)1988) lnincome retprice age15to24 ///", "    cigsale(1988) cigsale(1980) cigsale(1975), trunit(3) trperiod(1989) ///",
       "    xperiod(1980(1)1988) nested bcorrect(merge ridge) ///", "    gapfigure(classic bcorrect) keep(ascm_californie) replace"], 25), ne()),
  B("Ce module a besoin de trois autres : la commande de contrôle synthétique, et deux utilitaires. L'installation avec l'option all les signale.",
    t("Dépendances : synth, distinct, elasticregress", 'r', 40)),
]),
S("Lecture et précautions", [
  B("Le résultat se lit en comparant deux courbes d'écart : la classique, et la corrigée. Si elles se superposent, le contrôle synthétique simple suffisait.",
    t("Courbes classique et corrigée superposées  →  le classique suffisait", 'g', 44)),
  B("Pour la Californie, l'ajustement classique était déjà bon : l'écart moyen avant la loi est inférieur à deux paquets. On s'attend donc à une correction faible. La validation le dira.",
    t("Californie : ajustement classique déjà bon (écart moyen de 1,8 paquet)", 'b', 42)),
  B("Deux précautions. La correction extrapole : plus elle est forte, plus le résultat dépend du modèle. Et elle ne remplace pas une longue période d'observation avant le traitement.",
    t("Forte correction = forte dépendance au modèle", 'r', 44, bold=True)),
]),
])

# ============================================================ 29
EPS[29] = ("Complétion de matrices", "completion_de_matrices", [
S("Un panel vu comme un tableau à trous", [
  B("Bonjour. Voici une autre façon de regarder un panel. On range les résultats dans un tableau : une ligne par unité, une colonne par période.",
    I('ill_mc.png', 470, col='L'), t("Lignes : unités     colonnes : périodes", 'k', 38, col='R')),
  B("On s'intéresse au résultat sans traitement. Pour les cases traitées, il est inconnu : ce sont les points d'interrogation.",
    t("Cases traitées : résultat sans traitement inconnu", 'r', 38, col='R')),
  B("Estimer l'effet du programme revient alors à remplir ces cases. C'est un problème de valeurs manquantes.",
    t("Estimer l'effet = compléter le tableau", 'g', 40, col='R', bold=True)),
  B("Cette idée, proposée par Athey et ses coauteurs, vient des systèmes de recommandation : prédire la note qu'un spectateur donnerait à un film qu'il n'a pas vu.",
    t("Même problème que la recommandation de films", 'b', 38, col='R')),
], split=0.56),
S("L'hypothèse : peu de facteurs cachés", [
  B("Pour remplir le tableau, on suppose qu'il a une structure simple : quelques facteurs communs dans le temps, auxquels chaque unité réagit plus ou moins.",
    M(r"Y_{it}(0) \;=\; \alpha_i + \lambda_t + \sum_{r} \gamma_{ir}\, f_{rt} + \varepsilon_{it}", 48, 'b')),
  B("Les effets fixes habituels en sont un cas particulier. Le contrôle synthétique aussi. La méthode les généralise tous les deux.",
    t("Généralise à la fois les effets fixes et le contrôle synthétique", 'g', 44)),
  B("Le nombre de facteurs n'est pas fixé à l'avance. Une pénalité limite la complexité du tableau, et son intensité est choisie par validation croisée.",
    t("Une pénalité règle la complexité ; elle est choisie par validation croisée", 'k', 42)),
]),
S("La commande", [
  B("Le module s'installe depuis le dépôt de ses auteurs, et non depuis l'archive habituelle. Il s'appuie sur un autre module, qu'il faut installer d'abord.",
    C(["ssc install reghdfe, replace", "net install fect, ///", "    from(https://raw.githubusercontent.com/xuyiqing/fect_stata/master/) replace"], 26)),
  B("On indique le résultat, le traitement, l'unité, la période, et la méthode. En donnant plusieurs valeurs de la pénalité, on laisse la commande choisir la meilleure.",
    C(["fect y, treat(traite) unit(id) time(annee) method(\"mc\") ///", "    lambda(0.001 0.004 0.016) se nboots(200)"], 27), ne()),
  B("La sortie donne l'effet moyen sur les traités, et un graphique des effets selon le temps écoulé depuis le traitement, avec le nombre d'unités traitées à chaque période.",
    t("Sortie : effet moyen sur les traités, et effets par période relative", 'b', 42)),
]),
S("Tests et précautions", [
  B("La commande propose deux tests. Un test placebo : on fait comme si le traitement commençait quelques périodes plus tôt, et on vérifie qu'aucun effet n'apparaît.",
    C(["fect y, treat(traite) unit(id) time(annee) method(\"mc\") lambda(0.004) ///", "    se nboots(200) placeboTest"], 26)),
  B("Et un test d'équivalence, qui vérifie que les écarts d'avant le traitement restent dans une marge étroite autour de zéro.",
    t("Test placebo   ·   test d'équivalence avant le traitement", 'g', 42)),
  B("Trois précautions. Il faut assez de périodes avant le traitement. Le calcul peut être long. Et le résultat est moins transparent qu'un contrôle synthétique : on ne voit pas de quels témoins il est fait.",
    t("Assez de périodes avant  ·  calcul long  ·  moins transparent", 'r', 42, bold=True)),
]),
])

# ============================================================ 30
ev2 = grab(2806, ['Coefficient', 'Pre_avg', 'Post_avg', 'Tm5 |', 'Tm1 |', 'Tp0 |', 'Tp6 |'])
EPS[30] = ("Sensibilité aux tendances parallèles", "sensibilite_tendances_paralleles", [
S("Un test rassurant ne prouve rien", [
  B("Bonjour, et bienvenue dans ce dernier épisode. Toute la famille des différences de différences repose sur les tendances parallèles. Et l'on se rassure, en général, par un test sur la période d'avant.",
    t("Usage courant : tester les tendances avant le traitement", 'k', 46)),
  B("Ce test a deux faiblesses. Il manque souvent de puissance : ne pas rejeter ne prouve pas que les tendances sont parallèles.",
    t("1. Ne pas rejeter n'est pas prouver", 'r', 46)),
  B("Et ne publier que les études qui passent le test introduit lui-même un biais.",
    t("2. Ne retenir que les tests réussis biaise les résultats", 'r', 46)),
  B("Rambachan et Roth proposent de changer de question. Non plus : les tendances sont-elles parallèles ? Mais : de combien peuvent-elles s'écarter avant que ma conclusion ne tombe ?",
    t("De combien les tendances peuvent-elles s'écarter sans renverser la conclusion ?", 'g', 42, bold=True)),
]),
S("Deux façons de borner l'écart", [
  B("Il faut dire ce qu'est un écart plausible. Première façon, la plus intuitive : l'écart après le traitement ne dépasse pas un certain multiple du plus grand écart observé avant.",
    t("Grandeurs relatives : écart après  ≤  M × plus grand écart avant", 'b', 44)),
  B("Avec un multiple égal à un, on suppose que la période traitée ne se comporte pas plus mal que la pire des périodes précédentes.",
    t("M = 1 : pas pire que la pire période d'avant", 'k', 42)),
  B("Seconde façon : on suppose que la différence de tendance évolue régulièrement, et que sa pente ne change que peu d'une période à l'autre.",
    t("Régularité : la pente de l'écart change peu d'une période à l'autre", 'b', 44)),
  B("Pour chaque valeur de la borne, la méthode calcule un intervalle de confiance qui reste valide malgré l'écart.",
    I('ill_honest.png', 430)),
]),
S("La commande", [
  B("La commande s'emploie après une étude d'événement. Reprenons celle de l'épisode 25. On enregistre d'abord ses résultats.",
    C(["ssc install honestdid, replace", "csdid registered best, ivar(breed) time(year) gvar(g) method(dripw)", "estat event, estore(cs)", "estimates restore cs"], 26)),
  B("Point délicat : on désigne les coefficients par leur position, et non par leur année. Dans notre sortie, les deux premières lignes sont des moyennes. Les cinq coefficients d'avant occupent donc les positions 3 à 7, et ceux d'après, les positions 8 à 14.",
    O(ev2, 24, tag='e'), hl('e', ev2, 4, 'Tm5', 'b'), hl('e', ev2, 5, 'Tm1', 'b'), hl('e', ev2, 6, 'Tp0'), hl('e', ev2, 7, 'Tp6')),
  B("On indique ces positions, puis les valeurs du multiple à examiner.",
    C(["honestdid, pre(3/7) post(8/14) mvec(0.5(0.5)2) coefplot"], 27), ne()),
]),
S("Lecture, précautions, et fin de la série", [
  B("La sortie donne, pour chaque valeur du multiple, les bornes de l'intervalle robuste. On cherche la valeur de rupture : le plus grand multiple pour lequel l'intervalle exclut encore zéro.",
    t("Valeur de rupture : le plus grand M pour lequel l'effet reste significatif", 'r', 42, bold=True)),
  B("Une valeur de rupture de 2 se lit ainsi : la conclusion tient tant que l'écart après le traitement ne dépasse pas le double du pire écart d'avant. Au lecteur de juger si c'est plausible.",
    t("Rupture à 2 : la conclusion tient jusqu'au double du pire écart d'avant", 'b', 42)),
  B("Deux précautions. Par défaut, l'analyse porte sur le premier effet après le traitement : une option permet de viser une moyenne. Et la méthode ne corrige rien : elle mesure la solidité du résultat.",
    t("Par défaut : premier effet après le traitement   ·   mesure, ne corrige pas", 'k', 40)),
  B("Cette série s'achève ici. Trente-deux épisodes, du tirage au sort aux méthodes les plus récentes, et une même discipline : dire l'hypothèse, montrer le code, lire le résultat, et en mesurer la fragilité. Merci de l'avoir suivie.",
    t("Dire l'hypothèse  ·  montrer le code  ·  lire le résultat  ·  mesurer sa fragilité", 'g', 40, center=True)),
]),
])
