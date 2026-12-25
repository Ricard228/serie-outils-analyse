# -*- coding: utf-8 -*-
"""Tableaux de l'article, transcrits du journal Stata verification_execution.log (13 nov. 2026)."""
import re, os
SRC="Source : sorties de Stata 19.5, exécution du 13 novembre 2026."
def fr(s): return re.sub(r"(?<=\d),(?=\d)", "{,}", s).replace("-", "$-$") if False else re.sub(r"(?<=\d),(?=\d)", "{,}", s)
def T(nom,titre,label,entete,lignes,colspec,note=SRC,taille=r"\small"):
    out=["\\begin{table}[H]","\\centering"+taille,f"\\caption{{{titre}}}\\label{{{label}}}","\\begin{adjustbox}{max width=\\textwidth}",
         f"\\begin{{tabular}}{{{colspec}}}","\\toprule",entete+" \\\\","\\midrule"]
    for l in lignes: out.append(l if l.strip()=="\\midrule" else l+" \\\\")
    nc=sum(colspec.replace("@{}","").count(c) for c in "lcr")
    out+=["\\bottomrule",f"\\multicolumn{{{nc}}}{{@{{}}p{{0.94\\textwidth}}@{{}}}}{{\\footnotesize {note}}}","\\end{tabular}","\\end{adjustbox}","\\end{table}",""]
    s=fr("\n".join(out)).replace("−","$-$")
    open(os.path.join("tables",nom+".tex"),"w",encoding="utf-8").write(s)
M="\\midrule"; P="$<$ 0,001"
H6="Estimateur & Coefficient & Erreur type & IC à 95~\\% & $p$ & Valeur vraie"

T("t_equilibre","Équilibre des covariables selon l'attribution du bon (moyennes, écarts types entre parenthèses)","tab:equilibre",
 "Covariable & Sans bon & Avec bon & $p$",
 ["Âge du chef de ménage (années) & 41,77 (10,10) & 42,03 (9,88) & 0,413","Éducation (années) & 3,86 (1,96) & 4,00 (2,02) & 0,026",
  "Superficie (ha) & 1,84 (0,96) & 1,87 (1,01) & 0,350","Chef de ménage femme (\\%) & 24,6 & 24,5 & 0,957","Distance au marché (km) & 9,89 (5,81) & 10,21 (5,84) & 0,088",M,
  "Nombre de ménages & 1\\,995 & 2\\,005 &"],"@{}lccc@{}",SRC+" Commande \\texttt{dtable}.")
T("t_itt","Effet du bon de subvention sur le rendement (intention de traiter, kg/ha)","tab:itt",H6,
 ["Différence de moyennes (Neyman) & 119,3 & 19,4 & [81,3 ; 157,3] & "+P+" & 104,1","Ajustement avec interactions (Lin) & 111,7 & 18,6 & [75,1 ; 148,3] & "+P+" & 104,1",M,
  "Rendement moyen sans bon (kg/ha) & 1\\,677,9 & 13,4 & & &","Probabilité critique par permutation (2\\,000 tirages) & & & & "+P+" &","Observations & 4\\,000 & & & &"],"@{}lccccc@{}")
T("t_puissance","Taille d'échantillon requise pour détecter 60~kg/ha (puissance de 80~\\%, seuil de 5~\\%, écart type de 450~kg/ha)","tab:puissance",
 "Plan de tirage & Grappes par groupe & Ménages par groupe & Ménages au total",
 ["Tirage individuel & & 884 & 1\\,768","Tirage par village de 20 ménages, corrélation intra-village de 0,05 & 87 & 1\\,740 & 3\\,480"],"@{}lccc@{}",SRC+" Commande \\texttt{power twomeans}.")
