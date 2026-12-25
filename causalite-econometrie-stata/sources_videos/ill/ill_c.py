# -*- coding: utf-8 -*-
"""Scenes dessinees 'L'idee en image' : episodes 23 a 32. Schemas de principe, sans valeur estimee."""
import sys, math
sys.path.insert(0, '/home/claude/video')
import numpy as np
from wb import S, B
from draw import Canvas
TI = "L'idée en image"
def L3(h=820):
    cv = Canvas(h); return cv.layer(), cv.layer(), cv.layer()
def box(L, x0, y0, cw, ch, i0, j0, i1, j1, col, w=7, dash=False):
    """Contour autour des cases (i0..i1, j0..j1) d'un tableau."""
    return L.rect(x0 + j0 * cw - 3, y0 + i0 * ch - 3, x0 + (j1 + 1) * cw + 3, y0 + (i1 + 1) * ch + 3, col, w, dash=dash)

# ---------------------------------------------------------------- 23 : analyse de sensibilite
def e23():
    a, b, c = L3(); D, Y, U = (200, 560), (760, 560), (480, 215)
    a.node(*D, 'D', "Traitement", r=58); a.node(*Y, 'Y', "Résultat", r=58); a.link(D, Y, r=58, c='b', w=7); a.text(480, 522, "effet estimé", 40, 'b', 'c', bold=True)
    a.node(*U, 'U', None, c='r', r=58, dash=True, fill=False); a.text(480, 118, "facteur caché ?", 44, 'r', 'c', bold=True)
    b.link(U, D, r=58, c='r', dash=True); b.link(U, Y, r=58, c='r', dash=True)
    b.text(292, 340, "lien avec", 36, 'r', 'r'); b.text(272, 382, "le traitement", 36, 'r', 'r'); b.text(668, 340, "lien avec", 36, 'r', 'l'); b.text(690, 382, "le résultat", 36, 'r', 'l')
    b.text(480, 770, "plus ces deux liens sont forts, plus l'effet fond", 38, 'r', 'c')
    c.axes(1010, 620, 1740, 150, "force du facteur caché", "effet")
    c.dots([(1010, 250)], 13, 'b'); c.text(1040, 222, "effet estimé", 38, 'b', 'l', bold=True); c.line([(1010, 250), (1500, 620)], 'b', 7)
    c.dots([(1500, 620)], 15, 'r'); c.text(1522, 560, "point de rupture", 40, 'r', 'l', bold=True)
    c.line([(1180, 600), (1180, 640)], 'g', 7, dur=.06, wob=0); c.text(1180, 705, "une variable connue", 36, 'g', 'c', bold=True); c.text(1180, 748, "(par exemple l'éducation)", 34, 'g', 'c')
    return S(TI, [
        B("Reprenons l'idée en image. Notre estimation suppose qu'aucun facteur caché ne relie le traitement au résultat.", a),
        B("Imaginons-en un. Plus ses deux liens sont forts, avec le traitement et avec le résultat, plus il ronge l'effet estimé.", b),
        B("On cherche le point de rupture : la force qu'il lui faudrait pour ramener l'effet à zéro. On la compare ensuite à celle d'une variable connue, comme l'éducation.", c)])

# ---------------------------------------------------------------- 24 : piege des doubles effets fixes
def e24():
    a, b, c = L3()
    a.axes(150, 680, 1700, 90, None, "résultat"); a.text(1700, 718, "temps", 40, 'k', 'r')
    a.line([(600, 680), (600, 390)], 'b', 3, dash=True); a.text(600, 718, "entrée précoce", 38, 'b', 'c'); a.line([(1050, 680), (1050, 490)], 'g', 3, dash=True); a.text(1050, 718, "entrée tardive", 38, 'g', 'c')
    a.line([(190, 620), (1480, 560)], 'gris', 7); a.text(1495, 560, "jamais traités", 38, 'gris', 'l', bold=True)
    a.line([(190, 400), (600, 382), (1480, 120)], 'b', 7); a.text(1495, 120, "précoce", 38, 'b', 'l', bold=True)
    a.line([(190, 520), (1050, 482), (1480, 380)], 'g', 7); a.text(1495, 380, "tardive", 38, 'g', 'l', bold=True)
    b.arrow((820, 332), (820, 478), 'g', 6, both=True); b.check(866, 405, 22)
    b.arrow((1330, 430), (1330, 552), 'g', 6, both=True); b.check(1376, 495, 22)
    b.text(190, 772, "comparaisons saines : le témoin n'est pas, ou pas encore, traité", 40, 'g', 'l', bold=True)
    c.arrow((1200, 218), (1200, 432), 'r', 7, both=True); c.cross(1246, 330, 22)
    c.text(620, 130, "le piège : le témoin est déjà traité,", 40, 'r', 'l', bold=True); c.text(620, 176, "et son effet grandit encore", 40, 'r', 'l', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Trois groupes : une cohorte entrée tôt, une cohorte entrée tard, et des unités jamais traitées.", a),
        B("Deux comparaisons sont saines. Chaque cohorte contre les jamais traités. Et la cohorte précoce contre la cohorte tardive, tant que celle-ci n'est pas encore traitée.", b),
        B("La troisième est le piège. Après l'entrée de la cohorte tardive, c'est la cohorte précoce qui sert de témoin, alors que son effet continue de grandir. Cette croissance est retranchée à tort, et l'estimation est tirée vers le bas.", c)])

