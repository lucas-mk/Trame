# Historique des versions de Trame

Une section par version, la plus récente en haut. Pour chaque version : ce qui change, et ce qu'un projet en cours doit faire pour en profiter (`python3 scripts/mettre_a_jour_trame.py`, puis les éventuelles sections à reporter dans les documents de phase).

Socle a son propre historique, dans le dépôt [lucas-mk/Socle](https://github.com/lucas-mk/Socle).

## 1.1.0 — 2026-11-25

- Embarque **Socle 1.1.0** : boutons radio et groupes de choix (`ui-radio`, `ui-fieldset`, `ui-legend`), interrupteur (`ui-switch`), fil d'Ariane (`ui-breadcrumb`), indicateur d'étapes (`ui-steps`, `ui-step`, `ui-step--done`). Détail dans l'historique de Socle.

Dans un projet en cours, deux mises à jour indépendantes, à faire quand ça t'arrange :
- les outils de Trame : `python3 scripts/mettre_a_jour_trame.py --version v1.1.0 --appliquer` ;
- Socle : procédure de la section 9 du README, avec `v1.1.0`.

## 1.0.1 — 2026-11-25

- Les relecteurs de `/challenge` tournent toujours sur Sonnet (champ `model` de `.claude/agents/`), quel que soit le modèle de la session.
- README : conseils sur le modèle à utiliser selon le moment du projet (questions fréquentes).

Dans un projet en cours : `python3 scripts/mettre_a_jour_trame.py --version v1.0.1 --appliquer`. Rien à reporter dans les documents de phase.

## 1.0.0 — 2026-11-25

Première version numérotée.

- Méthode en 5 phases (Cadrer, Comprendre, Concevoir, Valider, Livrer et mesurer), taille S / M / L.
- Identifiants et contrôle de traçabilité (`scripts/trace.py`), dont les fonctionnalités par étape de parcours (FN).
- Maquettes : explorations en variantes, versions cliquables `mockups/vN/`, notes d'écarts, inventaire des composants.
- Tests : vagues avec protocole figé, grilles par participant, résultats calculés par script, décision accepté / itérer / abandonner.
- Design system en deux couches : Socle 1.0.0 + charte du projet (`/kit-ui`).
- Garde-fous : documents validés, Socle, maquettes, charte.
- Versions du kit, mise à jour des outils d'un projet (`scripts/mettre_a_jour_trame.py`) et retour d'expérience en fin de projet (`/retour-experience`).
