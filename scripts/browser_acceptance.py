#!/usr/bin/env python3
"""Chromium-rendered acceptance checks for the atlas assets.

Measures actual text bounding boxes and contrast in a real browser. This is the
authority for visual acceptance; source comparisons and font-size arithmetic are
not sufficient.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
ARCH = ROOT / "assets" / "architecture"
CHROME = os.environ.get("CHROME_BIN", "google-chrome")
WIDTHS = (320, 390, 520, 768, 1440)
PAD = 12

HARNESS = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{margin:0;background:#ffffff}#stage{width:%dpx}
#stage svg{width:100%%;height:auto;display:block}
</style></head><body><div id="stage">%s</div><pre id="out"></pre>
<script>
const svg=document.querySelector('#stage svg');
const vb=svg.viewBox.baseVal;
const rootRect=Array.from(svg.children).find(c=>c.tagName==='rect');
function hex(el,prop){const v=el.getAttribute(prop);if(v&&v.startsWith('#'))return v;return getComputedStyle(el).fill;}
function containerFor(el){
  let p=el.parentElement;
  while(p&&p!==svg){
    const r=Array.from(p.children).find(c=>c.tagName==='rect'&&(c.getAttribute('fill')||'').startsWith('#'));
    if(r)return {x:+r.getAttribute('x')||0,y:+r.getAttribute('y')||0,w:+r.getAttribute('width')||0,h:+r.getAttribute('height')||0,fill:r.getAttribute('fill')};
    p=p.parentElement;
  }
  return {x:0,y:0,w:vb.width,h:vb.height,fill:rootRect?rootRect.getAttribute('fill'):null};
}
const texts=Array.from(svg.querySelectorAll('text')).map(el=>{
  const b=el.getBBox();const c=containerFor(el);const size=parseFloat(getComputedStyle(el).fontSize)||20;
  return {text:el.textContent,x:b.x,y:b.y,w:b.width,h:b.height,right:b.x+b.width,bottom:b.y+b.height,
    cx:c.x,cy:c.y,cw:c.w,ch:c.h,fill:hex(el,'fill'),bg:c.fill,size:size};
});
const out={vb:{w:vb.width,h:vb.height},texts:texts};
document.getElementById('out').textContent=JSON.stringify(out);
</script></body></html>"""


