# Design system : Socle + charte du projet

Explication complète dans le README principal, section 9 « Le design system : Socle + charte du projet ».

| Fichier | Couche | Rôle | Modifié par |
|---------|--------|------|-------------|
| `socle/tokens.json` | Socle | Valeurs de base de tous les tokens (DTCG), groupes surchargeables, paires de contraste, version | Personne dans un projet |
| `socle/components.css` | Socle | Composants `ui-*`, uniquement à base de variables | Personne dans un projet |
| `socle/catalogue.md` | Socle | Classes autorisées et règles d'usage (lu par le hook des maquettes) | Personne dans un projet |
| `socle/showcase.html` | Socle | Vitrine : tous les composants, habillés par la charte du projet | Personne dans un projet |
| `projet/tokens.json` | Charte | Uniquement les valeurs qui changent (couleurs, polices, graisses, arrondis, ombres, espacements) | `/kit-ui` |
| `projet/charte.md` | Charte | Origine de chaque valeur, écarts avec la charte | `/kit-ui` |
| `projet/components.css`, `projet/catalogue.md` | Charte | Composants propres au projet (vides par défaut) | Après une DEC « composant projet » |
| `build/tokens.css` | Résultat | Fusion Socle + charte, générée par `scripts/build_tokens.py` | Généré, ne pas modifier |
| `build/manifest.json` | Résultat | Inventaire des composants (classes, rôle, règles, modificateurs) et des tokens, consulté par Claude avant de maquetter et par le hook ; généré par `scripts/build_manifest.py`, qui vérifie aussi que catalogues et CSS concordent | Généré, ne pas modifier |

Source de Socle : le dépôt [lucas-mk/Socle](https://github.com/lucas-mk/Socle). `socle/` est une copie d'une version publiée, mise à jour d'un bloc (procédure dans le README principal, section 9).

Ordre de chargement dans une page : `build/tokens.css`, `socle/components.css`, `projet/components.css`.
