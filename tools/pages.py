"""Contenu des six pages fixes et de la page 404."""
from content import *
from carte import carte

CATS = {
    "punaises": dict(name="Punaises de lit", service="Traitement des punaises de lit", q="punaises", price=120, ask="Des punaises de lit chez vous ?", offer="Diagnostic gratuit, intervention sous 24 h, à partir de 120 € par passage."),
    "frelons": dict(name="Guêpes et frelons", service="Destruction de nid de guêpes et de frelons", q="frelons", price=120, ask="Un nid à faire détruire ?", offer="Envoyez une photo prise à distance. Intervention sous 24 h, à partir de 120 €."),
    "rongeurs": dict(name="Rats et souris", service="Dératisation", q="rongeurs", price=120, ask="Des rats ou des souris ?", offer="Diagnostic gratuit, intervention sous 24 h, à partir de 120 €."),
    "cafards": dict(name="Cafards et habitat", service="Désinsectisation", q="cafards", price=120, ask="Des cafards ou d’autres insectes ?", offer="Diagnostic gratuit, traitement au gel à partir de 120 €."),
    "nettoyage": dict(name="Nettoyage Diogène et désinfection", service="Nettoyage Diogène et désinfection", q="diogene", ask="Un logement à remettre en état ?", offer="Visite et devis gratuits, équipe discrète, véhicules sans marquage."),
}
for _c in CATS.values():
    _c["ask"], _c["offer"] = typo(_c["ask"]), typo(_c["offer"])

HOME_FAQ = [
    ("Sous quel délai intervenez-vous ?", "Nous sommes joignables 7 jours sur 7 et intervenons sous 24 heures pour les nuisibles. Pour un débarras ou un nettoyage Diogène, la date est fixée après la visite, selon le volume et les autorisations d'accès."),
    ("Combien coûte une intervention ?", "Les traitements contre les cafards, les rongeurs, les punaises de lit et les nids de guêpes ou de frelons débutent à 120 €. Le traitement thermique des punaises débute à 1 200 € HT. Les débarras et nettoyages sont chiffrés sur devis. Le diagnostic et le devis sont gratuits."),
    ("Intervenez-vous vraiment dans toute la France ?", "Oui. Nous intervenons régulièrement en Provence, sur la Côte d'Azur, en Gironde et en Île-de-France, ainsi qu'à Lyon, Strasbourg, Nantes et Toulouse. Si votre ville n'est pas citée, appelez-nous pour confirmer le délai."),
    ("Vos interventions sont-elles discrètes ?", "Oui. Nos véhicules ne portent pas de logo et nous convenons avec vous de l'horaire de passage. Nous ne donnons aucune information aux voisins ou au gardien sur la nature des travaux."),
    ("Que faire en attendant votre arrivée ?", "Ne pulvérisez pas de bombe insecticide : elle disperse les punaises et les cafards et rend les frelons agressifs. Prenez des photos, fermez la pièce concernée et tenez enfants et animaux à distance."),
    ("Le nettoyage Diogène peut-il se faire à distance ?", "Oui. Une personne de confiance peut nous remettre les clés. Nous convenons ensemble de la règle de tri et des nouvelles à vous donner pendant le chantier. L'accord de l'occupant ou de son représentant reste nécessaire."),
]

def links(x, aliases):
    return "".join(f'<li><a href="{x["href"](a)}">{typo(l)}</a></li>' for a, l in aliases)

