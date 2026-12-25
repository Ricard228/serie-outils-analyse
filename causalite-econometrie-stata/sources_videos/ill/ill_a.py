# -*- coding: utf-8 -*-
"""Scenes dessinees 'L'idee en image' : ouverture et episodes 1 a 11. Schemas de principe, sans valeur estimee."""
import sys, math
sys.path.insert(0, '/home/claude/video')
import numpy as np
from wb import S, B
from draw import Canvas
TI = "L'idée en image"
def L3(h=820):
    cv = Canvas(h); return cv.layer(), cv.layer(), cv.layer()
def mid(a, b, t=.5): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

# ---------------------------------------------------------------- 00 : cause commune, resultats potentiels
def h_cause():
    a, b, c = L3(); D, Y, C = (430, 560), (1350, 560), (890, 190)
    a.node(*D, 'D', "Adoption des semences"); a.node(*Y, 'Y', "Rendement")
    a.link(D, Y, c='gris', dash=True, both=True); a.text(890, 518, "corrélation observée", 40, 'gris', 'c')
    b.node(*C, 'C', None, c='r'); b.text(C[0] + 108, C[1] - 10, "Qualité du sol : la cause commune", 42, 'r', 'l')
    b.link(C, D, c='r'); b.link(C, Y, c='r')
    b.text(590, 345, "pousse à adopter", 38, 'r', 'r'); b.text(1190, 345, "augmente le rendement", 38, 'r', 'l')
    c.rect(C[0] - 84, C[1] - 84, C[0] + 84, C[1] + 84, 'g', 5, dash=True); c.text(C[0] - 118, C[1] - 10, "à sol égal", 44, 'g', 'r', bold=True)
    c.cross(*mid(C, D), s=24); c.cross(*mid(C, Y), s=24)
    c.link(D, Y, c='g', w=7, bend=-.26); c.text(890, 740, "ce qui reste : l'effet causal", 46, 'g', 'c', bold=True)
    return S("En image : la cause commune fait écran", [
        B("Dessinons-le. Deux variables : l'adoption des semences, et le rendement. On les voit varier ensemble.", a),
        B("Ajoutons la qualité du sol. Elle pousse à adopter, et elle augmente le rendement. C'est la cause commune.", b),
        B("Comparons maintenant des ménages qui ont le même sol. Ce chemin se ferme : la cause commune fait écran. S'il n'existe aucune autre cause commune, le lien qui reste entre adoption et rendement est l'effet causal.", c)])

def h_potentiels():
    a, b, c = L3(); BY = 640
    a.person(170, 500, 150, 'k', 'gris'); a.text(170, 545, "un ménage", 42, 'k', 'c')
    a.rect(420, 130, 960, 700, 'b', 5); a.text(690, 175, "Avec le programme", 44, 'b', 'c', bold=True)
    a.arrow((265, 440), (408, 440), 'b', 5)
    a.line([(480, BY), (900, BY)], 'k', 4); a.plant(690, BY, 370)
    a.rect(1060, 130, 1600, 700, 'o', 5); a.text(1330, 175, "Sans le programme", 44, 'o', 'c', bold=True)
    a.line([(170, 335), (170, 62), (1330, 62)], 'o', 5); a.arrow((1330, 62), (1330, 120), 'o', 5)
    a.line([(1120, BY), (1540, BY)], 'k', 4); a.plant(1330, BY, 220)
    b.line([(760, BY - 395), (1690, BY - 395)], 'gris', 3, dash=True); b.line([(1400, BY - 245), (1690, BY - 245)], 'gris', 3, dash=True)
    b.arrow((1680, BY - 388), (1680, BY - 252), 'r', 6, both=True); b.text(1670, BY - 430, "effet", 50, 'r', 'c', bold=True)
    b.text(890, 760, "effet pour ce ménage  =  rendement avec  −  rendement sans", 44, 'r', 'c', bold=True)
    c.fill([(1066, 205), (1594, 205), (1594, 694), (1066, 694)], 'gris', .78, dur=.6)
    c.text(1330, 400, "?", 150, 'r', 'c', bold=True); c.text(1330, 560, "le contrefactuel :", 42, 'r', 'c', bold=True); c.text(1330, 608, "jamais observé", 42, 'r', 'c', bold=True)
    return S("En image : deux résultats potentiels, un seul observé", [
        B("Voici un ménage, et ses deux mondes possibles. Avec le programme, son maïs monte jusqu'ici. Sans le programme, il s'arrête là.", a),
        B("L'effet causal, pour ce ménage, est l'écart entre les deux hauteurs.", b),
        B("Mais un ménage ne vit qu'un seul de ces deux mondes. S'il reçoit le programme, l'autre résultat reste caché pour toujours. C'est le contrefactuel.", c)])

