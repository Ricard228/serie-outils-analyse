* Diagnostic de l'estimateur a effet homogene et petits nombres de grappes
* Extrait de l'article : bloc de code n. 17

* Decomposition de Goodman-Bacon
* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

webuse akc, clear
xtset breed
xtdidregress (registered) (movie), group(breed) time(year)
estat bdecomp
estat bdecomp, graph notable noheader
graph export "resultats/figures/17_decomposition_bacon.png", width(2000) replace

* Inference avec peu de grappes
webuse smallg, clear
didregress (outcome x i.b) (treated), group(county) time(year) ///
    wildbootstrap(rseed(123) errorweight(webb))
didregress (outcome x i.b) (treated), group(county) time(year) ///
    aggregate(standard) vce(hc2)
didregress (outcome x i.b) (treated), group(county) time(year) ///
    aggregate(dlang)
