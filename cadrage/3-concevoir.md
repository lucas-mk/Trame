---
phase: 3
statut: brouillon
---
# 3. Concevoir

## Parcours cibles (JR)

| ID | Parcours cible | Profil | Remplace (JR actuel) | Gain attendu | BN |
|----|----------------|--------|----------------------|--------------|----|

## Fonctionnalités par étape de parcours (FN)
Pour chaque étape d'un parcours cible : ce que l'utilisateur doit pouvoir faire et les informations dont il a besoin à ce moment-là. Les écrans en découlent.

| ID | Parcours | Étape | Ce que l'utilisateur doit pouvoir faire | Informations nécessaires | BN |
|----|----------|-------|------------------------------------------|--------------------------|----|

## Explorations
Pour les écrans clés, 2 ou 3 variantes réellement différentes (pas des retouches), dans `mockups/explorations/`, comparées côte à côte sur `mockups/explorations/index.html`. Le choix est une décision.

| Variantes (fichiers) | Écran | Ce qui les distingue | Revue Figma (lien, si miroir) | Choix et raison (DEC) |
|----------------------|-------|----------------------|-------------------------------|-----------------------|

## Écrans (UX)
Déduits des FN : un écran regroupe les FN d'une ou plusieurs étapes. Source : croquis / capture / Figma / prototype / IA. Statut : brouillon → testé (phase 4) → validé.

Version de maquettes en cours : **v1** (`mockups/v1/`, point d'entrée `mockups/v1/index.html`). Une nouvelle version est créée après une décision « itérer » en phase 4.

| ID | Écran | Parcours | FN portées | Source | Maquette | Figma (frame d'origine ou de revue) | Composants | Statut |
|----|-------|----------|------------|--------|----------|-------------------------------------|------------|--------|

## Hypothèses d'usage (HY)
Tout usage incertain. Testées en phase 4.

| ID | Hypothèse | Comment la tester | Liens (JR / UX / PR) |
|----|-----------|-------------------|----------------------|

## Lots (WP)
Un lot = une tranche de valeur livrable seule, estimable en quelques semaines, avec un résultat testable.

| ID | Lot | BN | PR | JR / UX | NFR | Priorité | Dépend de |
|----|-----|----|----|---------|-----|----------|-----------|

## Hors périmètre
_À compléter_

## Définition de fini
- [ ] Chaque BN Must est couvert par un lot
- [ ] Chaque lot a des BN, des PR, des JR ou UX, et ses dépendances
- [ ] Chaque étape des parcours cibles a ses FN, et chaque FN est portée par un écran
- [ ] Chaque écran a un parcours, ses FN et une maquette (ou une raison)
- [ ] Écrans clés explorés en variantes (taille M et L), choix tracé en DEC
- [ ] Aucun élément hors kit (`ui-gap`) dans la version en cours ; `ECARTS.md` à jour et chaque écart traité (Q ou DEC)
- [ ] La version en cours est cliquable de bout en bout depuis son `index.html` (`trace.py` sans erreur de liens)
- [ ] Les usages incertains sont des HY
- [ ] DEC « Validation de 3-concevoir.md »
