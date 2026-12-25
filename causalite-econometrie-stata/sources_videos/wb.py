# -*- coding: utf-8 -*-
"""Moteur de video 'tableau blanc' : trace progressif synchronise sur une narration de synthese."""
import os, re, hashlib, subprocess, math, io
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
import soundfile as sf

W, H, FPS = 1920, 1080, 30
BAND_Y = 984                      # debut du bandeau de sous-titres
SR = 24000; SPF = SR // FPS       # 800 echantillons par image
D = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(D, 'fonts')
HAND = os.path.join(FD, 'caveat-latin-700-normal.ttf'); HANDB = os.path.join(FD, 'caveat-latin-700-normal.ttf'); HS = 1.22
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'; MONOB = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
COL = dict(k=(34, 34, 34), b=(31, 78, 121), r=(192, 57, 43), g=(46, 125, 50), o=(200, 110, 20), gris=(110, 110, 110))
BOARD_BG = (253, 253, 250)
_cmap = set(TTFont(HAND).getBestCmap().keys())
_fc = {}
def font(path, size):
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

def runs(text):
    """Decoupe le texte en segments (police manuscrite ou police de repli)."""
    out = []; cur = ''; mode = None
    for ch in text:
        m = (ord(ch) in _cmap) or ch == ' '
        if mode is None or m == mode: cur += ch
        else: out.append((cur, mode)); cur = ch
        mode = m
    if cur: out.append((cur, mode))
    return out

def hand_width(text, size, bold=False):
    w = 0
    for seg, ok in runs(text):
        f = font(HANDB if bold else HAND, int(size * HS)) if ok else font(SANS, int(size * .8))
        w += f.getlength(seg)
    return w

def draw_hand(d, x, y, text, size, color, bold=False):
    for seg, ok in runs(text):
        f = font(HANDB if bold else HAND, int(size * HS)) if ok else font(SANS, int(size * .8))
        d.text((x, y + (0 if ok else size * .30)), seg, font=f, fill=color, stroke_width=(1 if bold and ok else 0), stroke_fill=color)
        x += f.getlength(seg)

def wrap_hand(text, size, maxw, bold=False):
    lines = []
    for para in text.split('\n'):
        words = re.split(r'(?<=\S) (?=\S)', para); cur = ''
        for w in words:
            t = (cur + ' ' + w) if cur else w
            if hand_width(t, size, bold) <= maxw or not cur: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

# ------------------------------------------------------------------ elements
class El:
    col = 'F'; gap = 22; pen = False
    def place(self, x, y, w): self.x, self.y, self.w = x, y, w
    def strips(self): return [(self.x, self.y, self.x + self.wd, self.y + self.h, self.dur)]

class T(El):
    """Texte manuscrit."""
    pen = True
    def __init__(self, text, size=50, color='k', bold=False, col='F', center=False, indent=0, gap=18):
        self.text, self.size, self.color, self.bold, self.col, self.center, self.indent, self.gap = text, size, COL[color], bold, col, center, indent, gap
    def measure(self, w):
        self.lines = wrap_hand(self.text, self.size, w - self.indent, self.bold); self.lh = int(self.size * 1.32)
        self.h = self.lh * len(self.lines); self.wd = w; return self.h
    def draw(self, img):
        d = ImageDraw.Draw(img); self._st = []
        for i, l in enumerate(self.lines):
            lw = hand_width(l, self.size, self.bold)
            x = self.x + self.indent + ((self.w - self.indent - lw) / 2 if self.center else 0)
            yy = self.y + i * self.lh
            draw_hand(d, x, yy, l, self.size, self.color, self.bold)
            self._st.append((int(x) - 4, yy, int(x + lw) + 8, yy + self.lh + 6, max(.25, len(l) / 42.0)))
    def strips(self): return self._st

