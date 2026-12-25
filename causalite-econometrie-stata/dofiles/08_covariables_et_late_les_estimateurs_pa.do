* Covariables et LATE : les estimateurs par ponderation
* Extrait de l'article : bloc de code n. 8

use menages_sim, clear

* Ponderation kappa normalisee : covariables dans le score de l'instrument
lateffects kappa (rdt) (adopt) (bon educ lsup dist i.femme)
* Equilibre des covariables selon l'instrument
latebalance summarize
* Recouvrement des scores de l'instrument
lateoverlap

* Equilibrage des covariables
lateffects balancing (rdt) (adopt) (bon educ lsup dist i.femme)

* Double robustesse : modeles de resultat et de traitement
lateffects ipwra (rdt educ lsup dist) (adopt educ lsup dist) ///
    (bon educ lsup dist i.femme)