def home(x):
    pic, call, form = x["pic"], x["call"], x["form"]
    title = "Hygiène Hexagone : dératisation, désinsectisation, Diogène"
    desc = "Rats, punaises de lit, cafards, frelons, logement Diogène : Hygiène Hexagone intervient partout en France, 7 j/7. Diagnostic et devis gratuits, dès 120 €."
    pick = [("punaises-couture-matelas", "Punaises de lit", "punaises"), ("nid-de-frelons-asiatiques-actif", "Guêpes ou frelons", "frelons"), ("rat-brun-nourriture", "Rats ou souris", "rongeurs"), ("blatte-sur-sol-de-cuisine", "Cafards", "cafards"), ("sejour-encombre-syllogomanie", "Logement Diogène", "diogene")]
    picks = "".join(f'<li><a href="/contact?sujet={q}#devis" data-sujet="{q}">{pic(i, "(max-width:700px) 40vw, 260px", alt="")}<span>{n}</span></a></li>' for i, n, q in pick)
    def pest(img, h, t, price, ls, cls=""):
        return f'<article class="pest{cls}">{pic(img, "(max-width:760px) 92vw, 700px" if cls else "(max-width:760px) 92vw, 380px")}<div><h3>{h}</h3>{"".join(f"<p>{typo(p)}</p>" for p in t)}<p class="price">{typo(price)}</p><ul>{links(x, ls)}</ul></div></article>'
    faq = "".join(f'<details><summary><h3>{typo(q)}</h3></summary><p>{typo(a)}</p></details>' for q, a in HOME_FAQ)
    body = f"""<section class="hero">
<div class="hero-m cut"><div>{pic("desinfection-interieur", "100vw", eager=True)}<video class="hero-v" data-src="/media/desinfection.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" hidden></video></div></div>
<div class="wrap hero-t">
<h1>Nuisibles, débarras et nettoyage Diogène, partout en France</h1>
<p>Dératisation, désinsectisation, désinfection{NB}: décrivez-nous le problème, nous fixons un passage sous 24{NB}heures. Le diagnostic et le devis sont gratuits.</p>
<div class="hero-a">{call("btn btn-call btn-lg")}<a class="btn btn-line btn-lg" href="#devis">Demander un devis</a></div>
</div>
<button class="hero-p" type="button" hidden>Mettre la vidéo en pause</button>
</section>
<section class="picker" aria-labelledby="t-pick"><div class="wrap"><h2 id="t-pick">Quel est votre problème{NB}?</h2><ul>{picks}</ul></div></section>

<section class="sec" id="nuisibles"><div class="wrap">
<header class="sec-h"><h2>Nuisibles{NB}: chaque espèce, sa méthode</h2><p>Un rat, une punaise et un frelon ne se traitent ni au même endroit ni au même moment. Nous identifions d’abord, nous traitons ensuite.</p></header>
<div class="pests">
{pest("preparation-chambre-traitement", "Punaises de lit", ["Vapeur sur la literie, insecticide professionnel dans les fentes, ou montée en température de la pièce entre 55 et 60 °C quand il faut aller vite.", "Comptez deux à trois passages en pulvérisation, espacés de quelques semaines."], "Dès 120 € par passage, dès 1 200 € HT en thermique", [("pdl-boulogne", "Reconnaître une infestation"), ("pdl-lavandou", "Comparer les méthodes"), ("pdl-salon", "Préparer son logement")], " pest-1")}
{pest("nid-sous-avancee-de-toit", "Guêpes et frelons", ["Un nid accessible se traite depuis le sol, à la perche. Sous une toiture ou à la cime d'un arbre, la hauteur et l'accès déterminent le matériel.", "Restez à cinq mètres au moins et ne bouchez pas l'entrée."], "Dès 120 € pour un nid accessible", [("fre-talence", "Identifier un nid"), ("fre-draguignan", "Quand intervenir"), ("fre-begles", "Que faire après une piqûre")])}
{pest("rat-sortant-dune-bouche", "Rats et souris", ["Pièges et postes d'appâtage verrouillés, puis fermeture des accès. Sans cette dernière étape, d'autres rongeurs reviennent.", "Nous traitons les logements, les copropriétés et les commerces alimentaires."], "Dès 120 €, diagnostic gratuit", [("rat-paris", "Appartement, copropriété, commerce"), ("rat-marseille", "Fermer les accès d'un immeuble"), ("rat-toulon", "Rat noir ou rat brun ?")])}
{pest("pulverisation-blattes-plinthe-meuble", "Cafards", ["Le gel insecticide, déposé en microgouttes près des abris, est consommé par les blattes et se transmet dans la colonie.", "Un second passage atteint les jeunes sortis des œufs entre-temps."], "Dès 120 €, diagnostic gratuit", [("cafards-lyon", "Appartement et restaurant"), ("nuisibles-strasbourg", "Quand le bâtiment est en cause")])}
</div></div></section>

<section class="sec dark" id="nettoyage"><div class="wrap split">
<header class="sec-h"><h2>Logement Diogène, après décès, insalubre{NB}: nous prenons le relais</h2><p>Ces situations se règlent avec méthode et sans jugement. Rien n’est jeté sans la règle de tri que nous avons fixée ensemble.</p><p class="sec-cta"><a class="btn btn-call" href="/contact?sujet=diogene#devis" data-sujet="diogene">Demander une visite gratuite</a></p></header>
<div class="rows">
<article>{pic("tri-debarras-dechets", "(max-width:760px) 92vw, 260px")}<div><h3>Syndrome de Diogène</h3><p>Tri, évacuation, traitement des nuisibles, nettoyage puis désinfection. Papiers, bijoux et photos sont mis de côté.</p><ul>{links(x, [("dio-toulouse", "Aider un proche, étape par étape"), ("dio-strasbourg", "Comprendre le devis")])}</ul></div></article>
<article>{pic("decontamination-surface", "(max-width:760px) 92vw, 260px")}<div><h3>Nettoyage après décès</h3><p>Retrait des matériaux atteints, désinfection des surfaces, traitement des odeurs. Le devis peut être adressé à la famille ou au notaire.</p><ul>{links(x, [("dio-nice", "Qui appeler, dans quel ordre"), ("dio-cannes", "Organiser à distance")])}</ul></div></article>
<article>{pic("interieur-lumineux", "(max-width:760px) 92vw, 260px")}<div><h3>Débarras et assainissement</h3><p>Logement insalubre, squat ou succession{NB}: nous vidons, nettoyons, désinfectons et fournissons un certificat de décontamination.</p><ul>{links(x, [("debarras-nantes", "Propriétaires et bailleurs"), ("dio-toulon", "Syndics et copropriétés")])}</ul></div></article>
</div></div></section>

<section class="sec" id="tarifs"><div class="wrap two">
<div><h2>Des prix de départ annoncés avant le déplacement</h2><p>Le montant définitif dépend de la surface, de l’accès et du nombre de passages. Il figure sur le devis, que vous acceptez avant le début des travaux.</p><p>Vous voulez comprendre ce qui fait varier un prix{NB}? Lisez le détail pour <a href="{x['href']('fre-hyeres')}">un nid de guêpes ou de frelons</a>, pour <a href="{x['href']('pdl-courbevoie')}">les punaises de lit</a> ou pour <a href="{x['href']('dio-strasbourg')}">un logement Diogène</a>.</p></div>
<div class="table" tabindex="0" role="region" aria-label="Tarifs de départ"><table class="tarifs"><thead><tr><th scope="col">Intervention</th><th scope="col">À partir de</th></tr></thead><tbody>
<tr><th scope="row">Dératisation</th><td>120{NB}€</td></tr>
<tr><th scope="row">Cafards, traitement au gel</th><td>120{NB}€</td></tr>
<tr><th scope="row">Nid de guêpes ou de frelons accessible</th><td>120{NB}€</td></tr>
<tr><th scope="row">Punaises de lit, par passage</th><td>120{NB}€</td></tr>
<tr><th scope="row">Punaises de lit, traitement thermique</th><td>1{NB}200{NB}€ HT</td></tr>
<tr><th scope="row">Diogène, après décès, débarras</th><td>Sur devis</td></tr>
<tr><th scope="row">Diagnostic et devis</th><td>Gratuits</td></tr>
</tbody></table></div>
</div></section>

<section class="sec mist"><div class="wrap two two-i">
<div class="cut">{pic("inspection-lit-avec-occupants", "(max-width:900px) 92vw, 560px")}</div>
<div><h2>Comment se passe une intervention</h2>
<ol class="steps"><li><h3>Vous décrivez le problème</h3><p>Par téléphone ou par le formulaire. Une photo nous aide à identifier l’espèce et à prévoir le matériel.</p></li>
<li><h3>Le technicien inspecte</h3><p>Il cherche l’étendue et la cause, puis vous remet le devis. Le diagnostic est gratuit.</p></li>
<li><h3>Nous traitons</h3><p>Le véhicule est sans marquage. Vous recevez les consignes de sécurité et le délai avant de réutiliser la pièce.</p></li>
<li><h3>Nous contrôlons</h3><p>Selon le nuisible, un second passage vérifie le résultat. Ses conditions sont écrites sur le devis.</p></li></ol></div>
</div></section>

<section class="sec"><div class="wrap two two-r">
<div><h2>De Marseille à Strasbourg</h2><p>Nos équipes couvrent toute la France. Retrouvez par secteur nos conseils adaptés au bâti et au climat.</p>
<ul class="towns">{"".join(f'<li><a href="/zones-dintervention#{i}">{n}</a></li>' for n, i in [("Bouches-du-Rhône", "d13"), ("Var", "d83"), ("Alpes-Maritimes", "d06"), ("Gironde", "d33"), ("Paris et Île-de-France", "idf"), ("Lyon", "d69"), ("Strasbourg", "d67"), ("Metz et la Moselle", "d57"), ("Nantes", "d44"), ("Toulouse", "d31")])}</ul>
<p><a class="btn btn-line" href="/zones-dintervention">Voir les zones d’intervention</a></p></div>
<div>{carte()}</div>
</div></section>

<section class="sec mist"><div class="wrap two">
<div><h2>Des produits réservés aux professionnels formés</h2><p>Les insecticides et raticides professionnels ne peuvent être utilisés que par des personnes titulaires du Certibiocide. Le Certiphyto concerne les produits phytosanitaires. Vous pouvez demander à voir le certificat de l’intervenant.</p><p>Un insecticide n’est pas toujours nécessaire{NB}: selon le cas, un piège, la vapeur, la chaleur ou la fermeture des accès peuvent suffire.</p></div>
<div class="certs">{pic("logo-certibiocide", "170px")}{pic("logo-certiphyto", "260px")}</div>
</div></section>

<section class="sec"><div class="wrap faqh"><h2>Questions fréquentes</h2><div>{faq}</div></div></section>

<section class="sec"><div class="wrap"><header class="sec-h"><h2>Conseils à lire avant d’appeler</h2><p><a href="/blog-list">Voir les {len(x['ARTS'])} articles</a></p></header>
<ul class="cards">{"".join(x["card"](x["ARTS"][a]) for a in ["pdl-istres", "fre-st-raphael", "rat-nice", "fre-frejus-jardin"])}</ul></div></section>

<section class="sec dark dev"><div class="wrap two"><div><h2>Demandez votre devis gratuit</h2><p>Décrivez votre besoin en quelques lignes. Nous vous rappelons pour préciser la situation et fixer un passage.</p><p class="big">{call("tel-big")}</p><p>Joignables 7{NB}j/7</p>{pic("accueil-client", "(max-width:900px) 92vw, 480px")}</div>{form()}</div></section>"""
    svc = [{"@type": "Service", "@id": f"{x['U']}/#service-{k}", "name": c["service"], "serviceType": c["service"], "provider": {"@id": f"{x['U']}/#organization"}, "areaServed": {"@type": "Country", "name": "France"},
            **({"offers": {"@type": "Offer", "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": c["price"], "priceCurrency": "EUR"}}} if c.get("price") else {})} for k, c in CATS.items()]
    g = x["webpage"]("/", title, desc) + svc + [x["faq_ld"](x["U"] + "/", HOME_FAQ)]
    return x["layout"]("/", title, desc, body, g, x["og"]("desinfection-interieur"), cls="home"), ["desinfection-interieur", "preparation-chambre-traitement", "nid-sous-avancee-de-toit", "rat-sortant-dune-bouche", "tri-debarras-dechets"]

