import json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch, Wedge, Polygon, PathPatch
from matplotlib.path import Path
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image, ImageDraw, ImageFont
from scipy.stats import norm, beta as betad
import textwrap
from model import sim, SCB

for f in ['Regular', 'Bold', 'SemiBold', 'Medium', 'Light', 'Italic', 'ExtraBold', 'Black']:
    try: fm.fontManager.addfont(f'/usr/share/fonts/opentype/inter/Inter-{f}.otf')
    except Exception: pass
plt.rcParams.update({'font.family': 'Inter', 'mathtext.fontset': 'dejavusans', 'axes.unicode_minus': True})

R = json.load(open('res15.json')); G = json.load(open('reg15.json'))
GREEN = '#2E7D32'; LGREEN = '#8BC34A'; BLUE = '#1565C0'; LBLUE = '#E3F2FD'; ORANGE = '#EF6C00'; RED = '#C62828'; DRED = '#7F0000'
NAVY = '#0D2B52'; LIME = '#A6CE39'; INK = '#1E293B'; GREY = '#64748B'; BG = '#F6F8F3'; CARD = '#FFFFFF'
CATCOL = {"Climatiques": '#0277BD', "Biologiques": '#558B2F', "Techniques": '#5E35B1', "Économiques": '#EF6C00', "Financiers": '#F9A825',
          "Institutionnels": '#6D4C41', "Logistiques": '#00838F', "Commerciaux": '#AD1457', "Sociaux": '#E64A19', "Environnementaux": '#2E7D32'}

W_IN, H_IN, DPI = 19.2, 27.155, 200
fig = plt.figure(figsize=(W_IN, H_IN), dpi=DPI, facecolor=BG)
BGAX = fig.add_axes([0, 0, 1, 1]); BGAX.set_axis_off(); BGAX.set_xlim(0, 1); BGAX.set_ylim(0, 1)


def fr(x, nd=1):
    s = f"{x:,.{nd}f}".replace(',', 'X').replace('.', ',').replace('X', ' ')
    return s.replace('-', '−')


def M(x, nd=2): return fr(x / 1e6, nd)


_EF = ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf', 109)
_ECACHE = {}


def emoji(ch):
    if ch not in _ECACHE:
        im = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((10, 10), ch, font=_EF, embedded_color=True)
        bb = im.getbbox(); _ECACHE[ch] = np.asarray(im.crop(bb) if bb else im)
    return _ECACHE[ch]


def put_emoji(ax, ch, x, y, zoom=0.25, z=5, transform=None):
    ab = AnnotationBbox(OffsetImage(emoji(ch), zoom=zoom), (x, y), frameon=False, zorder=z,
                        xycoords=transform if transform is not None else 'data')
    ax.add_artist(ab)


def panel(x, y, w, h, num, title, col=NAVY):
    BGAX.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=0.006', fc=CARD, ec='#CBD5E1', lw=1.2, zorder=1))
    BGAX.add_patch(FancyBboxPatch((x, y + h - 0.0125), w, 0.0125, boxstyle='round,pad=0,rounding_size=0.006', fc=col, ec='none', zorder=2))
    BGAX.add_patch(Rectangle((x, y + h - 0.0125), w, 0.006, fc=col, ec='none', zorder=2))
    BGAX.text(x + 0.008, y + h - 0.0063, f"{num}. {title}" if num else title, color='white', fontsize=17, fontweight='bold', va='center', zorder=3)


def sub(x, y, w, h, title=None, fs=12.5):
    ax = fig.add_axes([x, y, w, h]); ax.set_facecolor('none')
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    for s in ['left', 'bottom']: ax.spines[s].set_color('#94A3B8')
    ax.tick_params(labelsize=9.5, colors=INK)
    if title: ax.set_title(title, fontsize=fs, fontweight='bold', color=NAVY, loc='left', pad=4)
    return ax


def blank(x, y, w, h, xl=(0, 1), yl=(0, 1)):
    ax = fig.add_axes([x, y, w, h]); ax.set_axis_off(); ax.set_xlim(*xl); ax.set_ylim(*yl); return ax


def rbox(ax, x, y, w, h, fc, ec, lw=1.2, r=0.02, z=2, alpha=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}', fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha))


def numfmt(ax, axis='y', nd=0):
    from matplotlib.ticker import FuncFormatter
    (ax.yaxis if axis == 'y' else ax.xaxis).set_major_formatter(FuncFormatter(lambda v, p: fr(v, nd)))



def wrap(t, n, maxl=2):
    L = textwrap.wrap(t, n)
    if len(L) > maxl: L = L[:maxl]; L[-1] = L[-1][:n - 1] + '…'
    return L


OB = sim(SCB)
TRI_B = OB['tri'][np.isfinite(OB['tri'])]

# =========================================================== EN-TÊTE
BGAX.add_patch(Rectangle((0, 0.954), 1, 0.046, fc=NAVY, ec='none'))
BGAX.add_patch(Rectangle((0, 0.951), 1, 0.003, fc=LIME, ec='none'))
BGAX.text(0.5, 0.9912, "ANALYSE INTÉGRÉE DES RISQUES DES EXPLOITATIONS AGRICOLES", ha='center', va='center', color='white', fontsize=27, fontweight='black')
BGAX.text(0.5, 0.9774, "ET MODÉLISATION DÉCISIONNELLE SOUS INCERTITUDE", ha='center', va='center', color=LIME, fontsize=24, fontweight='black')
BGAX.text(0.5, 0.9668, "Approche systémique, probabiliste et économique pour la résilience, la performance et la durabilité des exploitations agricoles",
          ha='center', va='center', color='#E2E8F0', fontsize=14, style='italic')
put_emoji(BGAX, '🌾', 0.040, 0.978, zoom=0.5); put_emoji(BGAX, '🌍', 0.960, 0.978, zoom=0.5)
BGAX.text(0.012, 0.9585, "[Série-Outils d'analyse N°15]  Outils d'analyse quantitative en économie agricole", color=LIME, fontsize=10.5, fontweight='bold', va='center')
BGAX.text(0.988, 0.9585, "Kossi Nevame AGBENU · ORCID 0009-0008-9729-619X · Décembre 2026", color='#CBD5E1', fontsize=10.5, va='center', ha='right')

# =========================================================== PARTIE 1 : SYSTÈME
x0, y0, w0, h0 = 0.012, 0.785, 0.585, 0.165
panel(x0, y0, w0, h0, 1, "Vision systémique de l'exploitation agricole (dynamique des systèmes)", GREEN)
ax = blank(x0 + 0.004, y0 + 0.004, w0 - 0.008, h0 - 0.018, xl=(-1.35, 1.35), yl=(-1.08, 1.02))
HW, HH = 0.125, 0.068
top = ['Intrants', 'Semences', 'Eau', 'Climat', 'Sol', 'Institutions publiques', 'Exportation']
bot = ['Finance', 'Crédit', 'Banques', 'Assurance', 'Conseils agricoles', 'Technologies numériques', 'Consommateurs']
lef = ['Engrais', "Main-d'œuvre", 'Mécanisation', 'Ménage agricole']
rig = ['Infrastructures', 'Transformation', 'Transport', 'Commercialisation']
EMO = {'Climat': '🌦️', 'Eau': '💧', 'Sol': '🟫', 'Semences': '🌱', 'Engrais': '🧪', 'Intrants': '📦', "Main-d'œuvre": '👩🏾‍🌾', 'Mécanisation': '🚜',
       'Ménage agricole': '🏠', 'Finance': '💰', 'Crédit': '💳', 'Assurance': '🛡️', 'Banques': '🏦', 'Coopératives': '🤝', 'Conseils agricoles': '👨🏾‍🏫',
       'Information de marché': '📊', 'Institutions publiques': '🏛️', 'Infrastructures': '🛣️', 'Technologies numériques': '📱', 'Production végétale': '🌽',
       'Production animale': '🐐', 'Transformation': '🏭', 'Transport': '🚚', 'Commercialisation': '🛒', 'Consommateurs': '👨‍👩‍👧', 'Exportation': '🚢'}
