---
description: Mode Figma « en miroir » : envoyer explorations ou version de maquettes dans Figma pour la revue, ou relever les commentaires
argument-hint: "[envoyer explorations | envoyer vN | commentaires]"
---

Demande : `$ARGUMENTS`.

Suis la section « Figma selon le projet » du skill `phase-3-concevoir`, mode « en miroir ».

1. Lis `cadrage/projet.md` : la ligne « Figma » doit contenir « miroir » et le « Fichier Figma du projet » doit être rempli. Sinon, dis-le et arrête-toi.
2. Vérifie que le connecteur Figma est disponible. Sinon, dis-le et arrête-toi.
3. Selon la demande :
   - **envoyer explorations** : les variantes de `mockups/explorations/`, côte à côte par écran, sur une page « Explorations — <date> » ;
   - **envoyer vN** (ou sans précision : la dernière version) : lance d'abord `python3 scripts/verifier_liens.py --version N`, puis envoie un frame par écran sur une page « vN — revue », dans l'ordre des parcours ;
   - **commentaires** : relève les commentaires des pages de revue et propose leur classement (Q-xx, décision à trancher, rien à faire). Je valide avant toute écriture dans `cadrage/`.
4. Chaque page envoyée porte la mention « Revue — ne pas modifier, la référence est dans Trame ».
5. Note les liens dans `cadrage/3-concevoir.md` (tableau « Explorations » ou colonne « Figma » des écrans), puis lance `python3 scripts/trace.py`.
