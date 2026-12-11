"""Apprentissage automatique avancé : validation par grappes, transférabilité régionale, pondérations,
PMT robuste, ciblage à couverture fixe, calibration, bootstrap, SHAP de dépendance."""
import json, sys, time, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import StratifiedKFold, StratifiedGroupKFold, RandomizedSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, brier_score_loss, average_precision_score, precision_recall_curve, roc_curve
from sklearn.calibration import calibration_curve
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
import shap

ICI = Path(__file__).resolve().parent
PROJET = ICI.parent.parent
sys.path.insert(0, str(PROJET))
from utils_ehcvm import donnees_ml, VARS_CATEGORIELLES, VARS_NUMERIQUES, FIGURES, MODELES, SEED  # noqa: E402
warnings.filterwarnings("ignore")
plt.rcParams["font.family"] = "Book Antiqua"
t0 = time.time()

X, y, poids, df = donnees_ml()
grappes = df["grappe_id"].values
regions = df["region"].values
w = poids.values / poids.mean()
yv = y.values
log_pcexp = np.log(df["pcexp"].values)
log_z = np.log(df["zref"].iloc[0])
MANIPULABLES = ["part_telephone", "tv", "frigo", "ordin", "car", "cuisin", "decod", "fer"]


def prep(cat, num):
    return ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=20), cat),
                              ("num", Pipeline([("i", SimpleImputer(strategy="median")), ("s", StandardScaler())]), num)])


ratio = (yv == 0).sum() / (yv == 1).sum()
def modeles(cat=VARS_CATEGORIELLES, num=VARS_NUMERIQUES, lgbm_params=None):
    lp = dict(n_estimators=200, learning_rate=0.05, num_leaves=15, min_child_samples=10, reg_lambda=0,
              colsample_bytree=0.6, subsample=0.8, subsample_freq=1)
    lp.update(lgbm_params or {})
    return {
        "PMT classique (MCO)": Pipeline([("p", prep(cat, num)), ("m", LinearRegression())]),
        "Régression logistique": Pipeline([("p", prep(cat, num)), ("m", LogisticRegression(max_iter=3000, C=0.5, class_weight="balanced"))]),
        "Forêt aléatoire": Pipeline([("p", prep(cat, num)), ("m", RandomForestClassifier(n_estimators=400, min_samples_leaf=3, class_weight="balanced", n_jobs=-1, random_state=SEED))]),
        "XGBoost": Pipeline([("p", prep(cat, num)), ("m", XGBClassifier(n_estimators=400, learning_rate=0.05, max_depth=4, subsample=0.8, colsample_bytree=0.8, scale_pos_weight=ratio, n_jobs=-1, random_state=SEED, eval_metric="auc"))]),
        "LightGBM": Pipeline([("p", prep(cat, num)), ("m", LGBMClassifier(class_weight="balanced", verbose=-1, random_state=SEED, **lp))]),
    }


def oof(modele, nom, Xd, splits, poids_fit=None):
    """Prédictions hors pli. Pour le PMT-MCO : score = −log(consommation prédite)."""
    p = np.zeros(len(Xd))
    for tr, te in splits:
        if nom.startswith("PMT"):
            modele.fit(Xd.iloc[tr], log_pcexp[tr]); p[te] = -(modele.predict(Xd.iloc[te]) - log_z)
        else:
            kw = {"m__sample_weight": poids_fit[tr]} if poids_fit is not None else {}
            modele.fit(Xd.iloc[tr], yv[tr], **kw); p[te] = modele.predict_proba(Xd.iloc[te])[:, 1]
    return p


sk_rand = list(StratifiedKFold(5, shuffle=True, random_state=SEED).split(X, yv))
sk_grp = list(StratifiedGroupKFold(5, shuffle=True, random_state=SEED).split(X, yv, groups=grappes))
R = {}

