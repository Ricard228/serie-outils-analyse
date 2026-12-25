# -*- coding: utf-8 -*-
"""Assemble le dossier causalite-econometrie-stata/ du depot serie-outils-analyse."""
import os, shutil, subprocess, sys, glob
sys.path.insert(0, '/home/claude/video'); sys.path.insert(0, '/home/claude/video/chrono'); sys.path.insert(0, '/home/claude/article/scripts')
sys.path.insert(0, '/home/claude/video/ill')
from run_chrono import ORDER, SRC
import ill_a, ill_b, ill_c
ILL = {}; [ILL.update(m.ILL) for m in (ill_a, ill_b, ill_c)]
REPO = '/home/claude/serie-outils-analyse'; D = os.path.join(REPO, 'causalite-econometrie-stata')
ART = '/home/claude/article'; VID = '/home/claude/video'
META = {  # numero : (reference fondatrice, commandes Stata, etat)
 0: ("Reichenbach (1956), Rubin (1974)", "", ""),
 1: ("Neyman (1923), Fisher (1935)", "`regress`, `dtable`, `permute`, `power`", "Exécuté"),
 2: ("Wright (1928)", "`ivregress`, `estat firststage`, `estat weakrobust`", "Exécuté"),
 3: ("Mundlak (1961)", "`xtreg, fe`, option `absorb()`, `reghdfe`", "Exécuté ; `reghdfe` à valider"),
 4: ("Thistlethwaite et Campbell (1960)", "`rdrobust`, `rdplot`, `rddensity`", "Exécuté"),
 5: ("Heckman (1976, 1979)", "`heckman`, `etregress`, `cfregress`", "`cfregress` exécuté ; `heckman`, `etregress` à valider"),
 6: ("Rosenbaum et Rubin (1983)", "`teffects psmatch`, `teffects nnmatch`, `psmatch2`", "Exécuté ; `psmatch2` à valider"),
 7: ("Ashenfelter et Card (1985), Card et Krueger (1994)", "`didregress`, `estat ptrends`, `xthdidregress`", "Exécuté"),
 8: ("Horvitz et Thompson (1952), Robins, Rotnitzky et Zhao (1994), Wooldridge (2007)", "`teffects ipw`, `teffects ipwra`, `tebalance`", "Exécuté"),
 9: ("Robins, Rotnitzky et Zhao (1994)", "`teffects ra`, `teffects aipw`, `tebalance`, `teoverlap`", "Exécuté"),
 10: ("Imbens et Angrist (1994), Abadie (2003)", "`lateffects`, `latebalance`, `cfregress`", "Exécuté"),
 11: ("Manski (1990), Lee (2009)", "`leebounds`", "Exécuté"),
 12: ("Lee (1978), Maddala (1983), Lokshin et Sajaia (2004)", "`movestay`, `mspredict`", "À valider"),
 13: ("Heckman et Vytlacil (1999, 2005)", "`mtefe`", "À valider"),
 14: ("Abadie et Gardeazabal (2003), Abadie, Diamond et Hainmueller (2010)", "`synth`, `synth_runner`, `sdid`", "Exécuté ; valeurs du cas à plusieurs unités non chiffrées"),
 15: ("Hirano et Imbens (2004)", "`regress` pondérée, `margins`, `marginsplot`", "Exécuté"),
 16: ("Nielsen, Sørensen et Taber (2010), Card, Lee, Pei et Weber (2015)", "`rdrobust, deriv(1)`", "À valider"),
 17: ("Athey et Imbens (2006)", "`cic`", "À valider"),
 18: ("Hudgens et Halloran (2008)", "`regress, vce(cluster)`, `lincom`", "Exécuté"),
 19: ("Imai, Keele et Yamamoto (2010)", "`mediate`", "Exécuté"),
 20: ("Chernozhukov et coauteurs (2018)", "`dsregress`, `xporegress`, `poivregress`, `ddml`", "Exécuté ; `ddml` à valider"),
 21: ("Chernozhukov et coauteurs (2018), Athey, Tibshirani et Wager (2019)", "`cate`, `estat gatetest`, `estat policyeval`", "Exécuté"),
 22: ("Wager et Athey (2018), Athey, Tibshirani et Wager (2019)", "`cate`, `categraph`, `estat classification`", "Exécuté"),
 23: ("Oster (2019), Cinelli et Hazlett (2020)", "`sensemakr`, `psacalc`", "Exécuté"),
 24: ("Goodman-Bacon (2021)", "`estat bdecomp`, `wildbootstrap()`, `xthdidlogit`, `xtswitchdid`", "Exécuté"),
 25: ("Callaway et Sant'Anna (2021)", "`csdid`, `xthdidregress`", "Exécuté"),
 26: ("Sun et Abraham (2021)", "`eventstudyinteract`", "À valider"),
 27: ("de Chaisemartin et D'Haultfœuille (2020, 2024)", "`xtswitchdid`, `did_multiplegt_dyn`", "Exécuté ; `did_multiplegt_dyn` à valider"),
 28: ("Borusyak, Jaravel et Spiess (2024)", "`did_imputation`, `event_plot`", "À valider"),
 29: ("Arkhangelsky et coauteurs (2021)", "`sdid`", "Exécuté"),
 30: ("Ben-Michael, Feller et Rothstein (2021)", "`allsynth`, `augsynth` (R)", "À valider"),
 31: ("Athey et coauteurs (2021), Liu, Wang et Xu (2024)", "`fect`", "À valider"),
 32: ("Rambachan et Roth (2023)", "`honestdid`", "À valider"),
}
PER = {0: "Ouverture", 1: "I. Les fondations (années 1920 à 1983)", 7: "II. La révolution de la crédibilité (1985 à 2010)", 20: "III. La frontière récente (2018 à aujourd'hui)"}
def dur(f):
    s = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
    return s, f"{int(s // 60)} min {int(round(s % 60)):02d} s"
