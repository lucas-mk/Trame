---
description: Applique la charte du projet sur Socle (couleurs, polices, arrondis…) dans design-system/projet/tokens.json
argument-hint: "[description | URL | lien Figma | neutre]"
---

Demande : `$ARGUMENTS`.

Tu règles l'apparence du projet. Tu ne modifies **que** `design-system/projet/tokens.json` et `design-system/projet/charte.md` : Socle (`design-system/socle/`) ne change pas, le hook le refuse.

## 1. Comprendre la source
Selon la demande (si elle est vide, propose ces options sous forme de QCM, recommandée en premier) :
- **Charte déposée** : fichiers de `references/charte/` (pages de charte en image ou PDF, logo, captures, feuille de style). Lis-les tous.
- **Description libre** : « tons verts, boutons très arrondis, police sans empattement ».
- **URL d'un site** : récupère la page et sa feuille de style, relève couleurs, polices et arrondis réellement utilisés.
- **Lien Figma** : avec le connecteur Figma, lis les variables et styles du fichier.
- **`neutre`** : vide la surcharge (retour à l'apparence de Socle).

Ce que la source ne dit pas reste à la valeur de Socle : n'invente pas de couleur ou de police. Une valeur ambiguë devient une Q-xx.

## 2. Écrire la surcharge
1. Lis `design-system/socle/tokens.json` : noms des tokens et groupes surchargeables (`$extensions["trame.surchargeable"]` : couleurs, polices, graisses, arrondis, ombres, espacements).
2. Écris dans `design-system/projet/tokens.json` **uniquement les valeurs qui changent**, avec les noms exacts de Socle, au format DTCG (`{"color": {"primary": {"$value": "#0A7B5C"}}}`). Couleurs en hexadécimal. Pas de nouveau token : un besoin qui n'existe pas dans Socle devient une Q-xx.
3. Pense aux couleurs dérivées : si `color.primary` change, propose aussi `primary-hover`, `primary-soft` et `on-primary` cohérents, et `color.focus` s'il ne suit pas déjà `primary`.
4. Espacements : seulement si la charte les impose explicitement.
5. Une police qui n'est pas installée par défaut garde ses polices de repli de Socle à la suite (`["Marianne", "system-ui", "sans-serif"]`) ; signale qu'elle doit être chargée en production (NFR ou Q-xx).

## 3. Contrôler
Le hook relance `python3 scripts/build_tokens.py` à chaque écriture (sinon, lance-le). Il refuse un token inconnu de Socle, un groupe non surchargeable et tout contraste sous son seuil.
- Contraste insuffisant : propose la valeur la plus proche de la charte qui passe le seuil. Ne baisse jamais un seuil. Note l'écart dans `charte.md`.

## 4. Consigner et faire valider
1. Remplis `design-system/projet/charte.md` : choix retenu, sources, origine de chaque valeur, écarts avec la charte et leur raison.
2. Résume en 5 lignes : ce qui change, les écarts, les questions ouvertes. Indique d'ouvrir `design-system/socle/showcase.html` pour voir le rendu (tous les composants, avec la charte).
3. Propose une DEC « Charte appliquée : <source> » ; je la valide. Toutes les maquettes, existantes et à venir, suivent sans être modifiées.

Pour de premiers tests centrés sur le parcours, l'apparence neutre reste un bon choix : dis-le si la phase 4 n'a pas encore eu lieu.
