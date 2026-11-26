# Trame

**Trame est un kit pour mener un projet UX du cadrage jusqu'au développement, avec un assistant IA à tes côtés.** Tu gardes la main sur toutes les décisions ; l'assistant pose les questions, rédige les documents, produit les maquettes et vérifie que rien ne se perd en route.

Ce README s'adresse aussi à quelqu'un qui n'a encore jamais travaillé avec une IA. Si c'est ton cas, lis-le dans l'ordre : chaque section s'appuie sur la précédente.

---

## Sommaire

1. [À quoi ça sert](#1-à-quoi-ça-sert)
2. [Les notions à connaître (5 minutes)](#2-les-notions-à-connaître-5-minutes)
3. [Installer et démarrer](#3-installer-et-démarrer)
4. [Comment se passe le travail au quotidien](#4-comment-se-passe-le-travail-au-quotidien)
5. [Les 5 phases du projet](#5-les-5-phases-du-projet)
6. [Les identifiants : le fil qui relie tout](#6-les-identifiants--le-fil-qui-relie-tout)
7. [Les maquettes : explorer, puis converger](#7-les-maquettes--explorer-puis-converger)
8. [Les tests utilisateurs](#8-les-tests-utilisateurs)
9. [Le design system : Socle + charte du projet](#9-le-design-system--socle--charte-du-projet)
10. [Le passage au développement](#10-le-passage-au-développement)
11. [Les garde-fous : ce que l'IA ne peut pas faire](#11-les-garde-fous--ce-que-lia-ne-peut-pas-faire)
12. [Comment le système évolue au fil des projets](#12-comment-le-système-évolue-au-fil-des-projets)
13. [Référence : commandes, scripts, dossiers](#13-référence--commandes-scripts-dossiers)
14. [Questions fréquentes](#14-questions-fréquentes)

---

## 1. À quoi ça sert

Un projet UX produit beaucoup de choses qui doivent rester cohérentes : un besoin, des personas, des parcours, des écrans, des tests, puis des lots à développer. Dans la pratique, ces éléments vivent dans des fichiers différents et finissent par se contredire : un écran dont plus personne ne sait à quel besoin il répond, un test dont on a ajusté le critère après coup, une maquette qui utilise un bouton que les développeurs n'ont pas.

Trame règle ça de trois façons :

- **Une méthode en 5 phases**, avec pour chacune un document à remplir et une liste de ce qui doit être fait avant de passer à la suite.
- **Un assistant IA (Claude) qui travaille dans ces documents avec toi** : il pose les questions, rédige, maquette, et propose. Tu valides.
- **Des vérifications automatiques** : des petits programmes contrôlent que chaque écran se rattache à un besoin, que les maquettes n'utilisent que des composants existants, que les résultats de tests sont comptés sans erreur. Ce n'est pas l'IA qui se contrôle elle-même : ce sont des règles fixes.

Ce que Trame produit à la fin : un cadrage complet et traçable, des maquettes cliquables testées avec des utilisateurs, et des fiches prêtes pour le développement.

---

## 2. Les notions à connaître (5 minutes)

| Notion | En clair |
|--------|----------|
| **Claude Code** | L'assistant IA d'Anthropic qui travaille directement dans un dossier de ton ordinateur. Contrairement à un chat, il peut lire et écrire des fichiers et lancer des vérifications. Tu lui parles en français, en phrases normales. |
| **Le dossier du projet** | Une copie de Trame, un par projet. Tout y est : documents, maquettes, tests. |
| **Un fichier `.md` (Markdown)** | Un fichier texte simple avec un peu de mise en forme (titres, tableaux). Il s'ouvre dans n'importe quel éditeur ; GitHub et la plupart des éditeurs l'affichent joliment. Tous les documents de cadrage sont en Markdown. |
| **Une commande** | Un raccourci qui commence par `/`, à taper dans Claude Code : `/demarrer`, `/statut`… Elle déclenche une tâche préparée à l'avance. |
| **Un skill** | Le mode d'emploi d'une phase, que Claude lit tout seul quand tu dis « on attaque la phase 2 ». Tu n'as rien à faire. |
| **Un hook (garde-fou)** | Une vérification automatique qui se déclenche chaque fois que Claude modifie un fichier. Si la règle n'est pas respectée, la modification est refusée et Claude doit corriger. |
| **Un script** | Un petit programme de vérification ou de calcul (dans `scripts/`). Claude les lance pour toi ; tu peux aussi les lancer toi-même. |
| **Un relecteur** | Un « avis d'expert » simulé (architecte, sécurité, accessibilité, sponsor…) que Claude peut consulter pour challenger ton travail. Ses remarques sont des suggestions, jamais des décisions. |
| **Une maquette HTML** | Un écran de maquette sous forme de page web. Elle s'ouvre par un double-clic dans ton navigateur, sans rien installer, et on peut cliquer d'écran en écran. |

**À retenir :** l'IA propose, tu décides. Toute décision est écrite dans un journal (`cadrage/decisions.md`) avec la date et qui l'a prise.

---

## 3. Installer et démarrer

### Ce qu'il te faut

- **Claude Code**, installé et connecté à ton compte (voir la documentation officielle : https://docs.claude.com).
- **Python 3.9 ou plus récent**, pour les scripts de vérification (déjà présent sur la plupart des Mac et Linux).
- **Git et un compte GitHub** : recommandés pour garder l'historique et partager, mais pas obligatoires pour essayer.
- En option : le connecteur **Figma** (si tu veux partir de fichiers Figma) et **Spec Kit** (pour la phase de développement).

### Démarrer un projet

1. **Copie Trame** pour ton projet : sur GitHub, « Use this template », ou simplement copie le dossier.
2. **Ouvre un terminal dans ce dossier** et lance la préparation du design system :
   ```bash
   python3 scripts/build_tokens.py     # prépare les couleurs, polices, etc.
   python3 scripts/build_manifest.py   # prépare l'inventaire des composants
   ```
3. **Lance Claude Code** dans le dossier (`claude`), puis tape :
   ```
   /demarrer
   ```
4. Claude te pose quelques questions (nom du projet, enjeu, équipe, sources) et te propose une **taille de projet** (S, M ou L) qui règle le niveau de détail. Tu arbitres.

Dépose dès que possible tes sources dans `references/` : comptes rendus d'atelier, études, captures de l'existant, croquis. Claude s'en sert et les cite ; il n'invente rien qui n'y soit pas.

---

## 4. Comment se passe le travail au quotidien

Chaque phase suit le même cycle :

1. **Questions.** Claude pose 3 à 5 questions et attend tes réponses. Il ne rédige pas avant.
2. **Rédaction.** Il remplit le document de la phase. Ce qu'il ne sait pas va dans `cadrage/questions.md` avec la mention « À confirmer », au lieu d'être deviné.
3. **Challenge (optionnel).** Tape `/challenge` : les relecteurs passent le document en revue et Claude te fait une synthèse triée par gravité. Tu choisis ce que tu retiens.
4. **Contrôle.** Tape `/trace` : un script vérifie que tout est relié et te dit ce qui manque pour finir la phase (la « définition de fini », en bas de chaque document).
5. **Validation.** Quand c'est bon, tu passes le document en `statut: validé` et une décision est ajoutée au journal. À partir de là, le document est protégé : Claude ne peut plus le modifier sans ton accord explicite.

À tout moment, `/statut` te dit où tu en es : phase en cours, ce qui manque, les questions qui bloquent.

**Ce que tu fais, ce que fait Claude**

| Toi | Claude |
|-----|--------|
| Réponds aux questions, apportes les sources | Pose les questions, lit les sources |
| Choisis entre les options proposées | Propose 2 ou 3 options argumentées |
| Mènes les entretiens et les tests utilisateurs | Prépare les protocoles et les grilles, met tes notes au propre |
| Valides chaque document et chaque décision | Rédige, maquette, lance les vérifications |
| Arbitres les remarques des relecteurs | Les synthétise, sans les appliquer d'office |

---

## 5. Les 5 phases du projet

| # | Phase | Question à laquelle elle répond | Document | Validé par |
|---|-------|---------------------------------|----------|------------|
| 1 | **Cadrer** | Quel problème résout-on, pour quels objectifs mesurables ? | `cadrage/1-cadrer.md` | Sponsor |
| 2 | **Comprendre** | Qui sont les utilisateurs, comment font-ils aujourd'hui, quelles contraintes ? | `cadrage/2-comprendre.md` | Tech lead |
| 3 | **Concevoir** | Quels parcours, quelles fonctionnalités à chaque étape, quels écrans ? | `cadrage/3-concevoir.md` | Sponsor + tech lead |
| 4 | **Valider** | Les utilisateurs y arrivent-ils ? Quels risques, quel coût ? On y va ? | `cadrage/4-valider.md` | Sponsor |
| 5 | **Livrer et mesurer** | Comment le transmettre aux développeurs, et vérifier que les objectifs sont atteints ? | `cadrage/5-livrer.md` | Sponsor |

Trois documents servent tout au long du projet : `cadrage/projet.md` (taille, phase en cours, équipe), `cadrage/decisions.md` (le journal des décisions) et `cadrage/questions.md` (les questions ouvertes).

### La phase 3 en détail

C'est le cœur du travail de conception, dans cet ordre :

1. **Parcours cibles** : comment l'utilisateur atteindra son objectif dans la future solution.
2. **Fonctionnalités par étape** : pour chaque étape d'un parcours, ce que l'utilisateur doit pouvoir faire et les informations dont il a besoin à ce moment-là, avec les états à prévoir (vide, chargement, erreur, succès).
3. **Écrans** : ils découlent des fonctionnalités. Un écran sans fonctionnalité n'a pas de raison d'exister.
4. **Explorations** : 2 ou 3 variantes des écrans clés, comparées côte à côte (voir section 7).
5. **Maquettes cliquables** de la version retenue, prêtes à être testées.
6. **Hypothèses** à vérifier en test, et **lots** de développement.

### La taille du projet

Choisie au démarrage, elle règle le niveau de détail demandé :

| | S (quelques semaines) | M | L (plusieurs mois, enjeux forts) |
|---|---|---|---|
| Recherche utilisateur | note courte | oui | oui |
| Exigences non fonctionnelles | catégories clés | toutes | toutes |
| Fonctionnalités par étape | parcours principaux | tous les parcours cibles | tous les parcours cibles |
| Explorations en variantes | si tu le demandes | écrans clés | écrans clés |
| Maquettes | écrans clés | tous les écrans | tous, avec leurs états |
| Tests utilisateurs | optionnels (risque noté) | 1 vague | 2 vagues |
| Relecteurs | 2 | 4 | tous |
| Mesure après mise en ligne | 1 indicateur | ceux de la phase 1 | plus une revue à 3 mois |

---

## 6. Les identifiants : le fil qui relie tout

Chaque élément important reçoit un identifiant court, par exemple `BN-03` pour le troisième besoin. Quand un écran répond à ce besoin, on écrit `BN-03` sur sa ligne. C'est tout : ce simple rappel permet à un script de vérifier qu'aucun écran n'est orphelin et qu'aucun besoin n'est oublié.

| Préfixe | Élément | Phase | Préfixe | Élément | Phase |
|---------|---------|-------|---------|---------|-------|
| `BN` | Besoin | 1 | `HY` | Hypothèse à tester | 3 |
| `KPI` | Indicateur de succès | 1 | `WP` | Lot de développement | 3 |
| `PR` | Profil utilisateur | 2 | `TA` | Tâche de test | 4 |
| `JR` | Parcours (actuel ou cible) | 2 et 3 | `CO` | Constat de test | 4 |
| `NFR` | Exigence non fonctionnelle | 2 | `RK` | Risque | 4 |
| `FN` | Fonctionnalité par étape de parcours | 3 | `DEC` | Décision | tout le projet |
| `UX` | Écran | 3 | `Q` | Question ouverte | tout le projet |

**Exemple de chaîne complète :** le besoin `BN-03` « réserver un créneau sans appeler » → le parcours `JR-02` → la fonctionnalité `FN-05` « voir les créneaux libres » → l'écran `UX-04` → la tâche de test `TA-02` → le constat `CO-01` « 2 participants sur 5 ne trouvent pas le filtre » → la décision `DEC-09` « déplacer le filtre ».

**La seule règle :** un identifiant est créé dans la première colonne d'un tableau de son document ; partout ailleurs, on ne fait que le citer. Tu n'as pas à t'en occuper : Claude l'applique, et `/trace` le vérifie.

---

## 7. Les maquettes : explorer, puis converger

### Pourquoi explorer d'abord

Comparer plusieurs idées côte à côte donne de meilleurs écrans que d'en peaufiner une seule. Pour les écrans clés, Claude te propose donc 2 ou 3 idées **vraiment différentes** (pas des retouches) avant de dessiner la version à tester.

1. Claude décrit chaque idée en une phrase ; tu en retiens 2 ou 3.
2. Il les maquette dans `mockups/explorations/` et les affiche côte à côte sur une page de comparaison : ouvre `mockups/explorations/index.html` dans ton navigateur.
3. Pendant l'exploration, il a le droit d'essayer un élément qui n'existe pas encore dans le kit, à condition de le **signaler** : il apparaît entouré de pointillés avec l'étiquette « Hors kit », et il est listé dans une note d'écarts.
4. Tu choisis la variante (ou un mélange), et le choix est noté dans le journal des décisions.

### La version à tester

La variante retenue devient une **version de maquettes** (`mockups/v1/`), avec un sommaire (`index.html`) et un fichier par écran. Elle est **cliquable** : les boutons mènent vraiment à l'écran suivant, on peut donc dérouler un parcours entier, en double-cliquant simplement sur le sommaire.

Ici, plus d'élément « hors kit » : chacun a dû passer par une décision (voir section 9, « Quand un composant manque »). Un script vérifie qu'il n'y a ni lien cassé, ni écran inaccessible, ni bouton qui ne mène nulle part.

Une version testée n'est plus modifiée : si le test montre qu'il faut changer quelque chose, on crée `mockups/v2/`. Tu sais ainsi toujours sur quelle version porte chaque résultat.

### La note d'écarts

Après chaque série de maquettes, un script écrit `ECARTS.md` dans le dossier : pour chaque écran, les composants du kit utilisés et les éléments faits à la main. Claude complète avec ce qu'il a dû interpréter et les composants qui mériteraient d'exister. Tu y vois d'un coup d'œil ce que l'IA a dû improviser, au lieu de le découvrir plus tard.

### Tes entrées

Claude peut partir de ce que tu as : un croquis photographié (`references/ux/croquis/`), une capture (`references/ux/captures/`), un prototype existant, un lien Figma (avec le connecteur), ou simplement les parcours et fonctionnalités.

### Et Figma ?

Dans Trame, le code fait foi : on teste la version HTML, construite avec les composants de Socle. Figma garde sa place, mais comme espace pour réfléchir et pour échanger, pas comme référence. Au démarrage, tu choisis pour le projet (ligne « Figma » de `cadrage/projet.md`) :

| Mode | Quand le choisir | Ce qui se passe |
|------|------------------|-----------------|
| **Non** | Tu travailles seul ou avec une équipe à l'aise avec les maquettes HTML | Tout se fait dans Trame |
| **En entrée** | Tu préfères esquisser à la main sur un canevas | Tu dessines tes idées dans Figma ; Claude lit tes frames et les transcrit avec les composants de Socle. Ensuite, l'écran évolue dans Trame. Les explorations peuvent rester entièrement dans Figma : tu compares tes variantes sur le canevas, tu donnes tes liens et ton choix, et seule la variante retenue est transcrite |
| **En miroir** | Ton client ou ton équipe vit dans Figma | Claude envoie les variantes et les versions de maquettes dans Figma, sur des pages de revue (« ne pas modifier »). Avec `/revue-figma commentaires`, il relève les commentaires et les transforme en questions ou en décisions à trancher |

Les deux derniers se cumulent. Une règle dans tous les cas : un même écran n'est jamais modifié à deux endroits. Le mode « en miroir » demande le connecteur Figma ; le mode « en entrée » fonctionne aussi avec des exports PNG.

---

## 8. Les tests utilisateurs

Une **vague de test** se déroule toujours de la même façon :

1. **Le protocole.** Claude rédige les tâches à faire réaliser (`TA-01`…), chacune reliée à un parcours et aux écrans, avec un **seuil de réussite fixé à l'avance** (par exemple « 4 participants sur 5 réussissent sans aide »). C'est toi qui fixes les seuils.
2. **Le gel.** Avant la première séance, le protocole est figé par une décision. On ne déplace pas les critères après avoir vu les résultats.
3. **Les séances.** Une grille d'observation par participant, copiée depuis `tests/_grille.md` vers `tests/vague-1/P1.md`, `P2.md`… Les participants sont désignés par P1, P2 : jamais de nom ni de donnée réelle. Tu peux dicter ou coller tes notes, Claude remplit la grille avec les faits observés.
4. **Les résultats.** Un script compte les réussites, les aides et les échecs pour chaque tâche et les compare au seuil. Personne ne compte à la main, l'IA non plus.
5. **Les constats.** Chaque constat (`CO-01`…) cite ses preuves (quels participants) et reçoit une suite : une décision ou une question.
6. **La décision.** La vague se termine par une décision : **accepté**, **itérer** (on crée une nouvelle version de maquettes et une nouvelle vague) ou **abandonner**.

---

## 9. Le design system : Socle + charte du projet

### L'idée

Les maquettes et le produit final utilisent les mêmes composants (boutons, champs, cartes…). Ces composants sont organisés en deux couches :

- **Socle** fixe la forme et le fonctionnement des composants. C'est le même dans tous tes projets.
- **La charte du projet** leur donne l'apparence de la marque, en remplaçant quelques valeurs de Socle.

Une image : Socle, c'est le mobilier ; la charte, c'est la peinture et le tissu. On change l'ambiance sans refaire les meubles.

### Ce qui va où

| | **Socle** (`design-system/socle/`) | **Charte du projet** (`design-system/projet/`) |
|---|---|---|
| Rôle | La forme et le comportement des composants | L'identité visuelle de la marque |
| Contenu | Les composants et leur code (boutons, formulaires, cartes, navigation, tableaux, alertes…), la liste des composants autorisés, une vitrine, les valeurs de base, les règles d'accessibilité (zones cliquables d'au moins 44 px, focus visible, contrastes minimum) | Couleurs, polices, graisses, arrondis, ombres, et espacements si la charte les impose. Plus, si besoin, des composants propres au projet |
| Qui le modifie | Personne dans un projet : il évolue à part et se met à jour d'un bloc | Claude, avec la commande `/kit-ui` ; un composant projet après une décision |
| Si c'est vide | — | Les maquettes ont l'apparence neutre de Socle |

Concrètement, pour changer la couleur principale du projet, la charte contient seulement :

```json
{ "color": { "primary": { "$value": "#0A7B5C" } } }
```

Le bouton garde sa taille, son focus et son état désactivé ; seule sa couleur change, dans toutes les maquettes, existantes et à venir.

Ces valeurs nommées (`color.primary`, `radius.md`…) s'appellent des **tokens**. Elles sont écrites dans un format standard (DTCG), lisible aussi par les outils de design comme Figma.

### Appliquer une charte : `/kit-ui`

| Tu fournis | Ce que tu tapes |
|---|---|
| Une description | `/kit-ui tons verts, boutons très arrondis, police sans empattement` |
| Une charte | dépose les pages de charte, le logo ou des captures dans `references/charte/`, puis `/kit-ui` |
| Un site existant | `/kit-ui reprendre l'apparence de https://…` |
| Un fichier Figma | `/kit-ui <lien Figma>` (avec le connecteur Figma) |
| Rien de particulier | `/kit-ui neutre` : retour à l'apparence de Socle |

Claude n'écrit que les valeurs qui changent, vérifie les contrastes et note dans `projet/charte.md` d'où vient chaque valeur. Si une couleur de la charte est trop claire pour être lisible, il propose la plus proche qui passe et l'explique. Pour voir le résultat, ouvre `design-system/socle/showcase.html` : tous les composants, avec ta charte.

Pour un premier test centré sur le parcours, l'apparence neutre suffit souvent : les participants se concentrent sur ce qu'ils doivent faire.

### L'inventaire des composants

Un script génère `design-system/build/manifest.json` : la liste exacte des composants disponibles, avec leur rôle, leurs règles et leurs variantes (`ui-btn--primary`, `ui-btn--danger`…). Claude la consulte avant chaque séance de maquettage, plutôt que de travailler de mémoire : il choisit dans une liste fermée au lieu d'inventer. Le même script vérifie que la liste des composants et leur code disent bien la même chose.

### Quand un composant manque

1. La maquette en a besoin : en exploration, Claude peut l'esquisser en le signalant « Hors kit » ; sinon il crée une question.
2. Tu décides :
   - **composant projet** : propre à ce projet, il est ajouté dans `design-system/projet/` ;
   - **évolution de Socle** : utile à tous tes projets, il est ajouté dans le dépôt Socle, une nouvelle version est publiée, puis Socle est mis à jour dans le projet.

### D'où vient Socle, et comment le mettre à jour

Socle a son propre dépôt : **[lucas-mk/Socle](https://github.com/lucas-mk/Socle)**. C'est sa source officielle : c'est là, et seulement là, qu'il évolue (nouveau composant, correction), avec un numéro de version et un historique des changements. Le dossier `design-system/socle/` d'un projet n'est qu'une copie d'une version donnée ; Claude n'a pas le droit d'y toucher.

Pour passer un projet à une nouvelle version de Socle (version notée en tête de `design-system/build/tokens.css`), dans le dossier du projet :

```bash
git clone --depth 1 --branch v1.1.0 https://github.com/lucas-mk/Socle /tmp/socle   # la version voulue
rm -rf design-system/socle
cp -r /tmp/socle/socle design-system/socle
python3 scripts/build_tokens.py
python3 scripts/build_manifest.py
```

La charte du projet est conservée. Si une valeur qu'elle modifie n'existe plus dans Socle, ou si un contraste devient insuffisant, les scripts le signalent. Le README du dépôt Socle explique ce que signifie chaque type de version (correctif, ajout, changement cassant).

### Les contrôles automatiques

- La charte ne peut que modifier des valeurs existantes de Socle, et seulement dans les groupes autorisés (couleurs, polices, arrondis…). La taille minimale des zones cliquables, par exemple, ne se change pas.
- Chaque contraste texte/fond est vérifié une fois la charte appliquée (4,5:1 pour le texte, 3:1 pour les éléments d'interface, selon les règles d'accessibilité WCAG).
- Une maquette ne peut utiliser que les composants de l'inventaire, sans couleur écrite en dur.

---

## 10. Le passage au développement

En phase 5, Trame prépare le travail des développeurs avec **Spec Kit**, un outil qui transforme une description fonctionnelle en plan de développement :

1. Une **constitution** (les règles du projet) est rédigée à partir des exigences non fonctionnelles et du design system : le produit doit utiliser les mêmes composants que les maquettes.
2. Pour chaque lot (`WP`), un **brief** rassemble besoins, parcours, fonctionnalités, écrans, critères d'acceptation et questions ouvertes (`cadrage/briefs/`).
3. Spec Kit enchaîne spécification, clarification, plan et tâches.

Les maquettes ne sont pas du code de production : ce sont des **décisions** que les développeurs reconstruisent proprement, avec les vrais composants. Comme maquettes et produit partagent le même design system, ils transcrivent au lieu de deviner.

Si un besoin change après coup : on modifie d'abord le cadrage (avec une décision), puis la spécification, puis le plan.

Après la mise en ligne, la phase 5 suit les indicateurs (`KPI`) définis en phase 1.

---

## 11. Les garde-fous : ce que l'IA ne peut pas faire

Ces règles sont appliquées par des vérifications automatiques, pas seulement demandées à l'IA :

| Garde-fou | Ce qui se passe |
|-----------|-----------------|
| Document validé | Claude ne peut pas le modifier. Pour le rouvrir, il doit te le proposer et une décision « Réouverture » est ajoutée. |
| Socle | Claude ne peut pas modifier `design-system/socle/`. |
| Composants | Une maquette qui utilise un composant hors inventaire, ou une couleur écrite en dur, est refusée. |
| Exploration | Un élément « hors kit » n'est accepté qu'en exploration, et seulement s'il est décrit. Il est interdit dans une version testée. |
| Liens | Un bouton de maquette qui ne mène nulle part est refusé. |
| Charte | Une valeur qui n'existe pas dans Socle, ou un contraste insuffisant, est refusé. |
| Calculs | Les résultats de tests sont comptés par un script, jamais par l'IA. |
| Traçabilité | `/trace` signale tout écran, fonctionnalité, constat ou décision qui n'est relié à rien. |

Et des règles de conduite, que Claude suit :

- Il n'invente rien : ce qui n'est pas sourcé devient une question « À confirmer ».
- Les relecteurs proposent, tu décides.
- Une maquette produite par l'IA reste un brouillon tant qu'elle n'est pas testée ou validée par toi.
- Aucune donnée personnelle réelle dans le dossier du projet.

---

## 12. Comment le système évolue au fil des projets

Trois niveaux, qui n'avancent pas au même rythme :

```
        Socle (dépôt lucas-mk/Socle)        les composants         change rarement, avec soin
           ▲ remontées       │ nouvelles versions
           │                 ▼
        Trame (ce dépôt)                 la méthode et les outils   change entre deux projets
           ▲ retours         │ copie au démarrage, mises à jour
           │                 ▼
   Projet A    Projet B    Projet C …       charte, cadrage, maquettes, tests   change tous les jours
```

### Ce qui reste dans un projet

Chaque projet part d'une copie de Trame et d'une version de Socle. Tout ce qui lui est propre y reste : sa charte, son cadrage, ses maquettes, ses tests, ses composants projet. Un projet n'impose jamais rien aux autres.

### Ce qui remonte : le retour d'expérience

En fin de projet, tape `/retour-experience`. Claude rassemble ce qui pourrait remonter (éléments faits à la main dans les maquettes, composants projet, décisions « évolution de Socle », documents rouverts, vagues de test « itérer », questions restées ouvertes), te pose quelques questions, et tu décides ligne par ligne :

- **vers Socle** : un composant fait à la main dans un seul projet reste un composant projet ; **s'il revient dans un deuxième projet, il entre dans Socle**. Socle grossit ainsi avec ce qui sert vraiment ;
- **vers Trame** : une question qui manquait dans une phase, une règle trop stricte ou trop lâche, un gabarit à améliorer.

Claude rédige la demande prête à traiter dans le dépôt concerné ; il ne modifie ni Socle ni le kit depuis un projet.

### Ce qui redescend : les versions

Socle et Trame ont chacun un numéro de version (X.Y.Z) et un historique (`CHANGELOG.md`). Un projet ne reçoit rien automatiquement, et c'est voulu : il ne doit pas changer sous tes pieds en pleine vague de test. Tu mets à jour quand ça t'arrange, par exemple entre deux phases :

- **Socle** : voir la section 9, « D'où vient Socle, et comment le mettre à jour ».
- **Trame** : la version du projet est notée dans `cadrage/projet.md`. Pour passer à une nouvelle version :
  ```bash
  python3 scripts/mettre_a_jour_trame.py --version v1.1.0              # aperçu de ce qui change
  python3 scripts/mettre_a_jour_trame.py --version v1.1.0 --appliquer  # mise à jour
  ```
  Le script remplace les outils (phases, commandes, garde-fous, scripts, gabarits) et ne touche jamais au contenu du projet : documents, décisions, maquettes, tests, charte. S'il manque une nouvelle section dans tes documents de phase, il la liste ; demande à Claude de la reporter.

Un projet terminé peut très bien rester sur ses versions d'origine.

### Publier une nouvelle version du kit

Après une amélioration de Trame : mets à jour `VERSION` et `CHANGELOG.md` (ce qui change, et ce qu'un projet en cours doit faire), puis publie une version sur GitHub avec l'étiquette `vX.Y.Z` (« Releases », « Draft a new release », « Publish release »). Mêmes règles de numérotation que Socle : correctif (Z), ajout (Y), changement cassant (X).

---

## 13. Référence : commandes, scripts, dossiers

### Commandes (à taper dans Claude Code)

| Commande | Rôle |
|----------|------|
| `/demarrer` | Lance le projet : nom, taille, équipe, sources |
| `/statut` | Où en est-on : phase, ce qui manque, questions bloquantes |
| `/trace` | Vérifie que tout est relié et ce qui manque pour finir la phase |
| `/challenge [relecteurs]` | Relecture par les experts simulés, synthèse triée par gravité (ex. `/challenge archi securite`) |
| `/export` | Synthèse lisible pour le sponsor, dans `exports/` |
| `/kit-ui [source]` | Applique la charte du projet : description, `references/charte/`, site, lien Figma, ou `neutre` |
| `/retour-experience` | En fin de projet : ce qui doit remonter vers Socle ou vers Trame |
| `/revue-figma [envoyer explorations \| envoyer vN \| commentaires]` | Mode Figma « en miroir » : envoyer les maquettes dans Figma pour la revue, ou relever les commentaires |

Pour le reste, parle normalement : « on attaque la phase 3 », « propose-moi trois variantes de l'écran de réservation », « voici mes notes de la séance avec P2 ».

### Scripts (Claude les lance ; tu peux aussi)

| Script | Rôle |
|--------|------|
| `python3 scripts/trace.py` | Contrôle de traçabilité et de la définition de fini |
| `python3 scripts/build_tokens.py` | Fusionne Socle et la charte, vérifie les contrastes |
| `python3 scripts/build_manifest.py` | Génère l'inventaire des composants, vérifie qu'il concorde avec le code |
| `python3 scripts/verifier_liens.py` | Vérifie qu'une version de maquettes est cliquable de bout en bout |
| `python3 scripts/ecarts.py` | Écrit la note d'écarts d'une version (`--explorations` pour les variantes) |
| `python3 scripts/resultats_tests.py --vague N` | Compte les résultats d'une vague de tests |
| `python3 scripts/remontees.py` | Liste les candidats au retour d'expérience |
| `python3 scripts/mettre_a_jour_trame.py --version vX.Y.Z` | Met à jour les outils du projet vers une version du kit (aperçu, puis `--appliquer`) |

### Dossiers

```
cadrage/            les documents des 5 phases, décisions, questions, briefs de développement
references/         tes sources : ateliers, études, croquis, captures, charte graphique
mockups/
  explorations/     variantes des écrans clés et page de comparaison
  v1/, v2/…         versions cliquables à tester (sommaire index.html + un fichier par écran)
  _gabarit/         modèles de départ des maquettes
tests/              grilles d'observation par vague (vague-1/P1.md…)
design-system/
  socle/            Socle : composants, liste des composants, vitrine, valeurs de base
  projet/           charte du projet et composants propres au projet
  build/            fichiers générés (tokens.css, manifest.json) : ne pas modifier
exports/            synthèses pour le sponsor
scripts/            vérifications et calculs
VERSION, CHANGELOG.md  version du kit et historique des changements
.claude/            fonctionnement de l'assistant : phases, commandes, relecteurs, garde-fous
```

---

## 14. Questions fréquentes

**Faut-il savoir coder ?**
Non. Tu travailles en français avec Claude ; les maquettes sont des pages web qu'il écrit et que tu ouvres d'un double-clic. Savoir lire un fichier Markdown suffit, et ça s'apprend en dix minutes.

**L'IA va-t-elle inventer des choses ?**
C'est le risque principal d'une IA, et Trame est construit pour le limiter : ce qui n'est pas sourcé devient une question, les maquettes ne peuvent utiliser que des composants existants, les calculs sont faits par des scripts, et rien n'est validé sans toi. Relis quand même : l'IA peut se tromper en toute bonne foi.

**Et Figma ?**
Il garde sa place, mais plus comme référence : on choisit par projet de l'utiliser en entrée (esquisses transcrites par Claude), en miroir (pages de revue commentées par l'équipe), les deux, ou pas du tout. Voir la section 7, « Et Figma ? ».

**Quel modèle de Claude utiliser ?**
Sonnet par défaut, Opus pour les moments où le jugement compte : le cadrage (phase 1), la conception des parcours, des fonctionnalités et des variantes (phase 3), et la décision de go/no-go. Haiku suffit pour les tâches simples, comme mettre des notes de séance au propre ou faire le point avec `/statut`. On change de modèle en cours de session avec la commande `/model`. Les relecteurs de `/challenge` tournent toujours sur Sonnet. Comme la traçabilité, les calculs et le respect des composants sont vérifiés par des scripts, la qualité ne repose pas uniquement sur le modèle.

**Combien de temps pour prendre en main ?**
Un petit projet fictif sur une demi-journée suffit pour comprendre le cycle. Commence en taille S.

**Mes données sont-elles en sécurité ?**
Ne mets dans le dossier que ce que ton organisation autorise à partager avec un outil d'IA. Les participants aux tests sont toujours anonymisés (P1, P2…).

**Puis-je adapter la méthode ?**
Oui : les documents de phase (`cadrage/`), les modes d'emploi des phases (`.claude/skills/`) et les commandes (`.claude/commands/`) sont des fichiers texte que tu peux modifier.