T("t_tebalance","Équilibre des covariables avant et après pondération par le score de propension","tab:tebalance",
 " & \\multicolumn{2}{c}{Différence standardisée} & \\multicolumn{2}{c}{Rapport de variances} \\\\\n\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\nCovariable & Brute & Pondérée & Brut & Pondéré",
 ["Éducation & 0,175 & 0,001 & 1,132 & 1,028","Superficie (logarithme) & 0,206 & 0,001 & 0,993 & 0,978","Distance au marché & −0,246 & −0,000 & 0,998 & 1,000","Chef de ménage femme & 0,020 & −0,006 & 1,024 & 0,992",M,
  "Test de suridentification de l'équilibre & \\multicolumn{4}{c}{$\\chi^2(5)$ = 7,57 ; $p$ = 0,181}"],"@{}lcccc@{}",SRC+" Commandes \\texttt{tebalance summarize} et \\texttt{tebalance overid}.")
T("t_credit","Effet de l'accès au crédit sur le rendement (kg/ha)","tab:credit",H6,
 ["Comparaison naïve & 267,3 & 19,4 & [229,2 ; 305,3] & "+P+" & 198,6","Ajustement par régression (ATE) & 216,5 & 19,1 & [179,1 ; 253,8] & "+P+" & 198,6",
  "Pondération inverse (ATE) & 217,0 & 19,1 & [179,6 ; 254,5] & "+P+" & 198,6","Doublement robuste (ATE) & 216,6 & 19,1 & [179,2 ; 254,1] & "+P+" & 198,6",
  "Pondération et régression (ATET) & 219,8 & 19,5 & [181,6 ; 257,9] & "+P+" & 202,7"],"@{}lccccc@{}",taille="\\footnotesize")
T("t_credit2","Effet du crédit : appariement, sélection par lasso et test de falsification","tab:credit2",H6,
 ["Appariement sur covariables (4 voisins, biais corrigé) & 216,9 & 20,2 & [177,3 ; 256,4] & "+P+" & 198,6","Appariement sur le score de propension & 225,5 & 22,1 & [182,2 ; 268,9] & "+P+" & 198,6",
  "Doublement robuste avec lasso (\\texttt{telasso}) & 220,2 & 19,1 & [182,7 ; 257,7] & "+P+" & 198,6","Double sélection (\\texttt{dsregress}) & 216,5 & 19,1 & [179,1 ; 254,0] & "+P+" & 198,6",
  "Découpage croisé (\\texttt{xporegress}) & 214,2 & 19,1 & [176,8 ; 251,5] & "+P+" & 198,6",M,"Falsification : effet sur l'âge (années) & 0,25 & 0,33 & [−0,39 ; 0,89] & 0,451 & 0,00"],"@{}lccccc@{}",taille="\\footnotesize")
T("t_dose","Rendement moyen prédit selon la dose d'engrais (pondération par le score généralisé)","tab:dose",
 "Dose (kg/ha) & Rendement prédit & Erreur type & IC à 95~\\% & Valeur vraie",
 ["15 & 1\\,690,2 & 20,6 & [1\\,649,8 ; 1\\,730,6] & 1\\,693,2","30 & 1\\,747,8 & 11,4 & [1\\,725,4 ; 1\\,770,1] & 1\\,730,7","45 & 1\\,785,7 & 16,1 & [1\\,754,2 ; 1\\,817,3] & 1\\,768,2","60 & 1\\,804,0 & 21,5 & [1\\,761,8 ; 1\\,846,3] & 1\\,805,7"],
 "@{}ccccc@{}",SRC+" Commande \\texttt{margins} après la régression pondérée ; les erreurs types ne tiennent pas compte de l'estimation des poids.")
