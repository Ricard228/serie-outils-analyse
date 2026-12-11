"""Rassemble tous les résultats chiffrés pour l'article (JSON) et produit les figures complémentaires.

Exécution : python extraire_resultats.py  (depuis le dossier article/, environnement claude-jupyter)
"""
import json
import re
import sys
import warnings
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nbformat
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, roc_auc_score

ICI = Path(__file__).resolve().parent
PROJET = ICI.parent
sys.path.insert(0, str(PROJET))
from utils_ehcvm import moteur, donnees_ml, stats_ponderees, FIGURES, MODELES, SEED  # noqa: E402

warnings.filterwarnings("ignore")
R = {}
df = pd.read_sql("SELECT * FROM v_menages_complet", moteur())
indiv = pd.read_sql("SELECT * FROM individus", moteur())
w = df["poids_indiv"]

# ---------------------------------------------------------------- 1. Échantillon
R["echantillon"] = {
    "menages": int(len(df)), "individus": int(len(indiv)), "grappes": int(df["grappe_id"].nunique()),
    "regions": 6, "rural": int((df.milieu == "Rural").sum()), "urbain": int((df.milieu == "Urbain").sum()),
    "zref": float(df["zref"].iloc[0]), "part_menages_pauvres_non_pond": float(df["pauvre"].mean()),
    "pop_representee": float(w.sum()),
}

# ---------------------------------------------------------------- 2. Descriptives pondérées par statut
def wmean(x, ww):
    m = x.notna()
    return float(np.average(x[m], weights=ww[m]))

desc_vars = [
    ("hhsize", "Taille du ménage (personnes)"), ("cm_age", "Âge du chef de ménage (années)"),
    ("nb_enfants_15", "Enfants de moins de 15 ans"), ("ratio_dependance", "Ratio de dépendance"),
    ("part_telephone", "Part des membres ayant un téléphone"), ("elec_ac", "Accès à l'électricité (réseau)"),
    ("eauboi_ss", "Eau potable (saison sèche)"), ("toilet", "Toilettes saines"), ("tv", "Possède une télévision"),
    ("frigo", "Possède un réfrigérateur"), ("superf", "Superficie agricole (ha, ménages agricoles)"),
    ("pcexp", "Consommation par tête (FCFA/an)"),
]
pauv, npauv = df[df.pauvre == 1], df[df.pauvre == 0]
rows = []
for v, lab in desc_vars:
    a, b = pauv[v], npauv[v]
    t = stats.ttest_ind(a.dropna(), b.dropna(), equal_var=False)
    rows.append({"var": lab, "ensemble": wmean(df[v], w), "pauvres": wmean(a, pauv.poids_indiv),
                 "non_pauvres": wmean(b, npauv.poids_indiv), "p": float(t.pvalue)})
R["descriptives"] = rows

# ---------------------------------------------------------------- 3. FGT
ordre_reg = ["Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"]
fgt = pd.concat([stats_ponderees(df.assign(E="Togo"), "E"), stats_ponderees(df, "milieu"),
                 stats_ponderees(df, "region").reindex(ordre_reg)])
pop_share = (df.groupby("region").poids_indiv.sum() / w.sum()).reindex(ordre_reg)
pauvres_share = (df.assign(wp=df.pauvre * w).groupby("region").wp.sum() / (df.pauvre * w).sum()).reindex(ordre_reg)
R["fgt"] = [{"groupe": i, "P0": r["P0 incidence (%)"], "P1": r["P1 profondeur (%)"], "P2": r["P2 sévérité (%)"],
             "conso": r["Conso./tête moy. (FCFA)"], "n": int(r["Ménages (échantillon)"]),
             "part_pop": float(100 * pop_share.get(i, np.nan)) if i in ordre_reg else None,
             "part_pauvres": float(100 * pauvres_share.get(i, np.nan)) if i in ordre_reg else None}
            for i, r in fgt.iterrows()]
# Pauvreté selon le sexe et l'éducation du chef de ménage
grp_educ = {"Aucun": "Aucun", "Maternelle": "Aucun", "Primaire": "Primaire", "Second. gl 1": "Secondaire 1er cycle",
            "Second. tech. 1": "Secondaire 1er cycle", "Second. gl 2": "Secondaire 2nd cycle",
            "Second. tech. 2": "Secondaire 2nd cycle", "Postsecondaire": "Supérieur", "Superieur": "Supérieur"}
df["educ4"] = pd.Categorical(df.cm_educ.map(grp_educ),
                             ["Aucun", "Primaire", "Secondaire 1er cycle", "Secondaire 2nd cycle", "Supérieur"], ordered=True)
