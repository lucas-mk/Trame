#!/usr/bin/env python3
"""Génère design-system/build/tokens.css depuis design-system/tokens.json (format DTCG)
et vérifie les contrastes déclarés dans $extensions["trame.contrastes"] (WCAG 2.x).

Usage : python3 scripts/build_tokens.py
Code de sortie : 1 si le JSON est invalide ou si un contraste est insuffisant.
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOURCE = RACINE / "design-system" / "tokens.json"
SORTIE = RACINE / "design-system" / "build" / "tokens.css"
ALIAS = re.compile(r"^\{([^}]+)\}$")


def aplatir(noeud, chemin=(), type_herite=None, res=None):
    res = {} if res is None else res
    type_courant = noeud.get("$type", type_herite)
    if "$value" in noeud:
        res[".".join(chemin)] = (noeud["$value"], type_courant)
        return res
    for cle, val in noeud.items():
        if cle.startswith("$") or not isinstance(val, dict):
            continue
        aplatir(val, chemin + (cle,), type_courant, res)
    return res


def nom_css(chemin: str) -> str:
    return "--" + chemin.replace(".", "-")


def valeur_css(val, typ):
    if isinstance(val, str):
        m = ALIAS.match(val)
        if m:
            return f"var({nom_css(m.group(1))})"
        return val
    if typ == "fontFamily" and isinstance(val, list):
        return ", ".join(f'"{f}"' if " " in f else f for f in val)
    if isinstance(val, dict) and "value" in val and "unit" in val:  # dimension DTCG 2025
        return f"{val['value']}{val['unit']}"
    return str(val)


def resoudre(chemin, tokens, vus=()):
    val, _ = tokens[chemin]
    if isinstance(val, str):
        m = ALIAS.match(val)
        if m:
            if m.group(1) in vus:
                raise ValueError(f"alias circulaire : {chemin}")
            return resoudre(m.group(1), tokens, vus + (chemin,))
    return val


def luminance(hexa: str) -> float:
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    canaux = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canaux]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contraste(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    try:
        donnees = json.loads(SOURCE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"tokens.json invalide : {e}", file=sys.stderr)
        sys.exit(1)

    tokens = aplatir(donnees)
    for chemin, (val, _) in tokens.items():
        if isinstance(val, str) and ALIAS.match(val) and ALIAS.match(val).group(1) not in tokens:
            print(f"Alias inconnu dans {chemin} : {val}", file=sys.stderr)
            sys.exit(1)

    lignes = ["/* Généré par scripts/build_tokens.py depuis tokens.json — ne pas modifier à la main. */", ":root {"]
    for chemin, (val, typ) in tokens.items():
        lignes.append(f"  {nom_css(chemin)}: {valeur_css(val, typ)};")
    lignes.append("}")
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{len(tokens)} tokens → {SORTIE.relative_to(RACINE)}")

    echecs = 0
    for avant, fond, mini in donnees.get("$extensions", {}).get("trame.contrastes", []):
        try:
            r = contraste(resoudre(avant, tokens), resoudre(fond, tokens))
        except (KeyError, ValueError) as e:
            print(f"  ✗ contraste {avant} / {fond} : {e}", file=sys.stderr)
            echecs += 1
            continue
        ok = r >= mini
        echecs += not ok
        print(f"  {'✓' if ok else '✗'} {avant} sur {fond} : {r:.2f}:1 (min {mini})")
    if echecs:
        print(f"{echecs} contraste(s) insuffisant(s).", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
