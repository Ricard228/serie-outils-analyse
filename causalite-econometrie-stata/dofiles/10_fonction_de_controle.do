* Fonction de controle
* Extrait de l'article : bloc de code n. 10

use menages_sim, clear

* Premiere etape probit, fonction de controle additive
cfregress rdt educ lsup dist i.femme (adopt = bon, probit), vce(robust)

* Fonction de controle en interaction avec le traitement
cfregress rdt educ lsup dist i.femme ///
    (adopt = bon, probit interact(adopt)), vce(robust)
