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
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}
STATUSES = {"approved", "draft", "blocked", "withdrawn"}
PUBLICATION_STATUSES = {"verified", "permalink_pending", "withdrawn"}
PROVENANCE = {"first_party", "independent", "mixed"}
ACCESSIBILITY = {"public", "restricted", "local"}
VERIFICATION = {"content_verified", "access_blocked", "local_verified", "unverified"}
CLASSIFICATIONS = {
    "independently_documented", "commercially_demonstrated", "publicly_demonstrated",
    "engineering_verified", "self_reported", "research", "planned",
}
CLAIM_TYPES = {
    "commercial_launch", "product_capability", "historical_engagement", "partnership",
    "manufacturing_agreement", "architecture_description", "engineering_capability",
    "platform_description", "assurance_practice",
}
APPLICABILITY = {"public_record", "laboratory", "field_trial", "documentation", "local"}
ENGINEERING_CLAIMS = {"engineering_capability", "assurance_practice"}
ENGINEERING_EVIDENCE = {"engineering_evidence_summary", "documentation", "source_code"}

# Claim types each evidence type is permitted to support.
EVIDENCE_SUPPORT = {
    "independent_reporting": {
        "commercial_launch", "product_capability", "historical_engagement",
        "architecture_description", "partnership",
    },
    "sponsored_industry_feature": {
        "historical_engagement", "partnership", "architecture_description",
        "product_capability",
    },
    "press_release": {"product_capability", "commercial_launch", "architecture_description"},
    "trade_press_announcement": {
        "manufacturing_agreement", "commercial_launch", "product_capability",
    },
    "product_documentation": {"product_capability", "architecture_description"},
    "product_website": {
        "product_capability", "platform_description", "architecture_description",
    },
    "engineering_evidence_summary": {"engineering_capability", "assurance_practice"},
    "documentation": {
        "engineering_capability", "assurance_practice", "architecture_description",
    },
    "professional_profile": {"historical_engagement"},
    "source_code": {
        "engineering_capability", "product_capability", "platform_description",
        "architecture_description",
    },
    "repository": {"assurance_practice", "engineering_capability", "architecture_description"},
    "research_identity": {"historical_engagement"},
}

# The classification an achievement may claim for a given evidence type.
CLASSIFICATION_OF_TYPE = {
    "independent_reporting": "independently_documented",
    "sponsored_industry_feature": "self_reported",
    "press_release": "self_reported",
    "trade_press_announcement": "self_reported",
    "product_documentation": "self_reported",
    "product_website": "self_reported",
    "engineering_evidence_summary": "engineering_verified",
    "documentation": "publicly_demonstrated",
    "professional_profile": "self_reported",
    "source_code": "self_reported",
    "repository": "publicly_demonstrated",
    "research_identity": "self_reported",
}

LINK_PATTERNS = (
    re.compile(r"\]\((https?://[^)\s]+)\)"),
    re.compile(r"<(https?://[^>\s]+)>"),
    re.compile(r'(?:href|src)=["\'](https?://[^"\']+)["\']'),
)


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
        for key in (
            "id", "title", "period", "organisation", "claim_type", "contribution",
            "contribution_categories", "outcome", "evidence", "publication_status",
        ):
            assert key in achievement, f"{achievement.get('id')} missing {key}"
        assert achievement["publication_status"] in STATUSES, achievement["publication_status"]
        assert achievement["publication_status"] == "approved", (
            f"unapproved achievement in public registry: {achievement['id']}"
        )
        assert achievement["claim_type"] in CLAIM_TYPES, achievement["claim_type"]
        assert achievement["contribution_categories"], achievement["id"]
        assert achievement["evidence"], f"{achievement['id']} approved without evidence"
        assert achievement.get("last_verified"), f"{achievement['id']} approved without last_verified"
        verified_source = False
        claim_supported = False
        engineering_supported = False
        for item in achievement["evidence"]:
            source = sources.get(item["source_id"])
            assert source is not None, f"{achievement['id']} references unknown {item['source_id']}"
            assert item["classification"] in CLASSIFICATIONS, item["classification"]
            assert item.get("applicability") in APPLICABILITY, (
                f"{achievement['id']} {item['source_id']} has no valid applicability"
            )
            expected = CLASSIFICATION_OF_TYPE[source["evidence_type"]]
            assert item["classification"] == expected, (
                f"{achievement['id']} {item['source_id']} claims {item['classification']} "
                f"but {source['evidence_type']} supports {expected}"
            )
            assert source["accessibility"] == "public", (
                f"{achievement['id']} cites non-public {item['source_id']}"
            )
            if source["verification"]["status"] in {"content_verified", "local_verified"}:
                verified_source = True
            if achievement["claim_type"] in EVIDENCE_SUPPORT.get(source["evidence_type"], set()):
                claim_supported = True
            if source["evidence_type"] in ENGINEERING_EVIDENCE and item["classification"] == "engineering_verified":
                engineering_supported = True
        assert verified_source, f"{achievement['id']} has no content-verified source"
        assert claim_supported, (
            f"{achievement['id']} claim type {achievement['claim_type']} is not supported by any evidence type"
        )
        if achievement["claim_type"] in ENGINEERING_CLAIMS:
            assert engineering_supported, (
                f"{achievement['id']} makes an engineering claim without engineering evidence"
            )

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


