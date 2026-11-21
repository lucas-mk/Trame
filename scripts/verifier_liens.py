#!/usr/bin/env python3
"""Contrôle qu'une version de maquettes est cliquable de bout en bout.

Pour mockups/vN/ (par défaut la dernière version) :
- index.html existe : c'est le point d'entrée des tests ;
- aucun lien relatif cassé (a, link, img, script, form) ni lien vers une autre version ;
- chaque écran est atteignable depuis index.html en suivant les liens ;
- les écrans sont nommés UX-xx-nom.html ;
- les liens href="#" sont signalés (action du parcours qui ne mène nulle part).

Usage : python3 scripts/verifier_liens.py [--version N] [--json]
Code de sortie : 1 s'il y a des erreurs, 0 sinon.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

RACINE = Path(__file__).resolve().parent.parent
MOCKUPS = RACINE / "mockups"

VERSION_RE = re.compile(r"^v(\d+)$")
ECRAN_RE = re.compile(r"^(UX-\d{2,3})-[a-z0-9-]+\.html$")
LIEN_RE = re.compile(r'<(a|link|img|script|form|iframe)\b[^>]*?\b(href|src|action)\s*=\s*"([^"]*)"', re.I)
COMMENTAIRE_RE = re.compile(r"<!--.*?-->", re.S)
EXTERNE_RE = re.compile(r"^([a-z][a-z0-9+.-]*:|//)", re.I)


def versions():
    """Liste triée des (numéro, dossier) de mockups/vN/."""
    if not MOCKUPS.is_dir():
        return []
    res = []
    for d in MOCKUPS.iterdir():
        m = VERSION_RE.match(d.name)
        if d.is_dir() and m:
            res.append((int(m.group(1)), d))
    return sorted(res)


def derniere_version():
    v = versions()
    return v[-1] if v else (None, None)


def ecrans(dossier: Path):
    """UX-xx présents dans un dossier de version : {ID: nom de fichier}."""
    res = {}
    for f in sorted(dossier.glob("*.html")):
        m = ECRAN_RE.match(f.name)
        if m:
            res[m.group(1)] = f.name
    return res


def verifier(dossier: Path):
    erreurs, alertes = [], []
    rel = dossier.relative_to(RACINE).as_posix()
    pages = sorted(dossier.glob("*.html"))
    if not pages:
        return [f"{rel}/ ne contient aucune maquette."], []

    index = dossier / "index.html"
    if not index.exists():
        erreurs.append(f"{rel}/index.html manque : c'est le point d'entrée des tests (gabarit : mockups/_gabarit/index.html).")

    graphe = {}
    for page in pages:
        nom = page.name
        if nom != "index.html" and not ECRAN_RE.match(nom):
            alertes.append(f"{rel}/{nom} : nom non conforme, attendu UX-xx-nom.html.")
        sorties = set()
        html = COMMENTAIRE_RE.sub("", page.read_text(encoding="utf-8"))
        for balise, _attr, cible in LIEN_RE.findall(html):
            if cible == "#":
                if balise.lower() == "a":
                    alertes.append(f"{rel}/{nom} : lien href=\"#\" qui ne mène nulle part.")
                continue
            if not cible or cible.startswith("#") or EXTERNE_RE.match(cible):
                continue
            chemin = unquote(cible.split("#", 1)[0].split("?", 1)[0])
            if not chemin:
                continue
            vise = (page.parent / chemin).resolve()
            if not vise.exists():
                erreurs.append(f"{rel}/{nom} : lien cassé vers « {cible} ».")
                continue
            try:
                vise.relative_to(MOCKUPS)
            except ValueError:
                continue  # design system, ressources : hors navigation
            if vise.parent != dossier.resolve() and vise.suffix == ".html":
                erreurs.append(f"{rel}/{nom} : pointe vers une autre version (« {cible} »).")
                continue
            if vise.suffix == ".html":
                sorties.add(vise.name)
        graphe[nom] = sorties

    if index.exists():
        vus, a_voir = set(), ["index.html"]
        while a_voir:
            n = a_voir.pop()
            if n in vus:
                continue
            vus.add(n)
            a_voir.extend(graphe.get(n, ()))
        for page in pages:
            if page.name not in vus:
                erreurs.append(f"{rel}/{page.name} n'est atteignable depuis index.html par aucun lien.")

    return erreurs, alertes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", type=int, default=None, help="Numéro de version (défaut : la dernière)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    toutes = dict(versions())
    if args.version is not None:
        if args.version not in toutes:
            print(f"mockups/v{args.version}/ n'existe pas.", file=sys.stderr)
            sys.exit(1)
        num, dossier = args.version, toutes[args.version]
    else:
        num, dossier = derniere_version()
        if dossier is None:
            print("Aucune version de maquettes (mockups/v1/, v2/…).")
            sys.exit(0)

    erreurs, alertes = verifier(dossier)
    if args.json:
        print(json.dumps({"version": num, "ecrans": ecrans(dossier), "erreurs": erreurs, "alertes": alertes},
                         ensure_ascii=False, indent=2))
    else:
        print(f"Liens — mockups/v{num}/ : {len(ecrans(dossier))} écran(s)")
        print(f"\nErreurs ({len(erreurs)})")
        for e in erreurs:
            print("  ✗ " + e)
        print(f"\nAlertes ({len(alertes)})")
        for a in alertes:
            print("  ! " + a)
        if not erreurs:
            print("\n✓ Parcours cliquable de bout en bout.")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