NODES = {}
for i, n in enumerate(top): NODES[n] = (-1.08 + i * 0.36, 0.86)
for i, n in enumerate(bot): NODES[n] = (-1.08 + i * 0.36, -0.86)
for i, n in enumerate(lef): NODES[n] = (-1.17, 0.48 - i * 0.32)
for i, n in enumerate(rig): NODES[n] = (1.17, 0.48 - i * 0.32)
NODES.update({'Production végétale': (-0.50, 0.46), 'Production animale': (0.50, 0.46), 'Coopératives': (-0.62, -0.47), 'Information de marché': (0.62, -0.47)})
EDGES = [
 ('Climat', 'Production végétale', 'prop'), ('Eau', 'Production végétale', 'dep'), ('Sol', 'Production végétale', 'dep'), ('Semences', 'Production végétale', 'dep'),
 ('Engrais', 'Production végétale', 'dep'), ('Intrants', 'Semences', 'dep'), ('Intrants', 'Engrais', 'dep'), ("Main-d'œuvre", 'Production végétale', 'dep'),
 ('Mécanisation', "Main-d'œuvre", 'neg'), ('Crédit', 'Engrais', 'pos'), ('Finance', 'Crédit', 'dep'), ('Banques', 'Crédit', 'dep'),
 ('Assurance', 'Ménage agricole', 'neg'), ('Production végétale', 'Production animale', 'dep'), ('Production végétale', 'Transformation', 'mult'),
 ('Transformation', 'Transport', 'dep'), ('Transport', 'Commercialisation', 'dep'), ('Commercialisation', 'Consommateurs', 'dep'),
 ('Commercialisation', 'Ménage agricole', 'pos'), ('Ménage agricole', 'Crédit', 'pos'), ('Information de marché', 'Commercialisation', 'dep'),
 ('Conseils agricoles', 'Production végétale', 'pos'), ('Coopératives', 'Intrants', 'dep'), ('Coopératives', 'Commercialisation', 'dep'),
 ('Institutions publiques', 'Infrastructures', 'dep'), ('Infrastructures', 'Transport', 'dep'), ('Technologies numériques', 'Information de marché', 'mult'),
 ('Climat', 'Eau', 'prop'), ('Climat', 'Sol', 'prop'), ('Production végétale', 'Commercialisation', 'neg'), ('Transformation', 'Exportation', 'mult'),
 ('Institutions publiques', 'Exportation', 'prop'), ('Production animale', 'Ménage agricole', 'pos'), ('Crédit', 'Ménage agricole', 'prop')]
STY = {'dep': ('#94A3B8', '-', 1.2), 'pos': (GREEN, '-', 2.0), 'neg': (BLUE, '-', 2.0), 'prop': (RED, '--', 1.8), 'mult': (ORANGE, '-', 2.6)}


def edge_pt(x, y, tx, ty, hw=HW, hh=HH, m=1.06):
    dx, dy = tx - x, ty - y
    t = min(hw / abs(dx) if dx else 9e9, hh / abs(dy) if dy else 9e9) * m
    return x + dx * t, y + dy * t


rbox(ax, -0.41, -0.17, 0.82, 0.34, '#1B5E20', LIME, lw=3, r=0.07, z=3)
ax.text(0, 0.06, "EXPLOITATION AGRICOLE", ha='center', va='center', color='white', fontsize=13.5, fontweight='black', zorder=4)
ax.text(0, -0.07, "système complexe : 6 ha maïs + 4 ha soja", ha='center', va='center', color=LIME, fontsize=9.5, zorder=4)
for a, b, t in EDGES:
    (xa, ya), (xb, yb) = NODES[a], NODES[b]
    c, ls, lw = STY[t]
    p1 = edge_pt(xa, ya, xb, yb); p2 = edge_pt(xb, yb, xa, ya)
    ax.add_patch(FancyArrowPatch(p1, p2, connectionstyle='arc3,rad=0.10', arrowstyle='-|>', mutation_scale=12, color=c, lw=lw, ls=ls,
                                 shrinkA=1, shrinkB=1, zorder=2, alpha=0.9))
for n, (x, y) in NODES.items():
    rbox(ax, x - HW, y - HH, 2 * HW, 2 * HH, 'white', '#94A3B8', lw=1.1, r=0.03, z=4)
    put_emoji(ax, EMO[n], x - HW + 0.04, y, zoom=0.14, z=6)
    lab = n if len(n) <= 13 else n.replace(' ', '\n', 1)
    ax.text(x - HW + 0.085, y, lab, fontsize=8.3, va='center', ha='left', color=INK, zorder=6, fontweight='semibold', linespacing=0.95)
for (x, col, lab, l1, l2) in [(-0.74, GREEN, 'R1', 'crédit → engrais → rendement', '→ revenu → remboursement'),
                              (0.74, BLUE, 'B1', 'production ↑ → offre ↑', '→ prix ↓ → revenu ↓')]:
    ax.add_patch(Circle((x, 0.07), 0.055, fc='white', ec=col, lw=2.5, zorder=5))
    ax.text(x, 0.07, lab, ha='center', va='center', color=col, fontsize=10.5, fontweight='bold', zorder=6)
    ax.text(x, -0.06, l1, fontsize=7.4, ha='center', color=col, zorder=6, fontweight='semibold')
    ax.text(x, -0.15, l2, fontsize=7.4, ha='center', color=col, zorder=6, fontweight='semibold')
leg = [('dépendance', '#94A3B8', '-'), ('rétroaction positive (+)', GREEN, '-'), ('rétroaction négative (−)', BLUE, '-'), ('propagation des risques', RED, '--'), ('effet multiplicateur', ORANGE, '-')]
for i, (lab, c, ls) in enumerate(leg):
    xx = -1.30 + i * 0.54
    ax.plot([xx, xx + 0.09], [-1.04, -1.04], color=c, ls=ls, lw=2.4); ax.text(xx + 0.11, -1.04, lab, fontsize=8.6, va='center', color=INK)
ax.text(-1.30, 0.995, "26 composantes · R1 : boucle de renforcement · B1 : boucle d'équilibrage", fontsize=8.6, color=GREY, style='italic', va='center')

# =========================================================== PARTIE 2 : TYPOLOGIE
x0, y0, w0, h0 = 0.603, 0.785, 0.385, 0.165
panel(x0, y0, w0, h0, 2, "Typologie globale des risques agricoles (10 catégories)", BLUE)
cats = G['cats']; el = np.array([G['cat_el'][c] for c in cats]); idx = 100 * el / el.max()
axr = fig.add_axes([x0 + 0.036, y0 + 0.024, 0.112, 0.096], polar=True)
ang = np.linspace(0, 2 * np.pi, len(cats), endpoint=False); ang2 = np.r_[ang, ang[0]]
axr.plot(ang2, np.r_[idx, idx[0]], color=BLUE, lw=2.3); axr.fill(ang2, np.r_[idx, idx[0]], color=BLUE, alpha=0.18)
axr.scatter(ang, idx, color=[CATCOL[c] for c in cats], s=40, zorder=5)
axr.set_xticks(ang); axr.set_xticklabels(cats, fontsize=7.8, fontweight='semibold'); axr.tick_params(axis='x', pad=7)
axr.set_yticks([25, 50, 75, 100]); axr.set_yticklabels(['25', '50', '75', '100'], fontsize=6.8, color=GREY); axr.set_ylim(0, 105)
BGAX.text(x0 + 0.090, y0 + 0.1435, "Indice d'exposition (perte espérée, max = 100)", fontsize=9.3, fontweight='bold', color=NAVY, ha='center')
BGAX.text(x0 + 0.090, y0 + 0.006, f"Perte espérée totale : {M(G['EL'])} M FCFA/an ({fr(100 * G['EL'] / G['PB'], 0)} % du produit brut)", fontsize=7.8, color=INK, ha='center', fontweight='semibold')
axl = blank(x0 + 0.188, y0 + 0.005, 0.193, 0.144)
rows = G['rows']
for i, c in enumerate(cats):
    yy = 1.0 - i * 0.1
    rbox(axl, 0.0, yy - 0.094, 1.0, 0.09, CATCOL[c] + '1A', CATCOL[c], lw=1.0, r=0.015)
    axl.add_patch(Rectangle((0.0, yy - 0.094), 0.016, 0.09, fc=CATCOL[c], ec='none', zorder=3))
    rs = [r['risk'].split(' (')[0] for r in rows if r['cat'] == c]
    axl.text(0.028, yy - 0.020, f"{c}  ·  {fr(G['cat_el'][c] / 1e3, 0)} k FCFA/an", fontsize=8.4, fontweight='bold', color=CATCOL[c], va='center', zorder=4)
    for k, ln in enumerate(wrap(' ; '.join(rs), 82)):
        axl.text(0.028, yy - 0.047 - k * 0.027, ln, fontsize=6.7, color=INK, va='center', zorder=4)

# =========================================================== PARTIE 3 : CHAÎNE DE VALEUR
x0, y0, w0, h0 = 0.012, 0.690, 0.976, 0.090
panel(x0, y0, w0, h0, 3, "Cartographie de la chaîne de valeur et propagation des risques (perte espérée par étape, FCFA/an)", ORANGE)
axv = blank(x0 + 0.004, y0 + 0.003, w0 - 0.008, h0 - 0.016)
ICON = {'Approvisionnement': '🛍️', 'Production': '🌱', 'Récolte': '🌽', 'Post-récolte': '☀️', 'Stockage': '🏚️', 'Transformation': '🏭', 'Transport': '🚚',
        'Distribution': '🏪', 'Commercialisation': '💵', 'Consommation': '🍽️'}
