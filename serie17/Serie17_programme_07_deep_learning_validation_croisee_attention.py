"""Apprentissage profond avancé : mêmes plis par grappes que le ML, recherche d'hyperparamètres du MLP
en validation croisée, FT-Transformer en validation croisée, poids d'attention, prédictions hors pli."""
import json, sys, time, copy, warnings
from pathlib import Path
import numpy as np
import pandas as pd
import torch, torch.nn as nn
from sklearn.model_selection import StratifiedGroupKFold, GroupShuffleSplit
from sklearn.metrics import roc_auc_score

ICI = Path(__file__).resolve().parent
PROJET = ICI.parent.parent
sys.path.insert(0, str(PROJET))
from utils_ehcvm import donnees_ml, VARS_CATEGORIELLES, VARS_NUMERIQUES, SEED  # noqa: E402
warnings.filterwarnings("ignore")
torch.set_num_threads(max(1, torch.get_num_threads()))
t0 = time.time()

X, y, poids, df = donnees_ml()
yv = y.values.astype(np.float32); grappes = df.grappe_id.values
cards = [len(X[c].cat.categories) + 1 for c in VARS_CATEGORIELLES]
XC = np.stack([X[c].cat.codes.to_numpy() + 1 for c in VARS_CATEGORIELLES], 1)
XN_brut = X[VARS_NUMERIQUES].astype(float)
plis = list(StratifiedGroupKFold(5, shuffle=True, random_state=SEED).split(X, yv, groups=grappes))


