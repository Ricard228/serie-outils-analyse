*==============================================================================*
* [Série-Outils d'analyse N°15]                                                 *
* Analyse intégrée des risques et modélisation décisionnelle sous incertitude  *
* Cas pratique : exploitation maïs-soja de 10 ha, région des Plateaux (Togo)    *
* Auteur : Kossi Nevame AGBENU (agbeknekoss@gmail.com)                          *
* Hypothèses et données simulées à des fins pédagogiques, à actualiser.         *
* Les résultats présentés dans la série proviennent d'une implémentation        *
* Python équivalente (mêmes lois, mêmes paramètres, 10 000 tirages) : les       *
* valeurs Stata diffèrent légèrement selon le générateur aléatoire.             *
*==============================================================================*
version 17
clear all
set more off
set seed 2026

*------------------------------------------------------------------------------*
* 0. Paramètres communs et scénarios                                            *
*------------------------------------------------------------------------------*
global N   = 10000          // nombre de simulations
global T   = 10             // horizon (années)
global I0  = 5000000        // investissement initial (FCFA)
global am  = 6              // hectares de maïs
global as  = 4              // hectares de soja
global sg  = 0.198          // écart-type du log du prix de l'engrais (CV 20 %)

* Scénario A : situation actuelle (données de l'énoncé)
* Scénario B : gestion intégrée des risques (engrais ciblé, semences de soja,
*              mécanisation, warrantage, sacs hermétiques)
capture program drop scen
program define scen
    args s
    if "`s'" == "A" {
        global prem 0       // prime de prix du maïs (warrantage)
        global fsoja 1      // part de la dose d'engrais appliquée au soja
        global seedm 120000
        global seeds 120000
        global lab 220000   // main-d'œuvre (FCFA/ha)
        global other 0      // entretien et carburant (FCFA/an)
        global renew 0      // renouvellement du motoculteur (année 5)
        global rv 0         // valeur résiduelle (année 10)
        global ba 2
        global bb 18        // pertes post-récolte ~ Bêta(2 ; 18), moyenne 10 %
        global amort 500000
    }
    if "`s'" == "B" {
        global prem 0.14
        global fsoja = 50000/325000
        global seedm 120000
        global seeds 60000
        global lab 150000
        global other 350000
        global renew 2500000
        global rv 1250000
        global ba 2
        global bb 38        // pertes ~ Bêta(2 ; 38), moyenne 5 %
        global amort 625000
    }
end

*------------------------------------------------------------------------------*
* 1. Tirages aléatoires : copule gaussienne et lois marginales                  *
*------------------------------------------------------------------------------*
capture program drop tirages
program define tirages
    clear
    set obs `=$N*$T'
    gen long sim = ceil(_n/$T)
    bysort sim: gen byte t = _n
    * Corrélations rendement-prix : -0,3 (maïs) et -0,2 (soja)
    matrix C = (1,-0.3,0,0,0 \ -0.3,1,0,0,0 \ 0,0,1,-0.2,0 \ 0,0,-0.2,1,0 \ 0,0,0,0,1)
    drawnorm z1 z2 z3 z4 z5, corr(C)
    gen double u1 = normal(z1)
    gen double u3 = normal(z3)
    * Rendement du maïs : triangulaire (1,8 ; 2,7 ; 4,5), F(c) = 1/3
    gen double ym = cond(u1 < (2.7-1.8)/(4.5-1.8),            ///
                    1.8 + sqrt(u1*(4.5-1.8)*(2.7-1.8)),        ///
                    4.5 - sqrt((1-u1)*(4.5-1.8)*(4.5-2.7)))
    * Rendement du soja : triangulaire (1,0 ; 1,3 ; 2,2), F(c) = 0,25
    gen double ys = cond(u3 < (1.3-1.0)/(2.2-1.0),            ///
                    1.0 + sqrt(u3*(2.2-1.0)*(1.3-1.0)),        ///
                    2.2 - sqrt((1-u3)*(2.2-1.0)*(2.2-1.3)))
    gen double pm = 220000 + 30000*z2                    // N(220 000 ; 30 000)
    gen double ps = 350000 + 40000*z4                    // N(350 000 ; 40 000)
    gen double fe = exp(ln(325000) - $sg^2/2 + $sg*z5)  // log-normale, moyenne 325 000
    gen double sm = runiform(0.9, 1.1)                   // multiplicateur du coût des semences
    gen double loss = rbeta($ba, $bb)                    // pertes post-récolte du maïs
    bysort sim (t): gen double r = runiform(0.10, 0.14) if t == 1
    bysort sim (t): replace r = r[1]                     // taux d'actualisation par simulation
end

*------------------------------------------------------------------------------*
* 2. Flux de trésorerie, VAN, ROI, BCR et bénéfice net                          *
*------------------------------------------------------------------------------*
capture program drop flux
program define flux
    gen double rev  = $am*ym*pm*(1+$prem)*(1-loss) + $as*ys*ps
    gen double cost = $am*fe + $as*fe*$fsoja + ($am*$seedm + $as*$seeds)*sm ///
                      + ($am+$as)*$lab + $other
    gen double cf   = rev - cost                         // flux d'exploitation
    gen double fl   = cf - cond(t == 5, $renew, 0) + cond(t == $T, $rv, 0)
    gen double disc = (1+r)^(-t)
    gen double pvr  = rev*disc
    gen double pvc  = cost*disc + cond(t == 5, $renew, 0)*disc - cond(t == $T, $rv, 0)*disc
    gen double dfl  = fl*disc
    * moyennes sur 10 ans des variables aléatoires (sensibilité globale)
    collapse (sum) pv=dfl pvr pvc (mean) cfm=cf ymb=ym pmb=pm ysb=ys psb=ps feb=fe ///
             smb=sm lossb=loss r (min) cfmin=cf, by(sim)
    gen double van = pv - $I0
    gen double roi = cfm/$I0
    gen double bcr = pvr/(pvc + $I0)
    gen double bn  = cfm - $amort
end

*------------------------------------------------------------------------------*
* 3. TRI par bissection vectorisée (Mata)                                       *
*------------------------------------------------------------------------------*
mata:
real colvector tri_vec(real matrix F)
{
    real scalar n, k, i
    real colvector lo, hi, m, flo, fm, ok, left
    real rowvector tt
    n  = rows(F); tt = (0..cols(F)-1)
    lo = J(n,1,-0.9); hi = J(n,1,2)
    flo = rowsum(F :* ((1:+lo) :^ (-tt)))
    ok  = (flo :* rowsum(F :* ((1:+hi) :^ (-tt)))) :< 0
    for (k=1; k<=80; k++) {
        m    = (lo + hi)/2
        fm   = rowsum(F :* ((1:+m) :^ (-tt)))
        left = (flo :* fm) :<= 0
        hi   = left :* m  + (1:-left) :* hi
        lo   = left :* lo + (1:-left) :* m
        flo  = left :* flo + (1:-left) :* fm
    }
    m = (lo + hi)/2
    for (i=1; i<=n; i++) if (!ok[i]) m[i] = .   // TRI non défini
    return(m)
}
end

*------------------------------------------------------------------------------*
* 4. Boucle sur les deux scénarios                                              *
*------------------------------------------------------------------------------*
tempfile resA resB
foreach s in A B {
    scen `s'
    set seed 2026          // memes tirages pour les deux scenarios
    tirages
    preserve
        * flux annuels pour le TRI : une ligne par simulation, colonnes t = 0..10
        gen double rev  = $am*ym*pm*(1+$prem)*(1-loss) + $as*ys*ps
        gen double cost = $am*fe + $as*fe*$fsoja + ($am*$seedm + $as*$seeds)*sm ///
                          + ($am+$as)*$lab + $other
        gen double fl = rev - cost - cond(t == 5, $renew, 0) + cond(t == $T, $rv, 0)
        keep sim t fl
        reshape wide fl, i(sim) j(t)
        gen double fl0 = -$I0
        order sim fl0 fl1-fl10
        unab flv : fl0-fl10
        mata: st_store(., st_addvar("double", "tri"), tri_vec(st_data(., "`flv'")))
        keep sim tri
        tempfile tri`s'
        save `tri`s''
    restore
    flux
    merge 1:1 sim using `tri`s'', nogenerate
    gen str1 scen = "`s'"
    save `res`s''
}
use `resA', clear
append using `resB'

*------------------------------------------------------------------------------*
* 5. Indicateurs de rentabilité et de risque                                    *
*------------------------------------------------------------------------------*
gen byte pos = van > 0
foreach s in A B {
    display _n "===== Scénario `s' ====="
    quietly summarize van if scen == "`s'", detail
    display "VAN moyenne : " %12.0fc r(mean) "   écart-type : " %12.0fc r(sd)
    display "P5 (VaR 5 %) : " %12.0fc r(p5) "   P1 (PMP) : " %12.0fc r(p1)
    local p5 = r(p5)
    quietly summarize van if scen == "`s'" & van <= `p5'
    display "CVaR 5 % : " %12.0fc r(mean)
    quietly summarize pos if scen == "`s'"
    display "P(VAN > 0) = " %5.3f r(mean) "   P(perte) = " %5.3f 1-r(mean)
    quietly count if scen == "`s'" & missing(tri)
    display "TRI non défini : " %5.3f r(N)/$N
    tabstat tri roi bcr bn if scen == "`s'", statistics(mean p50) format(%12.3f)
}

*------------------------------------------------------------------------------*
* 6. Sensibilité globale (coefficients de régression standardisés)              *
*------------------------------------------------------------------------------*
regress van ymb pmb ysb psb feb smb lossb r if scen == "B", beta
* part de variance d'un groupe corrélé (ex. maïs) : variance du terme b_ym*ymb + b_pm*pmb
* rapportée à la variance de la VAN
gen double term_m = _b[ymb]*ymb + _b[pmb]*pmb if scen == "B"
quietly summarize term_m
local vm = r(Var)
quietly summarize van if scen == "B"
display "Part de variance du maïs : " %5.3f `vm'/r(Var)

*------------------------------------------------------------------------------*
* 7. Graphiques                                                                 *
*------------------------------------------------------------------------------*
gen double vanM = van/1e6
twoway (histogram vanM if scen == "A", width(0.5) percent color(red%50))      ///
       (histogram vanM if scen == "B", width(0.5) percent color(green%50)),   ///
       xline(0, lpattern(dash)) legend(order(1 "Situation actuelle" 2 "Gestion des risques")) ///
       xtitle("VAN (M FCFA)") ytitle("Fréquence (%)") name(g_van, replace)

* courbes cumulatives de risque
bysort scen (vanM): gen double Fcum = _n/_N
twoway (line Fcum vanM if scen == "A", lcolor(red))                            ///
       (line Fcum vanM if scen == "B", lcolor(green)),                         ///
       xline(0, lpattern(dash)) ytitle("P(VAN {&le} v)") xtitle("VAN (M FCFA)") ///
       legend(order(1 "Situation actuelle" 2 "Gestion des risques")) name(g_cdf, replace)

* distribution du TRI (scénario B)
gen double triP = 100*tri
histogram triP if scen == "B", width(1.5) percent xline(12, lpattern(dash))   ///
       xtitle("TRI (%)") name(g_tri, replace)

*------------------------------------------------------------------------------*
* 8. Tornade déterministe (scénario B, variables à ±20 %)                       *
*------------------------------------------------------------------------------*
capture program drop vandet
program define vandet, rclass
    syntax [, ym(real 3) pm(real 220000) ys(real 1.5) ps(real 350000) fe(real 325000) ///
              lab(real 150000) seed(real 1) i0(real 5000000) r(real 0.12)]
    local rev  = 6*`ym'*`pm'*1.14*0.95 + 4*`ys'*`ps'
    local cost = 6*`fe' + 4*`fe'*(50000/325000) + (6*120000 + 4*60000)*`seed' + 10*`lab' + 350000
    local cf   = `rev' - `cost'
    local v    = -`i0'
    forvalues t = 1/10 {
        local v = `v' + `cf'/(1+`r')^`t'
    }
    local v = `v' - 2500000/(1+`r')^5 + 1250000/(1+`r')^10
    return scalar van = `v'
end
vandet
display "VAN déterministe (scénario B) : " %12.0fc r(van)
foreach k in 0.8 1.2 {
    vandet, ym(`=3*`k'')
    display "Rendement maïs x `k' : " %12.0fc r(van)
    vandet, fe(`=325000*`k'')
    display "Coût engrais x `k' : " %12.0fc r(van)
}
*============================== fin du do-file ================================*