R["fgt_educ"] = [{"groupe": i, "P0": r["P0 incidence (%)"], "P1": r["P1 profondeur (%)"], "n": int(r["Ménages (échantillon)"])}
                 for i, r in stats_ponderees(df, "educ4").iterrows()]
R["fgt_sexe"] = [{"groupe": i, "P0": r["P0 incidence (%)"], "P1": r["P1 profondeur (%)"], "n": int(r["Ménages (échantillon)"])}
                 for i, r in stats_ponderees(df, "cm_sexe").iterrows()]


# ---------------------------------------------------------------- 4. Inégalités
def gini(x, ww):
    o = np.argsort(x.values); x, ww = x.values[o], ww.values[o]
    p = np.insert(np.cumsum(ww) / ww.sum(), 0, 0); r = np.insert(np.cumsum(ww * x) / (ww * x).sum(), 0, 0)
    return float(1 - np.sum((p[1:] - p[:-1]) * (r[1:] + r[:-1])))


def part_quintile(x, ww):
    o = np.argsort(x.values); x, ww = x.values[o], ww.values[o]
    cp = np.cumsum(ww) / ww.sum()
    tot = (x * ww).sum()
    return float(100 * (x * ww)[cp <= 0.2].sum() / tot), float(100 * (x * ww)[cp > 0.8].sum() / tot)


ineg = []
for nom, g in [("Togo", df), ("Urbain", df[df.milieu == "Urbain"]), ("Rural", df[df.milieu == "Rural"])] + \
        [(r, df[df.region == r]) for r in ordre_reg]:
    q1, q5 = part_quintile(g.pcexp, g.poids_indiv)
    ineg.append({"groupe": nom, "gini": gini(g.pcexp, g.poids_indiv), "q1": q1, "q5": q5, "ratio": q5 / q1})
R["inegalites"] = ineg

# ---------------------------------------------------------------- 5. Accès aux services par région
actifs = {"elec_ac": "Électricité", "eauboi_ss": "Eau potable", "toilet": "Toilettes saines", "tv": "Télévision",
          "frigo": "Réfrigérateur", "ordin": "Ordinateur", "car": "Voiture", "part_telephone": "Téléphone (membres)"}
acc = []
for r in ordre_reg + ["Togo"]:
    g = df if r == "Togo" else df[df.region == r]
    acc.append({"groupe": r, **{lab: 100 * np.average(g[v].fillna(0), weights=g.poids_indiv) for v, lab in actifs.items()}})
R["acces"] = acc
R["acces_cols"] = list(actifs.values())

# ---------------------------------------------------------------- 6. Démographie
R["demo"] = {"age_median": float(indiv.age.median()), "part_moins15": float(100 * (indiv.age < 15).mean()),
             "part_65plus": float(100 * (indiv.age >= 65).mean()), "part_femmes": float(100 * (indiv.sexe == "Féminin").mean()),
             "cm_femmes": float(100 * np.average(df.cm_sexe == "Féminin", weights=df.hhweight))}

# ---------------------------------------------------------------- 7. Logit des déterminants (erreurs groupées par grappe)
d = df.copy()
d["region"] = pd.Categorical(d.region, ordre_reg)
d["cm_femme"] = (d.cm_sexe == "Féminin").astype(int)
d["agricole"] = d.superf.notna().astype(int)
d["log_superf"] = np.log1p(d.superf.fillna(0))
d["rural"] = (d.milieu == "Rural").astype(int)
for c in ["elec_ac", "toilet", "eauboi_ss", "sh_co_natu", "sh_id_eco", "sh_id_demo"]:
    d[c] = d[c].fillna(0)
d = d.dropna(subset=["educ4"])
formule = ("pauvre ~ rural + C(region, Treatment('Grand Lomé')) + cm_femme + cm_age + "
           "C(educ4, Treatment('Aucun')) + hhsize + ratio_dependance + part_telephone + elec_ac + toilet + "
           "eauboi_ss + agricole + log_superf + sh_co_natu + sh_id_eco + sh_id_demo")
logit = smf.logit(formule, data=d).fit(disp=0, cov_type="cluster", cov_kwds={"groups": d["grappe_id"]})
me = logit.get_margeff(at="overall").summary_frame()


def joli(n):
    n = re.sub(r"C\(region, Treatment\('Grand Lomé'\)\)\[T\.(.+)\]", r"Région : \1", n)
    n = re.sub(r"C\(educ4, Treatment\('Aucun'\)\)\[T\.(.+)\]", r"Éducation CM : \1", n)
    return {"rural": "Milieu rural", "cm_femme": "Chef de ménage femme", "cm_age": "Âge du chef de ménage",
            "hhsize": "Taille du ménage", "ratio_dependance": "Ratio de dépendance",
            "part_telephone": "Part des membres avec téléphone", "elec_ac": "Électricité (réseau)",
            "toilet": "Toilettes saines", "eauboi_ss": "Eau potable", "agricole": "Ménage agricole",
            "log_superf": "log(1 + superficie, ha)", "sh_co_natu": "Choc covariant naturel",
            "sh_id_eco": "Choc idiosyncratique économique", "sh_id_demo": "Choc idiosyncratique démographique"}.get(n, n)


