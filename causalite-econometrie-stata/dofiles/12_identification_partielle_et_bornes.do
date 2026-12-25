* Identification partielle et bornes
* Extrait de l'article : bloc de code n. 12

use menages_sim, clear
gen byte succes = rdt > 1600

capture program drop bornes_manski
program define bornes_manski, rclass
    syntax [if]
    marksample touse
    quietly summarize adopt if `touse'
    local p1 = r(mean)
    quietly summarize succes if adopt == 1 & `touse'
    local m1 = r(mean)
    quietly summarize succes if adopt == 0 & `touse'
    local m0 = r(mean)
    return scalar y1_inf = `m1'*`p1'
    return scalar y1_sup = `m1'*`p1' + (1 - `p1')
    return scalar y0_inf = `m0'*(1 - `p1')
    return scalar y0_sup = `m0'*(1 - `p1') + `p1'
end

* Bornes sans hypothese
bornes_manski
display "ATE dans [" %6.3f r(y1_inf) - r(y0_sup) " ; " ///
                     %6.3f r(y1_sup) - r(y0_inf) "]"

* Bornes avec instrument : intersection sur bon = 0 et bon = 1
foreach z in 0 1 {
    bornes_manski if bon == `z'
    foreach s in y1_inf y1_sup y0_inf y0_sup {
        local `s'_`z' = r(`s')
    }
}
local y1_inf = max(`y1_inf_0', `y1_inf_1')
local y1_sup = min(`y1_sup_0', `y1_sup_1')
local y0_inf = max(`y0_inf_0', `y0_inf_1')
local y0_sup = min(`y0_sup_0', `y0_sup_1')
display "ATE (avec instrument) dans [" %6.3f `y1_inf' - `y0_sup' ///
        " ; " %6.3f `y1_sup' - `y0_inf' "]"