# ---------------------------------------------------------------- 01 : experimentation randomisee
def e01():
    a, b, c = L3(); hab = {0, 3, 4, 7, 9, 10}
    a.text(60, 60, "Population", 46, 'k', 'l', bold=True)
    for i in range(12): a.person(300 + i * 107, 190, 84, 'k', 'o' if i in hab else 'gris')
    a.text(890, 235, "en orange : les ménages les plus habiles (les données ne le disent pas)", 36, 'o', 'c')
    b.circle((890, 345), 50, c='k', w=5, fill='j'); b.text(890, 343, "P / F", 38, 'k', 'c', bold=True); b.text(960, 345, "pile ou face", 40, 'k', 'l')
    b.arrow((830, 370), (520, 440), 'b', 5); b.arrow((950, 400), (1260, 440), 'gris', 5)
    b.rect(150, 450, 790, 650, 'b', 5); b.text(170, 480, "Traités", 42, 'b', 'l', bold=True)
    for i, f in enumerate(['o', 'gris', 'o', 'gris', 'gris', 'o']): b.person(220 + i * 100, 635, 84, 'b', f)
    b.rect(990, 450, 1630, 650, 'gris', 5); b.text(1010, 480, "Témoins", 42, 'gris', 'l', bold=True)
    for i, f in enumerate(['gris', 'o', 'gris', 'o', 'o', 'gris']): b.person(1060 + i * 100, 635, 84, 'gris', f)
    c.rect(150, 700, 530, 750, 'b', 4, fill='b'); c.rect(530, 700, 650, 750, 'r', 4, fill='r'); c.text(590, 785, "effet", 44, 'r', 'c', bold=True)
    c.text(670, 725, "rendement moyen", 36, 'b', 'l')
    c.rect(990, 700, 1370, 750, 'gris', 4, fill='gris'); c.text(1390, 725, "rendement moyen", 36, 'gris', 'l')
    return S(TI, [
        B("Reprenons l'idée en image. Au départ, une population de ménages, tous différents. Certains sont plus habiles que d'autres, et cela ne se voit pas dans les données.", a),
        B("Une pièce décide pour chacun. Pile, le programme. Face, le groupe témoin. Le hasard ne regarde pas l'habileté : en moyenne, il en place autant de chaque côté.", b),
        B("Les deux groupes se ressemblent donc, sur ce qu'on voit comme sur ce qu'on ne voit pas. La différence entre leurs rendements moyens mesure l'effet du programme.", c)])

# ---------------------------------------------------------------- 02 : variable instrumentale
def e02():
    a, b, c = L3(); Z, D, Y, U = (250, 560), (820, 560), (1450, 560), (1135, 215)
    a.node(*D, 'D', "Adoption"); a.node(*Y, 'Y', "Rendement")
    a.node(*U, 'U', None, c='r', dash=True, fill=False); a.text(U[0], 112, "Aptitude (inobservée)", 42, 'r', 'c')
    a.link(U, D, c='r', dash=True); a.link(U, Y, c='r', dash=True)
    a.link(D, Y, c='k'); a.text(1135, 520, "?", 60, 'k', 'c', bold=True)
    b.node(*Z, 'Z', "Bon, tiré au sort", c='g')
    b.link(Z, D, c='g', w=7); b.text(535, 520, "pousse à adopter", 38, 'g', 'c')
    b.link(Z, Y, c='gris', dash=True, bend=-.27); b.cross(850, 722, 24); b.text(850, 778, "aucun effet direct sur le rendement", 38, 'gris', 'c')
    c.text(40, 205, "effet  =", 46, 'k', 'l', bold=True)
    c.text(520, 160, "ce que le bon change au rendement", 40, 'k', 'c'); c.line([(215, 205), (830, 205)], 'k', 5)
    c.text(520, 250, "ce que le bon change à l'adoption", 40, 'k', 'c')
    return S(TI, [
        B("Reprenons l'idée en image. L'aptitude, que l'on n'observe pas, agit sur l'adoption et sur le rendement. Elle brouille le lien entre les deux.", a),
        B("Le bon de subvention, lui, est tiré au sort. Il pousse à adopter. Il n'a aucun lien avec l'aptitude, et il n'agit sur le rendement qu'à travers l'adoption.", b),
        B("On ne retient donc que la part de l'adoption déclenchée par le bon. L'effet se lit comme un rapport : ce que le bon change au rendement, divisé par ce qu'il change à l'adoption.", c)])

