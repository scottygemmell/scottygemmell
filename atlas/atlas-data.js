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
      "description": "The connective engineering scope across perception, infrastructure, knowledge, intelligence and governance.",
      "problem_solved": "Complex systems fail at the boundaries between disciplines.",
      "maturity": "Professional scope",
      "evidence_ids": [
        "SRC-011"
      ],
      "public_documentation": "portfolio/README.md",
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
  }
};
