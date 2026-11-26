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
- **IDs** : un ID est défini dans la 1re colonne d'un tableau, jamais réutilisé. Mets sur la même ligne les IDs liés (ex. un WP liste ses BN, PR, JR, UX, NFR). Préfixes : BN PR JR FN UX HY NFR WP TA CO RK DEC Q KPI.
- **Décisions** : toute décision va dans `cadrage/decisions.md` (date, décideur, source). On ne réécrit jamais une décision, on en ajoute une qui la remplace.
- **Documents validés** (`statut: validé` dans l'en-tête) : ne les modifie pas. Pour rouvrir, propose-le, attends mon accord, ajoute une DEC « Réouverture de <fichier> », puis passe le statut à `réouvert`.
- **Relecteurs** (`.claude/agents/`) : leurs remarques sont des hypothèses. Ne les intègre qu'après mon accord, sinon elles vont en Q-xx.
- **Écrans** : ils découlent des fonctionnalités par étape de parcours (FN). Pas d'écran sans FN.
- **Inventaire** : avant de maquetter, lis `design-system/build/manifest.json` (liste fermée des composants). Choisis dedans, ne travaille pas de mémoire.
- **Explorations** : les écrans clés sont d'abord explorés en 2 ou 3 variantes dans `mockups/explorations/`, comparées côte à côte, choix en DEC. Un élément hors kit n'y est permis qu'entouré de `ui-gap` avec `data-gap`, et il finit en Q-xx puis DEC. Après chaque série de maquettes, lance `python3 scripts/ecarts.py` et complète `ECARTS.md`.
- **Maquettes** : dans `mockups/vN/` (version en cours dans `3-concevoir.md`), uniquement les classes `ui-*` des catalogues `design-system/socle/catalogue.md` et `design-system/projet/catalogue.md`. Un composant manquant devient une Q-xx, jamais une invention. Le parcours est cliquable depuis `index.html` ; une version testée ne se modifie plus, on en crée une nouvelle.
- **Figma** : selon la ligne « Figma » de `cadrage/projet.md` (non / en entrée / en miroir). En entrée, les frames sont transcrites puis évoluent dans Trame ; en miroir, les pages Figma sont des captures de revue (« ne pas modifier ») et leurs commentaires deviennent des Q-xx ou des décisions à trancher. La référence reste toujours `mockups/vN/`.
- **Design system** : Socle (`design-system/socle/`) est commun à tous les projets et ne se modifie jamais ici. L'apparence du projet passe uniquement par `design-system/projet/tokens.json` (commande `/kit-ui`) ; un composant propre au projet va dans `design-system/projet/` après une DEC « composant projet ».
- **Tests** : seuils fixés et protocole figé (DEC) avant les séances ; une grille par participant dans `tests/vague-N/` (P1, P2…, aucune donnée réelle) ; les résultats sont comptés par `python3 scripts/resultats_tests.py`, jamais à la main ; chaque vague se termine par une DEC accepté / itérer / abandonner.
- **Fin de rédaction** : lance `python3 scripts/trace.py`, puis résume dans ma langue ce qui a changé, l'état de la définition de fini et les questions bloquantes. Propose la suite.
- Après la phase 5, si un besoin change : d'abord `cadrage/`, puis la spec, puis plan et tâches.