def critcol(c): return '#2E7D32' if c <= 4 else '#F9A825' if c <= 9 else '#EF6C00' if c <= 14 else '#C62828'
def critlab(c): return 'faible' if c <= 4 else 'modérée' if c <= 9 else 'élevée' if c <= 14 else 'critique'
for i, s in enumerate(G['stages']):
    st = G['stage'][s]; x = 0.003 + i * 0.0998; wc = 0.091
    rbox(axv, x, 0.02, wc, 0.96, '#FFFDF7', ORANGE, lw=1.4, r=0.01, z=2)
    axv.add_patch(Rectangle((x + 0.0007, 0.855), wc - 0.0014, 0.12, fc=ORANGE, ec='none', zorder=3))
    axv.text(x + wc / 2, 0.915, f"{i + 1}. {s}", ha='center', va='center', color='white', fontsize=9.6, fontweight='bold', zorder=4)
    put_emoji(axv, ICON[s], x + 0.015, 0.725, zoom=0.2)
    axv.text(x + 0.031, 0.775, "Perte espérée", fontsize=7.4, color=GREY, va='center')
    axv.text(x + 0.031, 0.69, f"{fr(st['el'] / 1e3, 0)} k FCFA", fontsize=11.5, color=DRED, fontweight='bold', va='center')
    axv.text(x + 0.004, 0.585, f"Risque principal ({st['n']} risque{'s' if st['n'] > 1 else ''}) :", fontsize=7.1, color=GREY, va='center')
    for k, ln in enumerate(wrap(st['top'], 31)):
        axv.text(x + 0.004, 0.515 - k * 0.068, ln, fontsize=7.7, color=INK, fontweight='semibold', va='center')
    axv.text(x + 0.004, 0.37, f"P = {fr(100 * st['p'], 0)} %  ·  impact {fr(st['impact'] / 1e3, 0)} k", fontsize=7.7, color=INK, va='center')
    rbox(axv, x + 0.004, 0.235, 0.052, 0.085, critcol(st['crit']), 'none', r=0.01)
    axv.text(x + 0.030, 0.2775, f"criticité {critlab(st['crit'])} ({st['crit']})", ha='center', va='center', fontsize=6.9, color='white', fontweight='bold')
    for k, ln in enumerate(wrap('Atténuation : ' + st['mit'], 33)):
        axv.text(x + 0.004, 0.155 - k * 0.07, ln, fontsize=7.0, color=GREEN, fontweight='semibold', va='center')
    if i < 9: axv.add_patch(FancyArrowPatch((x + wc + 0.0004, 0.5), (x + 0.0998 - 0.0004, 0.5), arrowstyle='-|>', mutation_scale=13, color=NAVY, lw=2))

# =========================================================== PARTIE 4 : MATRICE P × I
x0, y0, w0, h0 = 0.012, 0.553, 0.300, 0.132
panel(x0, y0, w0, h0, 4, "Matrice scientifique probabilité × impact", RED)
axh = sub(x0 + 0.050, y0 + 0.032, 0.128, 0.080)
cmap = matplotlib.colors.LinearSegmentedColormap.from_list('risk', ['#2E7D32', '#9CCC65', '#FDD835', '#FB8C00', '#E53935', '#7F0000'])
Z = np.array([[(i + 1) * (j + 1) for i in range(5)] for j in range(5)])
axh.imshow(Z, origin='lower', cmap=cmap, extent=[0.5, 5.5, 0.5, 5.5], alpha=0.92, vmin=1, vmax=25, aspect='auto')
for i in range(1, 6):
    for j in range(1, 6): axh.text(i + 0.42, j - 0.40, str(i * j), fontsize=6.3, color='white', alpha=0.9, ha='right', va='bottom')
SHORT = {'Sécheresse (poches en cours de cycle)': 'Sécheresse', 'Chute du prix du maïs à la récolte': 'Chute du prix du maïs', "Chenille légionnaire d'automne": 'Chenille légionnaire',
         'Défaut de remboursement du crédit': 'Défaut de crédit', 'Insuffisance de stockage (pertes)': 'Pertes post-récolte', 'Maladies du petit bétail': 'Maladies du bétail',
         'Rupture de contrat (acheteur soja)': 'Rupture marché soja', 'Hausse du prix des engrais': 'Hausse prix engrais'}
heat = sorted(G['heat'], key=lambda r: -r['crit'])
pos = {}
for k, r in enumerate(heat):
    key = (r['pc'], r['ic']); n = pos.get(key, 0); pos[key] = n + 1
    xx = r['pc'] + (-0.2 + 0.4 * (n % 2)); yy = r['ic']
    axh.scatter([xx], [yy], s=150, color='white', edgecolor=INK, lw=1.4, zorder=5)
    axh.text(xx, yy, str(k + 1), fontsize=8, ha='center', va='center', fontweight='bold', color=INK, zorder=6)
axh.set_xticks(range(1, 6)); axh.set_xticklabels(['Très\nfaible', 'Faible', 'Moyenne', 'Élevée', 'Très\nélevée'], fontsize=7.4)
axh.set_yticks(range(1, 6)); axh.set_yticklabels(['Négligeable', 'Mineur', 'Modéré', 'Majeur', 'Catastr.'], fontsize=7.4)
axh.set_xlabel("Probabilité annuelle", fontsize=8.6, fontweight='bold', labelpad=2); axh.set_ylabel("Impact", fontsize=8.6, fontweight='bold', labelpad=2)
axk4 = blank(x0 + 0.190, y0 + 0.006, 0.106, 0.110)
axk4.text(0, 0.985, "Risques positionnés", fontsize=8.6, fontweight='bold', color=NAVY, va='top')
axk4.text(0.075, 0.885, "risque", fontsize=6.3, color=GREY, va='center'); axk4.text(0.66, 0.885, "P", fontsize=6.3, color=GREY, va='center', ha='right'); axk4.text(0.87, 0.885, "impact", fontsize=6.3, color=GREY, va='center', ha='right'); axk4.text(0.99, 0.885, "C", fontsize=6.3, color=GREY, va='center', ha='right')
for k, r in enumerate(heat):
    yy = 0.80 - k * 0.083
    axk4.add_patch(Circle((0.03, yy), 0.025, transform=axk4.transData, fc=cmap((r['crit'] - 1) / 24), ec='none'))
    axk4.text(0.03, yy, str(k + 1), fontsize=6.5, ha='center', va='center', color='white', fontweight='bold')
    axk4.text(0.075, yy, SHORT[r['risk']], fontsize=6.4, va='center', color=INK)
    axk4.text(0.66, yy, f"{fr(100 * r['p'], 0)} %", fontsize=6.5, va='center', ha='right', color=INK)
    axk4.text(0.87, yy, f"{fr(r['impact'] / 1e3, 0)} k", fontsize=6.5, va='center', ha='right', color=INK)
    axk4.text(0.99, yy, str(r['crit']), fontsize=6.7, va='center', ha='right', color=INK, fontweight='bold')
axk4.text(0, 0.16, "P : <5 ; 5-15 ; 15-30 ; 30-45 ; >45 %", fontsize=6.0, color=GREY)
axk4.text(0, 0.10, "Impact (% PB) : <1 ; 1-2,5 ; 2,5-5 ; 5-12,5 ; >12,5", fontsize=6.0, color=GREY)
BGAX.text(x0 + 0.008, y0 + 0.004, "C = classe P × classe impact (1 à 25) ; impact en FCFA par an ; évaluations expertes indicatives.", fontsize=6.6, color=GREY, style='italic')

# =========================================================== PARTIE 5 : MODÉLISATION
x0, y0, w0, h0 = 0.318, 0.553, 0.372, 0.132
panel(x0, y0, w0, h0, 5, "Modélisation scientifique et décision sous incertitude", BLUE)
axm = blank(x0 + 0.004, y0 + 0.004, 0.252, h0 - 0.018)
F5 = [("Programmation linéaire", r"$\mathrm{max}\ Z=\Sigma_i(P_iY_i-C_i)X_i$  s.c. $AX\leq b$"),
      ("Programmation stochastique", r"$\mathrm{max}_x\ E_\xi[\pi(x,\xi)]$   s.c.  $Ax\leq b$"),
      ("Programmation dynamique", r"$V_t(s)=\mathrm{max}_a\,\{R(s,a)+\beta\,E[V_{t+1}(s')]\}$"),
      ("Optimisation robuste", r"$\mathrm{min}_x\ \mathrm{max}_{\xi\in U}\ L(x,\xi)$"),
      ("Valeur à risque (VaR)", r"$VaR_\alpha=Q_\alpha(VAN)$ ,  $\alpha=5\,\%$"),
      ("Valeur à risque conditionnelle", r"$CVaR_\alpha=E[\,VAN\mid VAN\leq Q_\alpha\,]$"),
      ("Utilité espérée (CARA)", r"$U(W)=-e^{-aW}$ ;  $EC\approx E[W]-\frac{a}{2}\sigma_W^2$"),
      ("Portefeuille de Markowitz", r"$\mathrm{min}_w\ w'\Sigma w$  s.c.  $w'\mu\geq\mu^*$ ,  $w'\mathbf{1}=1$"),
      ("Multi-objectifs (Pareto)", r"$\mathrm{max}_x(f_1,..,f_4)$ : production, profit, résilience, durabilité"),
      ("AMC : AHP et TOPSIS", r"$Aw=\lambda_{max}w$ ;  $C_i^*=d_i^-/(d_i^++d_i^-)$"),
      ("AMC : ELECTRE, PROMETHEE", r"surclassement $C(a,b)\geq c^*$ ; flux net $\phi=\phi^+-\phi^-$")]
for i, (t, f) in enumerate(F5):
    yy = 0.96 - i * 0.091
    axm.add_patch(Rectangle((0, yy - 0.037), 0.008, 0.074, fc=BLUE, ec='none'))
    axm.text(0.018, yy, t, fontsize=7.4, fontweight='bold', color=BLUE, va='center')
    axm.text(0.335, yy, f, fontsize=7.7 if i != 8 else 7.0, color=INK, va='center')
