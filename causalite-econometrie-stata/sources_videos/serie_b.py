# -*- coding: utf-8 -*-
"""Serie 'une methode, un episode' : episodes 8 a 14."""
from wb import *
from snips import grab, hl, raw
from logsnip import L as LOG
def t(x, c='k', s=44, **k): return T(x, s, c, **k)
def merge(lines):
    """Fusionne les lignes d'etiquette (NIE |) avec la ligne '(1 vs 0)' qui suit."""
    res = []; lab = None
    for l in lines:
        left = l.split('|')[0]
        if '|' in l and l.split('|', 1)[1].strip() == '' and left.strip():
            lab = left.strip(); continue
        if '(1 vs 0)' in l and lab:
            w = len(left); l = lab.ljust(w) + l[w:]; lab = None
        res.append(l)
    return res
EPS = {}

# ============================================================ 8
rd = grab(1919, ['Method', 'Conventional', 'Robust'], maxw=82, start='Treatment effect estimates')
fs = grab(1919, ['Method', 'Conventional'], maxw=82, start='First-stage estimates')[:3]
den = grab(1953, ['Method |', 'Robust |'])
EPS[8] = ("Régression sur discontinuité", "regression_discontinuite", [
S("Un seuil qui crée une expérience", [
  B("Bonjour. Beaucoup de programmes sont attribués selon une règle : un score, et un seuil. En dessous, on est éligible. Au-dessus, non.",
    t("Règle d'attribution : un score, un seuil", 'k', 50)),
  B("Cette règle crée une expérience naturelle. Un ménage juste sous le seuil et un ménage juste au-dessus sont presque identiques. Seule l'éligibilité les sépare.",
    t("Juste en dessous et juste au-dessus : des ménages presque identiques", 'g', 44)),
  B("Voici nos données. Chaque point est une moyenne de consommation, selon la distance au seuil. Au seuil, la courbe saute. Ce saut, c'est l'effet du programme.",
    I('14_rdplot.png', 430)),
  B("L'hypothèse est simple : sans le programme, la consommation aurait évolué sans rupture au passage du seuil.",
    t("Hypothèse : sans programme, aucune rupture au seuil", 'b', 44)),
]),
S("La base et le plan flou", [
  B("La base compte 5 000 ménages. Trois variables suffisent : le résultat, ici le logarithme de la consommation ; le score, centré sur le seuil ; et le transfert reçu.",
    t("lconso : résultat      z : score centré (seuil = 0)      transfert : 0 ou 1", 'b', 42)),
  B("Dans nos données, les éligibles ont un score négatif. On change donc son signe, pour les placer à droite du seuil.",
    C(["* Les eligibles sont a droite du seuil", "gen z = -score"], 32)),
  B("Attention : la règle n'est pas appliquée à la lettre. 85 % des éligibles reçoivent le transfert, et 10 % des non-éligibles aussi.",
    t("Transfert reçu : 85 % des éligibles, 10 % des non-éligibles", 'r', 46)),
  B("On parle alors de plan flou. L'éligibilité sert d'instrument pour le transfert, exactement comme dans l'épisode sur les variables instrumentales.",
    t("Plan flou : l'éligibilité est un instrument du transfert", 'g', 46, bold=True)),
]),
S("Estimer et lire", [
  B("Première commande, le graphique que nous venons de voir. Seconde commande, l'estimation, avec l'option fuzzy qui désigne le traitement réellement reçu.",
    C(["rdplot lconso z, c(0) p(2)", "rdrobust lconso z, c(0) fuzzy(transfert) bwselect(mserd) all"], 30)),
  B("La commande choisit elle-même la fenêtre autour du seuil : 0,56 de chaque côté. Elle garde 979 ménages à gauche et 1 134 à droite.",
    t("Fenêtre optimale : 0,56   →   979 + 1 134 ménages utilisés", 'b', 42)),
  B("Première étape : au seuil, la probabilité de recevoir le transfert saute de 76 points.",
    O(fs, 29, tag='f'), hl('f', fs, 2, '.7601', 'b')),
  B("Effet du transfert : 0,32 en logarithme. La consommation augmente donc d'un bon tiers.",
    O(rd, 29, tag='d'), hl('d', rd, 2, '.31623')),
  B("Pour l'inférence, lisez la ligne Robust : l'intervalle va de 0,21 à 0,43. Il contient la valeur vraie, 0,25.",
    hl('d', rd, 3, '.211093       .43332', 'b')),
]),
S("Trois contrôles de validité", [
  B("Premier contrôle : les ménages ont-ils pu manipuler leur score pour passer du bon côté ? Si oui, on verrait un amas juste après le seuil.",
    I('14_densite_manipulation.png', 420, col='L'), C(["rddensity z, c(0) plot"], 30, col='R'), O(den, 28, tag='n', col='R')),
  B("Le test de densité donne une probabilité de 0,35. Aucun signe de manipulation.",
    hl('n', den, 2, '0.3480', 'g')),
  B("Deuxième contrôle : une caractéristique fixée d'avance, comme la taille du ménage, ne doit pas sauter au seuil. Ici, le saut estimé est de 0,04 personne, non significatif.",
    C(["rdrobust taille z, c(0)"], 30, col='R'), t("Taille du ménage : saut de 0,04 (p = 0,72)", 'g', 38, col='R')),
  B("Troisième contrôle : faire varier la fenêtre. Avec 0,2, puis 0,4, puis 0,6, l'effet passe de 0,45 à 0,34, puis 0,32. Plus la fenêtre est étroite, plus l'estimation est imprécise.",
    I('cas_fenetre.png', 300, col='R')),
], split=0.5),
S("Ce qu'il faut retenir", [
  B("Trois points. L'effet est local : il vaut pour les ménages proches du seuil, et, dans un plan flou, pour ceux que l'éligibilité fait changer de statut.",
    t("1. Effet local : au voisinage du seuil seulement", 'k', 46)),
  B("Laissez la commande choisir la fenêtre, puis montrez que le résultat résiste à d'autres choix.",
    t("2. Fenêtre choisie par les données, puis test de robustesse", 'k', 46)),
  B("Enfin, commencez toujours par le graphique. Si le saut ne se voit pas à l'œil, méfiez-vous du chiffre.",
    t("3. Toujours commencer par le graphique", 'r', 48, bold=True)),
]),
])

