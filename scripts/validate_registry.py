#!/usr/bin/env python3
"""Validate the V5 evidence registry, generated README and architecture assets."""
from __future__ import annotations

import argparse
import json
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SVG_NS = "{http://www.w3.org/2000/svg}"


def load(name: str):
    return yaml.safe_load((DATA / name).read_text())


def validate_registry() -> dict:
    identity = load("identity.yaml")
    achievements = load("achievements.yaml")["achievements"]
    capabilities = load("capabilities.yaml")
    projects = load("projects.yaml")["projects"]
    publications = load("publications.yaml")["publications"]
    tokens = load("brand-tokens.yaml")
    sources = {s["id"]: s for s in load("sources.yaml")["sources"]}

    for key in ("name", "roles", "tagline", "summary", "links", "location"):
        assert key in identity, f"identity missing {key}"
    assert identity["links"]["linkedin"].startswith("https://")

    for achievement in achievements:
        for key in ("id", "title", "period", "organisation", "contribution", "outcome", "evidence", "publication_status"):
            assert key in achievement, f"{achievement.get('id')} missing {key}"
        if achievement["publication_status"] == "approved":
            assert achievement["last_verified"], f"{achievement['id']} approved without last_verified"
            assert achievement["evidence"], f"{achievement['id']} approved without evidence"
        for item in achievement["evidence"]:
            assert item["source_id"] in sources, f"{achievement['id']} references unknown {item['source_id']}"

    for source in sources.values():
        for key in ("id", "title", "url", "publisher", "classification", "checked", "access"):
            assert key in source, f"{source.get('id')} missing {key}"
        assert source["classification"] in {
            "independently_documented", "commercially_demonstrated", "publicly_demonstrated",
            "engineering_verified", "self_reported", "research", "planned",
        }, source["classification"]

    for publication in publications:
        assert publication["canonical_url"] is None or publication["canonical_url"].startswith("https://")
        if publication["status"] == "verified":
            assert publication["canonical_url"], publication["id"]

    for project in projects:
        for key in ("id", "name", "category", "status", "summary", "evidence"):
            assert key in project, f"{project.get('id')} missing {key}"
        for source_id in project["evidence"]:
            assert source_id in sources, f"{project['id']} references unknown {source_id}"

    for discipline in capabilities["disciplines"]:
        for key in ("id", "number", "name", "purpose", "ecosystems", "evidence"):
            assert key in discipline, f"{discipline.get('id')} missing {key}"
        for source_id in discipline["evidence"]:
            assert source_id in sources, f"{discipline['id']} references unknown {source_id}"

    for group in tokens.values():
        if not isinstance(group, dict):
            continue
        for value in group.values():
            if isinstance(value, str) and value.startswith("#"):
                assert re.fullmatch(r"#[0-9A-Fa-f]{6}", value), value

    return {
        "identity": identity,
        "achievements": achievements,
        "capabilities": capabilities,
        "projects": projects,
        "publications": publications,
        "sources": sources,
    }


def validate_readme(registry: dict) -> None:
    readme = (ROOT / "README.md").read_text()
    assert len(re.findall(r"^# ", readme, re.M)) == 1
    for heading in (
        "Selected achievements", "Engineering Systems Atlas", "Current engineering",
        "Research and writing", "Selected demonstrations", "Collaboration",
    ):
        assert f"## {heading}" in readme, f"missing section: {heading}"
    for achievement in registry["achievements"]:
        if achievement["publication_status"] == "approved":
            assert achievement["title"] in readme, f"approved achievement missing: {achievement['title']}"
        else:
            assert achievement["title"] not in readme, f"unapproved achievement published: {achievement['title']}"
    for url in re.findall(r"\]\((https://[^)]+)\)", readme):
        assert url.startswith("https://")
    assert re.search(r'<img[^>]+alt="[^"]+"', readme), "atlas image lacks alternative text"
    assert re.search(r'<source[^>]+srcset="[^"]+"', readme), "atlas lacks a responsive source"
    for path in re.findall(r"(?:src|srcset)=\"([^\"]+)\"", readme):
        assert (ROOT / path).exists(), f"missing asset: {path}"
    for path in re.findall(r"\]\((?!https?://|#)([^)]+)\)", readme):
        target = path.split("#")[0]
        if target:
            assert (ROOT / target).exists(), f"missing internal link: {path}"


