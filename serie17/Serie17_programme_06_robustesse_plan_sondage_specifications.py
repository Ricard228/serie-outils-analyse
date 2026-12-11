"""Robustesse : plan de sondage (strates x grappes), IC des indices, spécifications économétriques alternatives."""
import json, sys, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ICI = Path(__file__).resolve().parent
PROJET = ICI.parent.parent
sys.path.insert(0, str(PROJET))
from utils_ehcvm import moteur, FIGURES  # noqa: E402
warnings.filterwarnings("ignore")
plt.rcParams["font.family"] = "Book Antiqua"

df = pd.read_sql("SELECT * FROM v_menages_complet", moteur())
df["strate"] = df.region + " – " + df.milieu
df["w"] = df.poids_indiv
ecart = np.clip((df.zref - df.pcexp) / df.zref, 0, None)
df["p0"], df["p1"], df["p2"] = df.pauvre.astype(float), ecart, ecart ** 2
ORDRE = ["Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"]


def ratio_se(d, var):
    """Moyenne pondérée et erreur-type par linéarisation de Taylor (strates, UPE = grappes)."""
    W = d.w.sum(); R = (d.w * d[var]).sum() / W
    u = d.w * (d[var] - R) / W
    tot = u.groupby([d.strate, d.grappe_id]).sum().reset_index(name="u")
    v = 0.0
    for _, g in tot.groupby("strate"):
        n = len(g)
        if n > 1:
            v += n / (n - 1) * ((g.u - g.u.mean()) ** 2).sum()
    # variance sous sondage aléatoire simple (pour l'effet de plan)
    n_eff = len(d); p = R
    v_srs = (d.w ** 2 * (d[var] - R) ** 2).sum() / W ** 2
    return R, np.sqrt(v), v / v_srs if v_srs > 0 else np.nan


def gini(x, w):
    o = np.argsort(x); x, w = x[o], w[o]
    p = np.insert(np.cumsum(w) / w.sum(), 0, 0); r = np.insert(np.cumsum(w * x) / (w * x).sum(), 0, 0)
    return 1 - np.sum((p[1:] - p[:-1]) * (r[1:] + r[:-1]))


rng = np.random.default_rng(42)


def boot_gini(d, B=300):
    """Bootstrap des grappes à l'intérieur des strates (respecte le plan de sondage)."""
    grappes = d.groupby("strate").grappe_id.unique()
    idx = {g: ix for g, ix in d.groupby("grappe_id").indices.items()}
    x, w = d.pcexp.values, d.w.values
    vals = []
    for _ in range(B):
        sel = np.concatenate([idx[g] for s, gs in grappes.items() for g in rng.choice(gs, len(gs), replace=True)])
        vals.append(gini(x[sel], w[sel]))
    return float(np.std(vals, ddof=1))


R = {"fgt_ic": []}
groupes = [("Togo", df), ("Urbain", df[df.milieu == "Urbain"]), ("Rural", df[df.milieu == "Rural"])] + \
          [(r, df[df.region == r]) for r in ORDRE]
for nom, d in groupes:
    ligne = {"groupe": nom, "n": int(len(d)), "grappes": int(d.grappe_id.nunique())}
    for v in ["p0", "p1", "p2"]:
        est, se, deff = ratio_se(d, v)
        ligne[v] = 100 * est; ligne[v + "_se"] = 100 * se; ligne[v + "_deff"] = deff
        ligne[v + "_lo"], ligne[v + "_hi"] = 100 * (est - 1.96 * se), 100 * (est + 1.96 * se)
    g = gini(d.pcexp.values, d.w.values); gse = boot_gini(d)
    ligne.update({"gini": g, "gini_se": gse, "gini_lo": g - 1.96 * gse, "gini_hi": g + 1.96 * gse})
    R["fgt_ic"].append(ligne)
    print(f"{nom:<11} P0 = {ligne['p0']:.1f} [{ligne['p0_lo']:.1f} ; {ligne['p0_hi']:.1f}]  deff={ligne['p0_deff']:.2f}  Gini={g:.3f} (se {gse:.3f})")