def pagehead(x, h1, intro, img, trail, extra="", side=""):
    fig = f'<div class="phead-z">{side}</div>' if side else f'<div class="phead-m cut">{x["pic"](img, "(max-width:760px) 100vw, 50vw", eager=True)}</div>'
    return f'<header class="phead{" phead-map" if side else ""}">{fig}<div class="wrap">{x["breadcrumb"](trail)}<h1>{h1}</h1><p>{intro}</p>{extra}</div></header>'

def bloglist(x):
    title = "Conseils nuisibles et nettoyage | Hygiène Hexagone"
    desc = f"{len(x['ARTS'])} articles pour reconnaître un nuisible, comparer les traitements, connaître les prix et préparer un nettoyage Diogène, ville par ville."
    intros = {
        "punaises": "Reconnaître les traces, préparer le logement, comparer vapeur, insecticide et chaleur, connaître ses droits de locataire.",
        "frelons": "Identifier un nid, savoir quand le faire détruire, réagir à une piqûre et prévenir la saison suivante.",
        "rongeurs": "Distinguer rat noir, rat brun et souris, poser un piège utile et fermer les accès.",
        "cafards": "Traiter les blattes en appartement ou en restaurant, et repérer le défaut du bâtiment qui les entretient.",
        "nettoyage": "Aider un proche, organiser un débarras, faire désinfecter un logement après un décès.",
    }
    key = {
        "punaises": [("Quel prix ?", "À partir de 120 € par passage, deux à trois passages, ou 1 200 € HT en traitement thermique.", "pdl-courbevoie", "Prix et exemples de budget"),
                     ("Comment être sûr ?", "Cherchez points noirs, mues et insectes bruns de 4 à 7 mm sur le sommier et la tête de lit.", "pdl-boulogne", "Méthode d'inspection"),
                     ("Qui paie en location ?", "Le bailleur en principe, sauf s'il prouve la responsabilité du locataire.", "pdl-levallois", "Droits et recours"),
                     ("Comment s'en débarrasser ?", "Isoler le linge, préparer les pièces, traiter, puis contrôler pendant plusieurs semaines.", "pdl-nanterre", "Guide complet en cinq étapes")],
        "frelons": [("Quel prix ?", "À partir de 120 € pour un nid accessible. La hauteur et l'accès font varier le devis.", "fre-hyeres", "Détail des tarifs"),
                    ("Quelle espèce ?", "Le frelon asiatique est presque noir avec des pattes jaunes. L'entrée de son nid est sur le côté.", "fre-talence", "Guide visuel"),
                    ("Quelle aide ?", "Dans les Bouches-du-Rhône, la moitié du prix jusqu'à 100 € pour un nid de frelons asiatiques, sous conditions.", "fre-aubagne", "Démarches et documents"),
                    ("Une piqûre ?", "Gêne respiratoire, malaise ou piqûre dans la bouche : appelez le 15.", "fre-begles", "Gestes d'urgence")],
        "rongeurs": [("Quel prix ?", "À partir de 120 €, diagnostic gratuit. Le nombre de visites et les accès à fermer comptent.", "rat-paris", "Prix par type de lieu"),
                     ("Pourquoi reviennent-ils ?", "Parce qu'un passage reste ouvert : 6 mm suffisent à une souris, 2 cm à un rat.", "rat-marseille", "Points à fermer"),
                     ("Quel piège ?", "Une tapette contre la plinthe, l'appât côté mur, plusieurs pièges à la fois.", "rat-nice", "Comparatif des pièges")],
        "cafards": [("Quel prix ?", "À partir de 120 € au gel, diagnostic gratuit.", "cafards-lyon", "Prix et préparation"),
                    ("Logement dégradé ?", "Prévenez le bailleur par écrit, puis le service d'hygiène de la commune.", "nuisibles-strasbourg", "Démarches")],
        "nettoyage": [("Quel prix ?", "Sur devis : le volume, l'accès et l'état sanitaire déterminent le montant.", "dio-strasbourg", "Calculer le volume"),
                      ("Comment aider un proche ?", "Cherchez son accord et associez médecin, travailleur social et famille.", "dio-toulouse", "Conseils et aides"),
                      ("Après un décès ?", "Le nettoyage revient à la famille ou au propriétaire, pas aux services funéraires.", "dio-nice", "Démarches dans l'ordre"),
                      ("Un gros débarras ?", "Comptez le volume en mètres cubes et obtenez l'accord de tous les héritiers avant de vider.", "debarras-selestat", "Volumes, tri et succession")],
    }
    keys = lambda k: '<ul class="keys">' + "".join(f'<li><h3>{typo(q)}</h3><p>{typo(r)}</p><a href="{x["href"](a)}">{typo(l)}</a></li>' for q, r, a, l in key[k]) + "</ul>"
    trail = [("Accueil", "/"), ("Conseils", "/blog-list")]
    by = {k: [a for a in x["ARTS"].values() if a["cat"] == k] for k in CATS}
    nav = "".join(f'<li><a href="#{k}">{c["name"]} <span>{len(by[k])}</span></a></li>' for k, c in CATS.items())
    secs = "".join(f'<section class="sec list" id="{k}"><div class="wrap"><header class="sec-h"><h2>{c["name"]}</h2><p>{typo(intros[k])}</p></header>{keys(k)}<ul class="cards">{"".join(x["card"](a) for a in sorted(by[k], key=lambda a: a["pub"], reverse=True))}</ul></div></section>' for k, c in CATS.items())
    body = pagehead(x, "Conseils contre les nuisibles et pour le nettoyage", typo("Des réponses pratiques, rédigées par situation et par ville. Choisissez un thème."), "bloc-notes-stylo", trail) + f'<nav class="chips" aria-label="Thèmes"><div class="wrap"><ul>{nav}</ul></div></nav>' + secs
    items = [a for k in CATS for a in sorted(by[k], key=lambda a: a["pub"], reverse=True)]
    g = x["webpage"]("/blog-list", title, desc, trail, "CollectionPage", mainEntity={"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{x['U']}/{a['slug']}", "name": plain(a["h1"])} for i, a in enumerate(items)]})
    return x["layout"]("/blog-list", title, desc, body, g, x["og"]("bloc-notes-stylo")), ["bloc-notes-stylo"]

