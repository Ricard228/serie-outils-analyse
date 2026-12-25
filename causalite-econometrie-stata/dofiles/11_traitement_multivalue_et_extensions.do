* Traitement multivalue et extensions
* Extrait de l'article : bloc de code n. 11

clear all
set seed 55
set obs 6000
gen aptitude = rnormal()
gen byte reforme = runiform() < 0.5
gen s0 = min(16, max(4, round(9 + 2*aptitude + rnormal(0, 1.5))))
gen scol = cond(reforme, max(s0, 10), s0)
gen lsalaire = 0.6 + 0.10*min(scol, 10) + 0.05*max(scol - 10, 0) ///
               + 0.15*aptitude + rnormal(0, 0.3)

regress lsalaire scol, vce(robust)
ivregress 2sls lsalaire (scol = reforme), vce(robust)

* Poids de la reponse causale moyenne par niveau de scolarite
levelsof scol, local(niveaux)
foreach j of local niveaux {
    gen byte s_ge = scol >= `j'
    quietly regress s_ge reforme
    display "Niveau `j' : poids non normalise = " %6.4f _b[reforme]
    drop s_ge
}