class Mono(El):
    """Panneau a chasse fixe (code ou sortie Stata)."""
    bg = (255, 249, 227); border = (201, 180, 88); label = 'Code Stata'; fg = (30, 30, 30); labcol = (150, 120, 20)
    def __init__(self, lines, size=34, tag=None, col='F'):
        self.lines = lines if isinstance(lines, list) else lines.split('\n'); self.size = size; self.tag = tag; self.col = col
    def measure(self, w):
        f = font(MONO, self.size); self.cw = f.getlength('M'); n = max(len(l) for l in self.lines)
        while self.cw * n + 44 > w and self.size > 14:
            self.size -= 1; f = font(MONO, self.size); self.cw = f.getlength('M')
        self.lh = int(self.size * 1.34); self.pad = 20; self.top = 30
        self.wd = int(self.cw * n + 2 * self.pad + 4); self.h = self.top + self.lh * len(self.lines) + self.pad; return self.h
    def draw(self, img):
        d = ImageDraw.Draw(img); x0 = self.x + (self.w - self.wd) // 2 if self.center_panel else self.x; self.px = x0
        d.rounded_rectangle((x0, self.y + 12, x0 + self.wd, self.y + self.h), 8, fill=self.bg, outline=self.border, width=3)
        lf = font(SANSB, 20); lw = lf.getlength(self.label)
        d.rounded_rectangle((x0 + 18, self.y, x0 + 18 + lw + 20, self.y + 28), 6, fill=self.border)
        d.text((x0 + 28, self.y + 2), self.label, font=lf, fill=(255, 255, 255))
        f = font(MONO, self.size); fb = font(MONOB, self.size); self._st = [(x0, self.y, x0 + self.wd + 2, self.y + self.top + 2, .15)]
        for i, l in enumerate(self.lines):
            yy = self.y + self.top + i * self.lh + 4
            self.draw_line(d, x0 + self.pad, yy, l, f, fb)
            self._st.append((x0, self.y + self.top + i * self.lh + 2, x0 + self.wd + 2, self.y + self.top + (i + 1) * self.lh + (self.pad + 2 if i == len(self.lines) - 1 else 2), self.line_dur(l)))
    center_panel = True
    def draw_line(self, d, x, y, l, f, fb):
        if l.strip().startswith('*'): d.text((x, y), l, font=f, fill=(90, 130, 90)); return
        m = re.match(r'^()(\S+)(.*)$', l)
        if m:
            d.text((x, y), m.group(1), font=f, fill=self.fg); x2 = x + f.getlength(m.group(1))
            d.text((x2, y), m.group(2), font=fb, fill=COL['b']); d.text((x2 + fb.getlength(m.group(2)), y), m.group(3), font=f, fill=self.fg)
        else: d.text((x, y), l, font=f, fill=self.fg)
    def line_dur(self, l): return max(.3, len(l) / 55.0)
    def strips(self): return self._st
    def cell(self, line, c0, c1):
        return (self.px + self.pad + int(c0 * self.cw) - 8, self.y + self.top + line * self.lh + 1, self.px + self.pad + int(c1 * self.cw) + 8, self.y + self.top + (line + 1) * self.lh + 3)

class C(Mono): pass
class O(Mono):
    bg = (243, 245, 247); border = (120, 135, 150); label = 'Sortie Stata'
    def draw_line(self, d, x, y, l, f, fb): d.text((x, y), l, font=f, fill=self.fg)
    def line_dur(self, l): return .16

class I(El):
    """Image (courbe) ; h = hauteur voulue."""
    def __init__(self, path, h=520, col='F', frame=True, gap=22):
        self.path, self.hh, self.col, self.frame, self.gap = path, h, col, frame, gap
    def measure(self, w):
        im = Image.open(os.path.join(D, 'img', self.path) if not os.path.isabs(self.path) else self.path).convert('RGB')
        r = min(self.hh / im.height, (w - 8) / im.width); self.im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
        self.wd, self.h = self.im.width + 8, self.im.height + 8; self.dur = .8; return self.h
    def draw(self, img):
        x0 = self.x + (self.w - self.wd) // 2; d = ImageDraw.Draw(img)
        if self.frame: d.rectangle((x0, self.y, x0 + self.wd - 1, self.y + self.h - 1), fill=(255, 255, 255), outline=(150, 150, 150), width=2)
        img.paste(self.im, (x0 + 4, self.y + 4)); self._x0 = x0
    def strips(self): return [(self._x0, self.y, self._x0 + self.wd, self.y + self.h, self.dur)]