def zones(x):
    title = "Zones d'intervention partout en France | Hygiène Hexagone"
    desc = "Marseille, Toulon, Nice, Bordeaux, Paris, Lyon, Strasbourg, Metz, Nantes, Toulouse : nos zones d'intervention contre les nuisibles et pour le nettoyage Diogène."
    trail = [("Accueil", "/"), ("Zones d’intervention", "/zones-dintervention")]
    regs = [("d13", "Bouches-du-Rhône", ["13"], "Centres anciens, villas avec jardin et étang de Berre. Frelons d'avril à novembre, rats et cafards toute l'année."),
            ("d83", "Var", ["83"], "Résidences secondaires, campings et vignobles. Un contrôle avant l'été évite la plupart des urgences."),
            ("d06", "Alpes-Maritimes", ["06"], "Copropriétés, locations saisonnières et maisons de colline. Nous adaptons nos horaires aux occupants."),
            ("d33", "Gironde", ["33"], "Échoppes mitoyennes, jardins de la métropole et forêt. Le frelon asiatique y est installé de longue date."),
            ("idf", "Paris et Île-de-France", ["75", "92", "94"], "Immeubles collectifs, hôtels et commerces. Le traitement se raisonne souvent à l'échelle du bâtiment."),
            ("d69", "Lyon et le Rhône", ["69"], "Appartements et restaurants de la Presqu'île à la Croix-Rousse."),
            ("d67", "Strasbourg et le Bas-Rhin", ["67"], "De Haguenau à Sélestat : punaises de lit en maison, en immeuble, en gîte ou en entreprise, nettoyage Diogène, après décès et gros débarras."),
            ("d57", "Metz et la Moselle", ["57"], "De Thionville à Sarrebourg : nettoyage Diogène, après décès, débarras de logements et de locaux, remise en état après squat."),
            ("d44", "Nantes et la Loire-Atlantique", ["44"], "Débarras et assainissement pour propriétaires et bailleurs."),
            ("d31", "Toulouse et la Haute-Garonne", ["31"], "Nettoyage Diogène, avec l'accord et l'accompagnement de l'occupant.")]
    lab = {"punaises": "Punaises de lit", "frelons": "Guêpes et frelons", "rongeurs": "Rats et souris", "cafards": "Cafards et nuisibles", "nettoyage": "Diogène et désinfection"}
    out = ""
    for i, n, ds, t in regs:
        cities = {}
        for a in x["ARTS"].values():
            if a["dept"] in ds: cities.setdefault(a["city"], []).append(a)
        near = sorted({m for v in cities.values() for a in v for m in a["near"]} - set(cities))
        def lk(v):
            seen, r = {}, ""
            for a in sorted(v, key=lambda a: list(CATS).index(a["cat"])):
                dup = sum(b["cat"] == a["cat"] for b in v) > 1
                r += f'<li><a href="/{a["slug"]}">{typo(a["h1"]) if dup else lab[a["cat"]]}</a></li>'
            return r
        rows = "".join(f'<div class="town"><h3>{typo(c)}</h3><ul>{lk(v)}</ul></div>' for c, v in sorted(cities.items(), key=lambda kv: (-len(kv[1]), kv[0])))
        out += f'<section class="region" id="{i}"><div><h2>{typo(n)}</h2><p>{typo(t)}</p><p class="near">Également{NB}: {typo(", ".join(near))}.</p></div><div class="townsg">{rows}</div></section>'
    nav = "".join(f'<li><a href="#{r[0]}">{typo(r[1].split(" et ")[0])}</a></li>' for r in regs)
    body = pagehead(x, "Zones d’intervention{0}: nuisibles, désinfection et débarras partout en France".format(NB), typo("Nous intervenons dans toute la France pour les nuisibles, le nettoyage Diogène, la désinfection et le nettoyage après décès. Trouvez votre secteur ou appelez-nous."), "campagne-francaise", trail, f'<p>{x["call"]()}</p>', carte("zmap-d")) + \
        f'<nav class="chips" aria-label="Secteurs"><div class="wrap"><ul>{nav}</ul></div></nav><div class="wrap">{out}</div>' + \
        f'<section class="sec mist"><div class="wrap two two-r"><div><h2>Votre ville n’est pas dans la liste{NB}?</h2><p>La liste ci-dessus correspond aux communes traitées dans nos articles. Elle ne limite pas nos déplacements. Donnez-nous votre code postal et la nature du problème{NB}: nous vous confirmons le délai et le prix de départ.</p><p class="hero-a">{x["call"]()}<a class="btn btn-line" href="/contact#devis">Demander un devis</a></p></div><div class="duo">{x["pic"]("campagne-francaise", "(max-width:900px) 46vw, 280px")}{x["pic"]("village-vu-du-ciel", "(max-width:900px) 46vw, 280px")}</div></div></section>'
    return x["layout"]("/zones-dintervention", title, desc, body, x["webpage"]("/zones-dintervention", title, desc, trail), x["og"]("campagne-francaise")), ["campagne-francaise", "village-vu-du-ciel"]

