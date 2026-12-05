#!/usr/bin/env python3
"""Build the static atlas data module from data/atlas.yaml."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = yaml.safe_load((ROOT / "data" / "atlas.yaml").read_text())


def validate() -> None:
    nodes = {node["id"]: node for node in DATA["nodes"]}
    required = (
        "id", "name", "ecosystem", "discipline", "description", "problem_solved",
        "maturity", "evidence_ids", "public_documentation", "relationships",
    )
    for node in DATA["nodes"]:
        for key in required:
            assert key in node, f"{node.get('id')} missing {key}"
        for relationship in node["relationships"]:
            assert relationship["target"] in nodes, f"{node['id']} links to unknown {relationship['target']}"
            assert relationship["semantics"], f"{node['id']} relationship lacks semantics"
    for mode, ids in DATA["mode_nodes"].items():
        assert mode in {m["id"] for m in DATA["modes"]}, mode
        for node_id in ids:
            assert node_id in nodes, f"{mode} references unknown {node_id}"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    validate()
    content = "window.ATLAS_DATA = " + json.dumps(DATA, indent=2, ensure_ascii=False) + ";\n"
    target = ROOT / "atlas" / "atlas-data.js"
    if args.check:
        if not target.exists() or target.read_text() != content:
            print("atlas-data.js is not reproducible from data/atlas.yaml")
            raise SystemExit(1)
        print("atlas-data.js is reproducible.")
    else:
        target.write_text(content)
        print("WROTE atlas/atlas-data.js")


if __name__ == "__main__":
    main()
