#!/usr/bin/env python3
"""Maintain and check the approved public-release file manifest.

The manifest is the authoritative allowlist for publication containment. Any
file present in the public repository but absent from `data/public-files.yaml`
is rejected by `scripts/validate_registry.py`. Adding a file therefore requires
a reviewed change to the manifest.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
TARGET = ROOT / "data" / "public-files.yaml"
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
ALWAYS = {"data/public-files.yaml"}


def public_files() -> list[str]:
    files = set(ALWAYS)
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        files.add(relative.as_posix())
    return sorted(files)


def render(files: list[str]) -> str:
    return yaml.safe_dump({"files": files}, sort_keys=False, default_flow_style=False)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = public_files()
    content = render(files)
    if args.check:
        if not TARGET.exists() or TARGET.read_text() != content:
            print("data/public-files.yaml does not match the public tree.")
            print("Run `python3 scripts/build_public_files.py` and review the change.")
            raise SystemExit(1)
        print(f"PASS: public file manifest matches the tree ({len(files)} files).")
    else:
        TARGET.write_text(content)
        print(f"WROTE data/public-files.yaml ({len(files)} files)")


if __name__ == "__main__":
    main()
