#!/usr/bin/env python3
"""Validate the V6 evidence registry, publication containment, README and assets."""
from __future__ import annotations

import argparse
import json
import os
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
DATA = ROOT / "data"
SVG_NS = "{http://www.w3.org/2000/svg}"
STATUSES = {"approved", "draft", "blocked", "withdrawn"}
PUBLICATION_STATUSES = {"verified", "permalink_pending", "withdrawn"}
PROVENANCE = {"first_party", "independent", "mixed"}
ACCESSIBILITY = {"public", "restricted", "local"}
VERIFICATION = {"content_verified", "access_blocked", "local_verified", "unverified"}


def load(name: str):
    return yaml.safe_load((DATA / name).read_text())


def contrast_ratio(foreground: str, background: str) -> float:
    def luminance(value: str) -> float:
        value = value.lstrip("#")
        channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]
    light, dark = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def unique(records: list[dict], key: str, label: str) -> dict:
    result = {}
    for record in records:
        identifier = record[key]
        assert identifier not in result, f"duplicate {label} ID: {identifier}"
        result[identifier] = record
    return result


def validate_registry() -> dict:
    identity = load("identity.yaml")
    achievements = load("achievements.yaml")["achievements"]
    capabilities = load("capabilities.yaml")
    projects = load("projects.yaml")["projects"]
    publications = load("publications.yaml")["publications"]
    tokens = load("brand-tokens.yaml")
    source_records = load("sources.yaml")["sources"]
    sources = unique(source_records, "id", "source")
    achievements_by_id = unique(achievements, "id", "achievement")
    unique(publications, "id", "publication")

    for key in ("name", "roles", "tagline", "summary", "links", "location"):
        assert key in identity, f"identity missing {key}"
    for source in source_records:
        for key in ("id", "title", "url", "publisher", "provenance", "accessibility", "evidence_type", "verification"):
            assert key in source, f"{source.get('id')} missing {key}"
        assert source["provenance"] in PROVENANCE, source["provenance"]
        assert source["accessibility"] in ACCESSIBILITY, source["accessibility"]
        assert source["verification"]["status"] in VERIFICATION, source["verification"]["status"]

    for achievement in achievements:
        for key in ("id", "title", "period", "organisation", "contribution", "contribution_categories", "outcome", "evidence", "publication_status"):
            assert key in achievement, f"{achievement.get('id')} missing {key}"
        assert achievement["publication_status"] in STATUSES, achievement["publication_status"]
        assert achievement["publication_status"] == "approved", (
            f"unapproved achievement in public registry: {achievement['id']}"
        )
        assert achievement["contribution_categories"], achievement["id"]
        assert achievement["evidence"], f"{achievement['id']} approved without evidence"
        assert achievement.get("last_verified"), f"{achievement['id']} approved without last_verified"
        verified_source = False
        for item in achievement["evidence"]:
            assert item["source_id"] in sources, f"{achievement['id']} references unknown {item['source_id']}"
            if sources[item["source_id"]]["verification"]["status"] in {"content_verified", "local_verified"}:
                verified_source = True
        assert verified_source, f"{achievement['id']} has no content-verified source"

    featured = identity.get("featured_achievements", [])
    assert featured, "identity has no featured_achievements"
    for identifier in featured:
        assert identifier in achievements_by_id, f"featured achievement missing: {identifier}"

    for publication in publications:
        assert publication["status"] in PUBLICATION_STATUSES, publication["status"]
        if publication["status"] == "verified":
            assert publication["canonical_url"], publication["id"]
        else:
            assert publication["canonical_url"] is None, f"unverified URL published: {publication['id']}"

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

    def check_hex(value: str) -> None:
        assert re.fullmatch(r"#[0-9A-Fa-f]{6}", value), value

    color_keys = {
        "graphite", "carbon", "titanium", "white", "muted", "grid", "panel", "border",
        "primary", "light", "deep_rust", "dark_iron", "warm_ivory", "transport", "neutral", "silver",
    }
    for group in tokens.values():
        if not isinstance(group, dict):
            continue
        for key, value in group.items():
            if key in color_keys:
                assert isinstance(value, str), f"{key} must be a colour"
                check_hex(value)
            elif isinstance(value, str) and value.startswith("#"):
                check_hex(value)
            elif isinstance(value, list):
                for item in value:
                    if isinstance(item, str) and item.startswith("#"):
                        check_hex(item)
            elif isinstance(value, dict):
                for nested in value.values():
                    if isinstance(nested, str) and nested.startswith("#"):
                        check_hex(nested)

    return {
        "identity": identity,
        "achievements": achievements,
        "achievements_by_id": achievements_by_id,
        "capabilities": capabilities,
        "projects": projects,
        "publications": publications,
        "sources": sources,
    }


def validate_publication_containment(registry: dict) -> None:
    policy = load("publication-policy.yaml")
    allowed = set(policy["allowed_portfolio_files"])
    published = set(policy["published_case_studies"])
    portfolio_files = {path.name for path in (ROOT / "portfolio").glob("*.md")}
    extra = portfolio_files - allowed
    assert not extra, f"unapproved portfolio files present: {sorted(extra)}"
    for name in published:
        assert (ROOT / "portfolio" / name).exists(), f"missing published case study: {name}"
    for path in (ROOT / "portfolio").glob("*.md"):
        text = path.read_text()
        assert "Status: draft" not in text, f"draft status in public file: {path.name}"
        assert "Status: research direction" not in text, f"research draft in public file: {path.name}"
        assert "draft for review" not in text.lower(), f"draft banner in public file: {path.name}"


