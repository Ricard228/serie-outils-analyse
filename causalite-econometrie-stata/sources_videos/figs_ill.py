# -*- coding: utf-8 -*-
"""Figures d'illustration (simulations Python, PAS des sorties Stata) pour les episodes 15 a 30."""
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import minimize
from scipy.stats import norm
plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 12, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.grid': True, 'grid.alpha': .25})
B, R, G, K = '#1f4e79', '#c0392b', '#2e7d32', '#444444'
OUT = '/home/claude/video/img/'
NOTE = "Illustration simulée (Python), non issue de Stata"
def save(fig, name, note=True):
    if note: fig.text(0.995, -0.035, NOTE, ha='right', va='top', fontsize=9, color='#777777', style='italic')
    fig.savefig(OUT + name, dpi=160, bbox_inches='tight', facecolor='white'); plt.close(fig)

# ---------- effets fixes
rng = np.random.default_rng(1)
fig, ax = plt.subplots(figsize=(7, 4.3))
cols = [B, R, G, '#8e44ad']
X = []; Y = []
for k, c in enumerate(cols):
    a = 2 + 2.2 * k
    x = a + rng.uniform(-1.2, 1.2, 9); y = 20 + 6 * a - 2.0 * (x - a) + rng.normal(0, .8, 9)
    ax.scatter(x, y, color=c, s=28, zorder=3); xs = np.linspace(x.min(), x.max(), 2)
    ax.plot(xs, 20 + 6 * a - 2.0 * (xs - a), color=c, lw=2); X += list(x); Y += list(y)
b = np.polyfit(X, Y, 1); xs = np.linspace(min(X), max(X), 2)
ax.plot(xs, np.polyval(b, xs), color=K, lw=2, ls='--', label='Régression empilée (biaisée)')
ax.plot([], [], color=B, lw=2, label='Pentes intra-unité (effets fixes)')
ax.set_xlabel('Variable explicative'); ax.set_ylabel('Résultat'); ax.legend(frameon=False, loc='upper left')
ax.set_title('Quatre unités, quatre niveaux propres', fontsize=12)
save(fig, 'ill_fe.png')

# ---------- selection de Heckman
rng = np.random.default_rng(2)
n = 700; x = rng.uniform(0, 10, n); u = rng.normal(0, 1, n); e = 0.7 * u + rng.normal(0, .7, n)
y = 4 + 0.30 * x + e; s = (-1.2 + 0.18 * x + u) > 0
fig, ax = plt.subplots(figsize=(7, 4.3))
ax.scatter(x[~s], y[~s], s=10, color='#bbbbbb', label='Non observés (non sélectionnés)')
ax.scatter(x[s], y[s], s=12, color=B, label='Observés')
xs = np.array([0, 10]); ax.plot(xs, 4 + 0.30 * xs, color=G, lw=2.5, label='Relation vraie')
b = np.polyfit(x[s], y[s], 1); ax.plot(xs, np.polyval(b, xs), color=R, lw=2.5, ls='--', label='Régression sur les seuls observés')
ax.set_xlabel('Variable explicative'); ax.set_ylabel('Résultat'); ax.legend(frameon=False, fontsize=10)
save(fig, 'ill_heckman.png')

# ---------- MTE (schema analytique)
u = np.linspace(0.02, 0.98, 100); mte = 600 - 400 * u
fig, ax = plt.subplots(figsize=(7, 4.3))
ax.plot(u, mte, color=B, lw=3, label='MTE(u)')
for v, lab, c in [(600 - 400 * 0.30, 'ATT', G), (400, 'ATE', K), (600 - 400 * 0.72, 'ATUT', R)]:
    ax.axhline(v, color=c, ls='--', lw=1.5); ax.text(0.985, v + 8, lab, color=c, ha='right', fontsize=11)
ax.set_xlabel("Résistance inobservée au traitement u (0 : adopte très facilement ; 1 : très réticent)")
ax.set_ylabel('Effet marginal du traitement'); ax.set_xlim(0, 1)
ax.set_title("Schéma de principe : l'effet décroît avec la résistance", fontsize=12)
save(fig, 'ill_mte.png', note=False)

