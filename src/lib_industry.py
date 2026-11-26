"""Industry layer: Pace & Outpace the AI industry (November 2026).

Covers what you must learn to match the 2026 hiring/shipping bar ("Pace"),
what separates the top 1–5% over the next 12–24 months ("Outpace"), what is
commoditizing/fading, the 7 real AI engineering roles, live vs dead benchmarks,
production reality traps, and the highest-trust zero-hype signal diet.
"""

INDUSTRY_INTRO = (
    "In late 2026, the AI market moved cleanly past demos and thin prompt wrappers into production "
    "reliability, agentic harnesses, verifiable evaluations, and unit economics. Enterprise AI spend "
    "surged past $176B, agents drive ~80% of OpenRouter tokens, and the bottleneck is no longer "
    "access to frontier models — it is wiring probabilistic models into messy real-world systems "
    "with proofs, sandboxes, and margins."
)

# ---------------------------------------------------------------------------
# Pace vs Outpace vs Commoditizing
# ---------------------------------------------------------------------------
SHIFTS = {
    "pace": [
        dict(
            title="Context & Harness Engineering (not just prompting)",
            summary="Managing the model's attention budget (just-in-time retrieval, compaction, external scratchpads, tool search) and wrapping it in deterministic checks, sandboxes, and budgets.",
            why="Prompt wording is table stakes. Production reliability lives in what enters the window and what the harness verifies outside the model.",
            topics=["r-context", "r-harness", "agents", "memory"],
            source=("Anthropic · Effective context engineering", "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
        ),
        dict(
            title="Eval-Driven Development (Error Analysis → Calibrated Judges → CI Gates)",
            summary="Reading 100 real traces, naming concrete failure modes, writing deterministic assertions first, calibrating binary LLM judges (TPR/TNR) against human labels, and measuring pass^k.",
            why="Evals are the #1 hiring filter and the difference between a demo that stalls in pilot and a product that improves every week.",
            topics=["judge", "agenteval", "rageval", "bench"],
            source=("Hamel Husain · Field Guide to Rapidly Improving AI Products", "https://hamel.dev/blog/posts/field-guide/"),
        ),
        dict(
            title="Structured Outputs, Gateways & Token/Cache Economics",
            summary="Pydantic/Zod validation with semantic checks and bounded repair; multi-provider aliases with circuit breakers; cache-friendly prefixes (>85% cache reads) and cost-per-successful-task accounting.",
            why="Cache reads are 90–95%+ of agent tokens, tokenizers differ by ~30% across vendors, and models deprecate every few months.",
            topics=["apilayer", "gateway", "cost", "tokenize"],
            source=("Anthropic · Prompt caching", "https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching"),
        ),
        dict(
            title="Hybrid / Agentic RAG with Verified Citations & Refusal",
            summary="Structure-aware chunking, BM25 + dense + RRF + reranking, permission-aware ACL filtering, programmatic citation checks, and calibrated abstention on unanswerable queries.",
            why="Databases and private docs are touched by ~91% of enterprise AI apps; naive vector-only RAG fails silently on tables, IDs, and permissions.",
            topics=["ingest", "retrieval", "rag", "agenticrag", "docai"],
            source=("Jason Liu · Systematically Improving RAG", "https://improvingrag.com/"),
        ),
        dict(
            title="Tool Design, MCP (2026-07-28) & Least-Privilege Security",
            summary="Clean tool contracts, stateless MCP servers, progressive-disclosure Agent Skills, and breaking the lethal trifecta (private data + untrusted content + external action) below the LLM.",
            why="Prompt injection has no pure-prompt cure; enterprise buyers block launches without real sandboxes, DB read-only roles, and audit trails.",
            topics=["protocols", "inject", "guard", "agents"],
            source=("Simon Willison · The lethal trifecta for AI agents", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/"),
        ),
        dict(
            title="Observability, Tracing & Production Async Systems",
            summary="Async Python/TypeScript, OpenTelemetry GenAI traces linking prompts/tools/chunks/costs, rate-limit handling, and reproducible replay of failing trajectories.",
            why="Hiring loops increasingly test systems fundamentals + trace debugging over ML trivia.",
            topics=["obs", "gateway", "workflows"],
            source=("OpenTelemetry · GenAI Semantic Conventions", "https://opentelemetry.io/docs/specs/semconv/gen-ai/"),
        ),
    ],
    "outpace": [
        dict(
            title="Automated Harness Adaptation & Loop Engineering",
            summary="Using outer meta-loops that inspect failure trajectories and evolve instructions, tools, and verifiers on frozen suites — recovering ~90% of frontier quality on small models at a tiny fraction of cost.",
            why="Cheaper, faster, and reversible compared to weight fine-tuning. Understanding 'harness recession' (scaffolding is model-relative) puts you years ahead.",
            topics=["r-harness", "r-loop", "distil", "agenteval"],
            source=("Better Harnesses, Smaller Models (arXiv 2607.08938)", "https://arxiv.org/abs/2607.08938"),
        ),
        dict(
            title="Verifiable RL Environments & RLVR / GRPO Post-Training",
            summary="Designing cheat-proof programmatic reward environments (tests, compilers, simulators, business verifiers) and training specialist models via GRPO/agentic RL.",
            why="RL environments became a multi-billion-dollar industry in 2026 (Applied Compute, Prime Intellect, Mercor, Cognition). Custom RL on proprietary workflows is the deepest technical moat.",
            topics=["rlreason", "agenticrl", "peft", "distil"],
            source=("Sebastian Raschka · Build a Reasoning Model (From Scratch)", "https://github.com/rasbt/reasoning-from-scratch"),
        ),
        dict(
            title="Durable Long-Running Agents & Brain/Hands Decoupling",
            summary="Decoupling stateless reasoning harnesses from isolated execution sandboxes and append-only session logs, using Temporal/checkpointers and transactional state footprints for multi-hour autonomous runs.",
            why="The leap from 30-second chat turns to multi-hour autonomous work (coding, research, back-office) is a distributed-systems problem, not a prompt problem.",
            topics=["workflows", "r-harness", "r-graph", "coding"],
            source=("Anthropic · Scaling Managed Agents", "https://www.anthropic.com/engineering/managed-agents"),
        ),
        dict(
            title="Real-Time Voice (Cascaded & Full-Duplex) & Multimodal Grounding",
            summary="Sub-800ms WebRTC/SIP voice pipelines with semantic turn-taking, barge-in, noisy-audio robustness, and visual/screen grounding for document and GUI agents.",
            why="Voice and messy multimodal workflows (phone support, healthcare scribes, field ops, Arabic-dialect voice) have huge commercial budgets and very few engineers who can hit real-time latency bars.",
            topics=["voiceagents", "asr", "tts", "s2s", "visionapps", "computeruse"],
            source=("Voice AI & Voice Agents: An Illustrated Primer", "https://voiceaiandvoiceagents.com/"),
        ),
        dict(
            title="Inference Economics, Prefix-Aware Serving & GPU Roofline Mastery",
            summary="KV-cache/roofline arithmetic, vLLM/SGLang RadixAttention prefix caching, FP8/NVFP4 quantization, speculative decoding, disaggregated prefill/decode, and custom Triton kernels.",
            why="Inference is the largest infrastructure profit pool. Engineers who can cut inference cost 5–10× or self-host open frontier weights cleanly own the P&L.",
            topics=["serve", "kvmem", "gpuperf", "quant", "decode", "kernels"],
            source=("Horace He · Making Deep Learning Go Brrrr", "https://horace.io/brrr_intro.html"),
        ),
        dict(
            title="Spec-Driven Delivery & Multi-Agent Verification Loops",
            summary="Orchestrating parallel coding/research agents in isolated worktrees with fresh-context reviewers, deterministic test gates, and machine-readable repo specs (`AGENTS.md`, `DESIGN.md`).",
            why="Software engineering itself is shifting from line-by-line typing to designing harnesses, specs, and verification loops that let one engineer safely steer 10× output.",
            topics=["coding", "codeeval", "multiagent", "r-loop"],
            source=("Cognition · Multi-Agents: What's Actually Working", "https://cognition.ai/blog/multi-agents-working"),
        ),
        dict(
            title="Forward-Deployed Vertical Mastery & Sovereign/Regional AI",
            summary="Shipping end-to-end inside regulated verticals (health, legal, finance, security) or underserved regional/dialect markets (e.g. Arabic-dialect support/voice with in-country hosting and compliance).",
            why="Horizontal chat is conquered by frontier labs. Durable startups and top-comp engineers win where ugly domain data, compliance, dialects, and verification loops form a moat.",
            topics=["adapt", "docai", "guard", "local", "voiceagents"],
            source=("YC Requests for Startups", "https://www.ycombinator.com/rfs"),
        ),
    ],
    "fading": [
        dict(
            title="Thin LLM API wrappers & generic chat UIs",
            why="Frontier labs absorb generic chat, memory, connectors, and basic document Q&A directly into ChatGPT, Claude, and Gemini.",
        ),
        dict(
            title="Horizontal 'do-anything' autonomous agents",
            why="YC batches dropped from ~50% horizontal agents in S25 to ~10% in S26. Reliability requires bounded environments, clear context, and verifiable outcomes.",
        ),
        dict(
            title="Framework-chasing without owning the loop",
            why="17 of 20 production teams in 'Measuring Agents in Production' used custom loops directly on model APIs. Frameworks change every 6 months; primitives endure.",
        ),
        dict(
            title="Citing saturated/dead benchmarks (MMLU, HumanEval, SWE-bench Verified)",
            why="These are contaminated or saturated. Decisions based on old leaderboards instead of live agentic benchmarks + your own eval set fail in production.",
        ),
        dict(
            title="Naive fixed-size chunking + vector-only RAG",
            why="Misses exact IDs, tables, cross-document structure, and permissions; loses to hybrid retrieval + reranking + structured parsing.",
        ),
        dict(
            title="Fine-tuning weights before exhausting evals, context & harness adaptation",
            why="Only ~10% of enterprise builders post-train. Without a frozen eval suite and a solid harness first, fine-tuning locks in bugs and deprecates when the next base model drops.",
        ),
    ],
}

# ---------------------------------------------------------------------------
# Industry Role Archetypes (2026)
# ---------------------------------------------------------------------------
ROLES = [
    dict(
        id="role-agent-eng",
        name="Agent & Harness Engineer",
        demand="Highest volume hiring category across AI-native companies (Sierra, Decagon, Cognition, Cursor, Anthropic)",
        owns="End-to-end agent loops, tool contracts, context compaction, execution sandboxes, guardrails, and pushing pass^k reliability from 60% to 98%.",
        hiring_bar="Take-home or live build of a real working agent with tools; debugging failing traces; designing an eval suite to prove whether an autonomous resolution was actually correct.",
        pace_vs_outpace="Pace: clean tool loop + structured outputs + basic evals. Outpace: automated harness optimization, durable crash recovery, sandboxing, and cutting token cost 5× via prompt caching.",
        stack=["Python / TypeScript", "Direct APIs / Agent SDKs", "MCP", "Docker / E2B", "OpenTelemetry", "Eval harnesses"],
        topics=["agents", "r-context", "r-harness", "r-loop", "workflows", "agenteval", "protocols", "inject"],
        projects=["p-support-agent", "p-coding-harness", "p-auto-harness-opt"],
        sources=[("Anthropic · Building effective agents", "https://www.anthropic.com/engineering/building-effective-agents"),
                 ("Anthropic · Demystifying evals for AI agents", "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents")],
    ),
    dict(
        id="role-fde",
        name="Forward-Deployed AI Engineer (FDE)",
        demand="Fastest-growing AI title (listings surged >7× YoY by mid-2026 across frontier labs & vertical startups)",
        owns="Embedding directly with strategic customers to wire AI into messy legacy systems, ERPs, EHRs, and compliance regimes — owning pilot-to-production ROI.",
        hiring_bar="Rapid full-stack/backend prototyping under ambiguity, strong customer scoping, pragmatic build-vs-buy judgment, and turning fuzzy business requirements into measurable evals.",
        pace_vs_outpace="Pace: shipping working integrations quickly. Outpace: turning one-off customer hacks into reusable vertical primitives, eval suites, and outcome-priced SLAs.",
        stack=["Python", "TypeScript", "SQL / APIs", "RAG / DocAI", "Voice / Workflows", "Security & Auth"],
        topics=["apilayer", "rag", "docai", "agents", "workflows", "judge", "guard", "cost"],
        projects=["p-vertical-pilot", "p-perm-rag", "p-support-agent"],
        sources=[("Shopify · Building production-ready agentic systems", "https://shopify.engineering/building-production-ready-agentic-systems"),
                 ("Menlo Ventures · State of Enterprise AI 2026", "https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/")],
    ),
    dict(
        id="role-ai-app",
        name="AI Product / Application Engineer",
        demand="Core role at every software company shipping AI-native features (Notion, Vercel, Linear, Glean, Granola)",
        owns="Model-call reliability, streaming & generative UX, permission-aware RAG, latency/cost optimization, and turning user edits into continuous quality flywheels.",
        hiring_bar="Systems design for an AI feature (latency budget, caching, fallback, streaming UX), live error analysis of bad outputs, and clean full-stack architecture.",
        pace_vs_outpace="Pace: streaming chat + basic RAG. Outpace: non-chat verification UX (diffs/citations/canvas), sub-second perceived latency, and tight implicit-feedback eval loops.",
        stack=["TypeScript / Python", "Vercel AI SDK", "Postgres + pgvector", "FastAPI / Next.js", "Langfuse / Braintrust"],
        topics=["apilayer", "gateway", "rag", "retrieval", "aiux", "judge", "obs", "cost"],
        projects=["p-llm-gateway", "p-perm-rag", "p-generative-ui"],
        sources=[("Chip Huyen · AI Engineering (repo)", "https://github.com/chiphuyen/aie-book"),
                 ("Eugene Yan · Patterns for Building LLM Systems", "https://eugeneyan.com/writing/llm-patterns/")],
    ),
    dict(
        id="role-evals",
        name="AI Evals & Reliability Engineer",
        demand="Exploding role as enterprises demand proof of ROI and safety before scaling agent autonomy",
        owns="Golden datasets, failure taxonomies, calibrated LLM judges, containerised multi-turn agent benchmarks, red-teaming suites, and CI release gates.",
        hiring_bar="Designing unbiased evals without data leakage, computing TPR/TNR + confidence intervals, diagnosing judge bias, and separating model flaws from harness bugs.",
        pace_vs_outpace="Pace: running Promptfoo/Braintrust suites. Outpace: realistic simulated-user environments (τ-bench style), automated failure-to-harness loops, and adversarial security evals.",
        stack=["Python", "Inspect AI", "Braintrust", "Docker", "Statistics / Bootstrap CIs", "OpenTelemetry"],
        topics=["judge", "agenteval", "rageval", "codeeval", "bench", "inject", "obs"],
        projects=["p-eval-engine", "p-mcp-secure-host", "p-auto-harness-opt"],
        sources=[("Hamel Husain · Evals FAQ", "https://hamel.dev/blog/posts/evals-faq/"),
                 ("UK AISI · Inspect AI", "https://inspect.aisi.org.uk/")],
    ),
    dict(
        id="role-inference",
        name="Inference & ML Systems Engineer",
        demand="High-scarcity, top-comp role at inference clouds (Fireworks, Baseten, Modal, fal), labs, and high-volume AI apps",
        owns="GPU fleet efficiency, vLLM/SGLang serving stacks, prefix caching, quantization (FP8/FP4), speculative decoding, disaggregated prefill/decode, and custom CUDA/Triton kernels.",
        hiring_bar="Roofline & KV-cache math on a whiteboard, debugging GPU OOMs/stalls with profiler traces, Triton/CUDA kernel optimization, and distributed serving trade-offs.",
        pace_vs_outpace="Pace: deploying vLLM cleanly with autoscaling. Outpace: writing fused Triton kernels, custom speculative-edit models, and squeezing 3× throughput on Blackwell-class GPUs.",
        stack=["PyTorch", "CUDA / Triton", "vLLM", "SGLang", "TensorRT-LLM", "C++ / Rust"],
        topics=["gpuperf", "kvmem", "kernels", "serve", "quant", "decode", "dist"],
        projects=["p-serve-bench", "p-triton-flash", "p-nanochat-run"],
        sources=[("Stanford CS336 · Language Modeling from Scratch", "https://stanford-cs336.github.io/spring2025/"),
                 ("Modal · GPU Glossary", "https://modal.com/gpu-glossary")],
    ),
    dict(
        id="role-posttrain",
        name="Post-Training & RL Environment Engineer",
        demand="Rapidly growing frontier role at labs, coding-agent leaders (Cognition, Cursor), and custom-RL startups (Applied Compute, Prime Intellect)",
        owns="Mid-training and SFT data mixtures, synthetic data pipelines, verifiable RL environments, GRPO/PPO/DPO training runs, reward-hacking prevention, and distillation.",
        hiring_bar="Debugging real RL/SFT training curves, spotting subtle reward hacks, designing scalable verifiable environments, and PyTorch distributed training fluency.",
        pace_vs_outpace="Pace: running LoRA/SFT with TRL. Outpace: building high-signal multi-turn agentic RL environments and running stable GRPO loops that push frontier task accuracy.",
        stack=["PyTorch", "TRL / verl", "FSDP / DeepSpeed", "Docker sandboxes", "Synthetic data pipelines"],
        topics=["sft", "pref", "rlreason", "agenticrl", "peft", "distil", "pdata", "baserun"],
        projects=["p-rlvr-grpo", "p-lora-vs-prompt", "p-nanochat-run"],
        sources=[("Nathan Lambert · RLHF Book", "https://rlhfbook.com/"),
                 ("Sebastian Raschka · Build a Reasoning Model", "https://github.com/rasbt/reasoning-from-scratch")],
    ),
    dict(
        id="role-founder",
        name="Founding AI Engineer / Technical Founder",
        demand="Small, high-leverage teams reaching $50M–$100M+ ARR with 15–50 engineers (Gamma, Lovable, Cursor, Harvey)",
        owns="Everything from user interviews and AI UX to evals, security, unit economics, pricing (outcome vs seat), and knowing which parts to buy vs build as your moat.",
        hiring_bar="Speed of iteration backed by real measurement, taste in UX, relentless focus on verifiable customer outcomes, and zero wasted effort on undifferentiated infrastructure.",
        pace_vs_outpace="Pace: launching an AI MVP in a week. Outpace: building a compounding data/eval flywheel and deep workflow integration that frontier labs won't trivially subsume.",
        stack=["Full-stack TS/Python", "Gateway + Prompt Caching", "Eval-driven loops", "Domain-specific harnesses"],
        topics=["adapt", "models", "aiux", "cost", "r-harness", "judge", "guard"],
        projects=["p-vertical-pilot", "p-coding-harness", "p-voice-agent"],
        sources=[("YC Requests for Startups", "https://www.ycombinator.com/rfs"),
                 ("Sequoia · AI Ascent 2026", "https://www.sequoiacap.com/article/ai-ascent-2026/")],
    ),
]

# ---------------------------------------------------------------------------
# Live vs Dead Benchmarks & Trusted Leaderboards (Late 2026)
# ---------------------------------------------------------------------------
BENCHMARKS = [
    dict(cat="Agentic & CLI", live="Terminal-Bench · MCP Atlas · GAIA-level successors · Agents' Last Exam",
         dead="Single-turn tool mocks · ToolBench (saturated)",
         why="Tests long-horizon shell, devops, security, and multi-step tool recovery inside real containers.",
         url="https://www.tbench.ai/"),
    dict(cat="Software Engineering", live="SWE-bench Pro · SWE-rebench · LiveCodeBench · SciCode",
         dead="HumanEval · MBPP · SWE-bench Verified (contaminated / near ceiling)",
         why="Private/copyleft repos and continuously updated problems resist training-set memorisation.",
         url="https://www.swebench.com/"),
    dict(cat="Interactive Business & Voice Agents", live="τ-bench / τ²-bench · τ-Voice · Full-Duplex-Bench",
         dead="Static single-turn support QA",
         why="Measures policy compliance, DB state correctness, pass^k consistency, and real-time voice turn-taking.",
         url="https://arxiv.org/abs/2406.12045"),
    dict(cat="Browser & Desktop Computer Use", live="OSWorld-Verified · BrowseComp · WebArena-Pro",
         dead="MiniWoB++ · Static HTML scraping benchmarks",
         why="Evaluates end-to-end GUI navigation, multi-page synthesis, and robustness on real OS/web apps.",
         url="https://os-world.github.io/"),
    dict(cat="Reasoning, Math & Frontier Knowledge", live="ARC-AGI-2 · GPQA Diamond · Humanity's Last Exam (HLE) · FrontierMath · AIME26",
         dead="MMLU · GSM8K · MATH-500 · HellaSwag",
         why="Separates genuine multi-step reasoning and novel synthesis from web-corpus recall.",
         url="https://arcprize.org/"),
    dict(cat="Long Context & Retrieval", live="LongBench v2 · MRCR / RULER · BIRD-SQL · Spider 2.0",
         dead="Simple single-needle-in-a-haystack · Spider 1.0",
         why="Exposes context rot, multi-hop reasoning loss over 100k+ tokens, and real enterprise SQL schemas.",
         url="https://bird-bench.github.io/"),
    dict(cat="Independent Meta-Leaderboards", live="Artificial Analysis (intelligence × speed × price) · LMArena (blind human Elo) · OpenRouter Rankings (real token share)",
         dead="Unverified vendor blog cherry-picks without harness disclosure",
         why="Use these 20 minutes/month as a shortlist generator — then always decide on your own private eval set.",
         url="https://artificialanalysis.ai/"),
]

# ---------------------------------------------------------------------------
# Production Reality Traps (Late 2026 operational wisdom)
# ---------------------------------------------------------------------------
PRODUCTION_TRAPS = [
    ("Model deprecation is an operational calendar",
     "Models shut down on fixed dates every quarter. Never hardcode provider strings across apps — route through versioned gateway aliases and keep a migration eval suite.",
     ["gateway", "models", "cost"]),
    ("Tokenizer inflation breaks per-token price comparisons",
     "Different vendors' tokenizers produce 15–30% different token counts on the exact same English text (and up to 2–4× gaps on Arabic/non-Latin). Compare $/successful task on your own corpus.",
     ["tokenize", "cost"]),
    ("Thinking tokens are billed output tokens",
     "Reasoning models can emit 3–10× more hidden reasoning tokens than visible answer tokens. Budget thinking effort explicitly per route or per-task margins silently invert.",
     ["rlreason", "cost", "decode"]),
    ("Prompt caching is the #1 agent cost lever",
     "Agent loops re-send growing prefixes on every step (cache reads are ~90–95% of agent tokens). Keeping static instructions and tool schemas stable at the top saves 5–10× immediately.",
     ["gateway", "r-context", "cost"]),
    ("Adapt the harness before you fine-tune or distil",
     "Empirical 2026 evidence shows automated harness adaptation recovers most of the SLM–LLM gap cheaply and reversibly. Fine-tune only after evals and harness tuning plateau.",
     ["r-harness", "adapt", "distil"]),
    ("Harness variance can exceed model variance",
     "Two teams running the exact same model on SWE-bench or Terminal-Bench can differ by 15+ points purely from tool definitions, compaction, and retry loops. Never trust a score without inspecting the harness.",
     ["r-harness", "bench", "frameworks"]),
]

# ---------------------------------------------------------------------------
# The Signal Diet: Most Updated, Prominent & Trustworthy Primary Sources
# ---------------------------------------------------------------------------
SIGNAL_DIET = [
    ("Weekly · Primary Engineering Blogs", [
        ("Anthropic Engineering", "https://www.anthropic.com/engineering", "Highest-signal essays on agents, context engineering, harnesses, tool design, and evals."),
        ("OpenAI Cookbook & Engineering", "https://cookbook.openai.com/", "Practical recipes for structured outputs, agent patterns, evals, and Codex/Responses APIs."),
        ("Simon Willison's Weblog", "https://simonwillison.net/", "Daily, grounded, hype-free tracking of model releases, local LLMs, MCP, and prompt-injection security."),
        ("Martin Fowler · Exploring GenAI & Harnesses", "https://martinfowler.com/articles/exploring-gen-ai.html", "Software-engineering rigor applied to coding agents, context engineering, and harnesses."),
        ("Hamel Husain's Blog", "https://hamel.dev/blog/", "The gold standard on AI evals, error analysis, and calibrated LLM judges."),
        ("Eugene Yan's Writing", "https://eugeneyan.com/", "Battle-tested system design patterns for production LLM and RecSys engineering."),
    ]),
    ("Bi-Weekly · Research & Post-Training Deep Dives", [
        ("Sebastian Raschka · Ahead of AI", "https://magazine.sebastianraschka.com/", "Best architectural breakdowns of open-weight models, reasoning/RLVR, and curated half-year paper lists."),
        ("Nathan Lambert · Interconnects", "https://www.interconnects.ai/", "Inside view of RLHF, RLVR, open-model recipes, and post-training economics."),
        ("Lilian Weng · Lil'Log", "https://lilianweng.github.io/", "Dense, textbook-quality literature surveys on agents, reward hacking, diffusion, and inference."),
        ("Chip Huyen's Blog", "https://huyenchip.com/blog/", "Clear, systems-first analyses of AI engineering, agents, and ML platforms."),
        ("Latent Space (Newsletter & Podcast)", "https://www.latent.space/", "Daily AINews summaries and deep interviews with frontier builders and AI Engineer World's Fair speakers."),
        ("Google DeepMind Blog", "https://deepmind.google/discover/blog/", "Frontier research breakthroughs: multimodal, AlphaFold/AlphaEvolve, world models, and robotics."),
    ]),
    ("Monthly · Independent Benchmarks & Market Reality", [
        ("Artificial Analysis", "https://artificialanalysis.ai/", "Independent intelligence, throughput, latency, and price comparisons across closed and open models."),
        ("LMArena (Chatbot Arena)", "https://lmarena.ai/", "Blind human-preference Elo across text, coding, vision, and search."),
        ("OpenRouter Rankings", "https://openrouter.ai/rankings", "Live real-world developer token share by model and by top agent/app."),
        ("Epoch AI", "https://epoch.ai/", "Rigorous empirical tracking of compute scaling, frontier benchmarks, and AI economics."),
        ("YC Requests for Startups", "https://www.ycombinator.com/rfs", "Sharpest signal of where top technical founders and investors are placing bets."),
    ]),
    ("Annual / Semi-Annual · Macro Reports Worth Reading Whole", [
        ("Menlo Ventures · State of Enterprise AI", "https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/", "Best breakdown of real enterprise AI budgets by category, model share, and agent infrastructure."),
        ("a16z · Top 100 Gen AI Consumer Apps", "https://a16z.com/100-gen-ai-apps-7/", "Consumer usage, retention, and spending power-law data."),
        ("Stanford HAI · AI Index Report", "https://hai.stanford.edu/ai-index", "Comprehensive annual data on research, investment, benchmarks, and global policy."),
        ("Sequoia · AI Ascent & Ramp AI Index", "https://www.sequoiacap.com/article/ai-ascent-2026/", "Investor thesis on the agent economy alongside Ramp's live corporate AI adoption & spend index."),
        ("Anthropic Economic Index", "https://www.anthropic.com/economic-index", "Empirical data on how real workers and developers actually use AI across tasks."),
    ]),
]


# ---------------------------------------------------------------------------
# Learning Flow for Industry: Pace & Outpace (Route-style sequential progression)
# ---------------------------------------------------------------------------
INDUSTRY_FLOW = dict(
    gives=[
        "Know exactly what 2026 hiring bars test and which table-stakes skills keep you competitive",
        "Avoid the 6 production traps and dead-end bets (thin wrappers, dead benchmarks, premature fine-tuning)",
        "Separate live 2026 benchmarks from saturated noise and run a disciplined 20-min/month signal diet",
    ],
    skips=[
        "Deep top-5% Outpace multipliers: automated harness adaptation, RLVR environments, durable agents, roofline serving (Outpace track)",
        "Full role-specific interview preparation across all 7 AI engineering archetypes and startup radar deep dives (Complete track)",
    ],
    tracks=[
        ("e", "Pace track", "match the 2026 bar"),
        ("n", "Outpace", "+ top-5% edge"),
        ("o", "Complete", "+ all roles & deep radar"),
    ],
    steps=[
        dict(
            id="if-pace", title="1 · Master the 2026 table stakes (Pace the industry)",
            after="Execute every production expectation that separates real AI engineers from prompt-demo builders.",
            done="You can point to working code or traces in your own repo for all six table-stakes shifts.",
            rows=[
                ("shift", "pace", 0, "e", "build", 4),
                ("shift", "pace", 1, "e", "build", 4),
                ("shift", "pace", 2, "e", "build", 3),
                ("shift", "pace", 3, "e", "build", 4),
                ("shift", "pace", 4, "e", "build", 3),
                ("shift", "pace", 5, "e", "build", 3),
            ],
        ),
        dict(
            id="if-traps", title="2 · Internalize the six production traps & fading bets",
            after="Spot the operational mistakes that blow budgets, break reliability, or waste months on commoditized layers.",
            done="Every proposal or architecture you write explicitly accounts for deprecations, tokenizer tax, thinking-token cost, caching, and harness-before-distil.",
            rows=[
                ("trap", 0, None, "e", "grasp", 1),
                ("trap", 1, None, "e", "grasp", 1),
                ("trap", 2, None, "e", "grasp", 1),
                ("trap", 3, None, "e", "grasp", 1),
                ("trap", 4, None, "n", "grasp", 2),
                ("trap", 5, None, "n", "grasp", 2),
            ],
        ),
        dict(
            id="if-bench", title="3 · Calibrate on live 2026 benchmarks & build your signal diet",
            after="Ignore saturated benchmarks, shortlist models in 20 minutes a month, and stay current without social-media noise.",
            done="You bookmark the 3 independent leaderboards plus 4–6 primary engineering feeds and never cite MMLU/HumanEval as capability proof.",
            rows=[
                ("bench", 6, None, "e", "grasp", 1),
                ("bench", 0, None, "e", "grasp", 1),
                ("bench", 1, None, "e", "grasp", 1),
                ("bench", 2, None, "n", "grasp", 1),
                ("bench", 3, None, "n", "skim", 1),
                ("bench", 4, None, "o", "skim", 1),
                ("bench", 5, None, "n", "grasp", 1),
            ],
        ),
        dict(
            id="if-outpace", title="4 · Build your top-5% Outpace edge (2026–2027)",
            after="Compound ahead of the industry in the exact high-leverage frontiers where talent is scarcest.",
            done="You pick 2–3 Outpace bets aligned with your career/studio and ship a verifiable capstone project for each.",
            rows=[
                ("shift", "outpace", 0, "n", "build", 6),
                ("shift", "outpace", 2, "n", "build", 6),
                ("shift", "outpace", 5, "n", "build", 5),
                ("shift", "outpace", 6, "n", "build", 6),
                ("shift", "outpace", 1, "o", "build", 8),
                ("shift", "outpace", 3, "o", "build", 6),
                ("shift", "outpace", 4, "o", "build", 8),
            ],
        ),
        dict(
            id="if-roles", title="5 · Target your role archetype & pass the real hiring bar",
            after="Align your portfolio, system-design stories, and take-home speed to the exact role you want to win.",
            done="You have 2–3 portfolio projects that directly match your target role's hiring bar and can defend every trade-off with numbers.",
            rows=[
                ("role", "role-agent-eng", None, "e", "grasp", 2),
                ("role", "role-ai-app", None, "e", "grasp", 2),
                ("role", "role-fde", None, "n", "grasp", 2),
                ("role", "role-evals", None, "n", "grasp", 2),
                ("role", "role-founder", None, "n", "grasp", 2),
                ("role", "role-inference", None, "o", "grasp", 3),
                ("role", "role-posttrain", None, "o", "grasp", 3),
            ],
        ),
    ],
)
