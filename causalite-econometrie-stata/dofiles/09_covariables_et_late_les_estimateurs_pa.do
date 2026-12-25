* Covariables et LATE : les estimateurs par ponderation
* Extrait de l'article : bloc de code n. 9

use menages_sim, clear
set seed 31
gen byte haut = educ >= 5
gen byte bon2 = runiform() < cond(haut, 0.75, 0.25)
gen byte adopt2 = cond(bon2, adopt1, adopt0)
gen double rdt2 = rdt0 + tau_c*credit + tau*adopt2

* Estimateur de Wald sans covariables : biaise
ivregress 2sls rdt2 (adopt2 = bon2), vce(robust)

* Covariables dans le score de l'instrument
lateffects kappa (rdt2) (adopt2) (bon2 educ i.haut)
latebalance summarize
