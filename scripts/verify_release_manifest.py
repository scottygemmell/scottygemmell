#!/usr/bin/env python3
"""Verify the release manifest digests, exact coverage and commit reachability.

The manifest must describe the public tree exactly: a listed file that is
missing, or a present file that is not listed, fails verification.
"""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
SELF = "release-manifest.json"


def actual_files() -> set[str]:
    files = set()
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        name = relative.as_posix()
        if name == SELF:
            continue
        files.add(name)
    return files


def is_git_checkout() -> bool:
    result = subprocess.run(
        ["git", "rev-parse", "--is-inside-work-tree"], cwd=ROOT, capture_output=True, text=True, check=False
    )
    return result.returncode == 0 and result.stdout.strip() == "true"


def main() -> None:
    manifest = json.loads((ROOT / SELF).read_text())
    assert manifest["manifest_version"] == 3, "unsupported manifest version"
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

    declared = set(manifest["files"])
    actual = actual_files()
    unexpected = sorted(actual - declared)
    missing = sorted(declared - actual)
    assert not unexpected, f"files present but unlisted in manifest: {unexpected}"
    assert not missing, f"files listed in manifest but absent: {missing}"

    content_commit = manifest.get("content_commit")
    if content_commit and is_git_checkout():
        for relative in sorted(declared):
            result = subprocess.run(
                ["git", "cat-file", "-e", f"{content_commit}:{relative}"],
                cwd=ROOT,
                capture_output=True,
                check=False,
            )
            assert result.returncode == 0, f"{relative} is not present in content commit {content_commit}"
    elif content_commit:
        print("NOTE: not a git checkout; commit reachability not verified.")

    print("PASS: release manifest digests, exact coverage and content commit.")


if __name__ == "__main__":
    main()
