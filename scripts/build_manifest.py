#!/usr/bin/env python3
"""Génère l'inventaire des composants (design-system/build/manifest.json) et vérifie
que catalogues et CSS disent la même chose.

L'inventaire est la liste fermée que Claude consulte avant de maquetter, et que le hook
des maquettes utilise : pour chaque classe ui-*, sa couche (socle / projet), sa famille,
son rôle, ses règles, et pour un composant ses modificateurs autorisés (ui-btn--primary…).
Il contient aussi la liste des tokens (nom → variable CSS).

Contrôles (sans IA) :
- chaque classe d'un catalogue existe dans le CSS de sa couche ;
- chaque classe ui-* du CSS est décrite dans un catalogue ;
- une classe n'est pas déclarée dans les deux couches.

Usage : python3 scripts/build_manifest.py [--verifier]
  --verifier : contrôle seulement, sans écrire le fichier.
Code de sortie : 1 si catalogues et CSS ne concordent pas.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DS = RACINE / "design-system"
SORTIE = DS / "build" / "manifest.json"

CLASSE_CSS = re.compile(r"\.(ui-[a-z0-9-]+)")
COMMENTAIRE_CSS = re.compile(r"/\*.*?\*/", re.S)
LIGNE_CATALOGUE = re.compile(r"^\|\s*`\.?(ui-[a-z0-9-]+)`\s*\|(.*)\|\s*$")


def lire_catalogue(couche):
    chemin = DS / couche / "catalogue.md"
    entrees = {}
    if not chemin.exists():
        return entrees
    famille = ""
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        if ligne.startswith("## "):
            famille = ligne[3:].strip()
            continue
        m = LIGNE_CATALOGUE.match(ligne.strip())
        if not m:
            continue
        cellules = [c.strip() for c in m.group(2).split("|")]
        entrees[m.group(1)] = {
            "couche": couche,
            "famille": famille,
            "role": cellules[0] if cellules else "",
            "regles": cellules[1] if len(cellules) > 1 else "",
        }
    return entrees


def classes_css(couche):
    chemin = DS / couche / "components.css"
    if not chemin.exists():
        return set()
    return set(CLASSE_CSS.findall(COMMENTAIRE_CSS.sub("", chemin.read_text(encoding="utf-8"))))


def aplatir_tokens(noeud, prefixe=""):
    for cle, val in noeud.items():
        if cle.startswith("$"):
            continue
        chemin = f"{prefixe}.{cle}" if prefixe else cle
        if isinstance(val, dict) and "$value" in val:
            yield chemin
        elif isinstance(val, dict):
            yield from aplatir_tokens(val, chemin)


def construire():
    erreurs = []
    composants = {}
    for couche in ("socle", "projet"):
        cat = lire_catalogue(couche)
        css = classes_css(couche)
        for c in sorted(set(cat) - css):
            erreurs.append(f"{c} est dans {couche}/catalogue.md mais absent de {couche}/components.css.")
        for c in sorted(css - set(cat)):
            erreurs.append(f"{c} est dans {couche}/components.css mais n'est décrit dans aucun catalogue.")
        for c, e in cat.items():
            if c in composants:
                erreurs.append(f"{c} est déclaré à la fois dans socle et dans projet.")
                continue
            composants[c] = e

    # Modificateurs : ui-btn--primary appartient à ui-btn
    for c, e in composants.items():
        if "--" in c:
            base = c.split("--", 1)[0]
            e["modifie"] = base
            if base not in composants:
                erreurs.append(f"{c} modifie {base}, qui n'est pas au catalogue.")
            else:
                composants[base].setdefault("modificateurs", []).append(c)

    socle_tokens = json.loads((DS / "socle" / "tokens.json").read_text(encoding="utf-8"))
    ext = socle_tokens.get("$extensions", {})
    tokens = {t: "--" + t.replace(".", "-") for t in aplatir_tokens(socle_tokens)}

    manifest = {
        "$description": "Inventaire généré par scripts/build_manifest.py depuis les catalogues et le CSS de "
                        "design-system/socle/ et design-system/projet/. Ne pas modifier à la main.",
        "socle_version": ext.get("trame.socle", {}).get("version", "?"),
        "composants": dict(sorted(composants.items())),
        "tokens": tokens,
        "tokens_surchargeables": ext.get("trame.surchargeable", []),
        "fichiers_a_lier": [
            "design-system/build/tokens.css",
            "design-system/socle/components.css",
            "design-system/projet/components.css",
        ],
    }
    return manifest, erreurs


def classes_autorisees(racine: Path = RACINE):
    """Classes autorisées, pour le hook : depuis le manifest s'il existe, sinon depuis les catalogues."""
    m = racine / "design-system" / "build" / "manifest.json"
    if m.exists():
        try:
            return set(json.loads(m.read_text(encoding="utf-8"))["composants"])
        except (json.JSONDecodeError, KeyError):
            pass
    res = set()
    for couche in ("socle", "projet"):
        chemin = racine / "design-system" / couche / "catalogue.md"
        if chemin.exists():
            res |= set(re.findall(r"`\.?(ui-[a-z0-9-]+)`", chemin.read_text(encoding="utf-8")))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verifier", action="store_true")
    args = ap.parse_args()
    manifest, erreurs = construire()
    if erreurs:
        print("Catalogues et CSS ne concordent pas :", file=sys.stderr)
        for e in erreurs:
            print("  ✗ " + e, file=sys.stderr)
        sys.exit(1)
    if not args.verifier:
        SORTIE.parent.mkdir(parents=True, exist_ok=True)
        SORTIE.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{len(manifest['composants'])} classes, {len(manifest['tokens'])} tokens → {SORTIE.relative_to(RACINE)}")
    else:
        print(f"✓ Catalogues et CSS concordent ({len(manifest['composants'])} classes).")


if __name__ == "__main__":
    main()
