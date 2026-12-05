# Engineering Systems Atlas — web application

An accessible, dependency-free static atlas of the engineering capabilities and public evidence in this repository.

## Run locally

From the repository root:

```sh
python3 -m http.server 8000
```

Open <http://localhost:8000/atlas/>.

## What it does

- Five views: Overview, Engineering, Research, Assurance and Commercial.
- Every capability exposes the node contract: ecosystem, discipline, description, problem solved, maturity, evidence IDs, public documentation and relationships.
- Relationships are explicitly marked as conceptual where they are not deployed interfaces.
- Keyboard navigation, visible focus, reduced-motion support and a static accessible description fallback.
- No telemetry, no third-party scripts and no synthetic live data.

## Data generation

`atlas/atlas-data.js` is generated from `data/atlas.yaml`:

```sh
python3 scripts/build_atlas.py
python3 scripts/build_atlas.py --check
```

## Hosting

GitHub Pages is **not enabled** for this repository yet. The application is in the repository and can be served locally. When Pages is approved, publish the repository root so the atlas is available at:

`https://scottygemmell.github.io/scottygemmell/atlas/`

Enabling Pages and selecting a personal domain are recorded as owner actions in `docs/v5/blockers.md`.

## Performance and accessibility status

The initial application is approximately 22 KB of HTML, CSS and JavaScript, excluding the architecture SVG. No performance measurement has been claimed against the V5 targets. The static SVG and text fallback are available without JavaScript.

## Scope

This is a conceptual engineering atlas, not a deployed topology. It does not provide live telemetry, and it does not imply that Black Moth, RustySockets and Refactories are one integrated platform.
