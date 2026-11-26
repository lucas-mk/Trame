---
name: phase-3-concevoir
description: Phase 3 du projet (Concevoir) : parcours cibles JR, fonctionnalités par étape FN, écrans UX et maquettes HTML avec le design system, hypothèses HY, découpage en lots WP. À utiliser pour transformer croquis, captures Figma ou prototypes en maquettes, ou concevoir des écrans à partir des parcours.
---

# Phase 3 — Concevoir

Document : `cadrage/3-concevoir.md`. Validation : sponsor + tech lead.

## Ordre de travail
1. **Parcours cibles JR-xx** à partir des parcours actuels et des BN : étapes, gain attendu par rapport à l'actuel, PR, BN.
2. **Fonctionnalités par étape FN-xx** : pour chaque étape de chaque parcours cible, ce que l'utilisateur doit pouvoir faire et les informations dont il a besoin à ce moment-là (une ligne par étape, ou plusieurs si l'étape en demande). Sur la ligne : JR, BN. Une information dont la source est inconnue (qui la saisit, d'où elle vient) devient une Q-xx. Propose le tableau et **attends ma confirmation**.
3. **Liste des écrans UX-xx** déduite des FN : un écran regroupe les FN d'une ou plusieurs étapes ; chaque FN est portée par au moins un écran. Pour chaque FN, note les états à prévoir (vide, chargement, erreur, succès) : c'est ce qu'une maquette oublie le plus souvent. Propose la liste, indique les **écrans clés** à explorer, et **attends ma confirmation** avant toute maquette.
4. **Explorations** des écrans clés (voir ci-dessous) : taille M et L ; S si je le demande.
5. **Maquettes** de la version à tester (voir ci-dessous).
6. **Hypothèses HY-xx** : chaque usage incertain (« les utilisateurs trouveront le filtre », « ils acceptent de créer un compte ») avec comment le tester.
7. **Lots WP-xx** : un lot = une tranche de valeur livrable seule, estimable en quelques semaines, avec un résultat testable. Sur la ligne : BN, PR, JR, UX, NFR, priorité, dépendances.

## Entrées acceptées (toutes optionnelles), nommées `UX-xx-nom`
- Croquis : `references/ux/croquis/UX-xx-nom.png`
- Capture ou export : `references/ux/captures/UX-xx-nom.png`
- Prototype HTML : `references/ux/prototypes/UX-xx-nom/index.html`
- **Figma** : voir « Figma selon le projet » ci-dessous.
- Aucune entrée : conçois à partir du parcours (type « IA »).

## Avant toute maquette : consulter l'inventaire
Lis `design-system/build/manifest.json` au début de chaque session de maquettage : c'est la liste fermée des composants (classes, rôle, règles, modificateurs), générée depuis le code. Ne travaille pas de mémoire. Choisis dans cette liste, n'invente pas.

## Explorer avant de converger
Comparer plusieurs versions côte à côte donne de meilleurs écrans qu'en retoucher une seule.
1. Pour chaque écran clé, propose 2 ou 3 idées **réellement différentes** (organisation, ordre des étapes, mode de saisie…), une phrase chacune. J'en retiens 2 ou 3.
2. Écris chaque variante dans `mockups/explorations/UX-xx-a-nom.html`, `-b-`, `-c-` à partir de `mockups/_gabarit/variante.html`. Kit d'abord ; un élément absent du kit est permis ici seulement, entouré de `<div class="ui-gap" data-gap="ce que c'est">` : il reste visible, en pointillés, et sera listé. Pas besoin de navigation complète.
3. Tiens à jour `mockups/explorations/index.html` (gabarit `mockups/_gabarit/comparaison.html`) : les variantes de chaque écran côte à côte.
4. Lance `python3 scripts/ecarts.py --explorations`, puis remplis « Doutes et propositions » dans `mockups/explorations/ECARTS.md`.
5. Remplis le tableau « Explorations » de `3-concevoir.md` et propose un choix argumenté ; je décide (DEC). Chaque élément hors kit retenu devient une Q-xx, puis une DEC : composant projet ou évolution de Socle.

## Versions de maquettes
Les maquettes vivent dans `mockups/vN/`, N étant la version indiquée dans `3-concevoir.md` (v1 au départ). Une version testée n'est plus modifiée : après une décision « itérer » en phase 4, copie la version dans `mockups/vN+1/`, mets à jour la version en cours dans `3-concevoir.md`, et modifie la copie. Les écrans modifiés repassent en `brouillon`.

## Produire une maquette
1. Transcris l'entrée : objectif de l'écran, FN portées, zones, éléments, actions, navigation, états (vide, chargement, erreur, succès). Pose des questions sur tout ce qui est illisible ou ambigu, ne devine jamais.
2. Associe chaque élément à un composant de `design-system/socle/catalogue.md` ou `design-system/projet/catalogue.md`. Un composant manquant → Q-xx, puis je décide (DEC) : **composant projet** (ajouté dans `design-system/projet/`) ou **évolution de Socle** (à faire dans la source de Socle).
3. Pars de `mockups/_gabarit/ecran.html` et écris `mockups/vN/UX-xx-nom.html`, avec uniquement des classes `ui-*` du catalogue (le hook vérifie). Contenu métier inconnu → « À confirmer ».
4. **Rends le parcours cliquable** : chaque action qui fait avancer un parcours est un lien `<a href="UX-yy-nom.html">` vers l'écran suivant (classe `ui-btn` s'il a l'apparence d'un bouton). Jamais `href="#"` (le hook le refuse) : si l'écran cible n'est pas encore conçu, pointe vers `index.html` et crée une Q-xx.
5. Tiens à jour `mockups/vN/index.html` (gabarit `mockups/_gabarit/index.html`) : un point de départ par parcours. Chaque écran doit être atteignable depuis ce sommaire.
6. Note la source, les FN, les composants et les écarts dans le tableau des écrans de `3-concevoir.md`. Statut : `brouillon`.
7. Taille L : ajoute les états d'erreur et vides dans la même page (sections séparées).
8. Lance `python3 scripts/verifier_liens.py` : liens cassés, écrans orphelins et liens morts doivent être à zéro avant un test.
9. Lance `python3 scripts/ecarts.py` et complète « Doutes et propositions » dans `mockups/vN/ECARTS.md` : ce que tu as dû interpréter, ce que le kit ne permet pas bien, les composants qui mériteraient d'exister. Aucun `ui-gap` n'est permis dans une version testée.

