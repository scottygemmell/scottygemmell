#!/usr/bin/env python3
"""Deterministically build the illustrated industrial engineering chronology."""
from __future__ import annotations

import argparse
import os
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
ARCH = ROOT / "assets" / "architecture"
DATA = yaml.safe_load((ROOT / "data" / "chronology.yaml").read_text())
SOURCES = {
    source["id"]: source
    for source in yaml.safe_load((ROOT / "data" / "sources.yaml").read_text())["sources"]
}
FONT = "Inter,'Segoe UI',Arial,sans-serif"
CLASSIFICATIONS = {"independently_documented", "self_reported"}

THEMES = {
    "light": {
        "bg": "#F7F4EE", "ink": "#1F2933", "muted": "#52606D",
        "accent": "#1C4A0A", "marker": "#62BD19", "border": "#D9CEBE",
    },
    "dark": {
        "bg": "#10161C", "ink": "#F2F6F8", "muted": "#93A6B3",
        "accent": "#8DD94D", "marker": "#62BD19", "border": "#2C3A45",
    },
}


def wrap(text: str, width: int) -> list[str]:
    return textwrap.wrap(text, width=width, break_long_words=False, break_on_hyphens=False) or [""]


def text(x: float, y: float, value: str, fill: str, size: int, weight: str = "400", anchor: str = "start") -> str:
    return (
        f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'font-weight="{weight}" text-anchor="{anchor}" fill="{fill}">{escape(value)}</text>'
    )


def validate() -> None:
    milestones = DATA["milestones"]
    assert milestones, "chronology has no milestones"
    seen = set()
    for milestone in milestones:
        for key in ("id", "period", "label", "title", "detail", "evidence", "classification"):
            assert key in milestone, f"{milestone.get('id')} missing {key}"
        assert milestone["id"] not in seen, f"duplicate chronology id: {milestone['id']}"
        seen.add(milestone["id"])
        assert milestone["classification"] in CLASSIFICATIONS, milestone["classification"]
        assert milestone["evidence"], f"{milestone['id']} has no evidence"
        provenances = set()
        for source_id in milestone["evidence"]:
            assert source_id in SOURCES, f"{milestone['id']} references unknown {source_id}"
            provenances.add(SOURCES[source_id]["provenance"])
        if milestone["classification"] == "independently_documented":
            assert "independent" in provenances, f"{milestone['id']} claims independent evidence without an independent source"
        else:
            assert "first_party" in provenances or "mixed" in provenances, (
                f"{milestone['id']} claims self-reported evidence without a first-party source"
            )


def accessible_description() -> str:
    lines = [
        f"# {DATA['title']} — accessible description",
        "",
        DATA["subtitle"],
        "",
        DATA["note"],
        "",
        "This description is the text equivalent of the illustrated chronology.",
        "",
        "## Milestones",
        "",
    ]
    for milestone in DATA["milestones"]:
        lines.append(f"### {milestone['period']} — {milestone['title']}")
        lines.append("")
        lines.append(milestone["detail"])
        lines.append("")
        evidence = []
        for source_id in milestone["evidence"]:
            source = SOURCES[source_id]
            evidence.append(f"{source_id} · {source['title']} ({milestone['classification']})")
        lines.append("- Evidence: " + "; ".join(evidence))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def compact(theme: dict) -> str:
    milestones = DATA["milestones"]
    start_y = 140
    row_height = 118
    last_cy = start_y + (len(milestones) - 1) * row_height
    height = last_cy + 210
    spine_end = last_cy + 30

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="520" height="{height}" viewBox="0 0 520 {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(DATA["title"])}</title>',
        f'<desc id="desc">A vertical timeline of {len(milestones)} publicly evidenced industrial engineering milestones from 2012 to 2022. Detail and limits are available in the accessible description.</desc>',
        f'<rect width="520" height="{height}" rx="18" fill="{theme["bg"]}"/>',
        f'<rect x="6" y="6" width="508" height="{height - 12}" rx="14" fill="none" stroke="{theme["border"]}"/>',
        text(28, 46, DATA["title"], theme["ink"], 26, "700"),
        text(28, 78, DATA["subtitle"], theme["muted"], 20),
        f'<path d="M136 112V{spine_end}" stroke="{theme["marker"]}" stroke-width="2" opacity=".55"/>',
    ]
    for index, milestone in enumerate(milestones):
        cy = start_y + index * row_height
        parts.append(f'<circle cx="136" cy="{cy}" r="7" fill="{theme["marker"]}"/>')
        parts.append(f'<circle cx="136" cy="{cy}" r="3" fill="{theme["bg"]}"/>')
        parts.append(text(24, cy + 6, milestone["period"], theme["accent"], 20, "700"))
        parts.append(text(160, cy + 6, milestone["label"], theme["ink"], 22, "700"))
        for offset, line in enumerate(wrap(milestone["detail"], 34)):
            parts.append(text(160, cy + 38 + offset * 26, line, theme["muted"], 20))
    for index, line in enumerate(wrap(DATA["note"], 52)):
        parts.append(text(28, height - 80 + index * 26, line, theme["muted"], 20))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def desktop(theme: dict) -> str:
    milestones = DATA["milestones"]
    width = 1200
    height = 400
    left, right, spine_y = 70, 1130, 210
    step = (right - left) / (len(milestones) - 1)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(DATA["title"])}</title>',
        f'<desc id="desc">A horizontal timeline of {len(milestones)} publicly evidenced industrial engineering milestones from 2012 to 2022. Detail and limits follow in the compact chronology and accessible description.</desc>',
        f'<rect width="{width}" height="{height}" rx="18" fill="{theme["bg"]}"/>',
        f'<rect x="6" y="6" width="{width - 12}" height="{height - 12}" rx="14" fill="none" stroke="{theme["border"]}"/>',
        text(40, 44, DATA["title"], theme["ink"], 26, "700"),
        text(40, 76, DATA["subtitle"], theme["muted"], 20),
        f'<path d="M{left} {spine_y}H{right}" stroke="{theme["marker"]}" stroke-width="2" opacity=".55"/>',
    ]
    for index, milestone in enumerate(milestones):
        cx = left + index * step
        parts.append(f'<circle cx="{cx:.1f}" cy="{spine_y}" r="7" fill="{theme["marker"]}"/>')
        parts.append(f'<circle cx="{cx:.1f}" cy="{spine_y}" r="3" fill="{theme["bg"]}"/>')
        parts.append(text(f"{cx:.1f}", 184, milestone["period"], theme["accent"], 20, "700", "middle"))
        for offset, line in enumerate(wrap(milestone["label"], 16)):
            parts.append(text(f"{cx:.1f}", 246 + offset * 26, line, theme["ink"], 20, "700", "middle"))
    parts.append(text(40, 360, "Detail, evidence and limits: see the compact chronology and accessible description.", theme["muted"], 20))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    validate()

    generated = {
        "chronology-light.svg": compact(THEMES["light"]),
        "chronology-dark.svg": compact(THEMES["dark"]),
        "chronology-desktop-light.svg": desktop(THEMES["light"]),
        "chronology-desktop-dark.svg": desktop(THEMES["dark"]),
        "chronology-description.md": accessible_description(),
    }
    failed = False
    for name, content in generated.items():
        path = ARCH / name
        if args.check:
            if not path.exists() or path.read_text() != content:
                print(f"CHANGED: {name}")
                failed = True
            else:
                print(f"OK: {name}")
        else:
            path.write_text(content)
            print(f"WROTE: {name}")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
