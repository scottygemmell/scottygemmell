# Resilient media transport

**Status:** published · **Evidence:** SRC-004, SRC-005, SRC-006, SRC-008 · **Last verified:** 2026-12-05

## 01. Problem

Live video is most valuable when the network is least cooperative. Packet loss, reordering, latency and outages produce frozen frames, missing data and lost situational awareness precisely when operators need it.

## 02. Industrial and commercial context

Patinas is a RustySockets product for resilient camera-video transport across demanding mine-site and industrial networks. The public site describes the system as protecting the edge-to-hub transport leg without requiring replacement of compatible cameras or video-management systems.

## 03. My contribution

I founded RustySockets and led the systems architecture. My contribution includes the architectural distinction between the unmodified camera and VMS endpoints, the protected transport leg, recovery policy and the evidence discipline used to publish claims. Implementation depends on the engineering team and the supporting components.

## 04. Team and collaborators

The work depends on transport, media, storage, testing, observability and product contributors. The public claim table is an organisational evidence asset, not a solo performance record.

## 05. Architecture

The public architecture is:

1. An existing camera sends RTSP to a Patinas edge proxy.
2. The edge proxy prepares and protects the stream.
3. The stream crosses a mutually authenticated QUIC connection over a variable network.
4. A Patinas hub recovers eligible missing data.
5. An RTSP bridge delivers the available stream to an existing VMS.

A complete network outage still interrupts live video. The system recovers what the network allows within a bounded window.

## 06. Engineering decisions and trade-offs

- **Keep the endpoints.** Protecting the transport leg avoids replacing cameras and VMS software.
- **Bounded recovery.** Recovery is limited by a defined window rather than promising infinite repair.
- **Authenticated transport.** Patinas endpoints verify each other; a relay can drop traffic but should not read or silently alter it.
- **Evidence before claims.** Every published figure is tied to a claim ID and its conditions.

## 07. Outcomes

The public claim table records controlled impairment results and a real CometMX-180A camera bench test. Recorded claims include:

- CL-2026-001: controlled pit-network delivery ratio.
- CL-2026-002: bounded-impairment p95 transport latency.
- CL-2026-004: zero mid-run re-dials under the storm profile.
- CL-2026-009: a live CometMX-180A camera carrying its own RTSP stream over QUIC with FEC and ARQ.
- CL-2026-007: an acceptance failure retained in the public record, corrected and re-verified.

## 08. Evidence

- <https://rustysockets.io/patinas/>
- <https://rustysockets.io/patinas/claims/>
- <https://rustysockets.io/patinas/evidence/>
- <https://rustysockets.io/patinas/docs/>

## 09. Known limitations

- The figures are laboratory results under named conditions, not an uptime guarantee.
- The transport leg is Preview; the video-recovery engine, integration interfaces and managed device licensing have different maturity levels.
- A complete outage still interrupts live video.
- Camera-side and VMS-side links keep their own security requirements.
- The underlying evidence register is private; the public claim table is the approved projection.

## 10. Lessons and subsequent work

The distinctive engineering principle is to make the failure boundary explicit. A system that says "we recover eligible loss within this window, and here is the evidence" is more trustworthy than a system that promises continuity. That principle now informs the wider assurance and governance work.