def contact(x):
    title = "Contact et devis gratuit, 7 j/7 | Hygiène Hexagone"
    desc = "Contactez Hygiène Hexagone au 07 80 96 36 92 ou par formulaire : nuisibles, nettoyage Diogène, désinfection, après décès. Devis gratuit, partout en France."
    trail = [("Accueil", "/"), ("Contact", "/contact")]
    body = pagehead(x, "Contact et devis gratuit", typo("Nuisibles, débarras Diogène, désinfection ou nettoyage après décès : parlez-nous de votre situation."), "telephone-bureau", trail) + f"""
<section class="sec"><div class="wrap two two-f">
<div><h2>Le plus rapide{NB}: appelez</h2><p class="big">{x["call"]("tel-big")}</p><p>Joignables 7{NB}j/7, partout en France.<br><a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
<h3>Ce qui nous aide à vous répondre</h3><ul class="ticks"><li>La ville et l’étage</li><li>Depuis quand, et dans quelles pièces</li><li>Une photo de l’insecte, du nid ou du logement</li><li>La présence d’enfants, d’animaux ou d’une personne allergique</li></ul>
<div class="warn"><p><strong>Urgence vitale</strong></p><p>Piqûre avec gêne respiratoire, malaise, gonflement du visage{NB}: appelez d’abord le <a href="tel:15">15</a> ou le <a href="tel:112">112</a>.</p></div></div>
<div><h2>Demandez votre devis</h2><p>Décrivez votre besoin en quelques instants. Nous étudions votre demande et vous recontactons.</p>{x["form"]()}</div>
</div></section>
<section class="sec mist"><div class="wrap two two-r"><div><h2>Après votre appel</h2><p>Nous notons votre demande, vous indiquons les gestes à faire en attendant et fixons le passage du technicien. Vous recevez un devis gratuit, à accepter avant tout début de travaux.</p><div class="certs">{x["pic"]("logo-certibiocide", "170px")}{x["pic"]("logo-certiphyto", "260px")}</div></div><div>{x["pic"]("bureau-equipe", "(max-width:900px) 92vw, 560px")}</div></div></section>"""
    return x["layout"]("/contact", title, desc, body, x["webpage"]("/contact", title, desc, trail, "ContactPage"), x["og"]("telephone-bureau")), ["telephone-bureau", "bureau-equipe"]

