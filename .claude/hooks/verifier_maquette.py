#!/usr/bin/env python3
"""Hook PostToolUse : une maquette n'utilise que les classes ui-* de l'inventaire et aucune valeur en dur.

S'applique aux fichiers HTML de mockups/ :
- versions testables (mockups/vN/) : uniquement les composants du kit, liens réels, pas de ui-gap ;
- explorations (mockups/explorations/) : un élément hors kit est permis s'il est entouré de
  class="ui-gap" data-gap="ce que c'est", pour qu'il soit visible et listé dans ECARTS.md.
Code de sortie 2 = retour envoyé à Claude pour correction.
"""
import json
import os
import re
import sys
from pathlib import Path

CLASSE_ATTR = re.compile(r'class\s*=\s*"([^"]*)"|class\s*=\s*\'([^\']*)\'')
CLASSE_CATALOGUE = re.compile(r"`\.?(ui-[a-z0-9-]+)`")
COULEUR_DURE = re.compile(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(")
STYLE_BLOC = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
STYLE_ATTR = re.compile(r'style\s*=\s*"([^"]*)"', re.I)
BALISE_GAP = re.compile(r'<[a-z][a-z0-9]*\b[^>]*\bclass\s*=\s*"[^"]*\bui-gap\b[^"]*"[^>]*>', re.I)
OUTILS_EXPLORATION = {"ui-gap"}


def racine_projet(p: Path) -> Path:
    for parent in p.parents:
        if (parent / "design-system").is_dir():
            return parent
    return p.parent


def main():
    try:
        donnees = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    chemin = (donnees.get("tool_input") or {}).get("file_path")
    if not chemin:
        sys.exit(0)
    p = Path(chemin).resolve()
    if p.suffix != ".html" or "mockups" not in p.parts or not p.exists():
        sys.exit(0)

    racine = racine_projet(p)
    try:
        p.relative_to(racine / "mockups")
    except ValueError:
        sys.exit(0)
    try:
        sys.path.insert(0, str(racine / "scripts"))
        from build_manifest import classes_autorisees
        autorisees = classes_autorisees(racine)
    except Exception:
        autorisees = set()
        for couche in ("socle", "projet"):
            catalogue = racine / "design-system" / couche / "catalogue.md"
            if catalogue.exists():
                autorisees |= set(CLASSE_CATALOGUE.findall(catalogue.read_text(encoding="utf-8")))
    rel = p.relative_to(racine / "mockups").parts
    exploration = rel[0] == "explorations" or p.name in ("variante.html", "comparaison.html")

    html = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)  # les commentaires ne comptent pas
    problemes = []

    inconnues = set()
    for a, b in CLASSE_ATTR.findall(html):
        for c in (a or b).split():
            if c in autorisees:
                continue
            if exploration and (c in OUTILS_EXPLORATION or c.startswith("exploration-")):
                continue
            if c == "ui-gap":
                problemes.append(
                    "ui-gap est réservé aux explorations (mockups/explorations/). Dans une version testée, "
                    "l'élément hors kit devient d'abord une Q-xx, puis une DEC (composant projet ou évolution de Socle)."
                )
                continue
            inconnues.add(c)
    if inconnues:
        problemes.append(
            "Classes hors catalogue : " + ", ".join(sorted(inconnues))
            + ". Utilise un composant de design-system/socle/catalogue.md ou projet/catalogue.md, sinon crée une Q-xx « composant manquant »."
        )

    if exploration:
        for balise in BALISE_GAP.findall(html):
            m = re.search(r'data-gap\s*=\s*"([^"]*)"', balise)
            if not m or not m.group(1).strip():
                problemes.append('Élément ui-gap sans data-gap="ce que c\'est" : décris l\'élément hors kit.')
                break

    for bloc in STYLE_BLOC.findall(html) + STYLE_ATTR.findall(html):
        if COULEUR_DURE.search(bloc):
            problemes.append("Couleur en dur dans un style : utilise les variables var(--...) de tokens.css.")
            break

    attendu = os.path.relpath(racine / "design-system" / "build" / "tokens.css", p.parent).replace(os.sep, "/")
    if f'href="{attendu}"' not in html:
        problemes.append(f"La maquette doit lier {attendu} (pars de mockups/_gabarit/ecran.html).")

    if not exploration and p.parent.name != "_gabarit" and re.search(r'<a\b[^>]*href\s*=\s*"#"', html):
        problemes.append(
            'Lien href="#" : une action du parcours pointe vers l\'écran suivant (href="UX-yy-nom.html"). '
            "Si la cible n'est pas encore conçue, crée une Q-xx et pointe vers index.html."
        )

    problemes = list(dict.fromkeys(problemes))
    if problemes:
        print(f"Maquette {p.name} non conforme :\n- " + "\n- ".join(problemes), file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
