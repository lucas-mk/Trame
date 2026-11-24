#!/usr/bin/env python3
"""Hook PreToolUse : protège les documents de cadrage validés.

Règles :
- Un document `cadrage/*.md` dont l'en-tête contient `statut: validé` ne peut pas être modifié,
  sauf pour passer à `statut: réouvert` si `decisions.md` contient une ligne
  « Réouverture » qui cite ce fichier.
- Passer un document à `statut: validé` exige une ligne « Validation » qui cite ce fichier
  dans `decisions.md`.
- Socle (`design-system/socle/`) ne se modifie pas dans un projet : la charte va dans
  `design-system/projet/tokens.json`, un composant propre au projet dans `design-system/projet/`.
Code de sortie 2 = action bloquée, le message est renvoyé à Claude.
"""
import json
import re
import sys
from pathlib import Path

STATUT_RE = re.compile(r"^statut:\s*(\S+)", re.MULTILINE)


def statut(texte: str):
    if not texte.startswith("---"):
        return None
    fin = texte.find("\n---", 3)
    entete = texte[: fin if fin != -1 else len(texte)]
    m = STATUT_RE.search(entete)
    return m.group(1).strip().lower() if m else None


def dec_mentionne(racine: Path, mot: str, nom: str) -> bool:
    dec = racine / "cadrage" / "decisions.md"
    if not dec.exists():
        return False
    for ligne in dec.read_text(encoding="utf-8").splitlines():
        if ligne.lstrip().startswith("| DEC-") and mot.lower() in ligne.lower() and nom in ligne:
            return True
    return False


def nouveau_contenu(outil: str, entree: dict, ancien: str):
    if outil == "Write":
        return entree.get("content", "")
    edits = entree.get("edits") if outil == "MultiEdit" else [entree]
    texte = ancien
    for e in edits or []:
        old, new = e.get("old_string", ""), e.get("new_string", "")
        if e.get("replace_all"):
            texte = texte.replace(old, new)
        else:
            texte = texte.replace(old, new, 1)
    return texte


def bloquer(msg: str):
    print(msg, file=sys.stderr)
    sys.exit(2)


def main():
    try:
        donnees = json.load(sys.stdin)
    except Exception:
        sys.exit(0)
    outil = donnees.get("tool_name", "")
    entree = donnees.get("tool_input", {}) or {}
    chemin = entree.get("file_path")
    if not chemin:
        sys.exit(0)
    p = Path(chemin).resolve()
    racine = Path(donnees.get("cwd") or ".").resolve()
    # Remonte jusqu'à la racine du projet (dossier contenant cadrage/)
    for parent in [p.parent, *p.parents]:
        if (parent / "cadrage").is_dir():
            racine = parent
            break
    try:
        rel = p.relative_to(racine)
    except ValueError:
        sys.exit(0)
    if rel.parts[:2] == ("design-system", "socle"):
        bloquer(
            f"{rel} fait partie de Socle, commun à tous les projets : il ne se modifie pas ici. "
            "Apparence (couleurs, polices, arrondis, ombres, espacements) : design-system/projet/tokens.json via /kit-ui. "
            "Composant propre au projet : Q-xx, puis DEC « composant projet » et design-system/projet/. "
            "Évolution utile à tous : la noter (DEC « évolution de Socle ») pour la faire dans la source de Socle."
        )
    if rel.parts[:1] != ("cadrage",) or p.suffix != ".md" or p.name == "decisions.md":
        sys.exit(0)

    ancien = p.read_text(encoding="utf-8") if p.exists() else ""
    avant = statut(ancien)
    apres_texte = nouveau_contenu(outil, entree, ancien)
    apres = statut(apres_texte)

    if avant == "validé":
        transition = ancien.replace("statut: validé", "statut: réouvert", 1)
        if apres == "réouvert" and apres_texte == transition:
            if dec_mentionne(racine, "Réouverture", p.name):
                sys.exit(0)
            bloquer(
                f"{rel} est validé. Ajoute d'abord dans cadrage/decisions.md une DEC "
                f"« Réouverture de {p.name} » (avec mon accord), puis passe le statut à réouvert."
            )
        bloquer(
            f"{rel} est validé : modification refusée. Propose le changement, attends l'accord, "
            f"ajoute une DEC « Réouverture de {p.name} », passe le statut à « réouvert » "
            f"(seule modification autorisée), puis fais tes changements."
        )

    if apres == "validé" and avant != "validé":
        if not dec_mentionne(racine, "Validation", p.name):
            bloquer(
                f"Passer {rel} à validé exige une DEC « Validation de {p.name} » dans "
                f"cadrage/decisions.md (date, décideur). Seul le ou la responsable valide."
            )
    sys.exit(0)


if __name__ == "__main__":
    main()
