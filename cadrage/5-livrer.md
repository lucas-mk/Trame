---
phase: 5
statut: brouillon
---
# 5. Livrer et mesurer

## Constitution Spec Kit
Règles issues des NFR et du design system (texte pour `/speckit.constitution`).

| Règle | Source (NFR / design system) |
|-------|------------------------------|
| Interface : uniquement `design-system/build/tokens.css`, les CSS et les classes `ui-*` de Socle et du projet (`design-system/socle/`, `design-system/projet/`) ; aucune valeur en dur ; Socle non modifié | design system |

## Avancement par lot

| Lot | Brief | Spec | Plan | Tâches | Livré | Notes |
|-----|-------|------|------|--------|-------|-------|

## Mesure

### Dispositif (avant la mise en ligne)

| KPI | Outil / événement | Responsable | Fréquence |
|-----|-------------------|-------------|-----------|

### Suivi (après la mise en ligne)

| KPI | Date | Valeur | Cible | Écart | Action |
|-----|------|--------|-------|-------|--------|

## Retour d'expérience
En fin de projet (ou de mission). Point de départ : `python3 scripts/remontees.py`. Rien ne remonte sans décision.

### Vers Socle
Règle : un composant fait à la main dans un seul projet reste un composant projet ; s'il revient dans un deuxième projet, il entre dans Socle.

| Élément | Source | Déjà vu dans un autre projet ? | Décision (entre dans Socle / reste projet / abandonné) | Suite (version de Socle) |
|---------|--------|--------------------------------|--------------------------------------------------------|--------------------------|

### Vers Trame UX
Ce qui a ralenti, manqué ou servi : une question à ajouter dans une phase, une règle trop stricte ou trop lâche, un gabarit, un script.

| Constat | Source (DEC, Q, phase) | Proposition | Décision | Suite (version de Trame UX) |
|---------|------------------------|-------------|----------|-----------------------------|

## Définition de fini
- [ ] Constitution générée avec la règle design system
- [ ] Un brief par lot validé
- [ ] Chaque KPI a un dispositif de mesure
- [ ] Premier relevé fait et comparé à la cible
- [ ] Retour d'expérience fait : chaque candidat a une décision (Socle, Trame UX ou rien)
