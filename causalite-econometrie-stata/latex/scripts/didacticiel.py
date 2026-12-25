# -*- coding: utf-8 -*-
import re, sys
sys.path.insert(0,'scripts')
from logsnip import out
pre=open('/tmp/preamble.tex',encoding='utf-8').read()
pre=pre.replace("Causalité en économétrie : méthodes et mise en œuvre sous Stata","Didacticiel : inférence causale pas à pas sous Stata")
pre+=r"""
\lstdefinestyle{sortie}{language={},basicstyle=\ttfamily\fontsize{6.9}{8.1}\selectfont\color{black},backgroundcolor=\color{white},
  frame=single,rulecolor=\color{gris},numbers=none,keywordstyle={},commentstyle={},stringstyle={},breaklines=false,columns=fullflexible,keepspaces=true,
  xleftmargin=2pt,xrightmargin=2pt,aboveskip=0.5em,belowskip=0.5em,showstringspaces=false}
\newcommand{\rub}[1]{\par\smallskip\noindent{\bfseries\color{bleu}#1}\quad}
\newtcolorbox{pieges}{enhanced,colback=white,colframe=orange,boxrule=0pt,leftrule=2.2pt,arc=0pt,left=8pt,right=8pt,top=4pt,bottom=4pt,before skip=0.7em,after skip=0.8em,fontupper=\small}
\newcounter{fiche}
\newcommand{\fiche}[1]{\clearpage\refstepcounter{fiche}\section*{\color{bleu}Fiche \thefiche. #1}\addcontentsline{toc}{section}{Fiche \thefiche. #1}}
"""
def asc(l): return l.replace('–','-').replace('—','-').replace('’',"'").encode('ascii','replace').decode()
def sortie(n,keep=None,legende=None):
    o=[asc(x) for x in out(n,keep,maxw=83)]
    return "\\begin{lstlisting}[style=sortie]\n"+"\n".join(o)+"\n\\end{lstlisting}\n"
def code(c): return "\\begin{lstlisting}\n"+c.strip("\n")+"\n\\end{lstlisting}\n"
def fig(path,w,cap): return "\\begin{center}\n\\includegraphics[width=%s\\textwidth]{%s}\\\\[2pt]\n{\\footnotesize\\itshape %s}\n\\end{center}\n"%(w,path,cap)
def fig2(a,b,cap): return "\\begin{center}\n\\includegraphics[width=0.49\\textwidth]{%s}\\hfill\\includegraphics[width=0.49\\textwidth]{%s}\\\\[2pt]\n{\\footnotesize\\itshape %s}\n\\end{center}\n"%(a,b,cap)
F=[]
def fiche(titre,question,quand,base,etapes,sorties,lecture,figs,pieges):
    t="\\fiche{%s}\n"%titre
    t+="\\rub{Question.} %s\n\\rub{Quand l'utiliser.} %s\n\\rub{Base de données.} %s\n"%(question,quand,base)
    t+="\\rub{Étapes.}\n\\begin{enumerate}\\setlength{\\itemsep}{1pt}\n"+"".join("\\item %s\n"%e for e in etapes[0])+"\\end{enumerate}\n"+code(etapes[1])
    t+="\\rub{Sortie de Stata (exécution du 13 novembre 2026).}\n"+"".join(sorties)
    t+="\\begin{lecture}\n\\lect "+lecture+"\n\\end{lecture}\n"+"".join(figs)
    t+="\\begin{pieges}\n\\textbf{\\color{orange}Pièges à éviter.} "+pieges+"\n\\end{pieges}\n"
    F.append(t)
MS=r"\cmd{menages\_sim.dta}, coupe transversale de 4\,000 ménages (une ligne par ménage)"
fiche("Expérimentation randomisée","Quel est l'effet de l'offre d'un bon de subvention sur le rendement ?",
 "Le traitement a été tiré au sort. La différence de moyennes est alors sans biais ; elle mesure l'effet de l'offre (intention de traiter), non celui de l'usage.",
 MS+r" ; résultat \cmd{rdt} (kg/ha), traitement \cmd{bon} (0/1), covariables \cmd{age}, \cmd{educ}, \cmd{superf}, \cmd{femme}, \cmd{dist}.",
 (["Vérifier que le tirage a équilibré les covariables.","Estimer la différence de moyennes avec une variance robuste.","Ajuster sur les covariables centrées, en interaction avec le traitement, pour gagner en précision.","Confirmer par un test de permutation, qui ne repose sur aucune approximation.","Avant l'enquête, calculer la taille d'échantillon nécessaire."],
r"""use menages_sim, clear
dtable age educ superf i.femme dist, by(bon, tests) nformat(%9.2f mean sd)
regress rdt i.bon, vce(robust)
foreach v of varlist educ lsup dist femme {
    summarize `v', meanonly
    gen c_`v' = `v' - r(mean)
}
regress rdt i.bon##c.(c_educ c_lsup c_dist c_femme), vce(robust)
permute bon diff = _b[1.bon], reps(2000) seed(123) nodots: regress rdt i.bon
power twomeans 1500 1560, sd(450) power(0.8)
power twomeans 1500 1560, sd(450) cluster m1(20) m2(20) rho(0.05) power(0.8)"""),
 [sortie(332)],
 r"La ligne \cmd{1.bon} donne l'effet : 119,3~kg/ha, avec un intervalle de 81,3 à 157,3 qui contient la valeur vraie (104,1). La ligne \cmd{\_cons} est le rendement moyen sans bon (1\,677,9). L'ajustement de Lin donne 111,7 avec une erreur type plus faible (18,6 contre 19,4). Aucune des 2\,000 permutations n'atteint l'écart observé. Pour détecter 60~kg/ha, il faut 884 ménages par groupe, ou 1\,740 si le tirage se fait par village de 20 ménages.",
 [fig2("figs/st_permutation.pdf","figs/cas_puissance.pdf","À gauche, distribution de permutation et effet observé. À droite, courbes de puissance.")],
 r"Ne pas interpréter 119,3 comme l'effet de l'adoption : un quart seulement des ménages change de comportement (fiche~5). Si le tirage est fait par village, employer \cmd{vce(cluster village)} et permuter des villages entiers. Un test d'équilibre significatif sur cinq, comme ici pour l'éducation ($p$ = 0,026), relève du hasard et se corrige par l'ajustement.")
