# -*- coding: utf-8 -*-
"""Scenes dessinees 'L'idee en image' : episodes 12 a 22. Schemas de principe, sans valeur estimee."""
import sys, math
sys.path.insert(0, '/home/claude/video')
import numpy as np
from wb import S, B
from draw import Canvas
TI = "L'idée en image"
def L3(h=820):
    cv = Canvas(h); return cv.layer(), cv.layer(), cv.layer()

# ---------------------------------------------------------------- 12 : ESR
def e12():
    a, b, c = L3(); F = (520, 410)
    a.person(130, 480, 130, 'k', 'gris'); a.line([(215, 410), F], 'k', 6); a.text(380, 365, "adopter ?", 44, 'k', 'c', bold=True)
    a.circle(F, 16, c='k', w=5, fill='j')
    a.line([F, (760, 230)], 'b', 6); a.arrow((760, 230), (1500, 230), 'b', 6); a.text(1130, 180, "Régime 1 : adoptants, équation 1", 42, 'b', 'c', bold=True)
    a.line([F, (760, 590)], 'o', 6); a.arrow((760, 590), (1500, 590), 'o', 6); a.text(1130, 645, "Régime 0 : non-adoptants, équation 0", 42, 'o', 'c', bold=True)
    b.node(1650, 410, 'U', None, c='r', r=58, dash=True, fill=False)
    b.arrow((1582, 410), (548, 410), 'r', 5, dash=True); b.text(1250, 372, "oriente le choix", 38, 'r', 'c'); b.text(1250, 452, "aptitude inobservée", 38, 'r', 'c', bold=True)
    b.arrow((1612, 362), (1528, 254), 'r', 5, dash=True); b.text(1640, 290, "ρ1", 44, 'r', 'l', bold=True)
    b.arrow((1612, 458), (1528, 566), 'r', 5, dash=True); b.text(1640, 530, "ρ0", 44, 'r', 'l', bold=True)
    c.arrow((800, 250), (800, 570), 'g', 6, dash=True, both=True); c.text(822, 300, "et sur l'autre voie ?", 40, 'g', 'l', bold=True); c.text(822, 346, "le contrefactuel", 40, 'g', 'l')
    c.text(890, 745, "on en tire l'effet sur les adoptants (ATT) et sur les non-adoptants (ATU)", 40, 'g', 'c', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Chaque ménage arrive à un aiguillage : adopter, ou non. Selon son choix, son rendement suit l'une de deux équations.", a),
        B("L'aiguillage n'est pas neutre. L'aptitude inobservée oriente le choix, et pèse aussi sur le rendement dans chaque régime. Ce sont les deux corrélations du modèle.", b),
        B("Une fois les trois équations estimées ensemble, on peut placer chaque ménage sur l'autre voie : calculer ce qu'un adoptant aurait obtenu sans adopter, et l'inverse.", c)])

# ---------------------------------------------------------------- 13 : effets marginaux du traitement
def e13():
    a, b, c = L3(); X = lambda u: 200 + 1400 * u; YA = 640
    a.arrow((160, YA), (1680, YA), 'k', 5); a.arrow((200, YA), (200, 120), 'k', 5); a.text(216, 116, "effet", 40, 'k', 'l')
    a.text(X(0), YA + 40, "0", 38, 'k', 'c'); a.text(X(1), YA + 40, "1", 38, 'k', 'c'); a.text(900, YA + 42, "résistance à adopter", 40, 'k', 'c')
    for i, u in enumerate([.07, .18, .29, .40, .51, .62, .73, .84, .95]): a.person(X(u), YA - 8, 70, 'k', 'g' if i < 3 else ('j' if i < 6 else 'gris'))
    a.text(230, 745, "adoptent facilement", 40, 'g', 'l', bold=True); a.text(1590, 745, "résistent", 40, 'gris', 'r', bold=True)
    b.fill([(X(.3), 190), (X(.5), 190), (X(.5), 555), (X(.3), 555)], 'j', .6)
    b.line([(X(.3), YA), (X(.3), 150)], 'o', 4, dash=True); b.line([(X(.5), YA), (X(.5), 150)], 'o', 4, dash=True)
    b.arrow((X(.3) + 14, 172), (X(.5) - 14, 172), 'o', 6); b.text(X(.4), 122, "l'incitation augmente", 38, 'o', 'c', bold=True)
    b.text(X(.4), 226, "nouveaux adoptants", 30, 'o', 'c')
    f = lambda x: 285 + 250 * ((x - 200) / 1400.) ** .85
    c.curve(f, 215, 1600, n=50, c='b', w=7); c.dots([(X(u), f(X(u))) for u in (.1, .2, .3, .4, .5, .6, .7, .8, .9)], 11, 'b', dur=.45)
    c.text(1050, 330, "effet marginal du traitement", 44, 'b', 'l', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. On aligne les ménages selon leur résistance à adopter, de zéro à un. À gauche, ceux qui adoptent sans se faire prier. À droite, les plus réticents.", a),
        B("Un instrument plus généreux fait basculer des ménages de plus en plus réticents. Chaque cran supplémentaire révèle l'effet pour ceux qui viennent de basculer.", b),
        B("En relevant cet effet, cran après cran, on trace la courbe des effets marginaux. Sur ce schéma, elle descend : les premiers à adopter sont ceux qui y gagnent le plus.", c)])