# ============================================================ 9
did = grab(2884, ['Coefficient', '(1 vs 0)']); did[2] = did[2].replace('(1 vs 0) ', 'ATET     ')
pt = [l for l in raw(2918, 2922) if l.strip()]
ev = grab(3009, ['Exposure |', '  0 |', '  1 |', '  2 |', '  3 |', '  4 |', '  5 |'])
panel = ["       |  id   annee   cohorte   traite        y |",
         " 1204. | 121    2018      2019        0   1098.0 |",
         " 1205. | 121    2019      2019        1   1124.7 |",
         " 1206. | 121    2020      2019        1   1120.0 |"]
EPS[9] = ("Différence de différences", "difference_de_differences", [
S("Deux différences valent mieux qu'une", [
  B("Bonjour. Dans cet épisode, c'est le temps qui nous fournit la comparaison. On observe des unités traitées et des unités témoins, avant et après le programme.",
    t("Traités et témoins, observés avant et après", 'k', 50)),
  B("Comparer les traités avant et après ne suffit pas : tout évolue avec le temps. Comparer traités et témoins après ne suffit pas non plus : ils étaient différents dès le départ.",
    t("Avant / après : confondu avec la tendance générale", 'r', 42), t("Traités / témoins : confondu avec les écarts de départ", 'r', 42)),
  B("La solution : faire les deux différences. On retire de l'évolution des traités l'évolution des témoins.",
    M(r"\hat\tau \;=\; (\bar Y^{T}_{apr\grave{e}s}-\bar Y^{T}_{avant}) \;-\; (\bar Y^{C}_{apr\grave{e}s}-\bar Y^{C}_{avant})", 46, 'b')),
  B("L'hypothèse clé : sans le programme, les deux groupes auraient suivi des tendances parallèles.",
    t("Hypothèse : tendances parallèles en l'absence du programme", 'g', 46, bold=True)),
]),
S("La base : un panel en format long", [
  B("La base est un panel : 300 unités suivies pendant dix ans. Une ligne par unité et par année.",
    O(panel, 30, tag='p')),
  B("La variable cohorte indique l'année d'entrée dans le programme. La variable traite passe de zéro à un cette année-là, et reste à un ensuite.",
    hl('p', panel, 0, 'cohorte', 'b'), hl('p', panel, 0, 'traite')),
  B("Commençons par le cas simple : une seule date d'entrée. On garde la cohorte de 2019 et les unités jamais traitées.",
    C(["didregress (y) (traite) if inlist(cohorte, 0, 2019), ///", "    group(id) time(annee)"], 30)),
  B("La première parenthèse contient le résultat, la seconde le traitement. L'option group indique le niveau auquel les erreurs types sont groupées.",
    t("(résultat)  (traitement)   ·   group() : niveau de regroupement", 'b', 40)),
]),
S("Lire l'effet et tester l'hypothèse", [
  B("Voici le résultat. L'effet moyen sur les traités vaut 70. L'intervalle va de 63 à 78, et contient la valeur vraie, 77,5.",
    O(did, 30, tag='d'), hl('d', did, 2, '70.15372'), hl('d', did, 2, '62.53179    77.77565', 'b')),
  B("Les tendances étaient-elles parallèles avant le programme ? Une commande le teste.",
    C(["estat ptrends", "estat trendplots"], 30, col='L'), O(pt, 28, tag='t', col='L')),
  B("La probabilité vaut 0,14. On ne rejette pas le parallélisme.",
    hl('t', pt, len(pt) - 1, '0.1415', 'g')),
  B("Et le graphique confirme : avant le trait vertical, les deux courbes évoluent ensemble. Après, celle des traités décroche vers le haut.",
    I('16_tendances.png', 400, col='R')),
], split=0.42),
S("Quand les entrées sont échelonnées", [
  B("En pratique, les unités entrent rarement toutes en même temps. Ici, trois cohortes : 2019, 2020 et 2022. Et l'effet grandit avec les années.",
    t("Trois cohortes : 2019, 2020, 2022   ·   effet croissant avec la durée", 'k', 42)),
  B("Il faut alors un estimateur qui ne compare jamais une unité traitée à une autre déjà traitée. C'est le rôle de cette commande.",
    C(["xthdidregress ra (y) (traite), group(id)", "estat aggregation, dynamic graph"], 28, col='R')),
  B("Elle estime un effet par cohorte et par année, puis les regroupe selon la durée d'exposition. C'est l'étude d'événement.",
    I('16_evenement.png', 500, col='L')),
  B("À droite de zéro, l'effet monte de 33 la première année à 98 après cinq ans. À gauche, les coefficients restent proches de zéro. Un seul sur six s'en écarte, ce qui peut arriver par hasard.",
    t("Effet : 33 la 1re année → 98 après 5 ans", 'r', 38, col='R'), t("(valeurs vraies : 40 → 115)", 'gris', 34, col='R')),
], split=0.55),
S("Ce qu'il faut retenir", [
  B("Trois points à retenir. L'hypothèse de tendances parallèles ne se prouve pas. Le test porte sur le passé, pas sur ce qui se serait produit ensuite.",
    t("1. Le test des tendances porte sur le passé seulement", 'k', 46)),
  B("Groupez toujours les erreurs types au niveau où le traitement est décidé : le village, le district, et non le ménage.",
    t("2. Erreurs types groupées au niveau de la décision", 'k', 46)),
  B("Enfin, dès que les entrées sont échelonnées, abandonnez la régression classique à doubles effets fixes. L'épisode suivant montre pourquoi.",
    t("3. Entrées échelonnées  →  estimateur adapté", 'r', 48, bold=True)),
]),
])

