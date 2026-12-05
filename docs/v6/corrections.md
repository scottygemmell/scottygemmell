# V6 corrections

This document maps the independent V5 review findings to the V6 implementation.

| Finding | Status | Correction |
|---|---|---|
| V5-R01 Unapproved drafts published | Fixed | Removed `embedded-engineering.md`, `fleet-intelligence.md` and `durable-infrastructure.md` from the public repository; preserved them in a local private-drafts workspace; added a publication allowlist and negative-control tests. |
| V5-R02 Evidence registry not authoritative | Fixed | Added separate provenance, accessibility, evidence type and verification dimensions; duplicate ID rejection; approval-without-verified-source rejection; publication-status validation; atlas evidence integrity checks; negative controls. |
| V5-R03 Light-theme contrast failures | Fixed | Light headings now use accessible dark green, dark rust and dark steel text; information-flow labels use dark teal. Validator checks WCAG contrast and 320px label sizes. |
| V5-R04 Manifest could claim unexecuted validation | Fixed | `build_release_manifest.py` now executes every validation command, records exit codes, durations, output digests and environment; `verify_release_manifest.py` checks the evidence. A negative test rejects a manifest with no execution records. |
| V5-R05 Historical milestones blocked | Fixed | Recovered and added 2012, 2014, 2016 topVIEW, 2016 SRXGlobal, 2018 and 2022 sources. Added `portfolio/industrial-engineering-history.md` with evidence types, contribution and limits. |
| V5-R06 Atlas not publicly hosted | Fixed | GitHub Pages enabled at <https://scottygemmell.github.io/scottygemmell/>; interactive atlas at <https://scottygemmell.github.io/scottygemmell/atlas/>. |
| V5-R07 Illustration not interactive / evidence not navigable | Fixed in source | Added percentage-positioned graphical hotspots for Black Moth, RustySockets, Refactories and personal scope. Evidence IDs now link to public sources. Personal-scope documentation uses an absolute GitHub URL. Browser interaction tests remain outstanding. |
| V5-R08 Individual contribution evidence | Partially fixed | Homepage achievements now lead with contribution-focused language; engineering history states founder/CEO, product architecture, manufacturing strategy and collaborative team limits. Precise contribution approval remains an owner task. |
| V5-R09 Brand tokens not governing artwork | Partially fixed | `build_assets.py` now loads `data/brand-tokens.yaml` for company colours and accessible light-theme text tokens. The desktop SVG remains a maintained source; a full component library is still future work. |
| V5-R10 Link validation could not fail | Fixed | HTTP 404/410 are now confirmed broken links and fail the gate; 401/403/429 and network errors remain explicitly unresolved. |
| V5-R11 Publication catalogue unlinked | Fixed | Recovered five canonical LinkedIn article URLs; all returned HTTP 200 on 2026-12-05. The homepage now links three selected publications and the full catalogue. |
| V5-R12 Account branding and pins | Blocked | The current `gh` token lacks the `user` scope. Biography, status, pinned repositories and LinkedIn settings require owner action. |

## Additional improvements

- README hierarchy now places the atlas before achievements, limits the homepage to three selected achievements, adds the engineering history, and keeps supporting evidence in case studies.
- Publication containment is enforced by `data/publication-policy.yaml`, not merely by a README filter.
- Atlas data includes a source index so evidence identifiers resolve to public sources.
- Negative controls cover duplicate IDs, unapproved records, unauthorised portfolio files, broken internal links, invalid brand colours, low contrast, modified generated files, unknown atlas relationships and unverified manifest claims.