class M(El):
    """Formule (mathtext)."""
    def __init__(self, tex, size=54, color='b', col='F', gap=22):
        self.tex, self.size, self.color, self.col, self.gap = tex, size, color, col, gap
    def measure(self, w):
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        plt.rcParams['mathtext.fontset'] = 'cm'
        fig = plt.figure(figsize=(1, 1), dpi=100); c = tuple(v / 255 for v in COL[self.color])
        fig.text(0, 0, '$' + self.tex + '$', fontsize=self.size * .72, color=c)
        buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=100, transparent=True, bbox_inches='tight', pad_inches=.06); plt.close(fig)
        self.im = Image.open(buf).convert('RGBA')
        if self.im.width > w:
            r = w / self.im.width; self.im = self.im.resize((int(w), int(self.im.height * r)), Image.LANCZOS)
        self.wd, self.h = self.im.size; self.dur = max(.5, self.wd / 900); return self.h
    def draw(self, img):
        self._x0 = self.x + (self.w - self.wd) // 2; img.paste(self.im, (self._x0, self.y), self.im)
    def strips(self): return [(self._x0, self.y, self._x0 + self.wd, self.y + self.h, self.dur)]

class Hl(El):
    """Encadre rouge autour de caracteres d'un panneau (tag, ligne, c0, c1)."""
    col = None
    def __init__(self, tag, line, c0, c1, color='r'): self.tag, self.line, self.c0, self.c1, self.color = tag, line, c0, c1, COL[color]
    def draw(self, img, tags):
        self.box = tags[self.tag].cell(self.line, self.c0, self.c1)
        ImageDraw.Draw(img).rounded_rectangle(self.box, 10, outline=self.color, width=5)
    def strips(self): x0, y0, x1, y1 = self.box; return [(x0 - 3, y0 - 3, x1 + 4, y1 + 4, .35)]

class Sp(El):
    """Espace vertical."""
    def __init__(self, h, col='F'): self.hh, self.col = h, col
    def measure(self, w): self.h = self.hh; self.wd = 0; return self.h
    def draw(self, img): pass
    def strips(self): return []

class B:
    """Temps de la scene : narration + elements a reveler."""
    def __init__(self, narr, *els): self.narr, self.els = narr, list(els)

class S:
    def __init__(self, title, beats, split=None): self.title, self.beats, self.split = title, beats, split

# ------------------------------------------------------------------ voix
_k = None
REPL = [(r'kg/ha', 'kilos par hectare'), (r'(\d)\s?%', r'\1 pour cent'), (r'\bStata\b', 'Stata'), (r'−', 'moins '), (r'\bvs\b', 'contre'),
        (r'\bATE\b', 'effet moyen'), (r'\bp\s?=\s?', 'p égale '), (r'≈', 'environ '), (r'×', ' fois '), (r'(\d)\s(\d{3})\b', r'\1\2')]
def tts(text):
    global _k
    t = text
    for a, b in REPL: t = re.sub(a, b, t)
    key = hashlib.md5(('v2|' + t).encode()).hexdigest(); p = os.path.join(D, 'cache', key + '.wav')
    if not os.path.exists(p):
        if _k is None:
            from kokoro_onnx import Kokoro
            _k = Kokoro(os.path.join(D, 'kokoro-v1.0.onnx'), os.path.join(D, 'voices-v1.0.bin'))
        s, sr = _k.create(t, voice='ff_siwis', speed=0.96, lang='fr-fr'); assert sr == SR
        # retirer les silences de bord
        a = np.abs(s); idx = np.where(a > 0.01)[0]
        if len(idx): s = s[max(0, idx[0] - 1200): idx[-1] + 2400]
        sf.write(p, s, SR)
    s, _ = sf.read(p, dtype='float32'); return s

def sentences(text):
    return [x.strip() for x in re.split(r'(?<=[.!?…])\s+', text.strip()) if x.strip()]

# ------------------------------------------------------------------ rendu
def clean_board(ep_title):
    img = Image.new('RGB', (W, H), BOARD_BG); d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W - 1, BAND_Y - 1), outline=(190, 195, 200), width=10)
    d.rectangle((0, BAND_Y, W, H), fill=(38, 50, 64))
    f = font(SANS, 22); d.text((W - 36 - f.getlength(ep_title), 22), ep_title, font=f, fill=(150, 155, 160))
    return img

def band(text):
    img = Image.new('RGB', (W, H - BAND_Y), (38, 50, 64)); d = ImageDraw.Draw(img)
    if text:
        f = font(SANS, 37); words = text.split(' '); lines = []; cur = ''
        for w in words:
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= W - 120 or not cur: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
        if len(lines) > 2:   # reduire la police si besoin
            f = font(SANS, 31); lines = []; cur = ''
            for w in words:
                t = (cur + ' ' + w).strip()
                if f.getlength(t) <= W - 100 or not cur: cur = t
                else: lines.append(cur); cur = w
            lines.append(cur)
        lh = 44 if len(lines) <= 2 else 31; y = (H - BAND_Y - lh * len(lines)) // 2 - 2
        for i, l in enumerate(lines): d.text(((W - f.getlength(l)) / 2, y + i * lh), l, font=f, fill=(245, 245, 245))
    return np.asarray(img).tobytes()