# ---------------------------------------------------------------- 25 : Callaway et Sant'Anna
def e25():
    a, b, c = L3(); x0, y0, cw, ch = 420, 150, 130, 95; noms = ["Cohorte A", "Cohorte B", "Cohorte C", "Jamais traités"]; deb = [2, 4, 6, 99]
    a.grid(x0, y0, 4, 8, cw, ch, fills={(i, j): 'b' for i in range(4) for j in range(8) if j >= deb[i]})
    for i, s in enumerate(noms): a.text(x0 - 22, y0 + (i + .5) * ch, s, 40, 'k', 'r', bold=True)
    for j in range(8): a.text(x0 + (j + .5) * cw, y0 - 30, str(j + 1), 34, 'gris', 'c')
    a.text(x0 + 8 * cw + 20, y0 - 30, "années", 34, 'gris', 'l'); a.text(x0 + 8 * cw + 20, y0 + .5 * ch, "bleu : traité", 36, 'b', 'l')
    box(b, x0, y0, cw, ch, 0, 3, 0, 3, 'o'); box(b, x0, y0, cw, ch, 0, 1, 0, 1, 'o', dash=True)
    box(b, x0, y0, cw, ch, 1, 3, 3, 3, 'g'); box(b, x0, y0, cw, ch, 1, 1, 3, 1, 'g', dash=True)
    b.text(890, 580, "orange : la cohorte A, de sa dernière année sans traitement à la date choisie", 36, 'o', 'c', bold=True)
    b.text(890, 626, "vert : les unités pas encore traitées à cette date, sur les mêmes années", 36, 'g', 'c', bold=True)
    for k in range(6): c.rect(170 + k * 70, 700, 225 + k * 70, 742, 'o', 4, fill='j')
    c.text(380, 780, "les briques, une par cohorte et par date", 34, 'gris', 'c')
    c.arrow((620, 721), (740, 721), 'k', 6); c.text(765, 700, "on assemble : par durée d'exposition,", 38, 'k', 'l', bold=True); c.text(765, 746, "par cohorte, ou en un seul effet moyen", 38, 'k', 'l', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. Un tableau : une ligne par cohorte, une colonne par année. Les cases bleues sont les années traitées.", a),
        B("Prenons une cohorte, et une date. On compare son évolution, depuis sa dernière année sans traitement, à celle des unités encore non traitées à cette date. C'est une brique.", b),
        B("On répète pour chaque cohorte et chaque date. Puis on assemble les briques : par durée d'exposition, par cohorte, ou en un seul effet moyen.", c)])

