---
description: Contrôle de traçabilité entre besoins, profils, parcours, écrans, lots, hypothèses et risques
argument-hint: "[--phase N]"
allowed-tools: Read, Bash(python3 scripts/trace.py:*)
---

Lance `python3 scripts/trace.py $ARGUMENTS` et lis le rapport.

Ne modifie aucun fichier. Résume dans ma langue :
- les **erreurs** (à corriger avant de valider la phase), regroupées par cause probable ;
- les **avertissements** utiles, sans tout recopier ;
- pour chaque erreur, la correction que tu proposes (ajouter un lien, créer une Q, retirer un ID orphelin).

Demande-moi lesquelles appliquer.
