"""Cartographie SIG des résultats (planches A4 paysage) : carroyage UTM + graticule géographique,
échelle, flèche du Nord, légende, fiche technique, carton de localisation.
Fonds : préfectures RGPH4 (37) ; régions EHCVM (Grand Lomé = Lomé commune + Golfe)."""
import json, os, sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
import pyreadstat
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.patches import Patch
from shapely.geometry import LineString, Point

ICI = Path(__file__).resolve().parent
PROJET = ICI.parent.parent
SORTIE = ICI.parent / "cartes"; SORTIE.mkdir(exist_ok=True)
SKILL = Path(r"C:\Users\RICHARD\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\rpm\d79e23ca\cf7a2a1e\plugin_018hLWH9UPc5mEjrbvYmhDpa\skills\cartographie-choropleth-sig\scripts")
sys.path.insert(0, str(SKILL)); sys.path.insert(0, str(PROJET))
os.chdir(SORTIE)  # cache Natural Earth (_fonds_cache) déjà présent ici
import utils_sig as U  # noqa: E402
import carte_thematique as CT  # noqa: E402
from utils_ehcvm import moteur  # noqa: E402
warnings.filterwarnings("ignore")
plt.rcParams["font.family"] = ["Book Antiqua", "DejaVu Sans"]
EPSG = 32631

# ------------------------------------------------------------------ fonds
pref = gpd.read_file(r"D:\Bureau\Article Systeme Irrigation\Analyse\carto\RGPH4_togo_Prefectures.shp").to_crs(4326)
pref["unite"] = pref.PREFECTURE.where(~pref.PREFECTURE.isin(["LOME COMMUNE", "GOLFE"]), "GRAND LOMÉ")
pref["region"] = pref.REGION.str.title().replace({"Lome": "Grand Lomé"})
pref.loc[pref.unite == "GRAND LOMÉ", "region"] = "Grand Lomé"
reg = pref.dissolve(by="region", as_index=False)[["region", "geometry"]].to_crs(EPSG)
unites = pref.dissolve(by="unite", as_index=False)[["unite", "region", "geometry"]].to_crs(EPSG)
pays = reg.dissolve().reset_index(drop=True)
for g in (reg, unites):
    rp = g.geometry.representative_point(); g["cx"], g["cy"] = rp.x, rp.y
cont, ctry = CT.charger_continent("Africa", "TGO")
CARTON = (cont, ctry, "Situation en Afrique de l'Ouest", "Togo")
CHEFS = [(1.2228, 6.1319, "Lomé"), (1.2133, 6.4261, "Tsévié"), (1.1333, 7.5333, "Atakpamé"),
         (1.1333, 8.9833, "Sokodé"), (1.1861, 9.5511, "Kara"), (0.2076, 10.8623, "Dapaong")]

# ------------------------------------------------------------------ indicateurs
rob = json.loads((ICI / "resultats_robustesse.json").read_text(encoding="utf-8"))
art = json.loads((ICI.parent / "resultats_article.json").read_text(encoding="utf-8"))
mla = json.loads((ICI / "resultats_ml_avance.json").read_text(encoding="utf-8")) if (ICI / "resultats_ml_avance.json").exists() else None
IC = {r["groupe"]: r for r in rob["fgt_ic"]}
FG = {r["groupe"]: r for r in art["fgt"]}
AC = {r["groupe"]: r for r in art["acces"]}
REGS = ["Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"]

