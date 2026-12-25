# -*- coding: utf-8 -*-
"""Episodes nouveaux : histoire et plan (H), appariement sur score de propension (P), IPW et IPWRA (W)."""
from wb import *
from snips import grab, hl, raw, pick
def t(x, c='k', s=44, **k): return T(x, s, c, **k)
def ne(**k): return T("Code vérifié sur la documentation ; pas encore exécuté sur nos données", 32, 'gris', **k)
def fr(an, qui, quoi, ep, c='k'): return T(f"{an}  ·  {qui}  ·  {quoi}   →   " + ("épisodes " if ' et ' in str(ep) else "épisode ") + str(ep), 37, c)
EPS = {}
import re as _re
def _lab(row): return _re.sub(r'^\s*0\s+\|', lambda m: 'Sans crédit'.rjust(len(m.group(0)) - 2) + ' |', row)

# ============================================================ H : histoire et plan
EPS['H'] = ("Histoire de l'inférence causale et plan de la série", "histoire_et_plan_de_la_serie", [
S("Une question vieille d'un siècle", [
  B("Bonjour, et bienvenue. Un programme agricole a-t-il vraiment augmenté les rendements ? Ou les bénéficiaires auraient-ils fait aussi bien sans lui ? Cette question, celle de la causalité, occupe les statisticiens et les économistes depuis un siècle.",
    t("Le programme a-t-il causé le résultat observé ?", 'k', 52)),
  B("La difficulté est toujours la même. On voit ce qu'un ménage a obtenu avec le programme. On ne verra jamais ce qu'il aurait obtenu sans.",
    t("On n'observe jamais les deux situations pour le même ménage", 'r', 46)),
  B("Chaque méthode de cette série est une réponse à cette difficulté : une façon de construire, de manière crédible, la situation que l'on n'observe pas.",
    t("Chaque méthode : une façon crédible de reconstruire ce qu'on ne voit pas", 'g', 44)),
  B("Cette vidéo d'ouverture pose d'abord deux idées fondatrices, puis raconte l'histoire des méthodes en trois périodes, et annonce les trente-deux épisodes. Leur numéro suit la chronologie.",
    t("1.  Les fondations : des années 1920 à 1983", 'b', 46, indent=120),
    t("2.  La révolution de la crédibilité : de 1985 à 2010", 'b', 46, indent=120),
    t("3.  La frontière récente : de 2018 à aujourd'hui", 'b', 46, indent=120)),
]),
S("Première idée : la cause commune (Reichenbach, 1956)", [
  B("Avant les méthodes, deux idées fondatrices. La première part d'un constat : une corrélation n'est pas une cause. Les ménages qui adoptent des semences améliorées ont de meilleurs rendements. Est-ce l'effet des semences ?",
    t("Adoption et rendement élevé vont ensemble. Est-ce une cause ?", 'k', 46)),
  B("En 1956, le philosophe Hans Reichenbach formule le principe de la cause commune. Si deux phénomènes sont corrélés, et qu'aucun ne cause l'autre, alors ils ont une cause commune.",
    t("1956  ·  Reichenbach  ·  le principe de la cause commune", 'b', 42),
    t("adoption    ←    sol fertile, savoir-faire    →    rendement", 'r', 48, center=True)),
  B("Cette cause commune a une propriété précise : dès qu'on en tient compte, la corrélation disparaît. À qualité de sol égale, adoption et rendement ne sont plus liés. On dit que la cause commune fait écran.",
    M(r"P(A \cap B \mid C) \;=\; P(A \mid C)\; P(B \mid C)", 50, 'b'), t("La cause commune C « fait écran » entre A et B", 'b', 40, center=True)),
  B("Reichenbach en tire une définition probabiliste de la causalité. Une cause augmente la probabilité de son effet, à condition qu'aucun autre facteur ne fasse écran entre les deux.",
    M(r"P(E \mid C) \;>\; P(E \mid \mathrm{non}\ C)", 50, 'g'), t("causalité probabiliste : la cause élève la probabilité de l'effet", 'g', 40, center=True)),
  B("Toute l'évaluation d'impact est déjà là. Les variables de contrôle, l'appariement, les effets fixes neutralisent les causes communes que l'on observe. Le tirage au sort, les instruments et les seuils contournent celles que l'on n'observe pas.",
    t("Causes communes observées : contrôles, appariement, effets fixes", 'k', 40),
    t("Causes communes inobservées : tirage au sort, instrument, seuil", 'k', 40)),
]),
S("Seconde idée : les résultats potentiels (Rubin, 1974)", [
  B("La seconde idée donne à la causalité une définition opérationnelle. En 1974, Donald Rubin généralise une notation que Neyman avait introduite en 1923 pour les expériences agricoles.",
    t("1974  ·  Rubin  ·  les résultats potentiels   (Neyman, 1923, pour les expériences)", 'b', 40)),
  B("Chaque ménage a deux résultats potentiels : son rendement s'il est traité, et son rendement s'il ne l'est pas. L'effet causal, pour ce ménage, est leur différence.",
    M(r"\tau_i \;=\; Y_i(1) \;-\; Y_i(0)", 58, 'b')),
  B("Mais on n'observe jamais que l'un des deux. L'autre, le contrefactuel, manque toujours. C'est le problème fondamental de l'inférence causale.",
    M(r"Y_i \;=\; D_i\,Y_i(1) \;+\; (1-D_i)\,Y_i(0)", 50, 'r'), t("Problème fondamental : un seul des deux résultats est observé", 'r', 42, center=True)),
  B("On renonce donc à l'effet individuel, pour viser un effet moyen. Et tout dépend alors du mécanisme d'affectation : la façon dont le traitement a été attribué.",
    M(r"ATE \;=\; E\,[\,Y(1) - Y(0)\,]", 50, 'b'), t("Tout dépend du mécanisme d'affectation du traitement", 'k', 42, center=True)),
  B("Les deux idées se rejoignent. Si le traitement est tiré au sort, aucune cause commune ne le relie aux résultats potentiels, et la simple différence de moyennes mesure l'effet. Sinon, il faut une méthode. C'est l'objet des trente-deux épisodes.",
    M(r"\left(Y(1),\,Y(0)\right) \;\perp\; D", 54, 'g'), t("Tirage au sort : aucune cause commune entre le traitement et les résultats potentiels", 'g', 40, center=True)),
]),
S("Les fondations : des années 1920 à 1983", [
  B("Tout commence dans les champs. Dans les années 1920, à la station agronomique de Rothamsted, Ronald Fisher tire au sort les parcelles qui recevront un engrais. Avec Neyman, il fonde l'expérimentation randomisée. C'est l'épisode 1.",
    fr("1923-1935", "Neyman, Fisher", "expérimentation randomisée", 1, 'b')),
  B("En 1928, Philip Wright cherche à estimer l'offre et la demande de produits agricoles. Il invente pour cela les variables instrumentales. Épisode 2.",
    fr("1928", "Wright", "variables instrumentales", 2, 'b')),
  B("Dans les années 1960, Mundlak utilise des données de panel d'exploitations agricoles pour éliminer l'effet du savoir-faire du producteur : ce sont les effets fixes. Épisode 3.",
    fr("1961", "Mundlak", "effets fixes sur données de panel", 3, 'b')),
  B("À la même époque, Thistlethwaite et Campbell étudient des bourses attribuées au-dessus d'un seuil de note. C'est la régression sur discontinuité. Épisode 4.",
    fr("1960", "Thistlethwaite et Campbell", "régression sur discontinuité", 4, 'b')),
  B("En 1979, Heckman montre comment corriger un échantillon sélectionné. Épisode 5. Et en 1983, Rosenbaum et Rubin introduisent le score de propension, qui permet d'apparier des individus comparables. Épisode 6.",
    fr("1976-1979", "Heckman", "sélection et traitement endogène", 5, 'b'),
    fr("1983", "Rosenbaum et Rubin", "appariement sur score de propension", 6, 'b')),
  B("Entre-temps, les deux idées que nous venons de voir ont donné un cadre à l'ensemble : la cause commune de Reichenbach, en 1956, et les résultats potentiels de Rubin, en 1974.",
    t("1956  ·  Reichenbach  ·  cause commune et causalité probabiliste", 'g', 38),
    t("1974  ·  Rubin  ·  le cadre des résultats potentiels", 'g', 38)),
]),
S("La révolution de la crédibilité : de 1985 à 2010 (1)", [
  B("En 1986, un article de LaLonde fait l'effet d'un choc. Il compare une vraie expérience aux méthodes statistiques de l'époque : celles-ci ne retrouvent pas le bon résultat. Les économistes exigent alors des stratégies d'identification plus crédibles.",
    t("1986  ·  LaLonde : les méthodes usuelles ne retrouvent pas le résultat de l'expérience", 'r', 38)),
  B("La différence de différences s'impose, avec les travaux d'Ashenfelter et Card, puis de Card et Krueger sur le salaire minimum. Épisode 7.",
    fr("1985-1994", "Ashenfelter, Card, Krueger", "différence de différences", 7)),
  B("En 1994, Robins et ses coauteurs développent la pondération par l'inverse de la probabilité, puis les estimateurs doublement robustes. Épisodes 8 et 9.",
    fr("1994", "Robins, Rotnitzky, Zhao", "pondération, puis double robustesse", "8 et 9")),
  B("La même année, Imbens et Angrist montrent ce que mesure vraiment une variable instrumentale : un effet local, celui des conformistes. Épisode 10.",
    fr("1994", "Imbens et Angrist", "effet local et conformistes", 10)),
  B("Manski, lui, propose de renoncer au chiffre unique quand les hypothèses sont fragiles, et de calculer des bornes. Épisode 11.",
    fr("1990", "Manski", "identification partielle et bornes", 11)),
  B("Deux modèles prolongent les travaux de Heckman : le changement de régime endogène, épisode 12, et les effets marginaux du traitement, épisode 13.",
    fr("1978-2004", "Lee, Maddala", "changement de régime endogène", 12),
    fr("1999-2005", "Heckman et Vytlacil", "effets marginaux du traitement", 13)),
]),
S("La révolution de la crédibilité : de 1985 à 2010 (2)", [
  B("En 2003, Abadie et Gardeazabal veulent mesurer le coût économique d'un conflit dans une seule région. Ils inventent le contrôle synthétique. Épisode 14.",
    fr("2003", "Abadie et Gardeazabal", "contrôle synthétique", 14)),
  B("Hirano et Imbens étendent le score de propension aux traitements continus, comme une dose d'engrais. Épisode 15.",
    fr("2004", "Hirano et Imbens", "traitement continu, dose-réponse", 15)),
  B("La discontinuité s'enrichit d'une variante, où la règle change de pente au lieu de sauter. Épisode 16.",
    fr("2010-2015", "Card, Lee, Pei, Weber", "discontinuité dans la pente", 16)),
  B("Athey et Imbens généralisent la différence de différences à des distributions entières. Épisode 17.",
    fr("2006", "Athey et Imbens", "changements dans les changements", 17)),
  B("Deux questions complètent le tableau. Que faire quand le traitement d'un ménage profite à ses voisins ? Épisode 18. Et par quel mécanisme un effet se produit-il ? Épisode 19.",
    fr("2008", "Hudgens et Halloran", "interférences et débordement", 18),
    fr("2010", "Imai, Keele, Yamamoto", "médiation causale", 19)),
  B("En 2010, Angrist et Pischke donnent un nom à ce mouvement : la révolution de la crédibilité.",
    t("2010  ·  Angrist et Pischke : « la révolution de la crédibilité »", 'g', 40)),
]),
S("La frontière récente : de 2018 à aujourd'hui (1)", [
  B("La période récente est marquée par deux mouvements. Le premier est la rencontre avec l'apprentissage automatique. En 2018, Chernozhukov et ses coauteurs montrent comment l'employer sans biaiser l'effet estimé. Épisode 20.",
    fr("2018", "Chernozhukov et coauteurs", "double apprentissage automatique", 20, 'b')),
  B("Athey, Wager et Tibshirani l'utilisent pour chercher à qui un programme profite le plus : ce sont les effets hétérogènes et les forêts causales. Épisodes 21 et 22.",
    fr("2018-2019", "Athey, Wager, Tibshirani", "effets hétérogènes, forêts causales", "21 et 22", 'b')),
  B("En parallèle, Oster, puis Cinelli et Hazlett, proposent de mesurer la solidité d'un résultat face à une variable omise. Épisode 23.",
    fr("2019-2020", "Oster ; Cinelli et Hazlett", "analyse de sensibilité", 23, 'b')),
  B("Le second mouvement est une remise en cause. En 2021, Goodman-Bacon montre que la différence de différences classique se trompe quand les unités entrent dans un programme à des dates différentes. Épisode 24.",
    fr("2021", "Goodman-Bacon", "diagnostic de la différence de différences", 24, 'r')),
  B("Quatre réponses suivent, presque en même temps. Chacune a son épisode, du numéro 25 au numéro 28.",
    fr("2021", "Callaway et Sant'Anna ; Sun et Abraham", "entrées échelonnées", "25 et 26", 'b'),
    fr("2020-2024", "de Chaisemartin et D'Haultfœuille ; Borusyak, Jaravel, Spiess", "réversibles, imputation", "27 et 28", 'b')),
]),
S("La frontière récente : de 2018 à aujourd'hui (2)", [
  B("Le contrôle synthétique se renouvelle lui aussi : il se combine à la différence de différences, épisode 29, il se corrige de son biais, épisode 30, et il se généralise par la complétion de matrices, épisode 31.",
    fr("2021", "Arkhangelsky et coauteurs", "différence de différences synthétique", 29, 'b'),
    fr("2021", "Ben-Michael, Feller, Rothstein", "contrôle synthétique augmenté", 30, 'b'),
    fr("2021", "Athey et coauteurs", "complétion de matrices", 31, 'b')),
  B("Enfin, en 2023, Rambachan et Roth apprennent à mesurer ce qu'il advient d'un résultat quand les tendances ne sont pas tout à fait parallèles. C'est le dernier épisode, le numéro 32.",
    fr("2023", "Rambachan et Roth", "sensibilité aux tendances parallèles", 32, 'b')),
  B("Cette histoire a été reconnue par trois prix Nobel d'économie : Heckman en 2000 ; Banerjee, Duflo et Kremer en 2019, pour l'approche expérimentale ; Card, Angrist et Imbens en 2021.",
    t("Prix Nobel :  2000 Heckman   ·   2019 Banerjee, Duflo, Kremer   ·   2021 Card, Angrist, Imbens", 'g', 36)),
]),
S("Comment suivre la série", [
  B("Tous les épisodes suivent le même chemin : la question, l'hypothèse, la forme des données, le code Stata, la lecture de la sortie, puis les pièges.",
    t("Question  →  hypothèse  →  données  →  code Stata  →  lecture  →  pièges", 'b', 42, center=True)),
  B("Les données sont simulées, pour que la valeur vraie soit connue. Et chaque épisode dit clairement si le code a été exécuté, ou s'il reste à valider.",
    t("Données simulées : la valeur vraie est connue", 'k', 40), t("Code exécuté, ou à valider : c'est toujours indiqué", 'k', 40)),
  B("Vous pouvez suivre la série dans l'ordre, ou aller droit à votre situation. Un tirage au sort est possible : épisode 1. Une règle à seuil : épisodes 4 et 16.",
    t("Tirage au sort possible  →  1          Règle à seuil  →  4, 16", 'g', 38)),
  B("Des caractéristiques observées expliquent le traitement : épisodes 6, 8, 9, 20 et 23. Le traitement est choisi, et vous disposez d'un instrument : épisodes 2, 10 et 13.",
    t("Caractéristiques observées  →  6, 8, 9, 20, 23          Instrument  →  2, 10, 13", 'g', 38)),
  B("Vous observez des traités et des témoins, avant et après : épisode 7, puis 24 à 28, et 32. Une seule unité est traitée : épisodes 14, et 29 à 31.",
    t("Avant et après, avec témoins  →  7, 24 à 28, 32          Une seule unité traitée  →  14, 29 à 31", 'g', 38)),
  B("Commençons par le commencement : le tirage au sort. Rendez-vous dans l'épisode 1.",
    t("Rendez-vous dans l'épisode 1", 'r', 50, bold=True, center=True)),
]),
])