fiche("Sélection sur observables","Quel est l'effet de l'accès au crédit, que les ménages obtiennent selon leurs caractéristiques ?",
 "Le traitement n'est pas tiré au sort, mais on dispose des variables qui déterminent à la fois le traitement et le résultat, et chaque profil de ménage compte des traités et des non-traités.",
 MS+r" ; résultat \cmd{rdt}, traitement \cmd{credit}, covariables \cmd{educ}, \cmd{lsup}, \cmd{dist}, \cmd{femme}.",
 (["Mesurer l'écart brut, pour situer l'ampleur de la sélection.","Estimer l'effet par régression, par pondération inverse, puis par l'estimateur doublement robuste.","Contrôler l'équilibre des covariables après pondération.","Contrôler le recouvrement des scores de propension.","Recouper par l'appariement et par une sélection de covariables par lasso."],
r"""use menages_sim, clear
local X educ lsup dist i.femme
regress rdt i.credit, vce(robust)
teffects ra    (rdt `X') (credit)
teffects ipw   (rdt) (credit `X', logit)
teffects aipw  (rdt `X') (credit `X', logit)
quietly teffects ipw (rdt) (credit `X', logit)
tebalance summarize
tebalance overid
teoverlap, ptlevel(1)
teffects nnmatch (rdt educ lsup dist i.femme) (credit), nneighbor(4) ///
    biasadj(educ lsup dist) ematch(i.femme) vce(robust, nn(2))
teffects psmatch (rdt) (credit `X', logit), nneighbor(1) caliper(0.1)"""),
 [sortie(558),sortie(649,(11,22))],
 r"La ligne \cmd{ATE} donne 216,6~kg/ha (intervalle de 179,2 à 254,1), pour une valeur vraie de 198,6 ; la comparaison naïve donnait 267,3, soit un tiers de trop. \cmd{POmean} est le rendement moyen qu'aurait la population sans crédit. Dans \cmd{tebalance}, les différences standardisées passent de 0,17 à 0,25 en valeur absolue à moins de 0,01 : la pondération a équilibré les groupes. Les huit estimateurs se regroupent entre 214 et 226.",
 [fig2("figs/st_observables.pdf","figs/cas_equilibre.pdf","À gauche, recouvrement et estimateurs. À droite, différences standardisées avant et après pondération.")],
 r"L'équilibre ne porte que sur les variables observées : un facteur omis reste possible (fiche~3). Ne pas ajuster sur une variable elle-même modifiée par le traitement. Si les scores de propension approchent 0 ou 1, élaguer (\cmd{if inrange(ps, 0.1, 0.9)}) et dire que la population cible a changé.")
fiche("Analyse de sensibilité","Quelle force devrait avoir un facteur omis pour annuler l'effet estimé du crédit ?",
 "Après toute estimation fondée sur la sélection sur observables, pour quantifier la fragilité de la conclusion au lieu de l'affirmer.",
 MS+r" ; mêmes variables que la fiche~2. Modules communautaires \cmd{sensemakr} et \cmd{psacalc}.",
 (["Calculer la valeur de robustesse et la comparer à une covariable de référence.","Calculer le coefficient de proportionnalité d'Oster.","Tester l'effet sur une variable que le traitement ne peut pas avoir modifiée."],
r"""use menages_sim, clear
sensemakr rdt credit educ lsup dist femme, treat(credit) ///
    benchmark(educ) kd(1 2 3)
regress rdt credit educ lsup dist femme
local rmax = min(1, 1.3*e(r2))
psacalc delta credit, rmax(`rmax')
teffects aipw (age educ lsup dist) (credit educ lsup dist i.femme, logit)"""),
 [sortie(913,(9,12))],
 r"\cmd{RV\_q} = 0,1654 : un facteur omis devrait expliquer 16,5~\% de la variance résiduelle du rendement et autant de celle du crédit pour ramener l'effet à zéro ; \cmd{RV\_qa} = 0,1391 suffirait à le rendre non significatif. L'éducation n'explique que 4,5~\% et 0,8~\% de ces variances : un facteur aussi fort qu'elle ramènerait l'effet de 217,1 à 193,8, et un facteur trois fois plus fort à 146,6. Le $\delta$ d'Oster vaut 4,75. Le test de falsification sur l'âge donne 0,25 année ($p$ = 0,451).",
 [fig("figs/cas_sensibilite.pdf","0.58","Effet corrigé selon la force du facteur omis ; la courbe rouge marque un effet nul.")],
 r"Une valeur de robustesse élevée ne prouve pas l'absence de confusion : elle indique ce qu'il faudrait pour renverser le résultat. La covariable de référence doit être un déterminant reconnu, choisi avant de voir les résultats.")