T("t_sensibilite","Sensibilité de l'effet du crédit à un facteur de confusion omis","tab:sensibilite","Statistique & Valeur",
 ["Coefficient du crédit (MCO avec covariables) & 217,1","Statistique $t$ & 11,44","$R^2$ partiel du traitement avec le résultat & 3,17~\\%","Valeur de robustesse (effet nul) & 16,54~\\%","Valeur de robustesse (seuil de 5~\\%) & 13,91~\\%",M,
  "$R^2$ partiel de l'éducation avec le résultat & 4,54~\\%","$R^2$ partiel de l'éducation avec le traitement & 0,83~\\%","Coefficient si le facteur omis égale l'éducation & 193,8","Coefficient si le facteur omis vaut trois fois l'éducation & 146,6",M,
  "Coefficient de proportionnalité $\\delta$ d'Oster ($R_{max}=1{,}3R^2$) & 4,75"],"@{}lc@{}",SRC+" Commandes \\texttt{sensemakr} et \\texttt{psacalc}.")
T("t_iv","Effet de l'adoption de semences améliorées sur le rendement (kg/ha)","tab:iv","Équation ou estimateur & Coefficient & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 ["Première étape : bon $\\rightarrow$ adoption & 0,254 & 0,014 & [0,226 ; 0,281] & "+P+" & 0,257","Forme réduite : bon $\\rightarrow$ rendement & 119,3 & 19,4 & [81,3 ; 157,3] & "+P+" & 104,1",M,
  "Moindres carrés ordinaires & 694,5 & 15,4 & [664,4 ; 724,6] & "+P+" & 459,9","Estimateur de Wald & 470,5 & 66,2 & [340,7 ; 600,3] & "+P+" & 405,0",
  "Doubles moindres carrés avec covariables & 440,7 & 63,7 & [315,8 ; 565,6] & "+P+" & 405,0","Idem, effets fixes de village absorbés & 433,3 & 58,9 & [318,0 ; 548,7] & "+P+" & 405,0",M,
  "Statistique $F$ robuste de la première étape & 326,2 & & & "+P+" &","Test d'endogénéité (score robuste) & 18,12 & & & "+P+" &","IC d'Anderson-Rubin (avec covariables) & & & [311,7 ; 563,1] & &"],"@{}lccccc@{}",
 SRC+" La valeur vraie est l'effet moyen dans la population pour les moindres carrés ordinaires et l'effet moyen des conformistes pour les estimateurs par instrument.",taille="\\footnotesize")
T("t_late","Effet local de l'adoption : estimateurs par pondération sur le score de l'instrument (kg/ha)","tab:late","Estimateur & Coefficient & Erreur type & IC à 95~\\% & Valeur vraie",
 ["\\multicolumn{5}{@{}l}{\\emph{A. Bon tiré au sort avec une probabilité uniforme}}","Pondération kappa normalisée & 441,0 & 63,7 & [316,1 ; 565,9] & 405,0","Équilibrage des covariables & 441,1 & 63,7 & [316,1 ; 566,0] & 405,0","Pondération et régression (doublement robuste) & 440,8 & 63,7 & [315,9 ; 565,6] & 405,0",M,
  "\\multicolumn{5}{@{}l}{\\emph{B. Probabilité de recevoir le bon dépendant de l'éducation (0,75 ou 0,25)}}","Estimateur de Wald sans covariables & 824,5 & 57,7 & [711,5 ; 937,5] & 405,0","Pondération kappa, score fonction de l'éducation & 490,7 & 66,9 & [359,6 ; 621,8] & 405,0",M,
  "Différence standardisée de l'éducation, brute puis pondérée & \\multicolumn{4}{c}{0,839 puis −0,000}"],"@{}lcccc@{}",SRC+" Commandes \\texttt{lateffects} et \\texttt{latebalance summarize}.",taille="\\footnotesize")
T("t_cf","Effet de l'adoption par fonction de contrôle (première étape probit)","tab:cf","Terme & Coefficient & Erreur type & IC à 95~\\% & $p$",
 ["\\multicolumn{5}{@{}l}{\\emph{A. Fonction de contrôle additive}}","Adoption & 426,5 & 60,4 & [308,1 ; 544,9] & "+P,"Fonction de contrôle & 173,9 & 37,5 & [100,3 ; 247,4] & "+P,M,
  "\\multicolumn{5}{@{}l}{\\emph{B. Fonction de contrôle en interaction avec l'adoption}}","Adoption & 394,9 & 59,9 & [277,6 ; 512,3] & "+P,"Fonction de contrôle & 222,4 & 46,3 & [131,6 ; 313,2] & "+P,"Fonction de contrôle $\\times$ adoption & −89,9 & 67,4 & [−222,1 ; 42,3] & 0,183"],"@{}lcccc@{}",SRC+" Commande \\texttt{cfregress}.")
