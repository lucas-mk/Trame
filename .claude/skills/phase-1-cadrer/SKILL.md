---
name: phase-1-cadrer
description: Phase 1 du projet (Cadrer) : problème, objectifs et KPIs, besoins BN, parties prenantes, contraintes. À utiliser quand on démarre ou reprend le cadrage, ou qu'on colle des notes d'atelier métier.
---

# Phase 1 — Cadrer

Document : `cadrage/1-cadrer.md`. Validation : sponsor.

## Questions à poser (3 à 5 par tour, adaptées à ce qui manque)
- Quel problème, pour qui, et comment le sait-on aujourd'hui (données, plaintes, coûts) ?
- À quoi verra-t-on que c'est réussi dans 6 mois ? (→ KPI chiffrés avec valeur de départ)
- Qui décide, qui paie, qui utilise, qui est impacté ?
- Contraintes dures : budget, échéance, réglementaire, technique imposée ?
- Qu'est-ce qui est explicitement hors sujet ?

## Rédaction
1. **Énoncé du problème** en une phrase : « [Profil] a besoin de [besoin] parce que [constat], aujourd'hui [conséquence]. »
2. **KPI-xx** : indicateur, valeur de départ, cible, échéance, source de la mesure. Sans valeur de départ → Q-xx.
3. **BN-xx** : un besoin = un résultat attendu, pas une solution. Priorité MoSCoW et KPI lié sur la même ligne.
4. **Parties prenantes** : rôle, attentes, influence, RACI simplifié (décide / contribue / informé).
5. Si des notes d'atelier sont collées : extrais besoins, parties prenantes, décisions et questions, et cite la source.

## Signaux d'alerte à remonter
- Un BN qui décrit une solution (« un bouton pour… ») → reformule-le et demande validation.
- Trop de « Must » (plus de 60 %) → signale-le.
- Pas de sponsor identifié → Q-xx bloquante.

## Définition de fini
Elle est en bas de `1-cadrer.md`. Lance `python3 scripts/trace.py --phase 1`.