def validate_readme(registry: dict) -> None:
    readme = (ROOT / "README.md").read_text()
    assert len(re.findall(r"^# ", readme, re.M)) == 1
    for heading in (
        "Engineering Systems Atlas", "Selected achievements", "Engineering history",
        "Current engineering", "Selected demonstrations", "Research and writing", "Collaboration",
    ):
        assert f"## {heading}" in readme, f"missing section: {heading}"
    assert "<img" in readme and 'alt="' in readme, "atlas image lacks alternative text"
    assert "<source" in readme and 'srcset="' in readme, "atlas lacks a responsive source"
    selected = readme.split("## Selected achievements", 1)[1].split("## ", 1)[0]
    for achievement in registry["achievements"]:
        if achievement["id"] in registry["identity"]["featured_achievements"]:
            assert achievement["title"] in selected, f"featured achievement missing: {achievement['title']}"
        else:
            assert achievement["title"] not in selected, f"unfeatured achievement in selected section: {achievement['title']}"
    for url in re.findall(r"\]\((https://[^)]+)\)", readme):
        assert url.startswith("https://")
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
        sizes = svg_sizes(ROOT / "assets/architecture" / name, 320)
        assert sizes and min(size for _, size in sizes) >= 12, f"{name} has labels below 12px at 320px"
    for name in ("desktop.svg", "dark.svg", "light.svg"):
        sizes = svg_sizes(ROOT / "assets/architecture" / name, 768)
        assert sizes and min(size for _, size in sizes) >= 12, f"{name} has labels below 12px at 768px"
    for name in required:
        raw = (ROOT / "assets/architecture" / name).read_text()
        assert "Scott Gemmell" not in raw, f"{name} repeats the personal name inside the atlas"

    light = (ROOT / "assets/architecture/compact-light.svg").read_text()
    contrast_pairs = [
        ("#1C4A0A", "#FFFFFF", "Black Moth heading"),
        ("#8A2D12", "#FFFFFF", "RustySockets heading"),
        ("#2F4F1A", "#FFFFFF", "Refactories heading"),
        ("#205C54", "#F7F4EE", "information-flow label"),
        ("#52606D", "#F7F4EE", "muted text"),
    ]
    for foreground, background, label in contrast_pairs:
        assert foreground in light, f"expected light-theme colour missing: {label}"
        ratio = contrast_ratio(foreground, background)
        assert ratio >= 4.5, f"{label} contrast {ratio:.2f} is below 4.5"
    print("PASS: registry schema, containment, README, mobile legibility and light-theme contrast.")


def validate_atlas() -> None:
    for name in ("index.html", "atlas.css", "atlas.js", "atlas-data.js", "README.md"):
        assert (ROOT / "atlas" / name).exists(), name
    atlas = load("atlas.yaml")
    expected = "window.ATLAS_DATA = " + json.dumps(atlas, indent=2, ensure_ascii=False) + ";\n"
    generated = (ROOT / "atlas/atlas-data.js").read_text()
    assert generated.startswith("window.ATLAS_DATA = ")
    data = json.loads(generated.removeprefix("window.ATLAS_DATA = ").rstrip(";\n"))
    assert data["source_index"], "atlas source index missing"
    node_ids = {node["id"] for node in data["nodes"]}
    for node in data["nodes"]:
        for evidence_id in node["evidence_ids"]:
            assert evidence_id in data["source_index"], f"{node['id']} references unknown evidence {evidence_id}"
        doc = node.get("public_documentation")
        if doc and not str(doc).startswith("https://"):
            assert (ROOT / str(doc)).exists(), f"{node['id']} has unresolved documentation {doc}"
    for mode, ids in data["mode_nodes"].items():
        assert mode in {m["id"] for m in data["modes"]}, mode
        for node_id in ids:
            assert node_id in node_ids, f"{mode} references unknown {node_id}"
    html = (ROOT / "atlas/index.html").read_text()
    for src in re.findall(r'<script src="([^"]+)"', html):
        assert not src.startswith(("http://", "https://", "//")), f"external script: {src}"
    assert "atlas-hotspot" in html, "atlas illustration is not interactive"
    assert "accessible-description.md" in html
    assert "prefers-reduced-motion" in (ROOT / "atlas/atlas.css").read_text()
    assert "source_index" in (ROOT / "atlas/atlas.js").read_text()
    print("PASS: interactive atlas data, hotspots, evidence links and static application.")


def probe_links() -> None:
    files = [ROOT / "README.md", *sorted((ROOT / "portfolio").glob("*.md"))]
    urls = set()
    for path in files:
        urls.update(re.findall(r"\]\((https://[^)]+)\)", path.read_text()))
    broken = []
    for url in sorted(urls):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "V6QualityGate/1.0"}, method="GET")
            with urllib.request.urlopen(request, timeout=15) as response:
                print("OK", response.status, url)
        except urllib.error.HTTPError as exc:
            if exc.code in {404, 410}:
                print("BROKEN", exc.code, url)
                broken.append((url, exc.code))
            else:
                print("UNRESOLVED", exc.code, url)
        except OSError as exc:
            print("UNRESOLVED", url, str(exc))
    if broken:
        print("Confirmed broken links:")
        for url, code in broken:
            print(f" - HTTP {code}: {url}")
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--links", action="store_true")
    args = parser.parse_args()
    registry = validate_registry()
    validate_publication_containment(registry)
    validate_readme(registry)
    validate_assets()
    validate_atlas()
    if args.links:
        probe_links()


if __name__ == "__main__":
    main()