T("t_acr","Rendement d'une année de scolarité : réforme de l'obligation scolaire (données simulées sous Stata)","tab:acr","Estimateur & Coefficient & Erreur type & IC à 95~\\% & Valeur vraie",
 ["Moindres carrés ordinaires & 0,127 & 0,002 & [0,123 ; 0,130] & 0,100 puis 0,050","Variable instrumentale (réforme) & 0,107 & 0,005 & [0,096 ; 0,117] & 0,100",M,
  "Part du poids portée par les années 5 à 10 & 101,3~\\% & & &","Part du poids portée par les années 11 à 16 & −1,3~\\% & & &","Déplacement moyen de la scolarité (somme des poids) & 1,53 année & & &"],"@{}lcccc@{}")
T("t_bornes","Effet de l'adoption sur la probabilité de dépasser 1\\,600~kg/ha : estimations ponctuelles et bornes","tab:bornes"," & Borne inférieure & Borne supérieure & Largeur",
 ["Bornes sans hypothèse & −0,232 & 0,768 & 1,000","Bornes avec instrument & −0,064 & 0,682 & 0,746",M,"Comparaison naïve & \\multicolumn{2}{c}{0,560} &","Estimateur de Wald (LATE) & \\multicolumn{2}{c}{0,326} &","Effet moyen vrai (ATE) & \\multicolumn{2}{c}{0,367} &"],"@{}lccc@{}",
 SRC+" La comparaison naïve, l'estimateur de Wald et l'effet vrai sont calculés sur la base \\texttt{menages\\_sim.dta} produite par cette exécution.")
T("t_lee","Bornes de Lee sur l'effet du bon en présence d'attrition différentielle (kg/ha)","tab:lee","Élément & Estimation & Erreur type & IC à 95~\\%",
 ["Ménages répondants (sur 4\\,000) & 3\\,399 & &","Proportion élaguée dans le groupe avec bon & 12,2~\\% & &",M,"Différence de moyennes parmi les répondants & 84,8 & 20,2 & [45,2 ; 124,4]","Borne inférieure de Lee & −53,2 & 23,3 & [−98,9 ; −7,4]","Borne supérieure de Lee & 218,6 & 23,5 & [172,6 ; 264,6]",M,
  "Intervalle de confiance de l'effet (Imbens et Manski) & & & [−91,6 ; 257,2]"],"@{}lccc@{}",SRC+" Commande \\texttt{leebounds}. Effet vrai du bon dans l'ensemble de la population : 104,1~kg/ha.")
T("t_rdd","Régression sur discontinuité : estimations locales linéaires (noyau triangulaire)","tab:rdd","Quantité estimée au seuil & Coefficient & Erreur type & IC à 95~\\% & IC robuste & Valeur vraie",
 ["Saut de la probabilité de transfert & 0,760 & 0,031 & [0,699 ; 0,821] & [0,699 ; 0,842] & 0,750","Saut de la consommation (plan net) & 0,242 & 0,036 & [0,172 ; 0,312] & [0,169 ; 0,333] & 0,188","Effet du transfert (plan flou) & 0,316 & 0,049 & [0,221 ; 0,411] & [0,211 ; 0,433] & 0,250",
  "Placebo : taille du ménage & 0,036 & & & [−0,225 ; 0,325] & 0,000",M,"Fenêtre de part et d'autre du seuil (plan flou) & 0,564 & & & &","Observations dans la fenêtre (gauche ; droite) & 979 ; 1\\,134 & & & &"],"@{}lccccc@{}",
 SRC+" Commande \\texttt{rdrobust} ; l'intervalle robuste est celui de la ligne \\texttt{Robust}, corrigé du biais de lissage.",taille="\\footnotesize")
