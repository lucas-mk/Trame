# Trame

Kit de projet piloté par un·e UX designer avec Claude Code : du cadrage au code, puis à la mesure, dans un seul repo.

- **5 phases** (au lieu de 8) : Cadrer → Comprendre → Concevoir → Valider → Livrer & mesurer.
- **Profondeur adaptative** : taille S / M / L choisie au démarrage.
- **Traçabilité vérifiée par script** (`/trace`), pas par des tableaux tenus à la main : du besoin à l'écran en passant par les fonctionnalités de chaque étape de parcours.
- **Boucle de test outillée** : maquettes versionnées et cliquables, protocole figé avant les séances, une grille par participant, résultats comptés par script, décision accepté / itérer / abandonner.
- **Design system en deux couches** : Socle, commun à tous les projets, habillé par la charte du projet (un seul fichier de tokens, rempli par `/kit-ui`). Mêmes composants pour les maquettes et la prod.
- **Garde-fous automatiques** (hooks) : documents validés protégés, maquettes limitées au kit.
- **Relecteurs en sous-agents** lancés en parallèle (`/challenge`).
- **Export sponsor** lisible (`/export`) : personne ne relit de diff Markdown.

## Démarrer

```bash
# 1. Créer le repo depuis ce template, puis :
git clone <url> && cd <projet>
python3 scripts/build_tokens.py      # génère design-system/build/tokens.css (Socle + charte du projet)
claude                                # puis tape : /demarrer
```