if os.path.isdir(D): shutil.rmtree(D)
for sub in ('videos', 'documents', 'dofiles', 'latex', 'sources_videos'): os.makedirs(os.path.join(D, sub))
rows = []; tot = 0; narr = ["# Texte de la voix off de la série vidéo", "", "Narration des trente-trois vidéos, dans l'ordre chronologique de la série. Voix de synthèse, sous-titres incrustés.", ""]
for n, key, titre, slug in ORDER:
    titre = titre or SRC[key][0]; f = f"{n:02d}_{slug}.mp4"; src = os.path.join(VID, 'out', 'final3', f)
    assert os.path.exists(src), src
    shutil.copy(src, os.path.join(D, 'videos', f)); s, d = dur(src); tot += s
    if n in PER: rows.append(f"| | **{PER[n]}** | | | | |")
    ref, cmd, etat = META[n]
    rows.append(f"| {n:02d} | [{titre}](https://ricard228.github.io/serie-outils-analyse/causalite/?v={n:02d}) | {ref} | {cmd} | {etat} | {d} |")
    narr += [f"## {n:02d}. {titre}", "", f"Fichier : `videos/{f}`", ""]
    seq = []
    for i, sc in enumerate(SRC[key][2]):
        seq.append((sc, False)); seq += [(fn(), True) for after, fn in ILL.get(n, []) if after == i]
    for i, (sc, dessin) in enumerate(seq, 1):
        narr += [f"### {i}. {sc.title}" + (" (scène dessinée et animée)" if dessin else ""), ""]
        for b in sc.beats: narr += [b.narr, ""]