T("t_rdd2","Régression sur discontinuité : seuils placebo, test de densité et sensibilité à la fenêtre","tab:rddvalid","Test de validité & Coefficient & IC robuste à 95~\\% & $p$",
 ["Seuil placebo à +0,5 (côté éligible) & −0,008 & [−0,144 ; 0,136] & 0,952","Seuil placebo à −0,5 (côté non éligible) & −0,097 & [−0,241 ; 0,052] & 0,207",M,"Test de manipulation de la densité (statistique $T$) & 0,939 & & 0,348",M,
  "Effet du transfert, fenêtre de 0,2 & 0,450 & [0,348 ; 0,792] & "+P,"Effet du transfert, fenêtre de 0,4 & 0,341 & [0,281 ; 0,604] & "+P,"Effet du transfert, fenêtre de 0,6 & 0,318 & [0,219 ; 0,495] & "+P],"@{}lccc@{}",SRC+" Commandes \\texttt{rdrobust} et \\texttt{rddensity}.")
T("t_did22","Différence de différences à date commune : cohorte traitée en 2019 et unités jamais traitées","tab:didsimple","Estimation & Coefficient & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 ["Effet moyen sur les traités (ATET), 2019 à 2024 & 70,2 & 3,9 & [62,5 ; 77,8] & "+P+" & 77,5",M,"Test de tendances parallèles avant 2019 & \\multicolumn{5}{c}{$F(1,179)$ = 2,18 ; $p$ = 0,142}","Unités témoins ; traitées ; observations & \\multicolumn{5}{c}{120 ; 60 ; 1\\,800}"],"@{}lccccc@{}",
 SRC+" Commandes \\texttt{didregress} et \\texttt{estat ptrends}.",taille="\\footnotesize")
dyn=[(-6,10.7,8.1,-5.2,26.5,"0,186",0),(-5,-17.4,8.1,-33.4,-1.5,"0,032",0),(-4,8.7,4.7,-0.5,17.8,"0,064",0),(-3,-0.6,4.3,-9.1,7.9,"0,888",0),(-2,4.7,4.3,-3.7,13.1,"0,272",0),(-1,0.9,4.4,-7.7,9.5,"0,838",0),
     (0,32.8,4.1,24.8,40.8,P,40),(1,47.2,4.1,39.2,55.2,P,55),(2,58.8,4.3,50.5,67.2,P,70),(3,72.2,5.4,61.7,82.7,P,85),(4,88.7,5.4,78.0,99.3,P,100),(5,98.4,7.8,83.0,113.7,P,115)]
f=lambda x:(("−" if x<0 else "")+f"{abs(x):.1f}").replace(".",",")
T("t_did","Effets moyens sur les traités selon la durée d'exposition (panel simulé à adoption échelonnée)","tab:did","Périodes depuis le traitement & ATET & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 sum([[f"{('−'+str(-e)) if e<0 else e} & {f(a)} & {f(s)} & [{f(l)} ; {f(h)}] & {p} & {f(float(v))}"]+([M] if e==-1 else []) for e,a,s,l,h,p,v in dyn],[])+[M,"Effet moyen d'ensemble après traitement & 59,8 & 3,4 & [53,1 ; 66,4] & "+P+" & 70,0"],"@{}cccccc@{}",
 SRC+" Commandes \\texttt{xthdidregress ra} puis \\texttt{estat aggregation, dynamic} et \\texttt{overall}. Avant le traitement, chaque coefficient compare une période à la précédente.",taille="\\footnotesize")
