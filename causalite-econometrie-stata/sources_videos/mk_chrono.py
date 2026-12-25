# -*- coding: utf-8 -*-
"""Genere chrono/chrono_{a,b,c,d}.py : memes episodes, renvois ajustes a la numerotation chronologique."""
import re, io
R = {
'serie_a.py': [
 ("Bonjour et bienvenue dans cette série. Chaque épisode présente", "Bonjour. Chaque épisode de cette série présente"),
 ("(épisode 3)", "(épisode 23)"),
 ("L'épisode précédent supposait que toutes les variables importantes étaient observées.", "L'épisode 9 supposait que toutes les variables importantes étaient observées."),
 ("L'épisode précédent a montré que l'instrument mesure l'effet pour les conformistes.", "L'épisode 2 a montré que l'instrument mesure l'effet pour les conformistes."),
],
'serie_b.py': [
 ("L'épisode suivant montre pourquoi.", "L'épisode 24 montre pourquoi."),
 ("Bonjour. L'épisode précédent s'est terminé sur un avertissement. Voyons-le de près.", "Bonjour. L'épisode 7 s'est terminé sur un avertissement : quand les entrées sont échelonnées, la régression classique devient trompeuse. Voyons-le de près."),
 ("Bonjour, et bienvenue dans ce dernier épisode. Nous savons mesurer un effet.", "Bonjour. Nous savons mesurer un effet."),
 ("S(\"Vue d'ensemble, et fin de la série\"", "S(\"Vue d'ensemble\""),
 (re.compile(r"Cette série s'achève ici\. De l'expérimentation randomisée à la médiation.*?Merci de l'avoir suivie\."),
  "Ici s'achève la deuxième période de notre chronologie. Les épisodes suivants abordent les méthodes les plus récentes, à commencer par le double apprentissage automatique."),
],
'serie_c.py': [
 (re.compile(r"Bonjour\. Cette seconde partie de la série complète la première.*?le modèle à effets fixes\."),
  "Bonjour. Voici l'un des modèles les plus anciens et les plus utilisés de l'économétrie appliquée : le modèle à effets fixes sur données de panel."),
 ("Seconde partie : les modèles qui n'avaient pas encore leur épisode", "Années 1960 : comparer chaque unité à elle-même"),
 ("la différence de différences de l'épisode 9 a donné un effet de 70.", "la différence de différences, présentée dans l'épisode 7, donne un effet de 70."),
 ("Ici, exécutée dans l'épisode 5, l'estimation", "Ici, exécutée dans l'épisode 2, l'estimation"),
 ("C'est l'objet des épisodes 10, et 23 à 26.", "C'est l'objet des épisodes 24 à 28."),
 ("épisodes 10 et 23 à 26", "épisodes 24 à 28"),
 ("a été exécutée dans l'épisode 6.", "est présentée dans l'épisode 10."),
 ("l'estimation par instrument de l'épisode 5", "l'estimation par instrument de l'épisode 2"),
 ("comparer à l'épisode 5", "comparer à l'épisode 2"),
 ("Bonjour. Le modèle de l'épisode précédent suppose", "Bonjour. Le modèle de traitement endogène de l'épisode 5 suppose"),
 ("voir l'épisode 18", "voir l'épisode 13"),
 ("l'effet local de l'épisode 5", "l'effet local de l'épisode 2"),
 ("Dans l'épisode 8, le traitement sautait", "Dans l'épisode 4, le traitement sautait"),
 ("celle de l'épisode 8, que voici", "celle de l'épisode 4, que voici"),
 ("exécutée dans l'épisode 8", "exécutée dans l'épisode 4"),
 ("Dans l'épisode 2, nous avons ajusté", "Dans l'épisode 9, nous avons ajusté"),
 ("des estimations de l'épisode 2.", "des estimations de l'épisode 9."),
 ("Dans l'épisode 13, nous avions choisi", "Dans l'épisode précédent, nous avions choisi"),
 ("que l'épisode 2. Hors de Stata", "que l'épisode 9. Hors de Stata"),
 ("même hypothèse que l'épisode 2", "même hypothèse que l'épisode 9"),
],
'serie_d.py': [
 ("Nous l'avons vu dans l'épisode 10.", "Nous l'avons vu dans l'épisode 24."),
 ("Le contrôle synthétique de l'épisode 11", "Le contrôle synthétique de l'épisode 14"),
 ("la commande de l'épisode 11", "la commande de l'épisode 14"),
 ("Reprenons celle de l'épisode 23.", "Reprenons celle de l'épisode 25."),
 ("Trente épisodes", "Trente-deux épisodes"),
],
}
for f, reps in R.items():
    s = open(f, encoding='utf-8').read()
    for a, b in reps:
        if hasattr(a, 'sub'):
            assert len(a.findall(s)) == 1, (f, a.pattern[:40], len(a.findall(s))); s = a.sub(lambda m: b, s)
        else:
            assert s.count(a) == 1, (f, a[:50], s.count(a)); s = s.replace(a, b)
    left = re.findall(r"épisodes? \d+[^\"']{0,30}", s)
    print(f, 'renvois numerotes restants :', left)
    open('chrono/chrono_' + f[-4], 'w', encoding='utf-8')
    open('chrono/chrono_%s.py' % f[6], 'w', encoding='utf-8').write(s)
