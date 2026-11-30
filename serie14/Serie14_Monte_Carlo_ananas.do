* =====================================================================
* Serie-Outils d'analyse N14 : analyse de sensibilite et simulation de
* Monte Carlo dans l'etude de faisabilite (unite de jus d'ananas, Togo)
* Auteur : Kossi Nevame AGBENU (agbeknekoss@gmail.com)
* Donnees et hypotheses simulees a des fins pedagogiques
* Executer les trois parties dans l'ordre (les fonctions Mata d'abord)
* =====================================================================


* ---- Partie 1 : modele de flux, VAN et TRI (Mata)
clear all
mata:
// phi_t(d) : montee en charge decalee du delai d
real rowvector montee(real scalar d, real scalar T)
{
    real rowvector out, pts
    real scalar t, k, j, m, f
    out = J(1, T, 0)
    for (t=1; t<=T; t++) {
        pts = (t-1, t)
        for (k=0; k<=2; k++) {
            if (d+k > t-1 & d+k < t) pts = (pts, d+k)
        }
        pts = sort(pts', 1)'
        for (j=1; j<cols(pts); j++) {
            m = (pts[j] + pts[j+1])/2 - d   // age
            f = (m<=0 ? 0 : (m<=1 ? 0.6 : (m<=2 ? 0.8 : 1)))
            out[t] = out[t] + (pts[j+1] - pts[j])*f
        }
    }
    return(out)
}
// p = (K, u, pj, pa, rho, cv, F, I0, d, BFR, VR, T)
real rowvector flux(real rowvector p)
{
    real rowvector Q, L, cf
    real scalar T
    T  = p[12]
    Q  = p[1]*p[2]*montee(p[9], T)     // t d'ananas
    L  = Q*1000*p[5]                   // litres de jus
    cf = (-p[8], (L*p[3] - Q*1000*p[4] - L*p[6])/1e6 :- p[7])
    cf[2]   = cf[2] - p[10]            // fonds de roulement
    cf[T+1] = cf[T+1] + p[10] + p[11]*p[8]
    return(cf)
}
real scalar van(real rowvector cf, real scalar r)
{
    return(sum(cf :/ (1+r):^(0..(cols(cf)-1))))
}
// TRI par bissection sur [-90 % ; 150 %]
real scalar tri(real rowvector cf)
{
    real scalar lo, hi, m, i
    lo = -0.9
    hi = 1.5
    if (van(cf, lo)*van(cf, hi) > 0) return(.)
    for (i=1; i<=100; i++) {
        m = (lo + hi)/2
        if (van(cf, lo)*van(cf, m) <= 0) hi = m
        else lo = m
    }
    return((lo + hi)/2)
}
end

* ---- Partie 2 : cas de base, tornade, basculement, delais
mata:
b   = (1500, 0.85, 1000, 100, 0.50, 180, 165, 800, 0, 50, 0.20, 10)
cf0 = flux(b)
printf("VAN = %8.1f  TRI = %6.2f %%\n", van(cf0,0.12), 100*tri(cf0))
idx = (2, 3, 4, 5, 8, 7)              // u pj pa rho I0 F
TOR = J(7, 3, .)
for (k=1; k<=6; k++) {
    lo = b
    hi = b
    lo[idx[k]] = 0.8*b[idx[k]]        // (1) +/- 20 %
    hi[idx[k]] = 1.2*b[idx[k]]
    if (idx[k] == 2) hi[2] = min((hi[2], 1))
    TOR[k,.] = (k, van(flux(lo),0.12), van(flux(hi),0.12))
    a = 0.2                           // (2) basculement
    z = 3
    for (i=1; i<=60; i++) {
        x = b
        x[idx[k]] = ((a+z)/2)*b[idx[k]]
        y = b
        y[idx[k]] = a*b[idx[k]]
        if (van(flux(y),0.12)*van(flux(x),0.12) <= 0) z = (a+z)/2
        else a = (a+z)/2
    }
    printf("%g : basculement %6.1f %%\n", k, 100*((a+z)/2-1))
}
TOR[7,.] = (7, van(cf0,0.096), van(cf0,0.144))   // taux
DL = J(13, 2, .)                      // (3) retard 0-12 mois
for (m=0; m<=12; m++) {
    x = b
    x[9] = m/12
    DL[m+1,.] = (m, van(flux(x), 0.12))
}
st_matrix("TOR", TOR)
st_matrix("DL", DL)
st_numscalar("van0", van(cf0, 0.12))
end
* Diagramme en tornade
clear
svmat TOR, names(c)
rename (c1 c2 c3) (id bas haut)
generate double ecart = abs(haut - bas)
sort ecart
generate rang = _n
local noms `" "Utilisation" "Prix du jus" "Prix ananas" "'
local noms `"`noms' "Rendement" "Investissement" "'
local noms `"`noms' "Couts fixes" "Taux" "'
forvalues i = 1/7 {
    local j = id[`i']
    local lab : word `j' of `noms'
    label define rg `i' "`lab'", add
}
label values rang rg
twoway rbar bas haut rang, horizontal ///
    barwidth(0.6) xline(`=scalar(van0)') ///
    ylabel(1/7, valuelabel angle(0))     ///
    xtitle("VAN (M FCFA)") ytitle("")
* Effet du retard de mise en service
clear
svmat DL, names(c)
line c2 c1, yline(0) xtitle("Retard (mois)") ///
    ytitle("VAN (M FCFA)")

* ---- Partie 3 : Monte Carlo, indicateurs de risque
clear
set obs 10000
set seed 2026
matrix C = I(7)
matrix C[2,3] = 0.4                 // corr(pj, pa)
matrix C[3,2] = 0.4
drawnorm z1-z7, corr(C) double      // copule gaussienne
generate double U1  = normal(z1)
generate double u   = cond(U1 < 0.15/0.25, 0.70 + sqrt(U1*0.25*0.15), ///
                           0.95 - sqrt((1-U1)*0.25*0.10))  // triang.
generate double pj  = 1000 + 50*z2                  // normale
generate double pa  = exp(ln(100) + 0.25*z3)        // log-normale
generate double rho = 0.47 + 0.06*normal(z4)        // uniforme
generate double U5  = normal(z5)
generate double I0  = cond(U5 < 60/240, 740 + sqrt(U5*240*60), ///
                           980 - sqrt((1-U5)*240*180))     // triang.
generate double F   = 165 + 12*z6                   // normale
generate double d   = normal(z7)                    // uniforme (an)
mata:
X = st_data(., ("u", "pj", "pa", "rho", "I0", "F", "d"))
V = J(rows(X), 1, .)
R = V
for (n=1; n<=rows(X); n++) {
    p  = (1500, X[n,1], X[n,2], X[n,3], X[n,4], 180)
    p  = (p, X[n,6], X[n,5], X[n,7], 50, 0.20, 10)
    cf = flux(p)
    V[n] = van(cf, 0.12)
    R[n] = tri(cf)
}
st_store(., st_addvar("double", "van"), V)
st_store(., st_addvar("double", "tri"), R)
end

* ---- Partie 3 (suite) : analyse des resultats
* Indicateurs de risque
summarize van tri, detail
generate byte perte = van < 0
proportion perte          // P(VAN<0), IC 95 %
_pctile van, p(5)
summarize van if van <= r(r1)   // CVaR 5 %
histogram van, width(25) percent xline(0)
cumul tri, generate(Ftri)
line Ftri tri, sort xline(0.12)
* Sensibilite globale
spearman van u pj pa rho I0 F d, stats(rho)
regress van u pj pa rho I0 F d, beta
* Convergence
generate n = _n
generate double moy  = sum(van)/n
generate double pneg = sum(perte)/n
line moy n, xscale(log)
* Variantes
* F : replace pa = 105 (contrat)
*     et u triangulaire (0,75;0,85;0,95)
* G : replace d = 0.5*d (delai maitrise)
* E : r = 0.10+0.04*runiform(), lu dans X
*     et utilise a la place de 0.12