fiche("Traitement continu : fonction dose-réponse","Comment le rendement varie-t-il avec la dose d'engrais ?",
 "Le traitement est une quantité et non un état. On pondère par l'inverse de la densité conditionnelle de la dose (score de propension généralisé).",
 MS+r" ; résultat \cmd{rdt}, traitement \cmd{engrais} (kg/ha), covariables \cmd{educ}, \cmd{lsup}.",
 (["Modéliser la dose (ici son logarithme) en fonction des covariables.","Construire des poids stabilisés et examiner leurs valeurs extrêmes.","Estimer une relation flexible pondérée entre résultat et dose.","Prédire le rendement à des doses choisies et tracer la courbe."],
r"""use menages_sim, clear
gen double leng = ln(engrais)
regress leng educ lsup
predict double mu_e, xb
scalar s_c = e(rmse)
quietly summarize leng
gen double w = normalden(leng, r(mean), r(sd)) / normalden(leng, mu_e, s_c)
summarize w, detail
regress rdt c.engrais##c.engrais [pweight = w], vce(robust)
margins, at(engrais = (15(15)60))
marginsplot"""),
 [sortie(870,(10,21))],
 r"\cmd{margins} donne un rendement prédit de 1\,690,2~kg/ha à 15~kg d'engrais et de 1\,804,0 à 60~kg : un gain de 113,8~kg/ha pour 45~kg supplémentaires, contre 112,5 en réalité. Les quatre intervalles contiennent la valeur vraie. La régression simple, sans poids, attribuait à l'engrais 4,10~kg par kilogramme au lieu de 2,5.",
 [fig("figs/stata/04_dose_reponse.png","0.6","Fonction dose-réponse : graphique produit par \\cmd{marginsplot}.")],
 r"Les erreurs types de \cmd{margins} ignorent l'estimation des poids : pour une inférence rigoureuse, placer les trois étapes dans un programme soumis à \cmd{bootstrap}. Ne pas lire la courbe en dehors des doses réellement observées.")
fiche("Variable instrumentale et effet local","Quel est l'effet de l'adoption de semences améliorées, que les ménages choisissent ?",
 "Le traitement est choisi sur des critères inobservés, mais un instrument (ici le bon tiré au sort) modifie le traitement sans agir autrement sur le résultat.",
 MS+r" ; résultat \cmd{rdt}, traitement endogène \cmd{adopt}, instrument \cmd{bon}.",
 (["Estimer la première étape : l'instrument déplace-t-il le traitement ?","Estimer la forme réduite : effet de l'instrument sur le résultat.","Estimer par doubles moindres carrés, sans puis avec covariables.","Vérifier la force de l'instrument et tester l'endogénéité.","Produire un intervalle robuste aux instruments faibles."],
r"""use menages_sim, clear
local X educ lsup dist i.femme
regress adopt i.bon, vce(robust)
regress rdt   i.bon, vce(robust)
ivregress 2sls rdt (adopt = bon), vce(robust)
ivregress 2sls rdt `X' (adopt = bon), vce(robust)
estat firststage
estat endogenous
estat weakrobust, ci
ivregress 2sls rdt `X' (adopt = bon), absorb(village) vce(cluster village)"""),
 [sortie(1101,(8,14)),sortie(1121)],
 r"Première étape : le bon accroît l'adoption de 25,4 points (c'est la part des conformistes) ; la statistique $F$ de 326 écarte l'instrument faible. L'effet estimé est de 470,5~kg/ha, rapport de la forme réduite à la première étape ($119{,}3/0{,}2535$). Il vaut pour les conformistes, dont l'effet vrai est de 405,0, et non pour toute la population (459,9). Les moindres carrés ordinaires donnaient 694,5.",
 [fig("figs/st_iv.pdf","0.72","Estimations et intervalles à 95~\\%, comparés aux valeurs vraies.")],
 r"L'exclusion (l'instrument n'agit que par le traitement) ne se teste pas : elle se défend. Avec un seul instrument, pas de test de suridentification. L'erreur type est quatre fois celle des moindres carrés : prévoir l'échantillon en conséquence.")
