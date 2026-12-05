# Industrial vision

**Status:** published · **Evidence:** SRC-001, SRC-002, SRC-003 · **Last verified:** 2026-12-05

## 01. Problem

Heavy industrial machines create dangerous blind spots and incomplete operator awareness. The engineering problem is not simply attaching a camera: it is delivering a dependable visual system that survives vibration, dust, weather, electrical noise and the operational realities of a working site.

## 02. Industrial and commercial context

Black Moth developed industrial vision technology for heavy vehicles and machinery. The public record includes the 2016 launch of the system and independent coverage in Australian heavy-vehicle and road-infrastructure publications. The public product catalogue now describes the cometMX-360 multi-camera awareness system, cometMX-180 cameras and cometMX-6R vision servers.

## 03. My contribution

I founded Black Moth and held technology and product leadership. My contribution covered problem definition, system architecture, product direction and commercialisation. I did not perform every engineering task personally; the work depended on a team of hardware, software, manufacturing and field-support specialists.

## 04. Team and collaborators

The system required camera hardware, embedded computing, display integration, recording, vehicle installation, manufacturing partners and field support. Those contributions are acknowledged as collaborative. This case study does not assign sole authorship of the product to one person.

## 05. Architecture

At the architectural level, the system combines:

- Rugged camera endpoints mounted around the machine.
- An embedded vision computer that ingests and processes camera streams.
- An operator display that presents the combined view in the cab.
- Continuous recording for review and operational evidence.
- A multi-camera awareness layer that combines individual camera views into a wider understanding of the machine's surroundings.

The public catalogue describes the cometMX-360 as combining cometMX-180 series cameras with cometMX-6R vision servers, including configurable interfaces and offboard integration APIs.

## 06. Engineering decisions and trade-offs

The central trade-offs were physical rather than abstract:

- **Ruggedness versus image quality.** Enclosures, mounting and lens selection constrain what can be captured.
- **Latency versus processing depth.** A useful operator view must arrive soon enough to support action.
- **Integration versus replacement.** The system has to coexist with existing vehicles, displays and operational practice.
- **Coverage versus cost.** More cameras improve awareness but increase bandwidth, compute, installation and maintenance burden.

## 07. Outcomes

- Industrial vision technology was publicly launched in 2016 and covered by independent industry publications.
- The public product catalogue describes a multi-camera system built from rugged cameras and an embedded vision server.
- The technology addressed operator awareness in heavy-machinery environments, not a generic consumer camera use case.

No installation count, fleet-size figure or customer deployment count is claimed here. The reported J.J. Richards fleet size is not treated as a verified installation count.

## 08. Evidence

- [Industrial engineering history](industrial-engineering-history.md) — chronology from the 2012 J.J. Richards engagement through topVIEW and the SRXGlobal manufacturing agreement.
- Black Moth systems catalogue: <https://www.blackmoth.com/systems>
- Trade Trucks coverage: <https://www.tradetrucks.com.au/black-moth-unveils-vision-system-for-heavy-vehicles/>
- Roads & Infrastructure coverage: <https://roadsonline.com.au/innovative-blind-spot-prevention-system-assists-heavy-vehicle-operators/>

Both independent articles reject automated requests with HTTP 403. They require browser verification.

## 09. Known limitations

- The public evidence establishes a product description and independent 2016 coverage, not a formal performance qualification.
- The exact development commencement date, J.J. Richards partnership and other historical milestones are recorded as draft until primary sources are recovered.
- Proprietary schematics, BOMs, manufacturing data and customer deployment records are not public.

## 10. Lessons and subsequent work

The enduring lesson is that physical-world intelligence is constrained by installation, maintenance, human factors and commercial support. That perspective now informs the infrastructure and governance work: intelligence is only useful when the system around it is dependable, observable and accountable.