# ---------------------------------------------------------------- 26 : Sun et Abraham
def e26():
    a, b, c = L3(); X = lambda e: 560 + 125 * e; YA = 600
    a.arrow((110, YA), (1560, YA), 'k', 5); a.arrow((130, 660), (130, 100), 'k', 5); a.text(147, 96, "effet", 40, 'k', 'l')
    for e in range(-3, 8): a.line([(X(e), YA - 10), (X(e), YA + 10)], 'k', 4, dur=.04, wob=0); a.text(X(e), YA + 40, ("−" + str(-e)) if e < 0 else str(e), 34, 'k', 'c')
    a.line([(X(0), 660), (X(0), 120)], 'gris', 4, dash=True); a.text(X(0), 715, "année d'entrée", 38, 'gris', 'c', bold=True); a.text(1560, 715, "années depuis l'entrée", 38, 'k', 'r')
    for sl, col, nom in ((64, 'b', "cohorte 1"), (20, 'g', "cohorte 2"), (6, 'o', "cohorte 3")):
        b.line([(X(-3), YA), (X(0), YA), (X(7), YA - 7 * sl)], col, 5); b.text(X(7) + 16, YA - 7 * sl, nom, 38, col, 'l', bold=True)
    c.line([(X(-3), YA), (X(0), YA), (X(7), YA - 7 * 30)], 'k', 10, dash=True); c.text(X(7) + 16, YA - 210, "moyenne", 38, 'k', 'l', bold=True)
    c.text(605, 150, "une courbe d'effets par cohorte,", 40, 'k', 'l', bold=True); c.text(605, 198, "puis leur moyenne, pondérée", 40, 'k', 'l', bold=True); c.text(605, 246, "par la taille des cohortes", 40, 'k', 'l', bold=True)
    return S(TI, [
        B("Voyons la correction sur un dessin. On réaligne les cohortes sur leur date d'entrée : zéro, c'est l'année du traitement.", a),
        B("Chaque cohorte a sa propre courbe d'effets. Sur ce schéma, la première réagit fortement, la deuxième modérément, la troisième à peine.", b),
        B("L'estimateur de Sun et Abraham estime ces courbes séparément, puis en fait la moyenne, pondérée par la taille des cohortes. Aucune période ne déborde plus sur une autre.", c)])

# ---------------------------------------------------------------- 27 : de Chaisemartin et D'Haultfoeuille
def e27():
    a, b, c = L3(); x0, y0, cw, ch = 420, 130, 130, 90
    on = {(0, j) for j in range(3, 8)} | {(1, j) for j in range(3, 6)} | {(2, j) for j in range(5, 8)}
    a.grid(x0, y0, 5, 8, cw, ch, fills={k: 'b' for k in on})
    for i in range(5): a.text(x0 - 22, y0 + (i + .5) * ch, "Unité %d" % (i + 1), 40, 'k', 'r', bold=True)
    for j in range(8): a.text(x0 + (j + .5) * cw, y0 - 30, str(j + 1), 34, 'gris', 'c')
    a.text(x0 + 8 * cw + 20, y0 - 30, "périodes", 34, 'gris', 'l'); a.text(890, y0 + 5 * ch + 38, "case bleue : la subvention est active", 36, 'b', 'c')
    box(b, x0, y0, cw, ch, 0, 2, 1, 3, 'o'); b.text(x0 + 8 * cw + 24, y0 + ch, "changent", 42, 'o', 'l', bold=True)
    b.arrow((x0 + 8 * cw + 16, y0 + ch), (x0 + 4 * cw + 14, y0 + ch), 'o', 4)
    box(c, x0, y0, cw, ch, 2, 2, 4, 3, 'g'); c.text(x0 + 8 * cw + 24, y0 + 3.5 * ch, "ne changent", 40, 'g', 'l', bold=True); c.text(x0 + 8 * cw + 24, y0 + 3.5 * ch + 44, "pas", 40, 'g', 'l', bold=True)
    c.arrow((x0 + 8 * cw + 16, y0 + 3.5 * ch), (x0 + 4 * cw + 14, y0 + 3.5 * ch), 'g', 4)
    c.arrow((x0 + 3.5 * cw, 690), (x0 + 6.5 * cw, 690), 'k', 6); c.text(x0 + 5 * cw, 735, "écart suivi une, deux, trois périodes plus tard", 40, 'k', 'c', bold=True)
    c.text(890, 790, "même logique quand le traitement s'éteint (unité 2, période 7)", 36, 'gris', 'c')
    return S(TI, [
        B("Voyons-le sur un dessin. Chaque ligne est une unité, chaque colonne une période. Une case pleine : la subvention est active. Elle s'allume, et parfois s'éteint.", a),
        B("À une date donnée, on repère les unités dont le traitement change.", b),
        B("On les compare aux unités qui avaient le même traitement au départ, et qui le conservent. Puis on suit l'écart, une, deux, trois périodes plus tard.", c)])

