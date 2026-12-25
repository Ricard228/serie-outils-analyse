* Resultats binaires, de comptage ou fractionnaires
* Extrait de l'article : bloc de code n. 19

clear all
set seed 303
set obs 6000
gen id = _n
gen cohorte = cond(id <= 2400, 0, cond(id <= 4200, 4, 6))
gen a = cond(cohorte == 0, -1.5, cond(cohorte == 4, 0.5, 1.0))
expand 8
bysort id: gen t = _n
gen byte traite = cohorte > 0 & t >= cohorte
gen byte adopte = runiform() < invlogit(a + 0.3*t + traite*(1 + 0.2*(t - cohorte)))
xtset id t

* Modele lineaire : tendances paralleles sur les probabilites
xthdidregress twfe (adopte) (traite), group(id)
estat aggregation, dynamic

* Modele logistique : tendances paralleles sur l'indice
xthdidlogit (adopte) (traite), group(id)
estat ptrends
estat aggregation, dynamic

* Exemple du manuel, avec covariables et effets par cohorte et periode
webuse hstress, clear
xtset id year
xthdidlogit (hstress exercise i.gactivity) (nosmapps), group(id) ///
    over(timecohort)
estat aggregation, cohort