# ---- 1. Optimisation de LightGBM avec validation par grappes
espace = {"m__n_estimators": [150, 250, 400, 600], "m__learning_rate": [0.02, 0.03, 0.05, 0.08],
          "m__num_leaves": [7, 15, 31], "m__min_child_samples": [10, 20, 40, 80], "m__reg_lambda": [0, 1, 5, 10],
          "m__colsample_bytree": [0.5, 0.7, 0.9], "m__subsample": [0.7, 0.85, 1.0]}
rs = RandomizedSearchCV(Pipeline([("p", prep(VARS_CATEGORIELLES, VARS_NUMERIQUES)),
                                  ("m", LGBMClassifier(class_weight="balanced", subsample_freq=1, verbose=-1, random_state=SEED))]),
                        espace, n_iter=25, scoring="roc_auc", cv=sk_grp, random_state=SEED, n_jobs=1)
rs.fit(X, yv)
best = {k.replace("m__", ""): v for k, v in rs.best_params_.items()}
R["lgbm_best"] = best; R["lgbm_best_cv"] = float(rs.best_score_)
print("LightGBM optimisé (CV grappes) :", best, round(rs.best_score_, 4), f"{time.time()-t0:.0f}s")

# ---- 2. Comparaison validation aléatoire vs par grappes, non pondérée et pondérée
res, OOF = [], {}
for nom, m in modeles(lgbm_params=best).items():
    p_r = oof(m, nom, X, sk_rand); p_g = oof(m, nom, X, sk_grp)
    OOF[nom] = p_g
    aucs_pli = [roc_auc_score(yv[te], p_g[te]) for _, te in sk_grp]
    res.append({"modele": nom, "auc_aleatoire": roc_auc_score(yv, p_r), "auc_grappes": roc_auc_score(yv, p_g),
                "auc_grappes_sd": float(np.std(aucs_pli)), "auc_grappes_pond": roc_auc_score(yv, p_g, sample_weight=w),
                "ap": average_precision_score(yv, p_g),
                "brier": brier_score_loss(yv, p_g) if not nom.startswith("PMT") else None})
    print(f"  {nom:<24} AUC aléatoire={res[-1]['auc_aleatoire']:.4f}  grappes={res[-1]['auc_grappes']:.4f}")
R["validation"] = res

# LightGBM entraîné avec les pondérations de sondage
m_w = modeles(lgbm_params=best)["LightGBM"]
p_w = oof(m_w, "LightGBM", X, sk_grp, poids_fit=w)
OOF["LightGBM pondéré"] = p_w
R["lgbm_pondere"] = {"auc_grappes": roc_auc_score(yv, p_w), "auc_grappes_pond": roc_auc_score(yv, p_w, sample_weight=w)}

# ---- 3. PMT robuste : sans variables manipulables
num_rob = [v for v in VARS_NUMERIQUES if v not in MANIPULABLES]
rob = []
for nom in ["Régression logistique", "LightGBM"]:
    m = modeles(num=num_rob, lgbm_params=best)[nom]
    p = oof(m, nom, X, sk_grp); OOF[nom + " (robuste)"] = p
    rob.append({"modele": nom, "auc_complet": roc_auc_score(yv, OOF[nom]), "auc_robuste": roc_auc_score(yv, p)})
R["pmt_robuste"] = rob; R["manipulables"] = MANIPULABLES

# ---- 4. Transférabilité géographique : une région laissée de côté
loro = []
for reg in ["Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"]:
    tr, te = np.where(regions != reg)[0], np.where(regions == reg)[0]
    m = modeles(lgbm_params=best)["LightGBM"]; m.fit(X.iloc[tr], yv[tr]); p = m.predict_proba(X.iloc[te])[:, 1]
    ml = modeles()["Régression logistique"]; ml.fit(X.iloc[tr], yv[tr]); pl = ml.predict_proba(X.iloc[te])[:, 1]
    loro.append({"region": reg, "n": int(len(te)), "auc_lgbm": roc_auc_score(yv[te], p), "auc_logit": roc_auc_score(yv[te], pl),
                 "p0_obs": 100 * np.average(yv[te], weights=w[te]), "p0_pred": 100 * np.average(p >= 0.5, weights=w[te])})
