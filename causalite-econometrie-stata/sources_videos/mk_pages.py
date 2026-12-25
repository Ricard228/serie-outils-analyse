# -*- coding: utf-8 -*-
"""Page de lecture en ligne (GitHub Pages) de la serie video : un lecteur, 33 videos, un lien par video (?v=NN)."""
import os, sys, json, shutil, subprocess, html
sys.path.insert(0, '/home/claude/video'); sys.path.insert(0, '/home/claude/video/chrono'); sys.path.insert(0, '/home/claude/article/scripts')
from run_chrono import ORDER, SRC
WT = '/home/claude/gh-pages-wt'; D = os.path.join(WT, 'causalite'); SRCV = '/home/claude/video/out/final3'
PER = {0: "Ouverture", 1: "I. Les fondations (années 1920 à 1983)", 7: "II. La révolution de la crédibilité (1985 à 2010)", 20: "III. La frontière récente (2018 à aujourd'hui)"}
SHORT = json.load(open('/home/claude/video/out/liens_courts.json')) if os.path.exists('/home/claude/video/out/liens_courts.json') else {}
if os.path.isdir(D): shutil.rmtree(D)
os.makedirs(os.path.join(D, 'videos'))
V = []; tot = 0
for n, key, titre, slug in ORDER:
    titre = titre or SRC[key][0]; f = f"{n:02d}_{slug}.mp4"; src = os.path.join(SRCV, f); shutil.copy(src, os.path.join(D, 'videos', f))
    s = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]).decode()); tot += s
    V.append(dict(n=f"{n:02d}", t=titre, f='videos/' + f, d=f"{int(s // 60)} min {int(round(s % 60)):02d} s", p=PER.get(n, ''), s=SHORT.get(f"{n:02d}", '')))
shutil.copy('/home/claude/article/article.pdf', os.path.join(D, 'article.pdf')); shutil.copy('/home/claude/article/didacticiel.pdf', os.path.join(D, 'didacticiel.pdf'))
GH = 'https://github.com/Ricard228/serie-outils-analyse/tree/main/causalite-econometrie-stata'
lst = ""
for v in V:
    if v['p']: lst += f'<h3>{html.escape(v["p"])}</h3>\n'
    lab = "Ouverture" if v['n'] == '00' else "Épisode " + str(int(v['n']))
    lst += f'<a class="ep" id="ep{v["n"]}" href="?v={v["n"]}"><b>{v["n"]}</b><span>{html.escape(v["t"])}<small>{lab} · {v["d"]}</small></span></a>\n'
page = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Causalité en économétrie : du hasard au choix (série vidéo, Stata 19.5)</title>
<meta name="description" content="Trente-trois vidéos sur tableau blanc consacrées aux méthodes d'évaluation d'impact, de l'expérimentation randomisée aux méthodes quasi expérimentales récentes, avec codes Stata 19.5, article et didacticiel.">
<style>
  :root { --navy:#1B2A63; --lime:#A6CE39; --ink:#1F2937; --grey:#6B7280; --bg:#F5F7FB; }
  * { box-sizing:border-box; }
  body { margin:0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; background:var(--bg); color:var(--ink); }
  header { background:var(--navy); color:#fff; padding:20px 16px; border-bottom:5px solid var(--lime); }
  header p { margin:0; color:var(--lime); font-weight:700; font-size:14px; }
  header h1 { margin:6px 0 0; font-size:clamp(20px,3.2vw,30px); line-height:1.25; }
  main { max-width:1000px; margin:0 auto; padding:20px 16px 40px; }
  video { width:100%; aspect-ratio:16/9; border-radius:10px; background:#000; box-shadow:0 6px 24px rgba(0,0,0,.15); }
  h2 { font-size:clamp(18px,2.6vw,24px); margin:16px 0 4px; color:var(--navy); }
  h3 { font-size:15px; color:var(--grey); text-transform:uppercase; letter-spacing:.04em; margin:22px 0 8px; }
  .meta { color:var(--grey); font-size:14px; margin:0 0 14px; }
  a { color:var(--navy); font-weight:600; }
  .nav, .links { display:flex; flex-wrap:wrap; gap:8px; margin:10px 0 6px; }
  .nav a, .links a { padding:8px 14px; background:#fff; border:2px solid var(--lime); border-radius:8px; text-decoration:none; }
  .nav a.off { visibility:hidden; }
  a.ep { display:flex; gap:12px; align-items:center; background:#fff; border-left:6px solid #E5E7EB; border-radius:8px; padding:10px 14px; margin:6px 0; text-decoration:none; box-shadow:0 2px 8px rgba(0,0,0,.05); }
  a.ep b { font-size:18px; color:var(--grey); min-width:28px; }
  a.ep span { display:block; } a.ep small { display:block; font-weight:400; color:var(--grey); margin-top:2px; }
  a.ep.on { border-left-color:var(--lime); background:#F3F9E3; } a.ep.on b { color:var(--navy); }
  footer { font-size:13px; color:var(--grey); border-top:1px solid #E5E7EB; padding-top:14px; margin-top:28px; }
</style>
</head>
<body>
<header>
  <p>Série vidéo · Outils d'analyse quantitative en économie agricole</p>
  <h1>Causalité en économétrie : du hasard au choix. Méthodes d'évaluation d'impact et codes Stata 19.5</h1>
</header>
<main>
  <video id="lecteur" controls preload="metadata" playsinline></video>
  <h2 id="titre"></h2>
  <p class="meta" id="meta"></p>
  <div class="nav"><a id="prec" href="#">← Vidéo précédente</a><a id="suiv" href="#">Vidéo suivante →</a><a id="direct" href="#">Ouvrir le fichier vidéo</a></div>
  <div class="links">
    <a href="article.pdf">📄 Article (PDF, 79 pages)</a>
    <a href="didacticiel.pdf">📘 Didacticiel (PDF, 33 pages)</a>
    <a href="__GH__/dofiles">💻 Do-files Stata et journal d'exécution</a>
    <a href="__GH__">📂 Dossier complet sur GitHub</a>
  </div>
  <h2>Les 33 vidéos, dans l'ordre chronologique des méthodes</h2>
  <p class="meta">Durée totale : __TOT__ minutes · voix off de synthèse en français · sous-titres incrustés · données simulées à des fins pédagogiques</p>
__LIST__
  <noscript><p>Sans JavaScript, ouvrez directement les fichiers du dossier <a href="videos/">videos/</a> depuis <a href="__GH__/videos">GitHub</a>.</p></noscript>
  <footer>
    Kossi Nevame AGBENU · Ing. Agronome (UL) · MSc Économiste (UTS) · MSc Data Scientist (HEC Rabat) ·
    <a href="https://orcid.org/0009-0008-9729-619X">ORCID</a> ·
    <a href="https://www.linkedin.com/in/kossi-nevame-agbenu">LinkedIn</a><br>
    Synthèse méthodologique originale, inspirée de la conférence Nobel de Guido Imbens (2021). Les commandes signalées « à valider » dans le dossier GitHub n'ont pas encore été exécutées sous Stata. Les scènes « L'idée en image » sont des schémas de principe.
  </footer>
</main>
<script>
const V = __JSON__;
const q = new URLSearchParams(location.search).get('v') || '00';
let i = V.findIndex(x => x.n === String(q).padStart(2, '0')); if (i < 0) i = 0;
const v = V[i], L = document.getElementById('lecteur');
L.src = v.f;
document.getElementById('titre').textContent = (v.n === '00' ? 'Ouverture · ' : 'Épisode ' + parseInt(v.n, 10) + ' · ') + v.t;
document.getElementById('meta').textContent = v.d + (v.s ? ' · lien court : ' + v.s : '');
document.title = v.n + ' · ' + v.t + ' · Causalité en économétrie';
const P = document.getElementById('prec'), S = document.getElementById('suiv');
if (i > 0) P.href = '?v=' + V[i - 1].n; else P.className = 'off';
if (i < V.length - 1) S.href = '?v=' + V[i + 1].n; else S.className = 'off';
document.getElementById('direct').href = v.f;
const E = document.getElementById('ep' + v.n); if (E) E.className = 'ep on';
</script>
</body>
</html>
""".replace('__GH__', GH).replace('__TOT__', str(int(round(tot / 60)))).replace('__LIST__', lst).replace('__JSON__', json.dumps(V, ensure_ascii=False))
assert '—' not in page and 'gmail' not in page
open(os.path.join(D, 'index.html'), 'w', encoding='utf-8').write(page)
# carte sur la page d'accueil
ix = os.path.join(WT, 'index.html'); s = open(ix, encoding='utf-8').read()
card = '<a class="card" href="causalite/"><b>Série vidéo : causalité en économétrie, du hasard au choix (Stata 19.5)</b>Trente-trois vidéos sur tableau blanc, de l\'expérimentation randomisée aux méthodes quasi expérimentales récentes ; article PDF, didacticiel PDF et do-files</a>\n'
if 'href="causalite/"' not in s:
    k = s.index('<a class="card"'); s = s[:k] + card + s[k:]; open(ix, 'w', encoding='utf-8').write(s)
print(len(V), 'videos', round(tot / 60, 1), 'min'); print(subprocess.check_output(['du', '-sh', D]).decode())