def luminance(value: str) -> float:
    value = value.lstrip("#")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast(fg: str, bg: str) -> float:
    light, dark = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def measure(svg: str, width: int) -> dict:
    page = HARNESS % (width, svg)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "measure.html"
        path.write_text(page)
        result = subprocess.run(
            [
                CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                "--hide-scrollbars", f"--window-size={width},2200",
                "--virtual-time-budget=2000", "--dump-dom", path.as_uri(),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
    match = re.search(r'<pre id="out">(.*?)</pre>', result.stdout, re.S)
    if not match:
        raise SystemExit(f"chromium produced no measurement at {width}px:\n{result.stderr[-800:]}")
    return json.loads(html.unescape(match.group(1)))


def check(name: str, width: int, data: dict) -> list[str]:
    failures = []
    vb = data["vb"]
    for item in data["texts"]:
        label = item["text"] or "(empty)"
        right_limit = vb["w"] - PAD
        if item["cw"] < vb["w"]:
            right_limit = item["cx"] + item["cw"] - PAD
        if item["right"] > right_limit + 0.5:
            failures.append(
                f"{name} @{width}: {label!r} right {item['right']:.1f} > {right_limit:.1f}"
            )
        if item["x"] < item["cx"] + 4 - 0.5:
            failures.append(f"{name} @{width}: {label!r} left {item['x']:.1f} outside card")
        if item["bottom"] > item["cy"] + item["ch"] - 4 + 0.5:
            failures.append(
                f"{name} @{width}: {label!r} bottom {item['bottom']:.1f} outside card"
            )
        fg, bg = item["fill"], item["bg"]
        if fg and bg and fg.startswith("#") and bg.startswith("#"):
            minimum = 3.0 if item["size"] >= 24 else 4.5
            ratio = contrast(fg, bg)
            if ratio < minimum:
                failures.append(
                    f"{name} @{width}: {label!r} contrast {ratio:.2f} < {minimum:.1f}"
                )
    return failures


APP_SCRIPT = """<pre id="app-out"></pre><script>
window.addEventListener("load", () => {
  const maps = Array.from(document.querySelectorAll(".atlas-map"));
  const visible = maps.find((map) => getComputedStyle(map).display !== "none");
  const img = visible.querySelector("img");
  const box = img.getBoundingClientRect();
  const hotspots = Array.from(visible.querySelectorAll(".atlas-hotspot"))
    .filter((button) => !button.hidden)
    .map((button) => {
      const rect = button.getBoundingClientRect();
      return {
        node: button.dataset.node,
        left: (rect.left - box.left) / box.width,
        top: (rect.top - box.top) / box.height,
        width: rect.width / box.width,
        height: rect.height / box.height,
        pxW: rect.width,
        pxH: rect.height,
      };
    });
  document.getElementById("app-out").textContent = JSON.stringify({
    map: visible.classList.contains("map-wide") ? "wide" : "narrow",
    hotspots,
  });
});
</script>"""


def measure_app(width: int) -> dict:
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        (base / "assets" / "architecture").mkdir(parents=True)
        for name in ("light.svg", "dark.svg", "compact-light.svg", "compact-dark.svg"):
            shutil.copyfile(ARCH / name, base / "assets" / "architecture" / name)
        atlas = base / "atlas"
        atlas.mkdir()
        for name in ("atlas.css", "atlas.js", "atlas-data.js"):
            shutil.copyfile(ROOT / "atlas" / name, atlas / name)
        page = (ROOT / "atlas" / "index.html").read_text().replace(
            "</body>", APP_SCRIPT + "\n</body>"
        )
        path = atlas / "index.html"
        path.write_text(page)
        result = subprocess.run(
            [
                CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
                "--hide-scrollbars", f"--window-size={width},1600",
                "--virtual-time-budget=2500", "--dump-dom", path.as_uri(),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
    match = re.search(r'<pre id="app-out">(.*?)</pre>', result.stdout, re.S)
    if not match:
        raise SystemExit(f"chromium produced no app measurement at {width}px:\n{result.stderr[-800:]}")
    return json.loads(html.unescape(match.group(1)))


def intersects(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> bool:
    return not (
        a[0] + a[2] <= b[0]
        or b[0] + b[2] <= a[0]
        or a[1] + a[3] <= b[1]
        or b[1] + b[3] <= a[1]
    )


def check_app(width: int, app: dict, texts: list[dict]) -> list[str]:
    failures = []
    expected = "narrow" if width <= 860 else "wide"
    if app["map"] != expected:
        failures.append(f"app @{width}: showed {app['map']} map, expected {expected}")
    vw, vh = (800, 720) if expected == "wide" else (520, 1260)
    for hotspot in app["hotspots"]:
        rect = (
            hotspot["left"] * vw,
            hotspot["top"] * vh,
            hotspot["width"] * vw,
            hotspot["height"] * vh,
        )
        if rect[0] < -0.5 or rect[1] < -0.5 or rect[0] + rect[2] > vw + 0.5 or rect[1] + rect[3] > vh + 0.5:
            failures.append(f"app @{width}: hotspot {hotspot['node']} outside the illustration")
        if hotspot["pxW"] < 24 or hotspot["pxH"] < 24:
            failures.append(
                f"app @{width}: hotspot {hotspot['node']} is {hotspot['pxW']:.1f}x{hotspot['pxH']:.1f}px"
            )
        for text in texts:
            if intersects(rect, (text["x"], text["y"], text["w"], text["h"])):
                failures.append(
                    f"app @{width}: hotspot {hotspot['node']} overlaps text {text['text']!r}"
                )
    return failures


def screenshot(width: int, out: Path, height: int = 1400) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--hide-scrollbars", f"--window-size={width},{height}",
            "--virtual-time-budget=2500", f"--screenshot={out}",
            (ROOT / "atlas" / "index.html").as_uri(),
        ],
        check=False,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--screenshots", type=Path)
    args = parser.parse_args()
    failures = []
    report = {}
    for asset in ("compact-dark.svg", "compact-light.svg", "mobile.svg", "desktop.svg", "light.svg"):
        svg = (ARCH / asset).read_text()
        report[asset] = {}
        for width in WIDTHS:
            data = measure(svg, width)
            report[asset][width] = data
            failures.extend(check(asset, width, data))

    wide_text = measure((ARCH / "light.svg").read_text(), 768)["texts"]
    narrow_text = measure((ARCH / "compact-light.svg").read_text(), 320)["texts"]
    for width in WIDTHS:
        app = measure_app(width)
        report[f"app@{width}"] = app
        texts = wide_text if width > 860 else narrow_text
        failures.extend(check_app(width, app, texts))
        if args.screenshots:
            screenshot(width, args.screenshots / f"atlas-{width}.png")

    if args.json:
        print(json.dumps(report, indent=2))
    if failures:
        print("FAIL: rendered acceptance")
        for failure in failures:
            print(" -", failure)
        raise SystemExit(1)
    print(f"PASS: rendered text, contrast, containment and hotspots at {len(WIDTHS)} widths")


if __name__ == "__main__":
    main()
