* Instrument binaire
* Extrait de l'article : bloc de code n. 6

* Dossier de sortie des tableaux (cree par 00_master.do ; recree ici
* pour que le fichier reste executable seul).
capture mkdir "resultats"
capture mkdir "resultats/tableaux"
eststo clear

use menages_sim, clear
local X educ lsup dist i.femme

* MCO : biaise vers le haut par l'aptitude inobservee
regress rdt i.adopt `X', vce(robust)
eststo mco

* Forme reduite (ITT) et premiere etape (part des conformistes)
regress rdt   i.bon, vce(robust)
eststo forme_reduite
regress adopt i.bon, vce(robust)
eststo premiere_etape

* Estimateur de Wald, puis doubles moindres carres avec covariables
ivregress 2sls rdt (adopt = bon), vce(robust)
eststo wald
ivregress 2sls rdt `X' (adopt = bon), vce(robust)
eststo iv_covariables
estat firststage
estat endogenous

* Inference robuste aux instruments faibles (Stata 19)
* Test d'Anderson-Rubin (modele juste identifie)
estat weakrobust
* Intervalle de confiance robuste
estat weakrobust, ci

* Effets fixes de village absorbes (Stata 19)
ivregress 2sls rdt `X' (adopt = bon), absorb(village) vce(cluster village)

* Valeurs vraies de la simulation
* LATE vrai (conformistes)
summarize tau if type == 2
* ATE vrai
summarize tau

* --- Tableau recapitulatif ---------------------------------------------
esttab mco forme_reduite premiere_etape wald iv_covariables ///
    using "resultats/tableaux/06_variable_instrumentale.rtf", ///
    se nostar label nobaselevels replace ///
    mtitles("MCO" "Forme reduite" "Premiere etape" "Wald" "2SLS + covariables") ///
    title("Instrument binaire : MCO, forme reduite, premiere etape et 2SLS")
eststo clear
