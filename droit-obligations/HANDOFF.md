# Passation : PDF « Droit des obligations » (style cahier Noteshelf)

Ce fichier permet à un autre Claude de reprendre le travail exactement là où il s'est arrêté.
**Le tenir à jour à chaque étape poussée.**

## Objectif demandé par l'utilisateur
Prolonger le PDF existant (`original/Droit_obligations_Noteshelf1.pdf`, 10 pages) avec la suite du cours
(`sources/cours_complet.txt`), **à la fin du même PDF**, dans le même style, avec des illustrations,
des schémas et des logiques (flèches, pyramides, tableaux de comparaison, arbres de décision...).

## Règles de travail données par l'utilisateur (à respecter)
- Il est sur l'offre gratuite : **ne pas s'arrêter pour livrer un résultat partiel à la fin**, travailler jusqu'au bout
  du quota disponible, en poussant chaque étape terminée sur GitHub.
- Dépôt : `Mika-Rakoto/Test` (public). Droit d'écrire directement dessus, **sans demander la permission** à chaque fois.
- Pousser souvent (un commit par chapitre ou par brique terminée) avec le script `push.sh` décrit plus bas.
- Répondre à l'utilisateur en français.
- Ne jamais modifier les 10 pages originales : les nouvelles pages sont générées par script puis fusionnées après la page 10.

## Ce que couvre déjà le PDF original (10 pages)
- p.1 titre + programme ; p.2 définition du droit ; p.3 sources du droit et hiérarchie des normes (pyramide) ;
  p.4 droit public / droit privé ; p.5 droit des contrats ; p.6 textes de base (LTGO 1966, loi de 2016) ;
  p.7 définition de l'obligation, créancier / débiteur ; p.8 exemple pratique (commerçant / fournisseur, 2 M Ar) ;
  p.9 les trois catégories (donner, faire, ne pas faire) ; p.10 fiche « À retenir ».
- **La suite commence donc à « Section 3 : Les sources des obligations »** (ligne 73 de `sources/cours_complet.txt`,
  numérotation de `grep -n`, qui commence à 1).

## Le fichier source contient CINQ cours mis bout à bout (numéros de ligne approximatifs, vérifier avec `grep -n`)
| Cours | Lignes | Contenu |
|---|---|---|
| 1. Droit des contrats et des obligations | 1 à ~868 | Parties 1 à 9 + conclusion (obligation, contrat, formation, contrats spéciaux, clauses, effets, inexécution, cas pratiques, exercices, synthèse, textes) |
| 2. Droit commercial malgache | ~869 à ~1623 | histoire et sources, actes de commerce, commerçant, fonds de commerce, concurrence, arbitrage |
| 3. Droit du travail malgache | ~1624 à ~2090 | fondements, relation individuelle, pouvoirs de l'employeur, subordination, cas pratiques, fiche de révision |
| 4. Droit des marques | ~2091 à ~2489 | propriété intellectuelle, conditions, dépôt, droits du titulaire, droit international, contrefaçon, cas pratiques |
| 5. Protection des données personnelles | ~2490 à 3020 | fondements, cadre malgache, RGPD, comparaison, cas pratiques |

Ordre de travail : suivre l'ordre du fichier (cours 1 d'abord, jusqu'au bout, puis 2, 3, 4, 5).

