# Rapport de refonte, 30 décembre 2026

## Renforcement SEO et GEO, 30 décembre 2026

Mesuré par `python3 tools/audit.py` (grille interne de 12 critères ; elle juge les pages, pas leur position réelle).

| Critère | Avant | Après |
| --- | --- | --- |
| Score moyen de la grille | 65/100 | 92/100 |
| Longueur moyenne des articles | 604 mots | 911 mots |
| Articles citant une source officielle | 11 sur 62 | 62 sur 62 |
| Articles avec cinq questions en FAQ | 0 | 62 |
| Texte dupliqué entre articles | 3,8 % | 3,4 % |

- **Accès des robots, à vérifier chez Hostinger.** Des requêtes de test se présentant comme `bingbot` et `Applebot` reçoivent une erreur 403 du CDN, et `GPTBot` une erreur 429. Le `robots.txt` autorise tout. Le CDN peut bloquer seulement les faux robots : Bing Webmaster Tools permet de trancher.
- **Aide du Département 13.** Elle exige une entreprise de la liste départementale. Vérifiez si vous y figurez.
- **Fréjus et Saint-Raphaël.** L'agglomération détruit elle-même les nids de frelons asiatiques signalés. Les articles le disent.
- **Sources.** Les informations viennent d'une recherche web ; les pages officielles n'ont pas pu être ouvertes depuis cet environnement. Relisez les conditions des aides au début de chaque saison.

## À faire par le propriétaire du site

Ces points demandent une décision ou un document que le site actuel ne fournit pas.

1. **Mentions légales incomplètes.** Il manque la forme juridique, le SIREN, l'adresse du siège, le directeur de la publication, et l'adresse et le téléphone de l'hébergeur. Le lien entre « Hygiène Hexagone » et « Aziabox » n'est pas expliqué. Ces mentions sont obligatoires.
2. **Adresse à confirmer.** La politique de confidentialité indique « 16 rue de la République, Paris », sans code postal. Je l'ai laissée telle quelle et ne l'ai pas utilisée ailleurs. Le site est donc déclaré à Google comme `Organization`, pas comme `LocalBusiness`.
3. **Téléphone.** Le site utilise partout le 07 80 96 36 92, à votre demande. Les anciens numéros (07 45 89 03 02, 07 56 82 27 85, 04 51 45 33 16, 05 37 07 39 14, 02 59 50 32 06) ont été retirés. Mettez aussi à jour votre fiche Google et les annuaires où ils figurent.
4. **Certifications.** Les logos Certibiocide et Certiphyto sont conservés. Vérifiez que les certificats sont valides et que vous avez le droit d'afficher le logo du ministère de l'Agriculture. Le Certiphyto concerne les produits phytosanitaires, pas les biocides utilisés contre les nuisibles.
5. **Droits sur les images.** Plusieurs photos sont des captures d'écran, certaines semblent venir de banques d'images ou d'un générateur. Toutes sont conservées, mais vérifiez les licences, surtout pour les « avant / après », qui ne sont pas présentés comme vos chantiers.
6. **Assurances de service.** Confirmez que le certificat de décontamination, les véhicules sans marquage, le délai de 24 h et la garantie écrite sur le devis correspondent à votre pratique. Ils viennent de l'ancien site.
7. **Durée de conservation des données.** La politique de confidentialité reste vague. Précisez une durée, par exemple trois ans après le dernier contact.

## Ce que l'audit a montré

| Constat sur l'ancien site | Résultat |
| --- | --- |
| 48 % de texte dupliqué entre articles | 3,8 % (séquences de 8 mots communes) |
| Deux H1 sur chaque article | Un seul par page |
| Aucun lien dans les articles, blog absent du menu | 5 liens entrants au minimum par article |
| Trois pages et le blog sans description | 68 titres et descriptions uniques |
| Marque « Pronet France » dans deux pages | Retirée |
| Liens « Nuisibles » et « Nettoyage » vides dans le pied de page | Fonctionnels |
| Images sans texte alternatif, chargées depuis des sites tiers | Hébergées sur le site, en AVIF et WebP |
| Vidéo d'accueil de 9 Mo | 0,7 Mo, sur ordinateur seulement, avec bouton pause |

## Ce qui a été conservé

- Les 68 URL, à l'identique, y compris `/politque-de-confidentialite` et les adresses terminées par un tiret.
- Les 62 articles, leur sujet, leur ville et leur date de publication.
- Les 130 images et la vidéo.
- La mesure Google Analytics (G-QZYFV5NG08), chargée seulement après accord. Les appels et les envois de formulaire y sont désormais comptés.
- Le fichier `robots.txt` et l'adresse du sitemap. Les réponses `/contact.html` et `/contact/` redirigent vers `/contact`.

## Ce qui a été réécrit ou retiré

Les 62 articles ont été entièrement réécrits, chacun avec un angle propre. Les paragraphes répétés d'une ville à l'autre ont disparu.

Retiré, faute de preuve ou parce que c'était inexact :
- « leader », « résultats garantis », « reconnus par les ARS », produits « sans danger » (formulation interdite pour les biocides) ;
- les travaux de plomb, d'eau potable et de structure, qui relèvent d'autres métiers ;
- les références juridiques périmées : tribunal d'instance, arrêté de péril, insalubrité « irrémédiable ».

Ajouté, avec les sources en bas d'article : loi du 14 mars 2025 sur le frelon asiatique, données de l'Anses, procédure d'insalubrité en vigueur.

## Contrôles effectués

| Contrôle | Résultat |
| --- | --- |
| Pages et URL d'origine | 68 sur 68 |
| Liens internes et ancres | 3 805 liens vérifiés, aucun cassé |
| Titres, descriptions, H1, hiérarchie, canonicals | Aucune erreur |
| Données structurées | JSON valide, références cohérentes, FAQ visibles dans la page |
| Lighthouse (6 mesures, 4 pages, serveur local) | 100 partout ; affichage principal en 0,4 à 1,7 s |
| Affichage de 320 à 1 440 px | Aucun débordement |
| Redirections, page 404, en-têtes | Testés avec un vrai serveur Apache |
| Formulaire | Validation, anti-robot, limite d'envoi et contenu de l'e-mail testés avec un envoi simulé |

Non testé : la réception des données par Google Analytics, l'envoi réel d'e-mail et les temps de réponse chez Hostinger, l'outil de test des résultats enrichis de Google, et l'ouverture des liens vers les sources officielles depuis cet environnement.

## Limites

- Google réserve désormais l'affichage enrichi des FAQ à quelques sites officiels. Le balisage reste utile à la compréhension, mais n'attendez pas d'encadré.
- Aucune optimisation ne garantit une position ni une citation par ChatGPT, Gemini ou un autre moteur.
- Les titres et textes changent sur tout le site en même temps : attendez-vous à des fluctuations de quelques semaines. Exportez vos données Search Console avant la bascule.
- Aucun avis client n'est affiché, car le site n'en contenait pas.
- Le téléphone au format 07 et l'absence d'adresse limitent le référencement local. Une fiche Google Business Profile exacte aiderait davantage que du contenu supplémentaire.