# ============================================================ 10
bac = grab(3322, ['ATET decomposition summary', 'Treated vs never', 'Treated earlier', 'Treated later'])[:5]
wb_ = grab(3157, ['Coefficient', '(Treated vs Untreated)'], maxw=76)
lg = grab(3528, ['Exposure |', '  0 |', '  1 |', '  2 |', '  3 |', '  4 |'])
sw = grab(3714, ['effect   std. err.', '  1  |', '  2  |', '  3  |', '  4  |'])
tot = grab(3777, ['Effect', 'subv |'])
EPS[10] = ("Diagnostics et extensions de la différence de différences", "did_diagnostics_extensions", [
S("Le piège des doubles effets fixes", [
  B("Bonjour. L'épisode précédent s'est terminé sur un avertissement. Voyons-le de près. Sur notre panel à entrées échelonnées, estimons la régression classique à doubles effets fixes.",
    C(["xtdidregress (y) (traite), group(id) time(annee)"], 30)),
  B("Elle donne 55. Or l'effet moyen vrai est de 70. D'où vient cet écart ?",
    t("Doubles effets fixes : 55        Effet vrai : 70", 'r', 50, center=True)),
  B("Cette régression est une moyenne de nombreuses comparaisons deux à deux. Certaines sont saines. D'autres utilisent comme témoins des unités déjà traitées, dont l'effet continue de grandir.",
    t("Comparaison interdite : traités récents contre déjà traités", 'r', 44)),
  B("Une commande décompose l'estimation, comparaison par comparaison.",
    C(["estat bdecomp, graph"], 30)),
]),
S("La décomposition de Goodman-Bacon", [
  B("Le tableau donne, pour chaque type de comparaison, son estimation et son poids.",
    O(bac, 30, tag='b')),
  B("Les comparaisons aux unités jamais traitées sont saines. Elles pèsent 75 % et donnent 62.",
    hl('b', bac, 2, '62.170824              0.752688', 'g')),
  B("Regardez la dernière ligne : les unités traitées tard, comparées aux unités traitées tôt. Elles pèsent 11 % et donnent seulement 14. Ce sont elles qui tirent l'estimation vers le bas.",
    hl('b', bac, 4, '14.256008              0.107527')),
  B("Sur le graphique, ce sont les triangles gris, en bas à gauche. Si ces comparaisons pèsent lourd, changez d'estimateur.",
    I('18_decomposition_bacon.png', 400), t("Triangles gris : témoins déjà traités  →  biais", 'r', 40, center=True)),
]),
S("Peu de grappes : attention à l'inférence", [
  B("Deuxième difficulté, très fréquente : le programme touche peu de zones. Dans cet exemple du manuel, six comtés seulement, dont deux traités.",
    t("6 comtés, dont 2 traités : les erreurs types usuelles sont trop optimistes", 'k', 42)),
  B("Avec si peu de grappes, les erreurs types groupées habituelles ne sont plus fiables. Stata propose trois remèdes. Le premier : le bootstrap sauvage.",
    C(["didregress (outcome x i.b) (treated), group(county) time(year) ///", "    wildbootstrap(rseed(123) errorweight(webb))"], 27), O(wb_, 27, tag='w')),
  B("L'effet vaut moins 0,94, avec une probabilité de 0,02.",
    hl('w', wb_, 2, '-.9394987'), hl('w', wb_, 2, '0.020', 'b')),
  B("Les deux autres agrègent les données par comté et par période. Les trois méthodes s'accordent sur l'effet, mais pas sur la précision. Présentez-en au moins deux.",
    I('cas_grappes.png', 230)),
]),
S("Quand le résultat est binaire", [
  B("Troisième situation : le résultat est une variable oui ou non, par exemple adopter une technologie. Le modèle linéaire suppose des tendances parallèles sur les probabilités.",
    I('st_didnl.png', 420, col='L'), t("Résultat binaire : adopte = 0 ou 1", 'k', 40, col='R')),
  B("Mais une probabilité est bornée entre zéro et un. Si un groupe part de plus haut, sa progression ralentit mécaniquement. Le modèle linéaire prend ce ralentissement pour un effet négatif.",
    t("DID linéaire : jusqu'à −0,16 (en rouge)", 'r', 38, col='R')),
  B("La version logistique suppose des tendances parallèles sur l'indice, et non sur la probabilité. Elle retrouve l'effet vrai, autour de plus 0,05.",
    C(["xthdidlogit (adopte) (traite), ///", "    group(id)", "estat aggregation, dynamic"], 27, col='R'), t("DID logistique : +0,04 à +0,06 (en bleu)", 'b', 38, col='R')),
], split=0.52),
S("Quand le traitement s'allume et s'éteint", [
  B("Dernière situation : le traitement n'est pas définitif. Une subvention peut être accordée, puis retirée. Et son effet peut persister une année de plus.",
    t("Subvention accordée puis retirée, avec effet retardé", 'k', 44)),
  B("Une commande de Stata 19 traite ce cas. Elle compare les unités qui changent de statut à celles qui gardent leur statut initial.",
    C(["xtswitchdid (y) (subv), group(id) neffects(4)", "estat total"], 30), O(tot, 29, tag='o')),
  B("L'effet total par unité de traitement vaut 43,8, tout près de la valeur vraie, 45. La régression statique donnait 36,6 : elle ignore l'effet retardé.",
    hl('o', tot, 2, '43.79383'), t("Effet total : 43,8 (vrai : 45)   ·   régression statique : 36,6", 'r', 42)),
  B("Pour résumer cet épisode : quatre difficultés, quatre outils. La décomposition, l'inférence à peu de grappes, le modèle logistique, et le traitement réversible.",
    t("bdecomp  ·  wildbootstrap  ·  xthdidlogit  ·  xtswitchdid", 'b', 44, center=True)),
]),
])