def layout_scene(sc, ep_title):
    """Place tous les elements ; retourne l'image finale et la hauteur utilisee."""
    img = clean_board(ep_title); tags = {}
    title = T(sc.title, 60, 'b', bold=True)
    X0, WF = 70, W - 140; sp = sc.split or 0.5; gapc = 40
    cols = {'F': (X0, WF), 'L': (X0, int(WF * sp) - gapc // 2), 'R': (X0 + int(WF * sp) + gapc // 2, WF - int(WF * sp) - gapc // 2)}
    cur = {'L': 34, 'R': 34}
    seq = [[title] + sc.beats[0].els] + [b.els for b in sc.beats[1:]]
    for els in seq:
        for e in els:
            if isinstance(e, Hl): e.draw(img, tags); continue
            x, w = cols[e.col]; e.measure(w)
            if e.col == 'F': y = max(cur['L'], cur['R'])
            else: y = cur[e.col]
            e.place(x, y, w); e.draw(img)
            if getattr(e, 'tag', None): tags[e.tag] = e
            ny = y + e.h + e.gap
            if e.col == 'F': cur['L'] = cur['R'] = ny
            else: cur[e.col] = ny
    return img, max(cur.values()), seq

def ease(t): return t

def render_scene(sc, ep_title, out_mp4, out_wav, preview=None):
    final, used, seq = layout_scene(sc, ep_title)
    if used > BAND_Y - 6: print('  ATTENTION debordement vertical:', sc.title, used)
    if preview: final.save(preview); return used
    base = np.asarray(clean_board(ep_title)).copy(); cur = base.copy()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out_mp4 + '.tmp.mp4'], stdin=subprocess.PIPE)
    audio = []; nframes = [0]; state = {'top': None, 'dirty': True}
    def emit(bandb, pen=None):
        if pen is not None:
            px, py = pen; x0, y0 = max(0, px - 12), max(0, py - 12); patch = cur[y0:y0 + 24, x0:x0 + 24].copy()
            cv2.circle(cur, (px, py), 9, (60, 60, 60), -1, cv2.LINE_AA); cv2.circle(cur, (px, py), 5, (20, 20, 20), -1, cv2.LINE_AA)
            ff.stdin.write(cur[:BAND_Y].tobytes()); cur[y0:y0 + 24, x0:x0 + 24] = patch; state['dirty'] = True
        else:
            if state['dirty']: state['top'] = cur[:BAND_Y].tobytes(); state['dirty'] = False
            ff.stdin.write(state['top'])
        ff.stdin.write(bandb); nframes[0] += 1
    empty = band('')
    # image complete apres chaque element (pour les revelations)
    work = clean_board(ep_title); tags = {}
    for bi, (beat, els) in enumerate(zip(sc.beats, seq)):
        # audio et sous-titres du temps
        sents = sentences(beat.narr); sched = []; f0 = 0; a_beat = []
        for s_ in sents:
            a = tts(s_); n = int(math.ceil(len(a) / SPF)) + 7
            buf = np.zeros(n * SPF, dtype='float32'); buf[:len(a)] = a; a_beat.append(buf)
            sched.append((f0, f0 + n, band(s_))); f0 += n
        N = f0 + 9
        # plan de revelation : ('w' volet | 's' trait | 'c' pastilles | 'p' pause, duree, ...)
        plan = []
        for e in els:
            if isinstance(e, Hl): e.draw(work, tags)
            else:
                e.draw(work)
                if getattr(e, 'tag', None): tags[e.tag] = e
            if hasattr(e, 'ops'): plan.extend(e.ops); continue
            after = np.asarray(work)
            for (x0, y0, x1, y1, dur) in e.strips():
                x0, y0, x1, y1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1)), min(BAND_Y, int(y1))
                plan.append(('w', dur, x0, y0, x1, y1, after[y0:y1, x0:x1].copy(), e.pen))
        tot = sum(p[1] for p in plan); start = 5
        budget = max(1.0, (N - start) / FPS * 0.82)
        scale = min(1.0, budget / tot) if tot > 0 else 1.0
        MINF = {'w': 2, 's': 2, 'c': 1, 'p': 1}
        ns = [max(MINF[p[0]], int(round(p[1] * scale * FPS))) for p in plan]
        if start + sum(ns) + 6 > N: N = start + sum(ns) + 6
        a_beat.append(np.zeros((N - f0) * SPF, dtype='float32')); audio.append(np.concatenate(a_beat))
        def bandat(f):
            for a_, b_, bb in sched:
                if a_ <= f < b_: return bb
            return sched[-1][2] if sched and f < N - 4 else empty
        def penpos(x, y): return (int(min(max(x, 14), W - 14)), int(min(max(y, 14), BAND_Y - 14)))
        f = 0
        while f < start: emit(bandat(f)); f += 1
        for p, n in zip(plan, ns):
            if p[0] == 'w':
                _, dur, x0, y0, x1, y1, patch, pen = p; xp = x0
                for i in range(1, n + 1):
                    xe = x0 + int((x1 - x0) * ease(i / n))
                    if xe > xp: cur[y0:y1, xp:xe] = patch[:, xp - x0:xe - x0]; state['dirty'] = True; xp = xe
                    emit(bandat(f), penpos(xe, (y0 + y1) // 2) if pen and i < n else None); f += 1
            elif p[0] == 's':
                _, dur, P, mask, col, wd = p; m = len(P) - 1; kp = 0
                for i in range(1, n + 1):
                    k = int(round(m * i / n))
                    for j in range(kp, k):
                        if mask[j]: cv2.line(cur, (int(P[j][0]), int(P[j][1])), (int(P[j + 1][0]), int(P[j + 1][1])), col, wd, cv2.LINE_AA)
                    if k > kp: state['dirty'] = True; kp = k
                    emit(bandat(f), penpos(P[k][0], P[k][1]) if i < n else None); f += 1
            elif p[0] == 'c':
                _, dur, discs = p; kp = 0
                for i in range(1, n + 1):
                    k = int(round(len(discs) * i / n))
                    for (cx, cy, r, col) in discs[kp:k]: cv2.circle(cur, (int(cx), int(cy)), int(r), col, -1, cv2.LINE_AA)
                    if k > kp: state['dirty'] = True; kp = k
                    emit(bandat(f)); f += 1
            else:
                for i in range(n): emit(bandat(f)); f += 1
        while f < N: emit(bandat(f)); f += 1
    # tenue puis fondu vers le tableau propre
    hold = getattr(sc, 'hold', 14)
    for _ in range(hold): emit(empty)
    last = cur.copy()
    for i in range(1, 13):
        cv2.addWeighted(last, 1 - i / 12, base, i / 12, 0, dst=cur); state['dirty'] = True; emit(empty)
    audio.append(np.zeros((hold + 12) * SPF, dtype='float32'))
    ff.stdin.close(); assert ff.wait() == 0
    os.replace(out_mp4 + '.tmp.mp4', out_mp4)
    a = np.concatenate(audio); assert len(a) == nframes[0] * SPF, (len(a), nframes[0] * SPF)
    sf.write(out_wav, a, SR); return nframes[0] / FPS

def build(ep_title, scenes, name, preview_only=False, final_name=None):
    od = os.path.join(D, 'out', name); os.makedirs(od, exist_ok=True); durs = []
    for i, sc in enumerate(scenes):
        if preview_only:
            u = render_scene(sc, ep_title, None, None, preview=os.path.join(od, f'prev_{i:02d}.png')); print(i, sc.title, 'hauteur', u); continue
        d = render_scene(sc, ep_title, os.path.join(od, f's{i:02d}.mp4'), os.path.join(od, f's{i:02d}.wav')); durs.append(d); print(i, sc.title, round(d, 1), flush=True)
    if preview_only: return
    with open(os.path.join(od, 'list.txt'), 'w') as fh:
        for i in range(len(scenes)): fh.write(f"file 's{i:02d}.mp4'\n")
    wav = np.concatenate([sf.read(os.path.join(od, f's{i:02d}.wav'), dtype='float32')[0] for i in range(len(scenes))]); sf.write(os.path.join(od, 'audio.wav'), wav, SR)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(od, 'list.txt'), '-c', 'copy', os.path.join(od, 'video.mp4')])
    final = os.path.join(D, 'out', (final_name or name) + '.mp4')
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(od, 'video.mp4'), '-i', os.path.join(od, 'audio.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', final + '.tmp.mp4'])
    os.replace(final + '.tmp.mp4', final); print('TOTAL', round(sum(durs), 1), 's ->', final)