# ============================================================ P : appariement sur score de propension
PCMD = "teffects psmatch (rdt) (credit educ lsup dist i.femme, logit), nneighbor(1) caliper(0.1)"
psh = pick(628, [3, 4, 5], 80)
psm = grab(628, ['Coefficient', '(1 vs 0)']); psm[2] = psm[2].replace('(1 vs 0) ', 'ATE      ')
nnm = grab(608, ['Coefficient', '(1 vs 0)']); nnm[2] = nnm[2].replace('(1 vs 0) ', 'ATE      ')
EPS['P'] = ("Appariement sur score de propension", "appariement_score_propension_psm", [
S("Comparer des ménages qui se ressemblent", [
  B("Bonjour. Dans cet épisode, le traitement est l'accès au crédit. Il n'est pas tiré au sort : les ménages plus éduqués, mieux dotés en terre et plus proches du marché l'obtiennent plus souvent.",
    t("Le crédit va plus souvent aux ménages éduqués, dotés en terre, proches du marché", 'k', 42)),
  B("La comparaison simple donne 267 kilos par hectare en faveur des bénéficiaires. L'effet vrai, connu parce que les données sont simulées, est de 199.",
    t("Comparaison naïve : +267        Effet vrai : +199", 'r', 50, center=True)),
  B("L'idée de l'appariement est très intuitive : pour chaque bénéficiaire, trouver un non-bénéficiaire qui lui ressemble, et comparer leurs rendements.",
    t("Pour chaque bénéficiaire, un non-bénéficiaire qui lui ressemble", 'g', 46)),
  B("Mais avec quatre ou cinq caractéristiques, les sosies parfaits deviennent rares. En 1983, Rosenbaum et Rubin montrent qu'il suffit d'apparier sur un seul nombre : la probabilité de recevoir le traitement, compte tenu des caractéristiques.",
    M(r"e(x) \;=\; P(\,D = 1 \mid X = x\,)", 54, 'b'), t("le score de propension", 'b', 42, center=True)),
]),
S("Deux hypothèses, quatre étapes", [
  B("La méthode repose sur deux hypothèses. La première : une fois les caractéristiques observées prises en compte, le crédit est comme tiré au sort. Aucun facteur caché n'intervient.",
    t("Hypothèse 1 : à caractéristiques égales, le crédit est comme tiré au sort", 'b', 42)),
  B("La seconde : pour chaque profil, on trouve à la fois des bénéficiaires et des non-bénéficiaires. C'est le recouvrement.",
    t("Hypothèse 2 : chaque profil compte des traités et des non-traités", 'b', 42)),
  B("La démarche tient en quatre étapes. Estimer le score, par un modèle logit. Vérifier le recouvrement. Apparier chaque ménage à son plus proche voisin de l'autre groupe. Puis comparer.",
    t("1. Estimer le score    2. Vérifier le recouvrement    3. Apparier    4. Comparer", 'g', 40)),
  B("Voici le recouvrement sur nos données. Les deux distributions du score, en bleu et en rouge, se superposent largement, entre 0,2 et 0,7. La condition est remplie.",
    I('st_observables.png', 330)),
]),
S("La commande et sa lecture", [
  B("Une seule commande réalise les quatre étapes. La première parenthèse contient le résultat. La seconde, le traitement, suivi des variables du score.",
    C([PCMD], 26, tag='c')),
  B("Deux options règlent l'appariement : le nombre de voisins, ici un seul, et l'écart maximal toléré entre deux scores, ici 0,1.",
    hl('c', [PCMD], 0, 'nneighbor(1) caliper(0.1)'), O(psh, 26, tag='h')),
  B("L'en-tête confirme que chaque ménage a trouvé exactement un voisin.",
    hl('h', psh, 0, psh[0].split('=')[-1].strip(), 'b')),
  B("L'effet moyen du crédit est estimé à 226 kilos par hectare. L'intervalle de confiance, de 182 à 269, contient la valeur vraie, 199.",
    O(psm, 28, tag='p'), hl('p', psm, 2, '225.5333'), hl('p', psm, 2, '182.1857    268.8809', 'b')),
  B("Remarquez la mention au-dessus des erreurs types. Elles suivent la méthode d'Abadie et Imbens, qui tient compte du fait que le score est lui-même estimé.",
    t("Erreurs types d'Abadie et Imbens : le score estimé est pris en compte", 'g', 40)),
]),
S("Variantes et vérifications", [
  B("On peut aussi apparier directement sur les caractéristiques, avec une correction du biais. Sur nos données, l'effet vaut alors 217.",
    C(["teffects nnmatch (rdt educ lsup dist i.femme) (credit), nneighbor(4) ///", "    biasadj(educ lsup dist) ematch(i.femme) vce(robust, nn(2))"], 25), O(nnm, 26, tag='n'), hl('n', nnm, 2, '216.8784')),
  B("Pour obtenir l'effet sur les seuls bénéficiaires, on ajoute l'option atet. Et après l'estimation, deux commandes contrôlent l'équilibre et le recouvrement.",
    C(["teffects psmatch (rdt) (credit educ lsup dist i.femme, logit), atet", "tebalance summarize", "teoverlap"], 25)),
  B("Beaucoup d'études utilisent un module communautaire plus ancien. Attention : ses erreurs types ne tiennent pas compte de l'estimation du score.",
    C(["ssc install psmatch2, replace", "psmatch2 credit educ lsup dist femme, outcome(rdt) neighbor(1) caliper(0.1) common ate logit", "pstest educ lsup dist femme, both"], 24), ne()),
]),
S("Ce qu'il faut retenir", [
  B("Quatre points à retenir. L'appariement n'équilibre que les caractéristiques observées. Un facteur caché, comme l'aptitude du producteur, reste une source de biais.",
    t("1. Seules les caractéristiques observées sont équilibrées", 'k', 44)),
  B("Si certains ménages n'ont aucun voisin dans la limite fixée, la commande s'arrête et propose de les repérer. Les écarter change la population pour laquelle l'effet est estimé.",
    t("2. Sans voisin proche : la population étudiée change", 'k', 44)),
  B("N'incluez dans le score que des variables antérieures au traitement. Une conséquence du crédit n'y a pas sa place.",
    t("3. Dans le score : uniquement des variables antérieures au traitement", 'k', 44)),
  B("Enfin, l'appariement écarte de l'information. Ici, son erreur type est de 22, contre 19 pour la pondération, que nous verrons dans l'épisode 8.",
    t("4. Moins précis que la pondération : erreur type de 22 contre 19 (épisode 8)", 'r', 44, bold=True)),
]),
])