R["logit"] = [{"var": joli(k), "coef": float(logit.params[k]), "se": float(logit.bse[k]), "OR": float(np.exp(logit.params[k])),
               "p": float(logit.pvalues[k]), "ame": float(me.loc[k, "dy/dx"]), "ame_p": float(me.loc[k, "Pr(>|z|)"])}
              for k in logit.params.index if k != "Intercept"]
pred = (logit.predict(d) >= 0.5).astype(int)
R["logit_stats"] = {"n": int(logit.nobs), "pseudo_r2": float(logit.prsquared), "ll": float(logit.llf),
                    "aic": float(logit.aic), "auc": float(roc_auc_score(d.pauvre, logit.predict(d))),
                    "bien_classes": float((pred == d.pauvre).mean()), "grappes": int(d.grappe_id.nunique())}

# Figure : effets marginaux moyens (IC 95 %)
fr = me.copy(); fr.index = [joli(i) for i in fr.index]; fr = fr.sort_values("dy/dx")
fig, ax = plt.subplots(figsize=(8, 7))
couleurs = ["#C44E52" if v > 0 else "#4C72B0" for v in fr["dy/dx"]]
ax.errorbar(fr["dy/dx"] * 100, range(len(fr)), xerr=[(fr["dy/dx"] - fr["Conf. Int. Low"]) * 100,
            (fr["Cont. Int. Hi."] - fr["dy/dx"]) * 100], fmt="none", ecolor="grey", capsize=3)
ax.scatter(fr["dy/dx"] * 100, range(len(fr)), c=couleurs, zorder=3)
ax.axvline(0, color="black", lw=0.8)
ax.set_yticks(range(len(fr))); ax.set_yticklabels(fr.index)
ax.set(xlabel="Effet marginal moyen sur la probabilité d'être pauvre (points de %)",
       title="Déterminants de la pauvreté : effets marginaux moyens (logit, IC 95 %)")
ax.grid(axis="x", alpha=0.3)
fig.savefig(FIGURES / "logit_effets_marginaux.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# ---------------------------------------------------------------- 8. Machine learning
ml = pd.read_json(MODELES / "resultats_ml.json")
R["ml"] = [{"modele": i, **{k: (None if pd.isna(v) else float(v)) for k, v in r.items()}} for i, r in ml.iterrows()]
X, y, poids, dfm = donnees_ml()
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=SEED)
modele = joblib.load(MODELES / "lightgbm_pauvrete.joblib")
proba = modele.predict_proba(X_te)[:, 1]
tn, fp, fn, tp = confusion_matrix(y_te, (proba >= 0.5).astype(int)).ravel()
R["confusion"] = {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp), "auc": float(roc_auc_score(y_te, proba)),
                  "rappel": tp / (tp + fn), "precision": tp / (tp + fp), "specificite": tn / (tn + fp),
                  "exclusion": fn / (tp + fn), "inclusion": fp / (tp + fp), "exactitude": (tp + tn) / len(y_te),
                  "f1": 2 * tp / (2 * tp + fp + fn), "n_test": int(len(y_te)), "n_train": int(len(y_tr))}
# Matrice de confusion redessinée (titre sans chevauchement avec la barre de couleur)
from sklearn.metrics import ConfusionMatrixDisplay  # noqa: E402
fig, ax = plt.subplots(figsize=(5, 4.2), layout="constrained")
ConfusionMatrixDisplay.from_predictions(y_te, (proba >= 0.5).astype(int), display_labels=["Non pauvre", "Pauvre"],
                                        cmap="Blues", ax=ax, colorbar=True)
ax.set(xlabel="Statut prédit", ylabel="Statut observé")
fig.suptitle("Matrice de confusion — LightGBM optimisé (seuil 0,5)", fontsize=11)
fig.savefig(FIGURES / "ml_matrice_confusion.png", dpi=300); plt.close(fig)

lg = modele.named_steps["modele"]
R["hyperparametres"] = {k: lg.get_params()[k] for k in ["n_estimators", "learning_rate", "num_leaves",
                                                         "min_child_samples", "reg_lambda", "colsample_bytree"]}
