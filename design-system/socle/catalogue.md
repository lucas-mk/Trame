# Catalogue des composants Socle

Composants communs à tous les projets. Seules les classes listées ici et dans `design-system/projet/catalogue.md` (entre accents graves) sont autorisées dans `mockups/` (vérifié par hook) et, via la constitution Spec Kit, en production.

Ce fichier fait partie de Socle : il ne se modifie pas dans un projet. Un composant propre au projet va dans `design-system/projet/` ; une évolution utile à tous se fait dans la source de Socle, puis Socle est mis à jour dans les projets (voir `design-system/README.md`).

## Icônes
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-icon` | Conteneur d'une icône SVG, à la couleur du texte | Contient un `<svg>` à trait (jeu conseillé : [Lucide](https://lucide.dev), libre). Décorative : `aria-hidden="true"` sur le `<svg>`. Seule dans un bouton : `aria-label` sur le bouton. Jamais d'emoji |

## Mise en page
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-page` | Conteneur de page (en-tête + contenu) | Sur `body` ou le premier `div` |
| `ui-header` | Bandeau supérieur | Contient le nom du service et `ui-nav` |
| `ui-nav` | Navigation principale | Lien actif : `aria-current="page"` |
| `ui-main` | Zone de contenu centrée | Sur `<main>`, un seul par page |
| `ui-stack` | Empilement vertical espacé | |
| `ui-row` | Alignement horizontal qui passe à la ligne | |
| `ui-grid` | Grille responsive de cartes | |
| `ui-spacer` | Pousse les éléments suivants à droite (dans `ui-row`) | |
| `ui-toolbar` | Barre d'actions et de filtres au-dessus d'un contenu | |

## Contenus
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-card` | Bloc de contenu encadré | |
| `ui-text-muted` | Texte secondaire | Jamais pour une info essentielle seule |
| `ui-text-small` | Petit texte | |
| `ui-link` | Lien dans un texte | Lien = navigation ; action = bouton |
| `ui-list` | Liste encadrée | Sur `<ul>` |
| `ui-list-item` | Élément de liste | Sur `<li>` |
| `ui-avatar` | Initiales d'une personne | Ajouter le nom en texte à côté ou en `ui-sr-only` |
| `ui-count` | Petit compteur (dans un onglet, un titre) | Le nombre seul : « 3 », pas « 3 demandes » |

## Boutons
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-btn` | Bouton secondaire (défaut) | Sur `<button>` ou `<a>` si navigation. Cible ≥ 44 px |
| `ui-btn--primary` | Action principale | Une seule par écran ou par zone |
| `ui-btn--ghost` | Action discrète | |
| `ui-btn--danger` | Action destructrice | Toujours avec confirmation |
| `ui-btn--sm` | Bouton compact | Dans une barre d'outils, une ligne de tableau, un état vide. Hauteur 36 px : garder 44 px de zone cliquable autour |
| `ui-btn--lg` | Bouton mis en avant | Action principale d'une page d'accueil ou d'une fin de parcours |

## Formulaires
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-field` | Groupe libellé + champ + aide/erreur | |
| `ui-label` | Libellé | `for` relié à l'`id` du champ |
| `ui-input` | Champ texte | Erreur : `aria-invalid="true"` + `aria-describedby` vers `ui-error` |
| `ui-input-group` | Champ avec une icône à gauche (recherche, e-mail, personne) | Une `ui-icon` puis un `ui-input` ; l'icône est décorative, le libellé reste obligatoire |
| `ui-select` | Liste déroulante | |
| `ui-textarea` | Texte long | |
| `ui-help` | Aide sous le champ | |
| `ui-error` | Message d'erreur | Dit quoi faire, pas seulement ce qui ne va pas. Peut commencer par une `ui-icon` |
| `ui-checkbox` | Case à cocher + libellé | Sur `<label>` englobant |
| `ui-radio` | Bouton radio + libellé : un choix parmi quelques options | Sur `<label>` englobant ; les radios d'un même choix partagent `name` et sont dans un `ui-fieldset`. Au-delà de 5 options environ, préférer `ui-select` |
| `ui-fieldset` | Groupe de cases ou de radios qui répondent à une même question | Sur `<fieldset>`, toujours avec un `ui-legend` |
| `ui-legend` | Question posée par le groupe | Sur `<legend>` ; formulée comme une question ou un intitulé clair |
| `ui-switch` | Interrupteur : active ou désactive un réglage, effet immédiat | Sur `<label>` englobant un `<input type="checkbox" role="switch">`. Pour un choix validé ensuite par un bouton, préférer `ui-checkbox` |

## Retours
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-badge` | Étiquette de statut neutre | |
| `ui-badge--success` | Statut positif | Le texte porte le sens, pas seulement la couleur |
| `ui-badge--warning` | Statut d'attention | |
| `ui-badge--danger` | Statut critique | |
| `ui-alert` | Message d'information | `role="status"` ou `role="alert"` si urgent. Commence par une `ui-icon`, puis le texte ; un titre court en `<strong>` si besoin |
| `ui-alert--success` | Confirmation | |
| `ui-alert--warning` | Avertissement | |
| `ui-alert--danger` | Erreur bloquante | |
| `ui-empty` | État vide | Explique pourquoi c'est vide et propose une action. Peut commencer par une `ui-icon` |
| `ui-skeleton` | Chargement | |

## Données et navigation secondaire
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-table` | Tableau de données | `<th scope="col">`, légende si besoin |
| `ui-tabs` | Groupe d'onglets | `role="tablist"` |
| `ui-tab` | Onglet | `role="tab"`, `aria-selected` |
| `ui-breadcrumb` | Fil d'Ariane : où l'on se trouve dans un service à plusieurs niveaux | Sur `<nav aria-label="Fil d'Ariane">` contenant une `<ol>` ; la page en cours en dernier, sans lien, avec `aria-current="page"` |
| `ui-steps` | Indicateur d'étapes d'un parcours en plusieurs écrans | Sur `<ol>` avec `aria-label` ; 3 à 6 étapes, libellés courts |
| `ui-step` | Une étape | Étape en cours : `aria-current="step"` |
| `ui-step--done` | Étape terminée | Ajouter un texte `ui-sr-only` « terminée » : la coche seule n'est pas lue |
| `ui-modal` | Fenêtre modale (représentation statique) | `role="dialog"`, `aria-labelledby` |

## Maquettes uniquement
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-annotation` | Note de conception visible sur la maquette | Retirée en production |
| `ui-todo` | Contenu « À confirmer » | Retiré en production |

## Accessibilité
| Classe | Rôle | Règles |
|--------|------|--------|
| `ui-sr-only` | Texte lu par les lecteurs d'écran, invisible | |