ax5 = sub(x0 + 0.300, y0 + 0.070, 0.064, 0.038)
BGAX.text(x0 + 0.262, y0 + 0.1135, "AHP : poids des critères", fontsize=8.6, fontweight='bold', color=NAVY)
w = R['ahp']['w']; cr = ['Risque', 'Coût', 'Revenu', 'Faisabilité', 'Durabilité']
ax5.barh(range(5), [100 * v for v in w], color=BLUE, alpha=0.85); ax5.set_yticks(range(5)); ax5.set_yticklabels(cr, fontsize=6.8); ax5.invert_yaxis()
for i, v in enumerate(w): ax5.text(100 * v + 1, i, f"{fr(100 * v, 1)} %", fontsize=6.3, va='center')
ax5.set_xlim(0, 52); ax5.set_xticks([]); ax5.spines['bottom'].set_visible(False)
BGAX.text(x0 + 0.262, y0 + 0.0625, f"λmax = {fr(R['ahp']['lam'], 3)} ; RC = {fr(R['ahp']['CR'], 3)} < 0,10", fontsize=7, color=GREEN, fontweight='bold')
BGAX.text(x0 + 0.262, y0 + 0.0515, "TOPSIS : stratégies (C*)", fontsize=8.6, fontweight='bold', color=NAVY)
ax6 = sub(x0 + 0.310, y0 + 0.008, 0.054, 0.040)
order = np.argsort(R['topsis']['cc'])[::-1]
SH = {'Warrantage et stockage': 'Warrantage', "Contrats d'achat": 'Contrats', 'Diversification maïs-soja': 'Diversification', "Irrigation d'appoint": 'Irrigation',
      'Assurance indicielle': 'Assurance', 'Mécanisation': 'Mécanisation'}
ax6.barh(range(6), [R['topsis']['cc'][i] for i in order], color=[GREEN if k == 0 else LGREEN for k in range(6)])
ax6.set_yticks(range(6)); ax6.set_yticklabels([SH.get(R['topsis']['strat'][i], R['topsis']['strat'][i]) for i in order], fontsize=6.6); ax6.invert_yaxis(); ax6.set_xlim(0, 0.8)
for k, i in enumerate(order): ax6.text(R['topsis']['cc'][i] + 0.01, k, fr(R['topsis']['cc'][i], 3), fontsize=6.2, va='center')
ax6.tick_params(axis='x', labelsize=6.2)

# =========================================================== PARTIE 6 : ÉCONOMÉTRIE
x0, y0, w0, h0 = 0.696, 0.553, 0.292, 0.132
panel(x0, y0, w0, h0, 6, "Économétrie et science des données", '#4527A0')
axe = blank(x0 + 0.004, y0 + 0.004, w0 - 0.008, h0 - 0.018)
F6 = [("Régression linéaire (MCO)", r"$Y=\beta_0+\beta_1X+\varepsilon$"), ("Panel : effets fixes / aléatoires", r"$y_{it}=\alpha_i+x_{it}'\beta+\varepsilon_{it}$ ;  EA : $\alpha_i\sim(0,\sigma^2_\alpha)$"),
      ("Logit / Probit", r"$P(y=1\mid x)=\Lambda(x'\beta)$  ou  $\Phi(x'\beta)$"), ("Tobit (censure en 0)", r"$y^*=x'\beta+\varepsilon$ ;  $y=\mathrm{max}(0,y^*)$"),
      ("VAR (p retards)", r"$y_t=c+A_1y_{t-1}+\cdots+A_py_{t-p}+u_t$"), ("VECM (cointégration)", r"$\Delta y_t=\alpha\beta'y_{t-1}+\Sigma_j\Gamma_j\Delta y_{t-j}+u_t$")]
for i, (t, f) in enumerate(F6):
    yy = 0.95 - i * 0.103
    axe.text(0.015, yy, '●', fontsize=8, color='#4527A0', va='center'); axe.text(0.05, yy, t, fontsize=8.4, fontweight='bold', color='#4527A0', va='center')
    axe.text(0.44, yy, f, fontsize=8.9, color=INK, va='center')
axe.text(0.015, 0.31, "Apprentissage automatique (Machine Learning)", fontsize=9, fontweight='bold', color='#4527A0', va='center')
put_emoji(axe, '🤖', 0.95, 0.31, zoom=0.17)
ml = ['Random Forest', 'XGBoost', 'Gradient Boosting', 'Réseaux de neurones']
for i, t in enumerate(ml):
    rbox(axe, 0.015 + i * 0.245, 0.185, 0.232, 0.075, '#EDE7F6', '#4527A0', lw=1, r=0.02); axe.text(0.131 + i * 0.245, 0.2225, t, ha='center', va='center', fontsize=7.6, color='#4527A0', fontweight='semibold')
axe.text(0.015, 0.125, "Applications : prévision des rendements · prévision des prix · détection précoce des risques ·", fontsize=7.8, color=INK, va='center')
axe.text(0.015, 0.075, "agriculture de précision (télédétection, capteurs, données météorologiques).", fontsize=7.8, color=INK, va='center')
axe.text(0.015, 0.005, "Méthodes présentées sans estimation : à appliquer aux données d'enquête (EHCVM, RNA).", fontsize=7, color=GREY, style='italic', va='bottom')

# =========================================================== PARTIE 7 : MONTE CARLO
x0, y0, w0, h0 = 0.012, 0.425, 0.976, 0.123
panel(x0, y0, w0, h0, 7, "Analyse d'incertitude et simulation de Monte Carlo (10 000 itérations × 10 ans ; histogrammes : situation actuelle et scénario de gestion des risques)", '#00695C')
dens = [("Rendement maïs (t/ha)", "Triangulaire (1,8 ; 2,7 ; 4,5)", 'tri', (1.8, 2.7, 4.5), (1.6, 4.7), GREEN),
        ("Rendement soja (t/ha)", "Triangulaire (1,0 ; 1,3 ; 2,2)", 'tri', (1.0, 1.3, 2.2), (0.9, 2.3), LGREEN),
        ("Prix maïs (k FCFA/t)", "Normale (220 ; 30)", 'nor', (220, 30), (120, 320), BLUE),
        ("Prix soja (k FCFA/t)", "Normale (350 ; 40)", 'nor', (350, 40), (220, 480), '#42A5F5'),
        ("Engrais (k FCFA/ha)", "Log-normale (moyenne 325)", 'lgn', (325, 0.198), (180, 560), ORANGE),
        ("Pertes post-récolte (%)", "Bêta (2 ; 38), moyenne 5 %", 'beta', (2, 38), (0, 20), RED),
        ("Taux d'actualisation (%)", "Uniforme (10 ; 14)", 'uni', (10, 14), (9, 15), '#6D4C41')]
for i, (t1, t2, kind, p, xl, c) in enumerate(dens):
    r_, k_ = divmod(i, 4)
    ax_x = x0 + 0.012 + k_ * 0.094; ax_y = y0 + (0.070 if r_ == 0 else 0.022)
    a = sub(ax_x, ax_y, 0.080, 0.024, None)
    xs = np.linspace(xl[0], xl[1], 300)
    if kind == 'tri':
        lo, mo, hi = p; ys = np.where(xs < mo, 2 * (xs - lo) / ((hi - lo) * (mo - lo)), 2 * (hi - xs) / ((hi - lo) * (hi - mo))).clip(0)
    elif kind == 'nor': ys = norm.pdf(xs, *p)
    elif kind == 'lgn':
        m, s_ = p; mu = math.log(m) - s_ * s_ / 2; ys = np.exp(-(np.log(xs) - mu) ** 2 / (2 * s_ * s_)) / (xs * s_ * math.sqrt(2 * math.pi))
    elif kind == 'beta': ys = betad.pdf(xs / 100, *p)
    else: ys = np.where((xs >= p[0]) & (xs <= p[1]), 1 / (p[1] - p[0]), 0)
    a.fill_between(xs, ys, color=c, alpha=0.35); a.plot(xs, ys, color=c, lw=1.6); a.set_yticks([]); a.set_xlim(*xl); a.tick_params(axis='x', labelsize=6.6, pad=1)
    BGAX.text(ax_x, ax_y + 0.0335, t1, fontsize=7.4, fontweight='bold', color=c); BGAX.text(ax_x, ax_y + 0.0275, t2, fontsize=6.9, color=INK)
k_ = 3; ax_x = x0 + 0.012 + k_ * 0.094; ax_y = y0 + 0.022
BGAX.text(ax_x, ax_y + 0.0335, "Corrélations (copule gaussienne)", fontsize=7.4, fontweight='bold', color=NAVY)
for j, t in enumerate(["rendement-prix maïs : ρ = −0,3", "rendement-prix soja : ρ = −0,2", "semences : uniforme ±10 %", "tirages annuels indépendants", "TRI : bissection vectorisée"]):
    BGAX.text(ax_x, ax_y + 0.0265 - j * 0.0058, '▪ ' + t, fontsize=6.8, color=INK)
