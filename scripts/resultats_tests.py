#!/usr/bin/env python3
"""Compte les résultats d'une vague de tests à partir des grilles d'observation.

Lit tests/vague-N/P*.md (une grille par participant, gabarit tests/_grille.md) et les tâches
TA-xx de cadrage/4-valider.md (colonne « Seuil d'acceptation », ex. « 4/5 » ou « 80 % »).
Produit le tableau « Résultats par tâche » à coller dans 4-valider.md : Claude ne compte pas
lui-même, ce script le fait.

Usage : python3 scripts/resultats_tests.py --vague N [--json]
"""
import argparse
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
TESTS = RACINE / "tests"
VALIDER = RACINE / "cadrage" / "4-valider.md"
TA_RE = re.compile(r"^TA-\d{2,3}$")


def lignes_tableau(texte):
    for brut in texte.splitlines():
        s = brut.strip()
        if s.startswith("|") and s.endswith("|"):
            cellules = [c.strip() for c in s.strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in cellules):
                yield cellules


def seuils():
    """{TA-xx: (texte du seuil, Fraction ou None)} depuis 4-valider.md (dernière colonne de la ligne TA)."""
    res = {}
    if not VALIDER.exists():
        return res
    for c in lignes_tableau(VALIDER.read_text(encoding="utf-8")):
        if c and TA_RE.match(c[0]) and len(c) >= 6:
            texte = c[-1]
            m = re.search(r"(\d+)\s*/\s*(\d+)", texte)
            p = re.search(r"(\d+(?:[.,]\d+)?)\s*%", texte)
            frac = None
            if m and int(m.group(2)):
                frac = Fraction(int(m.group(1)), int(m.group(2)))
            elif p:
                frac = Fraction(p.group(1).replace(",", ".")) / 100
            res[c[0]] = (texte, frac)
    return res


def classer(valeur):
    v = valeur.lower()
    if not v:
        return None
    if "aide" in v:
        return "aide"
    if v.startswith("oui") or v.startswith("réussi"):
        return "oui"
    if v.startswith("non") or "échec" in v or "abandon" in v:
        return "non"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vague", type=int, required=True)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    dossier = TESTS / f"vague-{args.vague}"
    grilles = sorted(dossier.glob("P*.md")) if dossier.is_dir() else []
    if not grilles:
        print(f"Aucune grille dans tests/vague-{args.vague}/ (P1.md, P2.md…).", file=sys.stderr)
        sys.exit(1)

    res, anomalies = {}, []
    for g in grilles:
        for c in lignes_tableau(g.read_text(encoding="utf-8")):
            if not c or not TA_RE.match(c[0]):
                continue
            r = res.setdefault(c[0], {"oui": 0, "aide": 0, "non": 0, "vide": []})
            k = classer(c[1] if len(c) > 1 else "")
            if k:
                r[k] += 1
            else:
                r["vide"].append(g.stem)
                if len(c) > 1 and c[1]:
                    anomalies.append(f"{g.name} : {c[0]} « {c[1]} » non reconnu (oui / avec aide / non).")

    sts = seuils()
    lignes = []
    for ta in sorted(res):
        r = res[ta]
        n = r["oui"] + r["aide"] + r["non"]
        texte, frac = sts.get(ta, ("", None))
        if frac is None or n == 0:
            atteint = "à évaluer"
        else:
            atteint = "oui" if Fraction(r["oui"], n) >= frac else "non"
        lignes.append({"tache": ta, "sans_aide": r["oui"], "avec_aide": r["aide"], "echecs": r["non"],
                       "participants": n, "non_renseigne": r["vide"], "seuil": texte or "non défini",
                       "atteint": atteint})
    for ta in sorted(set(sts) - set(res)):
        anomalies.append(f"{ta} n'apparaît dans aucune grille de la vague {args.vague}.")

    if args.json:
        print(json.dumps({"vague": args.vague, "grilles": [g.name for g in grilles], "resultats": lignes,
                          "anomalies": anomalies}, ensure_ascii=False, indent=2))
        return
    print(f"### Résultats par tâche (vague {args.vague}, {len(grilles)} participant(s))\n")
    print("Calculé par `python3 scripts/resultats_tests.py`. Seuil : part des participants qui réussissent sans aide.\n")
    print("| Tâche | Sans aide | Avec aide | Échec | Participants | Seuil | Atteint |")
    print("|-------|-----------|-----------|-------|--------------|-------|---------|")
    for l in lignes:
        print(f"| {l['tache']} | {l['sans_aide']} | {l['avec_aide']} | {l['echecs']} | {l['participants']} | {l['seuil']} | {l['atteint']} |")
    if anomalies or any(l["non_renseigne"] for l in lignes):
        print("\nÀ vérifier :")
        for l in lignes:
            if l["non_renseigne"]:
                print(f"- {l['tache']} : résultat manquant pour {', '.join(l['non_renseigne'])}.")
        for a in anomalies:
            print("- " + a)


if __name__ == "__main__":
    main()