# ---------------------------------------------------------------- 03 : effets fixes
def e03():
    a, b, c = L3(); xs = [150, 268, 386, 504, 622, 740]; dev = {'b': [22, -12, 28, -24, 12, -26], 'o': [-18, 24, -8, 26, -22, -2], 'g': [10, -26, 20, 4, -24, 16]}
    lev = {'b': 220, 'o': 370, 'g': 520}; nom = {'b': 'A', 'o': 'B', 'g': 'C'}
    a.axes(90, 650, 810, 110, "temps", "résultat")
    for k in 'bog':
        a.line([(x, lev[k] + d) for x, d in zip(xs, dev[k])], k, 6, wob=0); a.line([(150, lev[k]), (740, lev[k])], k, 3, dash=True)
        a.text(758, lev[k], nom[k], 44, k, 'l', bold=True)
    a.text(450, 738, "trois exploitations, trois niveaux", 38, 'k', 'c')
    b.arrow((835, 380), (985, 380), 'k', 7); b.text(910, 330, "moins sa", 34, 'k', 'c'); b.text(910, 430, "moyenne", 34, 'k', 'c')
    b.axes(1010, 650, 1730, 110, "temps", "écart à sa moyenne")
    b.line([(1070, 380), (1660, 380)], 'gris', 3, dash=True); b.text(1675, 380, "0", 40, 'gris', 'l')
    for k in 'bog': b.line([(x + 920, 380 + d * 1.6) for x, d in zip(xs, dev[k])], k, 6, wob=0)
    c.text(1370, 738, "seules restent les variations dans le temps", 38, 'g', 'c', bold=True)
    c.text(890, 792, "tout ce qui est fixe dans une exploitation (sol, savoir-faire) est éliminé", 38, 'r', 'c')
    return S(TI, [
        B("Voyons-le sur un dessin. Trois exploitations, suivies dans le temps. Chacune a son niveau propre, lié à son sol et à son savoir-faire.", a),
        B("L'effet fixe retire à chaque exploitation sa propre moyenne. Les écarts de niveau disparaissent.", b),
        B("Il ne reste que les variations dans le temps, à l'intérieur de chaque exploitation. C'est avec elles seules que l'on estime l'effet. Tout ce qui est fixe, observé ou non, est éliminé.", c)])

# ---------------------------------------------------------------- 04 : regression sur discontinuite
def e04():
    a, b, c = L3(); XS = 900; rs = np.random.RandomState(4)
    fl = lambda x: 520 - (x - 200) * 190 / 680.; fr = lambda x: 470 - (x - 900) * 190 / 680.
    a.axes(150, 650, 1680, 90, "score", "consommation")
    a.line([(XS, 650), (XS, 110)], 'r', 5, dash=True); a.text(XS, 690, "seuil", 44, 'r', 'c', bold=True)
    a.person(845, 642, 70, 'b', 'b'); a.person(955, 642, 70, 'gris', 'gris')
    a.text(500, 745, "éligibles : reçoivent le programme", 40, 'b', 'c'); a.text(1310, 745, "non éligibles", 40, 'gris', 'c')
    b.fill([(770, 110), (1030, 110), (1030, 562), (770, 562)], 'j', .55); b.text(1045, 130, "fenêtre autour du seuil", 36, 'o', 'l')
    xl = np.arange(225, 890, 52); xr = np.arange(925, 1590, 52)
    b.dots([(x, fl(x) + rs.uniform(-24, 24)) for x in xl], 10, 'b', dur=.5); b.line([(200, fl(200)), (896, fl(896))], 'b', 6)
    b.dots([(x, fr(x) + rs.uniform(-24, 24)) for x in xr], 10, 'gris', dur=.5); b.line([(904, fr(904)), (1600, fr(1600))], 'k', 6)
    c.arrow((XS, fl(900) + 8), (XS, fr(900) - 8), 'r', 7, both=True); c.text(932, 534, "effet au seuil", 48, 'r', 'l', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. Sur l'axe, le score. Au milieu, le seuil. Deux ménages voisins : l'un juste en dessous, éligible ; l'autre juste au-dessus, non éligible.", a),
        B("De chaque côté, on ajuste une droite sur les ménages proches du seuil.", b),
        B("L'écart vertical entre les deux droites, exactement au seuil, est l'effet du programme. Il vaut pour les ménages proches du seuil, et pas forcément pour les autres.", c)])

