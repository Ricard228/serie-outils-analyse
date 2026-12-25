* Difference de differences
* Extrait de l'article : bloc de code n. 16

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

clear all
set seed 77
set obs 300
gen id = _n
gen cohorte = cond(id <= 120, 0, cond(id <= 180, 2019, cond(id <= 240, 2020, 2022)))
gen alpha = rnormal(0, 60) + 40*(cohorte > 0)
expand 10
bysort id: gen annee = 2014 + _n
gen byte traite = cohorte > 0 & annee >= cohorte
gen y = 1000 + alpha + 10*(annee - 2015) + rnormal(0, 35) ///
        + traite*(40 + 15*(annee - cohorte))
xtset id annee
save panel_sim, replace

* Date commune : cohorte de 2019 contre unites jamais traitees
didregress (y) (traite) if inlist(cohorte, 0, 2019), group(id) time(annee)
estat ptrends
estat trendplots
graph export "resultats/figures/16_tendances.png", width(2000) replace

* Adoption echelonnee : effets par cohorte et par periode
xthdidregress ra (y) (traite), group(id)
estat aggregation, dynamic graph
graph export "resultats/figures/16_evenement.png", width(2000) replace
estat aggregation, overall