T("t_bacon","Décomposition de Goodman-Bacon de l'estimateur à doubles effets fixes (panel simulé)","tab:bacon","Type de comparaison & Poids & Estimation moyenne",
 ["Traitées contre jamais traitées & 75,3~\\% & 62,2","Traitées tôt contre traitées plus tard (pas encore traitées) & 14,0~\\% & 45,0","Traitées tard contre traitées plus tôt (déjà traitées) & 10,8~\\% & 14,3",M,"Estimateur à doubles effets fixes (somme pondérée) & 100~\\% & 54,6","Effet moyen vrai sur les observations traitées & & 70,0"],"@{}lcc@{}",SRC+" Commandes \\texttt{xtdidregress} et \\texttt{estat bdecomp}.")
T("t_grappes","Inférence avec six grappes, dont deux traitées (jeu \\texttt{smallg} de Stata)","tab:grappes","Méthode d'inférence & ATET & Erreur type & IC à 95~\\% & $p$",
 ["Bootstrap sauvage par grappe (poids de Webb, 1\\,000 tirages) & −0,939 & & [−1,249 ; −0,555] & 0,020","Données agrégées, variance HC2 & −0,996 & 0,137 & [−1,566 ; −0,425] & 0,017","Agrégation de Donald et Lang & −0,996 & 0,122 & [−1,249 ; −0,743] & "+P],"@{}lcccc@{}",
 SRC+" Commande \\texttt{didregress} avec les options \\texttt{wildbootstrap()}, \\texttt{aggregate(standard) vce(hc2)} et \\texttt{aggregate(dlang)}. L'intervalle du bootstrap sauvage est à 95,1~\\%.",taille="\\footnotesize")
nl=[(0,"−0,009","0,008","0,061","0,005","0,063"),(1,"−0,059","0,008","0,055","0,004","0,055"),(2,"−0,125","0,009","0,047","0,003","0,046"),(3,"−0,119","0,013","0,049","0,005","0,054"),(4,"−0,156","0,012","0,045","0,004","0,043")]
T("t_didnl","Résultat binaire : différence de différences linéaire et logistique, effets sur la probabilité","tab:didnl",
 " & \\multicolumn{2}{c}{DID linéaire} & \\multicolumn{2}{c}{DID logistique} & \\\\\n\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\nPériodes depuis le traitement & ATET & Erreur type & ATET & Erreur type & Valeur vraie",
 [" & ".join(map(str,r)) for r in nl]+[M,"Test de tendances parallèles (modèle logistique) & \\multicolumn{5}{c}{$\\chi^2(6)$ = 3,39 ; $p$ = 0,759}"],"@{}cccccc@{}",
 SRC+" Commandes \\texttt{xthdidregress twfe} et \\texttt{xthdidlogit}, puis \\texttt{estat aggregation, dynamic}. Panel de 6\\,000 unités sur 8 périodes.")
T("t_switch","Traitement réversible : effets normalisés par durée d'exposition","tab:switch","Horizon & Effet normalisé & Erreur type & IC à 95~\\% & $p$ & Valeur attendue",
 ["Placebo, −3 & 0,04 & 0,50 & [−0,95 ; 1,02] & 0,943 & 0,0","Placebo, −2 & −0,04 & 0,48 & [−0,97 ; 0,89] & 0,929 & 0,0","Placebo, −1 & 1,67 & 0,79 & [0,13 ; 3,21] & 0,033 & 0,0",M,
  "Exposition 1 & 31,31 & 0,78 & [29,79 ; 32,83] & "+P+" & 30,0","Exposition 2 & 23,15 & 0,42 & [22,33 ; 23,98] & "+P+" & 22,5","Exposition 3 & 12,88 & 0,44 & [12,02 ; 13,73] & "+P+" & 12,3","Exposition 4 & 8,17 & 0,50 & [7,20 ; 9,15] & "+P+" & 7,9",M,
  "Effet total par unité de traitement & 43,79 & 1,03 & [41,77 ; 45,81] & "+P+" & 45,0","Régression statique à doubles effets fixes & 36,56 & 0,47 & [35,64 ; 37,48] & "+P+" &",M,"Test conjoint des placebos & \\multicolumn{5}{c}{$\\chi^2(3)$ = 5,07 ; $p$ = 0,167}"],"@{}lccccc@{}",
 SRC+" Commandes \\texttt{xtswitchdid}, \\texttt{estat ptrends} et \\texttt{estat total}. Les valeurs attendues sont déduites du processus générateur : effet cumulé sur le résultat rapporté au nombre de campagnes de subvention reçues.",taille="\\footnotesize")
