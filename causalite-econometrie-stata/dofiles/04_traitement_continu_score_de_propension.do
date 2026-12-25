* Traitement continu : score de propension generalise
* Extrait de l'article : bloc de code n. 4

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

use menages_sim, clear

* Etape 1 : densite conditionnelle de la dose (log-normale)
gen double leng = ln(engrais)
regress leng educ lsup
predict double mu_e, xb
scalar s_c = e(rmse)

* Etape 2 : poids stabilises
quietly summarize leng
gen double w = normalden(leng, r(mean), r(sd)) / normalden(leng, mu_e, s_c)
* Controle des poids extremes
summarize w, detail

* Etape 3 : fonction dose-reponse ponderee
regress rdt c.engrais##c.engrais [pweight = w], vce(robust)
margins, at(engrais = (15(15)60))
marginsplot
graph export "resultats/figures/04_dose_reponse.png", width(2000) replace
