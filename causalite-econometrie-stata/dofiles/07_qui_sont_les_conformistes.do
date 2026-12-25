* Qui sont les conformistes ?
* Extrait de l'article : bloc de code n. 7

use menages_sim, clear

* Parts des trois types
quietly summarize adopt if bon == 0
scalar p_tp = r(mean)
quietly summarize adopt if bon == 1
scalar p_jp = 1 - r(mean)
display "Toujours preneurs : " %5.3f p_tp ///
        "  Jamais preneurs : " %5.3f p_jp ///
        "  Conformistes : "    %5.3f 1 - p_tp - p_jp

* Moyenne d'une covariable parmi les conformistes
foreach v of varlist educ superf dist {
    gen double `v'_D = `v'*adopt
    quietly ivregress 2sls `v'_D (adopt = bon)
    display "`v' : conformistes = " %7.3f _b[adopt]
    drop `v'_D
}

* Resultats potentiels moyens des conformistes
gen double yD  = rdt*adopt
gen double yND = rdt*(1 - adopt)
gen byte   nad = 1 - adopt
* Moyenne de Y(1) parmi les conformistes
ivregress 2sls yD  (adopt = bon)
* Moyenne de Y(0) parmi les conformistes
ivregress 2sls yND (nad   = bon)