T("t_synth","Contrôle synthétique de la Californie : poids, ajustement et effets estimés (ventes de cigarettes, paquets par habitant)","tab:synth","Élément & Valeur",
 ["Poids de l'Utah & 34,2~\\%","Poids du Nevada & 24,0~\\%","Poids du Montana & 21,8~\\%","Poids du Colorado & 14,1~\\%","Poids du Connecticut & 5,9~\\%","Poids des 33 autres États & 0,0~\\%",M,
  "Erreur quadratique moyenne avant 1989 & 1,77","Ventes en 1988 : Californie ; contrôle synthétique & 90,1 ; 91,4",M,"Écart en 1989 ; 1994 ; 2000 (\\texttt{synth\\_runner}) & −7,9 ; −20,9 ; −24,3","Probabilité critique standardisée, par année & 0,000 à 0,026",M,
  "Contrôle synthétique (\\texttt{sdid, method(sc)}), effet moyen & −19,6 (erreur type 11,3 ; $p$ = 0,082)","Différence de différences synthétique & −15,6 (erreur type 10,3 ; $p$ = 0,129)","Différence de différences simple & −27,3 (erreur type 17,2 ; $p$ = 0,111)"],"@{}lc@{}",
 SRC+" Commandes \\texttt{synth}, \\texttt{synth\\_runner} et \\texttt{sdid} (variance par placebos, 200 tirages).")
T("t_debord","Effets directs et de débordement sur le rendement (kg/ha), erreurs types groupées par village","tab:debord","Coefficient & Estimation & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 ["\\multicolumn{6}{@{}l}{\\emph{A. Spécification agrégée (référence : témoins purs)}}","Ménage traité & 269,3 & 8,9 & [251,7 ; 286,9] & "+P+" &","Témoin exposé & 96,0 & 9,8 & [76,8 ; 115,3] & "+P+" &",M,
  "\\multicolumn{6}{@{}l}{\\emph{B. Par niveau de saturation}}","Débordement sur les non-traités, 25~\\% & 63,6 & 10,0 & [43,9 ; 83,4] & "+P+" & 60,0","Débordement sur les non-traités, 75~\\% & 190,6 & 15,6 & [159,9 ; 221,3] & "+P+" & 180,0",
  "Effet direct à saturation 25~\\% & 181,3 & 16,9 & [148,0 ; 214,5] & "+P+" & 160,0","Effet direct à saturation 75~\\% & 86,5 & 16,9 & [53,3 ; 119,7] & "+P+" & 80,0",M,"Villages ; ménages & \\multicolumn{5}{c}{300 ; 6\\,000}"],"@{}lccccc@{}",
 SRC+" Les valeurs vraies sont calculées aux saturations nominales de 25~\\% et 75~\\%.",taille="\\footnotesize")
T("t_gate","Effet moyen du crédit par groupe d'éducation (scores doublement robustes, découpage croisé)","tab:gate","Groupe d'éducation & Effectif & Effet moyen & Erreur type & IC à 95~\\% & Valeur vraie",
 ["0 à 2 années & 986 & 188,1 & 38,0 & [113,6 ; 262,6] & 150,5","3 à 4 années & 1\\,587 & 180,3 & 30,2 & [121,2 ; 239,4] & 189,6","5 années et plus & 1\\,427 & 273,3 & 32,8 & [209,0 ; 337,6] & 242,0",M,"Effet moyen (ATE) & 4\\,000 & 215,4 & 19,2 & [177,8 ; 253,0] & 198,6",
  "Pente de la projection sur l'éducation & & 19,6 & 9,8 & [0,4 ; 38,9] & 20,0",M,"Test d'égalité des trois effets de groupe & \\multicolumn{5}{c}{$\\chi^2(2)$ = 4,98 ; $p$ = 0,083}","Valeur de la règle « crédit à partir de 5 années » & & 1\\,743,8 & 13,5 & [1\\,717,4 ; 1\\,770,3] & 1\\,740,0"],"@{}lccccc@{}",
 SRC+" Commandes \\texttt{cate aipw}, \\texttt{estat gatetest}, \\texttt{estat projection} et \\texttt{estat policyeval}.",taille="\\footnotesize")
