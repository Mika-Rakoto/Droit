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
- Pages de 420 x 896 pt, fond crème, quadrillage bleu pâle, marge rouge à gauche, numéro de page en bas à droite (« droit · N / total »).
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

## État d'avancement
- [x] Sources et PDF original déposés dans le dépôt
- [ ] Polices récupérées (fonts/)
- [ ] Moteur de rendu (engine/) : fond, titres, encadrés, post-it, flèches, schémas
- [ ] Cours 1 : suite à partir de « Section 3 : Les sources des obligations »
- [ ] Cours 2, 3, 4, 5
- [ ] Assemblage final et contrôle visuel de toutes les pages

## Journal (ajouter une ligne par étape poussée)
- Base du projet créée : sources, PDF original, ce fichier.