fiche("Conformistes, pondération kappa et fonction de contrôle","Qui sont les ménages auxquels l'effet local s'applique, et que faire lorsque l'instrument dépend de covariables ?",
 "Toujours après une estimation par instrument, pour décrire la population concernée ; et dès que la probabilité de recevoir l'instrument varie selon les caractéristiques.",
 MS+r", complétée dans le bloc par \cmd{haut}, \cmd{bon2}, \cmd{adopt2}, \cmd{rdt2} pour le cas d'un instrument dépendant de l'éducation.",
 (["Calculer les parts des trois types et le profil moyen des conformistes.","Pondérer par le score de l'instrument (\\cmd{lateffects}) et contrôler l'équilibre.","Comparer à l'estimateur de Wald lorsque l'instrument dépend d'une covariable.","Estimer par fonction de contrôle pour tester l'endogénéité."],
r"""foreach v of varlist educ superf dist {
    gen double `v'_D = `v'*adopt
    quietly ivregress 2sls `v'_D (adopt = bon)
    display "`v' : conformistes = " %7.3f _b[adopt]
    drop `v'_D
}
lateffects kappa (rdt) (adopt) (bon educ lsup dist i.femme)
latebalance summarize
ivregress 2sls rdt2 (adopt2 = bon2), vce(robust)
lateffects kappa (rdt2) (adopt2) (bon2 educ i.haut)
cfregress rdt educ lsup dist i.femme (adopt = bon, probit), vce(robust)"""),
 [sortie(1502)],
 r"Lorsque le bon dépend de l'éducation, l'estimateur de Wald vaut 824,5~kg/ha, plus du double de l'effet vrai (405,0). La pondération par le score de l'instrument ramène l'estimation à 490,7, dont l'intervalle (359,6 à 621,8) contient la cible. Dans \cmd{cfregress}, le coefficient de la fonction de contrôle (173,9, significatif) confirme l'endogénéité de l'adoption.",
 [fig("figs/cas_conformistes.pdf","0.85","Profil des conformistes : estimations de Stata et valeurs vraies.")],
 r"Le profil des conformistes est estimé avec peu de précision : ne pas surinterpréter de petits écarts. La fonction de contrôle repose sur une hypothèse de loi des erreurs que l'instrument ne valide pas.")
fiche("Identification partielle : bornes","Que peut-on dire de l'effet sans hypothèse forte, ou lorsque des ménages sortent de l'échantillon ?",
 "Les hypothèses nécessaires à une estimation ponctuelle sont douteuses, ou l'attrition diffère entre groupes traité et témoin.",
 MS+r" ; \cmd{succes} (rendement supérieur à 1\,600) pour les bornes de Manski ; \cmd{repond} et \cmd{rdt\_obs} pour les bornes de Lee.",
 (["Calculer les bornes de Manski sans hypothèse, puis avec l'instrument (programme \\cmd{bornes\\_manski} du bloc 12).","En cas d'attrition, comparer d'abord les répondants.","Calculer les bornes de Lee et l'intervalle de confiance de l'effet."],
r"""use menages_sim, clear
set seed 64
gen double v = u + rnormal()
gen byte repond = v > cond(bon, invnormal(0.10)*sqrt(2), invnormal(0.20)*sqrt(2))
gen double rdt_obs = rdt if repond
regress rdt_obs i.bon, vce(robust)
leebounds rdt_obs bon, select(repond) cieffect"""),
 [sortie(1800)],
 r"\cmd{Trimming proportion} = 0,1219 : le groupe avec bon compte 12,2~\% de répondants en excès, que la méthode retire par le haut puis par le bas de la distribution. L'effet est compris entre $-$53,2 (\cmd{lower}) et 218,6 (\cmd{upper}) ; l'intervalle de confiance de l'effet, de $-$91,6 à 257,2, contient zéro. La comparaison des seuls répondants (84,8) n'est plus causale. Bornes de Manski : de $-$0,232 à 0,768 sans hypothèse, de $-$0,064 à 0,682 avec l'instrument.",
 [fig2("figs/cas_lee.pdf","figs/st_bornes.pdf","À gauche, bornes de Lee. À droite, bornes de Manski sans puis avec instrument.")],
 r"Les bornes de Lee supposent que le traitement n'agit sur la réponse que dans un sens (monotonie). Des bornes larges sont une information : elles disent ce que les données ne permettent pas de conclure.")
fiche("Régression sur discontinuité","Quel est l'effet d'un transfert attribué en dessous d'un seuil de score ?",
 "L'accès au traitement change brusquement à un seuil connu d'une variable continue que les ménages ne peuvent pas manipuler avec précision.",
 r"Base simulée dans le bloc : 5\,000 ménages ; résultat \cmd{lconso}, traitement \cmd{transfert}, score centré \cmd{z} (seuil en 0, éligibles à droite), \cmd{taille}. Modules \cmd{rdrobust} et \cmd{rddensity}.",
 (["Représenter le résultat selon le score.","Estimer le saut du résultat au seuil (plan net).","Estimer l'effet du traitement lorsque le ciblage est imparfait (plan flou).","Vérifier l'absence de manipulation et la continuité d'une covariable.","Éprouver la robustesse : seuils placebo, largeur de fenêtre."],
r"""rdplot lconso z, c(0) p(2)
rdrobust lconso z, c(0) kernel(triangular) bwselect(mserd) all
rdrobust lconso z, c(0) fuzzy(transfert) bwselect(mserd) all
rddensity z, c(0) plot
rdrobust taille z, c(0)
rdrobust lconso z if z > 0, c(0.5)
rdrobust lconso z if z < 0, c(-0.5)
foreach h of numlist 0.2 0.4 0.6 {
    rdrobust lconso z, c(0) fuzzy(transfert) h(`h')
}"""),
 [sortie(1919,(2,31))],
 r"Le premier tableau est la première étape : la probabilité de recevoir le transfert saute de 0,760 au seuil. Le second donne l'effet du transfert : 0,316 (ligne \cmd{Conventional}), avec l'intervalle de la ligne \cmd{Robust}, de 0,211 à 0,433, à retenir pour l'inférence ; il contient la valeur vraie (0,25). L'estimation n'emploie que 979 et 1\,134 observations de part et d'autre du seuil (\cmd{Eff. Number of obs}), dans une fenêtre de 0,564. Test de densité : $p$ = 0,348, pas de manipulation décelée.",
 [fig2("figs/stata/14_rdplot.png","figs/cas_fenetre.pdf","À gauche, graphique de \\cmd{rdplot}. À droite, sensibilité à la largeur de la fenêtre.")],
 r"L'effet ne vaut qu'au voisinage du seuil. Ne pas choisir la fenêtre à la main pour obtenir le résultat voulu : partir de la fenêtre optimale, puis montrer la sensibilité. Une fenêtre très étroite (0,2) donne ici 0,450, loin de la cible.")
