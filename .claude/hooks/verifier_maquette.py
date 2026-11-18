#!/usr/bin/env python3
"""Hook PostToolUse : une maquette n'utilise que les classes ui-* du catalogue et aucune valeur en dur.

S'applique aux fichiers mockups/*.html. Code de sortie 2 = retour envoyé à Claude pour correction.
"""
import json
import re
import sys
from pathlib import Path

CLASSE_ATTR = re.compile(r'class\s*=\s*"([^"]*)"|class\s*=\s*\'([^\']*)\'')
CLASSE_CATALOGUE = re.compile(r"`\.?(ui-[a-z0-9-]+)`")
COULEUR_DURE = re.compile(r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(")
STYLE_BLOC = re.compile(r"<style[^>]*>(.*?)</style>", re.S | re.I)
STYLE_ATTR = re.compile(r'style\s*=\s*"([^"]*)"', re.I)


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
    if p.suffix != ".html" or p.parent.name != "mockups" or not p.exists():
        sys.exit(0)

    racine = racine_projet(p)
    catalogue = racine / "design-system" / "catalogue.md"
    autorisees = set(CLASSE_CATALOGUE.findall(catalogue.read_text(encoding="utf-8"))) if catalogue.exists() else set()

    html = p.read_text(encoding="utf-8")
    problemes = []

    inconnues = set()
    for a, b in CLASSE_ATTR.findall(html):
        for c in (a or b).split():
            if c not in autorisees:
                inconnues.add(c)
    if inconnues:
        problemes.append(
            "Classes hors catalogue : " + ", ".join(sorted(inconnues))
            + ". Utilise un composant de design-system/catalogue.md ou crée une Q-xx « composant manquant »."
        )

    for bloc in STYLE_BLOC.findall(html) + STYLE_ATTR.findall(html):
        if COULEUR_DURE.search(bloc):
            problemes.append("Couleur en dur dans un style : utilise les variables var(--...) de tokens.css.")
            break

    if 'href="../design-system/build/tokens.css"' not in html:
        problemes.append('La maquette doit lier ../design-system/build/tokens.css (pars de mockups/_gabarit.html).')

    if problemes:
        print(f"Maquette {p.name} non conforme :\n- " + "\n- ".join(problemes), file=sys.stderr)
        sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
