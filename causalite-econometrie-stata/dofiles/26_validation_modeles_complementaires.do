* =====================================================================
* 26_validation_modeles_complementaires.do
* Validation des commandes non encore executees de la serie video
* (numerotation chronologique des episodes, de 00 a 32)
* (modeles de la liste complementaire : effets fixes, Heckman, changement
* de regime, MTE, discontinuite dans la pente, changements dans les
* changements, double apprentissage automatique, forets causales,
* DID echelonnees, controle synthetique augmente, completion de
* matrices, sensibilite aux tendances paralleles).
*
* A executer dans le dossier dofiles_causalite_stata, apres 00_master.do :
* les fichiers menages_sim.dta et panel_sim.dta doivent exister.
*
* AVERTISSEMENT : ce fichier n'a pas ete execute par son auteur. Les
* syntaxes ont ete verifiees sur la documentation des modules. Chaque
* section est protegee par capture noisily : une erreur n'arrete pas le
* fichier, et son code retour est affiche. Renvoyer le journal
* resultats/journaux/validation_modeles_complementaires.log.
* =====================================================================
version 19
clear all
set more off
capture mkdir "resultats"
capture mkdir "resultats/journaux"
capture mkdir "resultats/figures"
capture log close v26
log using "resultats/journaux/validation_modeles_complementaires.log", replace text name(v26)

* ---------------------------------------------------------------------
* Installation des modules communautaires : a faire une seule fois.
* Remplacer 0 par 1 pour installer.
* ---------------------------------------------------------------------
local installer 0
if `installer' {
    foreach m in ftools reghdfe avar psmatch2 movestay mtefe cic ddml pystacked ///
        eventstudyinteract event_plot did_multiplegt_dyn did_imputation ///
        honestdid drdid csdid distinct elasticregress coefplot _gwtmean {
        capture noisily ssc install `m', replace
    }
    capture noisily ssc install rdrobust, replace
    capture noisily ssc install synth, replace all
    capture noisily ssc install allsynth, replace all
    capture noisily net install fect, ///
        from("https://raw.githubusercontent.com/xuyiqing/fect_stata/master/") replace
}