def public_tree() -> set[str]:
    files = set()
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts):
            continue
        files.add(relative.as_posix())
    return files


def validate_public_tree() -> None:
    approved = set(load("public-files.yaml")["files"])
    actual = public_tree()
    unexpected = sorted(actual - approved)
    missing = sorted(approved - actual)
    assert not unexpected, f"unapproved files in public release: {unexpected}"
    assert not missing, f"approved files missing from public tree: {missing}"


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


def svg_text_records(svg_path: Path) -> list[tuple[str, str, str, float]]:
    """Resolve each text element's fill and the smallest containing rect fill."""
    root = ET.parse(svg_path).getroot()
    rects = []
    for element in root.iter(f"{SVG_NS}rect"):
        fill = element.get("fill")
        if not fill or not fill.startswith("#"):
            continue
        try:
            x = float(element.get("x", "0"))
            y = float(element.get("y", "0"))
            width = float(element.get("width", "0"))
            height = float(element.get("height", "0"))
        except (TypeError, ValueError):
            continue
        rects.append((x, y, width, height, fill))

    records = []

    def walk(element, inherited_fill, inherited_size):
        fill = element.get("fill", inherited_fill)
        size = element.get("font-size", inherited_size)
        if element.tag == f"{SVG_NS}text":
            try:
                tx = float(element.get("x", "0"))
                ty = float(element.get("y", "0"))
            except ValueError:
                tx = ty = 0.0
            records.append((element.text or "", fill, size, tx, ty))
        for child in element:
            walk(child, fill, size)

    walk(root, "#1F2933", "20")

    resolved = []
    for text, fill, size, tx, ty in records:
        try:
            size_value = float(size)
        except (TypeError, ValueError):
            size_value = 20.0
        point_y = ty - size_value * 0.35
        candidates = [
            rect for rect in rects
            if rect[0] <= tx <= rect[0] + rect[2] and rect[1] <= point_y <= rect[1] + rect[3]
        ]
        if not candidates:
            continue
        background = min(candidates, key=lambda rect: rect[2] * rect[3])[4]
        resolved.append((text, fill, background, size_value))
    return resolved


def validate_svg_contrast(svg_path: Path) -> None:
    for text, fill, background, size in svg_text_records(svg_path):
        if not fill or not fill.startswith("#"):
            continue
        minimum = 3.0 if size >= 24 else 4.5
        ratio = contrast_ratio(fill, background)
        assert ratio >= minimum, (
            f"{svg_path.name}: {text!r} uses {fill} on {background} at {ratio:.2f}:1, "
            f"below {minimum:.1f}:1"
        )


