#!/usr/bin/env python3
"""Note chaque article sur 12 critères SEO et GEO mesurables. Usage : python3 tools/audit.py [dossier_du_site]
Grille interne : elle mesure la préparation des pages, pas leur position réelle dans Google ou les IA."""
import collections, json, os, re, sys, glob
from bs4 import BeautifulSoup
P = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tot = collections.Counter(); words = []; notes = {}
for f in glob.glob(P + "/*.html"):
    s = BeautifulSoup(open(f, encoding="utf-8"), "lxml"); pr = s.select_one(".acols .prose")
    if not pr: continue
    ld = json.loads(s.find("script", type="application/ld+json").string)["@graph"]; types = {g["@type"] for g in ld}
    n = len(re.findall(r"\w+", pr.get_text(" "))); words.append(n)
    h2 = [h.get_text() for h in pr.select("h2")]; faq = pr.select(".faq h3"); lead = pr.select_one(".lead").get_text()
    body = [a["href"] for a in pr.select("section:not(.src) a[href^='/']") if not a["href"].startswith("/contact")]
    c = {"titre de 30 à 62 caractères": 30 <= len(s.title.text) <= 62,
         "description de 90 à 162 caractères": 90 <= len(s.find("meta", {"name": "description"})["content"]) <= 162,
         "H1 unique et canonical": len(s.find_all("h1")) == 1 and bool(s.find("link", rel="canonical")),
         "données structurées complètes": {"BlogPosting", "FAQPage", "Service", "BreadcrumbList", "Organization"} <= types,
         "introduction courte et résumé En bref": len(lead.split()) <= 95 and bool(pr.select_one(".brief")),
         "5 intertitres en question": sum("?" in h for h in h2) >= 5,
         "5 questions en FAQ": len(faq) >= 5,
         "tableau ou étapes numérotées": bool(pr.select("table, section ol")),
         "900 mots ou plus": n >= 900,
         "source officielle citée": bool(pr.select(".src a")),
         "2 liens internes dans le texte": len(set(body)) >= 2,
         "prix ou règle de prix": bool(re.search(r"\d\s?€|devis gratuit|sur devis", pr.get_text()))}
    notes[os.path.basename(f)] = sum(c.values()); tot.update(k for k, v in c.items() if v); keys = list(c)
N = len(words)
print(f"{N} articles, {sum(words)//N} mots en moyenne (min {min(words)}, max {max(words)})")
for k in keys: print(f"  {tot[k]:>3}/{N}  {k}")
print("score moyen : %.0f/100" % (100 * sum(notes.values()) / (N * len(keys))))
print("à revoir :", sorted((v, k) for k, v in notes.items() if v < len(keys))[:12])
