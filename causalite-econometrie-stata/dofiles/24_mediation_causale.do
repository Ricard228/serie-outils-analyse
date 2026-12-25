* Mediation causale
* Extrait de l'article : bloc de code n. 24

use menages_sim, clear

* Un mediateur binaire (logit), resultat lineaire
mediate (rdt educ lsup dist) (adopt educ lsup dist, logit) (bon)

* Deux mediateurs paralleles (StataNow) : effet d'une formation
clear all
set seed 606
set obs 4000
gen x = rnormal()
gen byte formation = runiform() < 0.5
gen pratiques = 0.5*formation + 0.3*x + rnormal()
gen engrais_std = 0.4*formation + 0.2*x + rnormal()
gen rdt = 100*formation + 150*pratiques + 80*engrais_std + 50*x + rnormal(0, 200)
mediate (rdt x) (pratiques x) (engrais_std x) (formation)

* Exemple du manuel : mediateurs sequentiels et effet direct controle
webuse qoflife, clear
mediate (hrqol) (depress) (physact) (arthritis), sequential ///
    tinteraction minteraction
estat cde, mvalue(physact=0 depress=7)
