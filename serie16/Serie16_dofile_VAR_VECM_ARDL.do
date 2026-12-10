* ==========================================================================
* Didacticiel : modèles VAR, VECM et ARDL
* Do-file reproductible (Stata 17 ou version ultérieure)
* Base : Serie16_base_trimestrielle_VAR_VECM_ARDL.dta (données trimestrielles simulées, 1990q1-2024q4)
* ==========================================================================
version 17
clear all
set more off
* Adapter le chemin du dossier de travail
cd "D:\Bureau\didacticiel_var_vecm_ardl"
capture log close
log using "Serie16_log_execution_Stata_VAR_VECM_ARDL.log", replace text
* Installation des commandes communautaires (une seule fois)
capture which kpss
if _rc ssc install kpss
capture which ardl
if _rc ssc install ardl

* Chargement de la base et déclaration de la structure temporelle
use "Serie16_base_trimestrielle_VAR_VECM_ARDL.dta", clear
generate t = yq(annee, trim)
format t %tq
tsset t
* Différences premières (en points de pourcentage de croissance)
generate dlc = 100*D.lc
generate dly = 100*D.ly
label variable dlc "Croissance de la consommation (D.lc x 100)"
label variable dly "Croissance du revenu (D.ly x 100)"
* Description des variables
describe
summarize lc ly dlc dly dpw gq infl
* Style graphique sobre (fond blanc)
set scheme s1color

* Séries en niveau (avant différenciation) : tendance stochastique visible
tsline lc, title("lc en niveau") ytitle("") xtitle("") tlabel(1990q1 2000q1 2010q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) name(g_lc, replace) nodraw
tsline ly, title("ly en niveau") ytitle("") xtitle("") tlabel(1990q1 2000q1 2010q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) name(g_ly, replace) nodraw
* Séries différenciées (après différenciation) : fluctuations autour d'une moyenne
tsline dlc, title("D.lc (x 100)") ytitle("") xtitle("") tlabel(1990q1 2000q1 2010q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) yline(0) name(g_dlc, replace) nodraw
tsline dly, title("D.ly (x 100)") ytitle("") xtitle("") tlabel(1990q1 2000q1 2010q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) yline(0) name(g_dly, replace) nodraw
graph combine g_lc g_ly g_dlc g_dly, cols(2) ///
    title("Avant et après différenciation") name(g_niv_diff, replace)
