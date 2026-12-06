#!/usr/bin/env python3
"""Deterministically build the architecture asset variants from desktop.svg."""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
ARCH = ROOT / "assets" / "architecture"
TOKENS = yaml.safe_load((ROOT / "data" / "brand-tokens.yaml").read_text())

THEMES = {
    "dark": {
        "bg": "#10161C", "panel": "#172129", "border": "#2C3A45",
        "text": "#F2F6F8", "muted": "#93A6B3", "grid": "#22303A",
        "rail": "#C8D2D9", "flow": "#79C7B9",
        "bm_heading": "#8DD94D", "rs_heading": "#F0A77B", "rf_heading": "#62BD1F",
    },
    "light": {
        "bg": "#F7F4EE", "panel": "#FFFFFF", "border": "#D9CEBE",
        "text": "#1F2933", "muted": "#52606D", "grid": "#E4DCCE",
        "rail": "#52606D", "flow": "#205C54",
        "bm_heading": "#1C4A0A", "rs_heading": "#8A2D12", "rf_heading": "#2F4F1A",
    },
}
RS_TEAL = TOKENS["companies"]["rustysockets"]["transport"]
TITLE = "EXPERIENCE, ENGINEERED."

# The desktop illustration is the single source of truth. Markers delimit the
# icon groups so the vertical variants reuse the exact markup, including paths,
# classes and colours. Styles and gradients are extracted from the same file so
# there is no second definition to drift.
ICON_NAMES = ("refactories", "rustysockets", "black_moth")
ICON_VIEWBOX = {
    "refactories": "70 74 338 158",
    "rustysockets": "70 88 340 166",
    "black_moth": "52 74 376 152",
}


def extract_icons(desktop: str) -> dict[str, str]:
    """Return the exact icon group markup for each ecosystem."""
    icons = {}
    for name in ICON_NAMES:
        pattern = re.compile(
            rf"<!-- icon:{name}:start -->(.*?)<!-- icon:{name}:end -->", re.S
        )
        match = pattern.search(desktop)
        assert match is not None, f"desktop.svg is missing markers for {name}"
        icons[name] = match.group(1).strip()
    return icons


def extract_shared_defs(desktop: str) -> str:
    """Return the canonical <style> and gradients from desktop.svg."""
    style = re.search(r"<style>.*?</style>", desktop, re.S)
    assert style is not None, "desktop.svg is missing its <style> block"
    gradients = re.findall(r"<linearGradient\b.*?</linearGradient>", desktop, re.S)
    assert gradients, "desktop.svg is missing its gradients"
    return style.group(0) + "".join(gradients)


def _art(
    icons: dict[str, str], name: str, x: int, y: int, width: int, height: int
) -> str:
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
        f'viewBox="{ICON_VIEWBOX[name]}" preserveAspectRatio="xMidYMid meet">'
        f'{icons[name]}</svg>'
    )


def vertical(
    theme: dict,
    icons: dict[str, str],
    shared: str,
    *,
    title: str,
    desc: str,
    light: bool = False,
) -> str:
    """Vertical recomposition that reuses the desktop iconography unchanged."""
    t = theme

    def plate(y: int) -> str:
        # The desktop icons are drawn for a dark ground. On the light card they
        # sit on an inset graphite plate so every stroke keeps its contrast.
        return (
            f'<rect x="38" y="{y}" width="444" height="186" rx="12" '
            f'fill="#121A20" stroke="#2C3A45" stroke-width="1.2"/>'
        )

    bm = _art(icons, "black_moth", 44, 188, 432, 170)
    rs = _art(icons, "rustysockets", 44, 566, 432, 170)
    rf = _art(icons, "refactories", 44, 944, 432, 170)
    if light:
        bm_plate, rs_plate, rf_plate = plate(180), plate(558), plate(936)
    else:
        bm_plate = rs_plate = rf_plate = ""

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="1260" viewBox="0 0 520 1260" role="img" aria-labelledby="title desc">
<title id="title">{title}</title>
<desc id="desc">{desc}</desc>
<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t["grid"]}" stroke-opacity=".7" stroke-width=".7"/></pattern>{shared}</defs>
<rect width="520" height="1260" rx="18" fill="{t["bg"]}"/>
<rect x="6" y="6" width="508" height="1248" rx="14" fill="url(#grid)" stroke="{t["border"]}"/>
<text x="28" y="42" fill="{t["text"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="26" font-weight="700">{TITLE}</text>
<text x="28" y="68" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20">Perception · infrastructure</text>
<text x="28" y="90" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20">knowledge &amp; governance</text>
<path d="M12 108V1214" stroke="{t["rail"]}" stroke-width="2" opacity=".72"/>
<circle cx="12" cy="283" r="4" fill="{t["rail"]}"/><circle cx="12" cy="661" r="4" fill="{t["rail"]}"/><circle cx="12" cy="1039" r="4" fill="{t["rail"]}"/>

