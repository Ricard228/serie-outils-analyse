# -*- coding: utf-8 -*-
import sys, time
sys.path.insert(0, '/home/claude/video/chrono'); sys.path.insert(0, '/home/claude/article/scripts')
import chrono_a as A, chrono_b as Bm, chrono_c as C, chrono_d as Dm, chrono_e as E
from wb import build
SRC = {}; [SRC.update(m.EPS) for m in (A, Bm, C, Dm, E)]
# (numero, cle d'origine, titre affiche ou None, nom de fichier)
ORDER = [
 (0, 'H', None, 'histoire_et_plan_de_la_serie'),
 (1, 1, None, 'experimentation_randomisee'),
 (2, 5, None, 'variables_instrumentales'),
 (3, 15, None, 'effets_fixes_panel'),
 (4, 8, None, 'regression_discontinuite'),
 (5, 16, None, 'selection_heckman_traitement_endogene'),
 (6, 'P', None, 'appariement_score_propension_psm'),
 (7, 9, None, 'difference_de_differences'),
 (8, 'W', None, 'ponderation_ipw_ipwra'),
 (9, 2, "Sélection sur observables et double robustesse", 'selection_observables_double_robustesse'),
 (10, 6, None, 'conformistes_kappa_fonction_controle'),
 (11, 7, None, 'identification_partielle_bornes'),
 (12, 'ESR', None, 'regression_changement_regime_endogene_esr'),
 (13, 18, None, 'effets_marginaux_traitement'),
 (14, 11, None, 'controle_synthetique'),
 (15, 4, None, 'traitement_continu_dose_reponse'),
 (16, 19, None, 'discontinuite_dans_la_pente'),
 (17, 20, None, 'changements_dans_les_changements'),
 (18, 12, None, 'interferences_debordement'),
 (19, 14, None, 'mediation_causale'),
 (20, 21, None, 'double_apprentissage_automatique'),
 (21, 13, None, 'effets_heterogenes_ciblage'),
 (22, 22, None, 'forets_causales'),
 (23, 3, None, 'analyse_de_sensibilite'),
 (24, 10, None, 'did_diagnostics_extensions'),
 (25, 23, None, 'did_callaway_santanna'),
 (26, 24, None, 'did_sun_abraham'),
 (27, 25, None, 'did_chaisemartin_dhaultfoeuille'),
 (28, 26, None, 'did_imputation_borusyak_jaravel_spiess'),
 (29, 27, None, 'did_synthetique'),
 (30, 28, None, 'controle_synthetique_augmente'),
 (31, 29, None, 'completion_de_matrices'),
 (32, 30, None, 'sensibilite_tendances_paralleles'),
]
if __name__ == '__main__':
    mode = sys.argv[1]; which = [int(x) for x in sys.argv[2:]] or [o[0] for o in ORDER]
    for n, key, titre, slug in ORDER:
        if n not in which: continue
        t0, sc = time.time(), SRC[key][2]; titre = titre or SRC[key][0]
        print('#', n, titre, sum(len(b.narr.split()) for s in sc for b in s.beats), 'mots', flush=True)
        head = ("Ouverture · " if n == 0 else f"Épisode {n} · ") + titre
        build(head, sc, f'chrono_{n:02d}', preview_only=(mode == 'prev'), final_name=f'{n:02d}_{slug}')
        print('  ->', round(time.time() - t0), 's', flush=True)
