# -*- coding: utf-8 -*-
"""Dessins animes au trait pour le tableau blanc : chaque trait est trace par le stylo, au rythme de la narration.
Un Canvas reserve une zone ; chaque Layer (un par temps de narration) y ajoute ses traits."""
import math
import numpy as np, cv2
from PIL import Image, ImageDraw
from wb import El, COL, draw_hand, hand_width

PEN = 640.0                                   # vitesse du stylo, pixels par seconde
LIGHT = dict(b=(205, 225, 243), r=(248, 214, 208), g=(211, 235, 212), o=(250, 226, 190), gris=(226, 226, 226), k=(190, 190, 190),
             j=(252, 243, 190), w=(253, 253, 250))
def rgb(c): return COL[c] if isinstance(c, str) else tuple(c)
def light(c): return LIGHT[c] if isinstance(c, str) else tuple(c)

def hand(pts, wob, rs, step=6.0):
    """Reechantillonne une ligne brisee et lui donne un leger tremble de main (extremites exactes)."""
    pts = np.asarray(pts, float)
    d = np.hypot(np.diff(pts[:, 0]), np.diff(pts[:, 1])); s = np.concatenate([[0.0], np.cumsum(d)]); L = float(s[-1])
    if L < 1e-6: return np.vstack([pts[:1], pts[:1]]), 1.0
    n = max(2, int(L / step) + 1); t = np.linspace(0, L, n)
    P = np.stack([np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1])], 1)
    if wob > 0 and L > 30:
        m = max(3, int(L / 55) + 2); tc = np.linspace(0, L, m)
        ox = rs.normal(0, wob, m); oy = rs.normal(0, wob, m); ox[0] = ox[-1] = oy[0] = oy[-1] = 0
        P[:, 0] += np.interp(t, tc, ox); P[:, 1] += np.interp(t, tc, oy)
    return P, L

class Canvas:
    def __init__(self, h=830, col='F'):
        self.h, self.col, self.n, self.pos, self.rs = h, col, 0, None, np.random.RandomState(7)
    def layer(self):
        L = Layer(self, self.n == 0); self.n += 1; return L

