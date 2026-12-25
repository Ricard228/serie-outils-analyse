* Difference de differences
* Extrait de l'article : bloc de code n. 15

* --- Date de traitement commune
* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

webuse hospdd, clear
didregress (satis) (procedure), group(hospital) time(month)
estat trendplots
graph export "resultats/figures/15_tendances_hospdd.png", width(2000) replace
estat ptrends
estat granger
estat grangerplot
graph export "resultats/figures/15_granger_hospdd.png", width(2000) replace

* --- Adoption echelonnee, donnees de panel
webuse akc, clear
xtset breed year
xthdidregress ra (registered best) (movie), group(breed)
estat atetplot
graph export "resultats/figures/15_atet_akc.png", width(2000) replace
estat ptrends
estat aggregation, overall
estat aggregation, cohort
estat aggregation, time
* Etude d'evenement
estat aggregation, dynamic graph
graph export "resultats/figures/15_evenement_akc.png", width(2000) replace
* Intervalles de confiance simultanes
estat sci

* Estimateur doublement robuste, temoins pas encore traites
xthdidregress aipw (registered best) (movie best), group(breed) ///
    controlgroup(notyet)

* Doubles effets fixes etendus (Wooldridge, 2021) et effets moderateurs
xthdidregress twfe (registered best) (movie), group(breed)
estat moderation

* --- Adoption echelonnee, coupes transversales repetees
webuse hhabits, clear
hdidregress aipw (bmi medu i.girl i.sports) (hhabit parksd), ///
    group(schools) time(year)
estat aggregation, dynamic graph
graph export "resultats/figures/15_evenement_hhabits.png", width(2000) replace

* --- Controle croise avec le module csdid (SSC)
webuse akc, clear
bysort breed: egen g = min(cond(movie == 1, year, .))
* Cohorte 0 : unites jamais traitees
replace g = 0 if missing(g)
csdid registered best, ivar(breed) time(year) gvar(g) method(dripw)
estat event
csdid_plot
graph export "resultats/figures/15_evenement_csdid.png", width(2000) replace