<g>
  <rect x="30" y="108" width="460" height="350" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="138" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" font-weight="600">PHYSICAL INTELLIGENCE</text>
  <text x="50" y="172" fill="{t["bm_heading"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">Black Moth</text>
  {bm_plate}{bm}
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" fill="{t["text"]}">
    <text x="50" y="390" font-size="20">Rugged cameras</text>
    <text x="50" y="418" font-size="20">Embedded vision computing</text>
    <text x="50" y="446" font-size="20">Operator awareness</text>
  </g>
</g>

<path d="M260 458V486" stroke="{RS_TEAL}" stroke-width="2" stroke-dasharray="4 4"/>
<text x="260" y="478" fill="{t["flow"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" text-anchor="middle">observations</text>

<g>
  <rect x="30" y="486" width="460" height="350" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="516" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" font-weight="600">DEPENDABLE INFRASTRUCTURE</text>
  <text x="50" y="550" fill="{t["rs_heading"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">RustySockets</text>
  {rs_plate}{rs}
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" fill="{t["text"]}">
    <text x="50" y="768" font-size="20">Resilient transport</text>
    <text x="50" y="796" font-size="20">Durable media</text>
    <text x="50" y="824" font-size="20">Ordered events &amp; replay</text>
  </g>
</g>

<path d="M260 836V864" stroke="{RS_TEAL}" stroke-width="2" stroke-dasharray="4 4"/>
<text x="260" y="856" fill="{t["flow"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" text-anchor="middle">preserved evidence</text>

<g>
  <rect x="30" y="864" width="460" height="350" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="894" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" font-weight="600">KNOWLEDGE &amp; GOVERNANCE</text>
  <text x="50" y="928" fill="{t["rf_heading"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">Refactories</text>
  {rf_plate}{rf}
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20" fill="{t["text"]}">
    <text x="50" y="1146" font-size="20">Semantic knowledge graph</text>
    <text x="50" y="1174" font-size="20">Agent coordination</text>
    <text x="50" y="1202" font-size="20">Authority &amp; evidence</text>
  </g>
</g>

<text x="28" y="1240" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="20">Conceptual atlas · not a deployed topology</text>
</svg>
'''


def compact(theme: dict, icons: dict[str, str], shared: str, light: bool = False) -> str:
    return vertical(
        theme,
        icons,
        shared,
        title=f"{TITLE} — compact",
        desc=(
            "A compact, vertically recomposed map that reuses the desktop "
            "iconography unchanged. Three conceptual planes represent physical "
            "intelligence, dependable infrastructure, and knowledge and "
            "governance. A graphite rail spans all three planes to represent "
            "personal engineering scope. The relationships are conceptual "
            "capabilities, not deployed integrations."
        ),
        light=light,
    )


def mobile(theme: dict, icons: dict[str, str], shared: str) -> str:
    return vertical(
        theme,
        icons,
        shared,
        title=f"{TITLE} — mobile",
        desc=(
            "A vertically recomposed map that uses the same detailed iconography "
            "as the desktop illustration. Three conceptual planes represent "
            "physical intelligence with an industrial machine, perception fields, "
            "a rugged smart camera and an operator display; dependable "
            "infrastructure with edge compute, media segments and ordered events; "
            "and knowledge and governance with a semantic graph, coordinated "
            "agents and an authority gate. A graphite rail spans all three planes "
            "to represent personal engineering scope. Relationships are conceptual "
            "capabilities, not deployed integrations."
        ),
    )


def lighten_desktop(svg: str) -> str:
    replacements = {
        "#151B20": "#F7F4EE", "#0C1116": "#EDE7DC", "#41515D": "#B9B0A2",
        "#97ABB9": "#8B8174", "#61717B": "#B9B0A2", "#C8D2D9": "#52606D",
        "fill:#C0CCD4": "fill:#33414D",
    }
    for old, new in replacements.items():
        svg = svg.replace(old, new)
    return svg


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    desktop = (ARCH / "desktop.svg").read_text()
    icons = extract_icons(desktop)
    shared = extract_shared_defs(desktop)
    generated = {
        "dark.svg": desktop,
        "light.svg": lighten_desktop(desktop),
        "compact-dark.svg": compact(THEMES["dark"], icons, shared, light=False),
        "compact-light.svg": compact(THEMES["light"], icons, shared, light=True),
        "mobile.svg": mobile(THEMES["dark"], icons, shared),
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