# Pauvreté par préfecture (unités RGPH4)
B = r"D:\Bureau\AGBOBLI\Code1 AGBOBLI\Fichiers_Menage&Individus"
s0, meta = pyreadstat.read_dta(B + r"\s00_me_TGO2021.dta", usecols=["grappe", "menage", "s00q02"], encoding="latin1")
lab = {k: v.encode("latin1").decode("utf-8") for k, v in meta.variable_value_labels["s00q02"].items()}
s0["hhid"] = (s0.grappe * 100 + s0.menage).astype(int); s0["pref"] = s0.s00q02.map(lab)
corr = {"Sous Prefecture de MO": "PLAINE DU MO", "KPELE": "KPELE-AKATA", "GOLFE": "GRAND LOMÉ", "GOLFE2": "GRAND LOMÉ"}
s0["unite"] = s0.pref.map(lambda p: "GRAND LOMÉ" if str(p).startswith("Arrondissement") else corr.get(p, str(p).upper()))
d = pd.read_sql("SELECT hhid, pauvre, poids_indiv FROM v_menages_complet", moteur()).merge(s0[["hhid", "unite"]], on="hhid")
pp = d.groupby("unite").apply(lambda g: pd.Series({"p0": 100 * np.average(g.pauvre, weights=g.poids_indiv), "n": len(g)}), include_groups=False)
manquantes = sorted(set(unites.unite) - set(pp.index)); non_carto = sorted(set(pp.index) - set(unites.unite))
print("Préfectures sans données :", manquantes, "| unités EHCVM non cartographiées :", non_carto)
pp.reset_index().to_csv(ICI / "pauvrete_prefectures.csv", index=False)


# ------------------------------------------------------------------ habillage commun
from matplotlib.patches import Rectangle
def legende(fig, entries, cmap=None, norm=None, clabel=None, cticks=None, y=0.355, h=0.31):
    axl = fig.add_axes([U.PANEL_X, y, 0.385, h]); axl.axis("off"); axl.set_xlim(0, 1); axl.set_ylim(0, 1)
    axl.add_patch(Rectangle((0.012, 0.012), 0.976, 0.976, facecolor="white", edgecolor=U.NAVY, lw=1.3, zorder=1))
    axl.text(0.06, 0.92, "LÉGENDE", fontsize=12, fontweight="bold", color=U.NAVY, va="center")
    ytop = 0.84
    if cmap is not None:
        axl.text(0.07, 0.83, clabel, fontsize=9.5, color="#14233a", va="top", fontweight="bold")
        yb = 0.66; axl.imshow(np.linspace(0, 1, 256)[None, :], extent=(0.07, 0.93, yb, yb + 0.07), aspect="auto", cmap=cmap, origin="lower", zorder=2)
        axl.add_patch(Rectangle((0.07, yb), 0.86, 0.07, fill=False, edgecolor=U.NAVY, lw=1, zorder=3))
        for v in cticks:
            xp = 0.07 + 0.86 * (v - norm.vmin) / (norm.vmax - norm.vmin)
            axl.plot([xp, xp], [yb, yb - 0.02], color=U.NAVY, lw=1)
            axl.text(xp, yb - 0.035, (f"{v:g}").replace(".", ","), ha="center", va="top", fontsize=8.5, color="#14233a", fontweight="bold")
        ytop = 0.53
    step = min(0.075, (ytop - 0.05) / max(len(entries), 1))
    yy = ytop
    for e in entries:
        k = e[0]
        if k == "star": axl.scatter(0.11, yy, marker="*", s=110, c=e[2], edgecolors="white", linewidths=0.6, zorder=3)
        elif k == "dot": axl.scatter(0.11, yy, marker="o", s=34, c=e[2], edgecolors="white", linewidths=0.6, zorder=3)
        elif k == "swatch":
            axl.add_patch(Rectangle((0.06, yy - step * 0.32), 0.10, step * 0.64, facecolor=e[2], edgecolor="#7d8896", lw=0.8,
                                    hatch="////" if "hachur" in e[1] else None, zorder=3))
        elif k == "line": axl.plot([0.06, 0.16], [yy, yy], color=e[2], lw=1.6 if "région" in e[1] else 1.0,
                                   ls=(0, (4, 3)) if "Graticule" in e[1] else "-", zorder=3)
        axl.text(0.21, yy, e[1], fontsize=8.8, va="center", color=U.INK, fontweight="bold")
        yy -= step