## Style du cahier (à reproduire exactement)
- Pages de 420 x 896 pt, fond crème, quadrillage bleu pâle, marge rouge à gauche, numéro de page en bas à droite (pages nouvelles : « droit · p. N », sans total car les 10 pages d'origine ne doivent pas être modifiées).
- Polices manuscrites : Patrick Hand, Caveat Brush (titres), Kalam Regular et Bold, Indie Flower.
- Composants vus dans l'original : pastille rouge de date, titre rouge souligné, numéros dans des cercles de couleur,
  mots-clés surlignés au feutre jaune ou en rouge gras, encadrés colorés à coins arrondis (rouge, orange, vert, bleu, violet),
  post-it jaune incliné, flèches de couleur, pyramide, balance, schémas à deux colonnes, fiche « À retenir » en fin de chapitre.

## Organisation prévue du dépôt
```
droit-obligations/
  HANDOFF.md            ce fichier
  sources/              texte brut du cours
  original/             PDF d'origine (10 pages), intact
  fonts/                polices .ttf (licence OFL) pour la génération
  engine/               bibliothèque de dessin ReportLab (fond, composants, schémas)
  content/              un module Python par partie du cours (blocs de contenu + figures)
  build.py              génère les pages et fusionne avec l'original
  output/               PDF générés
```

## Script de push (hors dépôt, dans /home/claude/push.sh sur la session d'origine)
`push.sh "message"` fait : `git add -A`, commit avec les lignes d'attribution Claude, `git push origin main`, puis compare les HEAD local et distant.
Si le script n'existe plus, refaire à la main : cloner `https://github.com/Mika-Rakoto/test` (ajouter le dépôt à la session avec l'outil `add_repo`, accès `push`),
commit, `git push -u origin main`. Le message « push negotiation failed » est sans gravité.

## Comment reprendre (mode d'emploi du moteur)
- Dépendances : `pip install reportlab pypdf --break-system-packages`. Polices déjà dans `fonts/` (téléchargées depuis `raw.githubusercontent.com/google/fonts/main/ofl/...`).
- `python build.py` régénère `output/suite.pdf` (pages nouvelles) et `output/Droit_obligations_complet.pdf` (10 pages originales + suite). Il affiche `y final` par page : < 40 = débordement.
- Une page = une fonction `pNN(P)` dans `content/<module>.py`, listée dans `PAGES` ; le module est à ajouter dans `MODULES` de `build.py`. `START` (= 11) est le numéro de la première page nouvelle.
- `engine/draw.py` fournit : `Page` (fond quadrillé, `pill`, `section`, `subtitle`, `para`, `bullets`, `pills` (étiquettes), `card`, `duo` (deux cartes + VS), `postit`, `letter` (feuille blanche), `eq3` (équation A + B = C), `arrow`, `label`, `chip`, `stick` (bonhomme), `rrect`), et les balises de texte `red() blue() green() orange() purple() mark()`.
- Zone utile : x de 28 à 392 (largeur 364), de y = 850 jusqu'à ~45 (pied de page à y = 22). Curseur vertical : `P.y`.
- Piège : ne pas utiliser les caractères Unicode exotiques (flèches, exposants) dans les polices manuscrites ; dessiner les flèches avec `P.arrow`.
- Piège shell : `sh` ne développe pas `{a,b}` ; faire des `mkdir -p` séparés. Contrôle visuel : `pdftoppm -r 60 -f 11 -l 15 -png output/Droit_obligations_complet.pdf /tmp/prev` puis regarder les images.

