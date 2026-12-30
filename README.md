# Hygiène Hexagone

Site statique de https://hygiene-hexagone.fr : 78 pages, sans base de données ni dépendance côté serveur, hormis PHP pour le formulaire.

## Mettre en ligne

Hostinger publie la racine de ce dépôt dans `public_html` : les pages générées sont donc à la racine. `src/`, `tools/` et les fichiers `.md` sont bloqués par le `.htaccess`.

1. Dans hPanel, déployez la branche `claude/festive-rubin-3ct208`, sans commande de compilation ni dossier de sortie particulier.
2. Après chaque envoi sur GitHub, relancez le déploiement si le déploiement automatique n'est pas activé.
3. Envoyez une demande de test depuis `/contact`, puis renvoyez `https://hygiene-hexagone.fr/sitemap.xml` dans la Search Console.

Notez les enregistrements DNS de messagerie (MX, SPF, DKIM) avant tout changement de DNS, sinon les e-mails s'interrompent.

## Modifier

| Quoi | Où |
| --- | --- |
| Téléphone, e-mail, date de mise à jour | `src/content/site.json` (le numéro figure aussi dans `src/static/contact.php`, `src/assets/site.js` et la description de `/contact` dans `tools/pages.py`) |
| Articles | `src/content/articles/*.md` |
| Date de publication et images d'un article | `src/content/articles.json` |
| Pages fixes | `tools/pages.py` |
| Style, script | `src/assets/` |
| Panneaux du menu | `menus()` dans `tools/build.py` |
| Carte de France | `tools/carte.py` |
| Redirections, formulaire | `src/static/` |

```bash
pip install beautifulsoup4 lxml pillow
```

```bash
python3 tools/build.py && python3 tools/check.py
```

`check.py` compare les pages à `src/content/urls-origine.txt` et échoue si une URL d'origine manque. `tools/images.py` régénère les images à partir de `src/media/` ; il n'est utile que si une photo change.

### Format d'un article

```
=== identifiant
slug: adresse-de-la-page        (ne jamais modifier)
title / h1 / desc
city: Ville | dept: 13 | near: Commune, Commune
brief: point | point
---
Introduction
## Intertitre
- liste, 1. liste numérotée, | tableau |, **gras**, [lien](@identifiant)
? Question fréquente
Réponse
```