fiche("Différence de différences","Quel est l'effet d'un programme introduit à une date donnée, ou à des dates différentes selon les unités ?",
 "On observe des unités traitées et non traitées avant et après, et l'on peut défendre qu'elles auraient évolué de façon parallèle sans le programme.",
 r"\cmd{panel\_sim.dta}, panel long de 300 unités sur 10 années (une ligne par unité et par année) ; résultat \cmd{y}, traitement \cmd{traite} (absorbant), identifiants \cmd{id} et \cmd{annee}, \cmd{cohorte}.",
 (["Déclarer le panel.","Date commune : estimer l'effet moyen sur les traités et tester les tendances parallèles.","Dates échelonnées : estimer les effets par cohorte et par période.","Agréger par durée d'exposition (étude d'événement) et globalement."],
r"""use panel_sim, clear
xtset id annee
didregress (y) (traite) if inlist(cohorte, 0, 2019), group(id) time(annee)
estat ptrends
estat trendplots
xthdidregress ra (y) (traite), group(id)
estat aggregation, dynamic graph
estat aggregation, overall"""),
 [sortie(2884,(17,29)),sortie(2916),sortie(3009,(4,22))],
 r"Date commune : la ligne \cmd{ATET} donne 70,2 (intervalle de 62,5 à 77,8 ; valeur vraie 77,5) ; \cmd{estat ptrends} ne rejette pas les tendances parallèles ($p$ = 0,142). Étude d'événement : les lignes négatives sont les périodes antérieures au traitement, proches de zéro ; les lignes 0 à 5 montrent un effet qui croît de 32,8 à 98,4. Ces effets sont inférieurs aux valeurs vraies (40 à 115) : chaque effet est mesuré par rapport à la seule période précédant le traitement, dont l'aléa se reporte sur tous les horizons.",
 [fig2("figs/stata/16_tendances.png","figs/stata/16_evenement.png","Graphiques de \\cmd{estat trendplots} et de \\cmd{estat aggregation, dynamic graph}.")],
 r"Des coefficients antérieurs proches de zéro ne prouvent pas les tendances parallèles après le traitement. Avec des dates échelonnées, ne pas utiliser la régression à doubles effets fixes simple (fiche~10). Grouper les erreurs types au niveau où le traitement est décidé.")
fiche("Diagnostics et extensions de la différence de différences","L'estimateur classique est-il biaisé, et que faire avec peu de grappes, un résultat binaire ou un traitement réversible ?",
 "Dès que les dates de traitement diffèrent, que les grappes sont moins d'une vingtaine, que le résultat est borné, ou que des unités quittent le traitement.",
 r"\cmd{panel\_sim.dta} pour la décomposition ; \cmd{smallg} (\cmd{webuse}) pour les petits nombres de grappes ; deux panels simulés dans les blocs 19 et 20 (\cmd{adopte}, \cmd{subv}).",
 (["Décomposer l'estimateur à doubles effets fixes (Goodman-Bacon).","Avec peu de grappes : bootstrap sauvage ou agrégation.","Résultat binaire : imposer les tendances parallèles sur l'indice (\\cmd{xthdidlogit}).","Traitement réversible : \\cmd{xtswitchdid}, puis effet total."],
r"""use panel_sim, clear
xtset id
xtdidregress (y) (traite), group(id) time(annee)
estat bdecomp, graph
* peu de grappes (jeu smallg)
didregress (outcome x i.b) (treated), group(county) time(year) ///
    wildbootstrap(rseed(123) errorweight(webb))
* resultat binaire (panel du bloc 19)
xthdidlogit (adopte) (traite), group(id)
estat aggregation, dynamic
* traitement reversible (panel du bloc 20)
xtswitchdid (y) (subv), group(id) neffects(4)
estat total"""),
 [sortie(3322,(2,14)),sortie(3714,(18,34))],
 r"Décomposition : l'estimateur vaut 54,6 pour un effet vrai de 70. Les comparaisons aux unités jamais traitées (poids 0,753) donnent 62,2 ; les comparaisons qui prennent pour témoins des unités déjà traitées (poids 0,108) ne donnent que 14,3 et tirent l'estimation vers le bas. Traitement réversible : les effets normalisés, 31,3 puis 23,2, 12,9 et 8,2, sont des effets par campagne de subvention reçue ; l'effet total (\cmd{estat total}) vaut 43,8, pour une valeur vraie de 45. Résultat binaire : le modèle linéaire donne un effet négatif ($-$0,156) alors que l'effet vrai est positif ; le modèle logistique le retrouve (0,045 à 0,061).",
 [fig2("figs/stata/18_decomposition_bacon.png","figs/st_didnl.pdf","À gauche, décomposition de Goodman-Bacon. À droite, modèle linéaire et modèle logistique."),fig2("figs/stata/20_evenement_simulation.png","figs/cas_grappes.pdf","À gauche, effets par durée d'exposition (\\cmd{estat eventplot}). À droite, intervalles avec six grappes.")],
 r"Un poids élevé sur les comparaisons à des unités déjà traitées signale un estimateur à remplacer. Les effets normalisés de \cmd{xtswitchdid} ne se lisent pas comme une étude d'événement classique : leur baisse ne signifie pas une perte d'efficacité.")
