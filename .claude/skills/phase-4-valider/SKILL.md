---
name: phase-4-valider
description: Phase 4 du projet (Valider) : tests utilisateurs sur les maquettes, statut des hypothèses HY, risques RK, estimation par lot, go/no-go. À utiliser pour écrire un protocole de test, analyser des notes de session, estimer ou préparer la décision go/no-go.
---

# Phase 4 — Valider

Document : `cadrage/4-valider.md`. Validation : sponsor.

## 1. Tests utilisateurs
Une vague = une version de maquettes (`mockups/vN/`) testée avec un protocole figé. Taille M : 1 vague minimum, L : 2.

1. **Doutes à lever** : HY-xx non testées, Q-xx liées à l'usage.
2. **Protocole** : ajoute la vague au tableau « Vagues » (version testée, participants par PR, environ 5 par profil sinon dis-le, format, consentement). Écris les tâches **TA-xx** : chacune vient d'un JR, cite ses UX et le doute qu'elle lève, a un critère de réussite et un **seuil d'acceptation** proposé (ex. « 4/5 sans aide »). Le scénario ne doit rien suggérer de l'interface. Je fixe les seuils.
3. **Avant les séances** : vérifie que `python3 scripts/verifier_liens.py --version N` est sans erreur, puis propose-moi de **figer le protocole** : DEC « Gel du protocole, vague N » reportée dans la colonne « Protocole figé ». Ensuite, tâches et seuils ne bougent plus sans nouvelle DEC qui dit pourquoi.
4. **Pendant les séances** : une grille par participant, copiée de `tests/_grille.md` vers `tests/vague-N/P1.md`, `P2.md`… Aucun nom ni donnée réelle. Si je te dicte ou colle mes notes, remplis la grille avec des faits observés, sans interpréter.
5. **Après les séances** :
   - lance `python3 scripts/resultats_tests.py --vague N` et colle le tableau dans « Résultats par tâche ». Ne compte jamais toi-même ;
   - écris les constats **CO-xx** : fait observé, gravité (bloquant / majeur / mineur), TA / UX, preuve (quels participants). Chaque constat a une suite : DEC (traité) ou Q (à traiter) ;
   - mets à jour les statuts HY (confirmée / rejetée / non concluante, avec TA et CO en preuve) et UX (`testé`).
6. **Décision après la vague** : propose un verdict argumenté (seuils atteints, constats bloquants) parmi **accepté / itérer / abandonner** ; je décide (DEC, reportée dans la colonne « Décision »).
   - **Itérer** : propose les changements, attends mon accord, ajoute une DEC de réouverture de `3-concevoir.md`, crée `mockups/vN+1/` (voir skill phase 3), puis une nouvelle vague.
   - **Abandonner** : la DEC dit pourquoi ; le go/no-go en tient compte.
- Taille S sans test : écris la raison et crée un RK.

## 2. Risques
RK-xx : description, probabilité, impact, parade, responsable. Une HY rejetée ou non concluante devient un RK ou une DEC.

## 3. Estimation
Par WP, une fourchette (min–max jours) avec ses hypothèses, en incluant UX, specs, dev, recette et déploiement, plus une marge justifiée. Les chiffres viennent de l'équipe : toi, tu structures et tu contrôles la cohérence.

## 4. Go / no-go
Remplis la grille de `4-valider.md` avec preuves, propose un verdict ; je décide (DEC).
Lance `python3 scripts/trace.py --phase 4` : un go exige zéro erreur.