# ---------------------------------------------------------------- 14 : controle synthetique
def e14():
    a, b, c = L3(); XT = 1000
    a.axes(150, 680, 1680, 90, None, "résultat"); a.text(1680, 718, "temps", 40, 'k', 'r')
    a.line([(XT, 680), (XT, 150)], 'gris', 4, dash=True); a.text(XT, 718, "traitement", 40, 'gris', 'c')
    for p in ([(190, 150), (1000, 180), (1500, 200)], [(190, 200), (1000, 300), (1500, 362)], [(190, 330), (1000, 430), (1500, 480)], [(190, 480), (1000, 600), (1500, 650)]): a.line(p, 'gris', 3)
    a.text(1515, 196, "témoins", 38, 'gris', 'l')
    tr = [(190, 250), (400, 240), (600, 270), (800, 300), (1000, 330), (1170, 420), (1340, 500), (1500, 570)]
    a.line(tr, 'b', 8); a.text(1515, 575, "unité traitée", 38, 'b', 'l', bold=True)
    b.line([(190, 259), (400, 249), (600, 279), (800, 309), (1000, 339)], 'o', 6, dash=True)
    b.text(440, 100, "témoin synthétique : moyenne pondérée des témoins, poids positifs, de somme un", 36, 'o', 'l', bold=True)
    c.line([(1000, 339), (1170, 368), (1340, 398), (1500, 428)], 'o', 6, dash=True); c.text(1515, 412, "synthétique", 38, 'o', 'l', bold=True)
    c.arrow((1340, 408), (1340, 490), 'r', 7, both=True); c.text(1362, 452, "effet", 50, 'r', 'l', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. En trait épais, l'unité traitée. En gris, les unités témoins disponibles : aucune ne lui ressemble vraiment.", a),
        B("On cherche des poids, positifs et de somme un, tels que la moyenne pondérée des témoins colle à l'unité traitée avant le traitement. C'est le témoin synthétique, en pointillé.", b),
        B("Après le traitement, le témoin synthétique prolonge la trajectoire sans le programme. L'écart entre les deux courbes est l'effet.", c)])

# ---------------------------------------------------------------- 15 : dose-reponse
def e15():
    a, b, c = L3(); rs = np.random.RandomState(15)
    a.axes(170, 680, 1660, 90, "dose d'engrais", "rendement")
    xs = np.linspace(270, 1490, 30); a.dots([(x, 600 - .36 * (x - 250) + rs.uniform(-34, 34)) for x in xs], 10, 'gris', dur=.9)
    b.line([(250, 600), (1500, 150)], 'r', 6, dash=True); b.text(990, 235, "comparaison brute : trop raide", 42, 'r', 'r', bold=True)
    c.line([(250, 500), (1500, 250)], 'g', 8); c.text(1100, 440, "fonction dose-réponse", 46, 'g', 'l', bold=True)
    c.line([(500, 450), (700, 450), (700, 410)], 'k', 4, wob=0); c.arrow((640, 585), (640, 462), 'k', 4)
    c.text(430, 615, "pente = effet d'un kilo d'engrais de plus", 40, 'k', 'l')
    return S(TI, [
        B("Reprenons l'idée en image. En abscisse, la dose d'engrais. En ordonnée, le rendement. Chaque point est un ménage.", a),
        B("Mais les ménages qui dosent fort sont aussi les mieux dotés. La pente du nuage brut est trop raide : elle mêle l'effet de l'engrais et leur avantage de départ.", b),
        B("Après pondération, on obtient la fonction dose-réponse : le rendement moyen que l'on aurait à chaque dose, si tous les ménages la recevaient. Sa pente est l'effet d'un kilo de plus.", c)])

