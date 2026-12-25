* Analyse de sensibilite
* Extrait de l'article : bloc de code n. 5

use menages_sim, clear

* Valeur de robustesse et comparaison a une covariable de reference (SSC)
sensemakr rdt credit educ lsup dist femme, treat(credit) ///
    benchmark(educ) kd(1 2 3)

* Coefficient de proportionnalite d'Oster (SSC)
regress rdt credit educ lsup dist femme
local rmax = min(1, 1.3*e(r2))
psacalc delta credit, rmax(`rmax')

* Test de falsification : effet sur une variable predeterminee
teffects aipw (age educ lsup dist) (credit educ lsup dist i.femme, logit)
