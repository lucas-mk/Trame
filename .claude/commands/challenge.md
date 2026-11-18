---
description: Relecture en parallèle par les sous-agents relecteurs, synthèse triée par gravité
argument-hint: "[architecte securite accessibilite sponsor utilisateur avocat-du-diable chef-de-projet]"
---

Relecteurs demandés : `$ARGUMENTS`.

1. Si aucun relecteur n'est précisé, choisis selon la phase en cours (`cadrage/projet.md`) et la taille (S : 2, M : 4, L : tous) :
   - phase 1 : sponsor, avocat-du-diable, chef-de-projet
   - phase 2 : architecte, securite, accessibilite, utilisateur
   - phase 3 : utilisateur, accessibilite, architecte, avocat-du-diable
   - phase 4 : sponsor, chef-de-projet, avocat-du-diable, securite
   - phase 5 : architecte, securite, sponsor
2. **Lance les sous-agents en parallèle** (un appel Agent par relecteur dans le même message), chacun sur le document de la phase en cours et les documents qu'il cite.
3. Ne modifie aucun fichier. Fusionne les retours :
   - dédoublonne les remarques proches et indique qui les a soulevées ;
   - trie par gravité (Bloquant, Majeur, Mineur) ;
   - 12 remarques max, numérotées.
4. Demande-moi pour chaque numéro : **garder** (tu l'intègres au document), **question** (Q-xx dans `questions.md`) ou **rejeter**.
