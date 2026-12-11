"""Synthèse ML + DL : ensemble, IC bootstrap (grappes) des AUC, ciblage, figures d'attention et d'apprentissage."""
import json, sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import rankdata
from sklearn.metrics import roc_auc_score

ICI = Path(__file__).resolve().parent
FIG = ICI.parent.parent / "figures"
plt.rcParams["font.family"] = ["Book Antiqua", "DejaVu Sans"]
ml = pd.read_csv(ICI / "oof_ml.csv"); dl = pd.read_csv(ICI / "oof_dl.csv")
d = ml.merge(dl, on="hhid")
D = json.loads((ICI / "resultats_dl_avance.json").read_text(encoding="utf-8"))
M = json.loads((ICI / "resultats_ml_avance.json").read_text(encoding="utf-8"))
y, w, g = d.pauvre.values, d.poids.values, d.grappe_id.values
rg = lambda s: rankdata(s) / len(s)
d["Ensemble (LightGBM + MLP + FT-T.)"] = (rg(d["LightGBM"]) + rg(d["MLP + plongements"]) + rg(d["FT-Transformer"])) / 3
d["Ensemble (LightGBM + XGBoost)"] = (rg(d["LightGBM"]) + rg(d["XGBoost"])) / 2
MODS = ["PMT classique (MCO)", "Régression logistique", "Forêt aléatoire", "XGBoost", "LightGBM", "MLP + plongements",
        "FT-Transformer", "Ensemble (LightGBM + XGBoost)", "Ensemble (LightGBM + MLP + FT-T.)"]
FAM = {"PMT classique (MCO)": "Économétrie", "Régression logistique": "Économétrie", "Forêt aléatoire": "Arbres", "XGBoost": "Arbres",
       "LightGBM": "Arbres", "MLP + plongements": "Réseau profond", "FT-Transformer": "Réseau profond",
       "Ensemble (LightGBM + XGBoost)": "Ensemble", "Ensemble (LightGBM + MLP + FT-T.)": "Ensemble"}

# Bootstrap des grappes
rng = np.random.default_rng(42); ug = np.unique(g); idx = {k: np.where(g == k)[0] for k in ug}
B = 500; boots = {m: [] for m in MODS}; diff = []
for _ in range(B):
    s = np.concatenate([idx[k] for k in rng.choice(ug, len(ug), replace=True)])
    for m in MODS:
        boots[m].append(roc_auc_score(y[s], d[m].values[s]))
    diff.append(boots["LightGBM"][-1] - boots["Régression logistique"][-1])
couv = M["couverture"] / 100


def ciblage(score):
    o = np.argsort(-score); cw = np.cumsum(w[o]) / w.sum(); c = np.zeros(len(y), bool); c[o[cw <= couv]] = True
    return 100 * (1 - (w * c * y).sum() / (w * y).sum()), 100 * (w * c * (1 - y)).sum() / (w * c).sum()


R = {"comparaison": []}
for m in MODS:
    ex, inc = ciblage(d[m].values)
    R["comparaison"].append({"modele": m, "famille": FAM[m], "auc": roc_auc_score(y, d[m]), "auc_lo": float(np.percentile(boots[m], 2.5)),
                             "auc_hi": float(np.percentile(boots[m], 97.5)), "auc_pond": roc_auc_score(y, d[m], sample_weight=w),
                             "exclusion": ex, "inclusion": inc})
R["diff_lgbm_logit"] = {"moy": float(np.mean(diff)), "lo": float(np.percentile(diff, 2.5)), "hi": float(np.percentile(diff, 97.5)),
                        "p_unilat": float(np.mean(np.array(diff) <= 0))}
for r in R["comparaison"]:
    print(f"{r['modele']:<36} AUC={r['auc']:.4f} [{r['auc_lo']:.4f};{r['auc_hi']:.4f}] excl={r['exclusion']:.1f}")
print("Écart LightGBM − logit :", R["diff_lgbm_logit"])

# Figure : AUC et IC 95 %
cmp = pd.DataFrame(R["comparaison"]).sort_values("auc")
col = {"Économétrie": "#8C8C8C", "Arbres": "#4C72B0", "Réseau profond": "#C44E52", "Ensemble": "#55A868"}
fig, ax = plt.subplots(figsize=(8.5, 4.8))
for i, (_, r) in enumerate(cmp.iterrows()):
    ax.errorbar(r.auc, i, xerr=[[r.auc - r.auc_lo], [r.auc_hi - r.auc]], fmt="o", color=col[r.famille], capsize=4, ms=7)
    ax.text(r.auc_hi + 0.002, i, f"{r.auc:.3f}".replace(".", ","), va="center", fontsize=8.5)
