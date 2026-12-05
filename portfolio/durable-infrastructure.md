# Durable infrastructure

**Status:** draft for review · **Evidence:** none public · **Last verified:** 2026-12-05

> Passivations and Oxides are private research and development. This case study describes design intent and engineering constraints; it is not linked from the public profile and does not claim a released capability.

## 01. Problem

Media and events are only useful if they survive interruption. A recorder must preserve ordered data across crashes, storage pressure, process restarts and power loss. An event system must preserve order, support replay and handle duplicates without corrupting downstream state.

## 02. Industrial and commercial context

Industrial video and operational events are often generated at the edge, where storage is finite and maintenance access is limited. The system must degrade predictably rather than losing the entire record when one component fails.

## 03. My contribution

My contribution is architectural: defining storage and event boundaries, recovery expectations, resource limits and the evidence needed to call a behaviour verified. Detailed implementation is collaborative and private.

## 04. Team and collaborators

The work depends on storage, media, event, testing and operations contributors. This draft does not assign sole authorship.

## 05. Architecture

At the design level:

- **Media segments** are written as ordered units with retention and recovery metadata.
- **Storage profiles** separate hot recording from longer-term retention.
- **Event publication** assigns a sequence and preserves enough identity to detect duplicates.
- **Replay** reconstructs state from the ordered record rather than relying on an implicit current-state store.
- **Resource bounds** make backpressure and failure behaviour explicit.

## 06. Engineering decisions and trade-offs

- **Throughput versus durability.** Larger write batches improve throughput but increase the loss window on failure.
- **Ordering versus parallelism.** Strict order simplifies replay but limits concurrency.
- **Retention versus cost.** Keeping more media improves evidence but increases storage and operational burden.
- **Recovery versus complexity.** Crash recovery must be testable, not merely described.

## 07. Outcomes

No public outcome is claimed. The value of this draft is to make the engineering questions explicit and to define the experiments that would justify a public case study.

## 08. Evidence

None public. The repository and selected results require owner approval before disclosure.

## 09. Known limitations

- No public source, test report or reproducible demonstration.
- No performance figures or qualification claims.
- The draft should remain unpublished until evidence is approved.

## 10. Lessons and subsequent work

Durability is a property of the whole path: write, flush, index, recover and replay. The public engineering task is to demonstrate interruption and recovery with a reproducible experiment rather than assert resilience.
