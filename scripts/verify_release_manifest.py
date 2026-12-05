#!/usr/bin/env python3
"""Verify the release manifest digests, execution evidence and commit reachability."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}


def main() -> None:
    manifest = json.loads((ROOT / "release-manifest.json").read_text())
    assert manifest["manifest_version"] == 2
    validation = manifest["validation"]
    assert validation["status"] == "passed", "manifest does not record a passed validation"
    assert validation["commands"], "manifest has no command execution records"
    for result in validation["commands"]:
        assert result["exit_code"] == 0, f"{result['label']} did not pass"
        assert result["status"] == "passed"
    for relative, expected in manifest["files"].items():
        path = ROOT / relative
        assert path.exists(), f"missing file in manifest: {relative}"
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == expected, f"digest mismatch: {relative}"
    content_commit = manifest.get("content_commit")
    if content_commit:
        result = subprocess.run(
            ["git", "cat-file", "-e", content_commit], cwd=ROOT, capture_output=True, check=False
        )
        assert result.returncode == 0, f"content commit not reachable: {content_commit}"
    print("PASS: release manifest digests, execution evidence and content commit.")


if __name__ == "__main__":
    main()