def graticule_geo(ax, pas_lon=0.5, pas_lat=1.0):
    """Graticule géographique (WGS 84) en tirets + coordonnées en degrés sur les bords haut et droit."""
    xmin, xmax = ax.get_xlim(); ymin, ymax = ax.get_ylim()
    for lon in np.arange(-0.5, 2.51, pas_lon):
        ln = gpd.GeoSeries([LineString([(lon, la) for la in np.linspace(5.0, 12.0, 80)])], crs=4326).to_crs(EPSG).iloc[0]
        xs, ys = np.array(ln.xy)
        ax.plot(xs, ys, color="#7f8fa6", lw=0.55, ls=(0, (4, 3)), zorder=1.5)
        if ymin < ys.max() and ys.min() < ymax:
            xt = np.interp(ymax, ys, xs)
            if xmin < xt < xmax:
                ax.text(xt, ymax, f"{abs(lon):.1f}°{'E' if lon >= 0 else 'O'}".replace(".", ","), ha="center", va="bottom",
                        fontsize=8, color=U.NAVY, fontweight="bold", clip_on=False)
    for lat in np.arange(6.0, 11.1, pas_lat):
        ln = gpd.GeoSeries([LineString([(lo, lat) for lo in np.linspace(-1.0, 3.0, 80)])], crs=4326).to_crs(EPSG).iloc[0]
        xs, ys = np.array(ln.xy)
        ax.plot(xs, ys, color="#7f8fa6", lw=0.55, ls=(0, (4, 3)), zorder=1.5)
        yt = np.interp(xmax, xs, ys)
        if ymin < yt < ymax:
            ax.text(xmax, yt, f" {lat:.0f}°N", ha="left", va="center", fontsize=8, color=U.NAVY, fontweight="bold", clip_on=False)
    ax.set_xlim(xmin, xmax); ax.set_ylim(ymin, ymax)


def habillage(fig, ax, cmap, norm, clabel, cticks, meta, note, extra=None):
    ent = list(extra or []) + [("line", "Limite de région", "#2b1d3d"), ("line", "Limite de préfecture", "#8a8a8a"),
                               ("line", "Carroyage UTM 31N (50 km)", U.GRID), ("line", "Graticule géographique (WGS 84)", "#7f8fa6")]
    legende(fig, ent, cmap, norm, clabel, cticks)
    U.fiche_technique(fig, meta, note=note, y=0.05, h=0.29)
    U.locator_continent(fig, ax, *CARTON[:2], label=CARTON[2], country_label=CARTON[3])
    U.outer_neatline(fig)


DECALAGE = {"Plateaux": (-8000, 42000), "Maritime": (-30000, 22000), "Centrale": (-10000, 0), "Kara": (-12000, -8000)}
DEC_VILLE = {"Tsévié": (-6000, 3000, "right"), "Lomé": (6000, 2000, "left")}


def villes(ax, capitale=True):
    for lon, lat, nom in CHEFS:
        p = CT.point_proj(lon, lat, EPSG)
        ax.plot(p.x, p.y, marker="*" if nom == "Lomé" else "o", ms=11 if nom == "Lomé" else 5, color=U.RED if nom == "Lomé" else "#1b1b1b",
                mec="white", mew=0.8, zorder=9)
        dx, dy, ha = DEC_VILLE.get(nom, (5000, 4000, "left"))
        ax.text(p.x + dx, p.y + dy, nom, ha=ha, fontsize=7.6, color="#1b1b1b", style="italic", path_effects=U.HALO, zorder=9)


META_BASE = [("Source", "INSEED · EHCVM 2021-2022 · calculs auteur"), ("Fond", "RGPH4 (2010) · 37 préfectures"),
             ("Projection", "UTM 31N · WGS 84 · EPSG:32631")]


