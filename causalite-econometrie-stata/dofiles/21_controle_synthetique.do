* Controle synthetique
* Extrait de l'article : bloc de code n. 21

* Les modules (synth avec ses fichiers annexes, synth_runner, sdid) sont
* installes une seule fois par 00_master.do ; les laisser ici relancerait
* un telechargement a chaque execution du fichier.
* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

sysuse smoking, clear
tsset state year

* Controle synthetique de la Californie (unite 3)
synth cigsale beer(1984(1)1988) lnincome retprice age15to24 ///
      cigsale(1988) cigsale(1980) cigsale(1975), ///
      trunit(3) trperiod(1989) xperiod(1980(1)1988) nested fig
graph export "resultats/figures/21_synth_californie.png", width(2000) replace

* Inference par placebos dans l'espace
synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///
      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///
      trunit(3) trperiod(1989) gen_vars
* Chacune de ces trois commandes trace DEUX graphiques. Un graph export
* sans name() n'enregistre que le dernier dessine : il faut donc nommer
* explicitement celui que l'on veut, sans quoi la moitie des figures est
* perdue et l'autre moitie porte un nom qui ne decrit pas son contenu.
single_treatment_graphs, trlinediff(-1)
graph export "resultats/figures/21_synthrunner_trajectoires.png", ///
    name(raw) width(2000) replace
graph export "resultats/figures/21_synthrunner_effets_placebos.png", ///
    name(effects) width(2000) replace
effect_graphs, trlinediff(-1)
graph export "resultats/figures/21_synthrunner_synthetique.png", ///
    name(tc) width(2000) replace
graph export "resultats/figures/21_synthrunner_effet.png", ///
    name(effect) width(2000) replace
pval_graphs
graph export "resultats/figures/21_synthrunner_pvaleurs.png", ///
    name(pvals) width(2000) replace
graph export "resultats/figures/21_synthrunner_pvaleurs_std.png", ///
    name(pvals_std) width(2000) replace

* Difference de differences synthetique (Arkhangelsky et al., 2021)
sysuse smoking, clear
gen byte traite = (state == 3 & year >= 1989)
sdid cigsale state year traite, vce(placebo) reps(200) seed(123) graph
graph export "resultats/figures/21_sdid.png", width(2000) replace
sdid cigsale state year traite, method(sc)  vce(placebo) reps(200) seed(123)
sdid cigsale state year traite, method(did) vce(placebo) reps(200) seed(123)

* =====================================================================
* Extension : plusieurs unites traitees, avec synth_runner
* =====================================================================
* Jusqu'ici une seule unite est traitee (la Californie), declaree par
* trunit() et trperiod(). synth_runner accepte une seconde syntaxe,
* d(varname), qui autorise PLUSIEURS unites traitees, a des dates
* eventuellement differentes. Les deux syntaxes s'excluent.
*
* La variable passee a d() vaut 1 pour une unite traitee pendant ses
* periodes traitees et 0 partout ailleurs. synth_runner retient comme
* date de traitement la PREMIERE periode ou d vaut 1 et considere
* toutes les suivantes comme traitees : le traitement doit donc etre
* absorbant. Une unite dont d retomberait a 0 resterait comptee comme
* traitee jusqu'a la fin de la periode, sans avertissement.
*
* Chaque unite traitee recoit son propre controle synthetique. Les
* effets sont ensuite recentres sur la date de traitement (lead=1 est
* la premiere periode traitee) puis moyennes. L'inference change de
* nature : la moyenne des effets traites n'est plus comparee aux
* placebos pris un a un, mais a la distribution des MOYENNES de
* placebos formees du meme nombre d'unites (e(n_pl) combinaisons).
*
* AVERTISSEMENT : hors Californie, aucun des Etats utilises ci-dessous
* n'a connu de reforme en 1988 ou 1989. Comme dans la documentation de
* synth_runner, ce sont de FAUX traitements, destines a illustrer la
* mecanique du cas multiple et non a mesurer un effet.

graph drop _all