fiche("Contrôle synthétique","Quel est l'effet d'une réforme adoptée par une seule unité agrégée, ou par quelques-unes ?",
 "Une ou quelques unités agrégées (pays, régions) sont traitées et l'on dispose d'une longue série avant la réforme pour elles et pour des témoins jamais traités.",
 r"\cmd{smoking.dta}, panel long de 39 États sur 31 années (une ligne par État et par année) ; résultat \cmd{cigsale} ; unité traitée désignée par \cmd{trunit(3)} et \cmd{trperiod(1989)}, ou par une variable \cmd{D} dans le cas multiple. Modules \cmd{synth}, \cmd{synth\_runner}, \cmd{sdid}.",
 (["Construire le contrôle synthétique et examiner poids et ajustement avant la réforme.","Faire l'inférence par placebos.","Recouper par la différence de différences synthétique.","Plusieurs unités traitées : décrire le traitement par une variable et lire d'abord la figure en faisceau."],
r"""sysuse smoking, clear
tsset state year
synth cigsale beer(1984(1)1988) lnincome retprice age15to24 ///
      cigsale(1988) cigsale(1980) cigsale(1975), ///
      trunit(3) trperiod(1989) xperiod(1980(1)1988) nested fig
synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///
      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///
      trunit(3) trperiod(1989) gen_vars
effect_graphs, trlinediff(-1)
pval_graphs
gen byte traite = (state == 3 & year >= 1989)
sdid cigsale state year traite, vce(placebo) reps(200) seed(123) graph
* plusieurs unites traitees
generate byte D = (inlist(state,3,7,9) & year >= 1989)
synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///
      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///
      d(D) xperiod(1980(1)1988) gen_vars"""),
 [sortie(4077)],
 r"Le contrôle synthétique de la Californie repose sur cinq États (Utah 34,2~\%, Nevada 24,0~\%, Montana 21,8~\%, Colorado 14,1~\%, Connecticut 5,9~\%) et reproduit les ventes d'avant 1989 à 1,77 paquet près. L'écart atteint $-$24,3 paquets par habitant en 2000 ; les probabilités critiques standardisées sont inférieures à 0,03. La ligne \cmd{traite} de \cmd{sdid} donne un effet moyen de $-$15,6 (erreur type 10,3). Avec trois unités dont deux à traitement fictif, l'effet moyen se dilue et n'est plus significatif (valeurs lues sur les graphiques).",
 [fig2("figs/stata/21_synth_californie.png","figs/stata/21_synthrunner_pvaleurs_std.png","Californie : trajectoires observée et synthétique ; probabilités critiques standardisées."),fig2("figs/stata/21_multi_memedate_effets_placebos.png","figs/stata/21_multi_memedate_pvaleurs.png","Trois unités traitées : faisceau des écarts et probabilités critiques.")],
 r"Un mauvais ajustement avant la réforme invalide toute lecture de l'écart après. Les témoins ne doivent avoir subi ni la réforme ni ses retombées. Avec plusieurs unités traitées, vérifier \cmd{e(avg\_pre\_rmspe\_p)} avant toute probabilité critique.")
fiche("Interférences et effets de débordement","Les ménages non traités des villages bénéficiaires profitent-ils aussi du programme ?",
 "Le traitement d'un ménage peut modifier le résultat de ses voisins (diffusion, prix). Le plan d'expérience doit alors faire varier la part de traités par village.",
 r"Base simulée dans le bloc : 300 villages de 20 ménages ; résultat \cmd{rdt}, traitement \cmd{traite}, saturation du village \cmd{satur} (0 ; 0,25 ; 0,75), \cmd{niveau}, \cmd{temoin\_expose}.",
 (["Distinguer témoins purs, témoins exposés et traités.","Estimer l'effet sur chaque groupe par rapport aux témoins purs.","Estimer débordement et effet direct par niveau de saturation."],
r"""gen byte temoin_expose = (traite == 0 & satur > 0)
regress rdt i.traite i.temoin_expose, vce(cluster village)
gen byte niveau = cond(satur == 0, 0, cond(satur == 0.25, 1, 2))
regress rdt i.niveau 1.traite#1.niveau 1.traite#2.niveau, vce(cluster village)
lincom 2.niveau
lincom 1.traite#2.niveau"""),
 [sortie(4196,(8,23))],
 r"Les lignes \cmd{niveau} mesurent le débordement sur les non-traités : 63,6~kg/ha à saturation de 25~\%, 190,6 à 75~\% (valeurs vraies 60 et 180). Les lignes d'interaction mesurent l'effet direct à l'intérieur des villages : 181,3 puis 86,5 (valeurs vraies 160 et 80). Une comparaison interne aux villages saturés à 75~\% donnerait donc 86,5, alors que les traités y gagnent 277,1 par rapport à une situation sans programme.",
 [fig("figs/st_debord.pdf","0.7","Écarts de rendement aux témoins purs selon le statut et la saturation.")],
 r"Sans villages témoins purs, le débordement n'est pas identifiable. Grouper les erreurs types par village, niveau du tirage de la saturation.")