def carte_region(nom_fichier, titre, valeurs, clabel, vmin, vmax, cticks, cmap_name, fmt="{:.1f}", unite=" %", ic=None, note=None, theme=""):
    cmap = U.trunc_cmap(cmap_name); norm = Normalize(vmin, vmax)
    r = reg.copy(); r["val"] = r.region.map(valeurs)
    fig, ax = U.base_sheet(titre, r, EPSG, scalebar_total_km=50, grid_step=50000)
    y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 45000, y1)
    r.plot(ax=ax, color=cmap(norm(r.val)), edgecolor="#2b1d3d", linewidth=1.8, zorder=3)
    unites.boundary.plot(ax=ax, color="#8a8a8a", linewidth=0.45, zorder=3.5)
    pays.boundary.plot(ax=ax, color="#1d1030", linewidth=2.8, zorder=4)
    graticule_geo(ax)
    for _, x in r.iterrows():
        t = f"{x.region}\n{fmt.format(x.val)}{unite}".replace(".", ",")
        if ic:
            t += f"\n[{fmt.format(ic[x.region][0])} ; {fmt.format(ic[x.region][1])}]".replace(".", ",")
        if x.region == "Grand Lomé":
            ax.annotate(t, xy=(x.cx, x.cy), xytext=(x.cx + 12000, x.cy - 34000), fontsize=8.6, fontweight="bold", color="#120a1c",
                        ha="left", va="center", arrowprops=dict(arrowstyle="-", color="#120a1c", lw=1), path_effects=U.HALO, zorder=10)
        else:
            dx, dy = DECALAGE.get(x.region, (0, 0))
            ax.text(x.cx + dx, x.cy + dy, t, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#120a1c", path_effects=U.HALO, zorder=8)
    villes(ax)
    habillage(fig, ax, cmap, norm, clabel, cticks, [("Thème", theme)] + META_BASE, note,
              extra=[("star", "Capitale (Lomé)", U.RED), ("dot", "Chef-lieu de région", "#1b1b1b")])
    fig.savefig(SORTIE / nom_fichier, dpi=300, facecolor="white"); plt.close(fig); print("carte :", nom_fichier)


# ---- 0. Carte administrative
couleurs = {"Grand Lomé": "#E8C5C1", "Maritime": "#BFD7EA", "Plateaux": "#C9E4C5", "Centrale": "#F3E3B5", "Kara": "#D9CCE8", "Savanes": "#F2CDA8"}
fig, ax = U.base_sheet("Carte administrative du Togo : régions statistiques de l'EHCVM et préfectures", reg, EPSG)
y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 45000, y1)
reg.plot(ax=ax, color=reg.region.map(couleurs), edgecolor="#2b1d3d", linewidth=1.8, zorder=3)
unites.boundary.plot(ax=ax, color="#6d6d6d", linewidth=0.5, zorder=3.5)
pays.boundary.plot(ax=ax, color="#1d1030", linewidth=2.8, zorder=4)
graticule_geo(ax)
for _, x in unites.iterrows():
    if x.unite != "GRAND LOMÉ":
        ax.text(x.cx, x.cy, x.unite.title().replace("-", "-\n") if len(x.unite) > 9 else x.unite.title(), ha="center", va="center",
                fontsize=5.8, color="#2a2a2a", zorder=6)
villes(ax)
ent = [("swatch", r, couleurs[r]) for r in REGS] + [("star", "Capitale (Lomé)", U.RED), ("dot", "Chef-lieu de région", "#1b1b1b")]
habillage(fig, ax, None, None, None, None, [("Thème", "Découpage administratif")] + META_BASE,
          "Grand Lomé = commune de Lomé et préfecture du Golfe (agglomération).", extra=ent)
fig.savefig(SORTIE / "carte_00_administrative.png", dpi=300, facecolor="white"); plt.close(fig); print("carte : administrative")

# ---- 1-6. Cartes régionales
icp0 = {r: (IC[r]["p0_lo"], IC[r]["p0_hi"]) for r in REGS}
carte_region("carte_01_p0.png", "Incidence de la pauvreté (P0) par région — Togo, EHCVM 2021-2022",
             {r: IC[r]["p0"] for r in REGS}, "Incidence de la pauvreté P0 (%)", 15, 70, [20, 30, 40, 50, 60, 70], "Purples",
             ic=icp0, theme="Pauvreté monétaire", note="Entre crochets : IC à 95 % (linéarisation, plan de sondage). National : " + f"{IC['Togo']['p0']:.1f}".replace(".", ",") + " %.")
carte_region("carte_02_p1.png", "Profondeur de la pauvreté (P1) par région — Togo, EHCVM 2021-2022",
             {r: IC[r]["p1"] for r in REGS}, "Profondeur de la pauvreté P1 (%)", 2, 26, [5, 10, 15, 20, 25], "BuPu",
             theme="Pauvreté monétaire", note="Écart moyen au seuil, en % du seuil. National : " + f"{IC['Togo']['p1']:.1f}".replace(".", ",") + " %.")