# ---------- RKD
rng = np.random.default_rng(3)
v = rng.uniform(-2, 2, 1500); b_ = np.where(v < 0, 50 * (v + 2), 100.0); y = 1200 + 30 * v + 1.5 * b_ + rng.normal(0, 60, 1500)
fig, axs = plt.subplots(1, 2, figsize=(10, 4))
vs = np.linspace(-2, 2, 200); axs[0].plot(vs, np.where(vs < 0, 50 * (vs + 2), 100.0), color=B, lw=3)
axs[0].axvline(0, color=K, ls=':'); axs[0].set_title('(a) Règle : la subvention plafonne au seuil', fontsize=11)
axs[0].set_xlabel('Variable de classement (écart au seuil)'); axs[0].set_ylabel('Subvention')
bins = np.linspace(-2, 2, 41); mid = (bins[:-1] + bins[1:]) / 2; m = [y[(v >= a) & (v < c)].mean() for a, c in zip(bins[:-1], bins[1:])]
axs[1].scatter(mid, m, s=18, color='#777777')
for sgn in (-1, 1):
    k = (v * sgn > 0); p = np.polyfit(v[k], y[k], 1); xx = np.linspace(0, 2 * sgn, 2); axs[1].plot(xx, np.polyval(p, xx), color=R, lw=2.5)
axs[1].axvline(0, color=K, ls=':'); axs[1].set_title('(b) Résultat : pas de saut, mais une cassure de pente', fontsize=11)
axs[1].set_xlabel('Variable de classement (écart au seuil)'); axs[1].set_ylabel('Résultat')
fig.tight_layout(); save(fig, 'ill_rkd.png')

# ---------- CiC
rng = np.random.default_rng(4)
def sim(tr, post, n=4000):
    u = rng.normal(0, 1, n) + 0.5 * tr
    return np.exp(6 + 0.4 * u + 0.2 * post * (1 + 0.5 * u))
y00, y01, y10 = sim(0, 0), sim(0, 1), sim(1, 0)
cf = np.quantile(y01, np.searchsorted(np.sort(y00), y10) / len(y00)).clip(max=np.quantile(y01, .999))
fig, ax = plt.subplots(figsize=(7.4, 4.4))
for d, lab, c, ls in [(y00, 'Témoins, avant', '#7f8c8d', '-'), (y01, 'Témoins, après', K, '-'), (y10, 'Traités, avant', '#6fa8dc', '-'), (cf, 'Traités, après : contrefactuel reconstruit', B, '--')]:
    xs = np.sort(d); ax.plot(xs, np.arange(1, len(xs) + 1) / len(xs), color=c, lw=2.4, ls=ls, label=lab)
ax.set_xlim(100, 1500); ax.set_xlabel('Résultat'); ax.set_ylabel('Fonction de répartition'); ax.legend(frameon=False, fontsize=10, loc='lower right')
ax.set_title("Même rang parmi les témoins avant, même rang parmi les témoins après", fontsize=11)
save(fig, 'ill_cic.png')

# ---------- etude d'evenement : TWFE dynamique, IW (Sun-Abraham), imputation (BJS)
rng = np.random.default_rng(5)
N, years = 300, np.arange(2015, 2025)
coh = np.r_[np.zeros(120), np.full(60, 2018), np.full(60, 2020), np.full(60, 2022)].astype(int)
par = {2018: (100, 40), 2020: (20, 0), 2022: (10, 0)}
alpha = rng.normal(0, 60, N) + 40 * (coh > 0)
rows = []
for i in range(N):
    for t in years:
        g = coh[i]; D = int(g > 0 and t >= g); te = (par[g][0] + par[g][1] * (t - g)) if D else 0.0
        rows.append((i, t, g, D, t - g if g > 0 else -99, 1000 + alpha[i] + 10 * (t - 2015) + rng.normal(0, 35) + te, te))
A = np.array(rows); I, Tt, Gc, Dd, Rel, Yy, TE = [A[:, k] for k in range(7)]
def dummies(v): 
    lv = np.unique(v); return (v[:, None] == lv[None, :]).astype(float), lv
