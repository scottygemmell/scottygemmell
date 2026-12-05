#!/usr/bin/env python3
"""Generate README.md from the approved V5 evidence registry."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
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
    sources = {s["id"]: s for s in load("sources.yaml")["sources"]}

    def link(source_id: str) -> str:
        source = sources[source_id]
        return f"[{source['title']}]({source['url']})"

    approved = [a for a in achievements if a["publication_status"] == "approved"]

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
    lines.append(
        f"[LinkedIn]({identity['links']['linkedin']}) · {identity['location']}"
    )
    lines.append("")
    lines.append("## Selected achievements")
    lines.append("")
    for achievement in approved:
        evidence = []
        for item in achievement.get("evidence", []):
            source = sources.get(item["source_id"])
            if source:
                evidence.append(link(item["source_id"]))
        suffix = f" Evidence: {', '.join(evidence)}." if evidence else ""
        lines.append(
            f"- **{achievement['title']}** — {achievement['outcome'].strip()} "
            f"*{achievement['contribution']}.*{suffix}"
        )
    lines.append("")
    lines.append("## Engineering Systems Atlas")
    lines.append("")
    lines.append(
        '<picture>\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="assets/architecture/compact-dark.svg">\n'
        '  <img src="assets/architecture/compact-light.svg" alt="Engineering Systems Atlas: Black Moth physical intelligence, RustySockets dependable infrastructure, and Refactories knowledge and governance, connected by a personal architectural scope.">\n'
        '</picture>'
    )
    lines.append("")
    lines.append(
        "A conceptual map of the engineering territory, not a claim that the three "
        "ecosystems are one deployed platform. [Open the full atlas](assets/architecture/desktop.svg) "
        "or read the [accessible description](assets/architecture/accessible-description.md)."
    )
    lines.append("")
    lines.append("## Current engineering")
    lines.append("")
    maturity_labels = {
        "historical_commercial": "Historical commercial work.",
        "released_and_preview": "Released and preview capabilities.",
        "public_platform_description": "Public platform description; authenticated application.",
    }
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
    lines.append("## Research and writing")
    lines.append("")
    lines.append(
        "Selected writing is catalogued in [publications](portfolio/publications.md), "
        "with titles, dates and subject classifications. Individual article permalinks "
        "remain pending verification; they are not guessed."
    )
    lines.append("")
    lines.append("## Selected demonstrations")
    lines.append("")
    lines.append(
        "- [Engineering portfolio](portfolio/README.md) — case studies across industrial perception, resilient media, enterprise intelligence and engineering assurance."
    )
    lines.append(
        "- [Engineering Systems Atlas](atlas/README.md) — an accessible interactive map of disciplines, capabilities, maturity and evidence. Hosting is pending GitHub Pages approval."
    )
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
