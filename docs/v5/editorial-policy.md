# V5 editorial and evidence policy

## Classification

| Classification | Meaning | Publication treatment |
|---|---|---|
| `independently_documented` | Credible external reporting | May be published with the source and date |
| `commercially_demonstrated` | Approved deployment or commercial record | May be published within the approved scope |
| `publicly_demonstrated` | Reproducible or inspectable by visitors | May be published with the public location |
| `engineering_verified` | Applicable engineering test, acceptance gate or assessment | May be published with the claim ID and limits |
| `self_reported` | Attributed to Scott or the organisation | May be published as an organisational description, not as independent proof |
| `research` | Experimental or exploratory work | Must be labelled research and must not imply production readiness |
| `planned` | Not yet implemented | Must not appear as an achievement |

## Publication gate

1. Every material claim resolves to an approved registry record.
2. `publication_status` must be `approved`; `draft`, `blocked` and `withdrawn` records are excluded from generated public pages.
3. `last_verified` must be present for approved records.
4. Automated link checks may report `403` or authentication challenges as unresolved, not as proof that a destination is broken.
5. A claim must not be promoted between classifications automatically.
6. Personal contribution must be attributed explicitly. Team and collaborator contributions must not be reassigned to Scott.
7. No claim may imply a deployed integration, commercial qualification or certification that is not evidenced.
8. Article URLs are never guessed. A publication with no verified canonical URL stays `permalink_pending`.
9. Restricted engineering evidence is not published. The public claim table or an approved summary is used instead.
10. LinkedIn, pinned repositories and profile fields are separate publication surfaces and require separate verification.

## Attribution categories

- Origination
- Architecture
- Engineering
- Research
- Commercialisation
- Leadership
- Governance

Use only the categories supported by the record. Do not claim sole authorship of collaborative work.

## Change control

- Public profile changes are made on a branch and opened as a pull request.
- Generated files must be reproducible from the approved data.
- The release manifest records commit SHA, asset digests, validation results and unresolved external dependencies.
- Account-level changes require the `user` OAuth scope and explicit owner approval.
