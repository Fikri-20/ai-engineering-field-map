"""AI System Architecture Families, 30-Company AI Stack Matrix & Production Blueprint Vault
for AI Atlas v5.0.0 (Founding Engineer & Solo One-Man AI Company Edition).

Exports:
  - ARCH_CATEGORIES: 4 canonical AI system clusters
  - ARCHITECTURES: 10 canonical AI system families compared end-to-end
  - COMPANY_MATRIX: 30 category-defining AI companies compared across model layer,
    retrieval/context, agent orchestration, evals/guardrails, serving infra, and takeaway
  - PRODUCTION_BLUEPRINTS: 8 copyable Markdown specs (imported from lib_blueprints.py)
"""

from lib_blueprints import PRODUCTION_BLUEPRINTS  # noqa: F401
from lib_company_matrix import COMPANY_MATRIX  # noqa: F401

ARCH_CATEGORIES = [
    (
        "retrieval-grounding",
        "RAG, Hybrid Search & Grounding",
        "Private knowledge ingestion, ACL-scoped hybrid BM25+vector retrieval, reranking, and verifiable citations.",
    ),
    (
        "agents-orchestration",
        "Agentic Tool-Use, MCP & Multi-Agent Graphs",
        "Bounded tool loops, stateless MCP contracts, microVM sandboxes, durable state graphs, and specialist routing.",
    ),
    (
        "evals-routing-safety",
        "Eval-Driven LLMOps, Routing & Guardrails",
        "Golden eval CI gates, OTel tracing, prompt caching, model cascades, constrained decoding, and defense-in-depth.",
    ),
    (
        "multimodal-edge-solo",
        "Voice/Multimodal, Local/Edge & Solo AI Workforce",
        "Low-latency WebRTC voice pipelines, on-device MLX/llama.cpp inference, and 1-person AI company automation stacks.",
    ),
]


