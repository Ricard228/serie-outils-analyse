* Verification de l'execution de tous les blocs de code de l'article
* Lancer depuis le dossier dofiles : do 00_master.do
*
* Toutes les sorties sont ecrites dans le sous-dossier resultats/ :
*   resultats/journaux/  verification_execution.smcl  (journal Stata complet)
*                        verification_execution.log   (meme journal, texte brut)
*                        verification_execution.pdf   (meme journal, imprimable)
*                        codes_retour.csv             (recapitulatif, 0 = sans erreur)
*   resultats/figures/   tous les graphiques en PNG
*   resultats/tableaux/  tableaux exportes (rtf et csv)

version 19
clear all
set more off

* --- Verification du repertoire de travail -----------------------------
* Les fichiers s'appellent entre eux et lisent/ecrivent menages_sim.dta
* par chemin relatif : il faut donc etre dans le dossier des do-files.
capture confirm file "01_base_simulee_de_reference.do"
if _rc {
    display as error "Lancez ce fichier depuis le dossier qui contient les do-files."
    display as error "Repertoire courant : " c(pwd)
    display as error `"Exemple : cd "D:/Bureau/stata imbence/dofiles_stata/dofiles_causalite_stata""'
    exit 601
}

* --- Arborescence des sorties -----------------------------------------
* Creee ici une fois pour toutes ; les fichiers 01 a 24 y ecrivent leurs
* graphiques par chemin relatif. mkdir ne cree pas les parents, d'ou les
* appels successifs. capture rend l'operation idempotente.
capture mkdir "resultats"
capture mkdir "resultats/journaux"
capture mkdir "resultats/figures"
capture mkdir "resultats/tableaux"

* --- Journaux ----------------------------------------------------------
* Deux journaux nommes en parallele : le SMCL conserve la mise en forme
* Stata (et sert a produire le PDF en fin d'execution), le texte reste
* lisible dans n'importe quel editeur.
capture log close _all
log using "resultats/journaux/verification_execution.smcl", smcl replace name(journal_smcl)
log using "resultats/journaux/verification_execution.log", text replace name(journal_txt)

display as text "Execution lancee le " c(current_date) " a " c(current_time)
display as text "Stata " c(stata_version) " - repertoire : " c(pwd)

* --- Modules communautaires requis -------------------------------------
* Modules pris sur SSC
foreach pkg in rdrobust sdid csdid drdid sensemakr psacalc leebounds synth synth_runner {
    capture which `pkg'
    if _rc ssc install `pkg', replace
}

* rddensity et lpdensity : a prendre sur les depots des auteurs, pas sur SSC.
* La version SSC de rddensity 3.0 ne livre ni la bibliotheque Mata
* lrddensity.mlib ni le fichier de repli rddensity_fun.do ; tout appel a
* rddensity echoue alors sur r(601), meme sans l'option plot. Par ailleurs
* rddensity 3.0 appelle lpdensity avec l'option precision(), absente de la
* version SSC de lpdensity, d'ou un r(198). Installer lpdensity en premier.
capture noisily net install lpdensity, ///
    from(https://raw.githubusercontent.com/nppackages/lpdensity/main/stata) replace
capture noisily net install rddensity, ///
    from(https://raw.githubusercontent.com/rdpackages/rddensity/master/stata) replace

* smoking.dta, lu par sysuse au fichier 21, est un fichier annexe du module
* synth : ssc install ne le place pas dans l'ado-path. Il doit se trouver
* dans ce dossier, qui fait partie de l'ado-path (entree "." de adopath).
capture confirm file "smoking.dta"
if _rc {
    display as text "smoking.dta absent : tentative de recuperation..."
    capture noisily net get synth, replace
    capture confirm file "smoking.dta"
    if _rc display as error ///
        "smoking.dta introuvable : le fichier 21 echouera sur sysuse smoking."
}

* --- Controle des prerequis Stata --------------------------------------
* xthdidlogit (fichier 19) et xtswitchdid (fichier 20) sont des ajouts
* StataNow posterieurs a certaines versions 19.5 : sans mise a jour,
* ces deux fichiers s'arreteront sur une erreur r(199).
foreach c in xthdidlogit xtswitchdid {
    capture which `c'
    if _rc {
        display as error "Commande `c' absente : lancez {stata update all} " ///
                         "puis relancez ce master."
    }
}

