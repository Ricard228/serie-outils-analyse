* Validation du didacticiel : courbes sous Stata et journal du bloc 21
* A executer depuis le dossier des do-files, apres 00_master.do
* (menages_sim.dta et smoking.dta doivent etre presents).
* Chaque section est executee sous capture noisily : une erreur est
* affichee, son code retour est note, et l'execution se poursuit.

version 19
set more off
capture mkdir "resultats"
capture mkdir "resultats/figures"
capture mkdir "resultats/journaux"
capture log close valid
log using "resultats/journaux/validation_didacticiel.log", replace text name(valid)

* ---------------------------------------------------------------------
* Section 1 : courbe de puissance (fiche 1)
* ---------------------------------------------------------------------
capture noisily {
    power twomeans 1500 1560, sd(450) n(400(200)5000) graph
    graph export "resultats/figures/25_puissance.png", width(2000) replace
}
display "SECTION 1 : code retour " _rc

* ---------------------------------------------------------------------
* Section 2 : equilibre et recouvrement (fiche 2)
* ---------------------------------------------------------------------
capture noisily {
    use menages_sim, clear
    describe
    list id village educ superf bon adopt credit engrais rdt in 1/8
    quietly teffects ipw (rdt) (credit educ lsup dist i.femme, logit)
    tebalance summarize
    matrix T = r(table)
    matrix list T
    tebalance density educ
    graph export "resultats/figures/25_equilibre_densite_educ.png", width(2000) replace
    teoverlap, ptlevel(1)
    graph export "resultats/figures/25_recouvrement.png", width(2000) replace
}
display "SECTION 2 : code retour " _rc

* Graphique des differences standardisees avant et apres ponderation
capture noisily {
    preserve
    clear
    svmat double T, names(c)
    generate covariable = _n
    describe
    twoway (scatter covariable c1, msymbol(O)) ///
           (scatter covariable c2, msymbol(S)), ///
           xline(0) xline(-0.1 0.1, lpattern(dot)) ///
           ytitle("Covariable (ordre de tebalance)") ///
           xtitle("Difference standardisee") ///
           legend(order(1 "Avant ponderation" 2 "Apres ponderation"))
    graph export "resultats/figures/25_differences_standardisees.png", width(2000) replace
    restore
}
display "SECTION 2 bis : code retour " _rc

* ---------------------------------------------------------------------
* Section 3 : courbes de sensibilite (fiche 3)
* ---------------------------------------------------------------------
capture noisily {
    use menages_sim, clear
    sensemakr rdt credit educ lsup dist femme, treat(credit) ///
        benchmark(educ) kd(1 2 3) contourplot
    graph export "resultats/figures/25_sensibilite_contours.png", width(2000) replace
}
display "SECTION 3 : code retour " _rc

* ---------------------------------------------------------------------
* Section 4 : bornes de Lee, rappel des valeurs (fiche 7)
* ---------------------------------------------------------------------
capture noisily {
    use menages_sim, clear
    set seed 64
    gen double v = u + rnormal()
    gen byte repond = v > cond(bon, invnormal(0.10)*sqrt(2), invnormal(0.20)*sqrt(2))
    gen double rdt_obs = rdt if repond
    tabulate bon repond, row
    leebounds rdt_obs bon, select(repond) cieffect
}
display "SECTION 4 : code retour " _rc

* ---------------------------------------------------------------------
* Section 5 : sensibilite de la discontinuite a la fenetre (fiche 8)
* ---------------------------------------------------------------------
capture noisily {
    clear all
    set seed 4321
    set obs 5000
    gen score     = rnormal(0, 1)
    gen eligible  = score < 0
    gen transfert = runiform() < cond(eligible, 0.85, 0.10)
    gen taille    = 3 + rpoisson(2)
    gen lconso    = 10 + 0.40*score - 0.05*score^2 + 0.25*transfert ///
                    + rnormal(0, 0.4)
    gen z = -score
    describe
    list z eligible transfert taille lconso in 1/8
    tempname memoire
    tempfile resultats
    postfile `memoire' h effet borne_inf borne_sup using `resultats'
    foreach h of numlist 0.2(0.1)0.9 {
        quietly rdrobust lconso z, c(0) fuzzy(transfert) h(`h')
        post `memoire' (`h') (e(tau_cl)) (e(ci_l_rb)) (e(ci_r_rb))
    }
    postclose `memoire'
    use `resultats', clear
    list, clean
    twoway (rcap borne_inf borne_sup h) (scatter effet h), ///
           yline(0.25, lpattern(dash)) ///
           xtitle("Demi-largeur de la fenetre") ///
           ytitle("Effet estime du transfert") ///
           legend(order(2 "Estimation" 1 "Intervalle robuste a 95 %"))
    graph export "resultats/figures/25_fenetre_discontinuite.png", width(2000) replace
}
display "SECTION 5 : code retour " _rc

* ---------------------------------------------------------------------
* Section 6 : structure du panel (fiche 9)
* ---------------------------------------------------------------------
capture noisily {
    use panel_sim, clear
    describe
    xtset id annee
    xtdescribe
    list id annee cohorte traite y if inlist(id, 1, 121) & inrange(annee, 2017, 2020)
    tabulate cohorte annee if annee >= 2018, summarize(traite) nostandard nofreq
}
display "SECTION 6 : code retour " _rc

* ---------------------------------------------------------------------
* Section 7 : bloc 21 complet, cette fois journalise (fiche 11)
* ---------------------------------------------------------------------
capture noisily do 21_controle_synthetique.do
display "SECTION 7 : code retour " _rc

* ---------------------------------------------------------------------
* Section 8 : figure en faisceau pour la Californie seule (fiche 11)
* Le programme sc_toile est defini par le bloc 21, execute ci-dessus.
* ---------------------------------------------------------------------
capture noisily {
    sysuse smoking, clear
    tsset state year
    synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///
          retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///
          trunit(3) trperiod(1989) gen_vars
    display "p-valeur jointe (RMSPE post-traitement) : " %5.3f e(pval_joint_post)
    display "Rang de l'ajustement pre-traitement : " %5.3f e(avg_pre_rmspe_p)
    matrix list e(b)
    matrix list e(pvals_std)
    sc_toile effect, unites(state) temps(year) traitees(3) ///
        nom(toile_ca) ///
        fichier("resultats/figures/25_californie_effets_placebos.png") ///
        ytitre("Ecart au controle synthetique (paquets)") ///
        xtitre("Annee") xligne(1988) bornes(-40 40)
}
display "SECTION 8 : code retour " _rc

log close valid
display "Journal : resultats/journaux/validation_didacticiel.log"
