#!/usr/bin/env python3
"""Note d'écarts : ce que chaque maquette doit au kit, et ce qu'elle a fait à la main.

Pour un dossier de maquettes (une version mockups/vN/ ou mockups/explorations/), écrit
ECARTS.md dans ce dossier, avec pour chaque écran :
- les composants du kit utilisés (Socle et projet) ;
- les éléments faits à la main (ui-gap, avec leur description data-gap) ;
- les classes inconnues de l'inventaire, s'il y en a.

La partie générée se trouve entre deux marqueurs et est remplacée à chaque passage.
Le reste du fichier (doutes, propositions) est écrit par Claude ou par toi et n'est jamais écrasé.

Usage : python3 scripts/ecarts.py [--version N | --explorations] [--stdout]
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
MOCKUPS = RACINE / "mockups"
MANIFEST = RACINE / "design-system" / "build" / "manifest.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verifier_liens  # noqa: E402

DEBUT = "<!-- début : partie générée par scripts/ecarts.py, ne pas modifier -->"
FIN = "<!-- fin de la partie générée -->"
COMMENTAIRE = re.compile(r"<!--.*?-->", re.S)
CLASSES = re.compile(r'class\s*=\s*"([^"]*)"')
GAP = re.compile(r'<[a-z][a-z0-9]*\b[^>]*\bclass\s*=\s*"[^"]*\bui-gap\b[^"]*"[^>]*>', re.I)
DATA_GAP = re.compile(r'data-gap\s*=\s*"([^"]*)"')
FICHIER_ECRAN = re.compile(r"^(UX-\d{2,3})(?:-([a-z]))?-[a-z0-9-]+\.html$")

MANUEL = """
## Doutes et propositions
_Rempli par Claude après chaque maquette, relu par toi. Chaque élément hors kit finit en Q-xx ou en DEC._

| Écran | Écart ou doute | Proposition (composant projet / évolution de Socle / Q-xx) |
|-------|----------------|-------------------------------------------------------------|
"""


def inventaire():
    if not MANIFEST.exists():
        print("design-system/build/manifest.json manque : lance python3 scripts/build_manifest.py", file=sys.stderr)
        sys.exit(1)
    return json.loads(MANIFEST.read_text(encoding="utf-8"))["composants"]


def analyser(dossier: Path):
    composants = inventaire()
    lignes = []
    for f in sorted(dossier.glob("*.html")):
        m = FICHIER_ECRAN.match(f.name)
        if not m:
            continue
        html = COMMENTAIRE.sub("", f.read_text(encoding="utf-8"))
        utilisees = Counter(c for attr in CLASSES.findall(html) for c in attr.split())
        socle = sorted(c for c in utilisees if composants.get(c, {}).get("couche") == "socle")
        projet = sorted(c for c in utilisees if composants.get(c, {}).get("couche") == "projet")
        inconnues = sorted(c for c in utilisees if c not in composants and c != "ui-gap"
                           and not c.startswith("exploration-"))
        gaps = [(DATA_GAP.search(b).group(1).strip() if DATA_GAP.search(b) else "") or "(sans description)"
                for b in GAP.findall(html)]
        lignes.append({"fichier": f.name, "ecran": m.group(1), "variante": m.group(2),
                       "socle": socle, "projet": projet, "gaps": gaps, "inconnues": inconnues})
    return lignes


def rendre(dossier: Path, lignes):
    rel = dossier.relative_to(RACINE).as_posix()
    n_gaps = sum(len(l["gaps"]) for l in lignes)
    out = [DEBUT, f"## Bilan ({rel}/)", "",
           f"{len(lignes)} maquette(s), {n_gaps} élément(s) fait(s) à la main.", "",
           "| Maquette | Composants Socle | Composants projet | Faits à la main (ui-gap) | Classes inconnues |",
           "|----------|------------------|-------------------|--------------------------|-------------------|"]
    for l in lignes:
        out.append("| {} | {} | {} | {} | {} |".format(
            l["fichier"],
            ", ".join(f"`{c}`" for c in l["socle"]) or "—",
            ", ".join(f"`{c}`" for c in l["projet"]) or "—",
            "; ".join(l["gaps"]) or "—",
            ", ".join(f"`{c}`" for c in l["inconnues"]) or "—"))
    out += ["", FIN]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--version", type=int)
    g.add_argument("--explorations", action="store_true")
    ap.add_argument("--stdout", action="store_true", help="Affiche sans écrire ECARTS.md")
    args = ap.parse_args()

    if args.explorations:
        dossier = MOCKUPS / "explorations"
    elif args.version is not None:
        dossier = MOCKUPS / f"v{args.version}"
    else:
        _, dossier = verifier_liens.derniere_version()
        if dossier is None:
            print("Aucune version de maquettes (mockups/v1/…). Précise --explorations.", file=sys.stderr)
            sys.exit(1)
    if not dossier.is_dir():
        print(f"{dossier.relative_to(RACINE)}/ n'existe pas.", file=sys.stderr)
        sys.exit(1)

    genere = rendre(dossier, analyser(dossier))
    if args.stdout:
        print(genere)
        return
    cible = dossier / "ECARTS.md"
    if cible.exists():
        texte = cible.read_text(encoding="utf-8")
        if DEBUT in texte and FIN in texte:
            avant, reste = texte.split(DEBUT, 1)
            _, apres = reste.split(FIN, 1)
            texte = avant + genere + apres
        else:
            texte = genere + "\n" + texte
    else:
        texte = f"# Écarts — {dossier.relative_to(RACINE).as_posix()}/\n\n" + genere + "\n" + MANUEL
    cible.write_text(texte, encoding="utf-8")
    print(f"→ {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