T("t_mediation","Décomposition de l'effet du bon sur le rendement par l'adoption (kg/ha)","tab:mediation","Effet & Estimation & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 ["Effet indirect naturel & 189,4 & 12,3 & [165,3 ; 213,5] & "+P+" & 104,1","Effet direct naturel & −77,6 & 16,0 & [−109,0 ; −46,3] & "+P+" & 0,0","Effet total & 111,8 & 18,6 & [75,3 ; 148,3] & "+P+" & 104,1"],"@{}lccccc@{}",SRC+" Commande \\texttt{mediate}.")
T("t_mediation2","Médiation à deux médiateurs parallèles : effet d'une formation sur le rendement (kg/ha)","tab:mediationdeux","Effet & Estimation & Erreur type & IC à 95~\\% & $p$ & Valeur vraie",
 ["Effet indirect par la dose d'engrais & 30,4 & 2,9 & [24,7 ; 36,1] & "+P+" & 32,0","Effet indirect par les pratiques culturales & 71,5 & 4,8 & [62,1 ; 80,9] & "+P+" & 75,0","Effet direct naturel & 94,8 & 6,6 & [81,8 ; 107,8] & "+P+" & 100,0","Effet total & 196,7 & 8,2 & [180,6 ; 212,8] & "+P+" & 207,0"],"@{}lccccc@{}",SRC+" Commande \\texttt{mediate} à deux médiateurs.")
T("t_synthmulti","Contrôle synthétique à plusieurs unités traitées : valeurs lues sur les graphiques de Stata (approximatives)","tab:synthmulti",
 "Élément & Même date & Dates échelonnées",
 ["Unités traitées & Californie, Géorgie, Illinois (1989) & Californie (1989), Géorgie (1988)","Unité de mesure de l'écart & paquets par habitant & indice (1 la dernière année avant traitement)","Témoins disponibles & 36 & 37, moins les États limitrophes exclus",M,
  "Écart moyen, 1\\textsuperscript{re} année & $\\approx$ −3 & $\\approx$ −0,04","Écart moyen, 6\\textsuperscript{e} année & $\\approx$ −11 & $\\approx$ −0,15","Écart moyen, 12\\textsuperscript{e} année & $\\approx$ −18 & $\\approx$ −0,19",M,
  "Probabilités critiques, années 1 à 5 & $\\approx$ 0,22 à 0,35 & $\\approx$ 0,15 puis moins de 0,04","Probabilités critiques, années 6 à 12 & $\\approx$ 0,07 à 0,16 & moins de 0,03",M,
  "Rang de l'ajustement avant traitement & non relevé & $\\approx$ 0,60","Rang de l'ajustement sur la période de validation & sans objet & $\\approx$ 0,67"],"@{}lcc@{}",
 "Source : graphiques exportés par Stata 19.5 le 13 novembre 2026 (\\texttt{effect\\_graphs}, \\texttt{pval\\_graphs}) et commentaires du do-file pour les rangs d'ajustement. Le journal de cette exécution n'ayant pas été transmis, les valeurs sont lues sur les figures~\\ref{fig:synthmd} et~\\ref{fig:synthech} et ne sont qu'approximatives. Les traitements de la Géorgie et de l'Illinois sont fictifs.",taille="\\footnotesize")
print("tables ok")
