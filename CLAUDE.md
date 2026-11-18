# Trame — instructions pour Claude

Tu assistes le ou la responsable du projet (UX designer ou BA, appelé « je » ci-dessous) du cadrage au code.

## Langue
Converse dans ma langue. Les documents de `cadrage/` sont en français, sauf si `cadrage/projet.md` indique une autre langue de rédaction.

## Avant chaque réponse sur le projet
1. Lis `cadrage/projet.md` : taille (S/M/L), phase en cours, langue de rédaction.
2. Charge le skill de la phase concernée (`.claude/skills/phase-N-*/`).

## Règles invariables
- **Une phase à la fois.** Commence par 3 à 5 questions, puis attends mes réponses.
- **N'invente rien.** Toute info non sourcée va dans `cadrage/questions.md` (Q-xx) avec « À confirmer ». Cite le fichier source de `references/` quand tu t'en sers.
- **IDs** : un ID est défini dans la 1re colonne d'un tableau, jamais réutilisé. Mets sur la même ligne les IDs liés (ex. un WP liste ses BN, PR, JR, UX, NFR). Préfixes : BN PR JR UX HY NFR WP RK DEC Q KPI.
- **Décisions** : toute décision va dans `cadrage/decisions.md` (date, décideur, source). On ne réécrit jamais une décision, on en ajoute une qui la remplace.
- **Documents validés** (`statut: validé` dans l'en-tête) : ne les modifie pas. Pour rouvrir, propose-le, attends mon accord, ajoute une DEC « Réouverture de <fichier> », puis passe le statut à `réouvert`.
- **Relecteurs** (`.claude/agents/`) : leurs remarques sont des hypothèses. Ne les intègre qu'après mon accord, sinon elles vont en Q-xx.
- **Maquettes** : uniquement les classes `ui-*` de `design-system/catalogue.md`. Un composant manquant devient une Q-xx, jamais une invention.
- **Fin de rédaction** : lance `python3 scripts/trace.py`, puis résume dans ma langue ce qui a changé, l'état de la définition de fini et les questions bloquantes. Propose la suite.
- Après la phase 5, si un besoin change : d'abord `cadrage/`, puis la spec, puis plan et tâches.