# ---------------------------------------------------------------- 05 : Heckman
def e05():
    a, b, c = L3()
    for i in range(10):
        if i < 6: a.person(250 + i * 120, 190, 92, 'b', 'b')
        else: a.person(250 + i * 120, 190, 92, 'gris', None, dash=True)
    a.text(550, 240, "ont vendu : prix observé", 40, 'b', 'c'); a.text(1150, 240, "n'ont pas vendu : prix inconnu", 40, 'gris', 'c')
    b.rect(260, 360, 800, 520, 'k', 5); b.text(530, 410, "Équation de sélection", 42, 'k', 'c', bold=True); b.text(530, 468, "vendre, ou non", 40, 'k', 'c')
    b.rect(1060, 360, 1640, 520, 'k', 5); b.text(1350, 410, "Équation du résultat", 42, 'k', 'c', bold=True); b.text(1350, 468, "le prix obtenu", 40, 'k', 'c')
    b.line([(530, 520), (530, 592)], 'r', 4); b.circle((530, 640), 46, c='r', w=5); b.text(530, 638, "u", 50, 'r', 'c', bold=True)
    b.line([(1350, 520), (1350, 592)], 'r', 4); b.circle((1350, 640), 46, c='r', w=5); b.text(1350, 638, "ε", 50, 'r', 'c', bold=True)
    b.arrow((584, 650), (1296, 650), 'r', 5, dash=True, bend=-.13, both=True); b.text(940, 752, "ρ : la part d'inobservé commune", 42, 'r', 'c', bold=True)
    c.arrow((810, 440), (1048, 440), 'g', 7); c.text(930, 355, "terme de", 38, 'g', 'c', bold=True); c.text(930, 398, "correction", 38, 'g', 'c', bold=True)
    c.circle((92, 440), 52, c='g', w=5, fill='g'); c.text(92, 438, "Z", 52, 'g', 'c', bold=True); c.arrow((152, 440), (250, 440), 'g', 6)
    c.text(20, 530, "variable", 34, 'g', 'l'); c.text(20, 570, "d'exclusion", 34, 'g', 'l')
    return S(TI, [
        B("Voyons le premier cas sur un dessin. Parmi tous les producteurs, seuls ceux qui ont vendu livrent un prix. Les autres restent dans l'ombre.", a),
        B("Or ce qui pousse à vendre influence aussi le prix obtenu. Les deux équations partagent une part d'inobservé. C'est la corrélation rho.", b),
        B("La correction ajoute à l'équation du résultat un terme qui mesure cette sélection. Pour l'identifier solidement, il faut une variable qui agit sur la sélection, mais pas sur le résultat.", c)])

# ---------------------------------------------------------------- 06 : appariement sur score de propension
def e06():
    a, b, c = L3(); X = lambda p: 420 + 1240 * p; YT, YC, YA = 260, 520, 700
    tr = [.30, .38, .47, .55, .62, .70, .78, .90, .95]; co = [.08, .14, .20, .28, .33, .40, .49, .52, .60, .66, .74]
    a.arrow((380, YA), (1720, YA), 'k', 5); a.text(1060, 770, "score de propension : probabilité d'obtenir le crédit", 40, 'k', 'c')
    for p, s in ((0, "0"), (.5, "0,5"), (1, "1")): a.line([(X(p), YA - 12), (X(p), YA + 12)], 'k', 4, dur=.05); a.text(X(p), YA + 38, s, 36, 'k', 'c')
    a.text(40, YT, "bénéficiaires", 42, 'b', 'l', bold=True); a.dots([(X(p), YT) for p in tr], 17, 'b', dur=.5)
    a.text(40, YC, "non-bénéficiaires", 42, 'o', 'l', bold=True); a.dots([(X(p), YC) for p in co], 17, 'o', dur=.6)
    for t, k in ((.30, .28), (.38, .40), (.47, .49), (.55, .52), (.62, .60), (.70, .66), (.78, .74)):
        b.line([(X(t), YT + 20), (X(k), YC - 20)], 'g', 5, dur=.22)
    c.fill([(X(.84), 170), (1720, 170), (1720, YA - 14), (X(.84), YA - 14)], 'r', .40)
    c.cross(X(.90), YT, 22); c.cross(X(.95), YT, 22); c.text(1590, 135, "hors support commun", 40, 'r', 'c', bold=True)
    c.text(X(.14), YC + 55, "témoins non utilisés", 34, 'gris', 'c')
    return S(TI, [
        B("Reprenons l'idée en image. On range chaque ménage sur un axe, selon son score de propension : sa probabilité d'obtenir le crédit, entre zéro et un. En haut, les bénéficiaires. En bas, les autres.", a),
        B("Pour chaque bénéficiaire, on cherche le non-bénéficiaire dont le score est le plus proche, et on les relie. On compare ensuite les rendements à l'intérieur de chaque paire.", b),
        B("À droite, des bénéficiaires au score très élevé ne trouvent aucun voisin. Ils sortent du support commun, et l'effet estimé ne les concerne pas.", c)])

