"""Founding Engineer AI Workbench & 5-Rung AI Production Ladder for AI Atlas v5.0.0.

Preserves all 5 existing v4.5 Engineering Ladder rung topic IDs
(r-prompt -> r-context -> r-harness -> r-loop -> r-graph) and the 3 Build-with-AI
workbench topics (l-sdd-skills, l-ai-stacks, l-ade-worktrees) verbatim, while adding
8 AI stack recipes tailored for founding engineers and solo one-man AI
company builders.
"""

LADDER_RUNGS = [
    ("r-prompt", "1 · Prompt Engineering", "Single-turn instruction & schema control"),
    ("r-context", "2 · Context Engineering", "Working-memory budgeting, RAG & prefix caching"),
    ("r-harness", "3 · Harness Engineering", "Tools, sandboxes, guardrails & eval-gated execution"),
    ("r-loop", "4 · Loop Engineering", "Long-horizon autonomous verify-and-repair loops"),
    ("r-graph", "5 · Graph Engineering", "Durable multi-agent state graphs & human approvals"),
]

WORKBENCH_META = dict(
    tag="FOUNDING ENGINEER AI WORKBENCH · 2026",
    title="Founding Engineer & Solo One-Man AI Company Workbench",
    subtitle=(
        "8 production AI stack recipes spanning typed LLM gateways, hybrid pgvector+BM25 RAG, "
        "CI golden evals & OTel tracing, stateless MCP & microVM sandboxes, spec-driven coding agents, "
        "vLLM/SGLang & RLVR post-training, realtime WebRTC voice, and local MLX/llama.cpp edge inference."
    ),
)