# ============================================================ 11
i0 = next(i for i, l in enumerate(LOG) if 'Co_No' in l and 'Unit_Weight' in l)
wl = [LOG[i0], LOG[i0 + 1]] + [l for l in LOG[i0 + 2:i0 + 42] if '|' in l and l.split('|')[1].strip() not in ('0', '')]
k0 = min(len(l) - len(l.lstrip()) for l in wl if l.strip()); wl = [l[k0:].rstrip() for l in wl]
sd = grab(4077, ['ATT', 'traite |'])
smk = ["      |      state   year   cigsale   retprice |",
       "  1.  | California   1987      97.5      103.1 |",
       "  2.  | California   1988      90.1      117.9 |",
       "  3.  | California   1989      82.4      138.5 |"]
EPS[11] = ("Contrôle synthétique", "controle_synthetique", [
S("Une seule unité traitée", [
  B("Bonjour. Que faire quand le programme ne touche qu'une seule unité ? Un pays, une région, une filière ? Il n'y a pas de groupe traité, donc pas de moyenne à comparer.",
    t("Une seule unité traitée : un pays, une région, une filière", 'k', 48)),
  B("L'exemple classique : en 1989, la Californie adopte une grande loi antitabac. A-t-elle réduit la consommation de cigarettes ?",
    t("Californie, 1989 : loi antitabac. Effet sur les ventes de cigarettes ?", 'b', 44)),
  B("Aucun autre État ne ressemble assez à la Californie. L'idée est alors de fabriquer un témoin sur mesure : une moyenne pondérée d'autres États, qui reproduit la Californie d'avant 1989.",
    M(r"\hat Y_{1t}(0) \;=\; \sum_{j} w_j\, Y_{jt} \qquad w_j \geq 0,\ \ \sum_j w_j = 1", 46, 'b')),
  B("Si ce témoin synthétique suit bien la Californie pendant vingt ans avant la loi, on peut croire qu'il indique ce qu'elle serait devenue sans la loi.",
    t("Bon ajustement avant  →  contrefactuel crédible après", 'g', 46, bold=True)),
]),
S("La base et la commande", [
  B("La base est un panel d'États américains, de 1970 à 2000. Une ligne par État et par année : les ventes de cigarettes par habitant, et quelques déterminants, comme le prix.",
    C(["sysuse smoking, clear", "tsset state year"], 30), t("39 États × 31 années   ·   cigsale : paquets vendus par habitant", 'b', 40)),
  B("La commande demande le résultat, puis les variables à reproduire avant le traitement, dont les ventes passées à quelques dates.",
    C(["synth cigsale beer(1984(1)1988) lnincome retprice age15to24 ///", "      cigsale(1988) cigsale(1980) cigsale(1975), ///", "      trunit(3) trperiod(1989) xperiod(1980(1)1988) nested fig"], 28, tag='c')),
  B("Deux options sont essentielles : l'unité traitée, ici la Californie, qui porte le numéro 3, et l'année du traitement, 1989.",
    Hl('c', 2, 6, 30)),
]),
S("Les poids et l'effet", [
  B("La commande renvoie les poids. Sur 38 États disponibles, cinq seulement sont utilisés.",
    O(wl, 28, tag='w', col='L'), I('21_synth_californie.png', 520, col='R')),
  B("L'Utah pèse 34 %, le Nevada 24 %, le Montana 22 %, le Colorado 14 % et le Connecticut 6 %.",
    hl('w', wl, len(wl) - 1, wl[-1].split('|')[1].strip()), t("Le témoin est transparent : on sait de quoi il est fait", 'g', 36, col='L')),
  B("À droite, le résultat. Jusqu'en 1988, la Californie, en trait plein, et son témoin synthétique, en pointillé, sont presque confondus. L'écart moyen est inférieur à 2 paquets.",
    t("Avant 1989 : écart moyen de 1,8 paquet", 'b', 36, col='L')),
  B("Après 1989, les deux courbes se séparent. En 2000, la Californie consomme 24 paquets de moins par habitant que son témoin.",
    t("En 2000 : −24 paquets par habitant", 'r', 40, col='L', bold=True)),
], split=0.4),
S("Est-ce significatif ? Les placebos", [
  B("Avec une seule unité traitée, pas d'erreur type classique. On procède autrement : on applique la même méthode à chaque État témoin, comme si c'était lui qui avait adopté la loi.",
    C(["synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///", "      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///", "      trunit(3) trperiod(1989) gen_vars", "pval_graphs"], 26)),
  B("Si l'écart de la Californie est plus grand que presque tous ces écarts fictifs, il n'est pas dû au hasard.",
    I('21_synthrunner_pvaleurs_std.png', 400, col='L'), t("Chaque État témoin joue à son tour le rôle du traité", 'k', 38, col='R')),
  B("Le graphique donne, année après année, la proportion d'États fictifs qui font aussi bien que la Californie. Elle reste entre 0 et 3 %.",
    t("Probabilités standardisées : entre 0 et 0,03", 'r', 40, col='R')),
], split=0.5),
S("Plusieurs unités traitées", [
  B("Et si plusieurs unités sont traitées ? La même commande accepte une autre syntaxe. On crée une variable qui vaut un pour chaque unité traitée, à partir de sa date de traitement.",
    C(["generate byte D = (inlist(state,3,7,9) & year >= 1989)", "synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///",
       "      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///", "      d(D) xperiod(1980(1)1988) gen_vars"], 25, tag='m')),
  B("Chaque unité traitée reçoit son propre témoin synthétique. Les effets sont ensuite moyennés. Les dates peuvent même être différentes d'une unité à l'autre.",
    I('21_multi_memedate_effets_placebos.png', 330, col='L'), I('21_multi_memedate_moyennes.png', 330, col='R')),
  B("Précision importante : dans cette illustration, seule la Californie a réellement adopté une loi. Les deux autres traitements sont fictifs. L'exemple montre la mécanique, pas un effet réel.",
    t("Illustration : seule la Californie est réellement traitée", 'r', 40)),
], split=0.5),
S("Variante et précautions", [
  B("Une variante récente combine le contrôle synthétique et la différence de différences. Elle pondère à la fois les États et les années.",
    I('21_sdid.png', 340, col='L'), C(["gen byte traite = (state == 3 ///", "    & year >= 1989)", "sdid cigsale state year traite, ///", "    vce(placebo) reps(200) seed(123)"], 25, col='R'), O(sd, 22, tag='s', col='R')),
  B("Elle donne moins 15,6 paquets en moyenne après la loi. Le contrôle synthétique seul donne moins 19,6, et la différence de différences simple, moins 27,3.",
    hl('s', sd, 2, '-15.60383'), t("sdid : −15,6   ·   synthétique : −19,6   ·   DID : −27,3", 'b', 32, col='R')),
  B("Deux précautions. Il faut une longue période avant le traitement, et un bon ajustement sur cette période. Et les unités témoins ne doivent pas être touchées, même indirectement, par le programme.",
    t("Longue période avant  ·  témoins non contaminés", 'r', 36, col='R')),
], split=0.40),
])

