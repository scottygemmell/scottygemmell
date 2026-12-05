# Enterprise intelligence

**Status:** published · **Evidence:** SRC-007 · **Last verified:** 2026-12-05

## 01. Problem

Organisations usually know more than their systems can use. Records live in PLM, commerce, messaging and document stores; decisions are made in meetings; the relationships between an event, the policy that applied and the action that followed are rarely preserved in one traceable path.

## 02. Industrial and commercial context

Refactories is a knowledge-graph platform for governed execution, provenance and integration. The public site describes the platform as connecting what systems record with the work that has to happen next.

## 03. My contribution

I founded Refactories and led architecture and product direction. My contribution includes the conceptual separation between the graph, the execution layer and the provenance record. Implementation and operations depend on the engineering team.

## 04. Team and collaborators

The platform requires graph, backend, frontend, integration, security and operations contributors. This case study does not claim sole authorship.

## 05. Architecture

The public description identifies four capabilities:

- **Knowledge organisation.** Model entities, relationships and lifecycle in a graph rather than rebuilding joins in every application.
- **Governed execution.** Events pass through validation, enrichment and routing; policy checks constrain what may happen.
- **Provenance and audit.** Activity and genealogy remain attached to the outcome, so a decision can be traced to the event, policy and record that informed it.
- **Integration without a rebuild.** Connect existing systems and expose a consistent contract.

The public site also distinguishes the public marketing surface from the authenticated application at `app.refactories.io`.

## 06. Engineering decisions and trade-offs

- **Graph versus relational model.** A graph makes relationships and traversal explicit, but requires discipline in modelling and query design.
- **Flexible execution versus bounded authority.** More automation creates more need for explicit policy and evidence.
- **Shared knowledge versus tenant isolation.** A connected estate is valuable but must preserve organisational boundaries.
- **Traceability versus storage.** Keeping provenance increases storage and design complexity, but makes decisions defensible.

## 07. Outcomes

- Refactories publicly describes a working platform, not only a concept.
- The public site explains knowledge organisation, governed execution, provenance and integration.
- The authenticated application is a separate surface; public pages do not contain tenant data.

No customer count, deployment scale or certified integration with Black Moth or RustySockets is claimed.

## 08. Evidence

- <https://refactories.io>

## 09. Known limitations

- The public evidence is a platform description, not an independent audit.
- Refactories' formal marketing identity is not fully verified; the Viewer's default green accent is the only verified colour reference.
- No public customer deployment count or quantified outcome is claimed.

## 10. Lessons and subsequent work

The interesting enterprise problem is not storing more information; it is connecting information to authority and action without losing provenance. The next public work should demonstrate a synthetic governed workflow with explicit allow/deny decisions and an inspectable evidence trail.
