#!/usr/bin/env python3
"""Hook PostToolUse : régénère build/tokens.css quand les tokens changent, et build/manifest.json
quand un catalogue ou un CSS de composants change (Socle ou projet)."""
import json
import subprocess
import sys
from pathlib import Path

try:
    donnees = json.load(sys.stdin)
except Exception:
    sys.exit(0)
chemin = (donnees.get("tool_input") or {}).get("file_path")
if not chemin:
    sys.exit(0)
p = Path(chemin).resolve()
if p.parent.name not in ("socle", "projet") or p.parent.parent.name != "design-system":
    sys.exit(0)
scripts = p.parent.parent.parent / "scripts"
if p.name == "tokens.json":
    r = subprocess.run([sys.executable, str(scripts / "build_tokens.py")], capture_output=True, text=True)
    if r.returncode != 0:
        print("Build des tokens en échec (JSON, alias, token hors Socle ou contraste insuffisant) :\n" + r.stdout + r.stderr, file=sys.stderr)
        sys.exit(2)
if p.name in ("tokens.json", "catalogue.md", "components.css"):
    r = subprocess.run([sys.executable, str(scripts / "build_manifest.py")], capture_output=True, text=True)
    if r.returncode != 0:
        print("Inventaire des composants en échec :\n" + r.stdout + r.stderr, file=sys.stderr)
        sys.exit(2)
sys.exit(0)
