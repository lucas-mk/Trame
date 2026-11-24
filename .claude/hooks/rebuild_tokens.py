#!/usr/bin/env python3
"""Hook PostToolUse : régénère build/tokens.css quand les tokens de Socle ou de la charte du projet changent."""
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
if p.name != "tokens.json" or p.parent.name not in ("socle", "projet") or p.parent.parent.name != "design-system":
    sys.exit(0)
script = p.parent.parent.parent / "scripts" / "build_tokens.py"
r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
if r.returncode != 0:
    print("Build des tokens en échec (JSON, alias, token hors Socle ou contraste insuffisant) :\n" + r.stdout + r.stderr, file=sys.stderr)
    sys.exit(2)
sys.exit(0)
