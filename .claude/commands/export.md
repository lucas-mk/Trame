---
description: Produit une synthèse lisible pour le sponsor (pas de diff Markdown à relire)
argument-hint: "[phase N | complet]"
---

Produis une synthèse du cadrage pour un lecteur non technique (sponsor, direction). Portée : `$ARGUMENTS` (par défaut : tout ce qui est rédigé).

Règles :
- 2 pages max. Langue de rédaction de `cadrage/projet.md`.
- Pas d'IDs en vrac : nomme les choses (« Besoin : suivre ses commandes (BN-03) »).
- Structure : enjeu et objectifs chiffrés → ce qu'on fait / ne fait pas → à qui ça sert → écrans clés (liste avec liens vers les maquettes) → risques principaux et parades → coût (fourchette) et planning → **décisions attendues du lecteur, avec échéance**.
- N'invente rien : ce qui manque apparaît comme « À confirmer ».

Écris le résultat dans `exports/synthese-AAAA-MM-JJ.md`.
Si un outil de documents partageables est disponible dans la session, propose aussi d'en faire un doc à partager ou à exporter en PDF/Word.
