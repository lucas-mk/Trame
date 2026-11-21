---
phase: 4
statut: brouillon
---
# 4. Valider

## Tests utilisateurs

Le cycle d'une vague : protocole (tâches + seuils) → **gel du protocole** (DEC) → séances (une grille par participant dans `tests/vague-N/`) → résultats comptés par script → constats → **décision après la vague** (DEC : accepté / itérer / abandonner). « Itérer » renvoie en phase 3 avec une nouvelle version de maquettes (`mockups/vN+1/`) et une nouvelle vague.

### Vagues

| Vague | Version testée | Participants (profil × nombre) | Format et dates | Protocole figé (DEC) | Décision après tests (DEC + accepté / itérer / abandonner) |
|-------|----------------|--------------------------------|-----------------|----------------------|------------------------------------------------------------|

### Tâches (TA)
Chaque tâche vient d'un parcours, cite ses écrans et l'hypothèse qu'elle teste. Le scénario ne suggère rien de l'interface. Le seuil d'acceptation est fixé **avant** les séances (ex. « 4/5 sans aide ») ; une fois le protocole figé, tâches et seuils ne changent plus sans nouvelle DEC.

| ID | Scénario donné au participant | JR / UX | HY testée | Critère de réussite | Seuil d'acceptation |
|----|-------------------------------|---------|-----------|---------------------|---------------------|

### Résultats par tâche
Coller ici, par vague, la sortie de `python3 scripts/resultats_tests.py --vague N`. Ne pas compter à la main.

### Constats (CO)
Faits observés, avec la preuve (quels participants). Chaque constat a une suite : DEC s'il est traité, Q sinon.

| ID | Constat | Vague | Gravité (bloquant / majeur / mineur) | TA / UX | Preuve (participants) | Suite (DEC / Q) |
|----|---------|-------|--------------------------------------|---------|-----------------------|-----------------|

### Résultat des hypothèses

| Hypothèse | Résultat (confirmée / rejetée / non concluante) | Preuve (TA, CO) | Suite |
|-----------|-------------------------------------------------|-----------------|-------|

## Risques (RK)

| ID | Risque | Probabilité | Impact | Parade | Responsable |
|----|--------|-------------|--------|--------|-------------|

## Estimation
Fourchettes données par l'équipe, UX + specs + dev + recette + déploiement inclus.

| Lot | Min (j) | Max (j) | Hypothèses d'estimation | Risques liés |
|-----|---------|---------|-------------------------|--------------|

Marge : _x % parce que…_

## Planning
_À compléter_

## Go / no-go

| Critère | OK ? | Preuve |
|---------|------|--------|
| `trace.py --phase 4` : zéro erreur | | |
| Dernière vague : décision « accepté » (DEC), ou absence de test justifiée par un RK | | |
| Seuils des tâches atteints, ou écarts traités (CO → DEC / Q) | | |
| Aucune question bloquante ouverte | | |
| HY rejetées ou non concluantes traitées (RK ou DEC) | | |
| Risques forts avec parade et responsable | | |
| Estimation validée par le tech lead | | |
| Sponsor d'accord sur périmètre, risques, budget | | |

Verdict : Go / Go sous conditions / No-go → DEC.

## Définition de fini
- [ ] Tests menés (protocole figé, une grille par participant, résultats calculés), ou raison + RK
- [ ] Chaque constat a une suite (DEC ou Q)
- [ ] Décision après la dernière vague (DEC)
- [ ] Chaque HY a un résultat
- [ ] Chaque lot a une fourchette
- [ ] Grille go/no-go remplie
- [ ] DEC de go / no-go et « Validation de 4-valider.md »
