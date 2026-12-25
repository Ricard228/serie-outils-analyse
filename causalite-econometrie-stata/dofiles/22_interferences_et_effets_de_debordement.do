* Interferences et effets de debordement
* Extrait de l'article : bloc de code n. 22

clear all
set seed 987
set obs 300
gen village = _n
gen double tirage = runiform()
gen satur = cond(tirage < 1/3, 0, cond(tirage < 2/3, 0.25, 0.75))
expand 20
gen byte traite = runiform() < satur
bysort village: egen part = mean(traite)
gen rdt = 1500 + 200*traite + 240*part*(1 - traite) ///
          + 80*part*traite + rnormal(0, 300)

* Temoins purs, temoins exposes, traites
gen byte temoin_expose = (traite == 0 & satur > 0)
regress rdt i.traite i.temoin_expose, vce(cluster village)

* Effets direct et indirect par niveau de saturation
gen byte niveau = cond(satur == 0, 0, cond(satur == 0.25, 1, 2))
regress rdt i.niveau 1.traite#1.niveau 1.traite#2.niveau, vce(cluster village)
* Debordement sur les non-traites, 75 %
lincom 2.niveau
* Effet direct a saturation 75 %
lincom 1.traite#2.niveau