fiche("Effets hétérogènes et ciblage","Pour qui le crédit est-il le plus efficace, et faut-il le cibler ?",
 "On soupçonne que l'effet varie selon des caractéristiques observées, et l'on veut évaluer une règle d'attribution.",
 MS+r" ; résultat \cmd{rdt}, traitement \cmd{credit}, groupes d'éducation \cmd{educ\_g}, règle \cmd{cible} (éducation d'au moins 5 ans). Commande \cmd{cate} (Stata 19).",
 (["Former des groupes définis à l'avance.","Estimer les effets par groupe et tester leur égalité.","Projeter les effets sur les covariables.","Évaluer la règle de ciblage."],
r"""use menages_sim, clear
egen byte educ_g = cut(educ), at(0 3 5 30) icodes
cate aipw (rdt educ lsup dist i.femme) (credit), group(educ_g) rseed(123)
estat gatetest
estat projection educ lsup dist
categraph gateplot
gen byte cible = educ >= 5
estat policyeval cible"""),
 [sortie(4445),sortie(4457,(6,18))],
 r"Effets par groupe : 188,1, 180,3 et 273,3~kg/ha (valeurs vraies 150,5, 189,6 et 242,0). Le test d'égalité ne rejette l'homogénéité qu'au seuil de 10~\% ($p$ = 0,083). La projection donne une pente de 19,6~kg/ha par année d'éducation ($p$ = 0,046), pour une valeur vraie de 20. La règle de ciblage conduit à un rendement moyen de 1\,743,8~kg/ha, soit 97 de plus que sans crédit, contre 215 si tous y accèdent.",
 [fig2("figs/stata/23_gate.png","figs/stata/23_iate_educ.png","Graphiques de \\cmd{categraph gateplot} et de \\cmd{categraph iateplot educ}.")],
 r"Définir les groupes avant de voir les résultats. Détecter une différence d'effets demande beaucoup plus d'observations que l'effet moyen. \cmd{group(\#)} et \cmd{group(varname)} s'excluent : refaire l'estimation pour changer de mode.")
fiche("Médiation causale","Par quel canal le programme agit-il ?",
 "On veut décomposer un effet total en un effet passant par un médiateur et un effet direct. L'hypothèse est forte : aucun facteur omis ne doit influencer à la fois le médiateur et le résultat.",
 MS+r" (traitement \cmd{bon}, médiateur \cmd{adopt}) puis base simulée de 4\,000 ménages (traitement \cmd{formation}, médiateurs \cmd{pratiques} et \cmd{engrais\_std}).",
 (["Écrire l'équation du résultat, celle du médiateur, puis le traitement.","Lire les effets indirect, direct et total.","Avec deux médiateurs, ajouter une équation (StataNow)."],
r"""use menages_sim, clear
mediate (rdt educ lsup dist) (adopt educ lsup dist, logit) (bon)
* deux mediateurs paralleles (base simulee du bloc 24)
mediate (rdt x) (pratiques x) (engrais_std x) (formation)"""),
 [sortie(4661,(4,25)),sortie(4709,(4,28))],
 r"Première sortie : l'effet total (\cmd{TE}, 111,8) est juste, mais sa décomposition est fausse : effet indirect de 189,4 et effet direct de $-$77,6, alors que les valeurs vraies sont 104,1 et zéro, parce que l'adoption dépend d'une aptitude inobservée. Seconde sortie, où l'hypothèse est vérifiée : effet direct de 94,8 (vrai : 100), effets indirects de 30,4 par l'engrais et de 71,5 par les pratiques (vrais : 32 et 75).",
 [fig("figs/cas_mediation.pdf","0.9","Décomposition estimée et valeurs vraies dans les deux simulations.")],
 r"Le tirage au sort du traitement ne suffit pas : le médiateur, lui, n'est pas tiré au sort. Compléter par une analyse de sensibilité et présenter la décomposition comme conditionnelle à l'hypothèse.")