# ============================================================ 12
sp1 = grab(4174, ['Coefficient', '1.traite |', '1.temoin_expose |', '_cons |'], maxw=84)
sp2 = grab(4196, ['Coefficient', 'niveau |', '  1  |', '  2  |', '1 1  |', '1 2  |', '_cons |'], maxw=84)
EPS[12] = ("Interférences et effets de débordement", "interferences_debordement", [
S("Quand les voisins en profitent aussi", [
  B("Bonjour. Toutes les méthodes vues jusqu'ici supposent une chose, sans le dire : le traitement d'un ménage n'a aucun effet sur les autres.",
    t("Hypothèse implicite : mon traitement n'affecte pas mes voisins", 'k', 46)),
  B("En agriculture, c'est souvent faux. Un ménage formé montre la technique à ses voisins. Une subvention change les prix du village. Les témoins du même village sont contaminés.",
    t("Apprentissage entre voisins  ·  prix locaux  ·  main-d'œuvre", 'b', 44)),
  B("La conséquence est grave. Si les témoins profitent eux aussi du programme, la comparaison traités contre témoins sous-estime l'effet.",
    t("Témoins contaminés  →  l'effet est sous-estimé", 'r', 48, bold=True)),
  B("La solution se prépare avant la collecte, par un plan d'expérience à deux niveaux.",
    t("Solution : un tirage au sort à deux niveaux", 'g', 46)),
]),
S("Le plan à deux niveaux", [
  B("Premier niveau : on tire au sort, pour chaque village, une intensité de traitement. Zéro, 25 %, ou 75 % des ménages.",
    t("Niveau 1 : chaque village reçoit une saturation de 0 %, 25 % ou 75 %", 'b', 42)),
  B("Second niveau : dans chaque village, on tire au sort les ménages traités, selon cette proportion.",
    t("Niveau 2 : dans le village, tirage des ménages traités", 'b', 42)),
  B("Voici le code qui construit ces données : 300 villages de 20 ménages.",
    C(["gen satur = cond(tirage < 1/3, 0, cond(tirage < 2/3, 0.25, 0.75))", "expand 20", "gen byte traite = runiform() < satur"], 28)),
  B("On obtient trois types de ménages : les traités ; les témoins exposés, non traités mais voisins de traités ; et les témoins purs, dans les villages sans aucun traité.",
    t("Traités   ·   témoins exposés   ·   témoins purs", 'g', 48, center=True)),
]),
S("Mesurer le débordement", [
  B("La première régression compare ces trois groupes. La référence, c'est le témoin pur.",
    C(["gen byte temoin_expose = (traite == 0 & satur > 0)", "regress rdt i.traite i.temoin_expose, vce(cluster village)"], 28), O(sp1, 28, tag='a')),
  B("Les témoins purs produisent 1 486 kilos par hectare. Les témoins exposés, 96 kilos de plus, sans avoir rien reçu. C'est l'effet de débordement.",
    hl('a', sp1, 4, '1486.139', 'g'), hl('a', sp1, 3, '96.04481')),
  B("Les traités gagnent 269 kilos par rapport aux témoins purs. Mais si on les avait comparés à leurs voisins, on n'aurait trouvé que 173. Plus d'un tiers de l'effet aurait disparu.",
    hl('a', sp1, 2, '269.3047', 'b'), t("269 contre témoins purs   ·   173 seulement contre voisins", 'r', 44)),
]),
S("L'effet dépend de la saturation", [
  B("La seconde régression distingue les deux intensités.",
    C(["regress rdt i.niveau 1.traite#1.niveau 1.traite#2.niveau, vce(cluster village)"], 26), O(sp2, 27, tag='b')),
  B("Les deux premières lignes donnent le débordement sur les non-traités : 64 kilos quand un quart du village est traité, 191 quand ce sont les trois quarts.",
    hl('b', sp2, 3, '63.61307'), hl('b', sp2, 4, '190.5785')),
  B("Les deux suivantes donnent l'écart entre traités et non-traités d'un même village : 181, puis seulement 86. Plus le village est saturé, plus les voisins rattrapent les traités.",
    hl('b', sp2, 6, '181.2606', 'b'), hl('b', sp2, 7, '86.49314', 'b')),
]),
S("Vue d'ensemble et précautions", [
  B("Ce graphique résume tout, par rapport aux témoins purs. En rouge, les non-traités. En bleu, les traités. Les losanges noirs sont les valeurs vraies.",
    I('st_debord.png', 500, col='L'), t("Écarts aux témoins purs", 'k', 40, col='R')),
  B("À 75 % de saturation, un ménage non traité gagne 191 kilos, et un ménage traité 277.",
    t("Saturation 75 % : non-traités +191, traités +277", 'r', 36, col='R')),
  B("Trois précautions. Gardez toujours des villages entièrement témoins. Groupez les erreurs types par village. Et prévoyez un grand nombre de villages : c'est lui qui fait la précision.",
    t("Des villages 100 % témoins", 'b', 36, col='R'), t("Erreurs types par village", 'b', 36, col='R'), t("Beaucoup de villages", 'b', 36, col='R')),
], split=0.58),
])