* --- Programme auxiliaire : figure en toile --------------------------
* single_treatment_graphs trace la figure classique d'Abadie : une ligne
* grise par unite donneuse, la ligne de l'unite traitee par-dessus en
* noir. Il refuse de s'executer des qu'il y a plusieurs unites traitees.
* Ce programme reprend la meme construction pour un nombre quelconque
* d'unites traitees, sur la variable et l'axe demandes.
capture program drop sc_toile
program sc_toile
    syntax varname, unites(varname) temps(varname) traitees(numlist) ///
        nom(string) fichier(string) ///
        [ytitre(string) xtitre(string) xligne(real 0) bornes(numlist min=2 max=2 sort)]

    preserve
    keep `varlist' `unites' `temps'

    * Quelques placebos a tres mauvais ajustement ecrasent parfois
    * l'echelle verticale. bornes() les ramene dans l'intervalle et
    * annonce combien de points sont concernes.
    if "`bornes'" != "" {
        gettoken bmin bmax : bornes
        quietly count if !missing(`varlist') & ///
            (`varlist' < `bmin' | `varlist' > `bmax')
        display as text "`r(N)' point(s) ramene(s) dans [`bmin', `bmax'] " ///
            "pour la lisibilite de la figure `nom'."
        quietly replace `varlist' = `bmin' if `varlist' < `bmin'
        quietly replace `varlist' = `bmax' if `varlist' > `bmax'
    }

    quietly levelsof `unites', local(series)
    local n : list sizeof series
    quietly reshape wide `varlist', i(`temps') j(`unites')

    * twoway plafonne le nombre d'options : on empile les unites par
    * paquets de dix dans un meme (line v1-v10 t, ...), comme le fait
    * single_treatment_graphs. Les unites traitees sont tracees une
    * premiere fois en gris avec les autres, puis recouvertes en noir.
    local trace ""
    local k = 1
    while `k' <= `n' {
        local fin = min(`k'+9, `n')
        local a : word `k'   of `series'
        local b : word `fin' of `series'
        local trace `"`trace' (line `varlist'`a'-`varlist'`b' `temps', lpattern(solid..) lcolor(gs12..) lwidth(vthin..))"'
        local k = `fin' + 1
    }
    foreach u of local traitees {
        local trace `"`trace' (line `varlist'`u' `temps', lpattern(solid) lcolor(black) lwidth(medthick))"'
    }

    twoway `trace', xline(`xligne', lcolor(gs6)) name(`nom', replace) ///
        ytitle("`ytitre'") xtitle("`xtitre'") ylabel(, nogrid) ///
        legend(order(`=`n'+1' "Unites traitees" 1 "Unites donneuses") ///
               rows(1) size(small))
    graph export "`fichier'", name(`nom') width(2000) replace
    restore
end

* --- Cas 1 : plusieurs unites traitees a la meme date ----------------
* Une seule date d'entree en traitement : gen_vars reste autorise, donc
* lead, effect, cigsale_synth, pre_rmspe et post_rmspe sont ecrits dans
* les donnees comme dans le cas a une seule unite.
sysuse smoking, clear
tsset state year
generate byte D = (inlist(state,3,7,9) & year >= 1989)

synth_runner cigsale beer(1984(1)1988) lnincome(1972(1)1988) ///
      retprice age15to24 cigsale(1988) cigsale(1980) cigsale(1975), ///
      d(D) xperiod(1980(1)1988) gen_vars

display as text "Type de traitement : " e(treat_type)
display as text "Moyennes de placebos utilisees : " e(n_pl_used)
display as text "p-valeur jointe (RMSPE post-traitement) : " %5.3f e(pval_joint_post)
display as text "Rang de l'ajustement pre-traitement (proche de 1 = bon) : " ///
    %5.3f e(avg_pre_rmspe_p)

matrix effets = e(b)
local K = colsof(effets)
local total = 0
forvalues k = 1/`K' {
    local total = `total' + effets[1,`k']
}
display as result "Effet moyen sur les `K' periodes post-traitement : " ///
    %7.3f `total'/`K'

* single_treatment_graphs exige une unite traitee unique (il trace les
* trajectoires brutes de chaque placebo) : il s'arreterait ici sur une
* erreur. Restent effect_graphs, qui compare la moyenne des unites
* traitees a la moyenne de leurs controles synthetiques, et pval_graphs.
effect_graphs, trlinediff(-1) tc_gname(tc_md) effect_gname(eff_md) ///
    treated_name("Unites traitees (moyenne)") ///
    sc_name("Controles synthetiques (moyenne)")
graph export "resultats/figures/21_multi_memedate_moyennes.png", ///
    name(tc_md) width(2000) replace
graph export "resultats/figures/21_multi_memedate_effet.png", ///
    name(eff_md) width(2000) replace
pval_graphs, pvals_gname(pv_md) pvals_std_gname(pvstd_md)
graph export "resultats/figures/21_multi_memedate_pvaleurs.png", ///
    name(pv_md) width(2000) replace

* La figure en toile, elle, reste accessible : gen_vars a ecrit dans les
* donnees la trajectoire et l'ecart de CHAQUE unite, traitee comme
* donneuse. Il suffit de tracer les trois unites traitees par-dessus les
* trente-six placebos.
sc_toile cigsale, unites(state) temps(year) traitees(3 7 9) ///
    nom(toile_brut_md) ///
    fichier("resultats/figures/21_multi_memedate_trajectoires.png") ///
    ytitre("Ventes de cigarettes par habitant (paquets)") ///
    xtitre("Annee") xligne(1988)
sc_toile effect, unites(state) temps(year) traitees(3 7 9) ///
    nom(toile_effet_md) ///
    fichier("resultats/figures/21_multi_memedate_effets_placebos.png") ///
    ytitre("Ecart au controle synthetique (paquets)") ///
    xtitre("Annee") xligne(1988) bornes(-40 40)
graph drop _all

* --- Cas 2 : dates de traitement echelonnees -------------------------
* Des que les unites entrent en traitement a des dates differentes,
* gen_vars est refuse ("Can only keep if one period in which units
* receive treatment") : il n'y a plus de correspondance une a une entre
* annee calendaire et lead, donc rien a fusionner avec les donnees.
* Les predicteurs definis par rapport a la date de traitement doivent
* alors etre produits par des programmes rclass que synth_runner appelle
* en leur passant l'annee de traitement de chaque unite.
sysuse smoking, clear
tsset state year
generate byte D = (state == 3 & year >= 1989) | (state == 7 & year >= 1988)

* Predicteurs glissants : les quatre annees precedant le traitement.
capture program drop sc_predicteurs
program sc_predicteurs, rclass
    args annee
    return local predictors ///
        "beer(`=`annee'-4'(1)`=`annee'-1') lnincome(`=`annee'-4'(1)`=`annee'-1')"
end

* Unites a ecarter du pool de donneurs, unite traitee par unite traitee.
* Ici les Etats limitrophes presents dans le panel, pour limiter le
* risque d'interference (achats transfrontaliers de cigarettes) :
* le Nevada pour la Californie ; l'Alabama, la Caroline du Nord, la
* Caroline du Sud et le Tennessee pour la Georgie.
capture program drop sc_voisins
program sc_voisins
    args unite
    if `unite' == 3 quietly drop if state == 21
    if `unite' == 7 quietly drop if inlist(state,1,24,30,32)
end

* Fenetre de moyennage des predicteurs (xperiod) et fenetre d'evaluation
* de l'ajustement (mspeperiod), elles aussi relatives a la date de
* traitement : les douze annees qui la precedent.
capture program drop sc_xperiod
program sc_xperiod, rclass
    args annee
    return local xperiod "`=`annee'-12'(1)`=`annee'-1'"
end
capture program drop sc_mspeperiod
program sc_mspeperiod, rclass
    args annee
    return local mspeperiod "`=`annee'-12'(1)`=`annee'-1'"
end

* trends : l'ajustement porte sur la trajectoire normalisee (chaque
* unite vaut 1 la derniere annee pre-traitement), ce qui rend des
* unites de niveaux tres differents comparables.
* training_propr : les 13 premieres des 18 annees pre-traitement servent
* a fabriquer automatiquement les predicteurs de resultat, les 5
* dernieres a valider l'ajustement hors periode d'estimation.
synth_runner cigsale retprice age15to24, d(D) ///
      pred_prog(sc_predicteurs) trends training_propr(`=13/18') ///
      drop_units_prog(sc_voisins) ///
      xperiod_prog(sc_xperiod) mspeperiod_prog(sc_mspeperiod)

* Conserve pour le controle de coherence de la figure en toile, plus bas.
matrix b_groupe = e(b)

display as text "Type de traitement : " e(treat_type)
display as text "p-valeur jointe (RMSPE post-traitement) : " %5.3f e(pval_joint_post)
display as text "Rang de l'ajustement pre-traitement : " %5.3f e(avg_pre_rmspe_p)
display as text "Rang de l'ajustement sur validation : " %5.3f e(avg_val_rmspe_p)

* Lecture des diagnostics. Les deux rangs ci-dessus valent environ 0,60
* et 0,67 : l'ajustement pre-traitement des unites traitees n'est que
* moyen, a peine meilleur que celui d'un placebo tire au hasard. C'est
* le prix de drop_units_prog : en ecartant quatre donneurs pour la
* Georgie, on reduit le pool et on degrade l'ajustement. Sans ces
* exclusions, les memes rangs depassent 0,99.
* Une p-valeur, meme petite, ne doit pas etre interpretee quand le
* controle synthetique reproduit mal la trajectoire pre-traitement :
* l'ecart post-traitement peut n'etre que la prolongation de l'ecart
* pre-traitement. L'arbitrage est donc explicite : moins de risque
* d'interference contre un pool de donneurs plus pauvre.

* Avec trends, les series tracees sont des indices valant 1 la derniere
* annee pre-traitement, et non des paquets par habitant.
* trlinediff() place le trait vertical par rapport a la premiere periode
* traitee. Ici l'axe horizontal n'est plus le calendrier mais le lead,
* commun aux deux Etats : la valeur -1 pose le trait au lead 0, soit la
* derniere periode avant traitement, comme dans les cas precedents.
effect_graphs, trlinediff(-1) tc_gname(tc_ech) effect_gname(eff_ech) ///
    treated_name("Unites traitees (moyenne)") ///
    sc_name("Controles synthetiques (moyenne)") ///
    tc_ytitle("Ventes, indice 1 la derniere annee pre-traitement") ///
    effect_ytitle("Ecart en points d'indice")
graph export "resultats/figures/21_multi_echelonne_moyennes.png", ///
    name(tc_ech) width(2000) replace
graph export "resultats/figures/21_multi_echelonne_effet.png", ///
    name(eff_ech) width(2000) replace
pval_graphs, pvals_gname(pv_ech) pvals_std_gname(pvstd_ech)
graph export "resultats/figures/21_multi_echelonne_pvaleurs.png", ///
    name(pv_ech) width(2000) replace
graph drop _all

* --- Figure en toile du cas echelonne --------------------------------
* Ici rien n'est disponible dans les donnees : gen_vars etant refuse, les
* trajectoires individuelles ne sont stockees nulle part, et e() ne
* contient que des moyennes. On refait donc une estimation PAR
* EVENEMENT, avec exactement les memes options et trunit()/trperiod() au
* lieu de d(), ce qui redonne le droit a gen_vars ; on empile ensuite les
* ecarts, recentres sur le lead.
*
* Point delicat : ne PAS restreindre la fenetre temporelle de chaque
* estimation. synth_runner n'ampute pas l'historique d'estimation quand
* les dates different, il n'aligne que la plage de leads rapportee. Une
* troncature a 18 periodes avant le traitement, qui semble pourtant
* imiter l'estimation groupee, suffit a faire diverger les resultats
* (ecart constate : jusqu'a 0,010 point d'indice). Sans troncature, la
* reconstruction reproduit e(b) au millionieme pres : le controle
* ci-dessous le verifie a chaque execution.
*
* Autre point : les unites traitees ne peuvent pas se servir mutuellement
* de donneuses. L'estimation groupee les exclut du pool automatiquement ;
* par evenement, il faut les retirer a la main.

tempfile pile
local premier = 1
local reste "3 1989 7 1988"
while "`reste'" != "" {
    gettoken u reste : reste
    gettoken t reste : reste
    sysuse smoking, clear
    quietly drop if inlist(state,3,7) & state != `u'
    tsset state year
    quietly synth_runner cigsale retprice age15to24, ///
        trunit(`u') trperiod(`t') ///
        pred_prog(sc_predicteurs) trends training_propr(`=13/18') ///
        drop_units_prog(sc_voisins) ///
        xperiod_prog(sc_xperiod) mspeperiod_prog(sc_mspeperiod) gen_vars
    keep state year lead cigsale_scaled effect_scaled
    generate int  evenement = `u'
    generate byte traitee   = (state == `u')
    if `premier' {
        quietly save `pile', replace
        local premier = 0
    }
    else {
        quietly append using `pile'
        quietly save `pile', replace
    }
}

use `pile', clear
* Plage d'affichage commune, celle que rapporte l'estimation groupee :
* 18 periodes avant le traitement (leads -17 a 0) et 12 apres.
keep if inrange(lead, -17, 12)
* Une unite donneuse apparait dans les deux evenements : chaque courbe
* est donc un couple (evenement, unite), pas une unite.
egen int serie = group(evenement state)
quietly levelsof serie if traitee, local(series_traitees)

* Controle de coherence : la moyenne des ecarts traites, recentree sur le
* lead, doit redonner e(b) de l'estimation groupee.
preserve
keep if traitee & lead >= 1
collapse (mean) moyen = effect_scaled, by(lead)
local ecartmax = 0
forvalues k = 1/`=colsof(b_groupe)' {
    quietly summarize moyen if lead == `k', meanonly
    local d = abs(r(mean) - b_groupe[1,`k'])
    if `d' > `ecartmax' local ecartmax = `d'
}
display as result ///
    "Ecart maximal entre la reconstruction par evenement et e(b) groupe : " ///
    %9.7f `ecartmax'
restore

sc_toile cigsale_scaled, unites(serie) temps(lead) ///
    traitees(`series_traitees') nom(toile_brut_ech) ///
    fichier("resultats/figures/21_multi_echelonne_trajectoires.png") ///
    ytitre("Ventes, indice 1 la derniere periode pre-traitement") ///
    xtitre("Periodes par rapport au traitement (lead)") xligne(0)
sc_toile effect_scaled, unites(serie) temps(lead) ///
    traitees(`series_traitees') nom(toile_effet_ech) ///
    fichier("resultats/figures/21_multi_echelonne_effets_placebos.png") ///
    ytitre("Ecart au controle synthetique (points d'indice)") ///
    xtitre("Periodes par rapport au traitement (lead)") xligne(0)
graph drop _all
