#!/usr/bin/env python3
"""Generate README.md from the approved V6 evidence registry."""
from __future__ import annotations

import argparse
import os
import re
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("PROFILE_ROOT", Path(__file__).resolve().parents[1]))
DATA = ROOT / "data"


def load(name: str):
    return yaml.safe_load((DATA / name).read_text())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    identity = load("identity.yaml")
    achievements = load("achievements.yaml")["achievements"]
    capabilities = load("capabilities.yaml")
    projects = load("projects.yaml")["projects"]
    publications = load("publications.yaml")["publications"]

    approved = {a["id"]: a for a in achievements if a["publication_status"] == "approved"}
    featured_ids = identity.get("featured_achievements") or list(approved)[:3]
    featured = [approved[i] for i in featured_ids if i in approved]

    lines: list[str] = []
    lines.append(f"# {identity['name']}")
    lines.append("")
    lines.append("**" + " · ".join(identity["roles"]) + "**")
    lines.append("")
    lines.append(f"### {identity['tagline']}")
    lines.append("")
    lines.append(identity["summary"])
    lines.append("")
    lines.append(identity["history"])
    lines.append("")
    lines.append(identity["current_focus"])
    lines.append("")
    lines.append(f"[LinkedIn]({identity['links']['linkedin']}) · {identity['location']}")
    lines.append("")
    lines.append("## EXPERIENCE, ENGINEERED.")
    lines.append("")
    lines.append(
        '<picture>\n'
        '  <source media="(min-width: 900px) and (prefers-color-scheme: dark)" srcset="assets/architecture/dark.svg">\n'
        '  <source media="(min-width: 900px)" srcset="assets/architecture/light.svg">\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/compact-dark.svg">\n'
        '  <img src="assets/architecture/compact-light.svg" alt="EXPERIENCE, ENGINEERED.: Black Moth physical intelligence, RustySockets dependable infrastructure, and Refactories knowledge and governance, connected by a personal architectural scope.">\n'
        '</picture>'
    )
    lines.append("")
    lines.append(
        "A conceptual map of the engineering territory, not a claim that the three "
        "ecosystems are one deployed platform. The full desktop illustration is shown "
        "on wide displays; a vertically recomposed version carries the same artwork on "
        "narrow displays. [Open the interactive atlas](https://scottygemmell.github.io/scottygemmell/atlas/) "
        "to inspect individual components, or read the [accessible description](assets/architecture/accessible-description.md)."
    )
    lines.append("")
    lines.append("## Selected achievements")
    lines.append("")
    for achievement in featured:
        text = achievement.get("readme_text") or achievement["outcome"]
        link = achievement.get("readme_link")
        label = achievement.get("readme_link_label")
        suffix = f" [{label}]({link})." if link and label else ""
        lines.append(
            f"- **{achievement['title']}.** {text.strip()} "
            f"*{achievement['contribution']}.*{suffix}"
        )
    lines.append("")
    lines.append("## Engineering history")
    lines.append("")
    lines.append(
        '<picture>\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/chronology-dark.svg">\n'
        '  <img src="assets/architecture/chronology-light.svg" alt="Illustrated industrial engineering chronology from 2012 to 2022.">\n'
        '</picture>'
    )
    lines.append("")
    lines.append(
        "The industrial chronology runs from the 2012 J.J. Richards operational "
        "vision engagement through the 2016 public launch, topVIEW surround vision "
        "and the SRXGlobal manufacturing agreement to the 2018 and 2022 mining "
        "architecture features. [Read the evidence-backed engineering history](portfolio/industrial-engineering-history.md) "
        "or the [accessible chronology description](assets/architecture/chronology-description.md)."
    )
    lines.append("")
    maturity_labels = {
        "historical_commercial": "Historical commercial work.",
        "released_and_preview": "Released and preview capabilities.",
        "public_platform_description": "Public platform description; authenticated application.",
    }
    lines.append("## Current engineering")
    lines.append("")
    for ecosystem in capabilities["ecosystems"]:
        name = ecosystem["name"]
        role = ecosystem["role"]
        project = next(
            (p for p in projects if p.get("ecosystem") == ecosystem["id"]),
            None,
        )
        if project is None:
            project = next(
                (p for p in projects if name.lower().split()[0] in p["name"].lower()),
                None,
            )
        url = project["public_url"] if project and project["public_url"] else None
        label = f"[{name}]({url})" if url else name
        maturity = maturity_labels.get(ecosystem.get("maturity"), ecosystem.get("maturity", ""))
        lines.append(f"- **{label} — {role}.** {maturity}")
    lines.append("")
    lines.append("## Selected demonstrations")
    lines.append("")
    lines.append(
        "- [Patinas public claim table](https://rustysockets.io/patinas/claims/) and "
        "[evidence summary](https://rustysockets.io/patinas/evidence/) — inspect the measurement conditions, claim IDs and stated limits."
    )
    lines.append(
        "- [Refactories platform](https://refactories.io) — inspect the knowledge graph, governed execution and provenance model."
    )
    lines.append(
        "- [Engineering assurance case study](portfolio/engineering-assurance.md) — see how a failed acceptance result remains part of the public record."
    )
    lines.append(
        "- [Resilient Streaming Lab](https://github.com/rustysockets/resilient-streaming-lab) — "
        "run a seeded, dependency-free model of loss, reordering, bounded recovery and ordered event publication."
    )
    lines.append(
        "- [Governed Autonomy Lab](https://github.com/refactories-io/governed-autonomy-lab) — "
        "inspect deny-by-default authority, expiring grants, limits, checkpoints and a tamper-evident audit ledger."
    )
    lines.append(
        "- [Physical Intelligence Lab](https://scottygemmell.github.io/physical-intelligence-lab/web/) — "
        "run a deterministic synthetic perception, memory, governed-action and consequence loop."
    )
    lines.append("")
    lines.append("## Research and writing")
    lines.append("")
    lines.append("Selected publications:")
    lines.append("")
    for publication in publications[:3]:
        lines.append(
            f"- [{publication['title']}]({publication['canonical_url']}) — {publication['summary']}"
        )
    lines.append("")
    lines.append("See the [full publication catalogue](portfolio/publications.md) for the rest.")
    lines.append("")
    lines.append("## Collaboration")
    lines.append("")
    lines.append(
        f"{identity['engagement']['primary']} I welcome conversations with founders, "
        "industrial organisations, enterprise technology leaders, investors and research partners."
    )
    lines.append("")
    lines.append(f"**[Connect on LinkedIn]({identity['links']['linkedin']})**")
    lines.append("")
    lines.append(f"{identity['principle']}")
    lines.append("")

    readme = "\n".join(lines)
    word_count = len(re.findall(r"\b[\w'-]+\b", re.sub(r"<[^>]+>", " ", readme)))
    target = ROOT / "README.md"
    if args.check:
        if not target.exists() or target.read_text() != readme:
            print("README.md is not reproducible from the approved registry.")
            raise SystemExit(1)
        if not 400 <= word_count <= 650:
            print(f"README word count {word_count} is outside the 400–650 target.")
            raise SystemExit(1)
        print(f"README.md is reproducible ({word_count} words).")
    else:
        target.write_text(readme)
        print(f"WROTE README.md ({word_count} words)")


if __name__ == "__main__":
    main()