# ---------------------------------------------------------------- 28 : imputation
def e28():
    a, b, c = L3(); x0, y0, cw, ch = 470, 170, 125, 90; deb = [3, 5, 6, 99]
    tr = [(i, j) for i in range(4) for j in range(8) if j >= deb[i]]
    a.grid(x0, y0, 4, 8, cw, ch, fills={(i, j): ('b' if (i, j) in tr else 'gris') for i in range(4) for j in range(8)})
    for i in range(4): a.text(x0 - 22, y0 + (i + .5) * ch, "Unité %d" % (i + 1), 40, 'k', 'r', bold=True)
    for j in range(8): a.text(x0 + (j + .5) * cw, y0 + 4 * ch + 30, str(j + 1), 34, 'gris', 'c')
    a.text(x0 + 8 * cw + 20, y0 + 4 * ch + 30, "années", 34, 'gris', 'l')
    a.text(720, 615, "gris : non traité", 38, 'gris', 'c', bold=True); a.text(1220, 615, "bleu : traité", 38, 'b', 'c', bold=True)
    b.text(970, 70, "un niveau propre à chaque année", 40, 'o', 'c', bold=True)
    for x in (595, 970, 1345): b.arrow((x, 100), (x, 158), 'o', 5)
    b.text(1495, 300, "un niveau", 38, 'o', 'l', bold=True); b.text(1495, 344, "propre à", 38, 'o', 'l', bold=True); b.text(1495, 388, "chaque unité", 38, 'o', 'l', bold=True)
    b.text(970, 678, "modèle estimé sur les seules cases grises", 40, 'k', 'c', bold=True)
    for (i, j) in tr: c.text(x0 + (j + .5) * cw, y0 + (i + .5) * ch, "Y − Ŷ", 32, 'b', 'c', bold=True, dur=.12)
    c.text(970, 738, "effet de chaque case bleue  =  résultat observé  −  résultat imputé", 42, 'b', 'c', bold=True)
    c.text(970, 790, "puis on fait les moyennes voulues", 36, 'gris', 'c')
    return S(TI, [
        B("Reprenons ces trois étapes en image. Le tableau du panel : les unités en lignes, les années en colonnes. En gris, les observations non traitées. En bleu, les observations traitées.", a),
        B("On apprend le modèle sur les seules cases grises : un niveau propre à chaque unité, un niveau propre à chaque année.", b),
        B("Puis on remplit chaque case bleue avec le résultat qu'elle aurait eu sans traitement. L'effet est la différence entre l'observé et l'imputé, case par case.", c)])

# ---------------------------------------------------------------- 29 : difference de differences synthetique
def e29():
    a, b, c = L3(); x0, y0, cw, ch = 560, 215, 120, 82; noms = ["Témoin 1", "Témoin 2", "Témoin 3", "Témoin 4", "Unité traitée"]
    a.grid(x0, y0, 5, 8, cw, ch, fills={(4, j): 'b' for j in (5, 6, 7)})
    for i, s in enumerate(noms): a.text(x0 - 22, y0 + (i + .5) * ch, s, 38, 'b' if i == 4 else 'k', 'r', bold=True)
    a.line([(x0 + 5 * cw, y0 - 8), (x0 + 5 * cw, y0 + 5 * ch + 8)], 'k', 7, wob=0)
    a.text(x0 + 2.5 * cw, y0 + 5 * ch + 36, "années d'avant", 38, 'k', 'c'); a.text(x0 + 6.5 * cw, y0 + 5 * ch + 36, "années d'après", 38, 'b', 'c', bold=True)
    b.text(165, 170, "poids des témoins", 38, 'o', 'c', bold=True)
    for i, ln in enumerate((150, 38, 92, 12)): b.rect(330 - ln, y0 + (i + .5) * ch - 18, 330, y0 + (i + .5) * ch + 18, 'o', 4, fill='o')
    c.text(x0 + 2.5 * cw, 48, "poids des années d'avant", 38, 'g', 'c', bold=True)
    for j, h in enumerate((12, 24, 18, 62, 100)): c.rect(x0 + (j + .5) * cw - 30, y0 - 12 - h, x0 + (j + .5) * cw + 30, y0 - 12, 'g', 4, fill='g')
    c.text(890, 735, "une différence de différences, calculée avec ces deux jeux de poids", 42, 'k', 'c', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Le tableau du panel : les témoins en haut, l'unité traitée en bas ; les années d'avant à gauche, les années d'après à droite.", a),
        B("Premiers poids, sur les lignes. On privilégie les témoins dont la tendance ressemble à celle de l'unité traitée.", b),
        B("Seconds poids, sur les colonnes. On privilégie les années d'avant qui ressemblent à la période traitée. On calcule alors une différence de différences pondérée.", c)])

