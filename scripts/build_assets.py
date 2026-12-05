#!/usr/bin/env python3
"""Deterministically build the V5 architecture asset variants."""
from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "assets" / "architecture"

THEMES = {
    "dark": {
        "bg": "#10161C", "panel": "#172129", "border": "#2C3A45",
        "text": "#F2F6F8", "muted": "#93A6B3", "grid": "#22303A",
        "rail": "#C8D2D9",
    },
    "light": {
        "bg": "#F7F4EE", "panel": "#FFFFFF", "border": "#D9CEBE",
        "text": "#1F2933", "muted": "#52606D", "grid": "#E4DCCE",
        "rail": "#52606D",
    },
}
BM = "#62BD19"
BM_LIGHT = "#8DD94D"
RS = "#E9743E"
RS_LIGHT = "#F0A77B"
RS_TEAL = "#79C7B9"
RF = "#62BD1F"
RF_SILVER = "#C0CCD4"


def compact(theme: dict) -> str:
    t = theme
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="520" height="820" viewBox="0 0 520 820" role="img" aria-labelledby="title desc">
<title id="title">Engineering Systems Atlas — compact</title>
<desc id="desc">A compact, vertically recomposed engineering systems atlas. Three conceptual planes represent physical intelligence, dependable infrastructure, and knowledge and governance. A graphite rail spans all three planes to represent personal engineering scope. The relationships are conceptual capabilities, not deployed integrations.</desc>
<defs><pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{t["grid"]}" stroke-opacity=".7" stroke-width=".7"/></pattern></defs>
<rect width="520" height="820" rx="18" fill="{t["bg"]}"/>
<rect x="6" y="6" width="508" height="808" rx="14" fill="url(#grid)" stroke="{t["border"]}"/>
<text x="28" y="42" fill="{t["text"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="26" font-weight="700">ENGINEERING SYSTEMS ATLAS</text>
<text x="28" y="70" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18">Perception · infrastructure · knowledge &amp; governance</text>
<path d="M12 96V766" stroke="{t["rail"]}" stroke-width="2" opacity=".72"/>
<circle cx="12" cy="201" r="4" fill="{t["rail"]}"/><circle cx="12" cy="431" r="4" fill="{t["rail"]}"/><circle cx="12" cy="661" r="4" fill="{t["rail"]}"/>

<g>
  <rect x="30" y="96" width="460" height="210" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="126" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" font-weight="600">PHYSICAL INTELLIGENCE</text>
  <text x="50" y="160" fill="{BM_LIGHT}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">Black Moth</text>
  <g transform="translate(52 176)" fill="none" stroke="{BM}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M4 54h52" stroke-opacity=".55"/>
    <path d="M10 52 26 46 48 52 32 58Z" fill="{BM}" fill-opacity=".14"/>
    <path d="M18 46V32h16v14M22 32l4-8h8l6 8" fill="{BM}" fill-opacity=".08"/>
    <path d="M28 32 40 18 52 20 66 34" fill="none"/>
    <rect x="56" y="8" width="20" height="13" rx="3" fill="{BM}" fill-opacity=".12"/>
    <circle cx="70" cy="14" r="3.5" fill="{BM}" stroke="none"/>
    <path d="M73 14 92 4M73 14 92 24" stroke-dasharray="3 3"/>
  </g>
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" fill="{t["text"]}">
    <text x="244" y="190" font-size="18">Rugged cameras</text>
    <text x="244" y="222" font-size="18">Embedded vision computing</text>
    <text x="244" y="254" font-size="18">Operator awareness</text>
  </g>
</g>

<path d="M260 308V322" stroke="{RS_TEAL}" stroke-width="2" stroke-dasharray="4 4"/>
<text x="260" y="318" fill="{RS_TEAL}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" text-anchor="middle">observations</text>

<g>
  <rect x="30" y="326" width="460" height="210" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="356" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" font-weight="600">DEPENDABLE INFRASTRUCTURE</text>
  <text x="50" y="390" fill="{RS_LIGHT}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">RustySockets</text>
  <g transform="translate(52 404)" fill="none" stroke="{RS}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">
    <path d="M4 24 22 15 40 24 22 33Z" fill="{RS}" fill-opacity=".14"/>
    <path d="M4 24v14l18 9 18-9V24M22 33v14"/>
    <path d="M46 34h12l8 8v10H46z" fill="{RS}" fill-opacity=".08"/>
    <path d="M52 40h10M52 46h10"/>
    <path d="M40 42h4M40 56h4" stroke-dasharray="3 3"/>
    <path d="M22 6v8M22 0v3" stroke-dasharray="3 3"/>
    <circle cx="22" cy="16" r="2.5" fill="{RS}" stroke="none"/>
  </g>
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" fill="{t["text"]}">
    <text x="244" y="420" font-size="18">Resilient transport</text>
    <text x="244" y="452" font-size="18">Durable media</text>
    <text x="244" y="484" font-size="18">Ordered events &amp; replay</text>
  </g>
</g>

<path d="M260 538V552" stroke="{RS_TEAL}" stroke-width="2" stroke-dasharray="4 4"/>
<text x="260" y="548" fill="{RS_TEAL}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" text-anchor="middle">preserved evidence</text>

<g>
  <rect x="30" y="556" width="460" height="210" rx="14" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.4"/>
  <text x="50" y="586" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" font-weight="600">KNOWLEDGE &amp; GOVERNANCE</text>
  <text x="50" y="620" fill="{RF}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="30" font-weight="700">Refactories</text>
  <g transform="translate(52 636)" fill="none" stroke="{RF}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M12 40 24 16 42 24 52 46 32 54 12 40 42 24M24 16 32 54M42 24 12 40" opacity=".85"/>
    <circle cx="12" cy="40" r="5" fill="{RF}" fill-opacity=".2"/><circle cx="24" cy="16" r="5" fill="{RF}" fill-opacity=".2"/><circle cx="42" cy="24" r="5" fill="{RF}" fill-opacity=".2"/><circle cx="52" cy="46" r="5" fill="{RF}" fill-opacity=".2"/><circle cx="32" cy="54" r="6" fill="{RF}" fill-opacity=".4"/>
    <path d="M62 14 78 6 94 14 78 22Z M62 14v10l16 8 16-8V14M78 22v10" fill="{RF}" fill-opacity=".1"/>
    <path d="M86 40 96 36v8c0 6-5 10-10 13-5-3-10-7-10-13v-8z" fill="{RF}" fill-opacity=".08"/>
    <path d="m88 46 3 3 6-7" stroke-width="2.4"/>
  </g>
  <g font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18" fill="{t["text"]}">
    <text x="244" y="650" font-size="18">Semantic knowledge graph</text>
    <text x="244" y="682" font-size="18">Agent coordination</text>
    <text x="244" y="714" font-size="18">Authority, provenance &amp; evidence</text>
  </g>
</g>

<text x="28" y="798" fill="{t["muted"]}" font-family="Inter,'Segoe UI',Arial,sans-serif" font-size="18">Conceptual atlas · not a deployed topology</text>
</svg>
'''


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
    generated = {
        "dark.svg": desktop,
        "light.svg": lighten_desktop(desktop),
        "compact-dark.svg": compact(THEMES["dark"]),
        "compact-light.svg": compact(THEMES["light"]),
        "mobile.svg": compact(THEMES["dark"]),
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