## État d'avancement
- [x] Sources et PDF original déposés dans le dépôt
- [x] Polices récupérées (fonts/)
- [x] Moteur de rendu (engine/draw.py) : fond, titres, encadrés, duo, post-it, flèches, bonhommes, schémas (radial, colonnes, arbre de décision)
- [x] Cours 1, pages 11 à 20 (`content/cours1_a.py` p.11-15, `cours1_b.py` p.16-17, `cours1_c.py` p.18-20) : sources des obligations (p.11), définition du contrat (p.12), éléments essentiels (p.13), classifications (p.14), 2e partie : 4 conditions de validité + capacité (p.15), consentement et vices (p.16), objet, cause licite, forme (p.17), négociation et offre (p.18), acceptation et conclusion (p.19), Schéma n° 1 des étapes de formation (p.20)
- [x] Cours 1, 3e partie (contrats d'affaires), pages 21 à 26 dans `content/cours1_d.py` : vente (p.21), fourniture + bail (p.22), prestation + mandat (p.23), transport + sous-traitance (p.24), société + tableau comparatif (p.25), fiche « À retenir » (p.26)
- [x] Cours 1, 4e et 5e parties, pages 27 à 33 dans `content/cours1_e.py` : clauses 1-4 (p.27), 5-8 (p.28), 9-12 (p.29), rédiger un contrat + schéma n° 2 (p.30), effets du contrat (p.31), inexécution (p.32), schéma n° 3 (p.33)
- [x] Cours 1, fin (pages 34 à 43, `content/cours1_f.py`) : cas pratiques 1 à 4 (p.34-37), questions de cours (p.38), vrai/faux (p.39), notions + tableau récapitulatif (p.40), 3 schémas + 4 questions (p.41), textes à connaître (p.42), conclusion (p.43). **Cours 1 terminé.**
- [x] Cours 2, intro + 1re partie (pages 44 à 51, `content/cours2_a.py`, avec `title_page()` réutilisable pour chaque nouveau cours)
- [x] Cours 2, 2e partie (pages 52 à 58, `content/cours2_b.py`) : actes de commerce, catégories, civil/commercial, schéma n° 3, qualité de commerçant, obligations, fiche
- [x] Cours 2, 3e partie (pages 59 à 63, `content/cours2_c.py`) : fonds de commerce, éléments, schéma n° 4, exploitation, cession, précautions, nantissement, cas pratique
- [x] Cours 2, 4e et 5e parties (pages 64 à 74, `content/cours2_d.py`) : concurrence, pratiques déloyales et anticoncurrentielles, tableau, cas ; arbitrage, clause/compromis, procédure, schéma n° 5, cas. **Cours 2 terminé.**
- [x] Cours 3, pages 75 à 81 (`content/cours3_a.py`) : titre, introduction (balance), objectifs, sources nationales et internationales, contrat de travail, CDI/CDD, obligations, salaire et SME. NB : le Code du travail de référence est la loi n° 2024-014 (le cours le précise dans ses références).
- [ ] Cours 3, suite : **reprendre à « Chapitre IV – La durée du travail, le repos et les congés »** (ligne ~1785). Prochain module : `content/cours3_b.py` (pages à partir de p.82). Helper `balance()` disponible dans `cours3_a`.
- [ ] Cours 3, 4, 5
- [ ] Assemblage final et contrôle visuel de toutes les pages

## Journal (ajouter une ligne par étape poussée)
- Base du projet créée : sources, PDF original, ce fichier.
- Moteur de rendu + build.py + polices ; pages 11 à 15 du cours 1 générées et contrôlées visuellement (PDF complet : 15 pages).
- Pages 16-17 (consentement et vices, objet, cause, forme) ajoutées dans `content/cours1_b.py` ; ajout de `Page.pills` ; PDF complet : 17 pages.
- Pages 18-20 (négociation, offre, acceptation, conclusion, schéma n° 1) dans `content/cours1_c.py` ; ajout de `Page.letter`, `Page.eq3` et retour à la ligne dans `Page.pills` ; PDF complet : 20 pages.
- Pages 21-26 (3e partie : contrats d'affaires + fiche à retenir) dans `content/cours1_d.py` ; helper local `_box` ; PDF complet : 26 pages.
- Pages 27-33 (clauses, rédaction, effets, inexécution, schémas 2 et 3) dans `content/cours1_e.py` ; helpers `_clause` et `_vflow` ; PDF complet : 33 pages.
- Pages 34-43 (cas pratiques, exercices, synthèse, textes, conclusion) dans `content/cours1_f.py` ; cours 1 terminé ; PDF complet : 43 pages.
- Pages 44-51 (cours 2 : titre, introduction, histoire, sources, schémas 1 et 2) dans `content/cours2_a.py` ; PDF complet : 51 pages.
- Pages 52-58 (actes de commerce, qualité de commerçant) dans `content/cours2_b.py` ; PDF complet : 58 pages.
- Pages 59-63 (fonds de commerce) dans `content/cours2_c.py` ; PDF complet : 63 pages.
- Pages 64-74 (concurrence, arbitrage) dans `content/cours2_d.py` ; cours 2 terminé ; PDF complet : 74 pages.
- Pages 75-81 (cours 3 : introduction, sources, contrat, salaire) dans `content/cours3_a.py` ; PDF complet : 81 pages.