WORKBENCH_TOOLS = [
    dict(
        id="wb-ai-gateway",
        title="1. Typed LLM Gateway, Caching & Structured Output Stack",
        stack="Anthropic & OpenAI SDKs · LiteLLM · Instructor · Pydantic / Zod · Prompt Caching",
        when_to_use="Day-1 foundation for every AI product: versioned prompts, pinned model IDs, strict schema outputs, multi-provider fallback, and exact per-request token cost logs.",
        workflow_steps=[
            "Route every model call through one thin gateway wrapper that pins explicit model snapshots, enforces connect/read timeouts, and handles every stop_reason cleanly.",
            "Validate all structured extractions with Pydantic/Zod (Instructor or native structured outputs) and build a deterministic repair-or-reject path so malformed JSON never crashes production.",
            "Structure static system prompts and tool schemas first to sustain >=75% prompt-cache hits, and log real input/output/cache-read USD cost per user task.",
            "Rehearse automated provider fallback (primary -> secondary model or cached degradation) by intentionally blocking the primary endpoint in staging.",
        ],
        links=[
            ("Anthropic Docs", "https://docs.anthropic.com/en/docs/welcome"),
            ("OpenAI API Docs", "https://platform.openai.com/docs/overview"),
            ("Instructor Docs", "https://python.useinstructor.com/"),
            ("LiteLLM Docs", "https://docs.litellm.ai/"),
            ("Pydantic Docs", "https://docs.pydantic.dev/latest/"),
        ],
        topics=["apilayer", "gateway", "models", "r-prompt", "cost"],
    ),
    dict(
        id="wb-hybrid-rag",
        title="2. Hybrid Retrieval, Reranking & Grounded Citation Stack",
        stack="PostgreSQL + pgvector (HNSW) + BM25 FTS · RRF · Rerankers · Docling · Contextual Retrieval",
        when_to_use="Whenever an AI product answers from private customer docs, PDFs, SOPs, or databases where hallucinations, stale chunks, or cross-tenant leaks destroy trust.",
        workflow_steps=[
            "Enforce tenant/role ACL filters (WHERE org_id = $1) INSIDE SQL before ranking vectors or keywords — zero post-retrieval permission filtering.",
            "Combine BM25 full-text search with dense embeddings via Reciprocal Rank Fusion (RRF), prepend contextual chunk headers, and rerank top-40 candidates to top-6.",
            "Measure retrieval recall@5 and MRR separately from answer generation on >=50 real user questions before tuning prompts.",
            "Map every factual claim to verified chunk IDs and explicitly test unanswerable queries so the model abstains honestly rather than inventing citations.",
        ],
        links=[
            ("pgvector (GitHub)", "https://github.com/pgvector/pgvector"),
            ("Anthropic: Contextual Retrieval", "https://www.anthropic.com/engineering/contextual-retrieval"),
            ("PostgreSQL Full-Text Search", "https://www.postgresql.org/docs/current/textsearch.html"),
            ("Docling (GitHub)", "https://github.com/docling-project/docling"),
            ("Qdrant Docs", "https://qdrant.tech/documentation/"),
        ],
        topics=["retrieval", "rag", "ingest", "docai", "rageval", "r-context"],
    ),
    dict(
        id="wb-evals-obs",
        title="3. Eval-Driven LLMOps, Tracing & CI Regression Stack",
        stack="Promptfoo · Langfuse · Braintrust · OpenTelemetry GenAI · Golden JSONL Suites",
        when_to_use="Mandatory from Week 2 onward: turns 'vibe-checking 5 prompts' into an evidence-gated engineering flywheel that outlives any public leaderboard.",
        workflow_steps=[
            "Build a versioned dev/test golden dataset (>=50-100 real production traces) and run deterministic code assertions (schema, citations, latency, cost) before LLM judges.",
            "Calibrate every binary pass/fail LLM judge against your own human labels (tracking TPR/TNR on held-out examples) — avoid noisy 1-10 Likert rubrics.",
            "Propagate OpenTelemetry trace IDs across prompts, retrieval chunks, and tool spans into Langfuse/Braintrust with PII scrubbed before storage.",
            "Wire a fast golden subset + prompt-injection red-team suite into GitHub Actions so prompt or model regressions block merges automatically.",
        ],
        links=[
            ("Promptfoo Docs", "https://www.promptfoo.dev/docs/intro/"),
            ("Langfuse Docs", "https://langfuse.com/docs"),
            ("Braintrust Docs", "https://www.braintrust.dev/docs"),
            ("OpenTelemetry GenAI", "https://opentelemetry.io/docs/specs/semconv/gen-ai/"),
        ],
        topics=["bench", "judge", "agenteval", "obs", "flywheels"],
    ),
    dict(
        id="wb-agents-mcp",
        title="4. Agent Harness, Stateless MCP & Sandboxed Execution Stack",
        stack="MCP (2026-07-28 spec, stateless Streamable HTTP) · E2B / Modal sandboxes · LangGraph · Temporal · HITL Gates",
        when_to_use="When your AI moves beyond Q&A to take actions: running code, editing files, querying APIs, or executing durable multi-hour background workflows.",
        workflow_steps=[
            "Keep the agent loop simple and inspectable first; enforce strict step, token, USD cost, and wall-clock ceilings so runaway loops are mathematically impossible.",
            "Expose external tools through stateless MCP servers with tight descriptions, user-scoped OAuth permissions, and explicit human confirmation for destructive writes.",
            "Execute untrusted LLM-generated Python/bash strictly inside ephemeral microVM sandboxes (E2B/Modal/Firecracker) with no default egress and CPU/RAM caps.",
            "Checkpoint state after every tool turn (LangGraph/Temporal/Postgres) so long-running jobs resume cleanly after crashes or rate limits.",
        ],
        links=[
            ("Model Context Protocol", "https://modelcontextprotocol.io/docs/getting-started/intro"),
            ("Anthropic: Building Effective Agents", "https://www.anthropic.com/engineering/building-effective-agents"),
            ("E2B Sandboxes", "https://e2b.dev/docs"),
            ("LangGraph Docs", "https://langchain-ai.github.io/langgraph/"),
            ("Modal Docs", "https://modal.com/docs"),
        ],
        topics=["r-harness", "r-loop", "r-graph", "agents", "protocols", "sandboxes", "workflows"],
    ),
    dict(
        id="wb-coding-agents",
        title="5. Spec-Driven Coding Agents & Parallel Worktree Solo-Dev Stack",
        stack="Claude Code · OpenAI Codex · CLAUDE.md / AGENTS.md · Skills · Superpowers · Orca",
        when_to_use="Core multiplier for a 1-person AI company or founding engineer shipping full-stack features, migrations, and evals at 5-person velocity without sacrificing code quality.",
        workflow_steps=[
            "Maintain concise, high-signal repo instructions (`AGENTS.md` / `CLAUDE.md`) plus composable `SKILL.md` playbooks instead of stuffing sprawling prompts.",
            "Drive non-trivial work through a spec -> test -> small-diff -> verify loop: run typecheck, unit/integration tests, and linters automatically inside every agent iteration.",
            "Isolate parallel agent branches in clean Git worktrees (Orca / `git worktree`) with shared build caches so multiple tasks run concurrently without stepping on each other.",
            "Keep human line-by-line review mandatory on auth, tenant isolation, billing/idempotency, schema migrations, and prompt-injection boundaries.",
        ],
        links=[
            ("Claude Code Docs", "https://code.claude.com/docs/en/overview"),
            ("Matt Pocock Agent Skills", "https://github.com/mattpocock/skills"),
            ("Superpowers (obra)", "https://github.com/obra/superpowers"),
            ("OpenAI Codex CLI", "https://github.com/openai/codex"),
            ("Orca (agent development environment)", "https://orca.dev/"),
        ],
        topics=["l-sdd-skills", "l-ade-worktrees", "coding", "codeeval", "devopsagents", "appbuilders"],
    ),
    dict(
        id="wb-training-serving",
        title="6. Open-Weight Serving, Post-Training & RLVR Stack",
        stack="vLLM · SGLang (RadixAttention) · Unsloth · Hugging Face TRL · verl (GRPO) · FP8/NVFP4",
        when_to_use="When API unit costs break gross margins, strict data residency requires VPC hosting, or a domain-specific 7B-32B distilled model beats frontier latency and cost.",
        workflow_steps=[
            "Exhaust prompt caching, harness adaptation, and model routing FIRST; fine-tune or distill only after an eval set proves a durable cost, latency, or capability win.",
            "Train fast QLoRA/SFT or verifiable-reward GRPO runs with Unsloth, Hugging Face TRL, or verl on frozen train/val/test splits with logged configs and seeds.",
            "Serve open weights on vLLM (PagedAttention + prefix caching) or SGLang (RadixAttention for shared agentic prefixes) with FP8/NVFP4 quantization on Hopper/Blackwell GPUs.",
            "Benchmark TTFT, inter-token latency (ITL), and cost per 1M successful tokens under realistic concurrent traffic before cutting over from hosted APIs.",
        ],
        links=[
            ("vLLM Docs", "https://docs.vllm.ai/"),
            ("SGLang Docs", "https://docs.sglang.ai/"),
            ("Hugging Face TRL", "https://huggingface.co/docs/trl/index"),
            ("Unsloth (GitHub)", "https://github.com/unslothai/unsloth"),
            ("verl (HybridFlow)", "https://github.com/volcengine/verl"),
        ],
        topics=["serve", "kvmem", "quant", "peft", "rlreason", "distil", "kernels", "adapt"],
    ),
    dict(
        id="wb-voice-multimodal",
        title="7. Realtime Voice, Audio & Multimodal Document AI Stack",
        stack="Pipecat · LiveKit Agents · Deepgram / Whisper · Cartesia / ElevenLabs · WebRTC · VLMs",
        when_to_use="Building phone/browser voice agents, live multimodal copilots, or visual document/screen extractors where slow turn-taking kills natural conversation.",
        workflow_steps=[
            "Use WebRTC (LiveKit/Daily/Pipecat) instead of raw HTTP/WebSockets for voice transport to achieve low jitter, acoustic echo cancellation, and smooth user barge-in.",
            "Measure the end-to-end voice-to-voice budget (VAD + STT + LLM TTFT + TTS first byte) against a stated target — the Voice AI primer uses 1,500 ms as its reference — and stream phrase chunks directly into TTS.",
            "Route scanned PDFs, charts, and dense tables directly through vision-language models (VLMs) with structured schemas instead of brittle legacy OCR heuristics.",
            "Enforce explicit tool-call filler cues and deterministic fallbacks when live phone calls hit provider timeouts or noisy transcripts.",
        ],
        links=[
            ("Pipecat (GitHub)", "https://github.com/pipecat-ai/pipecat"),
            ("LiveKit Agents Docs", "https://docs.livekit.io/agents/"),
            ("Voice AI Primer", "https://voiceaiandvoiceagents.com/"),
            ("Hugging Face VLMs", "https://huggingface.co/blog/vlms-2025"),
        ],
        topics=["voiceagents", "asr", "tts", "s2s", "visionapps", "multimodal"],
    ),
    dict(
        id="wb-local-solo-stack",
        title="8. Local/Edge Inference, Code Mode & Solo-Founder Margin Stack",
        stack="llama.cpp · MLX-LM · Ollama · TanStack AI / Vercel AI SDK · Cloudflare Workers · Spend Caps",
        when_to_use="Shipping privacy-sensitive local/desktop AI apps, zero-cost prototyping on Apple Silicon, or running a lean solo AI SaaS with airtight gross-margin guardrails.",
        workflow_steps=[
            "Prototype and run private offline workflows on Apple Silicon (`mlx-lm`) or cross-platform CPU/GPU (`llama.cpp` GGUF K-quants / Ollama) with zero per-token API spend.",
            "Wire typed web/edge streaming UIs via Vercel AI SDK or TanStack AI Code Mode behind stateless Cloudflare Workers / Fly.io services with AbortSignal cancellation.",
            "Protect solo-founder gross margins (>70%) with atomic per-tenant Redis/Postgres token caps, cheap-model cascades (Haiku/Flash-Lite first pass), and Batch API for offline jobs.",
            "Publish a 1-page Trust Note covering provider zero-data-retention policies, PII redaction, and hard monthly spend kill switches before onboarding paying users.",
        ],
        links=[
            ("llama.cpp (GitHub)", "https://github.com/ggml-org/llama.cpp"),
            ("MLX-LM (GitHub)", "https://github.com/ml-explore/mlx-lm"),
            ("Ollama", "https://ollama.com/"),
            ("Vercel AI SDK", "https://ai-sdk.dev/docs/introduction"),
            ("TanStack AI", "https://tanstack.com/ai/latest"),
        ],
        topics=["local", "l-ai-stacks", "aiux", "cost", "privacy", "guard"],
    ),
]