# ============================================================ W : IPW et IPWRA
ipw = grab(534, ['Coefficient', '(1 vs 0)', '   0  |'])
ipw[2] = ipw[2].replace('(1 vs 0) ', 'ATE      '); ipw[3] = _lab(ipw[3])
ipwra = grab(582, ['Coefficient', '(1 vs 0)', '   0  |'])
ipwra[2] = ipwra[2].replace('(1 vs 0) ', 'ATET     '); ipwra[3] = _lab(ipwra[3])
teb = raw(661, 666, 66)
ovi = pick(672, [2, 3, 5, 6], 60)
trh = pick(720, [2, 3], 80)
EPS['W'] = ("Pondération par l'inverse de la probabilité : IPW et IPWRA", "ponderation_ipw_ipwra", [
S("Repondérer plutôt qu'apparier", [
  B("Bonjour. L'appariement de l'épisode 6 écarte les ménages qui ne trouvent pas de voisin. La pondération garde tout le monde, et donne à chacun un poids.",
    t("Garder tous les ménages, mais leur donner un poids", 'k', 48)),
  B("L'idée vient des sondages, avec les travaux de Horvitz et Thompson en 1952. Un individu qui avait peu de chances d'être enquêté représente beaucoup de monde : on lui donne un poids élevé.",
    t("Comme dans une enquête : faible probabilité de tirage, poids élevé", 'b', 44)),
  B("Ici, c'est la même logique. Un bénéficiaire qui avait peu de chances d'obtenir le crédit est rare. Il reçoit un poids élevé : l'inverse de son score de propension.",
    M(r"\mathrm{trait\acute{e}s} :\ \ w_i = \frac{1}{\hat e(X_i)} \qquad\qquad \mathrm{non\ trait\acute{e}s} :\ \ w_i = \frac{1}{1-\hat e(X_i)}", 58, 'b')),
  B("Une fois pondérés, les deux groupes ont les mêmes caractéristiques. Tout se passe comme si le crédit avait été tiré au sort.",
    t("Après pondération : deux groupes comparables", 'g', 46, bold=True)),
]),
S("La commande IPW et sa lecture", [
  B("La commande reprend la syntaxe de l'épisode précédent. La première parenthèse contient seulement le résultat. La seconde, le traitement et les variables du score.",
    C(["teffects ipw (rdt) (credit educ lsup dist i.femme, logit)"], 30), O(ipw, 30, tag='i')),
  B("L'effet moyen du crédit vaut 217 kilos par hectare. L'intervalle, de 180 à 254, contient la valeur vraie, 199.",
    hl('i', ipw, 2, '217.0337'), hl('i', ipw, 2, '179.587    254.4804', 'b')),
  B("La seconde ligne donne le rendement moyen que la population obtiendrait sans crédit : 1 647 kilos. Le crédit apporte donc environ 13 % de plus.",
    hl('i', ipw, 3, '1646.748', 'g'), t("Effet : +217, soit 13 % du rendement sans crédit (1 647)", 'g', 42)),
]),
S("Vérifier que les poids font leur travail", [
  B("Une pondération ne vaut que si elle équilibre réellement les deux groupes. Cette commande compare les écarts avant et après.",
    C(["tebalance summarize"], 28, col='L'), O(teb, 24, tag='t', col='L')),
  B("Avant pondération, les écarts atteignent 0,17 à 0,25 écart type. Après, ils sont tous inférieurs à 0,01.",
    hl('t', teb, 3, '.1748711'), hl('t', teb, 5, '-.2463757'), hl('t', teb, 3, '.0007858', 'g'), hl('t', teb, 5, '-.000456', 'g')),
  B("Un test global confirme cette lecture : la probabilité vaut 0,18, on ne rejette pas l'équilibre.",
    C(["tebalance overid"], 28, col='R'), O(ovi, 24, tag='o', col='R'), hl('o', ovi, 3, '0.1814', 'g')),
  B("Le graphique résume le tout : en rouge avant, en bleu après.",
    I('cas_equilibre.png', 250, col='R')),
], split=0.5),
S("Le danger des poids extrêmes", [
  B("La pondération a un point faible. Si un score est très proche de zéro ou de un, son inverse devient énorme. Quelques ménages peuvent alors dominer toute l'estimation.",
    t("Score proche de 0 ou de 1  →  poids énorme  →  estimation instable", 'r', 44, bold=True)),
  B("Une règle courante consiste à ne garder que les ménages dont le score est compris entre 0,1 et 0,9.",
    C(["logit credit educ lsup dist i.femme", "predict double ps, pr", "teffects aipw (rdt educ lsup dist i.femme) (credit educ lsup dist i.femme, logit) ///", "    if inrange(ps, 0.1, 0.9)"], 25), O(trh, 25, tag='h')),
  B("Sur nos données, cette règle n'écarte personne : les 4 000 ménages sont conservés. Les scores sont loin des extrêmes, et les poids restent raisonnables.",
    hl('h', trh, 0, '4,000', 'g'), t("Aucun ménage écarté : pas de score extrême ici", 'g', 42)),
]),
S("IPWRA : la pondération et la régression ensemble", [
  B("L'estimateur IPWRA, que l'on trouve parfois écrit IPWRE, ajoute une précaution. Il combine la pondération avec une régression du rendement sur les caractéristiques, estimée dans chaque groupe.",
    t("IPWRA (parfois noté IPWRE) : pondération + régression du résultat", 'b', 44)),
  B("Son intérêt : il reste valable si l'un des deux modèles est mal spécifié, celui du score ou celui du rendement. On dit qu'il est doublement robuste.",
    t("Valable si l'un des deux modèles est correct : double robustesse", 'g', 44)),
  B("La première parenthèse contient maintenant le rendement et ses déterminants. Ici, on demande l'effet sur les seuls bénéficiaires.",
    C(["teffects ipwra (rdt educ lsup dist i.femme) (credit educ lsup dist i.femme, logit), atet"], 26), O(ipwra, 28, tag='r')),
  B("L'effet du crédit sur les bénéficiaires vaut 220 kilos. Sans crédit, ces mêmes ménages auraient obtenu 1 674 kilos en moyenne.",
    hl('r', ipwra, 2, '219.7551'), hl('r', ipwra, 3, '1674.433', 'g')),
]),
S("Ce qu'il faut retenir", [
  B("Trois points à retenir. La pondération simple repose entièrement sur le modèle du score. Vérifiez toujours l'équilibre et la distribution des poids.",
    t("1. IPW : tout repose sur le score. Vérifier l'équilibre et les poids.", 'k', 44)),
  B("L'estimateur IPWRA offre une seconde protection. L'épisode suivant présente un autre estimateur doublement robuste, et compare tous les résultats.",
    t("2. IPWRA : une seconde protection (voir aussi l'épisode 9)", 'k', 44)),
  B("Enfin, aucune pondération ne corrige un facteur que l'on n'observe pas. L'épisode 23 montre comment mesurer cette fragilité.",
    t("3. Rien contre un facteur non observé  →  épisode 23", 'r', 44, bold=True)),
]),
])


