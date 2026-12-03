"""Cross-Atlas Manifest Emitter (`atlas-manifest.json`) for AI Atlas v5.0.0.

Emits a structured JSON manifest enabling cross-atlas search, deep linking
(`#map/topic/<id>`), and semantic cross-links to sibling Field Atlases:
`pm`, `design`, `web`, `mobile`, `gtm`, `security`, `business`, `self`.
"""

import json
from pathlib import Path

BASE_URL = "https://fikri-20.github.io/ai-engineering-field-map/"

CROSS_LINKS = {
    "pm": {
        "atlas": "product-management-field-map",
        "title": "Product Management Field Atlas",
        "bridges": [
            {"from_topics": ["bench", "flywheels", "aiux"], "to_focus": "AI product discovery, eval-driven roadmaps, retention flywheels & activation"},
            {"from_topics": ["cost", "models", "bizauto"], "to_focus": "AI pricing & unit economics, gross-margin modeling, and build-vs-buy prioritization"},
            {"from_topics": ["governance", "privacy"], "to_focus": "AI trust notes, enterprise compliance, and launch risk reviews"},
        ],
    },
    "design": {
        "atlas": "product-design-field-map",
        "title": "Product Design Field Atlas",
        "bridges": [
            {"from_topics": ["aiux", "appbuilders", "l-ai-stacks"], "to_focus": "Streaming generative UI, progressive disclosure, confidence/citation UX & human-in-the-loop states"},
            {"from_topics": ["voiceagents", "visionapps", "avatars"], "to_focus": "Multimodal & voice interaction design, barge-in cues, and latency perception"},
        ],
    },
    "web": {
        "atlas": "web-engineering-field-map",
        "title": "Web Engineering Field Atlas",
        "bridges": [
            {"from_topics": ["apilayer", "gateway", "l-ai-stacks"], "to_focus": "SSE streaming, AbortSignal cancellation, Zod/OpenAPI contracts, Vercel/TanStack AI SDK"},
            {"from_topics": ["rag", "retrieval", "privacy"], "to_focus": "PostgreSQL pgvector + tsvector hybrid search, Row-Level Security (RLS), and zero-downtime migrations"},
            {"from_topics": ["protocols", "obs", "cost"], "to_focus": "Stateless HTTP MCP gateways, OpenTelemetry tracing, Redis rate limiting, and atomic credit caps"},
        ],
    },
    "mobile": {
        "atlas": "mobile-engineering-field-map",
        "title": "Mobile Engineering Field Atlas",
        "bridges": [
            {"from_topics": ["local", "quant", "distil"], "to_focus": "On-device MLX / CoreML / llama.cpp / NNAPI quantized inference & battery/memory budgets"},
            {"from_topics": ["voiceagents", "s2s", "multimodal"], "to_focus": "Mobile WebRTC voice agents, push-to-talk audio pipelines, and camera-based VLM apps"},
        ],
    },
    "gtm": {
        "atlas": "marketing-growth-field-map",
        "title": "Marketing, Growth & Sales Field Atlases",
        "bridges": [
            {"from_topics": ["l-sdd-skills", "supportagents", "bizauto"], "to_focus": "Solo-founder Founder Reps (Rep 1-4), beachhead positioning, build-in-public distribution & B2B pilot sales"},
            {"from_topics": ["recsysllm", "workplaceai"], "to_focus": "AI-assisted outbound, programmatic SEO/content engines, and enterprise trust-note conversion"},
        ],
    },
    "security": {
        "atlas": "security",
        "title": "Security Engineering Corpus",
        "bridges": [
            {"from_topics": ["inject", "guard", "protocols"], "to_focus": "OWASP Top 10 for LLM Apps, Simon Willison's Lethal Trifecta, CaMeL capability isolation & MCP auditing"},
            {"from_topics": ["sandboxes", "privacy", "secopsai"], "to_focus": "Firecracker/gVisor microVM sandboxes, CSP exfiltration defense, PII redaction, and SOC agents"},
        ],
    },
    "business": {
        "atlas": "business-field-map",
        "title": "Business & Strategy Field Atlas",
        "bridges": [
            {"from_topics": ["cost", "agentecon", "flywheels"], "to_focus": "Token unit economics, 75%+ gross-margin guardrails, data-flywheel moats & one-man AI company leverage"},
            {"from_topics": ["models", "serve", "adapt"], "to_focus": "Cloud API vs. self-hosted GPU CapEx/OpEx TCO and vendor-lock-in risk"},
        ],
    },
    "self": {
        "atlas": "self-mastery-field-map",
        "title": "Self-Mastery & Learning Field Atlas",
        "bridges": [
            {"from_topics": ["r-prompt", "r-harness", "l-sdd-skills"], "to_focus": "Deliberate from-scratch learning reps, weekly 100-trace error analysis rituals, and solo-founder execution discipline"},
            {"from_topics": ["autoresearch", "personalagents"], "to_focus": "Personal knowledge workflows, ambient assistants, and sustainable solo-builder focus"},
        ],
    },
}