def svg_sizes(svg_path: Path, viewport: int) -> list[tuple[str, float]]:
    tree = ET.parse(svg_path)
    root = tree.getroot()
    assert root.tag == f"{SVG_NS}svg"
    assert root.find(f"{SVG_NS}title") is not None
    assert root.find(f"{SVG_NS}desc") is not None
    assert root.get("role") == "img"
    assert root.get("viewBox")
    assert not any(e.tag.split("}")[-1] in ("script", "foreignObject", "image") for e in root.iter())
    width = float(root.get("viewBox").split()[2])
    class_sizes: dict[str, float] = {}
    style = root.find(f".//{SVG_NS}style")
    if style is not None and style.text:
        class_sizes = {
            name: float(size)
            for name, size in re.findall(r"\.([\w-]+)\{font-size:(\d+(?:\.\d+)?)px", style.text)
        }
    results = []
    for element in root.iter(f"{SVG_NS}text"):
        size = element.get("font-size")
        if size is None:
            classes = (element.get("class") or "").split()
            size = next((class_sizes[c] for c in classes if c in class_sizes), None)
        assert size, f"{svg_path.name}: text without font size: {element.text!r}"
        effective = float(size) * viewport / width
        results.append((element.text or "", effective))
    return results


def validate_assets() -> None:
    required = ["desktop.svg", "dark.svg", "light.svg", "compact-dark.svg", "compact-light.svg", "mobile.svg"]
    for name in required:
        assert (ROOT / "assets/architecture" / name).exists(), name
    for name in ("compact-dark.svg", "compact-light.svg", "mobile.svg"):
        sizes = svg_sizes(ROOT / "assets/architecture" / name, 390)
        assert sizes and min(size for _, size in sizes) >= 12, f"{name} has labels below 12px at 390px"
    for name in ("desktop.svg", "dark.svg", "light.svg"):
        sizes = svg_sizes(ROOT / "assets/architecture" / name, 768)
        assert sizes and min(size for _, size in sizes) >= 12, f"{name} has labels below 12px at 768px"
    for name in required:
        raw = (ROOT / "assets/architecture" / name).read_text()
        assert "Scott Gemmell" not in raw, f"{name} repeats the personal name inside the atlas"
    print("PASS: registry schema, approved claims, README and architecture assets.")


def validate_atlas() -> None:
    for name in ("index.html", "atlas.css", "atlas.js", "atlas-data.js", "README.md"):
        assert (ROOT / "atlas" / name).exists(), name
    atlas = load("atlas.yaml")
    expected = "window.ATLAS_DATA = " + json.dumps(atlas, indent=2, ensure_ascii=False) + ";\n"
    assert (ROOT / "atlas/atlas-data.js").read_text() == expected, "atlas-data.js is stale"
    html = (ROOT / "atlas/index.html").read_text()
    for src in re.findall(r'<script src="([^"]+)"', html):
        assert not src.startswith(("http://", "https://", "//")), f"external script: {src}"
    assert "accessible-description.md" in html
    assert "prefers-reduced-motion" in (ROOT / "atlas/atlas.css").read_text()
    print("PASS: interactive atlas data and static application.")


def probe_links() -> None:
    readme = (ROOT / "README.md").read_text()
    for url in sorted(set(re.findall(r"\]\((https://[^)]+)\)", readme))):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "V5QualityGate/1.0"}, method="GET")
            with urllib.request.urlopen(request, timeout=15) as response:
                print("OK", response.status, url)
        except urllib.error.HTTPError as exc:
            print("UNRESOLVED", exc.code, url)
        except OSError as exc:
            print("UNRESOLVED", url, str(exc))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--links", action="store_true")
    args = parser.parse_args()
    registry = validate_registry()
    validate_readme(registry)
    validate_assets()
    validate_atlas()
    if args.links:
        probe_links()


if __name__ == "__main__":
    main()