## Figma selon le projet
Lis la ligne « Figma » de `cadrage/projet.md` (non / en entrée / en miroir / les deux) et le « Fichier Figma du projet ». Si elle est vide, demande-moi au début de la phase. Dans tous les cas, ce qui fait foi reste `mockups/vN/` : on teste la version HTML, et un même écran n'est jamais modifié à deux endroits.

**Non** : rien de particulier, on travaille comme décrit plus haut.

**En entrée** : mes frames Figma sont des esquisses à transcrire.
1. Demande-moi d'abord où je fais les explorations des écrans clés :
   - **dans Figma** (cas le plus courant) : je dessine mes variantes moi-même et je les compare sur le canevas. Ne les transcris pas en HTML. Remplis le tableau « Explorations » avec les liens des frames dans la colonne « Variantes », ce qui les distingue et mon choix (DEC). Seule la variante retenue est transcrite, directement dans la version `mockups/vN/` ;
   - **dans Trame** : tu transcris mes frames en variantes HTML dans `mockups/explorations/`, comme au point suivant.
2. Avec le connecteur Figma, lis chaque frame à transcrire (structure et capture). Transcris-la avec les composants de l'inventaire : ce qui n'existe pas devient `ui-gap` en exploration, une Q-xx dans une version.
3. Note le lien de la frame d'origine dans la colonne « Figma » du tableau des écrans.
4. Une fois transcrit, l'écran évolue dans Trame, pas dans Figma : si je modifie la frame ensuite, je te le dis et tu retranscris.
5. Sans connecteur : demande des exports PNG dans `references/ux/captures/`.

**En miroir** : Figma sert à la revue, avec des personnes qui n'ouvrent pas de fichiers HTML.
1. Après une série d'explorations, propose d'envoyer les variantes dans le fichier Figma du projet, sur une page « Explorations — <date> », côte à côte par écran. Note le lien dans le tableau « Explorations ».
2. Quand une version `mockups/vN/` est prête à être montrée, propose de l'envoyer sur une page « vN — revue », un frame par écran dans l'ordre des parcours. Note les liens dans la colonne « Figma » du tableau des écrans.
3. Chaque page envoyée porte la mention « Revue — ne pas modifier, la référence est dans Trame ». Une correction se fait dans Trame, puis on renvoie une nouvelle page ; on ne retouche pas l'ancienne.
4. Sur `/revue-figma commentaires`, relève les commentaires des pages de revue et classe-les : question ouverte (Q-xx), décision à proposer (je tranche, puis DEC), ou rien à faire. Cite l'auteur par sa fonction, jamais par son nom.
5. Sans connecteur Figma, ce mode ne fonctionne pas : dis-le au début de la phase et propose « non » ou « en entrée » avec des captures.

## Apparence du projet
Les maquettes utilisent Socle habillé par la charte du projet. Pour appliquer ou changer la charte (description, fichiers de `references/charte/`, URL, Figma), utilise la commande `/kit-ui` : elle ne touche qu'à `design-system/projet/tokens.json`. Avant la première maquette, demande-moi si l'on garde l'apparence neutre de Socle ou si l'on applique une charte ; pour une première vague de test centrée sur le parcours, le neutre suffit.

## Définition de fini
En bas de `3-concevoir.md`. Lance `python3 scripts/trace.py --phase 3`.
