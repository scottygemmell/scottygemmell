# V6 blockers and owner actions

These items remain unresolved and are not claimed as complete.

## Account-level publication

- The current `gh` token has `repo`, `read:org` and `gist`, but not `user`. Updating the biography, name, location or social accounts requires:

```sh
gh auth refresh -h github.com -s user
```

- Profile status still reads `Testing`.
- Pinned repositories are upstream forks (`iced-rs/iced`, `zed-industries/zed`). A public evidence-backed pin list requires owner approval.
- LinkedIn headline, featured items and about copy have not been changed. The recommended headline and featured ordering are in the V5 review; publication authority remains with the owner.

## Brand and evidence approvals

- Refactories' formal marketing identity is not verified. The Viewer green `#62BD1F` is verified; steel/silver is a provisional diagram substrate.
- Black Moth's formal brand manual is not available. Green `#62BD19` is verified from product UI source.
- Detailed hardware, Passivations and Oxides evidence remains private. The related case studies are held in the local private-drafts workspace and are not published.
- Precise individual contribution attribution for historical work requires owner review. The public history uses founder/CEO, product architecture and manufacturing strategy only where the sources support it.

## Website and demonstrations

- GitHub Pages is enabled for this repository, but no personal domain has been selected or verified.
- The Atlas is live, but browser interaction, performance, contrast and assistive-technology tests have not been run against the hosted application.
- No independent public flagship repositories have been created. The profile repository contains the portfolio and Atlas, but not standalone reproducible demonstrations.
- Atlas performance targets are targets, not measured results.

## Governance

- Repository content licence is not specified.
- The release manifest records local execution evidence. CI verification is a separate check; the manifest itself is not an external attestation.
- A 10/10 assessment cannot be awarded by the implementing agent. Independent visual, accessibility and usability review remains outstanding.

## Current live state

- Profile repository: <https://github.com/scottygemmell/scottygemmell>
- Hosted site: <https://scottygemmell.github.io/scottygemmell/>
- Interactive Atlas: <https://scottygemmell.github.io/scottygemmell/atlas/>