def textpage(x, path, title, desc, h1, inner):
    trail = [("Accueil", "/"), (h1, path)]
    body = f'<div class="wrap prose legal">{x["breadcrumb"](trail)}<h1>{h1}</h1>{inner}</div>'
    return x["layout"](path, title, desc, body, x["webpage"](path, title, desc, trail), x["og"]("desinfection-interieur")), []

def legal(x):
    m = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
    return textpage(x, "/mention-legales", "Mentions légales | Hygiène Hexagone", "Mentions légales du site hygiene-hexagone.fr : éditeur, hébergement, propriété intellectuelle, responsabilité et droit applicable.", "Mentions légales", f"""
<h2>Éditeur du site</h2><p>Le présent site est édité par Hygiène Hexagone.</p><p>Aziabox<br>E-mail{NB}: {m}<br>Téléphone{NB}: <a href="tel:{x['TEL']}">{x['PHONE']}</a></p>
<h2>Hébergement</h2><p>Le site est hébergé par <a href="https://www.hostinger.com" rel="noopener">Hostinger</a>, fournisseur de services d’hébergement web.</p>
<h2>Propriété intellectuelle</h2><p>L’ensemble des contenus présents sur le site (textes, images, logos, graphismes, vidéos, icônes, etc.) est protégé par les dispositions du Code de la propriété intellectuelle.</p><p>Toute reproduction, représentation, modification, publication ou adaptation de tout ou partie des éléments du site, quel que soit le moyen ou le procédé utilisé, est interdite sans autorisation préalable écrite de l’éditeur.</p>
<h2>Responsabilité</h2><p>L’éditeur s’efforce de fournir sur le site des informations aussi précises que possible. Toutefois, il ne pourra être tenu responsable des omissions, inexactitudes ou carences dans la mise à jour des informations.</p><p>L’utilisateur reconnaît utiliser les informations du site sous sa responsabilité exclusive.</p>
<h2>Liens hypertextes</h2><p>Le site peut contenir des liens vers des sites externes. L’éditeur ne peut être tenu responsable du contenu de ces sites tiers.</p>
<h2>Droit applicable</h2><p>Les présentes mentions légales sont soumises au droit français. Tout litige relatif à leur interprétation ou à leur exécution relève de la compétence des juridictions françaises.</p>""")