# ---------------------------------------------------------------- 30 : controle synthetique augmente
def e30():
    a, b, c = L3(); XT = 1000
    a.axes(150, 680, 1700, 90, None, "résultat"); a.text(1700, 718, "temps", 40, 'k', 'r')
    a.line([(XT, 680), (XT, 100)], 'gris', 4, dash=True); a.text(XT, 718, "traitement", 40, 'gris', 'c')
    for p in ([(190, 360), (1480, 300)], [(190, 450), (1480, 400)], [(190, 560), (1480, 520)]): a.line(p, 'gris', 3)
    a.text(1495, 410, "témoins", 38, 'gris', 'l')
    a.line([(190, 220), (1000, 170), (1480, 260)], 'b', 8); a.text(1495, 262, "traitée", 38, 'b', 'l', bold=True)
    a.line([(190, 370), (1000, 332), (1480, 310)], 'r', 6, dash=True); a.text(1495, 318, "classique", 38, 'r', 'l', bold=True)
    b.arrow((300, 226), (300, 356), 'r', 6, both=True); b.text(322, 288, "écart d'avant = biais", 40, 'r', 'l', bold=True)
    c.arrow((760, 334), (760, 198), 'g', 6); c.text(780, 262, "correction", 38, 'g', 'l', bold=True)
    c.line([(190, 229), (1000, 179), (1480, 151)], 'g', 6, dash=True); c.text(1495, 142, "augmenté", 38, 'g', 'l', bold=True)
    c.arrow((1420, 164), (1420, 238), 'r', 6, both=True); c.text(1398, 204, "effet", 44, 'r', 'r', bold=True)
    c.text(195, 636, "prix à payer : des poids parfois négatifs (extrapolation)", 33, 'gris', 'l')
    return S(TI, [
        B("Reprenons l'idée en image. L'unité traitée, en trait épais, est au-dessus de tous les témoins. Le témoin synthétique classique, en pointillé rouge, reste sous elle avant même le traitement.", a),
        B("Cet écart d'avant est un biais visible. Un modèle du résultat l'estime, à partir des trajectoires passées.", b),
        B("La version augmentée remonte le témoin de ce biais estimé. Le prix à payer : des poids qui peuvent devenir négatifs, donc une part d'extrapolation.", c)])

# ---------------------------------------------------------------- 31 : completion de matrices
def e31():
    a, b, c = L3(); x0, y0, cw, ch = 150, 150, 105, 90
    miss = [(2, 6), (2, 7), (3, 5), (3, 6), (3, 7), (4, 4), (4, 5), (4, 6), (4, 7)]
    a.grid(x0, y0, 5, 8, cw, ch); a.text(x0 + 4 * cw, y0 - 40, "périodes", 40, 'k', 'c', bold=True); a.text(x0 - 16, y0 + 2.5 * ch, "unités", 40, 'k', 'r', bold=True)
    a.dots([(x0 + (j + .5) * cw, y0 + (i + .5) * ch) for i in range(5) for j in range(8) if (i, j) not in miss], 11, 'gris', dur=.7)
    for (i, j) in miss: a.text(x0 + (j + .5) * cw, y0 + (i + .5) * ch, "?", 54, 'r', 'c', bold=True, dur=.1)
    b.text(1040, 330, "≈", 80, 'k', 'c'); b.text(1400, 100, "peu de facteurs cachés", 44, 'b', 'c', bold=True)
    b.rect(1110, 190, 1170, 470, 'o', 5, fill='o'); b.text(1140, 512, "intensité", 34, 'o', 'c'); b.text(1140, 552, "par unité", 34, 'o', 'c')
    b.text(1205, 222, "×", 54, 'k', 'c'); b.rect(1240, 190, 1700, 250, 'g', 5, fill='g'); b.text(1470, 292, "tendances communes dans le temps", 34, 'g', 'c')
    c.cells(x0, y0, cw, ch, miss, 'g', .35, dur=.1); c.arrow((1330, 420), (1005, 470), 'g', 6, bend=-.2)
    c.text(890, 690, "les facteurs, appris sur les cases connues, remplissent les cases manquantes", 40, 'k', 'c', bold=True)
    c.text(890, 750, "effet  =  résultat observé  −  valeur complétée", 44, 'g', 'c', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. Le tableau des résultats sans traitement. Les cases marquées d'un point sont connues. Les points d'interrogation sont les observations traitées : leur résultat sans traitement est inconnu.", a),
        B("On suppose que le tableau obéit à quelques facteurs seulement : des tendances communes, que chaque unité suit avec sa propre intensité.", b),
        B("Ces facteurs, appris sur les cases connues, permettent de remplir les cases manquantes. L'effet est la différence entre le résultat observé et la valeur ainsi complétée.", c)])