# ============================================================ ESR : changement de regime endogene
EPS['ESR'] = ("Régression à changement de régime endogène (ESR)", "regression_changement_regime_endogene_esr", [
S("Deux régimes, deux résultats potentiels", [
  B("Bonjour. Cet épisode est consacré à la régression à changement de régime endogène, que la littérature désigne souvent par son sigle anglais : E, S, R.",
    t("ESR : endogenous switching regression", 'b', 48)),
  B("Le point de départ est familier. Les ménages qui adoptent des semences améliorées diffèrent des autres par leur aptitude, que l'on n'observe pas. Elle agit à la fois sur la décision d'adopter et sur le rendement : c'est une cause commune, au sens de Reichenbach.",
    t("adoption    ←    aptitude (inobservée)    →    rendement", 'r', 48, center=True), t("une cause commune que l'on n'observe pas", 'r', 40, center=True)),
  B("Le modèle de traitement endogène de l'épisode 5 corrige ce biais, mais il suppose que l'adoption ne fait que déplacer le rendement d'une constante. Or un adoptant ne valorise pas son éducation ou sa terre comme un non-adoptant.",
    t("Épisode 5 : un simple déplacement      Ici : toute la fonction de production change", 'k', 40)),
  B("On retrouve les deux résultats potentiels de Rubin : le rendement avec adoption, et le rendement sans. Chacun reçoit sa propre équation. Ce sont les deux régimes.",
    M(r"y_{1i} = x_i\beta_1 + \varepsilon_{1i}\ \ (\mathrm{avec\ adoption}) \qquad y_{0i} = x_i\beta_0 + \varepsilon_{0i}\ \ (\mathrm{sans\ adoption})", 40, 'b')),
]),
S("Trois équations, estimées ensemble", [
  B("Une troisième équation décrit le choix du régime. Elle contient au moins une variable qui influence l'adoption sans agir directement sur le rendement : ici, le bon de subvention.",
    M(r"D_i = 1 \ \ \mathrm{si}\ \ z_i\gamma + u_i > 0", 46, 'g'), t("z contient une variable exclue des équations de rendement : le bon", 'g', 40, center=True)),
  B("Les erreurs des trois équations suivent une loi normale, et peuvent être corrélées. C'est par ces deux corrélations que passe la cause commune.",
    M(r"\mathrm{corr}(u,\varepsilon_1) = \rho_1 \qquad\qquad \mathrm{corr}(u,\varepsilon_0) = \rho_0", 46, 'r')),
  B("Sur ce schéma, chaque régime a sa pente. Les traits pleins sont observés. Les pointillés sont les contrefactuels : ce que chaque groupe obtiendrait dans l'autre régime.",
    I('ill_esr.png', 440)),
  B("Les trois équations sont estimées ensemble, par maximum de vraisemblance. Ce modèle est très utilisé dans les études d'adoption en agriculture.",
    t("Estimation conjointe, par maximum de vraisemblance", 'k', 40, center=True)),
]),
S("La commande", [
  B("La commande est communautaire. Elle est ancienne : elle n'accepte pas la notation des variables catégorielles. Il faut donc fournir des indicatrices déjà construites.",
    C(["ssc install movestay, replace", "movestay rdt educ lsup dist femme, ///", "    select(adopt = bon educ lsup dist femme)"], 30), ne()),
  B("L'option select contient l'équation de sélection, avec la variable exclue du rendement.",
    t("select() : la sélection, avec une variable exclue du rendement (bon)", 'r', 42)),
  B("La sortie présente trois blocs de coefficients : un par régime, puis la sélection. Viennent ensuite les deux corrélations, et un test d'indépendance des équations.",
    t("Sortie : régime 1  ·  régime 2  ·  sélection  ·  corrélations  ·  test d'indépendance", 'b', 40)),
  B("Si une corrélation est significative, la sélection est bien endogène : estimer une régression séparée dans chaque groupe serait biaisé. Si aucune ne l'est, le modèle se ramène à deux régressions ordinaires.",
    t("Corrélation significative  →  sélection endogène", 'r', 42), t("Aucune corrélation  →  deux régressions ordinaires suffisent", 'g', 42)),
]),
S("Quatre espérances, deux effets", [
  B("Le modèle permet de calculer quatre rendements attendus. Deux sont observés : celui des adoptants dans leur régime, et celui des non-adoptants dans le leur.",
    t("(a)  Adoptants, avec adoption :   E[ y1 | D = 1 ]        observé", 'b', 40),
    t("(b)  Non-adoptants, sans adoption :   E[ y0 | D = 0 ]        observé", 'b', 40)),
  B("Deux sont contrefactuels : ce que les adoptants auraient obtenu sans adopter, et ce que les non-adoptants obtiendraient en adoptant.",
    t("(c)  Adoptants, sans adoption :   E[ y0 | D = 1 ]        contrefactuel", 'r', 40),
    t("(d)  Non-adoptants, avec adoption :   E[ y1 | D = 0 ]        contrefactuel", 'r', 40)),
  B("L'effet sur les adoptants est la différence entre a et c. L'effet sur les non-adoptants, la différence entre d et b.",
    M(r"\mathrm{effet\ sur\ les\ adoptants} = (a) - (c) \qquad\quad \mathrm{effet\ sur\ les\ non\ adoptants} = (d) - (b)", 38, 'g')),
  B("Après l'estimation, une commande fournit ces espérances pour chaque ménage. Il reste à faire les différences, puis les moyennes.",
    C(["mspredict y11, yc1_1", "mspredict y21, yc2_1", "gen double att_i = y11 - y21 if adopt == 1", "summarize att_i"], 28)),
  B("Comparer les deux effets est instructif. Si les adoptants gagnent plus que ne gagneraient les autres, ils se sont sélectionnés sur leur avantage.",
    t("Effet des adoptants > effet des autres  →  sélection sur l'avantage", 'k', 40)),
]),
S("Précautions", [
  B("Quatre précautions. Le modèle suppose des erreurs normales dans les trois équations. C'est une hypothèse forte, qui ne se teste pas facilement.",
    t("1. Normalité conjointe des trois erreurs", 'k', 44)),
  B("La variable d'exclusion doit être défendue, exactement comme un instrument. Un contrôle simple : elle ne doit pas expliquer le rendement des non-adoptants.",
    t("2. Variable d'exclusion : sans effet sur le rendement des non-adoptants", 'k', 44)),
  B("La convergence peut être difficile. En cas d'échec, simplifiez le modèle.",
    t("3. Convergence parfois difficile : simplifier", 'k', 44)),
  B("Enfin, ce modèle compare deux régimes. Pour un effet qui varie continûment avec la résistance au traitement, voyez les effets marginaux du traitement, objet du prochain épisode.",
    t("4. Effet variable selon la résistance au traitement  →  épisode 13", 'r', 44, bold=True)),
]),
])
