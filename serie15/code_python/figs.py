import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.ticker import FuncFormatter
for f in ['Regular', 'Bold', 'SemiBold']:
    fm.fontManager.addfont(f'/usr/share/fonts/opentype/inter/Inter-{f}.otf')
plt.rcParams.update({'font.family': 'Inter', 'font.size': 7, 'axes.titlesize': 7.5, 'axes.labelsize': 7, 'xtick.labelsize': 6.5, 'ytick.labelsize': 6.5,
                     'legend.fontsize': 6.2, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.unicode_minus': True, 'mathtext.fontset': 'dejavusans'})
from model import sim, SCB
R = json.load(open('res15.json')); G = json.load(open('reg15.json'))
GREEN = '#2E7D32'; LGREEN = '#8BC34A'; BLUE = '#1565C0'; ORANGE = '#EF6C00'; RED = '#C62828'; NAVY = '#0D2B52'; GREY = '#64748B'
CATCOL = {"Climatiques": '#0277BD', "Biologiques": '#558B2F', "Techniques": '#5E35B1', "Économiques": '#EF6C00', "Financiers": '#F9A825',
          "Institutionnels": '#6D4C41', "Logistiques": '#00838F', "Commerciaux": '#AD1457', "Sociaux": '#E64A19', "Environnementaux": '#2E7D32'}
def fr(x, nd=1): return f"{x:,.{nd}f}".replace(',', 'X').replace('.', ',').replace('X', ' ').replace('-', '−')
FR = lambda nd: FuncFormatter(lambda v, p: fr(v, nd))
import os; os.makedirs('build/fig', exist_ok=True)
def save(f, n): f.savefig(f'build/fig/{n}.pdf', bbox_inches='tight', pad_inches=0.02); plt.close(f)

# 1. Registre : matrice P x I + perte espérée par catégorie
f, (a, b) = plt.subplots(1, 2, figsize=(5.6, 2.25), gridspec_kw=dict(width_ratios=[1, 1.15], wspace=0.55))
cmap = matplotlib.colors.LinearSegmentedColormap.from_list('risk', ['#2E7D32', '#9CCC65', '#FDD835', '#FB8C00', '#E53935', '#7F0000'])
Z = np.array([[(i + 1) * (j + 1) for i in range(5)] for j in range(5)])
a.imshow(Z, origin='lower', cmap=cmap, extent=[0.5, 5.5, 0.5, 5.5], vmin=1, vmax=25, alpha=0.9)
SH = {'Sécheresse (poches en cours de cycle)': 'Sécheresse', 'Chute du prix du maïs à la récolte': 'Prix maïs', "Chenille légionnaire d'automne": 'Chenille',
      'Défaut de remboursement du crédit': 'Crédit', 'Insuffisance de stockage (pertes)': 'Stockage', 'Maladies du petit bétail': 'Bétail',
      'Rupture de contrat (acheteur soja)': 'Contrat soja', 'Hausse du prix des engrais': 'Engrais'}
pos = {}
for kk_, r in enumerate(sorted(G['heat'], key=lambda r: -r['crit'])):
    k = (r['pc'], r['ic']); n = pos.get(k, 0); pos[k] = n + 1
    x = r['pc'] + (-0.2 + 0.4 * (n % 2)); y = r['ic']
    a.scatter(x, y, s=55, color='white', edgecolor='k', lw=0.6, zorder=4)
    a.text(x, y, str(kk_ + 1), fontsize=5.6, ha='center', va='center', zorder=5, fontweight='bold')
a.set_xticks(range(1, 6)); a.set_xticklabels(['<5', '5-15', '15-30', '30-45', '>45'], fontsize=5.8)
a.set_yticks(range(1, 6)); a.set_yticklabels(['<1', '1-2,5', '2,5-5', '5-12,5', '>12,5'], fontsize=5.8)
a.set_xlabel('probabilité annuelle (%)'); a.set_ylabel('impact (% du produit brut)'); a.set_title('(a) Matrice probabilité × impact', loc='left')
cats = G['cats']; el = np.array([G['cat_el'][c] for c in cats]) / 1e3; elb = np.array([G['cat_el_B'][c] for c in cats]) / 1e3
o = np.argsort(el); yy = np.arange(len(cats))
b.barh(yy - 0.2, el[o], height=0.4, color=[CATCOL[cats[i]] for i in o], label='sans atténuation')
b.barh(yy + 0.2, elb[o], height=0.4, color='white', edgecolor=[CATCOL[cats[i]] for i in o], hatch='////', lw=0.6, label='avec atténuation')
b.set_yticks(yy); b.set_yticklabels([cats[i] for i in o], fontsize=6)
for i, j in enumerate(o): b.text(el[j] + 4, i - 0.2, fr(el[j], 0), fontsize=5.4, va='center')
b.set_xlabel('perte espérée (k FCFA/an)'); b.set_title('(b) Perte espérée par catégorie', loc='left'); b.legend(frameon=False, loc='lower right', fontsize=5.6); b.set_xlim(0, 450)
save(f, 'f_registre')

# 2. Composition des flux moyens : base vs B
f, a = plt.subplots(figsize=(3.3, 2.2))
pb, pB = R['base']['parts'], R['B']['parts']
lab = ['CA maïs', 'CA soja', 'Engrais', 'Semences', "Main-d'œuvre", 'Entretien']
kk = ['rev_m', 'rev_s', 'c_fe', 'c_se', 'c_mo', 'c_ot']
x = np.arange(len(kk)); w = 0.38
vb = np.array([pb[k] for k in kk]) / 1e6; vB = np.array([pB[k] for k in kk]) / 1e6
a.bar(x - w / 2, vb, w, color=RED, alpha=0.75, label='situation actuelle'); a.bar(x + w / 2, vB, w, color=GREEN, alpha=0.8, label='gestion des risques')
for i in range(len(kk)):
    a.text(x[i] - w / 2, vb[i] + 0.05, fr(vb[i], 2), fontsize=5, ha='center'); a.text(x[i] + w / 2, vB[i] + 0.05, fr(vB[i], 2), fontsize=5, ha='center')
a.set_xticks(x); a.set_xticklabels(lab, fontsize=6, rotation=20); a.set_ylabel('M FCFA/an (moyenne simulée)'); a.yaxis.set_major_formatter(FR(1))
a.legend(frameon=False, fontsize=6); a.set_ylim(0, 4.9)
save(f, 'f_flux')

# 3. VAN : histogrammes + courbes cumulatives
f, (a, b) = plt.subplots(1, 2, figsize=(5.6, 2.1), gridspec_kw=dict(wspace=0.3))
for k, c, l in [('base', RED, 'situation actuelle'), ('B', GREEN, 'gestion des risques')]:
    h, e = R[k]['hist']; e = np.array(e); a.bar((e[:-1] + e[1:]) / 2, 100 * np.array(h) / 1e4, width=0.46, color=c, alpha=0.6, label=l)
a.axvline(0, color='k', ls='--', lw=0.8); a.set_xlim(-18, 8); a.set_xlabel('VAN (M FCFA)'); a.set_ylabel('fréquence (%)'); a.legend(frameon=False, loc='upper left')
a.set_title('(a) Distributions de la VAN', loc='left')
q = np.arange(1, 100) / 100
b.plot(R['base']['van_q'], q, color=RED, lw=1.6, label='situation actuelle'); b.plot(R['B']['van_q'], q, color=GREEN, lw=1.6, label='gestion des risques')
b.axvline(0, color='k', ls='--', lw=0.8); b.axhline(R['B']['p_loss'], color=GREEN, ls=':', lw=0.8)
b.text(0.4, R['B']['p_loss'] + 0.03, f"P(VAN<0) = {fr(100 * R['B']['p_loss'], 1)} %", color=GREEN, fontsize=6)
b.set_xlabel('VAN (M FCFA)'); b.set_ylabel('P(VAN ≤ v)'); b.legend(frameon=False, loc='upper left'); b.set_title('(b) Courbes cumulatives de risque', loc='left')
b.yaxis.set_major_formatter(FR(1))
save(f, 'f_van')

# 4. TRI (B) + nuage VAN / rendement
OB = sim(SCB); tri = OB['tri'][np.isfinite(OB['tri'])]
f, (a, b) = plt.subplots(1, 2, figsize=(5.6, 2.0), gridspec_kw=dict(wspace=0.32))
a.hist(100 * tri, bins=np.arange(-6, 50, 1.5), color=BLUE, alpha=0.6, weights=np.full(tri.size, 100 / OB['tri'].size))
a.axvline(12, color=RED, ls='--', lw=1); a.axvline(100 * R['B']['tri_mean'], color=NAVY, lw=1.2)
a.text(12.6, a.get_ylim()[1] * 0.92, 'r = 12 %', color=RED, fontsize=6); a.text(100 * R['B']['tri_mean'] + 0.8, a.get_ylim()[1] * 0.80, f"moyenne\n{fr(100 * R['B']['tri_mean'], 1)} %", color=NAVY, fontsize=6)
a.set_xlabel('TRI (%)'); a.set_ylabel('fréquence (%)'); a.set_title('(a) TRI, gestion des risques', loc='left')
sc = R['scatter']; s_ = b.scatter(sc['ym'], sc['van'], s=1.5, c=sc['pm'], cmap='viridis', alpha=0.7)
b.axhline(0, color=RED, ls='--', lw=0.8); b.set_xlabel('rendement moyen du maïs sur 10 ans (t/ha)'); b.set_ylabel('VAN (M FCFA)')
cb = f.colorbar(s_, ax=b, pad=0.02); cb.set_label('prix moyen du maïs (k FCFA/t)', fontsize=5.5); cb.ax.tick_params(labelsize=5.5)
b.set_title('(b) VAN, rendement et prix du maïs', loc='left'); b.xaxis.set_major_formatter(FR(1))
save(f, 'f_tri')

# 5. Tornade + araignée
f, (a, b) = plt.subplots(1, 2, figsize=(5.6, 2.15), gridspec_kw=dict(width_ratios=[1.25, 1], wspace=0.35))
tor = R['tornado']; base = R['det']['van'] / 1e6
keys = ['Rendement maïs', 'Rendement soja', 'Coût engrais', "Main-d'œuvre", 'Semences', 'Investissement', "Taux d'actualisation"]
lab = {'Rendement maïs': 'Maïs (rendement ou prix)', 'Rendement soja': 'Soja (rendement ou prix)', 'Coût engrais': 'Coût des engrais', "Main-d'œuvre": "Main-d'œuvre",
       'Semences': 'Semences', 'Investissement': 'Investissement', "Taux d'actualisation": "Taux d'actualisation"}
keys = sorted(keys, key=lambda k: abs(tor[k][1] - tor[k][0]))
for i, k in enumerate(keys):
    lo, hi = np.array(tor[k]) / 1e6
    a.barh(i, lo - base, left=base, color=BLUE, height=0.6, label='−20 %' if i == 0 else None); a.barh(i, hi - base, left=base, color=GREEN, height=0.6, label='+20 %' if i == 0 else None)
    for v in (lo, hi): a.text(v + (0.15 if v > base else -0.15), i, fr(v, 2), fontsize=5.2, va='center', ha='left' if v > base else 'right')
a.set_yticks(range(len(keys))); a.set_yticklabels([lab[k] for k in keys], fontsize=6); a.axvline(base, color='k', lw=0.8); a.axvline(0, color=RED, lw=0.8, ls='--')
a.set_xlim(-4.5, 8.8); a.set_xlabel('VAN (M FCFA)'); a.legend(frameon=False, loc='lower right', fontsize=5.8); a.set_title(f'(a) Tornade (VAN de base {fr(base, 2)} M)', loc='left')
pp = list(range(-30, 31, 10)); cols = {'Rendement maïs': GREEN, 'Rendement soja': LGREEN, 'Coût engrais': ORANGE, "Main-d'œuvre": '#6D4C41'}
for k, c in cols.items(): b.plot(pp, np.array(R['spider'][k]) / 1e6, marker='o', ms=2, lw=1.3, color=c, label=k)
b.axhline(0, color='k', ls='--', lw=0.7); b.set_xlabel('variation de la variable (%)'); b.set_ylabel('VAN (M FCFA)'); b.legend(frameon=False, fontsize=5.5, loc='upper left')
b.set_title('(b) Araignée', loc='left')
save(f, 'f_tornado')

# 6. PL + Markowitz
f, (a, b) = plt.subplots(1, 2, figsize=(5.6, 2.2), gridspec_kw=dict(wspace=0.35))
xm = np.linspace(0, 10, 200)
a.plot(xm, 10 - xm, color=NAVY, lw=1, label='terre : $x_m+x_s\\leq 10$')
a.axhline(5, color=GREEN, lw=1, label='rotation : $x_s\\leq 5$'); a.axvline(4, color=ORANGE, lw=1, label='sécurité alimentaire : $x_m\\geq 4$')
a.plot(xm, (560 - 60 * xm) / 50, color='#6D4C41', lw=1, ls='--', label='travail : $60x_m+50x_s\\leq 560$')
poly = np.array([[4, 0], [28 / 3, 0], [6, 4], [5, 5], [4, 5]]); a.fill(poly[:, 0], poly[:, 1], color=LGREEN, alpha=0.3)
mm, ms = R['lp']['mm'], R['lp']['ms']
for z in [1.0e6, R['lp']['z'] + 350000]:
    a.plot(xm, (z - mm * xm) / ms, color=GREY, lw=0.7, ls=':')
a.scatter([5], [5], color=RED, zorder=5, s=18); a.annotate('optimum (5 ; 5)', (5, 5), xytext=(5.6, 6.4), fontsize=6, arrowprops=dict(arrowstyle='-', lw=0.5))
a.scatter([6], [4], color=NAVY, zorder=5, s=14); a.annotate('plan actuel (6 ; 4)', (6, 4), xytext=(6.6, 2.4), fontsize=6, arrowprops=dict(arrowstyle='-', lw=0.5))
a.set_xlim(0, 10.5); a.set_ylim(0, 10.5); a.set_xlabel('maïs $x_m$ (ha)'); a.set_ylabel('soja $x_s$ (ha)'); a.legend(frameon=False, fontsize=4.9, loc='upper right')
a.set_title('(a) Programmation linéaire', loc='left')
mk = np.array(R['markowitz'])
b.plot(mk[:, 2] / 1e6, mk[:, 1] / 1e6, color=BLUE, marker='o', ms=2.5, lw=1.2)
for xs_, mu_, sd_ in mk[[0, 4, 8, 10]]:
    b.annotate(f"{fr(xs_, 0)} ha", (sd_ / 1e6, mu_ / 1e6), xytext=(4, 2), textcoords='offset points', fontsize=5.6)
b.set_xlabel('écart-type de la marge (M FCFA/an)'); b.set_ylabel('marge espérée (M FCFA/an)'); b.set_title('(b) Espérance-variance selon la surface en soja', loc='left')
b.xaxis.set_major_formatter(FR(1)); b.yaxis.set_major_formatter(FR(1))
save(f, 'f_lp')
print('figs ok')
