* Experimentations randomisees
* Extrait de l'article : bloc de code n. 2

* Dossier de sortie des tableaux (cree par 00_master.do ; recree ici
* pour que le fichier reste executable seul).
capture mkdir "resultats"
capture mkdir "resultats/tableaux"

use menages_sim, clear

* 1. Equilibre des covariables
dtable age educ superf i.femme dist, by(bon, tests) nformat(%9.2f mean sd) ///
    export("resultats/tableaux/02_equilibre_covariables.docx", replace)

* 2. Estimateur de Neyman : difference de moyennes, variance robuste
regress rdt i.bon, vce(robust)

* 3. Ajustement par covariables centrees et interactions (Lin, 2013)
foreach v of varlist educ lsup dist femme {
    summarize `v', meanonly
    gen c_`v' = `v' - r(mean)
}
regress rdt i.bon##c.(c_educ c_lsup c_dist c_femme), vce(robust)

* 4. Inference par randomisation (hypothese nulle stricte de Fisher)
permute bon diff = _b[1.bon], reps(2000) seed(123) nodots: ///
    regress rdt i.bon

* 5. Puissance ex ante pour un effet minimal detectable de 60 kg/ha
power twomeans 1500 1560, sd(450) power(0.8)
power twomeans 1500 1560, sd(450) cluster m1(20) m2(20) rho(0.05) power(0.8)
