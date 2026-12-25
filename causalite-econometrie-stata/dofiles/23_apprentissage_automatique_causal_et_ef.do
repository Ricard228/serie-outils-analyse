* Apprentissage automatique causal et effets heterogenes
* Extrait de l'article : bloc de code n. 23

* Dossier de sortie des figures (cree par 00_master.do ; recree ici pour
* que le fichier reste executable seul). mkdir ne cree pas les parents.
capture mkdir "resultats"
capture mkdir "resultats/figures"

use menages_sim, clear
local W c.(educ lsup dist age)##c.(educ lsup dist age) i.femme

* Controles en grande dimension : double selection et decoupage croise
dsregress  rdt credit, controls(`W')
xporegress rdt credit, controls(`W') xfolds(5) rseed(123)
poivregress rdt (adopt = bon), controls(`W')

* Effets conditionnels moyens (Stata 19)
egen byte educ_g = cut(educ), at(0 3 5 30) icodes
cate aipw (rdt educ lsup dist i.femme) (credit), group(educ_g) rseed(123)
estat heterogeneity
estat gatetest
* Projection lineaire des effets
estat projection educ lsup dist
categraph histogram
graph export "resultats/figures/23_iate_histogramme.png", width(2000) replace
categraph gateplot
graph export "resultats/figures/23_gate.png", width(2000) replace
categraph iateplot educ
graph export "resultats/figures/23_iate_educ.png", width(2000) replace

* Groupes formes par les quantiles des effets individualises (GATES)
* group(#) et group(varname) s'excluent : les groupes pilotes par les donnees
* exigent une estimation avec group(#), que reestimate ne peut pas deduire
* d'une estimation precedente faite avec group(varname).
cate aipw (rdt educ lsup dist i.femme) (credit), group(4) rseed(123)
estat gatetest 1 4
estat classification educ

* Evaluation d'une regle d'attribution : cibler les plus eduques
gen byte cible = educ >= 5
estat policyeval cible
