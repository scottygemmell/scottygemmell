# Fleet intelligence

**Status:** research direction · **Evidence:** SRC-001, SRC-004, SRC-007 · **Last verified:** 2026-12-05

> This is a conceptual architecture, not a deployed integration. Black Moth, RustySockets and Refactories are not presented as one certified platform.

## 01. Problem

A machine can observe its immediate surroundings, but a fleet operator needs to understand the state of many machines, the conditions they are operating in and the decisions that follow. The problem is not another dashboard; it is a reliable path from physical observation to accountable operational action.

## 02. Industrial and commercial context

Heavy-vehicle fleets in waste management, mining and road maintenance operate across changing networks, remote sites and multiple operational systems. A useful fleet architecture has to tolerate intermittent connectivity and preserve the difference between what was observed, what was inferred and what was decided.

## 03. My contribution

My contribution is architectural: defining the boundaries between perception, transport, knowledge and governance, and insisting that evidence and authority remain explicit across those boundaries. This is a research direction informed by the industrial and infrastructure work, not a claim that an integrated fleet product has been deployed.

## 04. Team and collaborators

Any future implementation would require vehicle integration, edge computing, network engineering, data modelling, operational design and governance participation. The conceptual architecture depends on those disciplines; it is not a single-person product claim.

## 05. Architecture

The direction can be described as four layers:

- **Perception at the machine.** Cameras and sensors observe the local environment.
- **Dependable transport.** Patinas-style edge-to-hub transport preserves eligible data across difficult networks.
- **Operational knowledge.** Events, media and relationships are represented in a temporal graph.
- **Governed action.** Policy checks and provenance determine what may happen and record what did happen.

The layers are connected by contracts, not by a claim of a single deployed product.

## 06. Engineering decisions and trade-offs

- **Edge autonomy versus central coordination.** Local decisions survive outages but complicate consistency and governance.
- **Rich observation versus bandwidth.** More sensor data improves understanding but increases transport and storage cost.
- **Shared knowledge versus tenant isolation.** A fleet-wide graph is useful but must preserve organisational and commercial boundaries.
- **Automation versus authority.** A system may recommend or act only within explicitly granted authority.

## 07. Outcomes

No integrated fleet deployment is claimed. The component capabilities are evidenced separately:

- Black Moth describes industrial perception and multi-camera awareness.
- Patinas publishes transport evidence and a real-camera bench test.
- Refactories describes a knowledge-graph platform for governed execution and provenance.

## 08. Evidence

- <https://www.blackmoth.com/systems>
- <https://rustysockets.io/patinas/claims/>
- <https://refactories.io>

## 09. Known limitations

- The integration is conceptual, not deployed.
- Cross-company data contracts, tenancy and commercial terms are not established publicly.
- No customer fleet, installation count or operational availability figure is claimed.

## 10. Lessons and subsequent work

The useful question is not "can these systems be connected?" but "what must be true before the connection is trustworthy?" That requires explicit contracts, observable failure, preserved provenance and bounded authority. Those are the next engineering problems to demonstrate publicly.
