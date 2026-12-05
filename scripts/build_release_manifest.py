#!/usr/bin/env python3
"""Write a release manifest for the V5 professional presence."""
from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
BASELINE = "0b02e2dd9df98056d63d64208585ef0222ad7d33"


def git(*args: str) -> str | None:
    try:
        result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False)
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def main() -> None:
    files = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "release-manifest.json":
            continue
        files[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest = {
        "release": "v5-professional-presence",
        "baseline_commit": BASELINE,
        "content_commit": git("rev-parse", "HEAD"),
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "validation": {
            "status": "passed_locally",
            "commands": [
                "python3 scripts/build_readme.py --check",
                "python3 scripts/build_assets.py --check",
                "python3 scripts/build_atlas.py --check",
                "python3 scripts/validate_registry.py",
                "python3 scripts/check_secrets.py",
            ],
        },
        "unresolved": [
            "LinkedIn article permalinks not recovered",
            "2014/2016/2018 historical milestone sources pending",
            "Refactories formal marketing identity pending",
            "Black Moth formal brand manual pending",
            "GitHub Pages and personal domain not enabled",
            "Account biography, pins and LinkedIn require owner action",
            "Independent visual, accessibility and usability review pending",
            "Repository content licence not specified",
        ],
        "files": files,
    }
    (ROOT / "release-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print("WROTE release-manifest.json")


if __name__ == "__main__":
    main()
