* Regression sur discontinuite
* Extrait de l'article : bloc de code n. 14

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

clear all
set seed 4321
set obs 5000
* Score centre sur le seuil
gen score     = rnormal(0, 1)
gen eligible  = score < 0
* Attribution imparfaite du transfert : plan flou
gen transfert = runiform() < cond(eligible, 0.85, 0.10)
gen taille    = 3 + rpoisson(2)
gen lconso    = 10 + 0.40*score - 0.05*score^2 + 0.25*transfert ///
                + rnormal(0, 0.4)
* Les eligibles sont a droite du seuil
gen z = -score

* Representation graphique
rdplot lconso z, c(0) p(2)
graph export "resultats/figures/14_rdplot.png", width(2000) replace

* Plan net : effet de l'eligibilite (ITT au seuil)
rdrobust lconso z, c(0) kernel(triangular) bwselect(mserd) all

* Plan flou : effet du transfert pour les conformistes au seuil
rdrobust lconso z, c(0) fuzzy(transfert) bwselect(mserd) all

* Validite : absence de manipulation et continuite d'une covariable
rddensity z, c(0) plot
graph export "resultats/figures/14_densite_manipulation.png", width(2000) replace
rdrobust taille z, c(0)

* Robustesse : seuils placebo et sensibilite a la fenetre
rdrobust lconso z if z > 0, c(0.5)
rdrobust lconso z if z < 0, c(-0.5)
foreach h of numlist 0.2 0.4 0.6 {
    rdrobust lconso z, c(0) fuzzy(transfert) h(`h')
}
