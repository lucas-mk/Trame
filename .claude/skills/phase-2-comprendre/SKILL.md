---
name: phase-2-comprendre
description: Phase 2 du projet (Comprendre) : profils utilisateurs PR, parcours actuels JR, exigences non fonctionnelles NFR, existant SI et données. À utiliser pour la recherche utilisateur, l'analyse de l'existant ou quand on colle des notes d'entretien.
---

# Phase 2 — Comprendre

Document : `cadrage/2-comprendre.md`. Validation : tech lead (NFR, SI) + responsable UX (profils, parcours).
Profondeur selon la taille dans `cadrage/projet.md` (S : note courte pour la recherche, NFR clés seulement).

## Questions à poser
- Quelle recherche existe déjà (études, analytics, support, entretiens) ? Sinon, peut-on interroger 5 personnes par profil ?
- Quels profils utilisent le service, à quelle fréquence, dans quel contexte (mobilité, interruptions, équipement) ?
- Quel est l'outillage actuel, ses intégrations et ses données (sources, qualité, données personnelles) ?
- Passe en revue chaque catégorie de NFR : accessibilité (niveau RGAA/WCAG), sécurité et authentification, RGPD, performance, appareils et navigateurs, langues, hébergement et exploitation.

## Rédaction
1. **PR-xx** : profil, objectifs, contexte, frustrations, BN liés. Uniquement à partir de sources : un profil supposé est marqué « proto-persona » et génère une Q-xx.
2. **JR-xx (actuel)** : étapes, irritants, moments clés, PR lié, source.
3. **NFR-xx** : catégorie, exigence vérifiable (« WCAG 2.2 AA », pas « accessible »), source, BN lié. Une catégorie inconnue → Q-xx.
4. **Existant** : outils, intégrations, données, contraintes techniques.

## Notes d'entretien collées
Extrais les verbatims marquants (courts), les irritants et les besoins, reliés à un PR. Ne généralise pas à partir d'un seul entretien : signale le niveau de preuve.

## Définition de fini
En bas de `2-comprendre.md`. Lance `python3 scripts/trace.py --phase 2`.