a = sub(x0 + 0.405, y0 + 0.016, 0.165, 0.083, "Distribution de la VAN (M FCFA)", fs=9.5)
for k, c, lab in [('base', RED, 'Situation actuelle (données de l\'énoncé)'), ('B', GREEN, 'Gestion intégrée des risques')]:
    h, e = R[k]['hist']; e = np.array(e); a.bar((e[:-1] + e[1:]) / 2, 100 * np.array(h) / 1e4, width=0.46, color=c, alpha=0.6, label=lab)
a.axvline(0, color=INK, lw=1.3, ls='--'); a.set_xlim(-18, 8); a.set_ylim(0, 13); a.legend(fontsize=6.8, frameon=False, loc='upper left'); a.set_ylabel('fréquence (%)', fontsize=7.5)
a.tick_params(labelsize=7)
a.text(-7.2, 9.0, f"P(VAN>0) = {fr(100 * R['base']['p_pos'], 1)} %", color=RED, fontsize=7.2, fontweight='bold', ha='left')
a.text(5.0, 10.6, f"P(VAN>0) = {fr(100 * R['B']['p_pos'], 1)} %", color=GREEN, fontsize=7.4, fontweight='bold', ha='center')
a = sub(x0 + 0.600, y0 + 0.016, 0.118, 0.083, "Courbes cumulatives de risque", fs=9.5)
q = np.arange(1, 100) / 100
a.plot(R['base']['van_q'], q, color=RED, lw=2, label='actuelle'); a.plot(R['B']['van_q'], q, color=GREEN, lw=2, label='gestion')
a.axvline(0, color=INK, lw=1, ls='--'); a.axhline(R['B']['p_loss'], color=GREEN, lw=0.8, ls=':')
a.text(0.4, R['B']['p_loss'] + 0.03, f"P(perte) = {fr(100 * R['B']['p_loss'], 1)} %", fontsize=7, color=GREEN, fontweight='bold')
a.set_xlabel('VAN (M FCFA)', fontsize=7.5, labelpad=1); a.set_ylabel('P(VAN ≤ v)', fontsize=7.5); a.legend(fontsize=6.6, frameon=False, loc='upper left', bbox_to_anchor=(0.47, 1.0)); a.set_xlim(-17, 7); a.tick_params(labelsize=7)
a = sub(x0 + 0.748, y0 + 0.016, 0.100, 0.083, "Distribution du TRI (gestion)", fs=9.0)
a.hist(100 * TRI_B, bins=np.arange(-6, 50, 1.5), color=BLUE, alpha=0.55, weights=np.full(TRI_B.size, 100 / OB['tri'].size))
a.axvline(12, color=RED, ls='--', lw=1.2); a.axvline(100 * R['B']['tri_mean'], color=NAVY, lw=1.5)
ymax = a.get_ylim()[1]
a.text(100 * R['B']['tri_mean'] + 0.8, ymax * 0.88, f"moyenne {fr(100 * R['B']['tri_mean'], 1)} %", fontsize=6.8, color=NAVY, fontweight='bold')
a.text(11.4, ymax * 0.88, "r = 12 %", fontsize=6.8, color=RED, ha='right'); a.set_xlabel('TRI (%)', fontsize=7.5, labelpad=1); a.set_ylabel('fréquence (%)', fontsize=7.5)
a.set_xlim(-6, 48); a.tick_params(labelsize=7)
a = sub(x0 + 0.878, y0 + 0.016, 0.090, 0.083, "Araignée : VAN (M FCFA)", fs=9.0)
pp = list(range(-30, 31, 10)); cols = {'Rendement maïs': GREEN, 'Rendement soja': LGREEN, 'Coût engrais': ORANGE, "Main-d'œuvre": '#6D4C41'}
for k, c in cols.items(): a.plot(pp, np.array(R['spider'][k]) / 1e6, marker='o', ms=2.5, color=c, lw=1.6, label=k)
a.axhline(0, color=INK, lw=0.8, ls='--'); a.set_xlabel('variation de la variable (%)', fontsize=7.5, labelpad=1); a.legend(fontsize=6.2, frameon=False, loc='upper left'); a.tick_params(labelsize=7)

# =========================================================== PARTIE 8 : INFOGRAPHIES RÉVÉLATRICES
x0, y0, w0, h0 = 0.012, 0.237, 0.976, 0.183
panel(x0, y0, w0, h0, 8, "Infographies révélatrices : exposition, propagation, sensibilité, interconnexions, rentabilité, vulnérabilité, ESG", '#AD1457')
CW = 0.2385; CX = [x0 + 0.006 + k * 0.2415 for k in range(4)]
R1Y, R2Y, CH = y0 + 0.088, y0 + 0.004, 0.0785


def cell(k, row, title):
    cx = CX[k]; cy = R1Y if row == 0 else R2Y
    BGAX.add_patch(FancyBboxPatch((cx, cy), CW, CH, boxstyle='round,pad=0,rounding_size=0.004', fc='#FCFCFD', ec='#E2E8F0', lw=1, zorder=1.5))
    BGAX.text(cx + 0.005, cy + CH - 0.0045, title, fontsize=9.6, fontweight='bold', color=NAVY, va='center', zorder=3)
    return cx, cy


# ① exposition
cx, cy = cell(0, 0, "① Exposition par catégorie de risque (indice, max = 100)")
axr = fig.add_axes([cx + 0.035, cy + 0.012, 0.090, 0.052], polar=True)
el_B = np.array([G['cat_el_B'][c] for c in cats]); i1 = 100 * el / el.max(); i2 = 100 * el_B / el.max()
axr.plot(ang2, np.r_[i1, i1[0]], color=RED, lw=1.8); axr.fill(ang2, np.r_[i1, i1[0]], color=RED, alpha=0.15)
axr.plot(ang2, np.r_[i2, i2[0]], color=GREEN, lw=1.8); axr.fill(ang2, np.r_[i2, i2[0]], color=GREEN, alpha=0.2)
axr.set_xticks(ang); axr.set_xticklabels([c[:6] + '.' if len(c) > 7 else c for c in cats], fontsize=6.5); axr.tick_params(axis='x', pad=3)
axr.set_yticks([50, 100]); axr.set_yticklabels([]); axr.set_ylim(0, 105)
ka = blank(cx + 0.150, cy + 0.008, 0.086, 0.060)
ka.plot([0, 0.12], [0.86, 0.86], color=RED, lw=2.5); ka.text(0.15, 0.86, "situation actuelle", fontsize=7, va='center')
ka.plot([0, 0.12], [0.74, 0.74], color=GREEN, lw=2.5); ka.text(0.15, 0.74, "avec atténuation", fontsize=7, va='center')
ka.text(0, 0.56, "Perte espérée (M FCFA/an)", fontsize=7, color=GREY, va='center')
ka.text(0, 0.42, f"{M(G['EL'])} → {M(G['EL_B'])}", fontsize=11, fontweight='bold', color=INK, va='center')
ka.text(0, 0.27, f"réduction : −{fr(100 * (1 - G['EL_B'] / G['EL']), 0)} %", fontsize=8, fontweight='bold', color=GREEN, va='center')
ka.text(0, 0.10, "facteurs d'atténuation par", fontsize=6.4, color=GREY, va='center'); ka.text(0, 0.0, "catégorie (10 à 50 %)", fontsize=6.4, color=GREY, va='center')

# ② Sankey
cx, cy = cell(1, 0, "② Sankey : propagation des pertes espérées (catégories → étapes)")
axs = blank(cx + 0.002, cy + 0.003, CW - 0.004, CH - 0.011)
flows = {tuple(k.split('|')): v for k, v in G['flows'].items()}
tot = G['EL']; H = 0.90; gap = 0.008
def stack(keys, vals):
    pos = {}; yv = 0.0
    for k in keys:
        hgt = H * vals[k] / tot; pos[k] = [yv, yv + hgt]; yv += hgt + gap
    return pos
cv = {c: G['cat_el'][c] for c in cats}; sv = {s: G['stage'][s]['el'] for s in G['stages']}
sts = [s for s in G['stages'] if sv[s] > 0][::-1]
pl = stack(cats, cv); pr = stack(sts, sv)
xl_, xr_ = 0.24, 0.66
offl = {c: pl[c][0] for c in cats}; offr = {s: pr[s][0] for s in sts}
for c in cats:
    axs.add_patch(Rectangle((xl_ - 0.018, pl[c][0]), 0.018, pl[c][1] - pl[c][0], fc=CATCOL[c], ec='none'))
    axs.text(xl_ - 0.024, (pl[c][0] + pl[c][1]) / 2, f"{c} ({fr(cv[c] / 1e3, 0)} k)", ha='right', va='center', fontsize=6.0, color=CATCOL[c], fontweight='semibold')
ly = [(pr[s][0] + pr[s][1]) / 2 for s in sts]
for j in range(1, len(ly)): ly[j] = max(ly[j], ly[j - 1] + 0.05)
over = ly[-1] - 0.985
if over > 0:
    ly[-1] -= over
    for j in range(len(ly) - 2, -1, -1): ly[j] = min(ly[j], ly[j + 1] - 0.05)
for s, yl_ in zip(sts, ly):
    axs.add_patch(Rectangle((xr_, pr[s][0]), 0.018, pr[s][1] - pr[s][0], fc=NAVY, ec='none'))
    yc = (pr[s][0] + pr[s][1]) / 2
    axs.plot([xr_ + 0.019, xr_ + 0.03, xr_ + 0.04], [yc, yc, yl_], color=GREY, lw=0.5)
    axs.text(xr_ + 0.044, yl_, f"{s} ({fr(sv[s] / 1e3, 0)} k)", ha='left', va='center', fontsize=6.0, color=INK)
