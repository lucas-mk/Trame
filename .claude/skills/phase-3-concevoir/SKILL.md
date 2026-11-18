---
name: phase-3-concevoir
description: Phase 3 du projet (Concevoir) : parcours cibles JR, écrans UX et maquettes HTML avec le design system, hypothèses HY, découpage en lots WP. À utiliser pour transformer croquis, captures Figma ou prototypes en maquettes, ou concevoir des écrans à partir des parcours.
---

# Phase 3 — Concevoir

Document : `cadrage/3-concevoir.md`. Validation : sponsor + tech lead.

## Ordre de travail
1. **Parcours cibles JR-xx** à partir des parcours actuels et des BN : étapes, gain attendu par rapport à l'actuel, PR, BN.
2. **Liste des écrans UX-xx** déduite des parcours. Propose-la et **attends ma confirmation** avant toute maquette.
3. **Maquettes** (voir ci-dessous).
4. **Hypothèses HY-xx** : chaque usage incertain (« les utilisateurs trouveront le filtre », « ils acceptent de créer un compte ») avec comment le tester.
5. **Lots WP-xx** : un lot = une tranche de valeur livrable seule, estimable en quelques semaines, avec un résultat testable. Sur la ligne : BN, PR, JR, UX, NFR, priorité, dépendances.

## Entrées acceptées (toutes optionnelles), nommées `UX-xx-nom`
- Croquis : `references/ux/croquis/UX-xx-nom.png`
- Capture ou export : `references/ux/captures/UX-xx-nom.png`
- Prototype HTML : `references/ux/prototypes/UX-xx-nom/index.html`
- **Figma** : si le connecteur Figma est disponible, lis le frame (contexte de design, capture). Sinon, demande une capture.
- Aucune entrée : conçois à partir du parcours (type « IA »).

## Produire une maquette
1. Transcris l'entrée : objectif de l'écran, zones, éléments, actions, navigation, états (vide, chargement, erreur, succès). Pose des questions sur tout ce qui est illisible ou ambigu, ne devine jamais.
2. Associe chaque élément à un composant de `design-system/catalogue.md`. Un composant manquant → Q-xx.
3. Pars de `mockups/_gabarit.html` et écris `mockups/UX-xx-nom.html`, avec uniquement des classes `ui-*` du catalogue (le hook vérifie). Contenu métier inconnu → « À confirmer ».
4. Note la source, les composants et les écarts dans le tableau des écrans de `3-concevoir.md`. Statut : `brouillon`.
5. Taille L : ajoute les états d'erreur et vides dans la même page (sections séparées).

## Synchroniser le design system depuis Figma
Sur demande, lis les variables Figma (couleurs, typo, espacements, rayons) et mets à jour `design-system/tokens.json` au format DTCG (`$value`, `$type`). Lance ensuite `python3 scripts/build_tokens.py`. Les écarts de nommage deviennent des Q-xx.

## Définition de fini
En bas de `3-concevoir.md`. Lance `python3 scripts/trace.py --phase 3`.
