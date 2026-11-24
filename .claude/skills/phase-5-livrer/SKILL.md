---
name: phase-5-livrer
description: Phase 5 du projet (Livrer et mesurer) : constitution Spec Kit depuis les NFR et le design system, briefs par lot WP, enchaînement specify/clarify/plan/tasks, puis suivi des KPIs après mise en ligne. À utiliser après un go.
---

# Phase 5 — Livrer et mesurer

Document : `cadrage/5-livrer.md`. Prérequis : DEC de go dans `decisions.md`.

## 1. Constitution
Après `specify init . --ai claude`, rédige le texte pour `/speckit.constitution` à partir de :
- toutes les NFR-xx (une règle vérifiable par NFR) ;
- **la règle design system**, toujours incluse :
  > L'interface utilise exclusivement `design-system/build/tokens.css` (Socle + charte du projet), `design-system/socle/components.css`, `design-system/projet/components.css` et les classes `ui-*` des catalogues `design-system/socle/catalogue.md` et `design-system/projet/catalogue.md`. Aucune valeur de couleur, d'espacement ou de typographie en dur. Socle ne se modifie pas dans le produit : un composant manquant est ajouté dans `design-system/projet/` (catalogue + CSS) après décision, ou remonté dans Socle.

## 2. Un brief par lot
Pour chaque WP validé, écris `cadrage/briefs/WP-xx.md` à partir de `cadrage/briefs/_gabarit.md` : objectif, BN, PR (acteurs), JR et UX (scénarios), NFR, périmètre, critères d'acceptation, dépendances, DEC et Q utiles. L'ordre suit les dépendances et la priorité ; je valide le découpage.

## 3. Enchaînement par lot
`/speckit.specify` (avec le brief) → `/speckit.clarify` (Q ouvertes, HY non confirmées) → revue → `/speckit.plan` → `/speckit.tasks` → `/speckit.analyze` (vérifie que chaque BN du lot est couvert) → implémentation.
Coche l'avancement dans le tableau des lots de `5-livrer.md`.

## 4. Mesure
- Avant la mise en ligne : pour chaque KPI de la phase 1, confirme où et comment il sera mesuré (outil, événement, responsable).
- Après : je colle les chiffres, tu remplis le tableau de suivi, compares à la cible et proposes des actions (nouvelle Q, nouveau BN ou fin du suivi).
- Taille L : planifie une revue à 3 mois.

## Changement après la livraison
D'abord `cadrage/` (DEC), puis la spec, puis on régénère le plan et les tâches. Jamais l'inverse.
