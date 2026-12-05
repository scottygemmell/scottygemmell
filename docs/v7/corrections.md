# V7 corrections

This release closes the V6 review findings that were bounded and verifiable. It is
not an independent assessment.

| Finding | Priority | Status | Evidence |
|---|---|---|---|
| V6-R01 Publication containment only scanned top-level portfolio files | P0 | Fixed | `data/public-files.yaml` is an explicit allowlist; `validate_registry.py` rejects any unlisted file in the tree; negative controls inject files inside and outside `portfolio/`. |
| V6-R02 Evidence approval accepted any one verified source | P1 | Fixed | Achievements declare `claim_type`; evidence items declare `applicability`; validation checks evidence-type/classification compatibility and claim-type support. |
| V6-R03 Contrast checked predefined pairs | P1 | Partially fixed | Compact light and dark assets are checked per text element against the smallest containing rect. Full browser rendering and clipping tests remain outstanding. |
| V6-R04 Manifest did not reject unexpected files | P1 | Fixed | `verify_release_manifest.py` requires exact set equality between the manifest and the tree, and binds each entry to the content commit when a checkout is present. |
| V6-R05 Atlas validation did not check every relationship target | P1 | Fixed | `validate_registry.py` checks relationship targets, hotspot targets and mode reachability; negative controls mutate both generated data and the HTML. |
| V6-R06 Hotspots selectable outside the active mode | P1 | Fixed | `atlas.js` hides and disables hotspots outside the active mode and keeps mode, list, hotspot and detail selection synchronised. |
| V6-R07 Link extraction missed autolinks and HTML links | P1 | Fixed | `probe_links` extracts Markdown inline links, Markdown autolinks and HTML `href`/`src`. |
| V6-R08 Four regional hotspots only | P2 | Improved | The compact atlas now exposes eleven component-level hotspots; the capability list remains an equivalent accessible control. |

## What changed for visitors

The Atlas illustration is now the interface: ten engineering components plus the
personal architectural scope are individually selectable, and the active view
controls which components are reachable. The profile README points visitors to
component-level inspection.

## What did not change

- No proprietary repository or restricted evidence was published.
- No integration between Black Moth, RustySockets and Refactories is implied.
- No performance measurement is claimed.