# ---------------------------------------------------------------- 16 : discontinuite dans la pente
def e16():
    a, b, c = L3()
    def arc(L, cx, cy, r, a0, a1, col='r'):
        ts = np.linspace(math.radians(a0), math.radians(a1), 20); L.line([(cx + r * math.cos(t), cy + r * math.sin(t)) for t in ts], col, 6, wob=0)
    a.text(445, 70, "la règle", 46, 'b', 'c', bold=True); a.axes(90, 640, 800, 120, "superficie", "subvention")
    a.line([(450, 640), (450, 140)], 'gris', 4, dash=True); a.text(450, 678, "seuil", 40, 'gris', 'c')
    a.line([(130, 600), (450, 300), (760, 300)], 'b', 8)
    b.text(1345, 70, "le résultat", 46, 'g', 'c', bold=True); b.axes(990, 640, 1700, 120, "superficie", "résultat")
    b.line([(1350, 640), (1350, 140)], 'gris', 4, dash=True); b.text(1350, 678, "seuil", 40, 'gris', 'c')
    b.line([(1030, 590), (1350, 330), (1660, 250)], 'g', 8); b.line([(1350, 330), (1560, 160)], 'gris', 4, dash=True)
    arc(c, 450, 300, 74, 137, 0); arc(c, 1350, 330, 150, -39, -14.5)
    c.text(890, 765, "effet  =  changement de pente du résultat  ÷  changement de pente de la subvention", 40, 'r', 'c', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. D'abord la règle : la subvention augmente avec la superficie, puis elle plafonne. Au seuil, pas de saut, mais un coude.", a),
        B("Ensuite le résultat. Si la subvention agit, sa courbe doit se casser au même endroit.", b),
        B("On mesure l'angle de chaque coude. L'effet est un rapport : le changement de pente du résultat, divisé par le changement de pente de la subvention.", c)])

# ---------------------------------------------------------------- 17 : changements dans les changements
def e17():
    a, b, c = L3(); Y1, Y2 = 330, 745
    bell = lambda base, mu, sg, amp: (lambda x: base - amp * math.exp(-(x - mu) ** 2 / (2. * sg * sg)))
    a.text(30, 250, "Témoins", 46, 'o', 'l', bold=True); a.arrow((200, Y1), (1660, Y1), 'k', 4)
    a.curve(bell(Y1, 520, 90, 215), 250, 800, n=60, c='gris', w=6, wob=0); a.text(520, 88, "avant", 40, 'gris', 'c', bold=True)
    a.curve(bell(Y1, 880, 140, 150), 470, 1300, n=60, c='o', w=6, wob=0); a.text(880, 150, "après", 40, 'o', 'c', bold=True)
    for k, (x0, x1) in enumerate(((459, 786), (520, 880), (581, 974))):
        b.line([(x0, Y1 - 10), (x0, Y1 + 10)], 'g', 5, dur=.05, wob=0); b.arrow((x0, Y1 + 30 + 30 * k), (x1, Y1 + 30 + 30 * k), 'g', 5)
    b.text(1010, Y1 + 62, "à chaque rang, son déplacement", 38, 'g', 'l', bold=True)
    c.text(30, 665, "Traités", 46, 'b', 'l', bold=True); c.arrow((200, Y2), (1660, Y2), 'k', 4); c.text(1660, Y2 + 38, "résultat", 38, 'k', 'r')
    c.curve(bell(Y2, 640, 90, 190), 370, 920, n=60, c='gris', w=5, wob=0); c.text(640, 528, "avant", 40, 'gris', 'c', bold=True)
    c.curve(bell(Y2, 1067, 140, 125), 660, 1480, n=60, c='b', w=5, dash=True, wob=0); c.text(1040, 592, "sans programme", 38, 'b', 'r')
    c.curve(bell(Y2, 1250, 140, 125), 840, 1650, n=60, c='b', w=7, wob=0); c.text(1290, 592, "observé", 38, 'b', 'l', bold=True)
    c.arrow((1070, 680), (1248, 680), 'r', 6, both=True); c.text(1159, 714, "effet", 40, 'r', 'c', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Voici la distribution du résultat chez les témoins, avant puis après. Entre les deux dates, elle s'est déplacée, et pas de la même façon à chaque rang.", a),
        B("On retient ce déplacement rang par rang. Sur ce schéma, le ménage du bas de la distribution avance un peu, celui du haut avance davantage.", b),
        B("On applique ensuite le même déplacement aux traités, selon leur rang. On obtient leur distribution sans programme, en pointillé. L'écart avec leur distribution observée donne l'effet, à chaque niveau de la distribution.", c)])