* =====================================================================
display _newline "=== EPISODE 03 : effets fixes sur donnees de panel ==="
capture noisily {
    capture confirm file "panel_sim.dta"
    if _rc quietly do "16_difference_de_differences.do"
    use panel_sim, clear
    xtset id annee
    * Reference : difference de differences, cohorte 2019 contre jamais traites
    didregress (y) (traite) if inlist(cohorte, 0, 2019), group(id) time(annee)
    * Effets fixes d'unite et d'annee : meme coefficient attendu
    xtreg y traite i.annee if inlist(cohorte, 0, 2019), fe vce(cluster id)
    reghdfe y traite if inlist(cohorte, 0, 2019), absorb(id annee) vce(cluster id)
    * Regression empilee, sans effets fixes d'unite, pour comparaison
    regress y traite i.annee if inlist(cohorte, 0, 2019), vce(cluster id)
}
display "EPISODE 03 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 05 : selection de Heckman et traitement endogene ==="
capture noisily {
    * Traitement endogene : adoption, avec le bon comme variable exclue
    use menages_sim, clear
    etregress rdt educ lsup dist i.femme, ///
        treat(adopt = bon educ lsup dist i.femme) vce(robust)
    etregress rdt educ lsup dist i.femme, ///
        treat(adopt = bon educ lsup dist i.femme) twostep
    * Selection de l'echantillon : prix observe seulement en cas de vente
    clear
    set seed 2601
    set obs 3000
    gen educ = rpoisson(4)
    gen lsup = rnormal(0.5, 0.5)
    gen byte collecte = runiform() < 0.5
    matrix C = (1, 0.6 \ 0.6, 1)
    drawnorm e u, corr(C)
    gen byte vend = (-0.3 + 0.10*educ + 0.8*collecte + u > 0)
    * Valeurs vraies : 0.05 pour educ, 0.10 pour lsup
    gen lprix = 5 + 0.05*educ + 0.10*lsup + 0.3*e if vend
    regress lprix educ lsup
    heckman lprix educ lsup, select(vend = educ lsup collecte) twostep
    heckman lprix educ lsup, select(vend = educ lsup collecte) vce(robust)
}
display "EPISODE 05 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 06 : appariement sur score de propension (psmatch2) ==="
capture noisily {
    use menages_sim, clear
    * Commande native, deja executee : reference
    teffects psmatch (rdt) (credit educ lsup dist i.femme, logit), nneighbor(1) caliper(0.1)
    teffects psmatch (rdt) (credit educ lsup dist i.femme, logit), atet
    tebalance summarize
    * Module communautaire : erreurs types sans prise en compte du score estime
    psmatch2 credit educ lsup dist femme, outcome(rdt) neighbor(1) caliper(0.1) common ate logit
    pstest educ lsup dist femme, both
}
display "EPISODE 06 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 12 : regression a changement de regime endogene, ESR (movestay) ==="
capture noisily {
    use menages_sim, clear
    * movestay n'accepte pas la notation i. : femme est deja une indicatrice
    movestay rdt educ lsup dist femme, ///
        select(adopt = bon educ lsup dist femme)
    * Rendements attendus, observes et contrefactuels
    mspredict y11, yc1_1
    mspredict y21, yc2_1
    mspredict y12, yc1_2
    mspredict y22, yc2_2
    gen double att_i = y11 - y21 if adopt == 1
    gen double atu_i = y12 - y22 if adopt == 0
    summarize att_i atu_i
}
display "EPISODE 12 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 13 : effets marginaux du traitement (mtefe) ==="
capture noisily {
    clear
    set seed 2602
    set obs 5000
    gen educ = rpoisson(4)
    gen lsup = rnormal(0.5, 0.5)
    * Instrument continu : distance au conseiller agricole (km)
    gen dvulg = runiform(0, 20)
    gen v = rnormal()
    gen byte adopt = (0.8 + 0.08*educ - 0.12*dvulg - v > 0)
    gen uD = normal(v)
    gen y0 = 1500 + 40*educ + 150*lsup + rnormal(0, 250)
    * Effet marginal vrai : 600 - 400 u ; effet moyen vrai : 400
    gen y1 = y0 + 600 - 400*uD
    gen rdt = cond(adopt, y1, y0)
    mtefe rdt educ lsup (adopt = dvulg)
    mtefe rdt educ lsup (adopt = dvulg), polynomial(2)
    capture noisily graph export "resultats/figures/26_mte_polynomial.png", width(2000) replace
    * splines() recoit des points de rupture dans (0,1), avec polynomial(2) ou plus
    mtefe rdt educ lsup (adopt = dvulg), polynomial(2) splines(0.33 0.67)
}
display "EPISODE 13 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 16 : discontinuite dans la pente ==="
capture noisily {
    clear
    set seed 2603
    set obs 8000
    * Variable de classement centree sur le seuil
    gen v = runiform(-2, 2)
    * Regle : 50 par unite jusqu'au seuil, plafond ensuite (pente : 50 puis 0)
    gen b = cond(v < 0, 50*(v + 2), 100)
    * Effet vrai de la subvention : 1.5
    gen y = 1200 + 30*v + 1.5*b + rnormal(0, 80)
    rdplot y v, c(0) p(2)
    capture noisily graph export "resultats/figures/26_rkd_rdplot.png", width(2000) replace
    * Plan net : changement de pente du resultat, a diviser par celui de la regle
    rdrobust y v, c(0) deriv(1) p(2)
    display "Effet (plan net) = " %6.3f e(tau_cl)/(-50) "   valeur vraie : 1.5"
    * Plan flou : subvention recue mesuree avec ecart a la regle
    gen b_obs = b + rnormal(0, 10)
    rdrobust y v, c(0) deriv(1) p(2) fuzzy(b_obs)
}
display "EPISODE 16 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 17 : changements dans les changements (cic) ==="
capture noisily {
    clear
    set seed 2604
    set obs 4000
    gen byte traite = _n > 2000
    gen byte post = mod(_n, 2)
    gen u = rnormal() + 0.5*traite
    gen y0 = exp(6 + 0.4*u + 0.2*post*(1 + 0.5*u))
    * Effet vrai sur les traites, apres : 100 + 0.2 y0 (croissant avec le rang)
    gen y = y0 + traite*post*(100 + 0.2*y0)
    cic continuous y traite post, at(10 25 50 75 90)
    cic continuous y traite post, did at(50) vce(bootstrap, reps(100))
}
display "EPISODE 17 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 20 : double apprentissage automatique (ddml) ==="
capture noisily {
    use menages_sim, clear
    global Y rdt
    global D credit
    global X educ lsup dist age femme
    set seed 123
    ddml init partial, kfolds(5)
    ddml E[Y|X]: reg $Y $X
    ddml E[Y|X]: pystacked $Y $X, type(reg) method(rf)
    ddml E[D|X]: reg $D $X
    ddml E[D|X]: pystacked $D $X, type(reg) method(rf)
    ddml crossfit
    ddml estimate, robust
}
display "EPISODE 20 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 22 : foret causale (cate) : effets individualises ==="
capture noisily {
    use menages_sim, clear
    cate aipw (rdt educ lsup dist i.femme) (credit), rseed(123)
    predict double iate_hat
    summarize iate_hat, detail
}
display "EPISODE 22 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 26 : Sun et Abraham (eventstudyinteract) ==="
capture noisily {
    use panel_sim, clear
    gen rel = annee - cohorte if cohorte > 0
    * Periodes relatives avant l'entree ; la periode -1 est la reference
    forvalues k = 2/5 {
        gen byte av`k' = (rel == -`k')
    }
    * Periodes lointaines regroupees
    gen byte av6p = (rel <= -6)
    forvalues k = 0/5 {
        gen byte ap`k' = (rel == `k')
    }
    * Cohorte manquante pour les jamais traites ; indicatrice du groupe temoin
    gen first = cohorte if cohorte > 0
    gen byte jamais = (cohorte == 0)
    eventstudyinteract y av* ap*, cohort(first) control_cohort(jamais) ///
        absorb(i.id i.annee) vce(cluster id)
    * Valeurs vraies : 40 + 15 k pour la periode relative k
}
display "EPISODE 26 : code retour " _rc
capture noisily {
    matrix b_iw = e(b_iw)
    matrix V_iw = e(V_iw)
    ereturn post b_iw V_iw
    event_plot, default_look stub_lag(ap#) stub_lead(av#) together ///
        graph_opt(xtitle("Periodes depuis l'entree") ytitle("Effet estime"))
    graph export "resultats/figures/26_sun_abraham.png", width(2000) replace
}
display "EPISODE 26 (graphique) : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 27 : de Chaisemartin et D'Haultfoeuille ==="
capture noisily {
    * Memes donnees que 20_traitements_reversibles_ou_multivalues.do
    clear
    set seed 404
    set obs 600
    gen id = _n
    gen double r1 = runiform()
    gen F = cond(r1 < 0.30, 0, cond(r1 < 0.50, 3, cond(r1 < 0.70, 4, cond(r1 < 0.85, 5, 6))))
    gen duree = cond(runiform() < 0.5, 2, 99)
    gen ai = rnormal(0, 20)
    expand 8
    bysort id: gen t = _n
    gen byte subv = F > 0 & t >= F & t < F + duree
    xtset id t
    gen byte subv_prec = cond(missing(L.subv), 0, L.subv)
    gen y = ai + 5*t + 30*subv + 15*subv_prec + rnormal(0, 10)
    * Commande native (deja executee) puis commande communautaire
    xtswitchdid (y) (subv), group(id) neffects(4)
    estat total
    did_multiplegt_dyn y id t subv, effects(4) placebo(2) cluster(id)
    capture noisily graph export "resultats/figures/26_did_multiplegt_dyn.png", width(2000) replace
}
display "EPISODE 27 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 28 : imputation (Borusyak, Jaravel et Spiess) ==="
capture noisily {
    use panel_sim, clear
    gen first = cohorte if cohorte > 0
    did_imputation y id annee first, horizons(0/5) pretrends(3) autosample
    event_plot, default_look stub_lag(tau#) stub_lead(pre#) together ///
        graph_opt(xtitle("Periodes depuis l'entree") ytitle("Effet estime"))
    graph export "resultats/figures/26_imputation.png", width(2000) replace
}
display "EPISODE 28 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 30 : controle synthetique avec correction du biais ==="
capture noisily {
    sysuse smoking, clear
    tsset state year
    allsynth cigsale beer(1984(1)1988) lnincome retprice age15to24 ///
        cigsale(1988) cigsale(1980) cigsale(1975), ///
        trunit(3) trperiod(1989) xperiod(1980(1)1988) nested ///
        bcorrect(merge ridge) gapfigure(classic bcorrect) ///
        keep("resultats/ascm_californie") replace
    capture noisily graph export "resultats/figures/26_ascm_californie.png", width(2000) replace
}
display "EPISODE 30 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 31 : completion de matrices (fect) ==="
capture noisily {
    use panel_sim, clear
    fect y, treat(traite) unit(id) time(annee) method("mc") ///
        lambda(0.001 0.004 0.016) se nboots(100)
    capture noisily graph export "resultats/figures/26_fect_mc.png", width(2000) replace
}
display "EPISODE 31 : code retour " _rc

* =====================================================================
display _newline "=== EPISODE 32 : sensibilite aux tendances paralleles (honestdid) ==="
capture noisily {
    webuse akc, clear
    bysort breed: egen g = min(cond(movie == 1, year, .))
    replace g = 0 if missing(g)
    csdid registered best, ivar(breed) time(year) gvar(g) method(dripw)
    estat event, estore(cs)
    estimates restore cs
    * Verifier l'ordre des coefficients avant de fixer pre() et post()
    matrix list e(b)
    * Positions : 1-2 moyennes ; 3-7 avant l'entree ; 8-14 apres
    honestdid, pre(3/7) post(8/14) mvec(0.5(0.5)2) coefplot
    capture noisily graph export "resultats/figures/26_honestdid.png", width(2000) replace
}
display "EPISODE 32 : code retour " _rc

log close v26