R["loro"] = loro

# ---- 5. Ciblage à couverture fixe (= taux de pauvreté national pondéré), erreurs pondérées
couv = np.average(yv, weights=w)
def ciblage(score, couverture=couv, masque=None):
    s, yy, ww = score, yv, w
    if masque is not None:
        s, yy, ww = s[masque], yy[masque], ww[masque]
    o = np.argsort(-s); cw = np.cumsum(ww[o]) / ww.sum()
    cible = np.zeros(len(s), bool); cible[o[cw <= couverture]] = True
    excl = 1 - (ww * cible * yy).sum() / (ww * yy).sum()
    incl = (ww * cible * (1 - yy)).sum() / max((ww * cible).sum(), 1e-9)
    return 100 * excl, 100 * incl
R["couverture"] = 100 * couv
R["ciblage"] = [{"modele": k, "exclusion": ciblage(v)[0], "inclusion": ciblage(v)[1]} for k, v in OOF.items()]
# erreurs par région (LightGBM, couverture nationale appliquée au classement national)
o = np.argsort(-OOF["LightGBM"]); cw = np.cumsum(w[o]) / w.sum(); cible = np.zeros(len(yv), bool); cible[o[cw <= couv]] = True
R["ciblage_region"] = []
for reg in ["Grand Lomé", "Maritime", "Plateaux", "Centrale", "Kara", "Savanes"]:
    mk = regions == reg
    R["ciblage_region"].append({"region": reg,
        "exclusion": 100 * (1 - (w[mk] * cible[mk] * yv[mk]).sum() / (w[mk] * yv[mk]).sum()),
        "taux_cible": 100 * np.average(cible[mk], weights=w[mk]), "p0": 100 * np.average(yv[mk], weights=w[mk])})

# Courbes de ciblage (erreur d'exclusion selon la couverture)
fig, ax = plt.subplots(figsize=(7, 4.6))
cs = np.linspace(0.1, 0.9, 33)
for nom, col in [("PMT classique (MCO)", "#8C8C8C"), ("Régression logistique", "#4C72B0"), ("XGBoost", "#55A868"), ("LightGBM", "#C44E52")]:
    ax.plot(100 * cs, [ciblage(OOF[nom], c)[0] for c in cs], label=nom, color=col, lw=1.8)
ax.axvline(100 * couv, color="black", ls=":", lw=1); ax.text(100 * couv + 1.5, 55, "Couverture = taux\nde pauvreté (43,8 %)", fontsize=8.5)
ax.set(xlabel="Part de la population ciblée (%)", ylabel="Erreur d'exclusion (% des pauvres non ciblés)",
       title="Courbes de ciblage : erreur d'exclusion selon la couverture du programme")
