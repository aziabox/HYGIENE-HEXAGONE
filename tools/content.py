"""Lecture des articles et rendu du texte (format décrit dans README.md)."""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = json.load(open(f"{ROOT}/src/content/site.json", encoding="utf-8"))
IMAGES = json.load(open(f"{ROOT}/src/content/images.json", encoding="utf-8"))
META = json.load(open(f"{ROOT}/src/content/articles.json", encoding="utf-8"))

DEPTS = {
    "13": "Bouches-du-Rhône", "83": "Var", "06": "Alpes-Maritimes", "33": "Gironde",
    "75": "Paris", "92": "Hauts-de-Seine", "94": "Val-de-Marne", "69": "Rhône",
    "67": "Bas-Rhin", "57": "Moselle", "44": "Loire-Atlantique", "31": "Haute-Garonne",
}

NB = "\u00a0"

def typo(s):
    """Espaces insécables et apostrophes françaises."""
    s = s.replace("'", "’")
    s = re.sub(r" ([?!:;»€%])", NB + r"\1", s)
    s = s.replace("« ", "«" + NB)
    s = re.sub(r"(\d) (?=(h|m²|m³|cm|mm|°C|j)\b|\d{3}\b)", r"\1" + NB, s)
    return s

def attr(s):
    return html.escape(typo(s), quote=True)

def plain(s):
    """Texte seul, pour les données structurées."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return typo(re.sub(r"\*+", "", s))

def inline(s, href):
    s = html.escape(typo(s), quote=False)
    s = re.sub(r"\[([^\]]+)\]\(@([\w-]+)\)", lambda m: f'<a href="{href(m[2])}">{m[1]}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

def slugify(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def blocks(lines, href):
    """Paragraphes, listes et tableaux."""
    out, i = [], 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:], href)}</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
        elif re.match(r"\d+\. ", l):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(f"<li>{inline(lines[i].split('. ', 1)[1], href)}</li>"); i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([inline(c.strip(), href) for c in lines[i].strip().strip("|").split("|")]); i += 1
            head = "".join(f'<th scope="col">{c}</th>' for c in rows[0])
            body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows[1:])
            out.append(f'<div class="table" tabindex="0" role="region" aria-label="Tableau"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        else:
            out.append(f"<p>{inline(l, href)}</p>"); i += 1
    return "\n".join(out)

def category(alias):
    p = alias.split("-")[0]
    return {"pdl": "punaises", "fre": "frelons", "rat": "rongeurs", "cafards": "cafards",
            "nuisibles": "cafards", "dio": "nettoyage", "debarras": "nettoyage"}[p]

def load():
    arts = {}
    for f in sorted(glob.glob(f"{ROOT}/src/content/articles/*.md")):
        for chunk in re.split(r"(?m)^=== ", open(f, encoding="utf-8").read())[1:]:
            alias, rest = chunk.split("\n", 1)
            head, body = rest.split("\n---\n", 1)
            a = dict(l.split(": ", 1) for l in head.split("\n") if ": " in l)
            c = [x.strip() for x in ("city: " + a["city"]).split(" | ")]
            a.update(dict(x.split(": ", 1) for x in c))
            a["near"] = [x.strip() for x in a["near"].split(",")]
            a["brief"] = [x.strip() for x in a["brief"].split(" | ")]
            a["alias"], a["cat"] = alias.strip(), category(alias.strip())
            faq, lead, secs, q = [], [], [], None
            for l in body.strip().split("\n"):
                if l.startswith("## "):
                    secs.append([l[3:].strip(), []]); q = None
                elif l.startswith("? "):
                    q = [l[2:].strip(), []]; faq.append(q)
                elif q is not None:
                    if l.strip(): q[1].append(l)
                elif secs:
                    secs[-1][1].append(l)
                elif l.strip():
                    lead.append(l)
            a.update(faq=faq, lead=lead, secs=secs, words=len(body.split()), **{k: META[a["slug"]][k] for k in ("pub", "hero", "body")})
            arts[a["alias"]] = a
    return arts