for c in cats:
    for s in sts:
        v = flows.get((c, s), 0)
        if v <= 0: continue
        hgt = H * v / tot; a0, a1 = offl[c], offl[c] + hgt; b0, b1 = offr[s], offr[s] + hgt; offl[c] = a1; offr[s] = b1
        xm = (xl_ + xr_) / 2
        verts = [(xl_, a0), (xm, a0), (xm, b0), (xr_, b0), (xr_, b1), (xm, b1), (xm, a1), (xl_, a1), (xl_, a0)]
        codes = [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.LINETO, Path.CURVE4, Path.CURVE4, Path.CURVE4, Path.CLOSEPOLY]
        axs.add_patch(PathPatch(Path(verts, codes), fc=CATCOL[c], ec='none', alpha=0.45))
axs.set_ylim(-0.01, 1.0)

# ③ tornade
cx, cy = cell(2, 0, "③ Tornade : VAN du scénario de gestion (M FCFA), variables à ±20 %")
a = sub(cx + 0.075, cy + 0.012, 0.155, 0.056)
tor = R['tornado']; base = R['det']['van']
keys = ['Rendement maïs', 'Rendement soja', 'Coût engrais', "Main-d'œuvre", 'Semences', 'Investissement', "Taux d'actualisation"]
labs = {'Rendement maïs': 'Maïs (rendement ou prix)', 'Rendement soja': 'Soja (rendement ou prix)', 'Coût engrais': 'Coût des engrais', "Main-d'œuvre": "Coût main-d'œuvre",
        'Semences': 'Coût des semences', 'Investissement': 'Investissement initial', "Taux d'actualisation": "Taux d'actualisation"}
keys = sorted(keys, key=lambda k: abs(tor[k][1] - tor[k][0]))
for i, k in enumerate(keys):
    lo, hi = tor[k]
    a.barh(i, (lo - base) / 1e6, left=base / 1e6, color=BLUE, height=0.62); a.barh(i, (hi - base) / 1e6, left=base / 1e6, color=GREEN, height=0.62)
    for v in (lo, hi):
        a.text(v / 1e6 + (0.12 if v > base else -0.12), i, fr(v / 1e6, 2), fontsize=6, va='center', ha='left' if v > base else 'right')
a.set_yticks(range(len(keys))); a.set_yticklabels([labs[k] for k in keys], fontsize=6.9); a.axvline(base / 1e6, color=INK, lw=1.2); a.axvline(0, color=RED, lw=1, ls='--')
a.set_xlim(-4.6, 8.8); a.tick_params(axis='x', labelsize=6.6, pad=1)
a.text(1.0, -0.30, f"bleu : −20 % ; vert : +20 % ; VAN déterministe : {fr(base / 1e6, 2)} M FCFA", transform=a.transAxes, fontsize=6.2, color=GREY, ha='right', va='center')

# ④ réseau
cx, cy = cell(3, 0, "④ Réseau des interconnexions et cascades de risques")
axn = fig.add_axes([cx + 0.004, cy + 0.003, CW - 0.008, CH - 0.011]); axn.set_axis_off()
RN = {'Sécheresse': (-0.9, 0.55, 'Climatiques'), 'Ravageurs': (-1.55, 0.05, 'Biologiques'), 'Rendement ↓': (-0.65, -0.05, 'Climatiques'), 'Prix engrais ↑': (-1.5, -0.6, 'Économiques'),
      'Revenu ↓': (0.35, -0.05, 'Économiques'), 'Prix maïs ↓': (0.25, 0.6, 'Commerciaux'), 'Liquidité ↓': (1.05, -0.45, 'Financiers'), 'Défaut de crédit': (0.0, -0.75, 'Financiers'),
      'Pertes au stockage': (1.25, 0.45, 'Logistiques'), 'Dégradation des sols': (-1.95, 0.6, 'Environnementaux')}
RE = [('Sécheresse', 'Rendement ↓'), ('Ravageurs', 'Rendement ↓'), ('Prix engrais ↑', 'Rendement ↓'), ('Rendement ↓', 'Revenu ↓'), ('Prix maïs ↓', 'Revenu ↓'),
      ('Revenu ↓', 'Liquidité ↓'), ('Liquidité ↓', 'Défaut de crédit'), ('Défaut de crédit', 'Prix engrais ↑'), ('Pertes au stockage', 'Revenu ↓'), ('Dégradation des sols', 'Rendement ↓'),
      ('Sécheresse', 'Dégradation des sols'), ('Sécheresse', 'Prix maïs ↓')]
deg = {n: sum(1 for e in RE if n in e) for n in RN}
for u, v in RE:
    (xa, ya, _), (xb, yb, _) = RN[u], RN[v]
    axn.add_patch(FancyArrowPatch((xa, ya), (xb, yb), arrowstyle='-|>', mutation_scale=9, color=RED, lw=1.1, shrinkA=7 + 2.2 * deg[u], shrinkB=7 + 2.2 * deg[v], alpha=0.75,
                                  connectionstyle='arc3,rad=0.12', zorder=2))
for n, (xx, yy, c) in RN.items():
    axn.scatter([xx], [yy], s=60 + 45 * deg[n], color=CATCOL[c], edgecolor='white', lw=1.4, zorder=4)
    axn.text(xx, yy - 0.13 - 0.018 * deg[n], n, ha='center', va='top', fontsize=6.6, fontweight='semibold', color=INK, zorder=5)
axn.set_xlim(-2.35, 1.75); axn.set_ylim(-1.05, 0.95)
axn.text(1.72, -1.02, "taille = nombre de liens", fontsize=6.2, color=GREY, ha='right')

# ⑤ cascade
cx, cy = cell(0, 1, "⑤ Cascade : du chiffre d'affaires au bénéfice net (M FCFA/an)")
a = sub(cx + 0.022, cy + 0.012, 0.21, 0.056)
wf = R['waterfall']; lvl = 0
XL = ['CA maïs', 'CA soja', 'Engrais', 'Semences', "Main-d'œ.", 'Entretien', 'Amortiss.', 'Bénéfice\nnet']
for i, (lab, v) in enumerate(wf):
    lo_, hi_ = sorted([lvl, lvl + v]); a.bar(i, (hi_ - lo_) / 1e6, bottom=lo_ / 1e6, color=GREEN if v > 0 else RED, width=0.7)
    a.text(i, hi_ / 1e6 + 0.12, ('+' if v > 0 else '') + fr(v / 1e6, 2), ha='center', fontsize=6.6)
    if i < len(wf) - 1: a.plot([i + 0.35, i + 0.65], [(lvl + v) / 1e6] * 2, color=GREY, lw=0.8)
    lvl += v
a.bar(len(wf), lvl / 1e6, color=NAVY, width=0.7); a.text(len(wf), lvl / 1e6 + 0.12, fr(lvl / 1e6, 2), ha='center', fontsize=7, fontweight='bold')
a.set_xticks(range(len(wf) + 1)); a.set_xticklabels(XL, fontsize=6.6); a.set_ylim(0, 7.4); a.tick_params(axis='y', labelsize=6.6)
a.text(len(wf) + 0.4, 6.9, "valeurs déterministes (moyennes des lois)", fontsize=6.2, color=GREY, ha='right')

# ⑥ vulnérabilités
cx, cy = cell(1, 1, "⑥ Carte des vulnérabilités : catégorie × étape (k FCFA/an)")
a = sub(cx + 0.040, cy + 0.016, 0.150, 0.052)
Mv = np.array([[flows.get((c, s), 0) / 1e3 for s in G['stages']] for c in cats])
im = a.imshow(np.where(Mv > 0, Mv, np.nan), cmap='YlOrRd', aspect='auto', vmin=0, vmax=400)
a.set_facecolor('#F8FAFC')
a.set_yticks(range(10)); a.set_yticklabels(cats, fontsize=5.8)
a.set_xticks(range(10)); a.set_xticklabels([s if len(s) <= 9 else s[:8] + '.' for s in G['stages']], fontsize=5.8, rotation=35, ha='right')
for i in range(10):
    for j in range(10):
        if Mv[i, j] > 0: a.text(j, i, fr(Mv[i, j], 0), ha='center', va='center', fontsize=5.0, color='white' if Mv[i, j] > 200 else INK)
cb = fig.add_axes([cx + 0.196, cy + 0.016, 0.004, 0.052]); fig.colorbar(im, cax=cb); cb.tick_params(labelsize=5.8)

# ⑦ bulles
cx, cy = cell(2, 1, "⑦ Bulles : probabilité, impact et perte espérée (42 risques)")
a = sub(cx + 0.024, cy + 0.012, 0.135, 0.056)
for r in G['rows']:
    a.scatter(100 * r['p'], 100 * r['impact'] / G['PB'], s=r['el'] / 900, color=CATCOL[r['cat']], alpha=0.65, edgecolor='white', lw=0.5)