Di, _ = dummies(I); Dt, _ = dummies(Tt); FE = np.c_[Di, Dt[:, 1:]]
es = [e for e in range(-4, 6) if e != -1]
# TWFE dynamique (leads/lags communs ; les autres periodes relatives sont regroupees)
Xd = np.c_[[(Rel == e).astype(float) for e in es]].T; Xo = np.c_[((Rel < -4) & (Rel > -99)).astype(float), (Rel > 5).astype(float)]
Xo = Xo[:, Xo.sum(0) > 0]; bt = np.linalg.lstsq(np.c_[Xd, Xo, FE], Yy, rcond=None)[0][:len(es)]
# IW : interactions cohorte x periode relative, puis moyenne ponderee par les parts de cohortes
cols = []; keys = []
for g in (2018, 2020, 2022):
    for e in range(-7, 7):
        m = (Gc == g) & (Rel == e)
        if e != -1 and m.any(): cols.append(m.astype(float)); keys.append((g, e))
bi = np.linalg.lstsq(np.c_[np.array(cols).T, FE], Yy, rcond=None)[0][:len(keys)]
iw = []; tru = []
for e in es:
    gs = [g for (g, ee) in keys if ee == e]; w = np.array([60.0] * len(gs)); w /= w.sum()
    iw.append(sum(wk * bi[keys.index((g, e))] for wk, g in zip(w, gs)))
    tru.append(sum(wk * ((par[g][0] + par[g][1] * e) if e >= 0 else 0.0) for wk, g in zip(w, gs)))
# imputation : modele a effets fixes ajuste sur les observations non traitees
u0 = Dd == 0; b0 = np.linalg.lstsq(FE[u0], Yy[u0], rcond=None)[0]; tau = Yy - FE @ b0
imp = [tau[(Dd == 1) & (Rel == e)].mean() for e in range(0, 6)]
fig, ax = plt.subplots(figsize=(7.6, 4.5))
ax.plot(es, tru, color=K, lw=2.2, ls='--', label='Effet vrai (moyenne des cohortes)')
ax.plot(es, bt, 's', color=R, ms=7, label='Doubles effets fixes dynamiques')
ax.plot(es, iw, 'o', color=B, ms=7, label='Estimateur pondéré par interactions (Sun et Abraham)')
ax.plot(range(0, 6), imp, '^', color=G, ms=7, label='Imputation (Borusyak, Jaravel et Spiess)')
ax.axvline(-0.5, color='#999999', ls=':'); ax.axhline(0, color='#999999', lw=.8)
ax.set_xlabel('Périodes écoulées depuis le traitement'); ax.set_ylabel('Effet estimé'); ax.legend(frameon=False, fontsize=9.5, loc='upper left')
ax.set_title('Trois cohortes aux effets très différents (300 unités, 10 années)', fontsize=11)
save(fig, 'ill_event.png')
print('event', np.round(tru, 1), np.round(bt, 1), np.round(iw, 1), np.round(imp, 1))

# ---------- controle synthetique augmente
rng = np.random.default_rng(7)
J, T0, T1 = 25, 15, 10; T = T0 + T1
f = np.c_[np.linspace(0, 1, T) * 20, np.sin(np.linspace(0, 3, T)) * 8]
lam = np.c_[rng.uniform(0.2, 1.0, J), rng.uniform(0, 1, J)]; lam1 = np.array([1.35, 0.5])
Y0 = 50 + lam @ f.T + rng.normal(0, 1.0, (J, T)); y1n = 50 + lam1 @ f.T + rng.normal(0, 1.0, T)
y1 = y1n.copy(); y1[T0:] -= np.linspace(2, 9, T1)
Xp = Y0[:, :T0]; x1 = y1[:T0]
res = minimize(lambda w: ((x1 - w @ Xp) ** 2).sum(), np.full(J, 1 / J), method='SLSQP', bounds=[(0, 1)] * J,
               constraints={'type': 'eq', 'fun': lambda w: w.sum() - 1}, options={'maxiter': 500, 'ftol': 1e-10})
