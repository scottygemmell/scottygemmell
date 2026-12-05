# V5 blockers and unresolved dependencies

> Superseded for current status by [`docs/v6/blockers.md`](../v6/blockers.md). This file records the V5-era blockers for traceability.

These items require owner action, external information or approvals. They are recorded here rather than fabricated.

## Brand and identity

- **Refactories formal marketing identity.** The verified product accent is `#62BD1F` from the Viewer stylesheet. A formal public marketing palette and logo usage guide have not been supplied. The steel/silver treatment is a provisional diagram substrate only.
- **Black Moth formal marketing manual.** The green `#62BD19` is verified from product UI source, not a formal brand manual.
- **Approved product imagery.** The Black Moth illustrations are original capability pictograms, not authentic product renders.

## Publications

- **LinkedIn article permalinks.** Titles and dates are recorded in `data/publications.yaml`, but canonical URLs are not verified. The public catalogue marks them `permalink_pending`; no URLs are guessed.
- **ORCID record.** The link appears on the live GitHub profile, but the record has not been independently reviewed. It is recorded as `profile_link_present_record_not_independently_verified`.

## Historical achievements

The following reported milestones are recorded as `draft` because a primary source has not been recovered:

- 2014 J.J. Richards & Sons partnership.
- June 2016 topVIEW surround-vision announcement.
- August 2016 SRXGlobal electronics manufacturing agreement.
- 2018 mining-industry coverage.

The 2016 public launch is approved against two independent industry articles. Automated access to those articles returns HTTP 403 and requires browser verification. The reported fleet size of over 1,500 vehicles is not presented as a verified installation count.

## External destinations

- `tradetrucks.com.au` and `roadsonline.com.au` reject automated requests with HTTP 403.
- Some corporate marketing destinations may be unavailable or behind bot protection.

## Account-level publication

- The current `gh` token has `repo`, `read:org` and `gist`, but not `user`. Updating the biography, name, location or social accounts requires:

```sh
gh auth refresh -h github.com -s user
```

- Pinned repositories are currently upstream forks (`iced-rs/iced`, `zed-industries/zed`). Replacing them requires an approved list of public original evidence.
- The live profile status is `Testing`; status text is not managed by the deployment tooling.

## Case studies with limited public evidence

- `embedded-engineering.md` — public evidence is limited to product descriptions and independent coverage. Hardware schematics, BOMs and detailed provenance are private.
- `fleet-intelligence.md` — describes an architectural direction; it is not a deployed cross-company integration.
- `durable-infrastructure.md` — Passivations and Oxides public evidence is limited. The repository is private and selected results require approval.

## Website, atlas and public demonstrations

- No personal domain has been selected or verified.
- GitHub Pages has not been enabled for the profile repository.
- No independent public flagship repositories have been created. Creating empty repositories simply to populate pins is explicitly out of scope.
- Interactive atlas performance targets are targets, not measured results.

## Independent review

- A 10/10 score cannot be awarded by the implementing agent. Independent visual inspection, accessibility review and usability feedback are outstanding.

## Licensing and attribution

- The repository content licence is not specified by the owner. Do not assume that the profile text, SVG assets or portfolio case studies are licensed for reuse.
- Any third-party imagery, fonts or product renders must be approved before inclusion. The current atlas uses original pictograms and system fonts only.