a.annotate("Sécheresse", (25, 15), xytext=(33, 14.2), fontsize=6.4, arrowprops=dict(arrowstyle='-', color=GREY, lw=0.6))
a.annotate("Chenille légionnaire\net chute du prix du maïs", (40, 6), xytext=(23, 9.6), fontsize=6.0, arrowprops=dict(arrowstyle='-', color=GREY, lw=0.6))
a.set_xlabel('probabilité annuelle (%)', fontsize=7, labelpad=1); a.set_ylabel('impact (% du produit brut)', fontsize=7); a.tick_params(labelsize=6.5)
a.set_xlim(0, 55); a.set_ylim(0, 17)
kl = blank(cx + 0.165, cy + 0.006, 0.072, 0.064)
for j, c in enumerate(cats):
    kl.scatter([0.06], [0.95 - j * 0.1], s=30, color=CATCOL[c]); kl.text(0.14, 0.95 - j * 0.1, c, fontsize=6.2, va='center')

# ⑧ ESG
cx, cy = cell(3, 1, "⑧ Tableau de bord ESG et résilience")
kg = blank(cx + 0.004, cy + 0.003, CW - 0.008, CH - 0.011)
kg.text(0.47, 0.95, "actuelle", fontsize=6.8, color=RED, fontweight='bold', ha='center'); kg.text(0.63, 0.95, "gestion", fontsize=6.8, color=GREEN, fontweight='bold', ha='center')
bB, bG = R['base'], R['B']
ESG = [('E', 'Pertes post-récolte moyennes', '10 %', '5 %', 0.5), ('E', 'Part de légumineuse (soja)', '40 %', '40 %', 0.4),
       ('E', 'Empreinte N₂O + urée (kg CO₂e/t maïs)', '133', '133', 0.45),
       ('S', 'Années à flux net négatif', f"{fr(100 * bB['p_bad_year'], 1)} %", f"{fr(100 * bG['p_bad_year'], 1)} %", 1 - bG['p_bad_year']),
       ('S', "Main-d'œuvre (FCFA/ha)", '220 000', '150 000', 0.68),
       ('G', 'Diversification (Gini-Simpson)', '0,48', '0,48', 0.48),
       ('G', 'Résilience : P(VAN > 0)', f"{fr(100 * bB['p_pos'], 1)} %", f"{fr(100 * bG['p_pos'], 1)} %", bG['p_pos']),
       ('G', 'Perte espérée (M FCFA/an)', M(G['EL']), M(G['EL_B']), 1 - G['EL_B'] / G['EL'])]
for i, (k, t, u, v, f) in enumerate(ESG):
    yy = 0.85 - i * 0.104
    kg.text(0.012, yy, k, fontsize=7, fontweight='bold', color='white', va='center', ha='center',
            bbox=dict(boxstyle='round,pad=0.18', fc=GREEN if k == 'E' else BLUE if k == 'S' else '#6D4C41', ec='none'))
    kg.text(0.04, yy, t, fontsize=6.6, va='center', color=INK)
    kg.text(0.47, yy, u, fontsize=6.8, va='center', ha='center', color=RED); kg.text(0.63, yy, v, fontsize=6.8, va='center', ha='center', color=GREEN, fontweight='bold')
    kg.add_patch(Rectangle((0.72, yy - 0.03), 0.26, 0.06, fc='#E2E8F0', ec='none')); kg.add_patch(Rectangle((0.72, yy - 0.03), 0.26 * f, 0.06, fc=GREEN if f > 0.6 else LGREEN if f > 0.4 else ORANGE, ec='none'))
kg.text(0.72, 0.95, "score (0 à 1)", fontsize=6.4, color=GREY)
kg.text(0.0, 0.0, "Gini-Simpson = 1 − Σ s² ; empreinte : N₂O direct (EF1 0,01 ; PRG 273) + 100 kg d'urée, 76 kg N/ha (hypothèse).", fontsize=5.9, color=GREY, style='italic')

# =========================================================== PARTIE 9 : CAS PRATIQUE TOGO
x0, y0, w0, h0 = 0.012, 0.135, 0.976, 0.097
panel(x0, y0, w0, h0, 9, "Cas pratique : exploitation maïs-soja de 10 hectares dans la région des Plateaux au Togo", GREEN)
axt = blank(x0 + 0.006, y0 + 0.004, 0.30, h0 - 0.017)
put_emoji(axt, '🌽', 0.03, 0.93, zoom=0.17); put_emoji(axt, '🫘', 0.085, 0.93, zoom=0.17)
axt.text(0.13, 0.93, "Hypothèses (données de l'énoncé)", fontsize=9.8, fontweight='bold', color=GREEN, va='center')
hyp = ["6 ha maïs : rendement triangulaire (1,8 ; 2,7 ; 4,5) t/ha, moyenne 3", "4 ha soja : rendement triangulaire (1,0 ; 1,3 ; 2,2) t/ha, moyenne 1,5",
       "Prix : maïs N(220 000 ; 30 000), soja N(350 000 ; 40 000) FCFA/t", "Engrais : log-normale, moyenne 325 000 FCFA/ha (CV 20 %)",
       "Semences 120 000 et main-d'œuvre 220 000 FCFA/ha", "Investissement 5 000 000 FCFA ; horizon 10 ans ; r = 12 % (tiré dans U(10 ; 14 %))"]
for i, t in enumerate(hyp): axt.text(0.0, 0.80 - i * 0.098, '▪ ' + t, fontsize=7.9, color=INK, va='center')
sb = ("Scénario de gestion intégrée : engrais ciblé (soja 50 000 FCFA/ha), semences de soja 60 000 FCFA/ha, mécanisation (main-d'œuvre 150 000 FCFA/ha, "
      "entretien 350 000 FCFA/an, motoculteur renouvelé en année 5), warrantage (+14 % sur le prix du maïs), sacs hermétiques (pertes 5 % au lieu de 10 %).")
for k, ln in enumerate(textwrap.wrap(sb, 112)): axt.text(0.0, 0.195 - k * 0.075, ln, fontsize=7.0, color=BLUE, va='center', fontweight='semibold' if k == 0 else 'normal')
axk = blank(x0 + 0.318, y0 + 0.004, 0.355, h0 - 0.017)
cols = [0.0, 0.47, 0.75]
axk.text(cols[0], 0.94, "Indicateur (10 000 itérations)", fontsize=9, fontweight='bold', color=NAVY, va='center')
axk.text(cols[1], 0.94, "Situation actuelle", fontsize=9, fontweight='bold', color=RED, va='center'); axk.text(cols[2], 0.94, "Gestion des risques", fontsize=9, fontweight='bold', color=GREEN, va='center')
b, B = R['base'], R['B']
tab = [("VAN moyenne (M FCFA)", M(b['van_mean']), M(B['van_mean'])), ("Probabilité VAN > 0", f"{fr(100 * b['p_pos'], 1)} %", f"{fr(100 * B['p_pos'], 1)} %"),
       ("TRI moyen", f"non défini ({fr(100 * b['tri_nan'], 0)} % des tirages)", f"{fr(100 * B['tri_mean'], 1)} %"), ("ROI moyen (flux net annuel / investissement)", f"{fr(100 * b['roi'], 1)} %", f"{fr(100 * B['roi'], 1)} %"),
       ("Ratio bénéfices-coûts (BCR)", fr(b['bcr'], 2), fr(B['bcr'], 2)), ("Bénéfice net annuel moyen (M FCFA)", M(b['bn']), M(B['bn'])),
       ("VaR 5 % / CVaR 5 % de la VAN (M FCFA)", f"{M(b['var5'], 1)} / {M(b['cvar5'], 1)}", f"{M(B['var5'], 1)} / {M(B['cvar5'], 1)}"),
       ("Perte maximale probable (P1, M FCFA)", M(b['pmp'], 1), M(B['pmp'], 1)), ("Probabilité de perte (VAN < 0)", f"{fr(100 * b['p_loss'], 1)} %", f"{fr(100 * B['p_loss'], 1)} %")]
for i, (t, u, v) in enumerate(tab):
    yy = 0.835 - i * 0.092
    if i % 2 == 0: axk.add_patch(Rectangle((-0.005, yy - 0.046), 1.0, 0.092, fc='#F1F5F9', ec='none'))
    axk.text(cols[0], yy, t, fontsize=7.9, color=INK, va='center'); axk.text(cols[1], yy, u, fontsize=7.9, color=RED, va='center', fontweight='semibold')
    axk.text(cols[2], yy, v, fontsize=8.1, color=GREEN, va='center', fontweight='bold')
