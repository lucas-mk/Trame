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

## 5. Retour d'expérience
En fin de projet, ou quand je le demande (`/retour-experience`) :
1. Lance `python3 scripts/remontees.py` : éléments faits à la main, composants projet, décisions « évolution de Socle », réouvertures, vagues « itérer », questions restées ouvertes.
2. Pour chaque candidat vers Socle, demande-moi s'il est déjà apparu dans un autre projet. Règle : un seul projet → il reste composant projet ; deux projets ou plus → il entre dans Socle.
3. Pour la méthode, pose-moi 3 questions : ce qui m'a ralenti, ce qui a manqué, ce qui a le mieux servi. Rattache chaque réponse à une phase, une règle, un gabarit ou un script.
4. Remplis la section « Retour d'expérience » de `5-livrer.md` ; je décide de chaque ligne.
5. Pour chaque décision de remontée, rédige la demande prête à coller : pour Socle, la description du composant (rôle, règles, variantes, exemple) à traiter dans le dépôt Socle ; pour Trame UX, le changement proposé à faire dans le dépôt du kit. Tu ne modifies ni Socle ni le kit depuis le projet.

## Changement après la livraison
D'abord `cadrage/` (DEC), puis la spec, puis on régénère le plan et les tâches. Jamais l'inverse.
