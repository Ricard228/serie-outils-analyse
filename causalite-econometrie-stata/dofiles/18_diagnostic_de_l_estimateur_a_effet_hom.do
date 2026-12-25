* Diagnostic de l'estimateur a effet homogene et petits nombres de grappes
* Extrait de l'article : bloc de code n. 18

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

use panel_sim, clear
xtset id
xtdidregress (y) (traite), group(id) time(annee)
estat bdecomp, graph
graph export "resultats/figures/18_decomposition_bacon.png", width(2000) replace