# ---------------------------------------------------------------- 32 : sensibilite aux tendances paralleles
def e32():
    a, b, c = L3(); X = lambda e: 540 + 95 * e; Z = 520
    pts = {-4: 556, -3: 545, -2: 532, -1: 520, 0: 440, 1: 400, 2: 370, 3: 350, 4: 335}
    a.arrow((120, Z), (1000, Z), 'k', 5); a.arrow((120, 700), (120, 100), 'k', 5); a.text(136, 96, "effet", 40, 'k', 'l')
    a.line([(X(-.5), 690), (X(-.5), 130)], 'gris', 4, dash=True); a.text(X(-.5) - 16, 150, "traitement", 38, 'gris', 'r')
    for e, y in pts.items(): a.line([(X(e), y - 34), (X(e), y + 34)], 'b', 4, dur=.05, wob=0)
    a.dots([(X(e), y) for e, y in pts.items()], 12, 'b', dur=.6)
    a.text(X(-2.5), 740, "avant", 40, 'gris', 'c', bold=True); a.text(X(2), 740, "après", 40, 'gris', 'c', bold=True)
    b.line([(X(-4), 556), (X(4), 460)], 'r', 5, dash=True); b.text(X(4) + 18, 462, "dérive", 36, 'r', 'l', bold=True)
    c.fill([(X(-1), 520), (X(4), 395), (X(4), 645)], 'j', .32); c.line([(X(-1), 520), (X(4), 395)], 'o', 4, dash=True); c.line([(X(-1), 520), (X(4), 645)], 'o', 4, dash=True)
    c.text(X(2.2), 676, "écarts admis, bornés par M", 36, 'o', 'c', bold=True)
    c.text(1430, 110, "intervalle robuste", 44, 'b', 'c', bold=True); c.line([(1150, Z), (1720, Z)], 'gris', 4, dash=True); c.text(1130, Z, "0", 40, 'gris', 'r')
    for x, h, lab in ((1250, 50, "M = 0"), (1430, 100, "M = 1"), (1610, 152, "M = 2")):
        c.line([(x, 380 - h), (x, 380 + h)], 'b', 8, wob=0); c.line([(x - 22, 380 - h), (x + 22, 380 - h)], 'b', 6, dur=.05, wob=0); c.line([(x - 22, 380 + h), (x + 22, 380 + h)], 'b', 6, dur=.05, wob=0)
        c.dots([(x, 380)], 12, 'b'); c.text(x, 590, lab, 40, 'k', 'c', bold=True)
    c.circle((1610, 528), 34, c='r', w=6)
    c.text(1430, 690, "valeur de rupture : le plus petit M", 38, 'r', 'c', bold=True); c.text(1430, 736, "pour lequel l'intervalle contient zéro", 38, 'r', 'c', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Une étude d'événement : avant le traitement, des coefficients proches de zéro ; après, un effet positif.", a),
        B("Mais une légère dérive a pu exister avant, sans être détectée. Si elle se prolonge après, une partie de l'effet apparent lui revient.", b),
        B("On autorise donc un écart, borné par un paramètre. Plus ce paramètre est grand, plus l'intervalle robuste s'élargit. La valeur de rupture est celle à partir de laquelle il contient zéro.", c)])

ILL = {23: [(0, e23)], 24: [(0, e24)], 25: [(0, e25)], 26: [(0, e26)], 27: [(0, e27)], 28: [(0, e28)], 29: [(0, e29)], 30: [(0, e30)],
       31: [(0, e31)], 32: [(0, e32)]}