# ---------------------------------------------------------------- 07 : difference de differences
def e07():
    a, b, c = L3(); X0, Y0, X1, Y1, XT = 170, 700, 1640, 90, 900
    a.axes(X0, Y0, X1, Y1, "temps", "résultat")
    a.line([(XT, Y0), (XT, Y1 + 40)], 'gris', 4, dash=True); a.text(XT, Y0 + 38, "début du programme", 38, 'gris', 'c')
    a.line([(X0 + 40, 590), (XT, 510)], 'o', 7); a.text(X0 + 60, 632, "témoins", 46, 'o', 'l', bold=True)
    a.line([(X0 + 40, 460), (XT, 380)], 'b', 7); a.text(X0 + 60, 385, "traités", 46, 'b', 'l', bold=True)
    b.line([(XT, 510), (1500, 452)], 'o', 7); b.line([(XT, 380), (1500, 165)], 'b', 7)
    b.line([(XT, 380), (1500, 322)], 'b', 5, dash=True); b.text(1515, 310, "sans le", 38, 'b', 'l'); b.text(1515, 352, "programme", 38, 'b', 'l')
    c.arrow((1440, 320), (1440, 196), 'r', 7, both=True); c.text(1420, 262, "effet", 56, 'r', 'r', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. Deux groupes suivis dans le temps. Avant le programme, les témoins et les traités évoluent du même pas.", a),
        B("Après, les traités décrochent vers le haut. En pointillé, la trajectoire qu'ils auraient suivie sans le programme : la même pente que les témoins.", b),
        B("L'effet est l'écart entre la trajectoire observée et cette trajectoire en pointillé. Tout repose sur le parallélisme des tendances.", c)])

# ---------------------------------------------------------------- 08 : IPW et IPWRA
def e08():
    a, b, c = L3()
    a.text(460, 40, "Bénéficiaires", 44, 'b', 'c', bold=True); a.rect(120, 78, 800, 280, 'b', 5)
    for i in range(6): a.person(200 + i * 105, 262, 90, 'b', 'o' if i < 5 else 'gris')
    a.text(1320, 40, "Non-bénéficiaires", 44, 'k', 'c', bold=True); a.rect(980, 78, 1660, 280, 'k', 5)
    for i in range(6): a.person(1060 + i * 105, 262, 90, 'k', 'o' if i < 2 else 'gris')
    a.text(890, 312, "orange : profil favorisé      gris : profil modeste", 36, 'k', 'c')
    b.arrow((460, 345), (460, 398), 'g', 6); b.arrow((1320, 345), (1320, 398), 'g', 6); b.text(890, 374, "on pondère", 40, 'g', 'c', bold=True)
    b.rect(120, 408, 800, 690, 'b', 5)
    for i in range(5): b.person(178 + i * 82, 676, 70, 'b', 'o')
    b.person(684, 676, 186, 'b', 'gris'); b.text(560, 455, "rare : poids élevé", 36, 'r', 'c', bold=True)
    b.rect(980, 408, 1660, 690, 'k', 5)
    b.person(1080, 676, 150, 'k', 'o'); b.person(1250, 676, 150, 'k', 'o'); b.text(1165, 455, "rares : poids élevé", 36, 'r', 'c', bold=True)
    for i in range(4): b.person(1398 + i * 68, 676, 64, 'k', 'gris')
    c.line([(850, 535), (930, 535)], 'g', 8, wob=0); c.line([(850, 565), (930, 565)], 'g', 8, wob=0)
    c.text(890, 738, "après pondération : la même composition des deux côtés", 42, 'g', 'c', bold=True)
    c.text(890, 790, "IPWRA : on ajoute un modèle du rendement ; il suffit que l'un des deux modèles soit juste", 36, 'b', 'c')
    return S(TI, [
        B("Reprenons l'idée en image. Chez les bénéficiaires, les profils modestes sont rares. Chez les non-bénéficiaires, ce sont les profils favorisés qui sont rares. Les deux groupes ne se ressemblent pas.", a),
        B("La pondération grossit, dans chaque groupe, les profils rares. Le bénéficiaire modeste compte davantage. Le non-bénéficiaire favorisé aussi.", b),
        B("Une fois pondérés, les deux groupes ont la même composition, et l'on peut comparer leurs rendements moyens. La version doublement robuste ajoute un modèle du rendement : il suffit que l'un des deux modèles soit juste.", c)])

