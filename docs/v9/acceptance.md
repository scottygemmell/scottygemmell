# V9 presentation correction — acceptance

## Scope

This tranche corrects the presentation defects identified in the independent V9
review. The engineering artwork itself is unchanged.

## Changes

- The title is now **EXPERIENCE, ENGINEERED.** in the generated SVGs, the README
  heading, the interactive application and the accessible description.
- The vertical variants (`compact-dark.svg`, `compact-light.svg`, `mobile.svg`)
  use full-width illustrations above the capability labels, with consistent
  12-unit internal padding and no side-by-side text column.
- The subtitle is split into two lines so it stays inside the canvas at narrow
  widths.
- The light variants keep the graphite plates behind the illustrations.
- Shared `<style>` and gradient definitions are extracted from `desktop.svg`
  rather than duplicated in the generator.
- The README shows the full desktop illustration at `min-width: 900px` and the
  vertical composition below that.
- The Atlas application has two maps: a wide desktop map above 860 pixels and a
  narrow vertical map below it. Each has eleven hotspots bound to engineering
  objects, not to the adjacent labels.

## Measured acceptance

`scripts/browser_acceptance.py` renders the assets and the application in
Chromium at 320, 390, 520, 768 and 1440 pixels and asserts:

- no text bounding box exceeds its card or the canvas;
- no text falls outside its card vertically;
- every text element meets WCAG AA contrast against its container;
- the application shows the desktop map above 860 pixels and the vertical map
  below it;
- every hotspot lies inside the illustration;
- every hotspot is at least 24 by 24 CSS pixels;
- no hotspot intersects any text bounding box.

Result on the merged revision: **PASS** at all five widths, with 11 hotspots per
map.

## Rendered evidence

Chromium screenshots of the served application:

- `docs/v9/renders/atlas-320.png`
- `docs/v9/renders/atlas-390.png`
- `docs/v9/renders/atlas-520.png`
- `docs/v9/renders/atlas-768.png`
- `docs/v9/renders/atlas-1440.png`

## Limits

- The rendered checks measure geometry and contrast. They are not a substitute
  for an independent visual critique or a usability study.
- Assistive-technology testing has not been performed.
- GitHub's handling of the width-based `<picture>` media queries must be
  confirmed on the served profile; the repository assets and the hosted
  application are verified independently.