# ---------------------------------------------------------------- 18 : interferences
def e18():
    a, b, c = L3(); tr = {(0, 1), (1, 3), (2, 0), (2, 2)}; P = lambda i, j: (200 + j * 190, 235 + i * 155)
    a.text(490, 45, "Village traité", 46, 'b', 'c', bold=True); a.rect(80, 85, 900, 600, 'b', 5)
    for i in range(3):
        for j in range(4): a.person(*P(i, j), 96, 'b' if (i, j) in tr else 'k', 'b' if (i, j) in tr else 'w')
    a.text(490, 640, "en bleu : les ménages qui reçoivent le programme", 36, 'b', 'c')
    vo = [((0, 1), (0, 0)), ((0, 1), (0, 2)), ((1, 3), (0, 3)), ((1, 3), (1, 2)), ((2, 0), (1, 0)), ((2, 2), (2, 1)), ((2, 2), (2, 3)), ((0, 1), (1, 1))]
    for s, t in vo:
        ps, pt = P(*s), P(*t); p0 = np.array([ps[0], ps[1] - 48.]); p1 = np.array([pt[0], pt[1] - 48.]); u = (p1 - p0) / np.hypot(*(p1 - p0))
        b.arrow(p0 + u * 52, p1 - u * 56, 'o', 5, dash=True, head=18)
    for t in sorted({t for _, t in vo}): b.circle((P(*t)[0], P(*t)[1] - 46), 64, c='o', w=4)
    c.text(1380, 45, "Village témoin pur", 46, 'gris', 'c', bold=True); c.rect(1060, 85, 1700, 600, 'gris', 5)
    for i in range(3):
        for j in range(3): c.person(1180 + j * 200, 235 + i * 155, 96, 'gris', 'gris')
    c.text(890, 705, "effet direct : traités contre témoins purs", 40, 'b', 'c', bold=True)
    c.text(890, 760, "débordement : voisins non traités contre témoins purs", 40, 'o', 'c', bold=True)
    return S(TI, [
        B("Reprenons l'idée en image. Un village, et ses ménages. Certains reçoivent le programme : ils sont en bleu.", a),
        B("Mais les traités parlent à leurs voisins. Le savoir circule, les prix du village changent. Les témoins du même village sont touchés à leur tour.", b),
        B("Il faut donc un témoin pur : un village où personne n'est traité. Comparer les trois situations sépare l'effet direct de l'effet de débordement.", c)])