intro=r"""
\begin{document}
\begin{titlepage}
\thispagestyle{empty}
\begin{center}
{\color{bleu}\rule{\textwidth}{1.6pt}}\\[1.0cm]
{\Huge\bfseries\color{bleu} Didacticiel}\\[0.4cm]
{\LARGE\bfseries\color{bleu} Inférence causale pas à pas sous Stata 19.5}\\[0.8cm]
{\large Quatorze fiches pratiques : question, données, étapes, code,\\[0.2em] sortie de Stata, lecture et courbe}\\[0.9cm]
\includegraphics[width=0.92\textwidth]{figs/nuage_mots.png}\\[0.9cm]
{\Large\bfseries Kossi Nevame AGBENU}\\[0.3cm]
{\normalsize NEVAME Data House et École Supérieure d'Agronomie, Université de Lomé, Togo}\\[0.8cm]
{\large Décembre 2026}
\vfill
{\footnotesize\color{gris} Complément de l'article \emph{Causalité en économétrie : du hasard au choix}.}\\[0.3cm]
{\color{bleu}\rule{\textwidth}{1.6pt}}
\end{center}
\end{titlepage}
\setcounter{page}{1}
\tableofcontents

\section*{Mode d'emploi}\addcontentsline{toc}{section}{Mode d'emploi}
Ce didacticiel accompagne l'article et en reprend les méthodes sous forme de fiches. Chaque fiche suit le même plan : la question posée, les conditions d'emploi, la forme de la base, les étapes numérotées, le code, la sortie de Stata, sa lecture, une courbe et les pièges à éviter.

\rub{Statut des codes et des sorties.} Les commandes sont extraites des 24 do-files exécutés sans erreur sous Stata 19.5 le 13 novembre 2026. Les sorties reproduites sont des extraits du journal de cette exécution, sans retouche autre que la suppression des lignes d'itération et la troncature à 80 colonnes. Deux éléments n'ont pas été vérifiés par un journal : la seconde partie du bloc 21 (plusieurs unités traitées), dont seuls les graphiques ont été transmis, et le do-file de validation de l'annexe, qui reste à exécuter.

\rub{Préparation.} Décompresser le dossier \cmd{dofiles}, s'y placer, puis lancer le fichier maître, qui installe les modules communautaires et exécute les blocs dans l'ordre :
\begin{lstlisting}
cd "D:\Bureau\stata imbence\dofiles_stata\dofiles_causalite_stata"
do 00_master.do
\end{lstlisting}
Les fiches 1 à 7, 13 et 14 utilisent la base \cmd{menages\_sim.dta}, créée par le bloc 1 ; les autres créent leur base ou chargent un jeu d'exemple.

\rub{Lire une sortie d'estimation.} Dans tous les tableaux de coefficients, les colonnes se lisent de la même façon : \cmd{Coefficient} est l'effet estimé ; \cmd{std. err.} son erreur type ; \cmd{z} ou \cmd{t} leur rapport ; \cmd{P>|z|} la probabilité critique du test de nullité ; \cmd{[95\% conf. interval]} l'intervalle de confiance. Trois questions guident la lecture : l'intervalle exclut-il zéro ; quelle est l'ampleur de l'effet rapportée à la moyenne du résultat ; pour quelle population l'effet vaut-il.

\begin{table}[H]
\centering\small
\caption*{Quelle fiche pour quelle situation ?}
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}p{4.3cm}>{\raggedright\arraybackslash}p{4.2cm}@{}}
\toprule
Situation & Méthode & Commande principale \\
\midrule
Traitement tiré au sort & Différence de moyennes (fiche 1) & \cmd{regress}, \cmd{permute} \\
Traitement expliqué par des variables observées & Pondération, double robustesse (fiches 2 et 3) & \cmd{teffects}, \cmd{sensemakr} \\
Traitement continu & Dose-réponse (fiche 4) & \cmd{regress} pondéré, \cmd{margins} \\
Traitement choisi, instrument disponible & Variable instrumentale (fiches 5 et 6) & \cmd{ivregress}, \cmd{lateffects} \\
Hypothèses douteuses ou attrition & Bornes (fiche 7) & \cmd{leebounds} \\
Seuil d'éligibilité & Discontinuité (fiche 8) & \cmd{rdrobust} \\
Avant et après, traités et témoins & Différence de différences (fiches 9 et 10) & \cmd{didregress}, \cmd{xthdidregress} \\
Une ou quelques unités agrégées & Contrôle synthétique (fiche 11) & \cmd{synth}, \cmd{synth\_runner}, \cmd{sdid} \\
Effets sur les voisins & Saturation aléatoire (fiche 12) & \cmd{regress} groupé \\
Effets variables selon le profil & Effets conditionnels (fiche 13) & \cmd{cate} \\
Canaux de transmission & Médiation (fiche 14) & \cmd{mediate} \\
\bottomrule
\end{tabularx}
\end{table}
"""
annexe=r"""
\clearpage
\section*{Annexe. Do-file de validation à exécuter}\addcontentsline{toc}{section}{Annexe. Do-file de validation à exécuter}
Le fichier \cmd{25\_validation\_didacticiel.do}, joint, n'a pas encore été exécuté. Il poursuit deux buts : produire sous Stata les courbes que ce didacticiel trace pour l'instant à partir des valeurs du journal (puissance, équilibre, recouvrement, sensibilité, bornes, fenêtre), et journaliser la seconde partie du bloc 21, dont les valeurs numériques manquent. Chaque section est exécutée sous \cmd{capture noisily}, de sorte qu'une erreur n'interrompt pas la suite ; le code retour de chaque section est affiché.
\begin{lstlisting}
cd "D:\Bureau\stata imbence\dofiles_stata\dofiles_causalite_stata"
do 25_validation_didacticiel.do
\end{lstlisting}
Il suffit ensuite de transmettre le journal \cmd{resultats/journaux/validation\_didacticiel.log} et les figures dont le nom commence par \cmd{25\_} : les commandes en échec seront corrigées et les courbes remplacées par celles de Stata.

\rub{Vidéos.} Une série de trente-trois vidéos sur tableau blanc accompagne ce didacticiel : une vidéo d'ouverture (numéro 00) retrace l'histoire des méthodes, puis trente-deux épisodes numérotés de 01 à 32 suivent leur chronologie. Les fiches du didacticiel correspondent aux épisodes suivants : fiche 1, épisode 01 ; fiche 2, épisodes 06, 08 et 09 ; fiche 3, épisode 23 ; fiche 4, épisode 15 ; fiche 5, épisode 02 ; fiche 6, épisode 10 ; fiche 7, épisode 11 ; fiche 8, épisode 04 ; fiche 9, épisode 07 ; fiche 10, épisodes 24 à 28 ; fiche 11, épisodes 14, 29 et 30 ; fiche 12, épisode 18 ; fiche 13, épisodes 21 et 22 ; fiche 14, épisode 19.
\end{document}
"""
open('didacticiel.tex','w',encoding='utf-8').write(pre+intro+"\n".join(F)+annexe)
print(len(F))