carte_region("carte_03_p2.png", "Sévérité de la pauvreté (P2) par région — Togo, EHCVM 2021-2022",
             {r: IC[r]["p2"] for r in REGS}, "Sévérité de la pauvreté P2 (%)", 0, 12, [0, 3, 6, 9, 12], "RdPu",
             theme="Pauvreté monétaire", note="Indice FGT d'ordre 2. National : " + f"{IC['Togo']['p2']:.1f}".replace(".", ",") + " %.")
carte_region("carte_04_gini.png", "Inégalités de consommation (indice de Gini) par région — Togo, EHCVM 2021-2022",
             {r: IC[r]["gini"] for r in REGS}, "Indice de Gini", 0.26, 0.36, [0.26, 0.28, 0.30, 0.32, 0.34, 0.36], "Oranges",
             fmt="{:.3f}", unite="", theme="Inégalités", note="Erreurs-types par bootstrap des grappes. National : " + f"{IC['Togo']['gini']:.3f}".replace(".", ",") + ".")
carte_region("carte_05_conso.png", "Consommation annuelle moyenne par tête — Togo, EHCVM 2021-2022",
             {r: FG[r]["conso"] / 1000 for r in REGS}, "Consommation par tête (milliers FCFA/an)", 280, 600, [300, 400, 500, 600], "Greens",
             fmt="{:.0f}", unite=" k", theme="Niveau de vie", note="Seuil de pauvreté : 295 182 FCFA par personne et par an.")
carte_region("carte_06_electricite.png", "Accès à l'électricité du réseau par région — Togo, EHCVM 2021-2022",
             {r: AC[r]["Électricité"] for r in REGS}, "Population ayant accès à l'électricité (%)", 10, 90, [10, 30, 50, 70, 90], "Blues",
             theme="Accès aux services", note="Part de la population vivant dans un ménage raccordé au réseau électrique.")
if mla:
    ex = {r["region"]: r["exclusion"] for r in mla["ciblage_region"]}
    carte_region("carte_07_exclusion.png", "Erreur d'exclusion du ciblage par apprentissage automatique — Togo, EHCVM 2021-2022",
                 ex, "Pauvres non ciblés (% des pauvres)", 0, 60, [0, 15, 30, 45, 60], "Reds",
                 theme="Ciblage (LightGBM)", note="Couverture nationale fixée au taux de pauvreté ; prédictions hors échantillon (validation par grappes).")

# ---- 8. Pauvreté par préfecture (indicative)
cmap = U.trunc_cmap("Purples"); norm = Normalize(10, 85)
u = unites.merge(pp, left_on="unite", right_index=True, how="left")
fig, ax = U.base_sheet("Incidence de la pauvreté par préfecture (estimations indicatives) — Togo, EHCVM 2021-2022", reg, EPSG)
y0, y1 = ax.get_ylim(); ax.set_ylim(y0 - 45000, y1)
u.plot(ax=ax, color=[cmap(norm(v)) if v == v else "#d9d9d9" for v in u.p0], edgecolor="#7a7a7a", linewidth=0.5, zorder=3)
u[u.n < 60].plot(ax=ax, facecolor="none", edgecolor="#555555", hatch="////", linewidth=0, zorder=3.6)
reg.boundary.plot(ax=ax, color="#2b1d3d", linewidth=1.6, zorder=4); pays.boundary.plot(ax=ax, color="#1d1030", linewidth=2.8, zorder=4.5)
graticule_geo(ax)
for _, x in u.iterrows():
    if x.p0 == x.p0:
        ax.text(x.cx, x.cy, f"{x.p0:.0f}", ha="center", va="center", fontsize=7, fontweight="bold", color="#120a1c", path_effects=U.HALO, zorder=8)
villes(ax)
habillage(fig, ax, cmap, norm, "Incidence de la pauvreté P0 (%)", [10, 25, 40, 55, 70, 85],
          [("Thème", "Pauvreté (préfectures)")] + META_BASE,
          "L'EHCVM n'est pas représentative au niveau préfectoral : valeurs indicatives. Hachures : moins de 60 ménages enquêtés.",
          extra=[("swatch", "Moins de 60 ménages (hachuré)", "#ffffff"), ("star", "Capitale (Lomé)", U.RED)])
fig.savefig(SORTIE / "carte_08_p0_prefectures.png", dpi=300, facecolor="white"); plt.close(fig); print("carte : préfectures")