# ---------------------------------------------------------------- 09 : selection sur observables, double robustesse
def e09():
    a, b, c = L3(); D, Y, X = (430, 400), (1350, 400), (890, 125)
    a.node(*X, 'X', None, c='r'); a.text(1005, 118, "Éducation, terre, distance au marché", 40, 'r', 'l')
    a.node(*D, 'D', "Crédit"); a.node(*Y, 'Y', "Rendement")
    a.link(X, D, c='r'); a.link(X, Y, c='r'); a.link(D, Y, c='k'); a.text(890, 358, "?", 60, 'k', 'c', bold=True)
    b.rect(X[0] - 84, X[1] - 84, X[0] + 84, X[1] + 84, 'g', 5, dash=True); b.text(X[0] - 118, 118, "à profil égal", 42, 'g', 'r', bold=True)
    b.cross(*mid(X, D), s=24); b.cross(*mid(X, Y), s=24)
    b.link(D, Y, c='g', w=8); b.text(890, 450, "effet du crédit", 44, 'g', 'c', bold=True)
    c.rect(120, 590, 640, 715, 'b', 5); c.text(380, 652, "Modèle du rendement", 40, 'b', 'c', bold=True)
    c.rect(1140, 590, 1660, 715, 'b', 5); c.text(1400, 652, "Modèle du traitement", 40, 'b', 'c', bold=True)
    c.ellipse((890, 652), 150, 62, c='g', w=5, fill='g'); c.text(890, 650, "les deux ensemble", 36, 'g', 'c', bold=True)
    c.arrow((650, 652), (730, 652), 'k', 5); c.arrow((1130, 652), (1050, 652), 'k', 5)
    c.text(890, 775, "double robustesse : valable si un seul des deux modèles est correct", 40, 'g', 'c', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. L'éducation, la terre et la distance au marché agissent sur l'accès au crédit, et sur le rendement. Elles ouvrent un chemin détourné entre les deux.", a),
        B("Ajuster sur ces caractéristiques ferme ce chemin. À profil égal, le crédit est comme tiré au sort.", b),
        B("Pour ajuster, deux modèles sont possibles : celui du rendement, et celui de l'accès au crédit. L'estimateur doublement robuste combine les deux, et reste valable si un seul est correct.", c)])

