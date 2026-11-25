#!/usr/bin/env python3
"""Met à jour les outils d'un projet vers une nouvelle version de Trame UX, sans toucher à son contenu.

Remplacé (les outils) : instructions de Claude, phases, commandes, relecteurs, garde-fous,
scripts, gabarits de maquettes et de grilles, README, VERSION, CHANGELOG.
Jamais touché (le contenu) : cadrage/ (documents, décisions, questions, briefs), references/,
mockups/ (versions et explorations), tests/ (grilles remplies), design-system/projet/ (charte),
design-system/socle/ (Socle se met à jour à part), exports/, .claude/settings.local.json.

Les documents de phase ne sont pas écrasés : le script liste les sections et les cases de
définition de fini que la nouvelle version ajoute, pour les reporter (Claude peut le faire).

Usage :
  python3 scripts/mettre_a_jour_trame.py --version v1.1.0              # montre ce qui changerait
  python3 scripts/mettre_a_jour_trame.py --version v1.1.0 --appliquer  # applique
  python3 scripts/mettre_a_jour_trame.py --source /chemin/vers/trame   # depuis une copie locale du kit
"""
import argparse
import filecmp
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DEPOT = "https://github.com/lucas-mk/UX-Framing"

# Outils : remplacés en entier (dossiers) ou fichier par fichier
DOSSIERS_OUTILS = [
    ".claude/agents", ".claude/commands", ".claude/hooks", ".claude/skills",
    ".github", "scripts", "mockups/_gabarit", "mockups/_outils",
]
FICHIERS_OUTILS = [
    "CLAUDE.md", "README.md", "VERSION", "CHANGELOG.md", ".claude/settings.json",
    "tests/_grille.md", "cadrage/briefs/_gabarit.md", "design-system/README.md",
]
# Documents de phase : jamais écrasés, seulement comparés
GABARITS = [
    "cadrage/projet.md", "cadrage/1-cadrer.md", "cadrage/2-comprendre.md", "cadrage/3-concevoir.md",
    "cadrage/4-valider.md", "cadrage/5-livrer.md", "cadrage/decisions.md", "cadrage/questions.md",
]
VERSION_RE = re.compile(r"^v?\d+\.\d+\.\d+$")


def lire_version(dossier: Path):
    f = dossier / "VERSION"
    return f.read_text(encoding="utf-8").strip() if f.exists() else "inconnue (avant 1.0.0)"


def recuperer(version: str) -> Path:
    if not VERSION_RE.match(version):
        sys.exit("Version attendue sous la forme v1.2.3.")
    tag = version if version.startswith("v") else "v" + version
    cible = Path(tempfile.mkdtemp(prefix="trame-")) / "kit"
    r = subprocess.run(["git", "clone", "-q", "--depth", "1", "--branch", tag, "--", DEPOT, str(cible)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Impossible de récupérer {tag} depuis {DEPOT} :\n{r.stderr.strip()}")
    return cible


def fichiers(dossier: Path):
    if not dossier.is_dir():
        return set()
    return {p.relative_to(dossier).as_posix() for p in dossier.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def reperes(chemin: Path):
    """Titres de section et cases de définition de fini d'un document."""
    if not chemin.exists():
        return []
    res = []
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        s = ligne.strip()
        if s.startswith("## ") or s.startswith("### ") or s.startswith("- [ ]") or s.startswith("- [x]"):
            res.append(re.sub(r"^- \[[ x]\]", "- [ ]", s))
    return res


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--version", help="Version du kit à installer, ex. v1.1.0")
    g.add_argument("--source", help="Dossier d'une copie du kit à la version voulue")
    ap.add_argument("--appliquer", action="store_true", help="Applique les changements (sinon : aperçu)")
    args = ap.parse_args()

    source = Path(args.source).resolve() if args.source else recuperer(args.version)
    if not (source / "CLAUDE.md").exists() or not (source / "scripts").is_dir():
        sys.exit(f"{source} ne ressemble pas au kit Trame UX.")
    if source == RACINE:
        sys.exit("La source est le projet lui-même.")

    avant, apres = lire_version(RACINE), lire_version(source)
    print(f"Trame UX : {avant} → {apres}\n")

    ajouts, modifs, suppressions = [], [], []
    for d in DOSSIERS_OUTILS:
        ici, la = fichiers(RACINE / d), fichiers(source / d)
        ajouts += [f"{d}/{f}" for f in sorted(la - ici)]
        suppressions += [f"{d}/{f}" for f in sorted(ici - la)]
        modifs += [f"{d}/{f}" for f in sorted(ici & la)
                   if not filecmp.cmp(RACINE / d / f, source / d / f, shallow=False)]
    for f in FICHIERS_OUTILS:
        a, b = RACINE / f, source / f
        if b.exists() and not a.exists():
            ajouts.append(f)
        elif b.exists() and not filecmp.cmp(a, b, shallow=False):
            modifs.append(f)

    print(f"Outils : {len(modifs)} modifié(s), {len(ajouts)} ajouté(s), {len(suppressions)} supprimé(s)")
    for titre, liste in (("modifié", modifs), ("ajouté", ajouts), ("supprimé", suppressions)):
        for f in liste:
            print(f"  {titre:9} {f}")

    a_reporter = []
    for f in GABARITS:
        manquants = [r for r in reperes(source / f) if r not in reperes(RACINE / f)]
        if manquants:
            a_reporter.append((f, manquants))
    print("\nDocuments de phase (non modifiés) :")
    if not a_reporter:
        print("  rien à reporter.")
    for f, manquants in a_reporter:
        print(f"  {f} — à reporter :")
        for m in manquants:
            print(f"    {m}")

    if not args.appliquer:
        print("\nAperçu seulement. Relance avec --appliquer pour mettre à jour les outils.")
        return

    for d in DOSSIERS_OUTILS:
        if (RACINE / d).exists():
            shutil.rmtree(RACINE / d)
        if (source / d).exists():
            shutil.copytree(source / d, RACINE / d, ignore=shutil.ignore_patterns("__pycache__"))
    for f in FICHIERS_OUTILS:
        if (source / f).exists():
            (RACINE / f).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / f, RACINE / f)

    projet = RACINE / "cadrage" / "projet.md"
    if projet.exists():
        t = projet.read_text(encoding="utf-8")
        ligne = f"| Version de Trame UX | {apres} |"
        if re.search(r"^\| Version de Trame UX \|.*\|$", t, re.M):
            t = re.sub(r"^\| Version de Trame UX \|.*\|$", ligne, t, flags=re.M)
        else:
            t = t.replace("| Échéance connue |", ligne + "\n| Échéance connue |", 1) if "| Échéance connue |" in t else t
        projet.write_text(t, encoding="utf-8")

    for script in ("build_tokens.py", "build_manifest.py"):
        if (RACINE / "scripts" / script).exists():
            subprocess.run([sys.executable, str(RACINE / "scripts" / script)], check=False)

    print(f"\n✓ Outils mis à jour en {apres}. Contenu du projet inchangé.")
    if a_reporter:
        print("Reste à reporter les sections listées ci-dessus dans les documents de phase "
              "(demande à Claude : « reporte les nouveautés de la version dans mes documents »).")
    print("Lis CHANGELOG.md pour le détail de la version.")


if __name__ == "__main__":
    main()