# ---------------------------------------------------------------- 19 : mediation
def e19():
    a, b, c = L3(); T, Y, M, U = (300, 520), (1480, 520), (890, 215), (1500, 190)
    a.node(*T, 'T', "Bon de subvention", c='g'); a.node(*Y, 'Y', "Rendement")
    b.node(*M, 'M', None, c='b'); b.text(M[0], 112, "Adoption des semences : le médiateur", 42, 'b', 'c')
    b.link(T, M, c='b', w=7); b.link(M, Y, c='b', w=7); b.text(890, 345, "effet indirect", 46, 'b', 'c', bold=True)
    c.link(T, Y, c='o', w=7); c.text(890, 565, "effet direct", 46, 'o', 'c', bold=True)
    c.text(890, 690, "effet total  =  effet direct  +  effet indirect", 48, 'k', 'c', bold=True)
    c.node(*U, 'U', None, c='r', r=48, dash=True, fill=False, size=48); c.text(1570, 190, "inobservés ?", 36, 'r', 'l')
    c.arrow((1444, 193), (962, 212), 'r', 4, dash=True); c.arrow((1497, 244), (1484, 448), 'r', 4, dash=True)
    c.text(890, 765, "le médiateur n'est pas tiré au sort : c'est l'hypothèse fragile", 38, 'r', 'c')
    return S(TI, [
        B("Voyons-le sur un dessin. À gauche, le bon de subvention. À droite, le rendement.", a),
        B("Premier chemin : le bon fait adopter les semences améliorées, et les semences augmentent le rendement. C'est l'effet indirect, qui passe par le médiateur.", b),
        B("Second chemin : tout ce que le bon change sans passer par les semences. C'est l'effet direct. La somme des deux donne l'effet total. Attention : le médiateur, lui, n'est pas tiré au sort.", c)])

# ---------------------------------------------------------------- 20 : double apprentissage automatique
def e20():
    a, b, c = L3(); rs = np.random.RandomState(20)
    for r in range(3):
        for k in range(5):
            x0, y0 = 120 + k * 150, 60 + r * 82; a.rect(x0, y0, x0 + 150, y0 + 62, 'k', 4, fill=('o' if k == r else 'b'))
    a.text(930, 90, "bleu : l'algorithme apprend", 40, 'b', 'l', bold=True); a.text(930, 172, "orange : il prédit", 40, 'o', 'l', bold=True)
    a.text(930, 254, "puis on tourne : chaque bloc est prédit une fois", 40, 'k', 'l')
    b.rect(120, 360, 820, 470, 'b', 5); b.text(470, 414, "résidu de Y  =  Y  −  prédiction de Y", 40, 'b', 'c', bold=True)
    b.rect(960, 360, 1660, 470, 'b', 5); b.text(1310, 414, "résidu de D  =  D  −  prédiction de D", 40, 'b', 'c', bold=True)
    b.text(890, 320, "Y : le résultat        D : le traitement", 36, 'gris', 'c')
    c.arrow((470, 478), (640, 560), 'gris', 4); c.arrow((1310, 478), (900, 556), 'gris', 4)
    c.arrow((480, 762), (1010, 762), 'k', 5); c.arrow((480, 762), (480, 520), 'k', 5); c.text(1010, 798, "résidu de D", 36, 'k', 'r'); c.text(456, 580, "résidu de Y", 36, 'k', 'r')
    xs = np.linspace(520, 950, 14); c.dots([(x, 742 - .42 * (x - 510) + rs.uniform(-20, 20)) for x in xs], 9, 'gris', dur=.5)
    c.line([(505, 744), (965, 551)], 'g', 7); c.text(1080, 625, "pente = effet du traitement", 46, 'g', 'l', bold=True)
    c.text(1080, 685, "les contrôles sont neutralisés", 38, 'gris', 'l')
    return S(TI, [
        B("Reprenons l'idée en image. On coupe l'échantillon en blocs. Les algorithmes apprennent sur certains blocs, et prédisent sur le bloc restant. Puis on tourne.", a),
        B("Deux prédictions sont faites : celle du résultat, et celle du traitement. On ne garde que ce que les contrôles n'expliquent pas : les deux résidus.", b),
        B("On régresse enfin un résidu sur l'autre. La pente de cette droite est l'effet du traitement, nettoyé de l'influence des contrôles.", c)])