# Figure : P0 par région avec IC 95 %
fi = pd.DataFrame(R["fgt_ic"]).set_index("groupe").loc[ORDRE[::-1]]
fig, ax = plt.subplots(figsize=(7.5, 4))
ax.errorbar(fi.p0, range(len(fi)), xerr=[fi.p0 - fi.p0_lo, fi.p0_hi - fi.p0], fmt="o", color="#4B2C7F",
            ecolor="#8E7CC3", capsize=4, markersize=7)
tg = R["fgt_ic"][0]
ax.axvspan(tg["p0_lo"], tg["p0_hi"], color="#C44E52", alpha=0.15, label=f"Togo : {tg['p0']:.1f} % (IC 95 %)".replace(".", ","))
ax.axvline(tg["p0"], color="#C44E52", lw=1.2)
ax.set_yticks(range(len(fi))); ax.set_yticklabels(fi.index)
for i, (_, r) in enumerate(fi.iterrows()):
    ax.text(r.p0_hi + 1, i, f"{r.p0:.1f} [{r.p0_lo:.1f} ; {r.p0_hi:.1f}]".replace(".", ","), va="center", fontsize=8.5)
ax.set_xlim(0, 85); ax.set_xlabel("Incidence de la pauvreté P0 (%) et intervalle de confiance à 95 %")
ax.set_title("Incidence de la pauvreté par région : précision des estimations")
ax.legend(loc="upper right"); ax.grid(axis="x", alpha=0.3)
fig.savefig(FIGURES / "p0_ic95_regions.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# ------------------------------------------------------------------ spécifications alternatives
grp_educ = {"Aucun": "Aucun", "Maternelle": "Aucun", "Primaire": "Primaire", "Second. gl 1": "Sec1",
            "Second. tech. 1": "Sec1", "Second. gl 2": "Sec2", "Second. tech. 2": "Sec2",
            "Postsecondaire": "Sup", "Superieur": "Sup"}
d = df.copy()
d["educ4"] = d.cm_educ.map(grp_educ)
d = d.dropna(subset=["educ4"]).copy()
d["region"] = pd.Categorical(d.region, ORDRE)
d["educ4"] = pd.Categorical(d.educ4, ["Aucun", "Primaire", "Sec1", "Sec2", "Sup"])
d["cm_femme"] = (d.cm_sexe == "Féminin").astype(int)
d["agricole"] = d.superf.notna().astype(int)
d["log_superf"] = np.log1p(d.superf.fillna(0))
d["rural"] = (d.milieu == "Rural").astype(int)
d["log_pcexp"] = np.log(d.pcexp)
for c in ["elec_ac", "toilet", "eauboi_ss", "sh_co_natu", "sh_id_eco", "sh_id_demo"]:
    d[c] = d[c].fillna(0)
d["wn"] = d.w / d.w.mean()
X_BASE = ("rural + C(region, Treatment('Grand Lomé')) + cm_femme + cm_age + C(educ4, Treatment('Aucun')) + hhsize + "
          "ratio_dependance + part_telephone + elec_ac + toilet + eauboi_ss + agricole + log_superf")
CHOCS = " + sh_co_natu + sh_id_eco + sh_id_demo"
grp = {"groups": d["grappe_id"]}


def ame_glm(res, data, lien="logit"):
    """Effets marginaux moyens pondérés (dérivée de la fonction de lien × coefficient)."""
    xb = res.predict(data, which="linear") if hasattr(res, "predict") else None
    xb = np.asarray(res.model.exog @ res.params)
    dens = (np.exp(xb) / (1 + np.exp(xb)) ** 2) if lien == "logit" else np.exp(-xb ** 2 / 2) / np.sqrt(2 * np.pi)
    wts = res.model.var_weights if getattr(res.model, "var_weights", None) is not None else np.ones(len(xb))
    m = np.average(dens, weights=wts)
    return res.params * m, res.bse * m, res.pvalues


specs = {}
m1 = smf.logit("pauvre ~ " + X_BASE + CHOCS, d).fit(disp=0, cov_type="cluster", cov_kwds=grp)
me1 = m1.get_margeff().summary_frame()
specs["(1) Logit"] = (me1["dy/dx"], me1["Pr(>|z|)"])
m2 = smf.glm("pauvre ~ " + X_BASE + CHOCS, d, family=sm.families.Binomial(), var_weights=d.wn).fit(cov_type="cluster", cov_kwds=grp)
a, s, p = ame_glm(m2, d, "logit"); specs["(2) Logit pondéré"] = (a.drop("Intercept"), p.drop("Intercept"))
m3 = smf.glm("pauvre ~ " + X_BASE + CHOCS, d, family=sm.families.Binomial(sm.families.links.Probit()), var_weights=d.wn).fit(cov_type="cluster", cov_kwds=grp)
a, s, p = ame_glm(m3, d, "probit"); specs["(3) Probit pondéré"] = (a.drop("Intercept"), p.drop("Intercept"))
m4 = smf.wls("pauvre ~ " + X_BASE + CHOCS, d, weights=d.wn).fit(cov_type="cluster", cov_kwds=grp)
specs["(4) MPL pondéré"] = (m4.params.drop("Intercept"), m4.pvalues.drop("Intercept"))
m5 = smf.glm("pauvre ~ " + X_BASE, d, family=sm.families.Binomial(), var_weights=d.wn).fit(cov_type="cluster", cov_kwds=grp)
a, s, p = ame_glm(m5, d, "logit"); specs["(5) Logit pondéré sans chocs"] = (a.drop("Intercept"), p.drop("Intercept"))
m6 = smf.wls("log_pcexp ~ " + X_BASE + CHOCS, d, weights=d.wn).fit(cov_type="cluster", cov_kwds=grp)
specs["(6) MCO log(conso.)"] = (m6.params.drop("Intercept"), m6.pvalues.drop("Intercept"))


def joli(n):
    import re
    n = re.sub(r"C\(region, Treatment\('Grand Lomé'\)\)\[T\.(.+)\]", r"Région : \1", n)
    n = re.sub(r"C\(educ4, Treatment\('Aucun'\)\)\[T\.(.+)\]", r"Éducation CM : \1", n)
    return {"rural": "Milieu rural", "cm_femme": "Chef de ménage femme", "cm_age": "Âge du chef de ménage",
            "hhsize": "Taille du ménage", "ratio_dependance": "Ratio de dépendance", "part_telephone": "Part des membres avec téléphone",
            "elec_ac": "Électricité (réseau)", "toilet": "Toilettes saines", "eauboi_ss": "Eau potable", "agricole": "Ménage agricole",
            "log_superf": "log(1 + superficie)", "sh_co_natu": "Choc covariant naturel", "sh_id_eco": "Choc idiosyncratique économique",
            "sh_id_demo": "Choc idiosyncratique démographique", "Éducation CM : Sec1": "Éducation CM : Secondaire 1",
            "Éducation CM : Sec2": "Éducation CM : Secondaire 2", "Éducation CM : Sup": "Éducation CM : Supérieur"}.get(n, n)


variables = list(specs["(1) Logit"][0].index)
R["specs_cols"] = list(specs.keys())
R["specs"] = []
for v in variables:
    ligne = {"var": joli(joli(v))}
    for k, (est, pv) in specs.items():
        if v in est.index:
            ligne[k] = float(est[v]); ligne[k + "_p"] = float(pv[v])
    R["specs"].append(ligne)
R["specs_stats"] = {"n": int(m1.nobs), "grappes": int(d.grappe_id.nunique()), "pseudo_r2_logit": float(m1.prsquared),
                    "r2_mpl": float(m4.rsquared), "r2_mco": float(m6.rsquared), "aic_logit": float(m1.aic)}
print("Spécifications estimées :", list(specs))
print("R² MCO log-consommation (PMT classique) :", round(m6.rsquared, 3))
(ICI / "resultats_robustesse.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
print("OK robustesse")