graph export "fig_niveau_difference.png", replace width(2400)
* Variables stationnaires du bloc VAR
tsline dpw, title("dpw") ytitle("") xtitle("") tlabel(1990q1 2005q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) yline(0) name(g_dpw, replace) nodraw
tsline gq, title("gq") ytitle("") xtitle("") tlabel(1990q1 2005q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) yline(0) name(g_gq, replace) nodraw
tsline infl, title("infl") ytitle("") xtitle("") tlabel(1990q1 2005q1 2020q1) ylabel(#4, angle(0) format(%4.1f)) yline(0) name(g_infl, replace) nodraw
graph combine g_dpw g_gq g_infl, cols(3) xsize(9) ysize(3.6) iscale(1.5) ///
    title("Variables du bloc VAR (niveau)") name(g_blocvar, replace)
graph export "fig_series_var.png", replace width(2400)

* Corrélogrammes : autocorrélations totales (ACF) et partielles (PACF)
corrgram lc, lags(12)
corrgram dlc, lags(12)
* Graphiques ACF et PACF, avant et après différenciation
foreach v in lc ly {
    ac `v', lags(20) title("ACF de `v'") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(ac_`v', replace) nodraw
    pac `v', lags(20) title("PACF de `v'") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(pac_`v', replace) nodraw
    ac d`v', lags(20) title("ACF de D.`v'") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(ac_d`v', replace) nodraw
    pac d`v', lags(20) title("PACF de D.`v'") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(pac_d`v', replace) nodraw
    graph combine ac_`v' pac_`v' ac_d`v' pac_d`v', cols(2) ///
        title("Corrélogrammes de `v' : niveau et différence") name(cg_`v', replace)
    graph export "fig_acf_pacf_`v'.png", replace width(2400)
}
* Corrélogrammes d'une variable stationnaire (inflation alimentaire)
ac infl, lags(20) title("ACF de infl") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(ac_infl, replace) nodraw
pac infl, lags(20) title("PACF de infl") ytitle("") ylabel(#5, angle(0) format(%3.1f)) note("") name(pac_infl, replace) nodraw
graph combine ac_infl pac_infl, cols(2) xsize(8) ysize(3.6) iscale(1.3) ///
    title("Corrélogrammes de infl (variable stationnaire)") name(cg_infl, replace)
graph export "fig_acf_pacf_infl.png", replace width(2400)

* Tests ADF et PP en niveau avec constante et tendance (variables tendancielles)
foreach v in lc ly {
    dfuller `v', trend lags(4) regress
    pperron `v', trend lags(4)
    kpss `v', maxlag(4)
}
* Tests ADF et PP avec constante seule (variables sans tendance)
foreach v in dpw gq infl {
    dfuller `v', lags(4)
    pperron `v', lags(4)
    kpss `v', maxlag(4) notrend
}
* Tests sur les différences premières des variables I(1) présumées
foreach v in lc ly {
    dfuller D.`v', lags(4)
    pperron D.`v', lags(4)
    kpss D.`v', maxlag(4) notrend
}
* Variante : DF-GLS avec sélection automatique du retard
dfgls lc, maxlag(8)

* Sélection de l'ordre du VAR (bloc stationnaire)
varsoc dpw gq infl, maxlag(8)

* Estimation du VAR(2) ; l'ordre des variables fixe l'ordre de Cholesky
var dpw gq infl, lags(1/2)
estimates store var2
* Autocorrélation des résidus (test LM) et normalité
varlmar, mlag(4)
varnorm, jbera
* Stabilité : toutes les valeurs propres doivent être de module inférieur à 1
varstable, graph
graph export "fig_stabilite_var.png", replace width(1600)

* Causalité au sens de Granger (tests de Wald équation par équation)
vargranger
* Test équivalent écrit à la main dans l'équation de l'inflation
test [infl]L.dpw [infl]L2.dpw

* Moyenne de long horizon : mu = (I - A1 - A2)^(-1) c
* Dans e(b), chaque équation range ses coefficients ainsi :
* L.dpw L2.dpw L.gq L2.gq L.infl L2.infl _cons
mata:
b  = st_matrix("e(b)")
B  = rowshape(b, 3)
A1 = B[., (1, 3, 5)]
A2 = B[., (2, 4, 6)]
c  = B[., 7]
mu = luinv(I(3) - A1 - A2) * c
mu
end

* Fonctions de réponse impulsionnelle orthogonalisées et décomposition de variance
irf create var2, set(irf_var, replace) step(12)
irf graph oirf, impulse(dpw) response(infl gq) name(g_irf1, replace)
graph export "fig_irf_dpw.png", replace width(2000)
irf graph oirf, impulse(gq) response(infl) name(g_irf2, replace)
graph export "fig_irf_gq.png", replace width(2000)
irf table oirf, impulse(dpw) response(infl)
irf table fevd, impulse(dpw gq infl) response(infl) step(12)
* Prévisions dynamiques sur 8 trimestres
fcast compute f_, step(8)
fcast graph f_infl, name(g_fcast, replace)
graph export "fig_prevision_infl.png", replace width(2000)
* fcast ajoute 8 trimestres vides à la base : on les retire avant la suite
drop if t > tq(2024q4)

* Ordre du VAR en niveau (les retards du VECM valent p - 1)
varsoc lc ly, maxlag(8)

* Test de cointégration de Johansen (constante non restreinte)
vecrank lc ly, lags(2) trend(constant) max levela

* Estimation du VECM avec un vecteur de cointégration
vec lc ly, rank(1) lags(2) trend(constant)
estimates store vecm_base
* Vitesse d'ajustement, délai moyen et demi-vie
scalar alpha_c = _b[D_lc:L._ce1]
display "alpha (lc)          = " %7.4f alpha_c
display "délai moyen 1/|a|   = " %7.2f 1/abs(alpha_c) " trimestres"
display "demi-vie            = " %7.2f ln(0.5)/ln(1+alpha_c) " trimestres"
* Terme de correction d'erreur estimé
predict ect, ce equation(_ce1)
tsline ect, yline(0) title("Écart à l'équilibre de long terme") ylabel(, angle(0)) xtitle("") ytitle("ECT") name(g_ect, replace)
graph export "fig_ect.png", replace width(2000)

* Diagnostics du VECM
veclmar, mlag(4)
vecnorm, jbera
* Stabilité : k - r = 1 valeur propre unitaire, les autres de module < 1
vecstable, graph
graph export "fig_stabilite_vecm.png", replace width(1600)
* Corrélogramme du terme de correction d'erreur (doit décroître rapidement)
ac ect, lags(20) title("ACF du terme de correction d'erreur") ylabel(, angle(0) format(%3.1f)) name(ac_ect, replace)
graph export "fig_acf_ect.png", replace width(2000)

* Test de Wald de la restriction de long terme beta = 0,8
* (les paramètres de beta sont stockés dans e(beta) et e(V_beta))
matrix bb = e(beta)
matrix Vb = e(V_beta)
scalar j_ly = colnumb(bb, "_ce1:ly")
scalar z_b = (el(bb, 1, j_ly) + 0.8) / sqrt(el(Vb, j_ly, j_ly))
display "z = " %6.3f z_b "   p = " %6.4f 2*normal(-abs(z_b))
* Test d'exogénéité faible du revenu (alpha_y = 0)
constraint define 1 [D_ly]L._ce1 = 0
vec lc ly, rank(1) lags(2) trend(constant) aconstraints(1)
estimates store vecm_exo
lrtest vecm_base vecm_exo, df(1)

* Réponses du VECM : un choc de revenu a un effet permanent sur la consommation
estimates restore vecm_base
irf create vec1, set(irf_vec, replace) step(20)
irf graph oirf, impulse(ly) response(lc) name(g_irf_vec, replace)
graph export "fig_irf_vecm.png", replace width(2000)

* Sélection automatique des retards par le critère AIC (au plus 4 retards)
ardl lc ly infl, maxlags(4) aic
* Variante : critère de Schwarz (SBIC)
ardl lc ly infl, maxlags(4) bic

* ARDL(1,1,1) en niveau et coefficients de long terme par la méthode delta
ardl lc ly infl, lags(1 1 1)
* Réplication par les MCO pour accéder à tous les tests post-estimation
regress lc L.lc ly L.ly infl L.infl
nlcom (theta_ly: (_b[ly] + _b[L.ly]) / (1 - _b[L.lc]))       ///
      (theta_infl: (_b[infl] + _b[L.infl]) / (1 - _b[L.lc]))

* Forme à correction d'erreur (paramétrisation ec1 : long terme en t-1)
ardl lc ly infl, lags(1 1 1) ec1
* Vitesse d'ajustement, délai moyen et demi-vie
display "lambda            = " %7.4f _b[ADJ:L.lc]
display "délai moyen 1/|l| = " %7.2f 1/abs(_b[ADJ:L.lc]) " trimestres"
display "demi-vie          = " %7.2f ln(0.5)/ln(1+_b[ADJ:L.lc]) " trimestres"
* Test des bornes de Pesaran, Shin et Smith (2001)
estat ectest

* Vérification manuelle : ECM non restreint estimé par les MCO
regress D.lc L.lc L.ly L.infl D.ly D.infl
* Statistique F des bornes (nullité jointe des termes en niveau)
test L.lc L.ly L.infl
* Statistique t des bornes : t de Student du coefficient de L.lc
display _b[L.lc] / _se[L.lc]

* Diagnostics sur le modèle en niveau
quietly regress lc L.lc ly L.ly infl L.infl
estat bgodfrey, lags(1/4)
estat hettest
estat imtest, white
* Normalité des résidus : statistique de Jarque-Bera calculée à la main
predict u_ardl, residuals
quietly summarize u_ardl, detail
scalar jb = r(N)/6 * (r(skewness)^2 + (r(kurtosis) - 3)^2/4)
display "Jarque-Bera = " %6.3f jb "   p = " %6.4f chi2tail(2, jb)
quietly regress lc L.lc ly L.ly infl L.infl
estat ovtest
* Corrélogramme des résidus (aucun pic hors de la bande de confiance attendu)
ac u_ardl, lags(20) title("ACF des résidus de l'ARDL") ylabel(, angle(0) format(%3.1f)) name(ac_u, replace)
graph export "fig_acf_residus_ardl.png", replace width(2000)
* Stabilité des paramètres (CUSUM sur résidus récursifs)
estat sbcusum
graph export "fig_cusum.png", replace width(2000)

log close