class Layer(El):
    pen = True
    def __init__(self, cv, first):
        self.cv, self.first, self.col, self.gap, self.items = cv, first, cv.col, (8 if first else 0), []
    def measure(self, w): self.h = self.cv.h if self.first else 0; self.wd = w; return self.h
    def place(self, x, y, w):
        if self.first: self.cv.pos = (x, y, w)
        self.x, self.y, self.w = self.cv.pos
    def strips(self): return []
    # ------------------------------------------------------------ primitives
    def line(self, pts, c='k', w=5, dash=False, dur=None, wob=1.5):
        P, L = hand(pts, wob, self.cv.rs)
        self.items.append(('s', P, rgb(c), w, dash, dur if dur is not None else max(.14, L / PEN))); return self
    def curve(self, f, x0, x1, n=40, **kw):
        xs = np.linspace(x0, x1, n); return self.line([(x, f(x)) for x in xs], **kw)
    def arrow(self, a, b, c='k', w=5, dash=False, bend=0.0, head=24, both=False, dur=None):
        a, b = np.asarray(a, float), np.asarray(b, float); v = b - a; L = np.hypot(*v) + 1e-9
        if bend:
            ctl = (a + b) / 2 + bend * L * np.array([v[1], -v[0]]) / L
            ts = np.linspace(0, 1, 24)[:, None]; pts = (1 - ts) ** 2 * a + 2 * ts * (1 - ts) * ctl + ts ** 2 * b
            d1 = b - ctl; d0 = a - ctl
        else: pts = np.vstack([a, b]); d1 = v; d0 = -v
        self.line(pts, c, w, dash, dur)
        def tip(p, d):
            ang = math.atan2(d[1], d[0])
            for s in (+1, -1):
                q = (p[0] - head * math.cos(ang + s * .45), p[1] - head * math.sin(ang + s * .45))
                self.line([q, tuple(p)], c, w, False, .07, wob=0)
        tip(b, d1)
        if both: tip(a, d0)
        return self
    def ellipse(self, ctr, rx, ry, c='k', w=5, fill=None, dash=False, alpha=1.0, dur=None):
        cx, cy = ctr
        if fill is not None:
            poly = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 48)]
            self.items.append(('f', np.asarray(poly), light(fill), alpha, .05))
        ts = np.linspace(-math.pi / 2 - .15, 1.5 * math.pi + .12, 60)
        return self.line([(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in ts], c, w, dash, dur, wob=min(1.5, rx / 30))
    def circle(self, ctr, r, **kw): return self.ellipse(ctr, r, r, **kw)
    def rect(self, x0, y0, x1, y1, c='k', w=5, fill=None, alpha=1.0, dash=False, dur=None):
        if fill is not None: self.items.append(('f', np.asarray([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float), light(fill), alpha, .05))
        if c is None: return self
        return self.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0 - 2)], c, w, dash, dur)
    def fill(self, pts, c='b', alpha=.45, dur=.3):
        self.items.append(('f', np.asarray(pts, float), light(c), alpha, dur)); return self
    def dots(self, pts, r=10, c='b', dur=None):
        self.items.append(('c', [(x, y, r, rgb(c)) for x, y in pts], dur if dur is not None else max(.1, .05 * len(pts)))); return self
    def text(self, x, y, s, size=44, c='k', anchor='l', bold=False, dur=None):
        """y = milieu vertical de la ligne ; anchor l | c | r."""
        self.items.append(('t', x, y, s, size, rgb(c), bold, anchor, dur if dur is not None else max(.22, len(s) / 44.0))); return self
    def pause(self, d): self.items.append(('p', d)); return self
    # ------------------------------------------------------------ pictogrammes
    def person(self, x, y, s=60, c='k', fill=None, w=4, dash=False):
        """Personnage : tete et buste ; (x, y) = milieu de la base, s = hauteur."""
        r = .2 * s; hy = y - s + r; ts = np.linspace(math.pi, 2 * math.pi, 22)
        body = [(x + .40 * s * math.cos(t), y + .56 * s * math.sin(t)) for t in ts]
        if fill is not None:
            self.items.append(('f', np.asarray(body + [(x + .40 * s, y), (x - .40 * s, y)]), light(fill), 1.0, .03))
            self.items.append(('f', np.asarray([(x + r * math.cos(t), hy + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)]), light(fill), 1.0, .03))
        self.line([(x + r * math.cos(t), hy + r * math.sin(t)) for t in np.linspace(-1.7, 4.7, 26)], c, w, dash, .10, wob=0)
        self.line([(x - .40 * s, y)] + body + [(x + .40 * s, y), (x - .40 * s, y)], c, w, dash, .14, wob=0); return self
    def plant(self, x, y, h, c='g', w=5):
        """Plant de mais : tige et feuilles ; (x, y) = pied, h = hauteur."""
        self.line([(x, y), (x + 3, y - h)], c, w + 1, dur=.25)
        k = max(2, int(h / 70))
        for i in range(k):
            yy = y - h * (i + .8) / (k + .6); s = 1 if i % 2 == 0 else -1; L = 46 + 10 * (k - i)
            self.line([(x, yy), (x + s * L * .5, yy - 26), (x + s * L, yy - 6)], c, w, dur=.12, wob=0)
        self.ellipse((x + 3, y - h - 16), 9, 20, c='o', w=4, fill='j', dur=.12); return self
    def cross(self, x, y, s=26, c='r', w=7):
        self.line([(x - s, y - s), (x + s, y + s)], c, w, dur=.10, wob=0); self.line([(x + s, y - s), (x - s, y + s)], c, w, dur=.10, wob=0); return self
    def check(self, x, y, s=26, c='g', w=7):
        return self.line([(x - s, y), (x - s * .3, y + s * .7), (x + s, y - s * .8)], c, w, dur=.16, wob=0)
    def axes(self, x0, y0, x1, y1, xl=None, yl=None, c='k', size=40):
        """Repere : origine (x0, y0) en bas a gauche, (x1, y1) en haut a droite."""
        self.arrow((x0, y0), (x1, y0), c, 5); self.arrow((x0, y0), (x0, y1), c, 5)
        if xl: self.text(x1, y0 + 38, xl, size, c, 'r')
        if yl: self.text(x0 + 16, y1 - 6, yl, size, c, 'l')
        return self
    def node(self, x, y, lab, sub=None, c='b', r=62, fill=True, dash=False, size=58, subsize=40, subdy=None, subanchor='c'):
        self.circle((x, y), r, c=c, w=5, fill=(c if fill else None), dash=dash)
        self.text(x, y - 2, lab, size, c, 'c', bold=True)
        if sub: self.text(x, y + (subdy if subdy is not None else r + 34), sub, subsize, c, subanchor)
        return self
    def link(self, a, b, r=62, rb=None, gapp=8, **kw):
        """Fleche entre deux noeuds circulaires, arretee au bord des cercles."""
        a, b = np.asarray(a, float), np.asarray(b, float); v = b - a; L = np.hypot(*v); u = v / L; rb = r if rb is None else rb
        return self.arrow(a + u * (r + gapp), b - u * (rb + gapp + 4), **kw)
    def grid(self, x0, y0, nr, nc, cw, ch, c='gris', w=3, fills=None):
        """Tableau nr x nc ; fills = {(i, j): couleur}."""
        for (i, j), col in (fills or {}).items():
            self.items.append(('f', np.asarray([(x0 + j * cw, y0 + i * ch), (x0 + (j + 1) * cw, y0 + i * ch), (x0 + (j + 1) * cw, y0 + (i + 1) * ch),
                                                (x0 + j * cw, y0 + (i + 1) * ch)], float), light(col), 1.0, .03))
        for i in range(nr + 1): self.line([(x0, y0 + i * ch), (x0 + nc * cw, y0 + i * ch)], c, w, dur=.09)
        for j in range(nc + 1): self.line([(x0 + j * cw, y0), (x0 + j * cw, y0 + nr * ch)], c, w, dur=.09)
        return self
    def cells(self, x0, y0, cw, ch, lst, col, alpha=1.0, dur=.05):
        for (i, j) in lst:
            self.items.append(('f', np.asarray([(x0 + j * cw + 3, y0 + i * ch + 3), (x0 + (j + 1) * cw - 2, y0 + i * ch + 3), (x0 + (j + 1) * cw - 2, y0 + (i + 1) * ch - 2),
                                                (x0 + j * cw + 3, y0 + (i + 1) * ch - 2)], float), light(col), alpha, dur))
        return self
    # ------------------------------------------------------------ rendu
    def draw(self, img):
        ox, oy = self.x, self.y; arr = np.array(img); self.ops = []; Hh, Ww = arr.shape[:2]
        for it in self.items:
            k = it[0]
            if k == 's':
                _, P, col, wd, dash, dur = it
                Q = np.round(P + [ox, oy]).astype(np.int32); m = len(Q) - 1
                mask = [(j % 5) < 3 for j in range(m)] if dash else [True] * m
                for j in range(m):
                    if mask[j]: cv2.line(arr, (int(Q[j][0]), int(Q[j][1])), (int(Q[j + 1][0]), int(Q[j + 1][1])), col, wd, cv2.LINE_AA)
                self.ops.append(('s', dur, Q, mask, col, wd))
            elif k == 'c':
                _, discs, dur = it; D = [(int(x + ox), int(y + oy), r, col) for (x, y, r, col) in discs]
                for (cx, cy, r, col) in D: cv2.circle(arr, (cx, cy), int(r), col, -1, cv2.LINE_AA)
                self.ops.append(('c', dur, D))
            elif k == 'f':
                _, poly, col, alpha, dur = it; Q = np.round(poly + [ox, oy]).astype(np.int32)
                x0, y0 = max(0, Q[:, 0].min() - 2), max(0, Q[:, 1].min() - 2); x1, y1 = min(Ww, Q[:, 0].max() + 3), min(Hh, Q[:, 1].max() + 3)
                roi = arr[y0:y1, x0:x1]; ov = roi.copy(); cv2.fillPoly(ov, [Q - [x0, y0]], col, cv2.LINE_AA)
                arr[y0:y1, x0:x1] = cv2.addWeighted(ov, alpha, roi, 1 - alpha, 0)
                self.ops.append(('w', dur, x0, y0, x1, y1, arr[y0:y1, x0:x1].copy(), False))
            elif k == 't':
                _, x, y, s, size, col, bold, anchor, dur = it
                tw = hand_width(s, size, bold); xx = x + ox - (tw / 2 if anchor == 'c' else tw if anchor == 'r' else 0); yy = y + oy - size * .70
                pil = Image.fromarray(arr); draw_hand(ImageDraw.Draw(pil), xx, yy, s, size, col, bold); arr = np.array(pil)
                x0, y0, x1, y1 = max(0, int(xx) - 4), max(0, int(yy) - 2), min(Ww, int(xx + tw) + 8), min(Hh, int(yy + size * 1.5) + 4)
                self.ops.append(('w', dur, x0, y0, x1, y1, arr[y0:y1, x0:x1].copy(), True))
            elif k == 'p': self.ops.append(('p', it[1]))
        img.paste(Image.fromarray(arr))
