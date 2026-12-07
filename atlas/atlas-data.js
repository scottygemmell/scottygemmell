window.ATLAS_DATA = {
  "modes": [
    {
      "id": "overview",
      "label": "Overview",
      "description": "The complete engineering territory."
    },
    {
      "id": "engineering",
      "label": "Engineering",
      "description": "Components, interfaces and engineering disciplines."
    },
    {
      "id": "research",
      "label": "Research",
      "description": "Conceptual and experimental directions."
    },
    {
      "id": "assurance",
      "label": "Assurance",
      "description": "Evidence, limits and maturity."
    },
    {
      "id": "commercial",
      "label": "Commercial",
      "description": "Applications and integration opportunities."
    }
  ],
  "nodes": [
    {
      "id": "bm.perception",
      "name": "Industrial perception",
      "ecosystem": "Black Moth",
      "discipline": "Perception",
      "description": "Rugged cameras and multi-camera awareness for heavy-machinery environments.",
      "problem_solved": "Operators lack complete awareness around large industrial machines.",
      "maturity": "Historical commercial",
      "evidence_ids": [
        "SRC-001",
        "SRC-002",
        "SRC-003"
      ],
      "public_documentation": "https://www.blackmoth.com/systems",
      "relationships": [
        {
          "target": "rs.transport",
          "type": "conceptual_observations",
          "semantics": "Conceptual transfer of observations, not a deployed interface."
        }
      ]
    },
    {
      "id": "bm.embedded",
      "name": "Embedded vision computing",
      "ecosystem": "Black Moth",
      "discipline": "Perception",
      "description": "Local vision computing that keeps processing close to the machine.",
      "problem_solved": "Central processing introduces latency and connectivity dependence.",
      "maturity": "Historical commercial",
      "evidence_ids": [
        "SRC-001"
      ],
      "public_documentation": "https://www.blackmoth.com/systems",
      "relationships": [
        {
          "target": "bm.perception",
          "type": "supports",
          "semantics": "Public product description; detailed hardware provenance is private."
        }
      ]
    },
    {
      "id": "bm.operator",
      "name": "Operator awareness",
      "ecosystem": "Black Moth",
      "discipline": "Perception",
      "description": "In-cab displays and combined views that support operator action.",
      "problem_solved": "Raw camera feeds do not by themselves create usable situational awareness.",
      "maturity": "Historical commercial",
      "evidence_ids": [
        "SRC-001",
        "SRC-002",
        "SRC-003"
      ],
      "public_documentation": "https://www.blackmoth.com/systems",
      "relationships": [
        {
          "target": "bm.perception",
          "type": "informs",
          "semantics": "Human-factors relationship within the product description."
        }
      ]
    },
    {
      "id": "rs.transport",
      "name": "Resilient video transport",
      "ecosystem": "RustySockets",
      "discipline": "Infrastructure",
      "description": "Edge-to-hub video transport that recovers eligible loss over difficult networks.",
      "problem_solved": "Live video degrades when networks lose, reorder or delay packets.",
      "maturity": "Released and Preview",
      "evidence_ids": [
        "SRC-004",
        "SRC-005",
        "SRC-006",
        "SRC-008"
      ],
      "public_documentation": "https://rustysockets.io/patinas/claims/",
      "relationships": [
        {
          "target": "rs.media",
          "type": "preserves",
          "semantics": "Public architecture describes media handling; implementation is private."
        },
        {
          "target": "rs.events",
          "type": "conceptually_informs",
          "semantics": "Conceptual event relationship, not a deployed integration."
        }
      ]
    },
    {
      "id": "rs.media",
      "name": "Durable media",
      "ecosystem": "RustySockets",
      "discipline": "Infrastructure",
      "description": "Recording, retention and recovery of media across interruption.",
      "problem_solved": "Media is lost or corrupted when recording or storage is interrupted.",
      "maturity": "Ongoing selective",
      "evidence_ids": [],
      "public_documentation": null,
      "relationships": [
        {
          "target": "rs.transport",
          "type": "receives",
          "semantics": "Private research; no public integration claim."
        }
      ]
    },
    {
      "id": "rs.events",
      "name": "Ordered event infrastructure",
      "ecosystem": "RustySockets",
      "discipline": "Infrastructure",
      "description": "Sequenced publication, replay and duplicate handling for operational events.",
      "problem_solved": "Unordered or duplicated events corrupt downstream state.",
      "maturity": "Ongoing selective",
      "evidence_ids": [],
      "public_documentation": null,
      "relationships": [
        {
          "target": "rf.knowledge",
          "type": "conceptually_informs",
          "semantics": "Conceptual relationship; no deployed cross-company interface."
        }
      ]
    },
    {
      "id": "rs.assurance",
      "name": "Engineering assurance",
      "ecosystem": "RustySockets",
      "discipline": "Governance",
      "description": "Claim IDs, acceptance conditions, published limits and retained failure records.",
      "problem_solved": "Performance claims are difficult to verify without conditions and limits.",
      "maturity": "Documented practice",
      "evidence_ids": [
        "SRC-005",
        "SRC-006"
      ],
      "public_documentation": "https://rustysockets.io/patinas/claims/",
      "relationships": [
        {
          "target": "rf.governance",
          "type": "conceptually_informs",
          "semantics": "Shared assurance principles, not a certified standard."
        }
      ]
    },
    {
      "id": "rf.knowledge",
      "name": "Semantic knowledge graph",
      "ecosystem": "Refactories",
      "discipline": "Knowledge",
      "description": "Typed organisational relationships, temporal state and operational records.",
      "problem_solved": "Organisational knowledge is fragmented across unrelated systems.",
      "maturity": "Public platform description",
      "evidence_ids": [
        "SRC-007"
      ],
      "public_documentation": "https://refactories.io",
      "relationships": [
        {
          "target": "rf.agents",
          "type": "informs",
          "semantics": "Public platform description; authenticated application."
        }
      ]
    },
    {
      "id": "rf.agents",
      "name": "Agent coordination",
      "ecosystem": "Refactories",
      "discipline": "Intelligence",
      "description": "Specialised agents operating within defined organisational boundaries.",
      "problem_solved": "Automation without coordination and authority creates unaccountable action.",
      "maturity": "Public platform description",
      "evidence_ids": [
        "SRC-007"
      ],
      "public_documentation": "https://refactories.io",
      "relationships": [
        {
          "target": "rf.governance",
          "type": "bounded_by",
          "semantics": "Public platform description; policy implementation is not publicly audited."
        }
      ]
    },
    {
      "id": "rf.governance",
      "name": "Authority and provenance",
      "ecosystem": "Refactories",
      "discipline": "Governance",
      "description": "Policy checks, capability-based assignment, provenance and audit.",
      "problem_solved": "Decisions cannot be defended when authority and evidence are not preserved.",
      "maturity": "Public platform description",
      "evidence_ids": [
        "SRC-007"
      ],
      "public_documentation": "https://refactories.io",
      "relationships": [
        {
          "target": "rf.knowledge",
          "type": "traces_to",
          "semantics": "Public platform description; no independent audit claimed."
        }
      ]
    },
    {
      "id": "personal.scope",
      "name": "Multidisciplinary systems architecture",
      "ecosystem": "Personal",
      "discipline": "Architecture",
      "description": "The connective engineering scope across perception, infrastructure, knowledge, intelligence and governance, demonstrated publicly through the Experience, Engineered laboratories and a shared experience-event contract.",
      "problem_solved": "Complex systems fail at the boundaries between disciplines.",
      "maturity": "Professional scope",
      "evidence_ids": [
        "SRC-011"
      ],
      "public_documentation": "https://github.com/scottygemmell/scottygemmell/blob/main/portfolio/README.md",
      "relationships": [
        {
          "target": "bm.perception",
          "type": "spans",
          "semantics": "Personal architectural scope, not a deployed integration."
        },
        {
          "target": "rs.transport",
          "type": "spans",
          "semantics": "Personal architectural scope, not a deployed integration."
        },
        {
          "target": "rf.governance",
          "type": "spans",
          "semantics": "Personal architectural scope, not a deployed integration."
        }
      ]
    }
  ],
  "mode_nodes": {
    "overview": [
      "bm.perception",
      "bm.embedded",
      "bm.operator",
      "rs.transport",
      "rs.media",
      "rs.events",
      "rs.assurance",
      "rf.knowledge",
      "rf.agents",
      "rf.governance",
      "personal.scope"
    ],
    "engineering": [
      "bm.perception",
      "bm.embedded",
      "bm.operator",
      "rs.transport",
      "rs.media",
      "rs.events",
      "rf.knowledge",
      "rf.agents",
      "rf.governance",
      "personal.scope"
    ],
    "research": [
      "bm.embedded",
      "rs.media",
      "rs.events",
      "rf.agents",
      "personal.scope"
    ],
    "assurance": [
      "rs.assurance",
      "rf.governance",
      "personal.scope"
    ],
    "commercial": [
      "bm.perception",
      "bm.operator",
      "rs.transport",
      "rf.knowledge",
      "personal.scope"
    ]
  },
  "source_index": {
    "SRC-001": {
      "title": "Black Moth systems catalogue",
      "url": "https://www.blackmoth.com/systems",
      "provenance": "first_party",
      "evidence_type": "product_documentation",
      "verification": "content_verified"
    },
    "SRC-002": {
      "title": "Black Moth unveils vision system for heavy vehicles",
      "url": "https://www.tradetrucks.com.au/black-moth-unveils-vision-system-for-heavy-vehicles/",
      "provenance": "independent",
      "evidence_type": "independent_reporting",
      "verification": "access_blocked"
    },
    "SRC-003": {
      "title": "Innovative blind spot prevention system assists heavy vehicle operators",
      "url": "https://roadsonline.com.au/innovative-blind-spot-prevention-system-assists-heavy-vehicle-operators/",
      "provenance": "independent",
      "evidence_type": "independent_reporting",
      "verification": "access_blocked"
    },
    "SRC-004": {
      "title": "Patinas public site",
      "url": "https://rustysockets.io/patinas/",
      "provenance": "first_party",
      "evidence_type": "product_website",
      "verification": "content_verified"
    },
    "SRC-005": {
      "title": "Patinas public claim-evidence table",
      "url": "https://rustysockets.io/patinas/claims/",
      "provenance": "first_party",
      "evidence_type": "engineering_evidence_summary",
      "verification": "content_verified"
    },
    "SRC-006": {
      "title": "Patinas evidence summary",
      "url": "https://rustysockets.io/patinas/evidence/",
      "provenance": "first_party",
      "evidence_type": "engineering_evidence_summary",
      "verification": "content_verified"
    },
    "SRC-007": {
      "title": "Refactories public platform description",
      "url": "https://refactories.io",
      "provenance": "first_party",
      "evidence_type": "product_website",
      "verification": "content_verified"
    },
    "SRC-008": {
      "title": "Patinas public documentation",
      "url": "https://rustysockets.io/patinas/docs/",
      "provenance": "first_party",
      "evidence_type": "documentation",
      "verification": "content_verified"
    },
    "SRC-009": {
      "title": "Scott Gemmell LinkedIn profile",
      "url": "https://au.linkedin.com/in/scottjgemmell",
      "provenance": "first_party",
      "evidence_type": "professional_profile",
      "verification": "content_verified"
    },
    "SRC-010": {
      "title": "ORCID record linked from the live GitHub profile",
      "url": "https://orcid.org/0009-0008-6596-806X",
      "provenance": "first_party",
      "evidence_type": "research_identity",
      "verification": "unverified"
    },
    "SRC-011": {
      "title": "Live GitHub profile baseline",
      "url": "https://github.com/scottygemmell/scottygemmell",
      "provenance": "first_party",
      "evidence_type": "repository",
      "verification": "content_verified"
    },
    "SRC-012": {
      "title": "Refactories Viewer default accent",
      "url": "local:refactories-viewer/src/index.css",
      "provenance": "first_party",
      "evidence_type": "source_code",
      "verification": "local_verified"
    },
    "SRC-013": {
      "title": "Patinas marketing stylesheet",
      "url": "local:patinas/apps/patinas-site/static/marketing.css",
      "provenance": "first_party",
      "evidence_type": "source_code",
      "verification": "local_verified"
    },
    "SRC-014": {
      "title": "Black Moth Universe stylesheet",
      "url": "local:Universe/client/src/app/app.scss",
      "provenance": "first_party",
      "evidence_type": "source_code",
      "verification": "local_verified"
    },
    "SRC-015": {
      "title": "Black Moth company insight — mining",
      "url": "https://mine.h5mag.com/mine_nov18/black_moth_company_insight",
      "provenance": "first_party",
      "evidence_type": "sponsored_industry_feature",
      "verification": "content_verified"
    },
    "SRC-016": {
      "title": "Black Moth releases topVIEW feature",
      "url": "https://www.prlog.org/12569146-black-moth-releases-topview-feature.html",
      "provenance": "first_party",
      "evidence_type": "press_release",
      "verification": "content_verified"
    },
    "SRC-017": {
      "title": "Black Moth taps SRXGlobal for subcontract turnkey manufacturing",
      "url": "https://iconnect007.com/article/99102/black-moth-taps-srxglobal-for-subcontract-turnkey-manufacturing/99105/design",
      "provenance": "first_party",
      "evidence_type": "trade_press_announcement",
      "verification": "content_verified"
    },
    "SRC-018": {
      "title": "Black Moth company insight — cometMX",
      "url": "https://mine.nridigital.com/mine_jan22/black_moth_company_insight",
      "provenance": "first_party",
      "evidence_type": "sponsored_industry_feature",
      "verification": "content_verified"
    },
    "SRC-019": {
      "title": "Resilient Streaming Lab",
      "url": "https://github.com/rustysockets/resilient-streaming-lab",
      "provenance": "first_party",
      "evidence_type": "repository",
      "verification": "content_verified"
    },
    "SRC-020": {
      "title": "Governed Autonomy Lab",
      "url": "https://github.com/refactories-io/governed-autonomy-lab",
      "provenance": "first_party",
      "evidence_type": "repository",
      "verification": "content_verified"
    },
    "SRC-021": {
      "title": "Physical Intelligence Lab",
      "url": "https://github.com/scottygemmell/physical-intelligence-lab",
      "provenance": "first_party",
      "evidence_type": "repository",
      "verification": "content_verified"
    }
  }
};
