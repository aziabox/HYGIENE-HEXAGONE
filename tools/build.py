#!/usr/bin/env python3
"""Génère le site statique à la racine du dépôt. Usage : python3 tools/build.py"""
import hashlib, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *
from pages import CATS, home, zones, contact, legal, privacy, notfound

PUB = ROOT  # Hostinger publie la racine du dépôt
U = SITE["url"]; TEL = SITE["phone_e164"]; PHONE = SITE["phone_display"].replace(" ", NB)
ARTS = load()
USED = set()

def href(alias): return "/" + ARTS[alias]["slug"]

def version(rel):
    return hashlib.sha1(open(f"{PUB}/{rel}", "rb").read()).hexdigest()[:8]

# ---------- images ----------
def pic(name, sizes, cls="", eager=False, alt=None):
    im = IMAGES[name]; USED.add(name)
    ws = sorted(set(im["widths"])); w = ws[-1]; h = round(im["h"] * w / im["w"])
    ss = lambda ext: ", ".join(f"/images/{name}-{x}.{ext} {x}w" for x in ws)
    load_ = 'fetchpriority="high"' if eager else 'loading="lazy"'
    a = attr(im["alt"] if alt is None else alt)
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/avif" srcset="{ss("avif")}" sizes="{sizes}">'
            f'<img src="/images/{name}-{ws[min(1, len(ws)-1)]}.webp" srcset="{ss("webp")}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{a}" {load_} decoding="async"></picture>')

def og(name): return f"{U}/images/{name}-og.jpg"

ICON = {
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3h3l1.5 4.2-2 1.7a12 12 0 0 0 6 6l1.7-2 4.2 1.5v3A2.6 2.6 0 0 1 18.200 20 15.200 15.200 0 0 1 4 5.800 2.600 2.600 0 0 1 6.600 3z"/></svg>',
}
def call(cls="btn btn-call", label=None):
    return f'<a class="{cls}" href="tel:{TEL}">{ICON["phone"]}<span>{label or PHONE}</span></a>'

# ---------- données structurées ----------
ORG = {
    "@type": "Organization", "@id": f"{U}/#organization", "name": SITE["name"], "url": f"{U}/",
    "logo": {"@type": "ImageObject", "url": f"{U}/images/logo-512.png", "width": 512, "height": 512},
    "image": og("desinfection-interieur"), "telephone": TEL, "email": SITE["email"],
    "description": "Dératisation, désinsectisation, désinfection, débarras et nettoyage Diogène, partout en France.",
    "areaServed": {"@type": "Country", "name": "France"},
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": TEL, "email": SITE["email"], "areaServed": "FR", "availableLanguage": "fr"},
}
WEBSITE = {"@type": "WebSite", "@id": f"{U}/#website", "url": f"{U}/", "name": SITE["name"], "inLanguage": "fr-FR", "publisher": {"@id": f"{U}/#organization"}}

def crumbs_ld(url, trail):
    return {"@type": "BreadcrumbList", "@id": f"{url}#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": U + p} for i, (n, p) in enumerate(trail)]}

def faq_ld(url, faq):
    return {"@type": "FAQPage", "@id": f"{url}#faq", "inLanguage": "fr-FR", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(" ".join(a) if isinstance(a, list) else a)}} for q, a in faq]}

def breadcrumb(trail):
    li = "".join(f'<li><a href="{p}">{n}</a></li>' if i < len(trail) - 1 else f'<li aria-current="page">{n}</li>' for i, (n, p) in enumerate(trail))
    return f'<nav class="crumbs" aria-label="Fil d’Ariane"><ol>{li}</ol></nav>'

# ---------- gabarit ----------
NAV = [("Nuisibles", "/#nuisibles"), ("Nettoyage", "/#nettoyage"), ("Tarifs", "/#tarifs"), ("Zones d’intervention", "/zones-dintervention"), ("Conseils", "/blog-list"), ("Contact", "/contact")]