# ============================================================ 13
gate = grab(4357, ['Coefficient', 'GATE', '  0  |', '  1  |', '  2  |', '(1 vs 0)'], start='CATE model')
gate = [l.replace('GATE         |', 'GATE educ_g  |').replace('   (1 vs 0)  |', 'ATE (1 vs 0) |') for l in gate]
gt = [l for l in raw(4447, 4454) if l.strip()]
pr = grab(4457, ['Coefficient', 'educ |', 'lsup |', 'dist |'])
pol = grab(4635, ['Coefficient', 'cible  |'])
EPS[13] = ("Effets hétérogènes et ciblage", "effets_heterogenes_ciblage", [
S("Pour qui le programme fonctionne-t-il ?", [
  B("Bonjour. Jusqu'ici, nous avons cherché un effet moyen. Mais une moyenne peut cacher de grandes différences. Le crédit profite-t-il autant à tous les ménages ?",
    t("L'effet moyen peut cacher de grandes différences", 'k', 48)),
  B("La question est très concrète. Si l'on connaît les ménages qui en profitent le plus, on peut mieux cibler un budget limité.",
    t("Savoir pour qui  →  mieux cibler un budget limité", 'g', 46)),
  B("On cherche donc l'effet moyen conditionnel : l'effet du crédit pour les ménages qui ont un profil donné.",
    M(r"\tau(x) \;=\; E\,[\,Y_i(1)-Y_i(0)\ \mid\ X_i = x\,]", 54, 'b')),
  B("Stata 19 l'estime avec des outils d'apprentissage automatique : le lasso pour les modèles de base, et une forêt aléatoire pour les effets individuels.",
    t("Lasso (modèles de base)  +  forêt aléatoire (effets individuels)", 'b', 42)),
]),
S("Estimer des effets par groupe", [
  B("On forme d'abord trois groupes d'éducation. Puis on demande l'effet du crédit dans chacun.",
    C(["egen byte educ_g = cut(educ), at(0 3 5 30) icodes", "cate aipw (rdt educ lsup dist i.femme) (credit), group(educ_g) rseed(123)"], 26), O(gate, 27, tag='g')),
  B("Dans les deux premiers groupes, les moins éduqués, l'effet est de 188 et 180 kilos par hectare.",
    hl('g', gate, 3, '188.1051', 'b'), hl('g', gate, 4, '180.3048', 'b')),
  B("Dans le troisième, les plus éduqués, il atteint 273. L'effet moyen d'ensemble, 215, masquait donc un écart d'environ 90 kilos.",
    hl('g', gate, 5, '273.3229'), hl('g', gate, 6, '215.4118', 'g')),
]),
S("Cette différence est-elle réelle ?", [
  B("Prudence. En découpant un échantillon, on trouve toujours des différences. Il faut les tester.",
    C(["estat gatetest"], 30, col='L'), O(gt, 24, tag='t', col='L'), I('23_gate.png', 400, col='R')),
  B("Le test d'égalité des trois effets donne une probabilité de 0,083. L'indication est réelle, mais elle n'est pas significative au seuil de 5 %.",
    hl('t', gt, len(gt) - 1, '0.0828')),
  B("Sur le graphique, les intervalles de confiance se chevauchent largement. C'est le même message.",
    t("Intervalles larges : indication, non preuve", 'r', 38, col='L')),
], split=0.5),
S("Des effets individuels à la règle de ciblage", [
  B("On peut aussi projeter les effets individuels sur les caractéristiques. Chaque année d'éducation ajoute environ 20 kilos à l'effet du crédit.",
    C(["estat projection educ lsup dist"], 28), O(pr, 27, tag='p'), hl('p', pr, 2, '19.64128'), hl('p', pr, 2, '0.046', 'b')),
  B("Dernière étape, la plus utile pour un décideur : évaluer une règle d'attribution. Par exemple, réserver le crédit aux ménages qui ont au moins cinq années d'éducation.",
    C(["gen byte cible = educ >= 5", "estat policyeval cible"], 28), O(pol, 27, tag='v')),
  B("Avec cette règle, le rendement moyen attendu dans la population serait de 1 744 kilos, contre 1 647 si personne ne recevait de crédit.",
    hl('v', pol, 2, '1743.844'), t("Règle ciblée : 1 744     ·     aucun crédit : 1 647", 'g', 42)),
]),
S("Ce qu'il faut retenir", [
  B("Trois précautions. L'analyse de l'hétérogénéité est exploratoire. Annoncez vos groupes avant de regarder les résultats.",
    t("1. Définir les groupes à l'avance", 'k', 46)),
  B("Testez toujours les différences. Un écart de 90 kilos entre deux groupes peut ne pas être significatif, comme ici.",
    t("2. Tester les différences, pas seulement les afficher", 'k', 46)),
  B("Enfin, ces méthodes reposent sur la même hypothèse que la sélection sur observables. L'apprentissage automatique ne remplace pas une bonne stratégie d'identification.",
    t("3. L'apprentissage automatique ne remplace pas l'identification", 'r', 46, bold=True)),
]),
])