* Liste des fichiers, SANS guillemets.
* Avec un guillemet autour de chaque nom, `local' retire la paire
* exterieure : le guillemet ouvrant du premier element et le fermant du
* dernier. Les guillemets restants se reapparient alors en decale, et le
* premier element se retrouve avec un guillemet en trop
* (01_base_simulee_de_reference.do" au lieu de 01_base_simulee_de_reference.do).
* La boucle s'arrete des le premier fichier sur "too few quotes", r(132).
* Aucun nom ne contenant d'espace, la liste non guillemetee est correcte.
local fichiers ///
    01_base_simulee_de_reference.do ///
    02_experimentations_randomisees.do ///
    03_identification_et_estimateurs.do ///
    04_traitement_continu_score_de_propension.do ///
    05_analyse_de_sensibilite.do ///
    06_instrument_binaire.do ///
    07_qui_sont_les_conformistes.do ///
    08_covariables_et_late_les_estimateurs_pa.do ///
    09_covariables_et_late_les_estimateurs_pa.do ///
    10_fonction_de_controle.do ///
    11_traitement_multivalue_et_extensions.do ///
    12_identification_partielle_et_bornes.do ///
    13_identification_partielle_et_bornes.do ///
    14_regression_sur_discontinuite.do ///
    15_difference_de_differences.do ///
    16_difference_de_differences.do ///
    17_diagnostic_de_l_estimateur_a_effet_hom.do ///
    18_diagnostic_de_l_estimateur_a_effet_hom.do ///
    19_resultats_binaires_de_comptage_ou_frac.do ///
    20_traitements_reversibles_ou_multivalues.do ///
    21_controle_synthetique.do ///
    22_interferences_et_effets_de_debordement.do ///
    23_apprentissage_automatique_causal_et_ef.do ///
    24_mediation_causale.do

* Recapitulatif des codes retour. Le fichier est ouvert puis referme a
* chaque iteration : plusieurs des fichiers appeles contiennent un
* clear all, qui ferme tous les handles de fichier ouverts.
file open recap using "resultats/journaux/codes_retour.csv", write replace
file write recap "fichier,code_retour" _n
file close recap

foreach f of local fichiers {
    display as text _newline "=== `f' ==="
    capture confirm file "`f'"
    if _rc {
        display as error "FICHIER INTROUVABLE : `f'"
        file open recap using "resultats/journaux/codes_retour.csv", write append
        file write recap "`f',absent" _n
        file close recap
        continue
    }

    * Aucun graphique en memoire avant le fichier : ce qui restera apres
    * aura donc bien ete produit par lui.
    capture graph drop _all

    capture noisily do "`f'"
    local rc = _rc
    display as result "CODE RETOUR `f' : " `rc'

    file open recap using "resultats/journaux/codes_retour.csv", write append
    file write recap "`f',`rc'" _n
    file close recap

    * Filet de securite pour les figures. Les fichiers 01 a 24 exportent
    * eux-memes leurs graphiques ; cette boucle recupere en plus les
    * graphiques NOMMES encore en memoire, que produisent les commandes
    * generant plusieurs figures d'un coup (estat trendplots, sdid, les
    * graphiques de synth_runner...). Le graphique courant anonyme
    * s'appelle toujours "Graph" et a deja ete exporte : on l'ignore ici
    * pour ne pas creer de doublon.
    local num = substr("`f'", 1, 2)
    capture graph dir
    local en_memoire `r(list)'
    foreach g of local en_memoire {
        if "`g'" != "Graph" {
            capture graph export "resultats/figures/`num'_`g'.png", ///
                name(`g') width(2000) replace
        }
    }
    capture graph drop _all
}

* --- Cloture ------------------------------------------------------------
display as text _newline "Sorties ecrites dans : `c(pwd)'/resultats"
log close _all

* Version imprimable du journal. translate peut echouer si aucune
* imprimante PDF n'est disponible : l'echec ne doit pas bloquer.
capture noisily translate "resultats/journaux/verification_execution.smcl" ///
    "resultats/journaux/verification_execution.pdf", replace
