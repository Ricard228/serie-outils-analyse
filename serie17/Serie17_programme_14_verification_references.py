"""Vérifie les références bibliographiques auprès de Crossref (DOI), d'arXiv et des pages web officielles.
Produit verification_references.json (métadonnées officielles + statut HTTP des liens)."""
import json, re, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path

ICI = Path(__file__).resolve().parent
UA = {"User-Agent": "verification-bibliographique/1.0 (article academique)"}

REFS = [
    ("Aiken2022", "doi", "10.1038/s41586-022-04484-9"),
    ("Blumenstock2015", "doi", "10.1126/science.aac4420"),
    ("Breiman2001", "doi", "10.1023/A:1010933404324"),
    ("Brown2018", "doi", "10.1016/j.jdeveco.2018.05.004"),
    ("Cameron2015", "doi", "10.3368/jhr.50.2.317"),
    ("Chen2016", "doi", "10.1145/2939672.2939785"),
    ("Coady2004", "doi", "10.1596/0-8213-5769-7"),
    ("Deaton1997", "doi", "10.1596/0-8018-5254-4"),
    ("Foster1984", "doi", "10.2307/1913475"),
    ("Gorishniy2021", "arxiv", "2106.11959"),
    ("Grinsztajn2022", "arxiv", "2207.08815"),
    ("Grosh1995", "doi", "10.1596/0-8213-3313-5"),
    ("Guo2016", "arxiv", "1604.06737"),
    ("Jean2016", "doi", "10.1126/science.aaf7894"),
    ("Ke2017", "url", "https://proceedings.neurips.cc/paper/2017/hash/6449f44a102fde848669bdd9eb6b76fa-Abstract.html"),
    ("Loshchilov2019", "url", "https://openreview.net/forum?id=Bkg6RiCqY7"),
    ("Loshchilov2019_arxiv", "arxiv", "1711.05101"),
    ("Lundberg2017", "arxiv", "1705.07874"),
    ("Lundberg2017_neurips", "url", "https://proceedings.neurips.cc/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html"),
    ("McBride2018", "doi", "10.1093/wber/lhw056"),
    ("Paszke2019", "arxiv", "1912.01703"),
    ("Pedregosa2011", "url", "https://jmlr.org/papers/v12/pedregosa11a.html"),
    ("Roberts2017", "doi", "10.1111/ecog.02881"),
    ("Smith2019", "doi", "10.1117/12.2520589"),
    ("Vaswani2017", "arxiv", "1706.03762"),
    ("Wolter2007", "doi", "10.1007/978-0-387-35099-8"),
    ("Gorishniy2021_neurips", "url", "https://proceedings.neurips.cc/paper/2021/hash/9d86d83f925f2149e9edb0ac3b49229c-Abstract.html"),
    ("Grinsztajn2022_neurips", "url", "https://proceedings.neurips.cc/paper_files/paper/2022/hash/0378c7692da36807bdec87ab043cdadc-Abstract-Datasets_and_Benchmarks.html"),
    ("Vaswani2017_neurips", "url", "https://proceedings.neurips.cc/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html"),
    ("Paszke2019_neurips", "url", "https://proceedings.neurips.cc/paper/2019/hash/bdbca288fee7f92f2bfa9f7012727740-Abstract.html"),
]


def get(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.geturl(), r.read()


def crossref(doi):
    st, _, b = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    m = json.loads(b)["message"]
    aut = "; ".join(f"{a.get('family', '')}, {a.get('given', '')}" for a in m.get("author", [])[:12])
    an = (m.get("issued", {}).get("date-parts", [[None]])[0] or [None])[0]
    return {"titre": (m.get("title") or [""])[0], "auteurs": aut, "annee": an,
            "revue": (m.get("container-title") or [""])[0], "volume": m.get("volume"), "numero": m.get("issue"),
            "pages": m.get("page"), "editeur": m.get("publisher"), "type": m.get("type"),
            "lien": "https://doi.org/" + doi}


def arxiv(aid):
    st, _, b = get("http://export.arxiv.org/api/query?id_list=" + aid)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    e = ET.fromstring(b).find("a:entry", ns)
    return {"titre": " ".join(e.find("a:title", ns).text.split()), "annee": e.find("a:published", ns).text[:4],
            "auteurs": "; ".join(x.find("a:name", ns).text for x in e.findall("a:author", ns)[:12]),
            "lien": "https://arxiv.org/abs/" + aid}


def page(url):
    st, final, b = get(url)
    t = re.search(rb"<title[^>]*>(.*?)</title>", b, re.S | re.I)
    return {"statut": st, "url_finale": final, "titre_page": (t.group(1).decode("utf-8", "ignore").strip() if t else "")[:200], "lien": url}


out = {}
for cle, typ, ident in REFS:
    for essai in range(3):
        try:
            out[cle] = {"type": typ, "id": ident, **({"doi": crossref, "arxiv": arxiv, "url": page}[typ](ident)), "ok": True}
            break
        except Exception as e:
            out[cle] = {"type": typ, "id": ident, "ok": False, "erreur": str(e)[:200]}
            time.sleep(3)
    r = out[cle]
    print(f"{cle:<24} {'OK ' if r['ok'] else 'ÉCHEC'} {r.get('annee', '')} | {r.get('titre', r.get('titre_page', r.get('erreur', '')))[:90]}")
    time.sleep(0.7)
(ICI / "verification_references.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
