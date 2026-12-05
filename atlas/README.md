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

GitHub Pages is enabled for this repository. The atlas is live at:

<https://scottygemmell.github.io/scottygemmell/atlas/>

The site root is <https://scottygemmell.github.io/scottygemmell/>. A personal domain has not yet been selected.

## Performance and accessibility status

The initial application is approximately 24 KB of HTML, CSS and JavaScript, excluding the architecture SVG. No performance measurement has been claimed against the V6 targets. The static SVG and text fallback are available without JavaScript. Browser interaction, contrast and assistive-technology tests on the hosted application remain outstanding.

## Interaction

The compact atlas image exposes eleven component-level hotspots: the three
Black Moth capabilities, the four RustySockets capabilities (including the
`preserved evidence` marker), the three Refactories capabilities and the personal
architectural rail. Selecting a component opens the same accessible detail panel
as the capability list.

Hotspots are synchronised with the active view: components outside the selected
mode are hidden and removed from the tab order, and the list, hotspot and detail
selection stay consistent. Evidence identifiers link to the public source records
where a URL is available.

## Scope

This is a conceptual engineering atlas, not a deployed topology. It does not provide live telemetry, and it does not imply that Black Moth, RustySockets and Refactories are one integrated platform.
