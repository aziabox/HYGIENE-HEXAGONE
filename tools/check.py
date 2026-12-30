#!/usr/bin/env python3
"""Contrôle qualité du site généré. Usage : python3 tools/check.py [liste_des_urls_d_origine.txt]"""
import collections, glob, json, os, re, sys, xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = R
U = "https://hygiene-hexagone.fr"; err = []; warn = []
pages = {("/" if f.endswith("/index.html") else "/" + os.path.basename(f)[:-5]): BeautifulSoup(open(f, encoding="utf-8"), "lxml") for f in glob.glob(P + "/*.html")}
idx = {k: v for k, v in pages.items() if k != "/404"}
ref = sys.argv[1] if len(sys.argv) > 1 else R + "/src/content/urls-origine.txt"
new = {"/" + s for s in json.load(open(R + "/src/content/articles.json"))}  # articles ajoutés depuis la refonte
old = {re.sub(r"^https?://[^/]+", "", l.strip()) or "/" for l in open(ref) if l.strip()}
if old - set(idx): err.append(("URL perdues", old - set(idx)))
if set(idx) - old - new: err.append(("URL non déclarées", set(idx) - old - new))
sm = {e.text.replace(U, "") for e in ET.parse(P + "/sitemap.xml").iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
if sm != set(idx): err.append(("sitemap", sm ^ set(idx)))
ids = {k: {e["id"] for e in s.select("[id]")} for k, s in pages.items()}
seen = collections.defaultdict(list); inl = collections.Counter(); nl = 0
for k, s in pages.items():
    t = s.title.text; d = s.find("meta", {"name": "description"})["content"]
    seen["title:" + t].append(k); seen["desc:" + d].append(k); h1 = s.find_all("h1")
    if len(h1) != 1: err.append((k, "H1", len(h1)))
    else: seen["h1:" + h1[0].text].append(k)
    if len(t) > 62 and k != "/404": warn.append((k, "titre", len(t)))
    if not 90 <= len(d) <= 162 and k != "/404": warn.append((k, "description", len(d)))
    lv = 1
    for h in s.main.find_all(re.compile("^h[1-6]$")):
        n = int(h.name[1])
        if n > lv + 1: err.append((k, "saut de titre", h.text))
        lv = n
    dup = [i for i, n in collections.Counter(e["id"] for e in s.select("[id]")).items() if n > 1]
    if dup: err.append((k, "id en double", dup))
    if k != "/404" and s.find("link", rel="canonical")["href"] != U + k: err.append((k, "canonical"))
    for a in s.select("a[href]"):
        h = a["href"]; nl += 1
        if not a.get_text(strip=True) and not a.get("aria-label"): err.append((k, "lien vide", h))
        if h.startswith(("http", "tel:", "mailto:")): continue
        path, _, frag = h.partition("#"); path = path.split("?")[0] or k
        if path not in idx and path != k: err.append((k, "lien cassé", h)); continue
        if frag and frag not in ids[path]: err.append((k, "ancre absente", h))
        if a.find_parent("main") and path != k: inl[path] += 1
    for i in s.find_all(["img", "source"]):
        for u in [i.get("src")] + [x.split()[0] for x in (i.get("srcset") or "").split(", ") if x]:
            if u and not os.path.exists(P + u): err.append((k, "image absente", u))
        if i.name == "img" and not (i.has_attr("alt") and i.get("width")): err.append((k, "alt ou taille", i.get("src")))
    g = json.loads(s.find("script", type="application/ld+json").string)["@graph"]; gi = {x["@id"] for x in g if "@id" in x}
    refs = set(re.findall(r'\{"@id": "([^"]+)"\}', json.dumps(g)))
    if refs - gi: err.append((k, "JSON-LD @id orphelin", refs - gi))
    vis = re.sub(r"\s+", " ", s.main.get_text(" "))
    for q in [q for x in g if x["@type"] == "FAQPage" for q in x["mainEntity"]]:
        if re.sub(r"\s+", " ", q["name"]) not in vis: err.append((k, "FAQ absente de la page", q["name"]))
    if re.search(r"\*\*|\]\(@|Pronet|04 51 45|undefined|None\b", s.get_text()): err.append((k, "résidu de texte"))
for x, v in seen.items():
    if len(v) > 1: err.append(("doublon", x[:70], v))
orph = [k for k in idx if not inl[k] and k not in ("/", "/mention-legales", "/politque-de-confidentialite")]
if orph: err.append(("sans lien dans le contenu", orph))
imgs = json.load(open(R + "/src/content/images.json")); html = "".join(str(s) for s in pages.values())
miss = [n for n in imgs if f"/images/{n}-" not in html and n != "logo-hygiene-hexagone"]
if miss: err.append(("images non reprises", miss))
def sh(s):
    w = re.findall(r"\w+", s.select_one(".prose").get_text(" ").lower()); return {tuple(w[i:i+8]) for i in range(len(w) - 7)}
arts = {k: sh(s) for k, s in idx.items() if s.find("article") and s.select_one(".acols")}
cnt = collections.Counter(x for v in arts.values() for x in v)
print("pages", len(idx), "| articles", len(arts), "| liens vérifiés", nl, "| images sources", len(imgs))
print("mots dupliqués entre articles (séquences de 8 mots) : %.1f %%" % (100 * sum(sum(cnt[x] > 1 for x in v) for v in arts.values()) / sum(map(len, arts.values()))))
print("liens entrants par article, minimum :", min(inl[k] for k in arts))
print("avertissements", len(warn), *warn, sep="\n  "); print("erreurs", len(err), *err, sep="\n  "); sys.exit(bool(err))
