* Base simulee de reference
* Extrait de l'article : bloc de code n. 1

clear all
set seed 20261112
set obs 200
gen village = _n
gen v_eff   = rnormal(0, 80)
expand 20
gen id = _n

* Covariables predeterminees
gen age    = 25 + floor(35*runiform())
gen educ   = rpoisson(4)
* Superficie en hectares
gen superf = exp(rnormal(0.5, 0.5))
gen lsup   = ln(superf)
gen femme  = runiform() < 0.25
* Distance au marche en km
gen dist   = 20*runiform()
* Aptitude inobservee
gen u      = rnormal()

* Instrument randomise et adoption potentielle (monotonie par construction)
gen bon    = runiform() < 0.5
gen idx    = 0.2 + 0.08*educ + 0.25*lsup - 0.03*dist + 1.0*u + rlogistic()
gen adopt0 = idx > 0
gen adopt1 = idx + 1.4 > 0
gen adopt  = cond(bon, adopt1, adopt0)
gen byte type = 1*(adopt0==1) + 2*(adopt1==1 & adopt0==0) + 3*(adopt1==0)
label define type 1 "Toujours preneur" 2 "Conformiste" 3 "Jamais preneur"
label values type type

* Traitement sous selection sur observables et dose continue
gen credit  = (-0.5 + 0.10*educ + 0.40*lsup - 0.04*dist + rlogistic()) > 0
* Dose d'engrais en kg/ha
gen engrais = exp(3 + 0.05*educ + 0.30*lsup + rnormal(0, 0.5))

* Effets heterogenes et resultat observe
* Gain heterogene de l'adoption
gen tau   = 300 + 40*educ + 200*u
* Gain heterogene du credit
gen tau_c = 120 + 20*educ
gen rdt0  = 1200 + 15*educ + 120*lsup - 8*dist - 60*femme + 250*u ///
            + v_eff + 2.5*engrais + rnormal(0, 300)
gen rdt   = rdt0 + tau*adopt + tau_c*credit

* Valeurs vraies, pour reference
* ATE de l'adoption
summarize tau
* ATT de l'adoption
summarize tau if adopt == 1
* LATE vrai (conformistes)
summarize tau if type == 2
* ATE du credit
summarize tau_c
tabulate type
compress
save menages_sim, replace
