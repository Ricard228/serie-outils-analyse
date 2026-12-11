"""Schémas des architectures de réseaux de neurones (MLP à plongements, FT-Transformer)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch

PROJET = Path(__file__).resolve().parent.parent.parent
FIG = PROJET / "figures"
plt.rcParams["font.family"] = ["Book Antiqua", "DejaVu Sans"]
NAVY, BLEU, ORANGE, VERT, VIOLET, GRIS = "#1F3864", "#4C72B0", "#DD8452", "#55A868", "#8172B3", "#9AA5B1"


def boite(ax, x, y, w, h, txt, fc, ec=NAVY, fs=10, tc="white", bold=True, r=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.004,rounding_size={r}", fc=fc, ec=ec, lw=1.2, zorder=3))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold" if bold else "normal", zorder=4)


def fleche(ax, x1, y1, x2, y2, c=NAVY, lw=1.4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=13, color=c, lw=lw, zorder=2))


# ======================================================================= MLP (nœuds et connexions)
fig, ax = plt.subplots(figsize=(13, 7.2)); ax.set_xlim(0, 13); ax.set_ylim(0, 7.2); ax.axis("off")
couches = [  # (x, nb de nœuds dessinés, couleur, titre, sous-titre)
    (2.9, 9, ORANGE, "Concaténation", "71 dimensions\n(34 plongements\n+ 37 numériques)"),
    (5.2, 8, BLEU, "Couche cachée 1", "Linéaire → BatchNorm\n→ SiLU → Dropout"),
    (7.4, 8, BLEU, "Couche cachée 2", "Linéaire → BatchNorm\n→ SiLU → Dropout"),
    (9.5, 6, BLEU, "Couche cachée 3", "Linéaire → BatchNorm\n→ SiLU → Dropout"),
    (11.4, 1, "#C44E52", "Sortie", "Sigmoïde\nP(pauvre)"),
]
pos = []
for x, n, c, t, st in couches:
    ys = np.linspace(1.5, 5.7, n) if n > 1 else np.array([3.6])
    pos.append((x, ys, c))
for (x1, y1s, _), (x2, y2s, _) in zip(pos[:-1], pos[1:]):
    for a in y1s:
        for b in y2s:
            ax.plot([x1, x2], [a, b], color=GRIS, lw=0.35, alpha=0.6, zorder=1)
for (x, ys, c), (_, n, _, t, st) in zip(pos, couches):
    for k, yy in enumerate(ys):
        if n > 3 and k == n // 2:
            ax.text(x, yy, "⋮", ha="center", va="center", fontsize=16, color=NAVY, zorder=4); continue
        ax.add_patch(Circle((x, yy), 0.17, fc=c, ec=NAVY, lw=1, zorder=3))
    ax.text(x, 6.25, t, ha="center", fontsize=11, fontweight="bold", color=NAVY)
    ax.text(x, 0.55, st, ha="center", va="center", fontsize=8.6, color="#333333")
# entrées : variables catégorielles -> plongements ; numériques
cats = ["Région", "Milieu", "Sexe CM", "Éducation CM", "CSP CM", "Branche CM", "Statut matrimonial", "Statut logement"]
for k, nm in enumerate(cats):
    yy = 6.0 - k * 0.42
    boite(ax, 0.1, yy - 0.15, 1.15, 0.3, nm, "#FBE5D6", ec=ORANGE, fs=7.5, tc="#7A3E12", bold=False, r=0.05)
    ax.add_patch(FancyBboxPatch((1.45, yy - 0.12), 0.5, 0.24, boxstyle="round,pad=0.01", fc=ORANGE, ec=NAVY, lw=0.8, zorder=3))
    ax.text(1.7, yy, "emb", ha="center", va="center", fontsize=6.5, color="white", zorder=4)
    fleche(ax, 1.25, yy, 1.45, yy, lw=0.8); ax.plot([1.95, 2.72], [yy, 3.6 + (yy - 4.5) * 0.5], color=ORANGE, lw=0.6, alpha=0.7)
boite(ax, 0.1, 1.3, 1.85, 0.75, "37 variables numériques\n(standardisées)", "#DDEBF7", ec=BLEU, fs=8, tc=NAVY)
ax.plot([1.95, 2.72], [1.67, 2.6], color=BLEU, lw=0.8)
ax.text(1.0, 6.65, "Variables d'entrée", ha="center", fontsize=11, fontweight="bold", color=NAVY)
ax.text(6.5, 7.0, "Perceptron multicouche à plongements d'entités (entity embeddings)", ha="center", fontsize=14, fontweight="bold", color=NAVY)
ax.text(8.3, 6.62, "Largeur 128-128-64 (configuration de référence) · AdamW · One-Cycle LR · arrêt précoce sur l'AUC de validation",
        ha="center", fontsize=9, style="italic", color="#444444")
fig.savefig(FIG / "schema_mlp.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# ======================================================================= FT-Transformer (blocs)
fig, ax = plt.subplots(figsize=(13, 7.6)); ax.set_xlim(0, 13); ax.set_ylim(0, 7.6); ax.axis("off")
ax.text(6.5, 7.35, "FT-Transformer : tokenisation des variables et encodeur Transformer", ha="center", fontsize=14, fontweight="bold", color=NAVY)
# 1) entrées
boite(ax, 0.2, 4.9, 1.9, 0.8, "8 variables\ncatégorielles", "#FBE5D6", ec=ORANGE, tc="#7A3E12", fs=9)
boite(ax, 0.2, 3.3, 1.9, 0.8, "37 variables\nnumériques", "#DDEBF7", ec=BLEU, tc=NAVY, fs=9)
boite(ax, 2.5, 4.9, 1.9, 0.8, "Plongement\n$E_j(x_j) \\in \\mathbb{R}^{32}$", ORANGE, fs=9)
boite(ax, 2.5, 3.3, 1.9, 0.8, "Projection\n$x_j W_j + b_j \\in \\mathbb{R}^{32}$", BLEU, fs=9)
fleche(ax, 2.1, 5.3, 2.5, 5.3); fleche(ax, 2.1, 3.7, 2.5, 3.7)
ax.text(3.45, 6.0, "Feature Tokenizer", ha="center", fontsize=10.5, fontweight="bold", color=NAVY)
# 2) séquence de jetons
xs = np.linspace(4.9, 6.1, 6)
for k, xx in enumerate(xs):
    c = "#C44E52" if k == 0 else (ORANGE if k < 3 else BLEU)
    lab = "[CLS]" if k == 0 else ("…" if k == 3 else f"t{k}" if k < 3 else f"t{k+40}")
    boite(ax, xx - 0.1, 3.6, 0.2, 1.8, "", c, r=0.03)
    ax.text(xx, 3.35, lab, ha="center", fontsize=7.5, color=NAVY, rotation=0)
fleche(ax, 4.4, 5.3, 4.75, 4.8); fleche(ax, 4.4, 3.7, 4.75, 4.2)
ax.text(5.5, 5.75, "46 jetons (1 + 45)", ha="center", fontsize=9.5, fontweight="bold", color=NAVY)
# 3) encodeur ×2
ax.add_patch(FancyBboxPatch((6.7, 1.7), 3.6, 5.0, boxstyle="round,pad=0.02,rounding_size=0.08", fc="#F3F0FA", ec=VIOLET, lw=1.8, ls="--", zorder=1))
ax.text(8.5, 6.45, "Bloc encodeur Transformer  × 2", ha="center", fontsize=10.5, fontweight="bold", color=VIOLET)
etapes = [(5.65, "LayerNorm", GRIS), (4.85, "Attention multi-têtes\n(4 têtes, d = 32)", VIOLET), (4.05, "⊕  connexion résiduelle", "#B4A7D6"),
          (3.25, "LayerNorm", GRIS), (2.45, "Réseau feed-forward\n(64, GELU, dropout 0,15)", VIOLET)]
for yy, t, c in etapes:
    boite(ax, 7.1, yy - 0.3, 2.8, 0.6, t, c, fs=9, tc="white" if c != "#B4A7D6" else NAVY)
for (y1, _, _), (y2, _, _) in zip(etapes[:-1], etapes[1:]):
    fleche(ax, 8.5, y1 - 0.3, 8.5, y2 + 0.3, lw=1)
boite(ax, 7.1, 1.72, 2.8, 0.34, "⊕  connexion résiduelle", "#B4A7D6", fs=8.5, tc=NAVY)
fleche(ax, 8.5, 2.15, 8.5, 2.06, lw=1)
fleche(ax, 6.2, 4.5, 7.1, 5.65)
# 4) tête de classification
boite(ax, 10.7, 4.5, 2.1, 0.7, "Sortie du jeton\n[CLS]", "#C44E52", fs=9)
boite(ax, 10.7, 3.4, 2.1, 0.7, "LayerNorm\n→ Linéaire", GRIS, fs=9)
boite(ax, 10.7, 2.3, 2.1, 0.7, "Sigmoïde\nP(pauvre)", "#C44E52", fs=10)
fleche(ax, 9.9, 1.9, 10.7, 4.8); fleche(ax, 11.75, 4.5, 11.75, 4.1); fleche(ax, 11.75, 3.4, 11.75, 3.0)
ax.text(6.5, 0.9, "L'auto-attention permet à chaque variable d'interagir avec toutes les autres ; le jeton [CLS] agrège l'information pour la prédiction.\n"
        "Entraînement : AdamW (taux max 10⁻³), One-Cycle LR, arrêt précoce sur l'AUC de validation ; 21 569 paramètres.",
        ha="center", fontsize=9, style="italic", color="#444444")
fig.savefig(FIG / "schema_ft_transformer.png", dpi=300, bbox_inches="tight"); plt.close(fig)
print("OK schémas")