axk.text(0.0, 0.0, "VaR et PMP : quantiles de la VAN (valeurs négatives = pertes) ; BCR = VA recettes / VA (coûts + investissements − valeur résiduelle).", fontsize=6.3, color=GREY, style='italic', va='bottom')
a = sub(x0 + 0.700, y0 + 0.020, 0.100, 0.053, "VAN selon le rendement moyen du maïs", fs=8.6)
sc = R['scatter']; s_ = a.scatter(sc['ym'], sc['van'], s=2.5, c=np.array(sc['pm']), cmap='viridis', alpha=0.6)
a.axhline(0, color=RED, lw=1, ls='--'); a.set_xlabel('rendement moyen sur 10 ans (t/ha)', fontsize=6.6, labelpad=1); a.set_ylabel('VAN (M FCFA)', fontsize=6.6); a.tick_params(labelsize=6.2)
cb = fig.add_axes([x0 + 0.803, y0 + 0.020, 0.003, 0.053]); fig.colorbar(s_, cax=cb); cb.tick_params(labelsize=5.6); cb.set_ylabel('prix moyen du maïs (k FCFA/t)', fontsize=5.6)
a = sub(x0 + 0.870, y0 + 0.020, 0.098, 0.053, "Markowitz : part du soja", fs=8.6)
mk = np.array(R['markowitz']); a.plot(mk[:, 2] / 1e6, mk[:, 1] / 1e6, color=BLUE, marker='o', ms=2.5)
for xs_, mu_, sd_ in mk[[0, 8, 10]]:
    a.annotate(f"{fr(xs_, 0)} ha soja", (sd_ / 1e6, mu_ / 1e6), xytext=(4, 2), textcoords='offset points', fontsize=6.2, color=NAVY)
a.set_xlabel('écart-type de la marge (M FCFA/an)', fontsize=6.6, labelpad=1); a.set_ylabel('marge espérée (M FCFA/an)', fontsize=6.6); a.tick_params(labelsize=6.2)
BGAX.text(x0 + 0.705, y0 + 0.0045, f"PL (terre, rotation, sécurité alimentaire, travail) : optimum 5 ha maïs + 5 ha soja ; marge {M(R['lp']['z'])} contre {M(R['lp']['z_cur'])} M FCFA/an (6/4).",
          fontsize=6.3, color=INK)
BGAX.text(x0 + 0.705, y0 + 0.0005 + 0.0005, "Soja dominant ; moins de 4 ha de soja viole la contrainte de travail. Données simulées, à actualiser.", fontsize=6.3, color=GREY, style='italic')

# =========================================================== PARTIE 10 : COCKPIT
x0, y0, w0, h0 = 0.012, 0.024, 0.47, 0.106
panel(x0, y0, w0, h0, 10, "Tableau de bord exécutif d'aide à la décision", NAVY)
ka = blank(x0 + 0.004, y0 + 0.004, w0 - 0.008, h0 - 0.017)
KPI = [("Profit net", f"{M(B['bn'])} M", 'FCFA/an', 0.62, GREEN), ("VAN", f"{M(B['van_mean'])} M", 'FCFA (moyenne)', 0.66, GREEN), ("TRI", f"{fr(100 * B['tri_mean'], 1)} %", 'seuil : 12 %', 0.70, GREEN),
       ("BCR", fr(B['bcr'], 2), 'seuil : 1', 0.55, '#9CCC65'), ("ROI", f"{fr(100 * B['roi'], 1)} %", 'par an', 0.72, GREEN), ("Rendement", "3,0 t/ha", 'maïs (moyenne)', 0.55, '#9CCC65'),
       ("Productivité", f"{fr(B['cf'] / 10 / 1e3, 0)} k", 'FCFA de flux/ha/an', 0.60, GREEN), ("Résilience", f"{fr(100 * B['p_pos'], 0)}/100", '= 100 × P(VAN>0)', B['p_pos'], GREEN),
       ("Durabilité*", "68/100", 'indice composite', 0.68, '#9CCC65'), ("Risque global", f"{fr(100 * B['p_loss'], 1)} %", 'P(perte) : modéré', 0.40, ORANGE),
       ("ESG*", "66/100", 'indice composite', 0.66, '#9CCC65'), ("Empreinte", "133 kg", 'CO₂e/t de maïs', 0.45, ORANGE)]
for i, (t, v, u, f, c) in enumerate(KPI):
    cx_ = 0.083 + (i % 6) * 0.1668; cy_ = 0.70 if i < 6 else 0.21
    rbox(ka, cx_ - 0.077, cy_ - 0.18, 0.154, 0.44, '#F8FAFC', '#CBD5E1', lw=1, r=0.02)
    ka.text(cx_, cy_ + 0.19, t, ha='center', fontsize=8.6, fontweight='bold', color=NAVY)
    th = np.linspace(np.pi, 0, 50); rr = 0.05
    ka.plot(cx_ + rr * np.cos(th), cy_ + 0.02 + rr * 2.2 * np.sin(th), color='#E2E8F0', lw=5.5, solid_capstyle='round')
    th2 = np.linspace(np.pi, np.pi * (1 - f), 50); ka.plot(cx_ + rr * np.cos(th2), cy_ + 0.02 + rr * 2.2 * np.sin(th2), color=c, lw=5.5, solid_capstyle='round')
    ka.text(cx_, cy_ - 0.05, v, ha='center', fontsize=10, fontweight='black', color=INK); ka.text(cx_, cy_ - 0.14, u, ha='center', fontsize=6.4, color=GREY)
ka.text(0.0, -0.045, "Scénario de gestion des risques. * indices composites indicatifs (pondération experte) ; jauges : position relative au seuil ; empreinte : IPCC Tier 1, N₂O direct et urée, par t de rendement brut.", fontsize=6.4, color=GREY, style='italic')

# =========================================================== PARTIE 11 : PROCESSUS
x0, y0, w0, h0 = 0.488, 0.024, 0.255, 0.106
panel(x0, y0, w0, h0, 11, "Processus décisionnel", '#00695C')
ap_ = blank(x0 + 0.004, y0 + 0.004, w0 - 0.008, h0 - 0.017)
steps = ['Identification des risques', 'Quantification', 'Analyse statistique', 'Simulation Monte Carlo', 'Optimisation stochastique', 'Choix stratégique',
         'Mise en œuvre', 'Suivi-évaluation', 'Adaptation', 'Résilience', 'Création de valeur durable']
for i, s in enumerate(steps):
    col_ = i // 6; row = i % 6
    xx = 0.02 + col_ * 0.50; yy = 0.91 - row * 0.165
    c = plt.cm.viridis(0.15 + 0.07 * i)
    rbox(ap_, xx, yy - 0.06, 0.42, 0.12, c, 'none', r=0.03)
    ap_.text(xx + 0.03, yy, f"{i + 1}", fontsize=9.5, fontweight='black', color='white', va='center')
    ap_.text(xx + 0.085, yy, s, fontsize=8.2, fontweight='semibold', color='white', va='center')
    if i < 10 and i != 5:
        ap_.add_patch(FancyArrowPatch((xx + 0.21, yy - 0.062), (xx + 0.21, yy - 0.103), arrowstyle='-|>', mutation_scale=9, color=GREY, lw=1.3))
ap_.add_patch(FancyArrowPatch((0.44, 0.91 - 5 * 0.165), (0.52, 0.91), connectionstyle='arc3,rad=-0.3', arrowstyle='-|>', mutation_scale=10, color=GREY, lw=1.3))
ap_.add_patch(FancyArrowPatch((0.935, 0.91 - 4 * 0.165), (0.935, 0.91 - 1 * 0.165), connectionstyle='arc3,rad=0.6', arrowstyle='-|>', mutation_scale=9, color=ORANGE, lw=1.3, ls='--'))
ap_.text(0.985, 0.495, "boucle d'apprentissage", fontsize=6.2, color=ORANGE, rotation=90, va='center', ha='center')

# =========================================================== PARTIE 12 : RÉFÉRENCES
x0, y0, w0, h0 = 0.749, 0.024, 0.239, 0.106
panel(x0, y0, w0, h0, 12, "Fondements théoriques", '#6D4C41')
ar = blank(x0 + 0.004, y0 + 0.004, w0 - 0.008, h0 - 0.017)
refs = ["Knight (1921), Risk, Uncertainty and Profit", "Von Neumann et Morgenstern (1944), Theory of Games and Economic Behavior",
        "Markowitz (1952), Portfolio Selection, Journal of Finance", "Hazell et Norton (1986), Mathematical Programming for Economic", "      Analysis in Agriculture",
        "Hardaker, Lien, Anderson et Huirne (2015), Coping with Risk in Agriculture", "Rockafellar et Uryasev (2000), Optimization of Conditional VaR",
        "Saaty (1980), AHP ; Hwang et Yoon (1981), TOPSIS", "FAO, Banque mondiale, OCDE, IFPRI : gestion des risques agricoles"]
for i, t in enumerate(refs):
    yy = 0.94 - i * 0.108
    if not t.startswith(' '): ar.text(0.0, yy, '▪', fontsize=8.5, color='#6D4C41', va='center')
    ar.text(0.035, yy, t.strip(), fontsize=7.2, color=INK, va='center')

# =========================================================== PIED
BGAX.text(0.5, 0.0145, "Avertissement : hypothèses et données simulées, évaluations expertes indicatives, à des fins pédagogiques ; résultats calculés par simulation (10 000 itérations, implémentation Python équivalente au code Stata), à actualiser par des données de terrain avant toute décision.",
          ha='center', fontsize=8.4, color=GREY, style='italic')
BGAX.text(0.5, 0.0055, "Kossi Nevame AGBENU · Agroéconomiste et data scientist · agbeknekoss@gmail.com · linkedin.com/in/kossi-nevame-agbenu · ORCID 0009-0008-9729-619X",
          ha='center', fontsize=9.2, color=NAVY, fontweight='semibold')

fig.savefig('Serie15_infographie.png', dpi=DPI, facecolor=BG)
fig.savefig('Serie15_infographie.pdf', facecolor=BG)
print('ok')
