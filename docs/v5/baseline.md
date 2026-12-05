# V5 baseline capture

Captured 2026-12-05 before V5 implementation.

## Repository

- Repository: `scottygemmell/scottygemmell`
- Visibility: public
- Default branch: `main`
- Baseline commit: `0b02e2dd9df98056d63d64208585ef0222ad7d33`
- Commit message: `Publish professional profile V4`
- Published files:
  - `README.md` — 7,972 bytes, blob SHA `d0330fc0e62ac74957ea11819092c1defa79785c`
  - `assets/architecture.svg` — 12,674 bytes, blob SHA `0039fdf845e0a1a8eab0b6a73edcacf413895cb0`

## Account fields observed live

- Name: Scott Gemmell
- Bio: `Head Honcho at @blackmothvision @refactories-io @rustysockets`
- Company: Black Moth Group
- Location: Brisbane, Australia
- Website: `www.blackmoth.com`
- LinkedIn social link: `https://www.linkedin.com/in/scottjgemmell/`
- ORCID link present on the profile: `https://orcid.org/0009-0008-6596-806X`

## Pinned repositories observed live

- `iced-rs/iced`
- `zed-industries/zed`

These are upstream forks, not original public engineering evidence. Replacing them is a separate profile-settings task.

## Authentication state

`gh auth status` reports an OAuth token for `scottygemmell` with scopes:

- `gist`
- `read:org`
- `repo`

The token does **not** include `user`, so profile biography and social-account writes are blocked until the owner runs:

```sh
gh auth refresh -h github.com -s user
```

## Publication state

- The live profile page renders the V4 README.
- The live profile status is `Testing`; the deployment tooling does not manage status text.
- Individual LinkedIn article permalinks are not yet recovered.
- Automated requests to the Trade Trucks and Roads & Infrastructure articles return HTTP 403; they require browser verification.
- Refactories' formal public marketing identity is not verified beyond the Viewer's green default accent.

## Baseline conclusion

The live profile is a public two-file V4 README repository. V5 must preserve the existing commit history, publish through a reviewable branch and PR, and avoid implying that the three ecosystems are one deployed platform.