# Erreurs de ciblage selon le seuil
seuils = []
for s in [0.3, 0.4, 0.5, 0.6, 0.7]:
    tn_, fp_, fn_, tp_ = confusion_matrix(y_te, (proba >= s).astype(int)).ravel()
    seuils.append({"seuil": s, "cibles": 100 * (tp_ + fp_) / len(y_te), "exclusion": 100 * fn_ / (tp_ + fn_),
                   "inclusion": 100 * fp_ / max(tp_ + fp_, 1)})
R["seuils"] = seuils

import shap  # noqa: E402
prep = modele.named_steps["prep"]
Xt = prep.transform(X_te); Xt = Xt.toarray() if hasattr(Xt, "toarray") else Xt
noms = [n.replace("cat__", "").replace("num__", "") for n in prep.get_feature_names_out()]
sv = shap.TreeExplainer(lg).shap_values(Xt); sv = sv[1] if isinstance(sv, list) else sv
imp = pd.Series(np.abs(sv).mean(0), index=noms).sort_values(ascending=False)
lib = {"part_telephone": "Part des membres avec téléphone", "hhsize": "Taille du ménage", "tv": "Télévision",
       "elec_ac": "Électricité (réseau)", "nb_enfants_15": "Enfants < 15 ans", "superf": "Superficie agricole",
       "eva_toi": "Évacuation saine des excréments", "fer": "Fer électrique", "toilet": "Toilettes saines",
       "ordure": "Évacuation saine des ordures", "frigo": "Réfrigérateur", "decod": "Décodeur/antenne",
       "region_Plateaux": "Région Plateaux", "eauboi_ss": "Eau potable (saison sèche)", "volail": "Volailles",
       "cm_age": "Âge du chef de ménage", "ratio_dependance": "Ratio de dépendance", "region_Savanes": "Région Savanes",
       "region_Grand Lomé": "Région Grand Lomé", "sol": "Sol en matériaux définitifs", "petitrum": "Petits ruminants",
       "mur": "Mur en matériaux définitifs", "milieu_Urbain": "Milieu urbain", "milieu_Rural": "Milieu rural"}
R["shap"] = [{"var": lib.get(k, k), "code": k, "importance": float(v), "part": float(100 * v / imp.sum())}
             for k, v in imp.head(15).items()]

# Typologie K-means (même procédure que le notebook 03)
from sklearn.cluster import KMeans  # noqa: E402
from sklearn.impute import SimpleImputer  # noqa: E402
from sklearn.pipeline import Pipeline  # noqa: E402
from sklearn.preprocessing import StandardScaler  # noqa: E402
from utils_ehcvm import VARS_NUMERIQUES  # noqa: E402
Z = Pipeline([("i", SimpleImputer(strategy="median")), ("s", StandardScaler())]).fit_transform(X[VARS_NUMERIQUES])
grp = KMeans(2, n_init=10, random_state=SEED).fit_predict(Z)
prof = dfm.assign(g=grp).groupby("g").agg(n=("hhid", "size"), pauv=("pauvre", "mean"), taille=("hhsize", "mean"),
                                         urbain=("milieu", lambda s: (s == "Urbain").mean()), elec=("elec_ac", "mean"),
                                         tv=("tv", "mean"), tel=("part_telephone", "mean"), conso=("pcexp", "median"))
R["kmeans"] = [{"groupe": int(i), **{k: float(v) for k, v in r.items()}} for i, r in prof.iterrows()]

# ---------------------------------------------------------------- 9. Deep learning (sorties du notebook 04 exécuté)
nb = nbformat.read(PROJET / "04_deep_learning.ipynb", as_version=4)
texte = "\n".join(o.get("text", "") + o.get("data", {}).get("text/plain", "")
                  for c in nb.cells if c.cell_type == "code" for o in c.get("outputs", []))
dl = {}
for nom in ["MLPEmbeddings", "FTTransformer"]:
    m = re.search(nom + r":\s+(\d+) époques, (\d+) s, meilleure AUC validation = ([\d.]+)", texte)
    p = re.search(nom + r"\s+([\d,]+) paramètres", texte)
    dl[nom] = {"epoques": int(m.group(1)), "duree": int(m.group(2)), "auc_val": float(m.group(3)),
               "parametres": int(p.group(1).replace(",", ""))}
for lab, cle in [("MLP + embeddings (PyTorch)", "MLPEmbeddings"), ("FT-Transformer (PyTorch)", "FTTransformer")]:
    m = re.search(re.escape(lab) + r"\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", texte)
    dl[cle].update({"auc": float(m.group(1)), "f1": float(m.group(2)), "exactitude": float(m.group(3))})
R["dl"] = dl

(ICI / "resultats_article.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
print("OK : resultats_article.json et figures/logit_effets_marginaux.png")
print(json.dumps({k: R[k] for k in ["echantillon", "logit_stats", "confusion", "dl"]}, ensure_ascii=False, indent=1, default=float))