# ---------------------------------------------------------------- 10 : conformistes
def e10():
    a, b, c = L3(); xs = [270, 610, 1250, 1670]; noms = ["toujours-preneurs", "conformistes", "jamais-preneurs"]; cols = ['b', 'g', 'gris']
    a.text(60, 60, "Trois types de ménages", 46, 'k', 'l', bold=True)
    for i in range(3):
        a.rect(xs[i], 110, xs[i + 1], 205, cols[i], 5, fill=cols[i]); a.text((xs[i] + xs[i + 1]) / 2, 156, noms[i], 40, 'k', 'c', bold=True)
    def row(L, y, lab, n):
        L.text(30, y + 45, lab, 42, 'k', 'l', bold=True)
        for i in range(3):
            L.rect(xs[i], y, xs[i + 1], y + 90, 'k', 4, fill=('j' if i < n else None))
            L.text((xs[i] + xs[i + 1]) / 2, y + 44, "adoptent" if i < n else "n'adoptent pas", 38, 'o' if i < n else 'gris', 'c', bold=(i < n))
    row(b, 330, "Sans bon", 1); row(b, 510, "Avec bon", 2)
    c.line([(xs[1], 205), (xs[1], 680)], 'r', 4, dash=True); c.line([(xs[2], 205), (xs[2], 680)], 'r', 4, dash=True)
    c.arrow((xs[1] + 12, 660), (xs[2] - 12, 660), 'r', 6, both=True)
    c.text(940, 722, "seuls les conformistes changent : c'est pour eux que l'effet est mesuré", 42, 'r', 'c', bold=True)
    c.text(940, 782, "hypothèse de monotonie : aucun ménage ne fait l'inverse", 36, 'gris', 'c')
    return S(TI, [
        B("Voyons-le sur un dessin. Face au bon, la population se partage en trois types. Ceux qui adoptent toujours. Ceux qui n'adoptent jamais. Et les conformistes, qui adoptent seulement s'ils reçoivent le bon.", a),
        B("Sans bon, seuls les premiers adoptent. Avec bon, les conformistes les rejoignent.", b),
        B("La différence entre les deux lignes isole donc les conformistes. C'est pour eux, et pour eux seuls, que l'instrument mesure l'effet.", c)])

# ---------------------------------------------------------------- 11 : identification partielle
def e11():
    a, b, c = L3(); X = lambda v: 900 + 700 * v; YA = 600
    def bar(L, y, lo, hi, col, lab, nums=True, dash=False, right=False):
        L.line([(X(lo), y), (X(hi), y)], col, 14, dash=dash, wob=0); L.line([(X(lo), y - 26), (X(lo), y + 26)], col, 7, dur=.06, wob=0); L.line([(X(hi), y - 26), (X(hi), y + 26)], col, 7, dur=.06, wob=0)
        L.text(X(hi) + 40, y, lab, 40, col, 'l', bold=True) if right else L.text(X(lo) - 40, y, lab, 40, col, 'r', bold=True)
        if nums:
            f = lambda v: ("+" if v > 0 else "−") + ("%.2f" % abs(v)).replace('.', ',')
            L.text(X(lo) + 14, y - 52, f(lo), 36, col, 'r'); L.text(X(hi) - 14, y - 52, f(hi), 36, col, 'l')
    a.arrow((150, YA), (1750, YA), 'k', 5)
    for v, s in ((-1, "−1"), (0, "0"), (1, "+1")): a.line([(X(v), YA - 12), (X(v), YA + 12)], 'k', 4, dur=.05); a.text(X(v), YA + 40, s, 38, 'k', 'c')
    a.text(1760, YA + 40, "effet", 40, 'k', 'r'); a.line([(X(0), YA), (X(0), 70)], 'gris', 3, dash=True)
    bar(a, 160, -.23, .77, 'r', "sans aucune hypothèse")
    bar(b, 300, -.06, .68, 'o', "avec l'instrument")
    bar(b, 430, .20, .50, 'b', "hypothèses plus fortes (schéma)", nums=False, dash=True, right=True)
    c.dots([(X(.36), 530)], 15, 'g'); c.text(X(.36) + 40, 530, "un chiffre unique : le cas limite", 40, 'g', 'l', bold=True)
    c.text(900, 715, "plus on suppose, plus la réponse est précise... et moins elle est sûre", 44, 'k', 'c', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Sur cet axe, l'effet possible. Sans aucune hypothèse, on ne sait qu'une chose : il se trouve quelque part dans ce large intervalle.", a),
        B("Chaque hypothèse supplémentaire, si elle est crédible, resserre l'intervalle.", b),
        B("C'est un arbitrage. Plus on suppose, plus la réponse est précise, mais moins elle est sûre. Un chiffre unique n'est que le cas limite : celui où l'on suppose le plus.", c)])

# (numero de la video) -> [(inseree apres la scene d'indice i, scene)]
ILL = {0: [(1, h_cause), (2, h_potentiels)], 1: [(0, e01)], 2: [(0, e02)], 3: [(0, e03)], 4: [(0, e04)], 5: [(0, e05)], 6: [(0, e06)],
       7: [(0, e07)], 8: [(0, e08)], 9: [(0, e09)], 10: [(0, e10)], 11: [(0, e11)]}
