#!/usr/bin/env python3
"""Contrôle de traçabilité du cadrage.

Convention unique : un ID est DÉFINI dans la 1re colonne d'un tableau de son document de phase
(voir DEFINITIONS). Partout ailleurs, c'est une RÉFÉRENCE. Les IDs d'une même ligne sont liés.

Usage : python3 scripts/trace.py [--phase N] [--json]
Code de sortie : 1 s'il y a des erreurs, 0 sinon.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CADRAGE = RACINE / "cadrage"
MOCKUPS = RACINE / "mockups"

ID_RE = re.compile(r"\b(BN|KPI|PR|JR|NFR|UX|HY|WP|RK|DEC|Q)-(\d{2,3})\b")
PRIORITE_RE = re.compile(r"\b(must|should|could|won'?t)\b", re.I)

# Document où chaque type d'ID est défini.
DEFINITIONS = {
    "KPI": {"1-cadrer.md"},
    "BN": {"1-cadrer.md"},
    "PR": {"2-comprendre.md"},
    "JR": {"2-comprendre.md", "3-concevoir.md"},
    "NFR": {"2-comprendre.md"},
    "UX": {"3-concevoir.md"},
    "HY": {"3-concevoir.md"},
    "WP": {"3-concevoir.md"},
    "RK": {"4-valider.md"},
    "DEC": {"decisions.md"},
    "Q": {"questions.md"},
}
CATEGORIES_NFR = ["accessibilit", "sécurité", "donnée", "performance", "appareil", "langue", "hébergement"]
CATEGORIES_NFR_S = ["accessibilit", "sécurité", "donnée"]


class Ligne:
    def __init__(self, fichier, numero, cellules, texte):
        self.fichier, self.numero, self.cellules, self.texte = fichier, numero, cellules, texte
        self.ids = ["%s-%s" % m for m in ID_RE.findall(texte)]

    @property
    def lieu(self):
        return f"{self.fichier}:{self.numero}"


def lire_tableaux(chemin: Path):
    lignes = []
    for i, brut in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
        s = brut.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cellules = [c.strip() for c in s.strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cellules):
            continue  # ligne de séparation
        lignes.append(Ligne(chemin.relative_to(RACINE).as_posix(), i, cellules, s))
    return lignes


def entete(chemin: Path):
    t = chemin.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---", t, re.S)
    res = {}
    if m:
        for l in m.group(1).splitlines():
            if ":" in l:
                k, v = l.split(":", 1)
                res[k.strip()] = v.strip()
    return res


def cases(chemin: Path):
    t = chemin.read_text(encoding="utf-8")
    bloc = t.split("## Définition de fini", 1)[-1] if "## Définition de fini" in t else ""
    return len(re.findall(r"- \[x\]", bloc, re.I)), len(re.findall(r"- \[[ xX]\]", bloc))


def taille_projet():
    p = CADRAGE / "projet.md"
    if p.exists():
        for l in lire_tableaux(p):
            if l.cellules and l.cellules[0].lower() == "taille" and len(l.cellules) > 1:
                v = l.cellules[1].strip().upper()
                if v in {"S", "M", "L"}:
                    return v
    return "M"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", type=int, default=None, help="Contrôler jusqu'à cette phase (défaut : phase en cours de projet.md, ou 5)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    erreurs, alertes = [], []
    defs = {}                       # id -> Ligne de définition
    liens = defaultdict(set)        # id -> ids liés
    lignes_par_fichier = {}
    refs = defaultdict(list)        # id -> lieux de mention

    fichiers = sorted(CADRAGE.rglob("*.md"))
    for f in fichiers:
        if f.name.startswith("_"):
            continue
        lignes = lire_tableaux(f)
        lignes_par_fichier[f.name] = lignes
        for l in lignes:
            premier = l.cellules[0] if l.cellules else ""
            m = ID_RE.fullmatch(premier)
            if m and f.name in DEFINITIONS.get(m.group(1), set()):
                if premier in defs:
                    erreurs.append(f"{premier} défini deux fois ({defs[premier].lieu} et {l.lieu}).")
                else:
                    defs[premier] = l
            for a in l.ids:
                liens[a].update(x for x in l.ids if x != a)
        texte = f.read_text(encoding="utf-8")
        for m in ID_RE.finditer(texte):
            refs[m.group(0)].append(f.relative_to(RACINE).as_posix())

    for i, lieux in sorted(refs.items()):
        if i not in defs:
            erreurs.append(f"{i} est cité ({', '.join(sorted(set(lieux)))}) mais jamais défini.")

    taille = taille_projet()
    phase = args.phase
    if phase is None:
        phase = 5
        p = CADRAGE / "projet.md"
        if p.exists():
            for l in lire_tableaux(p):
                if l.cellules and l.cellules[0].lower() == "phase en cours" and len(l.cellules) > 1 and l.cellules[1].isdigit():
                    phase = int(l.cellules[1])

    def de_type(t):
        return sorted(i for i in defs if i.startswith(t + "-"))

    def lies(i, t):
        return sorted(x for x in liens[i] if x.startswith(t + "-"))

    # Phase 1
    if phase >= 1:
        if not de_type("KPI"):
            erreurs.append("Aucun KPI défini (1-cadrer.md).")
        if not de_type("BN"):
            erreurs.append("Aucun besoin BN défini (1-cadrer.md).")
        for b in de_type("BN"):
            if not PRIORITE_RE.search(defs[b].texte):
                erreurs.append(f"{b} n'a pas de priorité Must/Should/Could/Won't.")
            if not lies(b, "KPI"):
                alertes.append(f"{b} n'est lié à aucun KPI.")
        musts = [b for b in de_type("BN") if re.search(r"\bmust\b", defs[b].texte, re.I)]
        if de_type("BN") and len(musts) / len(de_type("BN")) > 0.6:
            alertes.append(f"{len(musts)}/{len(de_type('BN'))} besoins en Must : priorisation à revoir.")

    # Phase 2
    if phase >= 2:
        if not de_type("PR"):
            erreurs.append("Aucun profil PR défini (2-comprendre.md).")
        for j in de_type("JR"):
            if not lies(j, "PR"):
                erreurs.append(f"{j} n'est lié à aucun profil PR.")
        for p in de_type("PR"):
            if not any(p in liens[j] for j in de_type("JR")):
                alertes.append(f"{p} n'a aucun parcours JR.")
        texte_nfr = " ".join(defs[n].texte.lower() for n in de_type("NFR"))
        cats = CATEGORIES_NFR_S if taille == "S" else CATEGORIES_NFR
        manquantes = [c for c in cats if c not in texte_nfr]
        if manquantes:
            alertes.append("Catégories NFR non couvertes : " + ", ".join(manquantes) + " (ou créer une Q).")

    # Phase 3
    if phase >= 3:
        wps = de_type("WP")
        if not wps:
            erreurs.append("Aucun lot WP défini (3-concevoir.md).")
        for b in de_type("BN"):
            if re.search(r"\bmust\b", defs[b].texte, re.I) and not lies(b, "WP"):
                erreurs.append(f"{b} (Must) n'est couvert par aucun lot WP.")
        for w in wps:
            if not lies(w, "BN"):
                erreurs.append(f"{w} ne référence aucun besoin BN.")
            if not lies(w, "PR"):
                erreurs.append(f"{w} ne référence aucun profil PR.")
            if not (lies(w, "JR") or lies(w, "UX")):
                erreurs.append(f"{w} ne référence aucun parcours JR ni écran UX.")
        for u in de_type("UX"):
            if not lies(u, "JR"):
                erreurs.append(f"{u} n'est rattaché à aucun parcours JR.")
            if not list(MOCKUPS.glob(f"{u}-*.html")) and not list(MOCKUPS.glob(f"{u}.html")):
                (alertes if taille == "S" else erreurs).append(f"{u} n'a pas de maquette mockups/{u}-*.html.")
            parcours = set(lies(u, "JR"))
            if not any(u in liens[w] or parcours & liens[w] for w in wps):
                alertes.append(f"{u} n'appartient à aucun lot WP.")

    # Phase 4
    if phase >= 4:
        lignes4 = lignes_par_fichier.get("4-valider.md", [])
        for h in de_type("HY"):
            ok = any(l.cellules[0] == h and re.search(r"confirm|rejet|non concluant", l.texte, re.I) for l in lignes4)
            if not ok:
                (alertes if taille == "S" else erreurs).append(f"{h} n'a pas de résultat dans 4-valider.md.")
        for w in de_type("WP"):
            ok = any(l.cellules[0] == w and len(l.cellules) > 2 and re.search(r"\d", l.cellules[1]) for l in lignes4)
            if not ok:
                erreurs.append(f"{w} n'a pas de fourchette d'estimation dans 4-valider.md.")
        for r in de_type("RK"):
            if len(defs[r].cellules) < 6 or not defs[r].cellules[5]:
                alertes.append(f"{r} n'a pas de responsable.")

    # Questions bloquantes (toujours)
    for q in de_type("Q"):
        t = defs[q].texte.lower()
        c = [x.lower() for x in defs[q].cellules]
        bloquante = len(c) > 5 and c[5].startswith("oui")
        ouverte = len(c) > 6 and c[6].startswith("ouverte")
        if bloquante and ouverte:
            (erreurs if phase >= 4 else alertes).append(f"{q} bloquante encore ouverte.")

    # Phase 5
    if phase >= 5:
        for w in de_type("WP"):
            if not (CADRAGE / "briefs" / f"{w}.md").exists():
                alertes.append(f"{w} n'a pas de brief cadrage/briefs/{w}.md.")
        lignes5 = lignes_par_fichier.get("5-livrer.md", [])
        for k in de_type("KPI"):
            if not any(l.cellules[0] == k for l in lignes5):
                alertes.append(f"{k} n'a pas de dispositif de mesure dans 5-livrer.md.")

    # Définitions de fini
    etat = []
    for f in fichiers:
        e = entete(f)
        if "phase" in e:
            fait, total = cases(f)
            etat.append({"fichier": f.name, "statut": e.get("statut", "?"), "fini": f"{fait}/{total}"})

    compte = {t: len(de_type(t)) for t in DEFINITIONS}
    if args.json:
        print(json.dumps({"taille": taille, "phase": phase, "ids": compte, "documents": etat,
                          "erreurs": erreurs, "alertes": alertes}, ensure_ascii=False, indent=2))
    else:
        print(f"Trace — taille {taille}, contrôle jusqu'à la phase {phase}")
        print("IDs : " + ", ".join(f"{t} {n}" for t, n in compte.items() if n))
        for d in etat:
            print(f"  {d['fichier']:<18} statut {d['statut']:<10} définition de fini {d['fini']}")
        print(f"\nErreurs ({len(erreurs)})")
        for e in erreurs:
            print("  ✗ " + e)
        print(f"\nAlertes ({len(alertes)})")
        for a in alertes:
            print("  ! " + a)
        if not erreurs:
            print("\n✓ Aucune erreur.")
    sys.exit(1 if erreurs else 0)


if __name__ == "__main__":
    main()