open(os.path.join(D, 'documents', 'texte_voix_off_serie_video.md'), 'w', encoding='utf-8').write("\n".join(narr))
# documents
shutil.copy(os.path.join(ART, 'article.pdf'), os.path.join(D, 'documents', 'Causalite_en_econometrie_article.pdf'))
shutil.copy(os.path.join(ART, 'didacticiel.pdf'), os.path.join(D, 'documents', 'Causalite_en_econometrie_didacticiel.pdf'))
shutil.copy(os.path.join(VID, 'out', 'verification_liste_modeles.md'), os.path.join(D, 'documents', 'verification_liste_modeles.md'))
# do-files et journal
for f in sorted(glob.glob(os.path.join(ART, 'dofiles', '*.do'))): shutil.copy(f, os.path.join(D, 'dofiles'))
shutil.copy('/mnt/user-data/uploads/661a4ead-1794591706306_verification_execution.log', os.path.join(D, 'dofiles', 'journal_execution_Stata_13nov2026.log'))
# latex
for f in ('article.tex', 'didacticiel.tex', 'resultats.tex'): shutil.copy(os.path.join(ART, f), os.path.join(D, 'latex'))
for sub in ('tables', 'figs', 'scripts'): shutil.copytree(os.path.join(ART, sub), os.path.join(D, 'latex', sub), ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
# sources des videos
for f in ('wb.py', 'draw.py', 'add_ill.py', 'mk_pages.py', 'snips.py', 'mk_chrono.py', 'run_chrono.py', 'cards.py', 'assemble_repo.py', 'serie_a.py', 'serie_b.py', 'serie_c.py', 'serie_d.py', 'scripts2/figs_ill.py'):
    shutil.copy(os.path.join(VID, f), os.path.join(D, 'sources_videos'))
os.makedirs(os.path.join(D, 'sources_videos', 'chrono')); os.makedirs(os.path.join(D, 'sources_videos', 'ill'))
for f in glob.glob(os.path.join(VID, 'ill', 'ill_[abc].py')): shutil.copy(f, os.path.join(D, 'sources_videos', 'ill'))
for f in glob.glob(os.path.join(VID, 'chrono', '*.py')): shutil.copy(f, os.path.join(D, 'sources_videos', 'chrono'))
readme = f"""# Causalité en économétrie : du hasard au choix

Article, didacticiel, do-files Stata 19.5 et série de trente-trois vidéos sur tableau blanc consacrés aux méthodes d'évaluation d'impact, de l'expérimentation randomisée aux méthodes quasi expérimentales les plus récentes.

Auteur : **Kossi Nevame AGBENU**, Ing. Agronome (UL), MSc. Économiste (UTS), MSc. Data Scientist (HEC Rabat) ; spécialiste en agronomie, économie et data science (Lomé, Togo).

L'article est une synthèse méthodologique originale en français, inspirée de la conférence Nobel de Guido Imbens (2021) ; il n'en constitue pas une traduction. Chaque méthode y est accompagnée de ses commandes Stata 19 et StataNow 19.5 et d'un cas d'application sur données simulées.

## Contenu du dossier

| Dossier | Contenu |
|---------|---------|
| [`videos/`](videos/) | 33 vidéos (durée totale : {int(tot // 60)} minutes) : une vidéo d'ouverture historique (00) et 32 épisodes numérotés selon la chronologie des méthodes |
| [`documents/`](documents/) | Article (79 pages), didacticiel en 14 fiches (33 pages), texte de la voix off, note de vérification de la liste des modèles |
| [`dofiles/`](dofiles/) | 24 do-files d'application, fichier maître, deux fichiers de validation et journal d'exécution du 13 novembre 2026 |
| [`latex/`](latex/) | Sources LaTeX de l'article et du didacticiel, tableaux, figures et scripts de génération |
| [`sources_videos/`](sources_videos/) | Scripts Python qui produisent les vidéos (moteur de tableau blanc, dessins animés, épisodes, figures d'illustration) |

## Les vidéos, dans l'ordre chronologique

**Lecture en ligne, directement dans le navigateur : <https://ricard228.github.io/serie-outils-analyse/causalite/>.** Chaque titre du tableau ouvre la vidéo correspondante dans ce lecteur (adresse de la forme `…/causalite/?v=07`) ; les fichiers eux-mêmes sont dans [`videos/`](videos/).

Le numéro de chaque vidéo suit la chronologie des méthodes. La vidéo 00 pose les fondements (principe de la cause commune et causalité probabiliste de Reichenbach, 1956 ; résultats potentiels de Rubin, 1974), raconte l'histoire des méthodes et annonce les épisodes. Chaque vidéo s'ouvre sur une carte de titre portant le nom de l'auteur.

| N° | Vidéo | Référence fondatrice | Commandes Stata | État d'exécution | Durée |
|----|-------|----------------------|-----------------|------------------|-------|
""" + "\n".join(rows) + """

Chaque épisode suit la même progression : question, hypothèse, forme des données, code Stata, lecture de la sortie, pièges à éviter. Après la scène d'introduction, une scène dessinée et animée, intitulée « L'idée en image », construit trait par trait le schéma de la méthode (graphe causal, pictogrammes, courbes, tableaux de panel) au rythme de la narration ; la vidéo d'ouverture en contient deux, consacrées à la cause commune et aux résultats potentiels.

## État d'exécution et limites

- **Exécuté** : la commande figure dans le journal Stata 19.5 du 13 novembre 2026 ([`dofiles/journal_execution_Stata_13nov2026.log`](dofiles/journal_execution_Stata_13nov2026.log)) ; la sortie montrée dans la vidéo en provient.
- **À valider** : la syntaxe a été vérifiée sur la documentation du module, mais la commande n'a pas encore été exécutée. Ces commandes sont réunies dans [`dofiles/26_validation_modeles_complementaires.do`](dofiles/26_validation_modeles_complementaires.do). La vidéo le signale à l'écran.
- Les données des cas pratiques sont **simulées** à des fins pédagogiques, de sorte que la valeur vraie de chaque effet est connue. Les jeux `akc`, `smoking` et `smallg` sont des exemples fournis avec Stata ou avec les modules.
- Les figures portant la mention « Illustration simulée (Python) » ou « Schéma de principe » ne sont pas des résultats Stata. Il en va de même des scènes dessinées « L'idée en image » : ce sont des schémas pédagogiques, dont les courbes et les proportions n'ont pas de valeur numérique, à l'exception des bornes de l'épisode 11, reprises du journal d'exécution.
- Dans l'épisode 14, les valeurs du contrôle synthétique à plusieurs unités traitées ne sont pas chiffrées : seuls les graphiques et le code sont présentés.
- La voix off est une voix de synthèse.
- La note [`documents/verification_liste_modeles.md`](documents/verification_liste_modeles.md) détaille, modèle par modèle, la vérification des syntaxes et les corrections apportées.

## Reproduire les résultats

1. Placer le contenu de `dofiles/` dans un dossier de travail et exécuter `00_master.do` sous Stata 19.5 (les modules communautaires nécessaires sont installés par ce fichier).
2. Exécuter `25_validation_didacticiel.do`, puis `26_validation_modeles_complementaires.do` après avoir mis la macro `installer` à 1 lors de la première exécution.
3. Les journaux sont écrits dans `resultats/journaux/` et les figures dans `resultats/figures/`.
"""
assert '—' not in readme
open(os.path.join(D, 'README.md'), 'w', encoding='utf-8').write(readme)
print('duree totale', round(tot / 60, 1), 'min'); print(subprocess.check_output(['du', '-sh', D]).decode())