def layout(path, title, desc, body, graph, image, kind="website", extra_head="", robots="index, follow, max-image-preview:large", cls=""):
    url = U + path
    nav = "".join(f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{n}</a></li>' for n, h in NAV)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    canon = f'<link rel="canonical" href="{url}">' if path != "/404" else ""
    brand = f'<a class="brand" href="/" aria-label="Hygiène Hexagone, accueil"><img src="/images/logo-badge-128.webp" width="56" height="56" alt=""><span>Hygiène<br>Hexagone</span></a>'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{attr(title)}</title>
<meta name="description" content="{attr(desc)}">
<meta name="robots" content="{robots}">
{canon}
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/source-sans-3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
<script src="/assets/site.js?v={JSV}" data-ga="{SITE["ga"]}" defer></script>
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0f1720">
<meta property="og:type" content="{kind}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{SITE['name']}">
<meta property="og:title" content="{attr(title)}">
<meta property="og:description" content="{attr(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{extra_head}<script type="application/ld+json">{ld}</script>
</head>
<body{f' class="{cls}"' if cls else ''}>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="topbar"><div class="wrap"><p>Joignables 7{NB}j/7, intervention partout en France</p><p class="topbar-r"><a href="mailto:{SITE['email']}">{SITE['email']}</a></p></div></div>
<header class="head"><div class="wrap">
{brand}
<nav class="nav" aria-label="Navigation principale"><ul>{nav}</ul></nav>
{call("btn btn-call head-call")}
<details class="menu"><summary aria-label="Menu"><span></span></summary><nav aria-label="Menu mobile"><ul>{nav}</ul>{call()}</nav></details>
</div></header>
<main id="contenu">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="foot-id"><img src="/images/logo-badge-256.webp" width="112" height="112" alt="Logo Hygiène Hexagone, nuisibles et nettoyage" loading="lazy"><p>Dératisation, désinsectisation, désinfection, débarras et nettoyage Diogène. Intervention rapide et discrète, partout en France.</p></div>
<div><p class="foot-t">Nuisibles</p><ul>{"".join(f'<li><a href="/blog-list#{k}">{c["name"]}</a></li>' for k, c in CATS.items() if k != "nettoyage")}</ul></div>
<div><p class="foot-t">Nettoyage</p><ul><li><a href="/#nettoyage">Syndrome de Diogène</a></li><li><a href="{href('dio-nice')}">Nettoyage après décès</a></li><li><a href="{href('debarras-nantes')}">Débarras de logement</a></li><li><a href="{href('dio-bordeaux')}">Nettoyage extrême</a></li></ul></div>
<div><p class="foot-t">Informations</p><ul><li><a href="/#tarifs">Tarifs</a></li><li><a href="/zones-dintervention">Zones d’intervention</a></li><li><a href="/blog-list">Conseils</a></li><li><a href="/contact">Contact</a></li></ul></div>
<div class="foot-c"><p class="foot-t">Nous joindre</p>{call("foot-tel")}<p><a href="mailto:{SITE['email']}">{SITE['email']}</a></p><p>7{NB}j/7, devis gratuit</p></div>
<div class="foot-b"><p>© 2026 Hygiène Hexagone. Tous droits réservés.</p><ul><li><a href="/mention-legales">Mentions légales</a></li><li><a href="/politque-de-confidentialite">Politique de confidentialité</a></li><li><button type="button" class="cookie-link" hidden>Gérer les cookies</button></li></ul></div>
</div></footer>
<div class="bar">{call("btn btn-call", "Appeler")}<a class="btn btn-line" href="{'#devis' if 'id="devis"' in body else '/contact#devis'}">Devis gratuit</a></div>
</body>
</html>
"""

def form(subject=""):
    opts = "".join(f'<option{" selected" if o == subject else ""}>{o}</option>' for o in
                   ["Punaises de lit", "Guêpes ou frelons", "Rats ou souris", "Cafards", "Nettoyage Diogène", "Nettoyage après décès", "Débarras de logement", "Autre demande"])
    return f"""<form class="form" id="devis" action="/contact.php" method="post">
<div class="f2"><p><label for="f-nom">Nom</label><input id="f-nom" name="nom" autocomplete="family-name" maxlength="80"></p>
<p><label for="f-prenom">Prénom</label><input id="f-prenom" name="prenom" autocomplete="given-name" maxlength="80"></p></div>
<div class="f2"><p><label for="f-tel">Téléphone <span>(obligatoire)</span></label><input id="f-tel" name="telephone" type="tel" autocomplete="tel" required maxlength="25" pattern="[0-9+ .()\\-]{{8,25}}" title="Numéro de téléphone, par exemple 06 12 34 56 78"></p>
<p><label for="f-mail">Adresse mail <span>(obligatoire)</span></label><input id="f-mail" name="email" type="email" autocomplete="email" required maxlength="120"></p></div>
<div class="f2"><p><label for="f-sujet">Votre problème</label><select id="f-sujet" name="sujet"><option value="">À préciser</option>{opts}</select></p>
<p><label for="f-ville">Ville ou code postal</label><input id="f-ville" name="ville" autocomplete="postal-code" maxlength="80"></p></div>
<p><label for="f-msg">Message</label><textarea id="f-msg" name="message" rows="4" maxlength="3000"></textarea></p>
<p class="hp" aria-hidden="true"><label for="f-site">Ne pas remplir</label><input id="f-site" name="site_web" tabindex="-1" autocomplete="off"></p>
<button class="btn btn-blue" type="submit">Demander mon devis gratuit</button>
<p class="form-n">Vos données servent uniquement à répondre à votre demande. Voir la <a href="/politque-de-confidentialite">politique de confidentialité</a>.</p>
<p class="form-s" role="status" aria-live="polite"></p>
</form>"""

def card(a, h="h3", sizes="(max-width:560px) 40vw, (max-width:1000px) 45vw, 380px"):
    return f'<li class="card"><a href="/{a["slug"]}">{pic(a["hero"], sizes, alt="")}<{h}>{typo(short_title(a))}</{h}><p>{typo(a["city"])} ({a["dept"]})</p></a></li>'

def short_title(a): return a["h1"]

# ---------- articles ----------
SOURCES = {
    "loi-frelon": ("Vie publique : loi du 14 mars 2025 visant à endiguer la prolifération du frelon asiatique", "https://www.vie-publique.fr/loi/293758-proposition-de-loi-proliferation-du-frelon-asiatique-filiere-apicole"),
    "anses-frelon": ("Anses : piqûres de guêpes, frelons et abeilles", "https://www.anses.fr/fr/content/piqures-de-guepes-frelons-abeilles-quel-bilan-depuis-2014"),
    "anses-pdl": ("Anses : punaises de lit, conséquences, budget et qualité de vie", "https://www.anses.fr/fr/actualite/punaises-lit-consequences-budget-qualite-vie-francais"),
    "sante-pdl": ("Santé.fr : les produits chimiques en dernier recours", "https://www.sante.fr/punaises-de-lit-utiliser-les-produits-chimiques-en-dernier-recours"),
    "anil": ("Anil : punaises de lit et logement", "https://www.anil.org/parole-expert-logement-habiter-vie-pratique-punaise/"),
    "insalubrite": ("Service-public.gouv.fr : logement insalubre ou dangereux", "https://www.service-public.gouv.fr/particuliers/vosdroits/F15259"),
}
CITE = {
    "fre-aubagne": ["loi-frelon"], "fre-pessac": ["loi-frelon", "anses-frelon"], "fre-toulon": ["anses-frelon"], "fre-begles": ["anses-frelon"],
    "pdl-nanterre": ["anses-pdl", "sante-pdl"], "pdl-istres": ["sante-pdl", "anses-pdl"], "pdl-levallois": ["anil"], "pdl-toulon": ["anil"],
    "nuisibles-strasbourg": ["insalubrite"], "debarras-nantes": ["insalubrite"], "dio-toulouse": ["insalubrite"],
}

def related(a, n=4):
    def score(b):
        return (b["city"] == a["city"]) * 8 + (b["cat"] == a["cat"]) * 4 + (b["dept"] == a["dept"]) * 3
    linked = set(re.findall(r"@([\w-]+)\)", json.dumps([a["lead"], a["secs"], a["faq"]])))
    pool = [b for b in ARTS.values() if b is not a]
    key = lambda b: (-score(b), INLINKS.get(b["alias"], 0), b["alias"])
    out = sorted((b for b in pool if b["alias"] not in linked), key=key)[:n]
    for b in out: INLINKS[b["alias"]] = INLINKS.get(b["alias"], 0) + 1
    return out
INLINKS = {}

def fr_date(d):
    m = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
    y, mo, j = d.split("-"); return f"{'1er' if int(j) == 1 else int(j)} {m[int(mo)-1]} {y}"

def article(a):
    c = CATS[a["cat"]]; path = "/" + a["slug"]; url = U + path
    trail = [("Accueil", "/"), ("Conseils", "/blog-list"), (c["name"], f"/blog-list#{a['cat']}"), (typo(a["city"]), path)]
    secs, toc = [], []
    mid = max(2, (len(a["secs"]) + 1) // 2)
    im = IMAGES[a["body"]]
    for i, (h, ls) in enumerate(a["secs"]):
        sid = slugify(h)
        if i == 1:
            mw = min(720, round(im["w"] * 1.15))
            secs.append(f'<figure class="fig" style="max-width:{mw}px">{pic(a["body"], f"(max-width:760px) 92vw, {mw}px")}</figure>')
        if i == mid:
            secs.append(f'<aside class="cta" aria-label="Demander une intervention"><p><strong>{c["ask"]}</strong> {c["offer"]}</p><div>{call()}<a class="btn btn-line" href="/contact?sujet={c["q"]}#devis">Devis gratuit</a></div></aside>')
        secs.append(f'<section><h2 id="{sid}">{inline(h, href)}</h2>\n{blocks(ls, href)}</section>')
        toc.append(f'<li><a href="#{sid}">{typo(h)}</a></li>')
    faq = "".join(f"<h3>{inline(q, href)}</h3>{blocks(an, href)}" for q, an in a["faq"])
    src = "".join(f'<li><a href="{SOURCES[s][1]}" rel="noopener">{typo(SOURCES[s][0])}</a></li>' for s in CITE.get(a["alias"], []))
    src = f'<section class="src"><h2 id="sources">Sources</h2><ul>{src}</ul></section>' if src else ""
    near = ", ".join(typo(n) for n in a["near"])
    rel = "".join(card(b) for b in related(a))
    body = f"""<article>
<header class="ahead"><div class="wrap">
<div class="ahead-t">{breadcrumb(trail)}
<h1>{typo(a["h1"])}</h1>
<p class="meta">Par Hygiène Hexagone. Publié le <time datetime="{a['pub']}">{fr_date(a['pub'])}</time>, mis à jour le <time datetime="{SITE['modified']}">{SITE['modified_display']}</time></p>
<div class="ahead-a">{call()}<a class="btn btn-line" href="/contact?sujet={c["q"]}#devis">Devis gratuit</a></div></div>
<figure class="ahead-i">{pic(a["hero"], "(max-width:900px) 100vw, 560px", eager=True)}</figure>
</div></header>
<div class="wrap acols">
<div class="prose">
<div class="lead">{blocks(a["lead"], href)}</div>
<aside class="brief" aria-labelledby="en-bref"><h2 id="en-bref">En bref</h2><ul>{"".join(f"<li>{inline(b, href)}</li>" for b in a["brief"])}</ul></aside>
{"".join(secs)}
<section class="faq"><h2 id="questions-frequentes">Questions fréquentes</h2>{faq}</section>
{src}
</div>
<aside class="side"><nav aria-label="Sommaire"><p class="side-t">Dans cet article</p><ol>{"".join(toc)}<li><a href="#questions-frequentes">Questions fréquentes</a></li></ol></nav>
<div class="side-c"><p class="side-t">{typo(a["city"])} et alentours</p><p>Nous intervenons aussi à proximité{NB}: {near}.</p><p><a href="/zones-dintervention">Toutes les zones d’intervention</a></p></div></aside>
</div>
</article>
<section class="rel"><div class="wrap"><h2>À lire ensuite</h2><ul class="cards">{rel}</ul></div></section>"""
    svc = {"@type": "Service", "@id": f"{url}#service", "name": f"{c['service']} à {a['city']}", "serviceType": c["service"], "provider": {"@id": f"{U}/#organization"},
           "areaServed": [{"@type": "City", "name": n} for n in [a["city"], *a["near"]]], "url": url}
    if c.get("price"):
        svc["offers"] = {"@type": "Offer", "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": c["price"], "priceCurrency": "EUR"}}
    graph = [ORG, WEBSITE, crumbs_ld(url, [("Accueil", "/"), ("Conseils", "/blog-list"), (plain(a["h1"]), path)]),
             {"@type": "WebPage", "@id": f"{url}#webpage", "url": url, "name": plain(a["title"]), "description": plain(a["desc"]), "isPartOf": {"@id": f"{U}/#website"}, "breadcrumb": {"@id": f"{url}#breadcrumb"}, "inLanguage": "fr-FR"},
             {"@type": "BlogPosting", "@id": f"{url}#article", "headline": plain(a["h1"])[:110], "description": plain(a["desc"]), "image": [og(a["hero"])], "datePublished": a["pub"], "dateModified": SITE["modified"],
              "author": {"@id": f"{U}/#organization"}, "publisher": {"@id": f"{U}/#organization"}, "mainEntityOfPage": {"@id": f"{url}#webpage"}, "articleSection": c["name"], "inLanguage": "fr-FR", "about": {"@id": f"{url}#service"},
              **({"citation": [SOURCES[s][1] for s in CITE[a["alias"]]]} if a["alias"] in CITE else {})},
             svc, faq_ld(url, a["faq"])]
    extra = f'<meta property="article:published_time" content="{a["pub"]}">\n<meta property="article:modified_time" content="{SITE["modified"]}">\n'
    return layout(path, a["title"], a["desc"], body, graph, og(a["hero"]), "article", extra)

def webpage(path, name, desc, trail=None, typ="WebPage", **kw):
    url = U + path; g = [ORG, WEBSITE]
    w = {"@type": typ, "@id": f"{url}#webpage", "url": url, "name": plain(name), "description": plain(desc), "isPartOf": {"@id": f"{U}/#website"}, "about": {"@id": f"{U}/#organization"}, "inLanguage": "fr-FR", **kw}
    if trail: w["breadcrumb"] = {"@id": f"{url}#breadcrumb"}; g.append(crumbs_ld(url, trail))
    return g + [w]

def write(rel, s):
    with open(f"{PUB}/{rel}", "w", encoding="utf-8") as f: f.write(s)

def main():
    global CSSV, JSV
    os.makedirs(f"{PUB}/assets", exist_ok=True)
    for f in ("site.css", "site.js"): shutil.copy(f"{ROOT}/src/assets/{f}", f"{PUB}/assets/{f}")
    for f in os.listdir(f"{ROOT}/src/static"): shutil.copy(f"{ROOT}/src/static/{f}", f"{PUB}/{f}")
    CSSV, JSV = version("assets/site.css"), version("assets/site.js")
    ctx = dict(globals())
    fixed = {"/": home, "/blog-list": None, "/zones-dintervention": zones, "/contact": contact, "/mention-legales": legal, "/politque-de-confidentialite": privacy}
    from pages import bloglist
    fixed["/blog-list"] = bloglist
    sm = []
    for path, fn in fixed.items():
        out, imgs = fn(ctx)
        write("index.html" if path == "/" else path[1:] + ".html", out); sm.append((path, imgs))
    for a in ARTS.values():
        write(a["slug"] + ".html", article(a)); sm.append(("/" + a["slug"], [a["hero"], a["body"]]))
    write("404.html", notfound(ctx))
    img = lambda n: f"{U}/images/{n}-{max(IMAGES[n]['widths'])}.webp"
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' +
          "".join(f"<url><loc>{U}{p}</loc><lastmod>{SITE['modified']}</lastmod>{''.join(f'<image:image><image:loc>{img(i)}</image:loc></image:image>' for i in dict.fromkeys(im))}</url>\n" for p, im in sm) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nDisallow:\n\nSitemap: {U}/sitemap.xml\n")
    print(len(sm), "pages ;", "images non utilisées :", sorted(set(IMAGES) - USED))

if __name__ == "__main__": main()
