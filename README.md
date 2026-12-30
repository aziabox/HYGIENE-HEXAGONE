# Hygiène Hexagone

Site statique de https://hygiene-hexagone.fr : 68 pages, sans base de données ni dépendance côté serveur, hormis PHP pour le formulaire.

## Mettre en ligne

Le contenu du dossier `public/` est le site complet.

1. Prenez un hébergement web Hostinger (hPanel, avec gestionnaire de fichiers). Le créateur de site Hostinger actuel ne peut pas accueillir ce code.
2. Déposez **le contenu** de `public/` dans `public_html/`, fichier `.htaccess` compris (il est masqué par défaut).
3. Créez la boîte `info@hygiene-hexagone.fr` si elle n'existe pas sur cet hébergement, puis envoyez une demande de test depuis `/contact`.
4. Testez sur l'adresse temporaire de Hostinger **avant** de faire pointer le domaine. Ne supprimez pas l'ancien site avant ce contrôle.
5. Faites pointer le domaine, activez le certificat SSL, puis renvoyez `https://hygiene-hexagone.fr/sitemap.xml` dans la Search Console.

Notez les enregistrements DNS de messagerie (MX, SPF, DKIM) avant tout changement de DNS, sinon les e-mails s'interrompent.

## Modifier

| Quoi | Où |
| --- | --- |
| Téléphone, e-mail, date de mise à jour | `src/content/site.json` (le numéro figure aussi dans `src/static/contact.php`, `src/assets/site.js` et la description de `/contact` dans `tools/pages.py`) |
| Articles | `src/content/articles/*.md` |
| Date de publication et images d'un article | `src/content/articles.json` |
| Pages fixes | `tools/pages.py` |
| Style, script | `src/assets/` |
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