ARCHITECTURES = [
    # ── 1. RAG (Retrieval-Augmented Generation) ───────────────────────────────
    dict(
        id="rag-grounding",
        name="Retrieval-Augmented Generation (RAG) & Grounded Citations",
        category="retrieval-grounding",
        triad="production",
        tagline="Decouple parametric reasoning from fast-changing private knowledge via indexed document chunks and grounded citations.",
        core_thesis=(
            "LLMs cannot reliably memorize private, permissioned, or fast-moving company records inside weights. "
            "RAG keeps truth in an updatable document store, fetches only authorized passages at query time, "
            "and forces synthesis to cite chunk IDs or abstain honestly when evidence is absent."
        ),
        request_lifecycle=[
            "1. Ingestion pipeline parses PDFs/HTML/Markdown (Docling/VLMs), splits structure-aware chunks, and prepends contextual headers.",
            "2. Authenticated user query triggers ACL-filtered retrieval (`WHERE org_id = $1 AND role <= $2`) inside the store.",
            "3. Top candidate chunks are fused, reranked, and deduplicated within a strict context token budget.",
            "4. System prompt injects retrieved evidence inside explicit untrusted-data boundaries with citation instructions.",
            "5. Post-processor verifies every emitted `[chunk_id]` exists in the retrieved set and streams grounded text + sources.",
        ],
        state_data_layer=(
            "PostgreSQL (`pgvector` HNSW + `tsvector` FTS) or Qdrant/Turbopuffer storing chunk text, metadata, ACLs, "
            "and content hashes for incremental re-indexing and hard deletes."
        ),
        deployment_topology=(
            "Async ingestion worker queue + stateless RAG API gateway behind managed Postgres/vector DB + "
            "separate offline retrieval eval runner (`recall@k`, `MRR`, groundedness)."
        ),
        canonical_examples=[
            dict(
                id="glean-enterprise-rag",
                company="Glean",
                role="Permission-aware enterprise code and document search",
                why="Combines semantic and lexical code search with source-system permissions, so results carry the exact ACLs of the underlying systems.",
                docs_url="https://docs.glean.com/security/how-code-search-works",
                case_url="https://docs.glean.com/security/how-code-search-works",
            ),
            dict(
                id="harvey-legal-rag",
                company="Harvey",
                role="Citation-verified legal RAG",
                why="Runs hybrid keyword + dense retrieval over Vault projects in the customer's own cloud buckets, with LanceDB Enterprise in production.",
                docs_url="https://www.harvey.ai/blog/enterprise-grade-rag-systems",
                case_url="https://www.harvey.ai/blog/enterprise-grade-rag-systems",
            ),
            dict(
                id="anthropic-contextual-rag",
                company="Anthropic (Contextual Retrieval)",
                role="Contextualized chunking benchmark",
                why="Showed that prepending short situating context to each chunk before embedding + BM25 cuts retrieval failures by up to 67%.",
                docs_url="https://www.anthropic.com/engineering/contextual-retrieval",
                case_url="https://www.anthropic.com/engineering/contextual-retrieval",
            ),
        ],
        when_founding_engineer=(
            "Your default pattern for any Q&A copilot, support assistant, or vertical SaaS knowledge product — "
            "start in Postgres (`pgvector` + FTS) and measure retrieval `recall@5` separately before touching generation prompts."
        ),
        failure_modes=[
            "Post-filtering tenant permissions after global vector search, causing empty top-K results or cross-tenant leaks.",
            "Naive fixed-character chunking slicing tables, legal clauses, and code blocks in half.",
            "Stale zombie chunks lingering in the vector index after source documents are edited or deleted.",
            "Confident fabrication when no retrieved passage actually answers the user's question (missing abstention gate).",
        ],
        topics=["rag", "ingest", "docai", "rageval", "r-context", "workplaceai"],
        refs=[
            ("RAG Paper (Lewis et al., 2020)", "https://arxiv.org/abs/2005.11401"),
            ("Anthropic: Contextual Retrieval", "https://www.anthropic.com/engineering/contextual-retrieval"),
            ("Jason Liu: Systematically Improving RAG", "https://improvingrag.com/"),
        ],
    ),

    # ── 2. Hybrid Search & Reranking ──────────────────────────────────────────
    dict(
        id="hybrid-search-rerank",
        name="Hybrid Search (BM25 + Dense + Late Interaction + Reranking)",
        category="retrieval-grounding",
        triad="systems",
        tagline="Combine lexical precision, dense semantic recall, metadata filtering, and cross-encoder reranking into one retrieval engine.",
        core_thesis=(
            "Pure dense embeddings miss exact error codes, part numbers, proper nouns, and legal citations, while pure BM25 misses paraphrases. "
            "Production search stacks run lexical BM25 and dense/ColBERT retrieval in parallel, fuse with Reciprocal Rank Fusion (RRF), "
            "and refine top-40 candidates with a cross-encoder reranker."
        ),
        request_lifecycle=[
            "1. Query router classifies intent, extracts hard metadata filters (date, tenant, category), and optionally expands acronyms.",
            "2. Lexical BM25 index and dense vector HNSW index execute concurrently under identical ACL + metadata predicates.",
            "3. Reciprocal Rank Fusion (`1 / (k + rank)`) merges both ranked lists without brittle score-normalization hacks.",
            "4. Cross-encoder reranker (Cohere Rerank, BGE-Reranker, or listwise LLM reranker) scores top-40 query-passage pairs jointly.",
            "5. Confidence threshold + diversity filter returns top-5..8 passages and logs zero-result / low-score telemetry.",
        ],
        state_data_layer=(
            "Dual-index storage: PostgreSQL (`pgvector` + `pg_search`/BM25), Elasticsearch/OpenSearch, Qdrant (dense + sparse SPLADE), "
            "or Turbopuffer hybrid namespaces."
        ),
        deployment_topology=(
            "Low-latency search tier with warm HNSW/BM25 indexes, a batched GPU/API reranker service, "
            "and nightly click/feedback mining to catch vocabulary drift."
        ),
        canonical_examples=[
            dict(
                id="perplexity-hybrid-search",
                company="Perplexity",
                role="Real-time web hybrid search + synthesis",
                why="Photon runs a sharded inverted index with per-document ranking records and a broker that merges shard results.",
                docs_url="https://docs.perplexity.ai/getting-started/models",
                case_url="https://www.perplexity.ai/hub/blog/photon",
            ),
            dict(
                id="glean-code-search",
                company="Glean",
                role="Hybrid code search over the Enterprise Graph",
                why="Combines semantic understanding with precise lexical matching across a codebase, then joins results to document search under source permissions.",
                docs_url="https://docs.glean.com/security/how-code-search-works",
                case_url="https://docs.glean.com/security/how-code-search-works",
            ),
            dict(
                id="cohere-rerank-stack",
                company="Cohere",
                role="Multilingual embeddings + cross-encoder reranking",
                why="Two-stage retrieve-then-rerank with multilingual models; Rerank 5.0 reorders candidates by query-document relevance.",
                docs_url="https://docs.cohere.com/docs/rerank-overview",
                case_url="https://cohere.com/research/papers/command-a-an-enterprise-ready-family-of-large-language-models-2025-03-27",
            ),
        ],
        when_founding_engineer=(
            "Upgrade from plain vector search to Hybrid BM25+Dense+Rerank on Day 2 of any RAG/search app — "
            "it is the highest-ROI quality jump per hour of engineering before ever considering fine-tuning."
        ),
        failure_modes=[
            "Over-indexing on cosine similarity alone and failing completely on exact IDs, SKUs, and function names.",
            "Latency blowups from reranking 200 long passages synchronously instead of top-30 concise chunks.",
            "Ignoring multilingual tokenization mismatch (e.g. Arabic/CJK stemming in Postgres `simple` vs language analyzers).",
            "Skipping offline `recall@5` and `NDCG@10` ablations when swapping embedding models or chunk sizes.",
        ],
        topics=["retrieval", "rag", "graphrag", "text2sql", "recsysllm", "rageval"],
        refs=[
            ("BM25 Probabilistic Relevance Framework", "https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf"),
            ("ColBERTv2 (arXiv:2112.01488)", "https://arxiv.org/abs/2112.01488"),
            ("Qdrant Hybrid Search Docs", "https://qdrant.tech/documentation/concepts/hybrid-queries/"),
        ],
    ),

    # ── 3. Agentic Tool-Use & MCP ─────────────────────────────────────────────
    dict(
        id="agentic-tool-mcp",
        name="Agentic Tool-Use, Harnesses & Stateless MCP",
        category="agents-orchestration",
        triad="production",
        tagline="Wrap one frontier/workhorse model in a bounded observe-think-act loop with crisp MCP tool contracts and microVM sandboxes.",
        core_thesis=(
            "Most production agent wins come not from exotic multi-agent swarms, but from one strong model inside a clean harness: "
            "unambiguous MCP tools, tight context compaction, isolated code/bash sandboxes, deterministic test feedback, "
            "and hard step/cost caps."
        ),
        request_lifecycle=[
            "1. Harness loads immutable system instructions, repo/domain rules, and a lean set of user-scoped MCP tool definitions.",
            "2. Model emits structured tool calls (`tool_use`); harness validates arguments against strict JSON/Zod schemas.",
            "3. Read tools execute immediately; code runs inside ephemeral microVM sandboxes; destructive writes pause for HITL approval.",
            "4. Verbose tool outputs are truncated/saved to scratch files; compact structured results append to the loop state.",
            "5. Loop terminates on verified acceptance test, `end_turn`, or hard step/token/USD ceiling with full trajectory trace.",
        ],
        state_data_layer=(
            "Per-run checkpoint table in PostgreSQL/SQLite (`run_id`, step index, messages, tool audit log, spend USD) "
            "plus ephemeral workspace filesystem or E2B/Modal sandbox volume."
        ),
        deployment_topology=(
            "Long-lived worker/container or durable queue executing agent loops + stateless HTTP MCP tool servers "
            "(2026 spec with `Mcp-Method`/`Mcp-Name` headers) + isolated microVM pool."
        ),
        canonical_examples=[
            dict(
                id="anthropic-claude-code",
                company="Anthropic (Claude Code)",
                role="Canonical single-loop coding harness + MCP",
                why="A single main loop with file and shell tools, subagents for parallel work, hooks that enforce checks, and CLAUDE.md for repo rules.",
                docs_url="https://docs.anthropic.com/en/docs/claude-code/overview",
                case_url="https://www.anthropic.com/engineering/claude-code-best-practices",
            ),
            dict(
                id="mcp-linux-foundation",
                company="Model Context Protocol (MCP)",
                role="Universal open tool/resource/prompt protocol",
                why="Standardized tool discovery, stateless HTTP transport, OAuth scoping, and MRTR interactive inputs across IDEs and agent hosts.",
                docs_url="https://modelcontextprotocol.io/specification/latest",
                case_url="https://modelcontextprotocol.io/docs/getting-started/intro",
            ),
            dict(
                id="amp-thorsten-ball",
                company="Amp (Sourcegraph)",
                role="Minimalist transparent agent loop",
                why="Demonstrated how clean tool ergonomics, subagent context isolation, and diff-first feedback power reliable coding agents.",
                docs_url="https://ampcode.com/how-to-build-an-agent",
                case_url="https://ampcode.com/how-to-build-an-agent",
            ),
        ],
        when_founding_engineer=(
            "Write your first agent loop in <250 lines of plain Python/TS with 3-6 crisp tools and a 30-task eval before touching any heavy framework."
        ),
        failure_modes=[
            "Exposing 40+ overlapping REST-mirrored tools that bloat context and cause constant wrong-tool selection.",
            "Unbounded retry loops burning $15 in API calls on a single broken permission error.",
            "Indirect prompt injection via web pages/emails hijacking privileged write tools (Lethal Trifecta).",
            "Missing `stop_reason` handling causing truncated tool JSON to crash the entire run.",
        ],
        topics=["agents", "protocols", "r-harness", "r-loop", "sandboxes", "coding", "computeruse"],
        refs=[
            ("Anthropic: Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents"),
            ("Anthropic: Writing Tools for Agents", "https://www.anthropic.com/engineering/writing-tools-for-agents"),
            ("Model Context Protocol Docs", "https://modelcontextprotocol.io/docs/getting-started/intro"),
        ],
    ),

    # ── 4. Multi-Agent Orchestration & Durable Graphs ─────────────────────────
    dict(
        id="multi-agent-orchestration",
        name="Multi-Agent Orchestration & Durable State Graphs",
        category="agents-orchestration",
        triad="systems",
        tagline="Coordinate specialized planner, worker, and evaluator agents across explicit state graphs with checkpointing and parallel isolation.",
        core_thesis=(
            "Single contexts rot when one agent simultaneously plans, reads 40 files, writes code, and grades its own work. "
            "Durable state graphs split work into isolated sub-contexts — orchestrator -> parallel specialist workers -> independent verifier — "
            "persisting every node transition so multi-hour workflows survive crashes and human approval pauses."
        ),
        request_lifecycle=[
            "1. Orchestrator/Router decomposes a high-level goal into typed sub-tasks with explicit input/output contracts.",
            "2. Parallel fan-out dispatches isolated worker subagents (each with a fresh, small context window and scoped tools).",
            "3. State graph engine (LangGraph / Temporal / Restate) checkpoints outputs atomically after every completed node.",
            "4. Independent Evaluator agent (or deterministic CI suite) grades worker artifacts against written rubrics and routes failures back.",
            "5. Human-in-the-loop interrupts pause cleanly for days if needed, resuming from the exact checkpoint on approval.",
        ],
        state_data_layer=(
            "Durable workflow journal in PostgreSQL / Temporal / LangGraph Checkpointer storing serialized graph state, "
            "artifact pointers (S3/Git worktrees), and idempotent step receipts."
        ),
        deployment_topology=(
            "Event-driven worker fleet + durable workflow orchestrator (Temporal / LangGraph Platform / Restate) "
            "+ A2A / MCP cross-service protocols and isolated parallel Git worktrees / sandboxes."
        ),
        canonical_examples=[
            dict(
                id="anthropic-multiagent-research",
                company="Anthropic (Multi-Agent Research)",
                role="Lead-orchestrator + parallel subagent workers",
                why="A lead agent with parallel subagents beat single-agent Claude Opus 4 by 90.2% on Anthropic's internal research eval, at roughly 15x the tokens of chat.",
                docs_url="https://www.anthropic.com/engineering/multi-agent-research-system",
                case_url="https://www.anthropic.com/engineering/multi-agent-research-system",
            ),
            dict(
                id="cognition-devin",
                company="Cognition (Devin)",
                role="Long-horizon autonomous software engineering",
                why="Argues for one long-lived agent sharing full context, because actions carry implicit decisions that lossy subagent handoffs break.",
                docs_url="https://cognition.ai/blog/dont-build-multi-agents",
                case_url="https://cognition.ai/blog/dont-build-multi-agents",
            ),
            dict(
                id="langchain-langgraph",
                company="LangChain (LangGraph)",
                role="Stateful cyclic agent graph runtime",
                why="Adds cycles and explicit state machines to agent runtimes, so a loop can be inspected and controlled instead of hidden in a prompt chain.",
                docs_url="https://langchain-ai.github.io/langgraph/",
                case_url="https://blog.langchain.dev/langgraph/",
            ),
        ],
        when_founding_engineer=(
            "Reach for multi-agent ONLY when (a) tasks parallelize cleanly across isolated contexts (research, multi-file audits) or "
            "(b) you need a separate evaluator agent — never invent 6 role-playing personas that play telephone and degrade reliability."
        ),
        failure_modes=[
            "Telephone-game context loss when subagents pass lossy summaries instead of shared typed artifacts (Cognition warning).",
            "Token multiplication (4x-15x cost vs. single agent) without proportional pass^k improvement.",
            "Deadlocks or ping-pong loops between critic and builder agents lacking max-iteration caps.",
            "Non-idempotent side effects re-firing on crash recovery because workflow state wasn't checkpointed.",
        ],
        topics=["multiagent", "r-graph", "workflows", "deepresearch", "frameworks", "planning", "l-ade-worktrees"],
        refs=[
            ("Anthropic: Multi-Agent Research System", "https://www.anthropic.com/engineering/multi-agent-research-system"),
            ("Cognition: Don't Build Multi-Agents", "https://cognition.ai/blog/dont-build-multi-agents"),
            ("LangGraph Documentation", "https://langchain-ai.github.io/langgraph/"),
        ],
    ),

    # ── 5. Eval-Driven LLMOps & Observability ─────────────────────────────────
    dict(
        id="eval-driven-llmops",
        name="Eval-Driven LLMOps, Tracing & Data Flywheels",
        category="evals-routing-safety",
        triad="production",
        tagline="Turn production traces, error analysis, calibrated judges, and CI eval gates into a compounding reliability moat.",
        core_thesis=(
            "Models change monthly and prompts are brittle; the only durable asset an AI company owns is its versioned evaluation harness "
            "and failure-mined production dataset. Every user thumbs-down or edge-case bug becomes a permanent regression test in CI."
        ),
        request_lifecycle=[
            "1. Every AI request emits an OpenTelemetry span capturing prompt version, model ID, chunks, tool calls, TTFT, and USD cost.",
            "2. PII redactor scrubs sensitive user fields before traces persist to Langfuse/Braintrust/ClickHouse.",
            "3. Online monitors flag error spikes, latency regressions, refusal anomalies, and user thumbs-down clusters.",
            "4. Weekly error-analysis ritual labels 50-100 real failures into binary categories and promotes them into the golden JSONL suite.",
            "5. Every PR runs deterministic code checks + calibrated binary LLM judges in CI, blocking merges on regressions.",
        ],
        state_data_layer=(
            "Append-only trace store (ClickHouse / Langfuse / Braintrust) + Git-versioned JSONL golden dev/test datasets "
            "and `EXPERIMENTS.md` benchmark ledgers."
        ),
        deployment_topology=(
            "Zero-overhead async OTel trace exporter + GitHub Actions PR smoke-eval runner + nightly full-suite & red-team cron + "
            "5-second health/quality/cost dashboard."
        ),
        canonical_examples=[
            dict(
                id="braintrust-eval-loop",
                company="Braintrust",
                role="Trace-to-dataset CI eval platform",
                why="Documents an offline-plus-online evaluation loop with scorers, datasets and agent evaluation.",
                docs_url="https://www.braintrust.dev/docs/guides/evals",
                case_url="https://www.braintrust.dev/docs/guides/evals",
            ),
            dict(
                id="langfuse-oss-obs",
                company="Langfuse",
                role="Open-source LLM tracing & prompt versioning",
                why="Open, self-hostable tracing built on OpenTelemetry, with cost and latency tracking across every LLM call.",
                docs_url="https://langfuse.com/docs",
                case_url="https://langfuse.com/docs",
            ),
            dict(
                id="ramp-eval-flywheel",
                company="Ramp",
                role="High-volume fintech AI eval engineering",
                why="Monitors a merchant-classification agent against incorrect merchant reports and bounds what the model is allowed to change.",
                docs_url="https://builders.ramp.com/post/fixing-merchant-classifications-with-ai",
                case_url="https://builders.ramp.com/post/fixing-merchant-classifications-with-ai",
            ),
        ],
        when_founding_engineer=(
            "Build your 1-command eval script by Week 2 on 50 real traces — it is your single biggest moat for shipping faster than big competitors."
        ),
        failure_modes=[
            "Logging raw customer PII, cookies, or API keys inside unredacted prompt traces.",
            "Trusting uncalibrated 1-10 LLM-judge averages that drift from human expert labels without anyone measuring agreement.",
            "Zero alerts on silent model drift or runaway daily token spend until the monthly invoice lands.",
            "Running 20-minute expensive eval suites on every commit instead of tiered PR smoke vs. nightly full runs.",
        ],
        topics=["obs", "bench", "judge", "agenteval", "flywheels", "cost"],
        refs=[
            ("Hamel Husain: Field Guide to AI Evals", "https://hamel.dev/blog/posts/evals/"),
            ("Anthropic: Demystifying Evals for AI Agents", "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"),
            ("OpenTelemetry GenAI Semantic Conventions", "https://opentelemetry.io/docs/specs/semconv/gen-ai/"),
        ],
    ),

    # ── 6. Model Routing, Cascades & Prompt Caching ───────────────────────────
    dict(
        id="model-routing-caching",
        name="Model Routing, Cascades & Prefix Prompt Caching",
        category="evals-routing-safety",
        triad="systems",
        tagline="Cut inference spend and protect uptime via multi-provider gateways, cheap-first cascades, and cache-aligned prefixes.",
        core_thesis=(
            "Sending every request to a $10/$50 frontier reasoning model destroys SaaS margins and creates single-vendor outage risk. "
            "A thin LLM gateway pins versions, maximizes 0.1x-price prefix cache reads, routes easy queries to fast cheap models, "
            "escalates hard cases via confidence cascades, and fails over automatically."
        ),
        request_lifecycle=[
            "1. Request enters gateway with `org_id`, budget check, and route policy; an exact or semantic cache answers repeated hot queries before any model call.",
            "2. Lightweight classifier or rule router picks tier: Very Cheap (classification/extract), Workhorse (daily RAG/code), or Frontier (complex reasoning).",
            "3. Prompt builder orders immutable system + tools + static docs first to hit provider KV prefix cache (0.1x cache-read rate on Anthropic).",
            "4. Cascade verifies cheap-model confidence/schema; only low-confidence or failed outputs escalate to frontier tier.",
            "5. Circuit breaker handles 429/5xx with backoff + cross-provider fallback while logging exact USD cost against tenant caps.",
        ],
        state_data_layer=(
            "Redis for sliding-window rate limits, atomic credit reservations, and exact/semantic response caches; "
            "PostgreSQL for versioned routing configs, tenant spend ledgers, and deprecation schedules."
        ),
        deployment_topology=(
            "Stateless LLM Gateway proxy (LiteLLM / Cloudflare AI Gateway / custom FastAPI-TS router) fronting Anthropic, OpenAI, "
            "Google, and self-hosted vLLM/SGLang endpoints with Batch API workers for async jobs."
        ),
        canonical_examples=[
            dict(
                id="cloudflare-ai-gateway",
                company="Cloudflare AI Gateway",
                role="Edge multi-provider caching, fallbacks & rate caps",
                why="One-URL proxy with logging, caching, rate limiting, request retries and model fallback across providers.",
                docs_url="https://developers.cloudflare.com/ai-gateway/",
                case_url="https://developers.cloudflare.com/ai-gateway/",
            ),
            dict(
                id="litellm-proxy",
                company="LiteLLM",
                role="Open-source unified 100+ model proxy & budgets",
                why="Gives teams an OpenAI-compatible gateway with per-key spend caps, fallbacks, and latency-based routing.",
                docs_url="https://docs.litellm.ai/",
                case_url="https://docs.litellm.ai/docs/proxy/quick_start",
            ),
            dict(
                id="route-llm-berkeley",
                company="LMSYS RouteLLM",
                role="Learned strong-vs-weak model routing",
                why="Learned routers cut cost by over 2x in some cases without compromising response quality, by choosing between a strong and a weak model.",
                docs_url="https://arxiv.org/abs/2406.18665",
                case_url="https://lmsys.org/blog/2024-07-01-routellm/",
            ),
        ],
        when_founding_engineer=(
            "Put EVERY model call behind your own 100-line gateway wrapper on Day 1 so model deprecations, caching, and cost-down cascades are 1-line config edits."
        ),
        failure_modes=[
            "Reusing identical prompts verbatim across different models without re-verifying on your eval set (harness recession).",
            "Breaking prompt caching with dynamic timestamps or shuffled tool lists at the top of system prompts.",
            "Using floating aliases (`latest`) instead of pinned model snapshots, causing silent overnight behavior shifts.",
            "Retry storms multiplying 429 rate-limit failures across providers without jitter or circuit breakers.",
        ],
        topics=["gateway", "models", "cost", "kvmem", "decode", "serve"],
        refs=[
            ("RouteLLM (arXiv:2406.18665)", "https://arxiv.org/abs/2406.18665"),
            ("Optimal Test-Time Compute (arXiv:2408.03314)", "https://arxiv.org/abs/2408.03314"),
            ("Anthropic Prompt Caching", "https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching"),
        ],
    ),

    # ── 7. Structured Output & Guardrails ─────────────────────────────────────
    dict(
        id="structured-output-guardrails",
        name="Structured Output, Constrained Decoding & Guardrails",
        category="evals-routing-safety",
        triad="foundations",
        tagline="Enforce deterministic JSON grammars, capability separation, and layered input/output guardrails around stochastic models.",
        core_thesis=(
            "Downstream software breaks on prose. Constrained decoding (FSM/CFG token masking like XGrammar/Outlines) guarantees valid JSON syntax, "
            "while application-layer Pydantic/Zod invariants, input/output classifiers, and CaMeL capability isolation enforce semantic and security correctness."
        ),
        request_lifecycle=[
            "1. Input firewall checks rate limits, scrubs PII/secrets, and runs lightweight prompt-injection & topic classifiers.",
            "2. Model generates under strict JSON Schema / CFG grammar constraint (`strict: true` / XGrammar) eliminating syntax parse errors.",
            "3. Application boundary parses output through Pydantic/Zod domain validators (checking IDs, ranges, dates, enum invariants).",
            "4. Semantic failure triggers bounded structured repair retry (passing exact validation error back, max 2 retries) or safe fallback.",
            "5. Output guardrail verifies zero policy violations, PII leaks, or unauthorized URLs/markdown images before returning to client.",
        ],
        state_data_layer=(
            "Single-source Pydantic/Zod schema registry shared between LLM prompts, API routes, and DB models, "
            "paired with audit tables logging blocked/repaired policy events."
        ),
        deployment_topology=(
            "In-process schema validation + fast parallel guardrail classifiers (small classifiers or a small LLM) "
            "+ strict CSP and HTML sanitization on the frontend."
        ),
        canonical_examples=[
            dict(
                id="instructor-structured",
                company="Instructor (Jason Liu)",
                role="Typed Pydantic/Zod extraction & validation retries",
                why="Made typed LLM function outputs with automatic semantic validation retries the standard Python/TS pattern.",
                docs_url="https://python.useinstructor.com/",
                case_url="https://python.useinstructor.com/",
            ),
            dict(
                id="xgrammar-mlc",
                company="XGrammar (MLC / CMU)",
                role="Zero-overhead CFG constrained decoding engine",
                why="Co-designed with the inference engine to make grammar-constrained decoding near-zero overhead, with up to 100x faster grammar execution.",
                docs_url="https://xgrammar.mlc.ai/",
                case_url="https://arxiv.org/abs/2411.15100",
            ),
            dict(
                id="anthropic-const-classifiers",
                company="Anthropic (Constitutional Classifiers)",
                role="Defense-in-depth jailbreak & misuse filtering",
                why="Demonstrated fast layered classifiers guarding high-risk outputs without destroying benign utility.",
                docs_url="https://www.anthropic.com/research/constitutional-classifiers",
                case_url="https://arxiv.org/abs/2501.18837",
            ),
        ],
        when_founding_engineer=(
            "Use strict structured outputs + Pydantic/Zod parsing on EVERY non-chat workflow (extraction, routing, classification, tool args) — never regex-scrape prose."
        ),
        failure_modes=[
            "Confusing syntactically valid JSON with semantically true values (valid JSON can still hallucinate wrong numbers!).",
            "Over-constraining reasoning inside a rigid JSON key before the model gets a `reasoning` scratchpad field, hurting accuracy.",
            "Relying on slow 1.5s LLM-based input guardrails that double TTFT on every benign user message.",
            "Treating guardrail classifiers as a replacement for architectural tenant ACLs and least-privilege tools.",
        ],
        topics=["apilayer", "guard", "inject", "decode", "privacy", "governance"],
        refs=[
            ("XGrammar Paper (arXiv:2411.15100)", "https://arxiv.org/abs/2411.15100"),
            ("Constitutional Classifiers (arXiv:2501.18837)", "https://arxiv.org/abs/2501.18837"),
            ("CaMeL Security by Design (arXiv:2503.18813)", "https://arxiv.org/abs/2503.18813"),
        ],
    ),

    # ── 8. Voice & Multimodal Realtime AI ─────────────────────────────────────
    dict(
        id="voice-multimodal-realtime",
        name="Voice & Multimodal Realtime Pipelines (WebRTC / S2S)",
        category="multimodal-edge-solo",
        triad="production",
        tagline="Stream audio, vision, and tool calls over WebRTC with fast turn-taking, barge-in interruption, and native speech models.",
        core_thesis=(
            "Conversation breaks when replies stall or the agent talks over the speaker. Production voice/multimodal systems replace "
            "request-response HTTP with persistent WebRTC media tracks, streaming VAD -> STT -> LLM -> TTS (or native speech-to-speech), "
            "instant barge-in cancellation, and asynchronous tool-call filler handling."
        ),
        request_lifecycle=[
            "1. Browser or SIP phone establishes a low-jitter WebRTC media connection (LiveKit / Daily) with echo cancellation.",
            "2. Streaming voice activity detection plus a turn-detection model separates a finished turn from a mid-sentence pause.",
            "3. Cascaded pipeline streams audio -> Deepgram/Whisper STT -> streaming LLM -> sentence-chunked Cartesia/ElevenLabs TTS (or native S2S).",
            "4. If the user speaks mid-response (barge-in), the pipeline flushes audio playback buffers and aborts the in-flight LLM stream immediately.",
            "5. Async tool calls (CRM lookup, calendar booking) run with brief conversational acknowledgments and strict timeouts.",
        ],
        state_data_layer=(
            "Session call transcript, audio recording blobs (S3/R2 with consent/redaction), turn-level latency metrics "
            "(VAD, STT, LLM TTFT, TTS TTFB), and CRM/booking state in Postgres."
        ),
        deployment_topology=(
            "Stateful media-worker pods colocated near WebRTC SFU edge regions (LiveKit Cloud / Daily + Pipecat containers) "
            "with SIP telephony trunks (Twilio/Telnyx) for phone agents."
        ),
        canonical_examples=[
            dict(
                id="pipecat-daily",
                company="Daily / Pipecat",
                role="Open-source real-time voice & multimodal pipeline",
                why="Composable frame pipelines with WebRTC transports, handoff and fan-out between agents, and pluggable STT/LLM/TTS services.",
                docs_url="https://github.com/pipecat-ai/pipecat",
                case_url="https://github.com/pipecat-ai/pipecat",
            ),
            dict(
                id="livekit-agents",
                company="LiveKit",
                role="WebRTC media infrastructure & Agents framework",
                why="WebRTC transport, turn detection and telephony for voice agents, with an OpenAI Realtime integration.",
                docs_url="https://docs.livekit.io/agents/",
                case_url="https://docs.livekit.io/agents/",
            ),
            dict(
                id="elevenlabs-voice",
                company="ElevenLabs",
                role="Ultra-low-latency expressive TTS & conversational AI",
                why="Flash v2.5 streams speech at a published median latency of about 100 ms, at half the per-character price of the model it replaced.",
                docs_url="https://elevenlabs.io/docs/models",
                case_url="https://elevenlabs.io/docs/overview",
            ),
        ],
        when_founding_engineer=(
            "Start with a cascaded WebRTC pipeline (`Pipecat` or `LiveKit Agents` + Deepgram + Workhorse LLM + Cartesia/ElevenLabs) for controllable tools & evals; "
            "reach for native speech-to-speech when vocal emotion and ultra-low latency dominate."
        ),
        failure_modes=[
            "Running live audio over plain HTTP/WebSockets without WebRTC jitter buffers, causing choppy phone/mobile UX.",
            "Triggering false barge-ins from background noise or waiting 2.5 seconds after the user finishes talking.",
            "Silent 5-second dead air while an un-streamed tool call hits a slow CRM API.",
            "Skipping real audio/noisy-transcript evals (background noise, accents, Arabic/English code-switching).",
        ],
        topics=["voiceagents", "asr", "tts", "s2s", "visionapps", "multimodal", "genmedia"],
        refs=[
            ("Voice AI & Voice Agents Illustrated Primer", "https://voiceaiandvoiceagents.com/"),
            ("Pipecat Open Source", "https://github.com/pipecat-ai/pipecat"),
            ("LiveKit Agents Docs", "https://docs.livekit.io/agents/"),
        ],
    ),

    # ── 9. Local, Edge & Self-Hosted Inference ────────────────────────────────
    dict(
        id="local-edge-inference",
        name="Local, Edge & Self-Hosted Open-Weight Inference",
        category="multimodal-edge-solo",
        triad="systems",
        tagline="Run quantized open-weight models on laptops, browsers (WebGPU), or dedicated vLLM/SGLang GPU fleets with zero per-token API rent.",
        core_thesis=(
            "Memory bandwidth dictates LLM decode speed. Combining FP8/NVFP4 or 4-bit GGUF quantization, PagedAttention/RadixAttention, "
            "speculative decoding, and disaggregated prefill/decode unlocks private offline execution on Apple Silicon/edge devices "
            "and lower unit cost at sustained GPU cluster utilization."
        ),
        request_lifecycle=[
            "1. Edge/local client (`llama.cpp` / `mlx-lm` / Ollama / WebLLM) loads GGUF or MLX 4-bit weights into unified RAM/VRAM.",
            "2. Server-grade open deployments route requests through vLLM/SGLang continuous batching + prefix KV-cache radix tree.",
            "3. Prefill (compute-bound) processes prompt tokens in parallel; decode (memory-bandwidth-bound) streams tokens via speculative draft heads.",
            "4. Grammar engine (`XGrammar`) masks logits per step for guaranteed JSON/tool compliance with near-zero overhead.",
            "5. Autoscaler monitors KV-cache pressure, TTFT, and ITL — spilling burst overflow to frontier APIs via gateway.",
        ],
        state_data_layer=(
            "Paged GPU HBM KV-cache blocks (vLLM/SGLang), host RAM/NVMe prefix cache tier (Mooncake/LMCache), "
            "and content-addressed GGUF/safetensors model registries."
        ),
        deployment_topology=(
            "Local desktop/mobile (`mlx-lm`, `llama.cpp`, `WebGPU`) OR dedicated H100/B200/L40S Kubernetes/Modal/Baseten "
            "vLLM/SGLang clusters with disaggregated prefill/decode pools."
        ),
        canonical_examples=[
            dict(
                id="vllm-pagedattention",
                company="vLLM",
                role="Industry-standard open-weight serving engine",
                why="Introduced PagedAttention to stop KV-cache fragmentation, and the serving stack adds continuous batching and quantized kernels.",
                docs_url="https://docs.vllm.ai/",
                case_url="https://arxiv.org/abs/2309.06180",
            ),
            dict(
                id="sglang-radixattention",
                company="SGLang",
                role="RadixAttention prefix-sharing serving runtime",
                why="Excels on multi-turn agentic workloads where thousands of calls share long system prompts and tool trees.",
                docs_url="https://docs.sglang.ai/",
                case_url="https://lmsys.org/blog/2024-01-17-sglang/",
            ),
            dict(
                id="llamacpp-mlx",
                company="llama.cpp & Apple MLX",
                role="Local CPU/Metal/edge inference engines",
                why="llama.cpp runs quantized GGUF models across CPU and GPU backends; MLX targets Apple Silicon natively.",
                docs_url="https://github.com/ggml-org/llama.cpp",
                case_url="https://github.com/ml-explore/mlx-lm",
            ),
        ],
        when_founding_engineer=(
            "Use local `mlx-lm`/`Ollama` for zero-cost privacy prototyping, and move to self-hosted vLLM/SGLang ONLY once steady API spend "
            "exceeds the monthly cost of a GPU you would keep busy (or strict VPC/data-residency contracts require it) so idle GPUs don't burn your runway."
        ),
        failure_modes=[
            "Renting dedicated GPUs around the clock at low utilization, paying more than serverless token APIs.",
            "Degrading accuracy silently by aggressive 2-bit/3-bit quantization without re-running your golden eval suite.",
            "Ignoring KV-cache memory growth at long contexts (32k-128k), causing OOM crashes or severe queuing stalls.",
            "Missing hybrid burst failover to hosted APIs during sudden traffic spikes.",
        ],
        topics=["local", "serve", "kvmem", "quant", "kernels", "gpuperf", "decode"],
        refs=[
            ("PagedAttention / vLLM (arXiv:2309.06180)", "https://arxiv.org/abs/2309.06180"),
            ("SGLang RadixAttention (arXiv:2312.07104)", "https://arxiv.org/abs/2312.07104"),
            ("Inference Engineering Open Book", "https://www.inferenceengineering.com/"),
        ],
    ),

    # ── 10. Solo Founder AI Workforce ─────────────────────────────────────────
    dict(
        id="solo-founder-ai-workforce",
        name="Solo Founder AI Workforce (One-Man AI Company Stack)",
        category="multimodal-edge-solo",
        triad="production",
        tagline="One technical founder orchestrating spec-driven coding agents, automated support/ops agents, eval gates, and lean SaaS infra.",
        core_thesis=(
            "A single AI-native founder in 2026 can ship and operate products that previously required a small team — "
            "by treating coding agents, customer-support RAG, outbound/content assistants, and CI eval gates as a tightly verified workforce "
            "under human architectural ownership, strict spend caps, and boring single-repo infra."
        ),
        request_lifecycle=[
            "1. Spec & Design: Founder writes a crisp 1-page RFC/spec + acceptance tests (`CLAUDE.md` / `AGENTS.md` + `SKILL.md` playbooks).",
            "2. Parallel Implementation: 2-3 coding-agent sessions run in isolated Git worktrees (Orca / Claude Code / Codex) against unit + E2E + eval suites.",
            "3. Human Security & Diff Gate: Founder reviews every security/auth/billing/migration line and merges only green CI + passing golden evals.",
            "4. Automated Product & Ops Agents: Scoped RAG support bot handles Tier-1 tickets, automated triage summarizes Sentry/Langfuse anomalies, Stripe handles billing.",
            "5. Weekly Founder Cadence: 1-hour trace error analysis -> update golden eval set -> ship cost-down or UX upgrade -> publish public build log.",
        ],
        state_data_layer=(
            "Boring single-repo monolith + PostgreSQL (`pgvector` + FTS + transactional outbox + tenant RLS) + "
            "Langfuse/Sentry traces + Git-versioned specs, evals, and ADRs."
        ),
        deployment_topology=(
            "Zero-toil PaaS/edge stack (Vercel/Cloudflare Workers + Fly.io/Hetzner Docker + Neon/Supabase Postgres + R2) "
            "with automated PITR backups, 1-command rollbacks, and hard API spend kill switches."
        ),
        canonical_examples=[
            dict(
                id="solo-sdd-skills",
                company="Spec-Driven Solo Stack (Skills + Superpowers + Orca)",
                role="Parallel worktree agentic software delivery",
                why="Runs Claude Code, Codex and other coding agents in parallel, each in its own worktree, so one engineer can review and merge independent changes.",
                docs_url="https://orca.dev/",
                case_url="https://github.com/stablyai/orca",
            ),
            dict(
                id="linear-lean-craft",
                company="Linear (public method)",
                role="Scoping and craft practices for small teams",
                why="Publishes the practices Linear is built on: scope projects down, write issues not user stories, build with users and keep launching.",
                docs_url="https://linear.app/method",
                case_url="https://linear.app/data/code-review",
            ),
        ],
        when_founding_engineer=(
            "Default operating architecture when building solo or as Founding Engineer #1: automate repeatable code, QA, support, and trace triage "
            "while keeping product judgment, customer interviews, security review, and unit economics 100% human-owned."
        ),
        failure_modes=[
            "Blind 'vibe coding' merges into auth, multi-tenant SQL, or billing without reading diffs or running IDOR tests.",
            "Automating customer discovery away instead of doing 5 real user interviews before building.",
            "Drowning in 14 SaaS subscriptions and premature Kubernetes instead of one boring Postgres + gateway stack.",
            "Zero hard spend caps or eval regression checks allowing a single agent bug to burn runway overnight.",
        ],
        topics=["l-sdd-skills", "l-ai-stacks", "l-ade-worktrees", "coding", "supportagents", "bizauto", "cost", "flywheels"],
        refs=[
            ("Anthropic: Claude Code Best Practices", "https://www.anthropic.com/engineering/claude-code-best-practices"),
            ("Orca: agent development environment", "https://orca.dev/"),
            ("Matt Pocock: Agent Skills", "https://github.com/mattpocock/skills"),
            ("Superpowers (obra)", "https://github.com/obra/superpowers"),
        ],
    ),
]
