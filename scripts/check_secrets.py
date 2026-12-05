#!/usr/bin/env python3
"""Fail if common secret material is present in the public repository."""
from __future__ import annotations

import os
import re
from pathlib import Path

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
TEXT_SUFFIXES = {
    ".md", ".yaml", ".yml", ".json", ".js", ".css", ".html", ".py", ".txt",
    ".svg", ".toml", ".ini", ".cfg", ".sh",
}
PATTERNS = {
    "GitHub OAuth token": re.compile(r"\bgho_[A-Za-z0-9]{20,}\b"),
    "GitHub personal token": re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    "GitHub fine-grained token": re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "OpenAI-style key": re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    "Private key block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----"),
}


def main() -> None:
    findings: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES or path.stat().st_size > 2_000_000:
            continue
        text = path.read_text(errors="ignore")
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                findings.append(f"{path.relative_to(ROOT)}: {label}")
    if findings:
        print("Secret-like material found:")
        for finding in findings:
            print(" -", finding)
        raise SystemExit(1)
    print("PASS: no common secret material found in tracked text files.")


if __name__ == "__main__":
    main()
