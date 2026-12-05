# Embedded engineering

**Status:** draft for review · **Evidence:** SRC-001, SRC-002, SRC-003 · **Last verified:** 2026-12-05

> This draft is not linked from the public profile. Detailed hardware provenance, schematics, BOMs and manufacturing records are private. The public record supports the system architecture at a product-description level, not a component-level reconstruction.

## 01. Problem

Industrial machine vision has to run close to the machine. Sending raw camera data to a distant data centre introduces latency, bandwidth cost and a dependency on connectivity that is unacceptable for an operator who needs immediate awareness.

## 02. Industrial and commercial context

Black Moth's public product catalogue describes rugged cameras and an embedded vision server for heavy-machinery environments. The system had to work with vehicle power, vibration, temperature, dust and the practical constraints of an installation team.

## 03. My contribution

I held founder, technology and product leadership. My contribution included system decomposition, product definition and the architectural decisions that connected camera hardware, embedded compute, display and recording. The detailed electronics, firmware and manufacturing work was collaborative.

## 04. Team and collaborators

The engineering team included electronics, embedded software, camera integration, display, mechanical and manufacturing contributors. This case study does not claim that I personally designed every circuit, firmware module or enclosure.

## 05. Architecture

At the public-description level, the architecture has four boundaries:

- **Sensing:** rugged camera endpoints with industrial mounting and lenses.
- **Compute:** an embedded vision server that ingests camera streams and performs the required processing.
- **Presentation:** an operator display that combines the available views.
- **Persistence:** continuous recording for operational review.

The important architectural property is that the compute boundary sits with the machine, not at the far end of an unreliable network.

## 06. Engineering decisions and trade-offs

- **Local compute versus central compute.** Local compute reduces latency and connectivity dependence but increases the cost, thermal load and service burden at the machine.
- **General-purpose hardware versus custom electronics.** A general-purpose module shortens development but may not meet environmental or lifecycle requirements.
- **Modularity versus integration.** Clear boundaries make variants and support easier, but every boundary adds power, connectors and failure modes.
- **Recording versus storage endurance.** Continuous recording is operationally valuable but stresses storage, retention and recovery.

## 07. Outcomes

The public record establishes that the commercial system combined rugged cameras, an embedded vision server, an operator display and recording. It does not establish a component-level design, a manufacturing yield or a field failure rate.

## 08. Evidence

- Black Moth systems catalogue: <https://www.blackmoth.com/systems>
- Independent 2016 coverage: Trade Trucks and Roads & Infrastructure (HTTP 403 to automation; browser verification required).

## 09. Known limitations

- No public schematics, BOMs, PCB layouts or firmware design records.
- No public environmental qualification report.
- No public manufacturing or field-reliability dataset.
- This draft should remain unpublished until the owner approves the level of hardware disclosure.

## 10. Lessons and subsequent work

Embedded engineering is the discipline of making a constrained physical environment part of the design. That lesson carries directly into edge infrastructure: the interesting problems are usually power, heat, failure, maintenance and the boundary between the physical and the computational.
