* Identification et estimateurs
* Extrait de l'article : bloc de code n. 3

* Dossier de sortie des tableaux (cree par 00_master.do ; recree ici
* pour que le fichier reste executable seul).
capture mkdir "resultats"
capture mkdir "resultats/tableaux"
eststo clear

use menages_sim, clear
local X educ lsup dist i.femme

* Comparaison naive, biaisee par la selection
regress rdt i.credit, vce(robust)
eststo naif

* Ajustement par regression, ponderation inverse, double robustesse
teffects ra    (rdt `X') (credit)
eststo ra
teffects ipw   (rdt) (credit `X', logit)
eststo ipw
teffects aipw  (rdt `X') (credit `X', logit)
eststo aipw
teffects ipwra (rdt `X') (credit `X', logit), atet
eststo ipwra

* Appariement sur covariables avec correction de biais (Abadie et Imbens)
teffects nnmatch (rdt educ lsup dist i.femme) (credit), nneighbor(4) ///
    biasadj(educ lsup dist) ematch(i.femme) vce(robust, nn(2))
eststo nnmatch

* Appariement sur le score de propension
teffects psmatch (rdt) (credit `X', logit), nneighbor(1) caliper(0.1)
eststo psmatch

* Diagnostics : equilibre et recouvrement
quietly teffects ipw (rdt) (credit `X', logit)
tebalance summarize
tebalance overid
teoverlap, ptlevel(1)

* Elagage des scores extremes (regle de Crump et al., 2009)
logit credit `X'
predict double ps, pr
teffects aipw (rdt `X') (credit `X', logit) if inrange(ps, 0.1, 0.9)

* Selection des covariables par lasso en grande dimension
telasso (rdt c.(educ lsup dist age)##c.(educ lsup dist age) i.femme) ///
        (credit c.(educ lsup dist age)##c.(educ lsup dist age) i.femme)

* --- Tableau comparatif des estimateurs -------------------------------
esttab naif ra ipw aipw ipwra nnmatch psmatch ///
    using "resultats/tableaux/03_comparaison_estimateurs.rtf", ///
    se nostar label nobaselevels replace keep(1.credit r1vs0.credit) ///
    mtitles("MCO naif" "RA" "IPW" "AIPW" "IPWRA (ATET)" "Appariement" "Score de propension") ///
    title("Effet du credit sur le rendement : comparaison d'estimateurs")
eststo clear