def validate_chronology() -> None:
    data = load("chronology.yaml")
    sources = unique(load("sources.yaml")["sources"], "id", "source")
    milestones = data["milestones"]
    assert milestones, "chronology has no milestones"
    seen = set()
    for milestone in milestones:
        for key in ("id", "period", "label", "title", "detail", "evidence", "classification"):
            assert key in milestone, f"{milestone.get('id')} missing {key}"
        assert milestone["id"] not in seen, f"duplicate chronology id: {milestone['id']}"
        seen.add(milestone["id"])
        assert milestone["classification"] in {"independently_documented", "self_reported"}
        assert milestone["evidence"], f"{milestone['id']} has no evidence"
        provenances = set()
        for source_id in milestone["evidence"]:
            assert source_id in sources, f"{milestone['id']} references unknown {source_id}"
            provenances.add(sources[source_id]["provenance"])
        if milestone["classification"] == "independently_documented":
            assert "independent" in provenances, f"{milestone['id']} lacks an independent source"
        else:
            assert "first_party" in provenances or "mixed" in provenances, (
                f"{milestone['id']} lacks a first-party source"
            )
    for name, viewport in (
        ("chronology-light.svg", 320),
        ("chronology-dark.svg", 320),
        ("chronology-desktop-light.svg", 768),
        ("chronology-desktop-dark.svg", 768),
    ):
        path = ROOT / "assets/architecture" / name
        assert path.exists(), name
        sizes = svg_sizes(path, viewport)
        assert sizes and min(size for _, size in sizes) >= 12, f"{name} has labels below 12px"
        validate_svg_contrast(path)
    assert (ROOT / "assets/architecture/chronology-description.md").exists(), "chronology description missing"
    print("PASS: illustrated chronology data, assets and contrast.")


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

    for name in ("compact-light.svg", "compact-dark.svg"):
        validate_svg_contrast(ROOT / "assets/architecture" / name)
    print("PASS: registry schema, containment, README, mobile legibility and per-text contrast.")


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
    assert len(node_ids) == len(data["nodes"]), "duplicate atlas node id"
    for node in data["nodes"]:
        for evidence_id in node["evidence_ids"]:
            assert evidence_id in data["source_index"], f"{node['id']} references unknown evidence {evidence_id}"
        for relationship in node["relationships"]:
            assert relationship["target"] in node_ids, (
                f"{node['id']} links to unknown node {relationship['target']}"
            )
            assert relationship.get("type"), f"{node['id']} relationship lacks a type"
            assert relationship.get("semantics"), f"{node['id']} relationship lacks semantics"
        doc = node.get("public_documentation")
        if doc and not str(doc).startswith("https://"):
            assert (ROOT / str(doc)).exists(), f"{node['id']} has unresolved documentation {doc}"
    for mode, ids in data["mode_nodes"].items():
        assert mode in {m["id"] for m in data["modes"]}, mode
        for node_id in ids:
            assert node_id in node_ids, f"{mode} references unknown {node_id}"
    html = (ROOT / "atlas/index.html").read_text()
    hotspot_nodes = set(re.findall(r'data-node="([^"]+)"', html))
    assert hotspot_nodes, "atlas illustration has no hotspots"
    for node_id in hotspot_nodes:
        assert node_id in node_ids, f"hotspot references unknown node {node_id}"
        assert any(node_id in ids for ids in data["mode_nodes"].values()), (
            f"hotspot {node_id} is not reachable in any mode"
        )
    for src in re.findall(r'<script src="([^"]+)"', html):
        assert not src.startswith(("http://", "https://", "//")), f"external script: {src}"
    assert "atlas-hotspot" in html, "atlas illustration is not interactive"
    assert "accessible-description.md" in html
    assert "prefers-reduced-motion" in (ROOT / "atlas/atlas.css").read_text()
    assert "source_index" in (ROOT / "atlas/atlas.js").read_text()
    print("PASS: interactive atlas data, hotspots, evidence links and static application.")


def extract_external_links(text: str) -> set[str]:
    urls = set()
    for pattern in LINK_PATTERNS:
        for url in pattern.findall(text):
            urls.add(url.rstrip(".,;:"))
    return urls


def probe_links() -> None:
    files = [
        ROOT / "README.md",
        *sorted((ROOT / "portfolio").glob("*.md")),
        ROOT / "atlas" / "index.html",
    ]
    urls = set()
    for path in files:
        urls.update(extract_external_links(path.read_text()))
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
    validate_public_tree()
    validate_publication_containment(registry)
    validate_readme(registry)
    validate_assets()
    validate_chronology()
    validate_atlas()
    if args.links:
        probe_links()


if __name__ == "__main__":
    main()
