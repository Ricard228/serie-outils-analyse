# -*- coding: utf-8 -*-
"""Insere les scenes dessinees dans chaque video sans recalculer les scenes existantes (concat sans reencodage)."""
import sys, os, subprocess, importlib, numpy as np, soundfile as sf
sys.path.insert(0, '/home/claude/video'); sys.path.insert(0, '/home/claude/video/chrono'); sys.path.insert(0, '/home/claude/article/scripts'); sys.path.insert(0, '/home/claude/video/ill')
from run_chrono import ORDER, SRC
from wb import *
import wb
from cards import head
ILL = {}
for m in ('ill_a', 'ill_b', 'ill_c'):
    try: ILL.update(importlib.import_module(m).ILL)
    except ModuleNotFoundError: pass
def parts_of(n, key):
    k = len(SRC[key][2]); ins = {}
    for j, (after, fn) in enumerate(ILL.get(n, [])): ins.setdefault(after, []).append(f'ill{j}')
    parts = ['card']
    for i in range(k): parts += [f's{i:02d}'] + ins.get(i, [])
    return parts
def run(n, key, titre, slug, mode):
    titre = titre or SRC[key][0]; od = os.path.join(wb.D, 'out', f'chrono_{n:02d}'); hd = head(n, titre)
    for j, (after, fn) in enumerate(ILL.get(n, [])):
        if mode == 'prev':
            print(n, j, 'hauteur', render_scene(fn(), hd, None, None, preview=os.path.join(wb.D, 'out', 'prev_ill', f'{n:02d}_{j}.png')), flush=True)
        elif mode in ('render', 'all'):
            d = render_scene(fn(), hd, os.path.join(od, f'ill{j}.mp4'), os.path.join(od, f'ill{j}.wav')); print('  scene', n, j, round(d, 1), 's', flush=True)
    if mode not in ('all', 'join'): return
    parts = parts_of(n, key)
    for q in parts: assert os.path.exists(os.path.join(od, q + '.mp4')) and os.path.exists(os.path.join(od, q + '.wav')), (n, q)
    with open(os.path.join(od, 'list3.txt'), 'w') as fh:
        for q in parts: fh.write(f"file '{q}.mp4'\n")
    wav = np.concatenate([sf.read(os.path.join(od, q + '.wav'), dtype='float32')[0] for q in parts]); sf.write(os.path.join(od, 'audio3.wav'), wav, SR)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(od, 'list3.txt'), '-c', 'copy', os.path.join(od, 'video3.mp4')])
    final = os.path.join(wb.D, 'out', 'final3', f'{n:02d}_{slug}.mp4'); os.makedirs(os.path.dirname(final), exist_ok=True)
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(od, 'video3.mp4'), '-i', os.path.join(od, 'audio3.wav'), '-map', '0:v', '-map', '1:a',
                           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', final + '.tmp.mp4'])
    os.replace(final + '.tmp.mp4', final); print('OK', n, final, round(len(wav) / SR, 1), 's', flush=True)
if __name__ == '__main__':
    mode = sys.argv[1]; which = [int(x) for x in sys.argv[2:]] or [o[0] for o in ORDER]
    os.makedirs(os.path.join(wb.D, 'out', 'prev_ill'), exist_ok=True)
    for n, key, titre, slug in ORDER:
        if n in which: run(n, key, titre, slug, mode)