ax.set_yticks(range(len(cmp))); ax.set_yticklabels(cmp.modele)
for f, c in col.items(): ax.plot([], [], "o", color=c, label=f)
ax.legend(loc="lower right", fontsize=8.5); ax.grid(axis="x", alpha=0.3)
ax.set(xlabel="AUC hors échantillon (validation par grappes) et IC à 95 % (bootstrap des grappes)",
       title="Comparaison de l'ensemble des modèles sur des plis identiques")
fig.savefig(FIG / "comparaison_modeles_ic.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# Figure : attention du FT-Transformer
lib = {"part_telephone": "Part des membres avec téléphone", "hhsize": "Taille du ménage", "tv": "Télévision", "elec_ac": "Électricité (réseau)",
       "nb_enfants_15": "Enfants < 15 ans", "superf": "Superficie agricole", "region": "Région", "milieu": "Milieu", "cm_educ": "Éducation CM",
       "cm_csp": "CSP du chef", "cm_branche": "Branche d'activité CM", "logem": "Statut d'occupation", "cm_matrimonial": "Statut matrimonial CM",
       "cm_sexe": "Sexe CM", "cm_age": "Âge CM", "ratio_dependance": "Ratio de dépendance", "frigo": "Réfrigérateur", "toilet": "Toilettes saines",
       "eauboi_ss": "Eau potable (s. sèche)", "eauboi_sp": "Eau potable (s. pluies)", "volail": "Volailles", "fer": "Fer électrique",
       "decod": "Décodeur", "sol": "Sol définitif", "mur": "Mur définitif", "toit": "Toit définitif", "ordure": "Évacuation ordures",
       "eva_toi": "Évacuation excréments", "eva_eau": "Évacuation eaux usées", "nb_ages_65": "Personnes ≥ 65 ans", "petitrum": "Petits ruminants",
       "grosrum": "Gros ruminants", "elec_ur": "Électricité (utilise réseau)", "elec_ua": "Électricité solaire/groupe", "ordin": "Ordinateur", "car": "Voiture"}
at = pd.DataFrame(D["attention"]).head(15).iloc[::-1]
fig, ax = plt.subplots(figsize=(7.5, 5))
ax.barh([lib.get(v, v) for v in at["var"]], 100 * at.poids, color="#8172B3")
ax.axvline(100 / 45, color="k", ls=":", lw=1, label="Attention uniforme (1/45)")
ax.set(xlabel="Attention moyenne du jeton [CLS] (%, dernière couche)", title="Ce que « regarde » le FT-Transformer : poids d'attention")
ax.legend(fontsize=8.5); ax.grid(axis="x", alpha=0.3)
fig.savefig(FIG / "dl_attention.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# Figure : courbes d'apprentissage (pli 1) + grille MLP
fig, axs = plt.subplots(1, 3, figsize=(15, 4.2))
for nom, h, c in [("MLP + plongements", D["courbes"]["mlp"], "#4C72B0"), ("FT-Transformer", D["courbes"]["ftt"], "#C44E52")]:
    h = np.array(h); axs[0].plot(h[:, 0], h[:, 1], color=c, label=nom); axs[1].plot(h[:, 0], h[:, 2], color=c, label=nom)
axs[0].set(title="Perte d'entraînement (pli 1)", xlabel="Époque"); axs[1].set(title="AUC de validation interne (pli 1)", xlabel="Époque")
gr = pd.DataFrame(D["mlp_grille"]); piv = gr.pivot(index="largeur", columns="dropout", values="auc_cv")
im = axs[2].imshow(piv.values, cmap="Blues", aspect="auto"); axs[2].set_xticks(range(len(piv.columns))); axs[2].set_xticklabels([f"{c:g}".replace(".", ",") for c in piv.columns])
axs[2].set_yticks(range(len(piv.index))); axs[2].set_yticklabels(piv.index)
for i in range(piv.shape[0]):
    for j in range(piv.shape[1]):
        axs[2].text(j, i, f"{piv.values[i, j]:.4f}".replace(".", ","), ha="center", va="center", fontsize=10, color="black")
axs[2].set(title="Recherche d'hyperparamètres du MLP (AUC CV)", xlabel="Taux de dropout", ylabel="Largeur des couches")
for a in axs[:2]: a.legend(); a.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(FIG / "dl_apprentissage_grille.png", dpi=300, bbox_inches="tight"); plt.close(fig)

(ICI / "resultats_synthese.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
print("OK synthèse")