ax.legend(); ax.grid(alpha=0.3)
fig.savefig(FIGURES / "ml_courbes_ciblage.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# ---- 6. Calibration, précision-rappel, ROC (validation par grappes)
fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
for nom, col in [("Régression logistique", "#4C72B0"), ("Forêt aléatoire", "#DD8452"), ("XGBoost", "#55A868"), ("LightGBM", "#C44E52")]:
    fpr, tpr, _ = roc_curve(yv, OOF[nom]); axs[0].plot(fpr, tpr, color=col, label=f"{nom} ({roc_auc_score(yv, OOF[nom]):.3f})".replace(".", ","))
    pr, rc, _ = precision_recall_curve(yv, OOF[nom]); axs[1].plot(rc, pr, color=col, label=f"{nom} (PM = {average_precision_score(yv, OOF[nom]):.3f})".replace(".", ","))
    fp, mp = calibration_curve(yv, OOF[nom], n_bins=10, strategy="quantile"); axs[2].plot(mp, fp, "o-", color=col, ms=4, label=f"{nom} (Brier = {brier_score_loss(yv, OOF[nom]):.3f})".replace(".", ","))
axs[0].plot([0, 1], [0, 1], "k:"); axs[0].set(xlabel="Taux de faux positifs", ylabel="Taux de vrais positifs", title="Courbes ROC (CV par grappes)")
axs[1].axhline(yv.mean(), color="k", ls=":"); axs[1].set(xlabel="Rappel", ylabel="Précision", title="Courbes précision-rappel")
axs[2].plot([0, 1], [0, 1], "k:"); axs[2].set(xlabel="Probabilité prédite", ylabel="Fréquence observée", title="Diagrammes de fiabilité (calibration)")
for a in axs: a.legend(fontsize=7.5, loc="lower right" if a is not axs[1] else "lower left"); a.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(FIGURES / "ml_roc_pr_calibration.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# Validation aléatoire vs grappes : figure
vd = pd.DataFrame(res).set_index("modele")
fig, ax = plt.subplots(figsize=(7.5, 4))
xx = np.arange(len(vd)); ax.bar(xx - 0.2, vd.auc_aleatoire, 0.4, label="Validation aléatoire", color="#B0C4DE")
ax.bar(xx + 0.2, vd.auc_grappes, 0.4, yerr=vd.auc_grappes_sd, capsize=3, label="Validation par grappes (± é.-t. entre plis)", color="#2E5496")
ax.set_xticks(xx); ax.set_xticklabels([n.replace(" (MCO)", "\n(MCO)").replace("Régression ", "Régression\n") for n in vd.index], fontsize=8.5)
ax.set_ylim(0.78, 0.89); ax.set_ylabel("AUC hors échantillon"); ax.legend(fontsize=8.5)
ax.set_title("Performance prédictive selon le schéma de validation")
fig.savefig(FIGURES / "ml_validation_grappes.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# ---- 7. SHAP de dépendance (LightGBM optimisé ajusté sur tout l'échantillon)
mf = modeles(lgbm_params=best)["LightGBM"]; mf.fit(X, yv)
Xt = mf.named_steps["p"].transform(X); Xt = Xt.toarray() if hasattr(Xt, "toarray") else Xt
noms = [n.replace("cat__", "").replace("num__", "") for n in mf.named_steps["p"].get_feature_names_out()]
sv = shap.TreeExplainer(mf.named_steps["m"]).shap_values(Xt); sv = sv[1] if isinstance(sv, list) else sv
brut = X[VARS_NUMERIQUES]
fig, axs = plt.subplots(2, 2, figsize=(11, 8))
for a, (v, lab) in zip(axs.ravel(), [("part_telephone", "Part des membres avec téléphone"), ("hhsize", "Taille du ménage"),
                                     ("superf", "Superficie agricole (ha)"), ("cm_age", "Âge du chef de ménage")]):
    j = noms.index(v); xv = brut[v].values
    a.scatter(xv, sv[:, j], s=5, alpha=0.35, c=sv[:, j], cmap="coolwarm")
    a.axhline(0, color="k", lw=0.8); a.set(xlabel=lab, ylabel="Valeur SHAP (log-odds)")
    if v == "superf": a.set_xscale("symlog"); a.set_xlim(0, 200)
    a.grid(alpha=0.3)
fig.suptitle("Effets non linéaires : graphiques de dépendance SHAP (LightGBM optimisé)", fontsize=13)
fig.tight_layout(); fig.savefig(FIGURES / "ml_shap_dependance.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# Sauvegardes
pd.DataFrame({"hhid": df.hhid, "grappe_id": grappes, "region": regions, "pauvre": yv, "poids": w, **OOF}).to_csv(ICI / "oof_ml.csv", index=False)
(ICI / "plis_grappes.json").write_text(json.dumps([[tr.tolist(), te.tolist()] for tr, te in sk_grp]), encoding="utf-8")
(ICI / "resultats_ml_avance.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
print(f"OK ml_avance en {time.time()-t0:.0f}s")

