* Identification partielle et bornes
* Extrait de l'article : bloc de code n. 13

use menages_sim, clear
set seed 64

* Reponse a l'enquete liee a l'aptitude, plus frequente avec le bon
gen double v = u + rnormal()
gen byte repond = v > cond(bon, invnormal(0.10)*sqrt(2), invnormal(0.20)*sqrt(2))
gen double rdt_obs = rdt if repond

regress rdt_obs i.bon, vce(robust)
leebounds rdt_obs bon, select(repond) cieffect
