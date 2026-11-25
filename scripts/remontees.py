#!/usr/bin/env python3
"""Rassemble les candidats au retour d'expérience d'un projet : ce qui pourrait remonter
vers Socle (composants) ou vers Trame UX (la méthode et ses outils).

Sources lues, sans rien modifier :
- mockups/**/ECARTS.md : éléments faits à la main (ui-gap) et « Doutes et propositions » ;
- design-system/projet/catalogue.md : composants propres au projet ;
- cadrage/decisions.md : décisions « évolution de Socle », « composant projet », réouvertures,
  décisions « itérer » ;
- cadrage/questions.md : questions encore ouvertes.

Produit une liste à trier avec toi : rien ne remonte sans décision.

Usage : python3 scripts/remontees.py
"""
import re
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DEBUT, FIN = "<!-- début : partie générée", "<!-- fin de la partie générée -->"


def lignes_tableau(texte):
    for brut in texte.splitlines():
        s = brut.strip()
        if s.startswith("|") and s.endswith("|"):
            c = [x.strip() for x in s.strip("|").split("|")]
            if not all(set(x) <= set("-: ") for x in c):
                yield c


def main():
    socle, trame = [], []

    # 1. Notes d'écarts
    for f in sorted((RACINE / "mockups").rglob("ECARTS.md")) if (RACINE / "mockups").is_dir() else []:
        rel = f.relative_to(RACINE).as_posix()
        texte = f.read_text(encoding="utf-8")
        genere, manuel = "", texte
        if DEBUT in texte and FIN in texte:
            avant, reste = texte.split(DEBUT, 1)
            genere, apres = reste.split(FIN, 1)
            manuel = avant + apres
        for c in lignes_tableau(genere):
            if len(c) >= 4 and c[0].endswith(".html") and c[3] not in ("—", ""):
                for gap in c[3].split(";"):
                    socle.append((gap.strip(), f"{rel} ({c[0]})", "élément fait à la main"))
        for c in lignes_tableau(manuel):
            if len(c) >= 3 and c[0].lower() not in ("écran", "") and c[1]:
                socle.append((c[1], f"{rel} ({c[0]})", f"proposition : {c[2]}" if c[2] else "doute"))

    # 2. Composants du projet
    cat = RACINE / "design-system" / "projet" / "catalogue.md"
    if cat.exists():
        for c in lignes_tableau(cat.read_text(encoding="utf-8")):
            if c and re.match(r"^`?\.?ui-[a-z0-9-]+`?$", c[0]):
                remonter = c[4] if len(c) > 4 else ""
                socle.append((c[0].strip("`"), "design-system/projet/catalogue.md",
                              f"composant projet{', à remonter : ' + remonter if remonter else ''}"))

    # 3. Décisions et questions
    dec = RACINE / "cadrage" / "decisions.md"
    if dec.exists():
        for c in lignes_tableau(dec.read_text(encoding="utf-8")):
            if not c or not re.match(r"^DEC-\d+", c[0]):
                continue
            ligne = " ".join(c)
            resume = next((x for x in c[1:] if len(x) > 12), ligne)[:120]
            if re.search(r"évolution de socle", ligne, re.I):
                socle.append((resume, c[0], "décision « évolution de Socle »"))
            elif re.search(r"composant projet", ligne, re.I):
                socle.append((resume, c[0], "décision « composant projet »"))
            if re.search(r"réouverture", ligne, re.I):
                trame.append((resume, c[0], "document rouvert : étape ou question manquante dans la phase ?"))
            if re.search(r"\bitérer\b", ligne, re.I):
                trame.append((resume, c[0], "vague « itérer » : qu'est-ce qui aurait pu être vu plus tôt ?"))
    q = RACINE / "cadrage" / "questions.md"
    if q.exists():
        ouvertes = [c for c in lignes_tableau(q.read_text(encoding="utf-8"))
                    if c and re.match(r"^Q-\d+", c[0]) and not re.search(r"répondu|close|fermé|traité", " ".join(c), re.I)]
        if ouvertes:
            trame.append((f"{len(ouvertes)} question(s) encore ouverte(s) en fin de projet", "cadrage/questions.md",
                          "une question récurrente mériterait-elle d'être posée dès une phase ?"))

    print("## Candidats au retour d'expérience\n")
    print("Liste produite par `python3 scripts/remontees.py`. Rien ne remonte sans décision.\n")
    print("### Vers Socle (composants)\n")
    if socle:
        print("| Élément | Source | Nature |")
        print("|---------|--------|--------|")
        for e, s, n in socle:
            print(f"| {e} | {s} | {n} |")
    else:
        print("Aucun : le projet n'a rien fait hors de Socle.")
    print("\n### Vers Trame UX (méthode et outils)\n")
    if trame:
        print("| Signal | Source | Question à se poser |")
        print("|--------|--------|---------------------|")
        for e, s, n in trame:
            print(f"| {e} | {s} | {n} |")
    else:
        print("Aucun signal automatique. Pense quand même à ce qui t'a ralenti ou manqué.")


if __name__ == "__main__":
    main()
