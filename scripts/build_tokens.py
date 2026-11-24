#!/usr/bin/env python3
"""Génère design-system/build/tokens.css en fusionnant deux couches (format DTCG) :

1. design-system/socle/tokens.json : valeurs de base de Socle, communes à tous les projets ;
2. design-system/projet/tokens.json : charte du projet, qui surcharge certaines de ces valeurs.

Contrôles :
- la charte ne crée pas de token : chaque nom doit exister dans Socle ;
- la charte ne touche qu'aux groupes déclarés surchargeables par Socle
  ($extensions["trame.surchargeable"] : couleurs, polices, arrondis…) ;
- les contrastes déclarés dans $extensions["trame.contrastes"] (Socle, plus ceux du projet)
  respectent leur seuil WCAG, une fois la charte appliquée.

Usage : python3 scripts/build_tokens.py
Code de sortie : 1 si un JSON est invalide, si la charte sort de son rôle ou si un contraste est insuffisant.
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SOCLE = RACINE / "design-system" / "socle" / "tokens.json"
PROJET = RACINE / "design-system" / "projet" / "tokens.json"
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


def charger(chemin: Path, obligatoire=True):
    if not chemin.exists():
        if obligatoire:
            print(f"{chemin.relative_to(RACINE)} manque.", file=sys.stderr)
            sys.exit(1)
        return {}
    try:
        return json.loads(chemin.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{chemin.relative_to(RACINE)} invalide : {e}", file=sys.stderr)
        sys.exit(1)


def main():
    socle = charger(SOCLE)
    projet = charger(PROJET, obligatoire=False)
    ext_socle = socle.get("$extensions", {})
    ext_projet = projet.get("$extensions", {})
    version = ext_socle.get("trame.socle", {}).get("version", "?")
    surchargeables = ext_socle.get("trame.surchargeable", [])

    tokens = aplatir(socle)
    surcharges = aplatir(projet)
    refus = []
    for chemin, (val, _typ) in surcharges.items():
        if chemin not in tokens:
            refus.append(f"{chemin} n'existe pas dans Socle : la charte ne crée pas de token "
                         f"(nom à corriger, ou évolution de Socle à décider).")
        elif not any(chemin == g or chemin.startswith(g + ".") for g in surchargeables):
            refus.append(f"{chemin} n'est pas surchargeable (Socle autorise : {', '.join(surchargeables)}).")
        else:
            tokens[chemin] = (val, tokens[chemin][1])
    if refus:
        print("Charte du projet refusée (design-system/projet/tokens.json) :", file=sys.stderr)
        for r in refus:
            print("  ✗ " + r, file=sys.stderr)
        sys.exit(1)
    for chemin, (val, _) in tokens.items():
        if isinstance(val, str) and ALIAS.match(val) and ALIAS.match(val).group(1) not in tokens:
            print(f"Alias inconnu dans {chemin} : {val}", file=sys.stderr)
            sys.exit(1)

    lignes = [f"/* Généré par scripts/build_tokens.py : Socle {version} + charte du projet "
              f"({len(surcharges)} surcharge(s)). Ne pas modifier à la main. */", ":root {"]
    for chemin, (val, typ) in tokens.items():
        marque = "  /* charte */" if chemin in surcharges else ""
        lignes.append(f"  {nom_css(chemin)}: {valeur_css(val, typ)};{marque}")
    lignes.append("}")
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    SORTIE.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"Socle {version} : {len(tokens)} tokens, dont {len(surcharges)} surchargé(s) par la charte → {SORTIE.relative_to(RACINE)}")
    for chemin in surcharges:
        print(f"  · {chemin} = {valeur_css(*tokens[chemin])}")

    echecs = 0
    paires = ext_socle.get("trame.contrastes", []) + ext_projet.get("trame.contrastes", [])
    for avant, fond, mini in paires:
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
