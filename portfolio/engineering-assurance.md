# Engineering assurance

**Status:** published · **Evidence:** SRC-005, SRC-006 · **Last verified:** 2026-12-05

## 01. Problem

Technical claims are easy to make and difficult to verify. A performance number without its conditions, a capability without its limits, or a test result without its failure history is not engineering evidence.

## 02. Industrial and commercial context

Patinas operates in industrial video transport, where buyers need to understand what was measured, under which conditions, and what the result does not prove. The public claim table is the approved projection of an internal claim register.

## 03. My contribution

My contribution is engineering governance: requiring each public figure to have a claim ID, a measurement condition and a stated limit, and requiring failures to remain in the record after correction.

## 04. Team and collaborators

The evidence depends on test, transport, media, product and documentation contributors. The assurance practice is organisational, not a single-person achievement.

## 05. Architecture

The public assurance model has four parts:

- **Claim identity.** Every published figure carries an ID such as CL-2026-001.
- **Classification.** Measured, Verified, Recorded and In validation are treated differently.
- **Limits.** Each claim states what it does not prove.
- **Traceability.** The public table points to the evidence summary; the detailed register remains private.

## 06. Engineering decisions and trade-offs

- **Transparency versus commercial confidentiality.** Publishing limits and failures builds trust but exposes weaknesses.
- **Precision versus accessibility.** Claim IDs and conditions are less memorable than a headline number, but they prevent drift.
- **Speed versus review.** A claim cannot be published until it has been classified and checked.
- **Automation versus authority.** Automated checks can detect missing fields; they cannot decide whether a claim is commercially approved.

## 07. Outcomes

The public record includes:

- A claim-evidence table with measured values and stated limits.
- A real CometMX-180A camera bench test recorded as CL-2026-009.
- An acceptance failure, CL-2026-007, retained in the public record and corrected the same day.
- A clear distinction between Production, Preview and Experimental capabilities.

## 08. Evidence

- <https://rustysockets.io/patinas/claims/>
- <https://rustysockets.io/patinas/evidence/>

## 09. Known limitations

- The underlying evidence register and rig data are private.
- The public table is an approved projection, not an external certification.
- The practice has been applied to Patinas; it is not claimed as an accredited standard.

## 10. Lessons and subsequent work

Passing tests is not the same as proving a capability. The durable contribution is the discipline: explicit intent, bounded authority, observable behaviour, deterministic foundations, verifiable evidence and honest limitations. That discipline is the basis for the proposed public engineering assurance standard.