Prérequis : Python 3.9+, Claude Code. Optionnel : connecteur Figma (synchro des tokens), [Spec Kit](https://github.com/github/spec-kit) pour la phase 5.

## Les 5 phases

| # | Phase | Document | Produit | Validé par |
|---|-------|----------|---------|------------|
| 1 | Cadrer | `cadrage/1-cadrer.md` | Problème, objectifs & KPIs, besoins **BN**, parties prenantes, contraintes | Sponsor |
| 2 | Comprendre | `cadrage/2-comprendre.md` | Profils **PR**, parcours actuels **JR**, exigences non fonctionnelles **NFR**, contraintes SI | Tech lead |
| 3 | Concevoir | `cadrage/3-concevoir.md` | Parcours cibles **JR**, fonctionnalités par étape **FN**, écrans **UX** + maquettes cliquables (`mockups/vN/`), hypothèses **HY**, lots **WP** | Sponsor + tech lead |
| 4 | Valider | `cadrage/4-valider.md` | Vagues de tests (tâches **TA**, grilles `tests/vague-N/`, constats **CO**), risques **RK**, estimation, go/no-go | Sponsor |
| 5 | Livrer & mesurer | `cadrage/5-livrer.md` | Briefs Spec Kit par lot, constitution, suivi des KPIs après mise en ligne | Sponsor |

Transverses : `cadrage/projet.md` (taille, phase en cours, équipe), `cadrage/decisions.md` (**DEC**), `cadrage/questions.md` (**Q**, questions ouvertes).

Chaque phase a son skill dans `.claude/skills/` : Claude le charge quand tu dis « on attaque la phase 2 ».

### Taille du projet

| Section | S | M | L |
|---------|---|---|---|
| Phase 2 : recherche utilisateur | note courte | oui | oui |
| Phase 2 : NFR | catégories clés | toutes | toutes |
| Phase 3 : FN | parcours principaux (alertes seulement) | tous les parcours cibles | tous les parcours cibles |
| Phase 3 : maquettes | écrans clés | tous les écrans | tous + états |
| Phase 4 : tests utilisateurs | optionnel (risque tracé) | 1 vague | 2 vagues |
| Phase 4 : relecteurs | 2 | 4 | tous |
| Phase 5 : mesure | 1 KPI | KPIs de la phase 1 | KPIs + revue à 3 mois |

## Cycle d'une phase

1. **Questions** : Claude pose 3 à 5 questions et attend.
2. **Rédaction** : il met à jour le document, `decisions.md` et `questions.md`.
3. **Challenge** (optionnel) : `/challenge` ou `/challenge archi securite`.
4. **Contrôle** : `/trace` vérifie les liens et la *définition de fini* de la phase.
5. **Validation** : tu passes `statut: validé` dans l'en-tête du document et tu ajoutes une DEC. À partir de là, le document est protégé.

Rouvrir un document validé : dis-le à Claude. Il ajoute une DEC « Réouverture de <fichier> », puis passe le statut à `réouvert`. Le hook refuse toute autre modification d'un document validé.

## Commandes

| Commande | Rôle |
|----------|------|
| `/demarrer` | Lance le projet : nom, taille, équipe, sources dans `references/` |
| `/statut` | Où en est-on : phase, définition de fini, questions bloquantes |
| `/trace` | Contrôle de traçabilité (script `scripts/trace.py`) et lecture du rapport |
| `/challenge [relecteurs]` | Relecture en parallèle par les sous-agents, synthèse triée par gravité |
| `/export` | Synthèse lisible pour le sponsor dans `exports/` |
| `/kit-ui [source]` | Applique la charte du projet sur Socle : description, fichiers de `references/charte/`, URL, lien Figma, ou `neutre` |

## Identifiants

`BN` besoin · `PR` profil · `JR` parcours · `FN` fonctionnalité par étape de parcours · `UX` écran · `HY` hypothèse · `NFR` exigence non fonctionnelle · `WP` lot · `TA` tâche de test · `CO` constat de test · `RK` risque · `DEC` décision · `Q` question · `KPI` indicateur.

Règle unique : **un ID est défini dans la première colonne d'un tableau de son document de phase** (BN et KPI en phase 1, PR, JR actuels et NFR en phase 2, JR cibles, FN, UX, HY et WP en phase 3, TA, CO et RK en phase 4) ; toute autre mention est une référence. Les IDs d'une même ligne sont liés. C'est tout ce dont `trace.py` a besoin.

## Design system : Socle + charte du projet

Le design system a deux couches. **Socle** fixe la forme et le fonctionnement des composants ; il est le même dans tous tes projets. **La charte du projet** leur donne l'apparence de la marque, en remplaçant quelques valeurs de Socle. Les maquettes et la prod utilisent le résultat des deux.

```
design-system/socle/tokens.json  ─┐
                                  ├─ scripts/build_tokens.py ─→ design-system/build/tokens.css ─┐
design-system/projet/tokens.json ─┘   (fusion + contrôles)                                      ├─→ maquettes et prod
design-system/socle/components.css + design-system/projet/components.css ───────────────────────┘
```

### Ce qui est dans Socle, ce qui est dans la charte

| | **Socle** (`design-system/socle/`) | **Charte du projet** (`design-system/projet/`) |
|---|---|---|
| Rôle | La forme et le comportement des composants | L'identité visuelle de la marque |
| Contenu | Composants et leur CSS (boutons, formulaires, cartes, navigation, tableaux, alertes…), catalogue des classes `ui-*` autorisées, vitrine, valeurs de base de tous les tokens, règles d'accessibilité (zone cliquable minimale de 44 px, focus visible, seuils de contraste) | Couleurs, polices, graisses, arrondis, ombres, et espacements si la charte les impose. Plus, si besoin, des composants propres au projet |
| Fichiers | `tokens.json`, `components.css`, `catalogue.md`, `showcase.html` | `tokens.json` (uniquement les valeurs qui changent), `charte.md` (origine de chaque valeur), `components.css` et `catalogue.md` (composants projet, vides par défaut) |
| Qui le modifie | Personne dans un projet : il évolue dans sa source et se met à jour d'un bloc | `/kit-ui` pour l'apparence ; une DEC pour un composant projet |
| Si c'est vide | — | Les maquettes ont l'apparence neutre de Socle |

Concrètement, pour changer la couleur principale du projet, la charte contient seulement :

```json
{ "color": { "primary": { "$value": "#0A7B5C" } } }
```

Le bouton, sa taille, son focus et son état désactivé restent ceux de Socle ; seule sa couleur change, dans toutes les maquettes, existantes et à venir.

### Appliquer la charte : `/kit-ui`

| Tu fournis | Exemple |
|---|---|
| Une description | `/kit-ui tons verts, boutons très arrondis, police sans empattement` |
| Une charte déposée | pages de charte, logo, captures ou feuille de style dans `references/charte/`, puis `/kit-ui` |
| Un site | `/kit-ui reprendre l'apparence de https://…` |
| Un fichier Figma | `/kit-ui <lien Figma>` (connecteur Figma) : Claude lit les variables et les fait correspondre aux noms de Socle |
| Rien | `/kit-ui neutre` : retour à l'apparence de Socle |

Claude écrit uniquement les valeurs qui changent, vérifie les contrastes, note dans `projet/charte.md` d'où vient chaque valeur et où il a dû s'écarter de la charte (une couleur trop claire pour être lisible, par exemple), puis propose une DEC. Ouvre `design-system/socle/showcase.html` pour voir tous les composants avec la charte.

### Les contrôles

`scripts/build_tokens.py` (relancé automatiquement par un hook à chaque modification des tokens) refuse :

- un token de la charte qui n'existe pas dans Socle : la charte change des valeurs, elle n'en invente pas ;
- un token hors des groupes que Socle déclare surchargeables (`$extensions["trame.surchargeable"]`) : la taille minimale des zones cliquables, par exemple, reste celle de Socle ;
- un contraste sous son seuil WCAG (4,5:1 pour le texte, 3:1 pour les composants), calculé une fois la charte appliquée.

Un hook refuse aussi toute modification de `design-system/socle/` par Claude, et le hook des maquettes n'accepte que les classes des deux catalogues.

### Quand un composant manque

1. La maquette en a besoin : Claude crée une Q-xx « composant manquant », sans l'inventer.
2. Tu décides (DEC) :
   - **composant projet** : propre à ce projet, il va dans `design-system/projet/` (catalogue + CSS, uniquement avec les variables de `build/tokens.css`) ;
   - **évolution de Socle** : utile à tous tes projets, il s'ajoute dans la source de Socle, puis Socle est mis à jour dans le projet.
3. Un composant projet qui finit par servir ailleurs est noté « à remonter dans Socle » dans `projet/catalogue.md`.

### Mettre Socle à jour dans un projet

Socle porte un numéro de version (`$extensions["trame.socle"]` dans `socle/tokens.json`, rappelé en tête de `build/tokens.css`). Pour passer à une nouvelle version : remplace le dossier `design-system/socle/` par celui de la nouvelle version (à la main : le hook bloque Claude sur ce dossier), puis lance `python3 scripts/build_tokens.py`. La charte du projet est conservée telle quelle ; si un token qu'elle surcharge a été renommé dans Socle, le build le signale.

Pour utiliser ton propre Socle à la place de celui fourni avec Trame, c'est la même opération : copie ses `tokens.json`, `components.css`, `catalogue.md` et `showcase.html` dans `design-system/socle/`, en gardant les deux blocs `$extensions` (`trame.socle`, `trame.surchargeable`) et la liste des contrastes.

### En production

En phase 5, la constitution Spec Kit impose `build/tokens.css`, les CSS et les classes des deux couches. Maquettes et produit partagent ainsi les mêmes composants, et Socle n'est pas modifié dans le code du produit.

## Maquettes et tests

**Du parcours à l'écran.** En phase 3, chaque étape d'un parcours cible reçoit ses fonctionnalités **FN** : ce que l'utilisateur doit pouvoir faire et les informations dont il a besoin. Les écrans **UX** regroupent ces FN ; `trace.py` vérifie que chaque FN est portée par un écran et que chaque parcours cible a ses FN.

**Maquettes versionnées et cliquables.** Une version = un dossier `mockups/v1/`, `v2/`… avec un `index.html` (sommaire des parcours) et un fichier par écran, créés à partir de `mockups/_gabarit/`. Les actions du parcours sont de vrais liens entre écrans : la maquette se teste par simple double-clic, sans serveur. `python3 scripts/verifier_liens.py` contrôle les liens cassés, les écrans inatteignables depuis le sommaire et les liens morts (aussi lancé par `trace.py`). Une version testée n'est plus modifiée.

**Une vague de test.**

1. Tâches **TA** et seuils d'acceptation dans `4-valider.md`, puis DEC « Gel du protocole » : on ne déplace pas les seuils après coup.
2. Une grille par participant : `tests/_grille.md` copiée dans `tests/vague-N/P1.md`… (aucun nom ni donnée réelle).
3. `python3 scripts/resultats_tests.py --vague N` compte réussites, aides et échecs par tâche et compare au seuil.
4. Constats **CO**, chacun avec une suite (DEC ou Q), puis DEC **accepté / itérer / abandonner**. « Itérer » crée `mockups/vN+1/` et une nouvelle vague.

## Passage à Spec Kit (phase 5)

1. `specify init . --ai claude`
2. `/speckit.constitution` : Claude la rédige à partir des NFR et de `design-system/` (bloc prêt dans `5-livrer.md`).
3. Pour chaque lot : brief `cadrage/briefs/WP-xx.md` → `/speckit.specify` → `/speckit.clarify` (questions ouvertes et HY non confirmées) → `/speckit.plan` → `/speckit.tasks` → implémentation.
4. Si un besoin change : d'abord `cadrage/` (nouvelle DEC), puis la spec, puis on régénère le plan et les tâches.

## Règles

- Claude n'invente rien : ce qui n'est pas sourcé va dans `questions.md`.
- Les relecteurs proposent, le ou la responsable décide.
- Maquettes générées par l'IA = `brouillon` jusqu'au test ou à ta validation.
- Pas de données sensibles dans le repo.