def privacy(x):
    m = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
    ul = lambda *l: "<ul>" + "".join(f"<li>{typo(i)}</li>" for i in l) + "</ul>"
    return textpage(x, "/politque-de-confidentialite", "Politique de confidentialité | Hygiène Hexagone", "Quelles données Hygiène Hexagone collecte via son site, pourquoi, combien de temps, et comment exercer vos droits RGPD.", "Politique de confidentialité", f"""
<h2>1. Introduction</h2><p>La présente politique de confidentialité explique comment Hygiène Hexagone collecte, utilise et protège les données personnelles des utilisateurs du site.</p>
<h2>2. Données collectées</h2><p>Selon l’utilisation du site, les données suivantes peuvent être collectées{NB}:</p>{ul("Nom et prénom ;", "Adresse e-mail ;", "Numéro de téléphone ;", "Informations transmises via les formulaires de contact ;", "Données techniques de navigation (adresse IP, navigateur, pages consultées, etc.).")}
<h2>3. Finalités du traitement</h2><p>Les données personnelles sont collectées afin de{NB}:</p>{ul("Répondre aux demandes de contact ;", "Assurer le suivi commercial des demandes ;", "Améliorer le fonctionnement du site ;", "Garantir la sécurité du site ;", "Respecter les obligations légales.")}
<h2>4. Base légale du traitement</h2><p>Les traitements de données reposent sur{NB}:</p>{ul("Le consentement de l'utilisateur ;", "L'exécution de mesures précontractuelles ou contractuelles ;", "Les obligations légales applicables ;", "L'intérêt légitime de l'éditeur pour assurer la gestion et la sécurité du site.")}
<h2>5. Destinataires des données</h2><p>Les données collectées sont destinées exclusivement à Hygiène Hexagone et, le cas échéant, à ses prestataires techniques agissant pour son compte.</p><p>Les données ne sont ni vendues ni cédées à des tiers à des fins commerciales.</p>
<h2>6. Durée de conservation</h2><p>Les données sont conservées pendant la durée nécessaire à la réalisation des finalités pour lesquelles elles ont été collectées et conformément aux obligations légales en vigueur.</p>
<h2>7. Sécurité</h2><p>Hygiène Hexagone met en œuvre des mesures techniques et organisationnelles appropriées afin de protéger les données personnelles contre toute perte, accès non autorisé, divulgation ou altération.</p>
<h2>8. Droits des utilisateurs</h2><p>Conformément au Règlement Général sur la Protection des Données (RGPD), vous disposez des droits suivants{NB}:</p>{ul("Droit d'accès ;", "Droit de rectification ;", "Droit à l'effacement ;", "Droit à la limitation du traitement ;", "Droit d'opposition ;", "Droit à la portabilité des données ;", "Droit de retirer votre consentement à tout moment.")}<p>Pour exercer ces droits, vous pouvez contacter{NB}: {m}</p>
<h2>9. Cookies</h2><p>Le site peut utiliser des cookies afin d’améliorer l’expérience utilisateur et de réaliser des statistiques de fréquentation.</p><p>La mesure d’audience utilise Google Analytics. Elle n’est activée qu’avec votre accord, que vous pouvez retirer à tout moment avec le lien « Gérer les cookies » en bas de page. Votre choix est conservé six mois.</p><p>L’utilisateur peut configurer son navigateur pour refuser tout ou partie des cookies.</p>
<h2>10. Contact</h2><p>Pour toute question relative à cette politique de confidentialité ou au traitement de vos données personnelles{NB}:</p><p>Hygiène Hexagone<br>16 rue de la République, Paris, France<br>E-mail{NB}: {m}</p>""")

def notfound(x):
    body = f"""<div class="wrap prose legal"><h1>Cette page n’existe pas</h1><p>L’adresse est peut-être incomplète. Voici où aller ensuite{NB}:</p>
<ul><li><a href="/">Accueil</a></li><li><a href="/blog-list">Tous les conseils</a></li><li><a href="/zones-dintervention">Zones d’intervention</a></li><li><a href="/contact">Contact et devis</a></li></ul><p>{x["call"]()}</p></div>"""
    return x["layout"]("/404", "Page introuvable | Hygiène Hexagone", "Cette page n'existe pas ou plus.", body, [x["ORG"], x["WEBSITE"]], x["og"]("desinfection-interieur"), robots="noindex, follow")
