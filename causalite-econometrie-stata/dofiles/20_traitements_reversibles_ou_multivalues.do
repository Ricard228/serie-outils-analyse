* Traitements reversibles ou multivalues
* Extrait de l'article : bloc de code n. 20

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

clear all
set seed 404
set obs 600
gen id = _n
gen double r1 = runiform()
gen F = cond(r1 < 0.30, 0, cond(r1 < 0.50, 3, cond(r1 < 0.70, 4, cond(r1 < 0.85, 5, 6))))
gen duree = cond(runiform() < 0.5, 2, 99)
gen ai = rnormal(0, 20)
expand 8
bysort id: gen t = _n
gen byte subv = F > 0 & t >= F & t < F + duree
xtset id t
gen byte subv_prec = cond(missing(L.subv), 0, L.subv)
gen y = ai + 5*t + 30*subv + 15*subv_prec + rnormal(0, 10)

* Regression statique a doubles effets fixes, pour comparaison
xtreg y i.subv i.t, fe vce(cluster id)

* Effets d'etude d'evenement par rapport au maintien du traitement initial
xtswitchdid (y) (subv), group(id) neffects(4)
estat eventplot
graph export "resultats/figures/20_evenement_simulation.png", width(2000) replace
estat ptrends
estat total
estat paths
graph export "resultats/figures/20_trajectoires.png", width(2000) replace

* Exemple du manuel
webuse hockey, clear
xtset team year
xtswitchdid (injdays lwinpct schedule) (safety), group(team)
estat eventplot
graph export "resultats/figures/20_evenement_hockey.png", width(2000) replace