# ---------------------------------------------------------------- 21 : effets heterogenes et ciblage
def e21():
    a, b, c = L3(); f = lambda x: 600 - 420 / (1 + math.exp(-(x - 900) / 190.)); XC = 748
    a.axes(170, 660, 1660, 90, "profil du ménage", "effet du crédit")
    a.line([(190, 380), (1600, 380)], 'gris', 5, dash=True); a.text(200, 345, "effet moyen : le même pour tous", 40, 'gris', 'l', bold=True)
    b.curve(f, 190, 1600, n=60, c='b', w=8); b.text(1590, 138, "effet selon le profil", 46, 'b', 'r', bold=True)
    c.fill([(XC, 110), (1600, 110), (1600, 658), (XC, 658)], 'g', .32)
    c.line([(190, 470), (1600, 470)], 'r', 5); c.text(200, 506, "coût par ménage", 40, 'r', 'l', bold=True)
    c.line([(XC, 660), (XC, 110)], 'g', 4, dash=True)
    c.text(1190, 590, "à cibler : le gain dépasse le coût", 44, 'g', 'c', bold=True); c.text(460, 628, "gain inférieur au coût", 38, 'gris', 'c')
    return S(TI, [
        B("Reprenons l'idée en image. L'effet moyen est une seule ligne horizontale : le même gain supposé pour tous.", a),
        B("L'effet conditionnel, lui, varie avec le profil. Sur ce schéma, il monte : certains ménages gagnent beaucoup, d'autres presque rien.", b),
        B("Ajoutons le coût du crédit par ménage. La règle de ciblage s'en déduit : servir d'abord les profils dont le gain dépasse le coût.", c)])

# ---------------------------------------------------------------- 22 : forets causales
def e22():
    a, b, c = L3(); LX = (330, 670, 1280)
    a.rect(640, 55, 1140, 145, 'k', 5, fill='j'); a.text(890, 98, "Éducation élevée ?", 42, 'k', 'c', bold=True)
    a.line([(790, 145), (500, 250)], 'k', 5); a.text(600, 180, "non", 38, 'k', 'c'); a.line([(990, 145), (1280, 425)], 'k', 5); a.text(1190, 270, "oui", 38, 'k', 'c')
    a.rect(270, 250, 730, 340, 'k', 5, fill='j'); a.text(500, 293, "Grande exploitation ?", 42, 'k', 'c', bold=True)
    a.line([(420, 340), (330, 425)], 'k', 5); a.text(335, 375, "non", 38, 'k', 'c'); a.line([(580, 340), (670, 425)], 'k', 5); a.text(668, 375, "oui", 38, 'k', 'c')
    for x, h, lab in zip(LX, (50, 110, 180), ("effet faible", "effet moyen", "effet fort")):
        b.rect(x - 110, 430, x + 110, 640, 'g', 5); b.rect(x - 45, 628 - h, x + 45, 628, 'b', 4, fill='b'); b.text(x, 676, lab, 40, 'b', 'c', bold=True)
    b.text(1520, 520, "une feuille =", 36, 'g', 'l'); b.text(1520, 562, "un groupe", 36, 'g', 'l'); b.text(1520, 604, "homogène", 36, 'g', 'l')
    for i in range(6):
        x = 200 + i * 105; c.line([(x, 800), (x, 772)], 'o', 6, dur=.05, wob=0); c.line([(x - 34, 772), (x, 716), (x + 34, 772), (x - 34, 772)], 'g', 5, dur=.14, wob=0)
    c.arrow((800, 762), (910, 762), 'k', 6); c.text(935, 742, "la forêt : moyenne de centaines d'arbres,", 38, 'k', 'l', bold=True); c.text(935, 788, "un effet estimé pour chaque ménage", 38, 'k', 'l', bold=True)
    return S(TI, [
        B("Voyons-le sur un dessin. Un arbre pose des questions successives. Éducation élevée, ou non ? Grande exploitation, ou petite ? Chaque réponse sépare l'échantillon.", a),
        B("Au bout de chaque branche, une feuille : un groupe de ménages semblables, avec son propre effet estimé.", b),
        B("Un seul arbre est instable. La forêt en construit des centaines, sur des sous-échantillons différents, et fait la moyenne. Chaque ménage reçoit ainsi son effet individuel estimé.", c)])

ILL = {12: [(0, e12)], 13: [(0, e13)], 14: [(0, e14)], 15: [(0, e15)], 16: [(0, e16)], 17: [(0, e17)], 18: [(0, e18)], 19: [(0, e19)],
       20: [(0, e20)], 21: [(0, e21)], 22: [(0, e22)]}