# ============================================================ 14
m1 = merge(grab(4661, ['Coefficient', 'NIE  ', 'NDE  ', 'TE  ', '(1 vs 0)']))
m2 = merge(grab(4709, ['Coefficient', 'NDE  ', 'NIE1  ', 'NIE2  ', 'TE  ', '(1 vs 0)']))
EPS[14] = ("Médiation causale", "mediation_causale", [
S("Par quel chemin l'effet passe-t-il ?", [
  B("Bonjour, et bienvenue dans ce dernier épisode. Nous savons mesurer un effet. Reste une question que tout bailleur finit par poser : par quel mécanisme le programme agit-il ?",
    t("Non plus : y a-t-il un effet ?  Mais : par quel chemin ?", 'k', 48)),
  B("Reprenons le bon de subvention. Il peut augmenter le rendement parce qu'il fait adopter les semences améliorées. C'est le chemin indirect, qui passe par un médiateur.",
    t("bon   →   adoption (médiateur)   →   rendement", 'b', 48, center=True)),
  B("Il peut aussi agir par d'autres voies. C'est le chemin direct.",
    t("bon   →   →   →   →   →   →   rendement", 'g', 48, center=True)),
  B("L'analyse de médiation décompose l'effet total en ces deux parts.",
    M(r"\mathrm{Effet\ total} \;=\; \mathrm{effet\ indirect\ (NIE)} \;+\; \mathrm{effet\ direct\ (NDE)}", 44, 'r')),
]),
S("La commande, et un résultat troublant", [
  B("La commande prend trois parenthèses : le modèle du résultat, le modèle du médiateur, puis le traitement.",
    C(["mediate (rdt educ lsup dist) (adopt educ lsup dist, logit) (bon)"], 28), O(m1, 27, tag='m')),
  B("L'effet total vaut 112 kilos. C'est correct : le bon est tiré au sort, et la valeur vraie est de 104.",
    hl('m', m1, 4, '111.7865', 'g')),
  B("Mais regardez la décomposition. L'effet indirect vaut 189, et l'effet direct, moins 78. Or, dans nos données, tout l'effet passe par l'adoption : l'effet direct vrai est nul.",
    hl('m', m1, 2, '189.4301'), hl('m', m1, 3, '-77.64359')),
  B("Que s'est-il passé ? Le bon est tiré au sort, mais pas l'adoption. Ce sont les ménages les plus habiles qui adoptent. Le médiateur est choisi, et la décomposition est biaisée.",
    t("Le traitement est tiré au sort, pas le médiateur  →  décomposition biaisée", 'r', 42, bold=True)),
]),
S("L'hypothèse qui fait tout", [
  B("C'est la leçon centrale de cet épisode. La médiation exige deux hypothèses. La première porte sur le traitement : il doit être comme tiré au sort.",
    t("Hypothèse 1 : le traitement est comme tiré au sort", 'b', 44)),
  B("La seconde est bien plus exigeante. À traitement et caractéristiques donnés, le médiateur doit lui aussi être comme tiré au sort.",
    t("Hypothèse 2 : le médiateur aussi, à caractéristiques données", 'r', 44)),
  B("Une expérience garantit la première, jamais la seconde. Il faut donc mesurer tout ce qui influence à la fois le médiateur et le résultat.",
    t("Une expérience garantit la première, jamais la seconde", 'k', 44)),
  B("Voyons maintenant un cas où cette hypothèse est vérifiée.",
    t("Cas suivant : hypothèse vérifiée, deux médiateurs", 'g', 44)),
]),
S("Deux médiateurs en parallèle", [
  B("Une formation agricole peut agir par deux canaux : de meilleures pratiques culturales, et un usage accru d'engrais. On ajoute simplement une parenthèse par médiateur.",
    C(["mediate (rdt x) (pratiques x) (engrais_std x) (formation)"], 28), O(m2, 26, tag='n')),
  B("L'effet direct vaut 95 kilos. Le premier effet indirect, celui de l'engrais, 30 kilos. Le second, celui des pratiques, 71 kilos.",
    hl('n', m2, 2, '94.83005', 'g'), hl('n', m2, 3, '30.40407', 'b'), hl('n', m2, 4, '71.48863', 'b')),
  B("L'effet total, 197, est bien la somme des trois. Et chaque part est proche de sa valeur vraie : 100, 32 et 75.",
    hl('n', m2, 5, '196.7227'), t("Valeurs vraies : direct 100  ·  engrais 32  ·  pratiques 75  ·  total 207", 'g', 38)),
]),
S("Vue d'ensemble, et fin de la série", [
  B("Ce graphique oppose les deux cas. À gauche, le médiateur choisi : l'estimation, en bleu, s'écarte de la valeur vraie, en vert. À droite, l'hypothèse est vérifiée : les deux coïncident.",
    I('cas_mediation.png', 420)),
  B("Retenez donc ceci : l'effet total est solide dès que le traitement est bien identifié. Sa décomposition demande une hypothèse de plus, qu'il faut défendre.",
    t("Effet total : solide.   Décomposition : une hypothèse de plus à défendre.", 'r', 42, bold=True)),
  B("Cette série s'achève ici. De l'expérimentation randomisée à la médiation, la démarche est restée la même : une question, une hypothèse, une commande, et une lecture prudente des résultats. Merci de l'avoir suivie.",
    t("Une question  ·  une hypothèse  ·  une commande  ·  une lecture prudente", 'b', 42, center=True)),
]),
])
