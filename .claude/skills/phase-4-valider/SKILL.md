---
name: phase-4-valider
description: Phase 4 du projet (Valider) : tests utilisateurs sur les maquettes, statut des hypothèses HY, risques RK, estimation par lot, go/no-go. À utiliser pour écrire un protocole de test, analyser des notes de session, estimer ou préparer la décision go/no-go.
---

# Phase 4 — Valider

Document : `cadrage/4-valider.md`. Validation : sponsor.

## 1. Tests utilisateurs
- **Doutes à lever** : HY-xx non testées, Q-xx liées à l'usage. Chaque doute a un ID dans le tableau.
- **Protocole** : participants par PR (environ 5 par profil, sinon dis-le), format, consentement. Chaque tâche vient d'un JR, référence ses UX et le doute qu'elle lève. Le scénario ne doit rien suggérer de l'interface.
- **Après les sessions** (à partir de mes notes) : constats avec gravité (bloquant / majeur / mineur). Chaque constat devient une DEC (résolu) ou une Q (à traiter). Mets à jour les statuts HY (confirmée / rejetée / non concluante) et UX (`testé`).
- **Retour en phase 3** : propose les changements, attends mon accord, puis ajoute une DEC de réouverture. Les maquettes modifiées repassent en `brouillon`.
- Taille S sans test : écris la raison et crée un RK.

## 2. Risques
RK-xx : description, probabilité, impact, parade, responsable. Une HY rejetée ou non concluante devient un RK ou une DEC.

## 3. Estimation
Par WP, une fourchette (min–max jours) avec ses hypothèses, en incluant UX, specs, dev, recette et déploiement, plus une marge justifiée. Les chiffres viennent de l'équipe : toi, tu structures et tu contrôles la cohérence.

## 4. Go / no-go
Remplis la grille de `4-valider.md` avec preuves, propose un verdict ; je décide (DEC).
Lance `python3 scripts/trace.py --phase 4` : un go exige zéro erreur.