def build_manifest(
    *,
    version: str,
    updated: str,
    pillars: list,
    domains: list,
    topics: list,
    covered: dict,
    sources: list,
    architectures: dict,
    case_studies: dict,
    playbooks: dict,
    non_uni_taxonomy: list,
    uni_profiles: list,
    papers_count: int,
    pioneers_count: int,
) -> dict:
    """Assemble the canonical v5.0.0 cross-atlas manifest dictionary."""
    dom_counts = {}
    for t in topics:
        dom_counts[t["dom"]] = dom_counts.get(t["dom"], 0) + 1

    books = [s for s in sources if s["type"] == "book"]
    courses = [s for s in sources if s["type"] == "course"]
    non_uni = [c for c in courses if c.get("kind") == "thirdparty"]
    uni_c = [c for c in courses if c.get("kind", "university") != "thirdparty"]

    return {
        "slug": "ai-engineering-field-map",
        "atlas_id": "ai",
        "version": f"v{version}",
        "updated": updated,
        "title": "AI Atlas — AI & AI Engineering Field Map",
        "base_url": BASE_URL,
        "counts": {
            "domains": len(domains),
            "topics": len(topics),
            "papers": papers_count,
            "pioneers": pioneers_count,
            "courses": len(courses),
            "non_university_courses": len(non_uni),
            "university_courses": len(uni_c),
            "universities": len(uni_profiles),
            "books": len(books),
            "guides": len(sources) - len(courses) - len(books),
            "architectures": len(architectures["models"]),
            "company_matrix": len(architectures["companies"]),
            "blueprints": len(architectures["blueprints"]),
            "case_studies": len(case_studies["studies"]),
            "platform_evolutions": len(case_studies["platform_evolutions"]),
            "techniques": len(playbooks["techniques"]),
            "decision_playbooks": len(playbooks["decisions"]),
            "roadmap_benchmarks": len(playbooks["benchmarks"]),
            "role_tracks": len(playbooks["tracks"]),
        },
        "triad": list(pillars),
        "domains": [
            {
                "id": d["id"],
                "name": d["name"],
                "short": d["short"],
                "parent": d.get("parent"),
                "q": d.get("q", ""),
                "gives": d.get("gives", ""),
                "topic_count": dom_counts.get(d["id"], 0),
            }
            for d in domains
        ],
        "topics": [
            {
                "id": t["id"],
                "name": t["name"],
                "dom": t["dom"],
                "tier": t["tier"],
                "triad": t.get("triad", "production"),
                "q": t["q"],
                "pre": list(t.get("pre") or []),
                "post": list(t.get("post_") or []),
                "url": f"#map/topic/{t['id']}",
                "full_url": f"{BASE_URL}#map/topic/{t['id']}",
            }
            for t in topics
        ],
        "architectures": [
            {
                "id": am["id"],
                "name": am["name"],
                "category": am["category"],
                "triad": am["triad"],
                "topics": list(am.get("topics") or []),
                "url": f"#opmodels/opmodel/{am['id']}",
            }
            for am in architectures["models"]
        ],
        "blueprints": [
            {
                "id": bp["id"],
                "title": bp["title"],
                "subtitle": bp.get("subtitle", ""),
                "triad": bp["triad"],
                "level": bp.get("level", 2),
                "topics": list(bp.get("topics") or []),
                "url": f"#opmodels/blueprint/{bp['id']}",
            }
            for bp in architectures["blueprints"]
        ],
        "case_studies": [
            {
                "id": cs["id"],
                "title": cs["title"],
                "company": cs["company"],
                "year": cs["year"],
                "category": cs["category"],
                "outcome_kind": cs.get("outcome_kind", "win"),
                "triad": cs["triad"],
                "topics": list(cs.get("topics") or []),
                "url": f"#cases/casestudy/{cs['id']}",
            }
            for cs in case_studies["studies"]
        ],
        "playbooks": {
            "techniques": [
                {
                    "id": tc["id"],
                    "name": tc["name"],
                    "phase": tc["phase"],
                    "triad": tc["triad"],
                    "timebox": tc.get("timebox", ""),
                    "topics": list(tc.get("topics") or []),
                    "url": f"#playbooks/technique/{tc['id']}",
                }
                for tc in playbooks["techniques"]
            ],
            "decisions": [
                {
                    "id": dp["id"],
                    "name": dp["name"],
                    "triad": dp["triad"],
                    "quantitative_guardrails": dp.get("quantitative_guardrails", ""),
                    "topics": list(dp.get("topics") or []),
                    "url": f"#playbooks/decision/{dp['id']}",
                }
                for dp in playbooks["decisions"]
            ],
            "tracks": [
                {
                    "id": rk["id"],
                    "name": rk["name"],
                    "triad": rk["triad"],
                    "duration": rk.get("duration", ""),
                    "url": f"#playbooks/track/{rk['id']}",
                }
                for rk in playbooks["tracks"]
            ],
            "benchmarks": [
                {
                    "id": bm["id"],
                    "name": bm["name"],
                    "url_external": bm.get("url", ""),
                    "url": f"#playbooks/benchmark/{bm['id']}",
                }
                for bm in playbooks["benchmarks"]
            ],
        },
        "books": [
            {
                "id": b["id"],
                "title": b["title"],
                "by": b.get("by", ""),
                "fmt": b.get("fmt", "book"),
                "free": bool(b.get("free")),
                "triad": b.get("triad", "systems"),
                "shelf": b.get("grp", ""),
                "topics": [t["id"] for t in covered.get(b["id"], [])],
                "url": f"#books/source/{b['id']}",
            }
            for b in books
        ],
        "courses": {
            "non_university_categories": [
                {"id": c["id"], "name": c["name"], "short": c["short"]}
                for c in non_uni_taxonomy
            ],
            "non_university": [
                {
                    "id": c["id"],
                    "title": c["title"],
                    "platform": c.get("channel") or c.get("uni", ""),
                    "cat": c.get("cat", ""),
                    "free": bool(c.get("free")),
                    "triad": c.get("triad", "production"),
                    "topics": [t["id"] for t in covered.get(c["id"], [])],
                    "url": f"#courses/source/{c['id']}",
                }
                for c in non_uni
            ],
            "university_schools": [
                {"id": u["id"], "name": u["name"], "region": u["region"]}
                for u in uni_profiles
            ],
            "university": [
                {
                    "id": c["id"],
                    "code": c.get("code", ""),
                    "title": c["title"],
                    "uni": c.get("uni", ""),
                    "unikey": c.get("unikey", ""),
                    "triad": c.get("triad", "systems"),
                    "topics": [t["id"] for t in covered.get(c["id"], [])],
                    "url": f"#courses/source/{c['id']}",
                }
                for c in uni_c
            ],
        },
        "cross_links": CROSS_LINKS,
    }


def write_atlas_manifest(path: Path, manifest: dict) -> None:
    """Write valid JSON with one top-level key per line for compact, readable diffs."""
    lines = ["{"]
    keys = list(manifest.keys())
    for i, k in enumerate(keys):
        comma = "," if i < len(keys) - 1 else ""
        val = json.dumps(manifest[k], ensure_ascii=False, separators=(",", ":"))
        lines.append(f'  {json.dumps(k)}: {val}{comma}')
    lines.append("}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
