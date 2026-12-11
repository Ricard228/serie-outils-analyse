"""Outils communs aux notebooks du projet (chemins, connexion, données pour le ML)."""
from pathlib import Path

import numpy as np
import pandas as pd
from sqlalchemy import create_engine, event

PROJET = Path(__file__).resolve().parent
SOURCE_EHCVM = Path(r"D:\Bureau\AGBOBLI\Code1 AGBOBLI\Fichiers_Menage&Individus")
BASE_SQLITE = PROJET / "donnees" / "ehcvm_togo2021.db"
FIGURES = PROJET / "figures"
MODELES = PROJET / "modeles"
for _d in (BASE_SQLITE.parent, FIGURES, MODELES):
    _d.mkdir(exist_ok=True)

SEED = 42


def moteur():
    """Moteur SQLAlchemy vers la base SQLite, clés étrangères activées."""
    eng = create_engine(f"sqlite:///{BASE_SQLITE}")

    @event.listens_for(eng, "connect")
    def _fk_on(dbapi_conn, _):
        dbapi_conn.execute("PRAGMA foreign_keys = ON")

    return eng


# --- Variables utilisées pour prédire la pauvreté (aucune variable de consommation : pas de fuite)
VARS_CATEGORIELLES = ["region", "milieu", "cm_sexe", "cm_educ", "cm_csp",
                      "cm_branche", "cm_matrimonial", "logem"]
VARS_NUMERIQUES = [
    "hhsize", "cm_age", "nb_enfants_15", "nb_ages_65", "part_telephone", "ratio_dependance",
    "superf", "grosrum", "petitrum", "porc", "volail", "lapin",
    "elec_ac", "elec_ur", "elec_ua", "eauboi_ss", "eauboi_sp", "toilet", "eva_toi", "eva_eau",
    "ordure", "sol", "mur", "toit", "tv", "frigo", "ordin", "car", "cuisin", "decod", "fer",
    "sh_co_natu", "sh_co_eco", "sh_co_vio", "sh_co_oth", "sh_id_demo", "sh_id_eco",
]
CIBLE = "pauvre"


def donnees_ml():
    """Table d'analyse : une ligne par ménage, variables explicatives + cible + poids."""
    df = pd.read_sql("SELECT * FROM v_menages_complet", moteur())
    X = df[VARS_CATEGORIELLES + VARS_NUMERIQUES].copy()
    for c in VARS_CATEGORIELLES:
        X[c] = X[c].fillna("Manquant").astype("category")
    y = df[CIBLE].astype(int)
    poids = df["hhweight"] * df["hhsize"]
    return X, y, poids, df


def stats_ponderees(df, groupe, poids="poids_indiv"):
    """Indices FGT (P0, P1, P2) et consommation moyenne, pondérés, par groupe."""
    def _fgt(g):
        w = g[poids]
        ecart = np.clip((g["zref"] - g["pcexp"]) / g["zref"], 0, None)
        return pd.Series({
            "P0 incidence (%)": 100 * np.average(g["pauvre"], weights=w),
            "P1 profondeur (%)": 100 * np.average(ecart, weights=w),
            "P2 sévérité (%)": 100 * np.average(ecart ** 2, weights=w),
            "Conso./tête moy. (FCFA)": np.average(g["pcexp"], weights=w),
            "Ménages (échantillon)": len(g),
        })
    return df.groupby(groupe, observed=True).apply(_fgt, include_groups=False)
