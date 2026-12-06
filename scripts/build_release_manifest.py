#!/usr/bin/env python3
"""Run the V6 validation suite and write a manifest backed by execution results."""
from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
BASELINE = "0b02e2dd9df98056d63d64208585ef0222ad7d33"
COMMANDS = [
    ("Public file manifest", [sys.executable, "scripts/build_public_files.py", "--check"]),
    ("README reproducibility", [sys.executable, "scripts/build_readme.py", "--check"]),
    ("Asset reproducibility", [sys.executable, "scripts/build_assets.py", "--check"]),
    ("Chronology reproducibility", [sys.executable, "scripts/build_chronology.py", "--check"]),
    ("Atlas reproducibility", [sys.executable, "scripts/build_atlas.py", "--check"]),
    ("Registry and containment", [sys.executable, "scripts/validate_registry.py"]),
    ("Secret scan", [sys.executable, "scripts/check_secrets.py"]),
    ("Rendered acceptance", [sys.executable, "scripts/browser_acceptance.py"]),
]


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def git(*args: str) -> str | None:
    try:
        result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False)
    except OSError:
        return None
    return result.stdout.strip() if result.returncode == 0 else None


def main() -> None:
    results = []
    passed = True
    for label, command in COMMANDS:
        started = time.monotonic()
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
        duration_ms = int((time.monotonic() - started) * 1000)
        ok = result.returncode == 0
        passed = passed and ok
        results.append({
            "label": label,
            "command": " ".join(command),
            "exit_code": result.returncode,
            "status": "passed" if ok else "failed",
            "duration_ms": duration_ms,
            "stdout_sha256": digest(result.stdout),
            "stderr_sha256": digest(result.stderr),
            "stdout_tail": result.stdout[-1200:],
            "stderr_tail": result.stderr[-1200:],
        })
        print(f"{'PASS' if ok else 'FAIL'}: {label}")

    files = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name == "release-manifest.json":
            continue
        files[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()

    try:
        pyyaml_version = yaml.__version__
    except AttributeError:
        pyyaml_version = "unknown"

    manifest = {
        "manifest_version": 3,
        "release": "v9-presentation-correction",
        "baseline_commit": BASELINE,
        "content_commit": git("rev-parse", "HEAD"),
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "ci_run_id": os.environ.get("GITHUB_RUN_ID"),
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "pyyaml": pyyaml_version,
        },
        "validation": {
            "status": "passed" if passed else "failed",
            "commands": results,
        },
        "unresolved": [
            "Refactories formal marketing identity pending",
            "Black Moth formal brand manual pending",
            "Personal domain not selected",
            "Account biography, pins and LinkedIn require owner action",
            "Independent visual, accessibility and usability review pending",
            "Repository content licence not specified",
            "Assistive-technology testing pending",
        ],
        "files": files,
    }
    (ROOT / "release-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"WROTE release-manifest.json ({manifest['validation']['status']})")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