w = res.x; sc = w @ Y0
Xc = Xp - Xp.mean(0); lamr = 1.0 * np.trace(Xc.T @ Xc) / T0 * 0.05
beta = np.linalg.solve(Xc.T @ Xc + lamr * np.eye(T0), Xc.T @ (Y0 - Y0.mean(0)))
asc = sc + (x1 - w @ Xp) @ beta
fig, ax = plt.subplots(figsize=(7.4, 4.4)); tt = np.arange(T) - T0
ax.plot(tt, y1, color=K, lw=2.6, label='Unité traitée (observée)')
ax.plot(tt, y1n, color=G, lw=1.8, ls=':', label='Sa trajectoire sans traitement (connue ici)')
ax.plot(tt, sc, color=R, lw=2.2, ls='--', label='Contrôle synthétique classique')
ax.plot(tt, asc, color=B, lw=2.2, label='Contrôle synthétique augmenté')
ax.axvline(-0.5, color='#999999', ls=':'); ax.set_xlabel('Périodes par rapport au traitement'); ax.set_ylabel('Résultat')
ax.legend(frameon=False, fontsize=9.5); ax.set_title("Unité traitée hors de l'enveloppe des témoins : l'ajustement classique décroche", fontsize=10.5)
save(fig, 'ill_ascm.png')
print('ascm pre-rmse', np.sqrt(((y1 - sc)[:T0] ** 2).mean()).round(2), np.sqrt(((y1 - asc)[:T0] ** 2).mean()).round(2),
      'post bias', (sc - y1n)[T0:].mean().round(2), (asc - y1n)[T0:].mean().round(2))

# ---------- completion de matrices (schema)
rng = np.random.default_rng(8)
n, t = 12, 10; M = rng.normal(0, 1, (n, 1)) @ rng.normal(0, 1, (1, t)) + rng.normal(0, .3, (n, t)) + np.linspace(0, 2, t)
start = [None] * 5 + [6, 6, 7, 7, 8, 8, 5]
fig, ax = plt.subplots(figsize=(7, 4.4)); ax.grid(False)
ax.imshow(M, cmap='Blues', aspect='auto')
for i, s0 in enumerate(start):
    if s0 is None: continue
    for j in range(s0, t):
        ax.add_patch(plt.Rectangle((j - .5, i - .5), 1, 1, facecolor='white', edgecolor=R, lw=1.2)); ax.text(j, i, '?', ha='center', va='center', color=R, fontsize=12, fontweight='bold')
ax.set_xticks(range(t)); ax.set_xticklabels(range(1, t + 1)); ax.set_yticks(range(n)); ax.set_yticklabels([f'Unité {i+1}' for i in range(n)], fontsize=9)
ax.set_xlabel('Période'); ax.set_title('Matrice des résultats sans traitement : les cases traitées sont à compléter', fontsize=11)
for s_ in ax.spines.values(): s_.set_visible(False)
save(fig, 'ill_mc.png', note=False)

# ---------- HonestDiD (schema)
fig, ax = plt.subplots(figsize=(7.2, 4.3))
Mb = [0.5, 1.0, 1.5, 2.0, 2.5]; lo = [0.9, 0.55, 0.2, -0.15, -0.5]; hi = [2.9, 3.25, 3.6, 3.95, 4.3]
ax.errorbar([0], [1.9], yerr=[[0.7], [0.7]], fmt='o', color=R, capsize=5, lw=2.4, label='Intervalle initial (tendances parallèles exactes)')
ax.errorbar(Mb, [(a + b) / 2 for a, b in zip(lo, hi)], yerr=[[(b - a) / 2 for a, b in zip(lo, hi)]] * 2, fmt='none', ecolor=B, capsize=5, lw=2.4, label='Intervalles robustes')
ax.axhline(0, color=K, lw=1); ax.axvline(1.75, color=G, ls='--'); ax.text(1.78, 4.15, 'valeur de rupture', color=G, fontsize=10)
ax.set_xticks([0] + Mb); ax.set_xticklabels(['Initial'] + [str(m).replace('.', ',') for m in Mb])
ax.set_xlabel(r"$\bar{M}$ : violation tolérée après traitement, en multiple de la plus forte violation avant"); ax.set_ylabel("Effet (unités arbitraires)")
ax.legend(frameon=False, fontsize=9.5, loc='lower left'); ax.set_title('Schéma de principe (valeurs fictives)', fontsize=11)
save(fig, 'ill_honest.png', note=False)
