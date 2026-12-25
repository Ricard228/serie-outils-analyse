# -*- coding: utf-8 -*-
"""Carte de titre avec le nom de l'auteur, ajoutee en tete de chaque video sans recalculer les autres scenes."""
import sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/video'); sys.path.insert(0, '/home/claude/video/chrono'); sys.path.insert(0, '/home/claude/article/scripts')
from run_chrono import ORDER, SRC
from wb import *
import wb
AUTEUR = "Kossi Nevame AGBENU"
TITRES = "Ing. Agronome – UL     ·     MSc. Économiste – UTS     ·     MSc. Data Scientist – HEC Rabat"
def card(n, titre):
    narr = ("Causalité en économétrie : du hasard au choix. Vidéo d'ouverture : " + titre[0].lower() + titre[1:] + "." if n == 0
            else f"Épisode {n}. {titre}.")
    num = "Vidéo d'ouverture" if n == 0 else f"Épisode {n}"
    sc = S("Causalité en économétrie : du hasard au choix", [B(narr,
        Sp(50), T(num, 50, 'o', center=True), T(titre, 68, 'b', bold=True, center=True), Sp(26),
        T("Question   ·   hypothèse   ·   code Stata   ·   lecture   ·   pièges", 40, 'k', center=True), Sp(70),
        T(AUTEUR, 64, 'b', bold=True, center=True), T(TITRES, 38, 'k', center=True),
        T("Série vidéo  ·  codes Stata 19.5", 30, 'gris', center=True))])
    sc.hold = 100; return sc
def head(n, titre): return ("Ouverture · " if n == 0 else f"Épisode {n} · ") + titre
def assemble(n, key, titre, slug, preview=False):
    titre = titre or SRC[key][0]; od = os.path.join(wb.D, 'out', f'chrono_{n:02d}'); sc = card(n, titre)
    if preview:
        print(n, 'hauteur', render_scene(sc, head(n, titre), None, None, preview=os.path.join(od, 'prev_card.png'))); return
    render_scene(sc, head(n, titre), os.path.join(od, 'card.mp4'), os.path.join(od, 'card.wav'))
    k = len(SRC[key][2]); parts = ['card'] + [f's{i:02d}' for i in range(k)]
    for q in parts: assert os.path.exists(os.path.join(od, q + '.mp4')) and os.path.exists(os.path.join(od, q + '.wav')), (n, q)
    with open(os.path.join(od, 'list2.txt'), 'w') as fh:
        for q in parts: fh.write(f"file '{q}.mp4'\n")
    wav = np.concatenate([sf.read(os.path.join(od, q + '.wav'), dtype='float32')[0] for q in parts]); sf.write(os.path.join(od, 'audio2.wav'), wav, SR)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(od, 'list2.txt'), '-c', 'copy', os.path.join(od, 'video2.mp4')])
    final = os.path.join(wb.D, 'out', 'final', f'{n:02d}_{slug}.mp4'); os.makedirs(os.path.dirname(final), exist_ok=True)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(od, 'video2.mp4'), '-i', os.path.join(od, 'audio2.wav'), '-map', '0:v', '-map', '1:a',
                           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', final + '.tmp.mp4'])
    os.replace(final + '.tmp.mp4', final); print('OK', n, final, round(len(wav) / SR, 1), 's', flush=True)
if __name__ == '__main__':
    mode = sys.argv[1]; which = [int(x) for x in sys.argv[2:]] or [o[0] for o in ORDER]
    for n, key, titre, slug in ORDER:
        if n in which: assemble(n, key, titre, slug, preview=(mode == 'prev'))
