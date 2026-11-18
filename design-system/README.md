# Design system

| Fichier | Rôle |
|---------|------|
| `tokens.json` | **Source unique** des tokens (format DTCG : `$value`, `$type`, alias `{color.primary}`) |
| `build/tokens.css` | Généré par `scripts/build_tokens.py` (variables `--color-primary`…). Ne pas modifier à la main |
| `components/components.css` | Composants `ui-*`, uniquement à base de variables |
| `catalogue.md` | Liste des classes autorisées et règles d'usage (lue par le hook des maquettes) |
| `showcase.html` | Vitrine à ouvrir dans un navigateur |

## Contrastes vérifiés au build
`tokens.json` déclare dans `$extensions["trame.contrastes"]` les paires texte/fond à contrôler (WCAG : 4,5:1 pour le texte, 3:1 pour les composants). Le build échoue si une paire passe sous le seuil.

## Brancher le design system du client
- **Depuis Figma** (connecteur Figma) : « Synchronise les tokens depuis <lien du fichier Figma> ». Claude lit les variables, met à jour `tokens.json` en gardant les noms existants (les écarts deviennent des questions), puis régénère la CSS.
- **Depuis un fichier de tokens** (Tokens Studio, Style Dictionary) : dépose-le dans `references/` et demande la conversion au format DTCG.
- **Composants du client** : remplace `components.css` et mets à jour `catalogue.md` et `showcase.html`. Garde le préfixe ou change-le partout (hook compris).

## En production
La constitution Spec Kit (phase 5) impose ces fichiers et ces classes. Un composant manquant s'ajoute ici d'abord (catalogue + CSS + vitrine), puis s'utilise.