class MLP(nn.Module):
    def __init__(self, largeur=128, dropout=0.25):
        super().__init__()
        self.emb = nn.ModuleList([nn.Embedding(c, min(16, (c + 1) // 2)) for c in cards])
        d = sum(e.embedding_dim for e in self.emb) + len(VARS_NUMERIQUES)
        b = lambda i, o: nn.Sequential(nn.Linear(i, o), nn.BatchNorm1d(o), nn.SiLU(), nn.Dropout(dropout))
        self.net = nn.Sequential(b(d, largeur), b(largeur, largeur), b(largeur, largeur // 2), nn.Linear(largeur // 2, 1))
    def forward(self, xc, xn):
        return self.net(torch.cat([e(xc[:, i]) for i, e in enumerate(self.emb)] + [xn], 1)).squeeze(1)


class FTT(nn.Module):
    def __init__(self, d=32, couches=2, tetes=4, dropout=0.15):
        super().__init__()
        n = len(VARS_NUMERIQUES)
        self.emb = nn.ModuleList([nn.Embedding(c, d) for c in cards])
        self.w = nn.Parameter(torch.randn(n, d) * 0.02); self.b = nn.Parameter(torch.zeros(n, d))
        self.cls = nn.Parameter(torch.zeros(1, 1, d))
        lay = nn.TransformerEncoderLayer(d, tetes, 2 * d, dropout, activation="gelu", batch_first=True, norm_first=True)
        self.enc = nn.TransformerEncoder(lay, couches, enable_nested_tensor=False)
        self.head = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 1))
    def jetons(self, xc, xn):
        tc = torch.stack([e(xc[:, i]) for i, e in enumerate(self.emb)], 1)
        tn = xn.unsqueeze(-1) * self.w + self.b
        return torch.cat([self.cls.expand(len(xn), -1, -1), tc, tn], 1)
    def forward(self, xc, xn):
        return self.head(self.enc(self.jetons(xc, xn))[:, 0]).squeeze(1)
    @torch.no_grad()
    def attention_cls(self, xc, xn):
        """Attention moyenne du jeton [CLS] vers chaque variable, dernière couche."""
        z = self.jetons(xc, xn)
        for k, L in enumerate(self.enc.layers):
            h = L.norm1(z)
            a, wts = L.self_attn(h, h, h, need_weights=True, average_attn_weights=True)
            z = z + L.dropout1(a); z = z + L._ff_block(L.norm2(z))
        return wts[:, 0, 1:].mean(0).numpy()


def tenseurs(idx, med, mu, sd):
    xn = ((XN_brut.iloc[idx].fillna(med) - mu) / sd).clip(-5, 5).to_numpy(np.float32)
    return torch.tensor(XC[idx], dtype=torch.long), torch.tensor(xn), torch.tensor(yv[idx])


@torch.no_grad()
def predire(m, D):
    m.eval(); return torch.cat([torch.sigmoid(m(D[0][i:i + 2048], D[1][i:i + 2048])) for i in range(0, len(D[2]), 2048)]).numpy()


def entrainer(m, Dtr, Dva, ep=80, lr=3e-3, wd=1e-4, lot=256, patience=12):
    torch.manual_seed(SEED)
    pw = (Dtr[2] == 0).sum() / (Dtr[2] == 1).sum()
    perte = nn.BCEWithLogitsLoss(pos_weight=pw.clone().detach())
    opt = torch.optim.AdamW(m.parameters(), lr=lr, weight_decay=wd)
    pas = int(np.ceil(len(Dtr[2]) / lot)); sch = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=ep * pas)
    best, best_auc, att, hist = None, 0, 0, []
    for e in range(ep):
        m.train(); idx = torch.randperm(len(Dtr[2])); tot = 0
        for i in range(0, len(idx), lot):
            b = idx[i:i + lot]
            if len(b) < 2: sch.step(); continue
            opt.zero_grad(); l = perte(m(Dtr[0][b], Dtr[1][b]), Dtr[2][b]); l.backward()
            nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step(); sch.step(); tot += l.item() * len(b)
        auc = roc_auc_score(Dva[2].numpy(), predire(m, Dva)); hist.append((e + 1, tot / len(idx), auc))
        if auc > best_auc: best_auc, best, att = auc, copy.deepcopy(m.state_dict()), 0
        else:
            att += 1
            if att >= patience: break
    m.load_state_dict(best)
    return m, hist, best_auc


def cv(fabrique, **kw):
    p = np.zeros(len(yv)); infos = []
    for k, (tr, te) in enumerate(plis):
        gss = GroupShuffleSplit(1, test_size=0.15, random_state=SEED)
        itr, iva = next(gss.split(tr, groups=grappes[tr])); itr, iva = tr[itr], tr[iva]
        med = XN_brut.iloc[itr].median(); mu = XN_brut.iloc[itr].fillna(med).mean(); sd = XN_brut.iloc[itr].fillna(med).std().replace(0, 1)
        Dtr, Dva, Dte = tenseurs(itr, med, mu, sd), tenseurs(iva, med, mu, sd), tenseurs(te, med, mu, sd)
        t = time.time(); m, hist, bva = entrainer(fabrique(), Dtr, Dva, **kw)
        p[te] = predire(m, Dte)
        infos.append({"pli": k + 1, "epoques": len(hist), "duree": time.time() - t, "auc_val": bva,
                      "auc_test": roc_auc_score(yv[te], p[te]), "hist": hist, "modele": m, "Dte": Dte})
    return p, infos


R = {"mlp_grille": []}
meilleur, p_mlp, inf_mlp = None, None, None
for larg in [64, 128, 256]:
    for dro in [0.1, 0.3]:
        p, inf = cv(lambda: MLP(larg, dro), ep=80, lr=3e-3)
        auc = roc_auc_score(yv, p)
        R["mlp_grille"].append({"largeur": larg, "dropout": dro, "auc_cv": auc, "auc_sd": float(np.std([i["auc_test"] for i in inf])),
                                "duree": float(sum(i["duree"] for i in inf))})
        print(f"MLP largeur={larg} dropout={dro} : AUC CV={auc:.4f}  ({time.time()-t0:.0f}s)", flush=True)
        if meilleur is None or auc > meilleur[0]:
            meilleur, p_mlp, inf_mlp = (auc, larg, dro), p, inf
R["mlp_best"] = {"largeur": meilleur[1], "dropout": meilleur[2], "auc_cv": meilleur[0],
                 "parametres": sum(q.numel() for q in MLP(meilleur[1], meilleur[2]).parameters()),
                 "epoques_moy": float(np.mean([i["epoques"] for i in inf_mlp]))}

p_ftt, inf_ftt = cv(lambda: FTT(32, 2, 4, 0.15), ep=50, lr=1e-3, wd=1e-5, patience=10)
R["ftt"] = {"auc_cv": roc_auc_score(yv, p_ftt), "auc_sd": float(np.std([i["auc_test"] for i in inf_ftt])),
            "parametres": sum(q.numel() for q in FTT().parameters()), "duree": float(sum(i["duree"] for i in inf_ftt)),
            "epoques_moy": float(np.mean([i["epoques"] for i in inf_ftt]))}
print(f"FT-Transformer : AUC CV={R['ftt']['auc_cv']:.4f} ({time.time()-t0:.0f}s)", flush=True)

# Attention [CLS] (moyenne des 5 modèles sur leurs plis de test)
att = np.mean([i["modele"].attention_cls(i["Dte"][0], i["Dte"][1]) for i in inf_ftt], 0)
R["attention"] = sorted([{"var": v, "poids": float(a)} for v, a in zip(VARS_CATEGORIELLES + VARS_NUMERIQUES, att)], key=lambda r: -r["poids"])
R["courbes"] = {"mlp": inf_mlp[0]["hist"], "ftt": inf_ftt[0]["hist"]}
R["plis"] = {"mlp": [{k: v for k, v in i.items() if k in ("pli", "epoques", "duree", "auc_val", "auc_test")} for i in inf_mlp],
             "ftt": [{k: v for k, v in i.items() if k in ("pli", "epoques", "duree", "auc_val", "auc_test")} for i in inf_ftt]}
pd.DataFrame({"hhid": df.hhid, "MLP + plongements": p_mlp, "FT-Transformer": p_ftt}).to_csv(ICI / "oof_dl.csv", index=False)
(ICI / "resultats_dl_avance.json").write_text(json.dumps(R, ensure_ascii=False, indent=1, default=float), encoding="utf-8")
print(f"OK dl_avance en {time.time()-t0:.0f}s")
