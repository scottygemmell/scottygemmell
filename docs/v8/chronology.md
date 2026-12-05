# V8 — Illustrated engineering chronology

The industrial chronology is a generated artifact, not hand-drawn decoration. It
is produced from `data/chronology.yaml` and rendered as compact and desktop
timelines in light and dark themes.

- Generator: `scripts/build_chronology.py` (`--check` verifies reproducibility).
- Assets: `assets/architecture/chronology-{light,dark}.svg` and
  `assets/architecture/chronology-desktop-{light,dark}.svg`.
- Accessible description: `assets/architecture/chronology-description.md`.
- Source data: `data/chronology.yaml`.

Each milestone cites a source record and declares whether it is independently
documented or self-reported. The validation rejects unknown evidence, incompatible
classifications and low-contrast assets.

The illustration is conceptual. It does not imply installation counts, a
deployed integration or an independent audit of sponsored features.
