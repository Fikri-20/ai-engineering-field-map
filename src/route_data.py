"""The Route: an ordered path through the field map, labelled by priority.

Every topic on the map appears exactly once, in the step where it is first worth learning.
Each row says how important it is for a working AI engineer, how deep to go, how many
hours that depth takes, and the one source to use.

  priority  e = Essential      the fast track: the least study that makes you competent
            n = Nice to have   the practitioner route: adds depth that pays back in client work
            o = Optional       the complete route: specialist and frontier depth
  depth     build  you write it yourself and measure it
            grasp  you can explain it with numbers and use it in a decision (watch/read once,
                   then write five questions you can now answer)
            skim   one sitting: you know it exists, what it is for, and where to look

Hours include the build and the reading, not the habits. Checked against the map on
17 November 2026. build_map.py validates this file: every topic placed once, every
prerequisite of equal or higher priority placed earlier or in the same step.
"""

PRIORITY = {
    "e": ("Essential", "The fast track. Skip none of these."),
    "n": ("Nice to have", "Depth that pays back in real client work."),
    "o": ("Optional", "Specialist and frontier. Learn on demand."),
}
DEPTH = {
    "build": ("Build", "Write it yourself and measure it."),
    "grasp": ("Grasp", "Explain it with numbers; use it in a decision."),
    "skim": ("Skim", "One sitting: what it is, when you would need it."),
}

YT = "https://www.youtube.com/watch?v="


def R(topic, pri, depth, h, src, url, stop):
    return dict(topic=topic, pri=pri, depth=depth, h=h, src=src, url=url, stop=stop)


STEPS = [
    dict(
        id="maths", title="The minimum maths",
        after="Read a formula in a paper without stopping, and compute a softmax and a cross-entropy by hand.",
        done="You compute a 3-token softmax and its cross-entropy loss on paper, and say why a fresh model's loss starts near ln(vocab size).",
        weeks=[1],
        rows=[
            R("linalg", "e", "grasp", 6, "3Blue1Brown · Essence of Linear Algebra, Essence of Calculus",
              "https://www.3blue1brown.com/topics/linear-algebra",
              "Matrix × vector, dot product, the chain rule. Stop there; SVD can wait until LoRA."),
            R("mlmath", "e", "grasp", 5, "Prince · Understanding Deep Learning, loss-functions chapter",
              "https://udlbook.github.io/udlbook/",
              "Probability, softmax, cross-entropy as 'bits of surprise'. Skip the proofs."),
            R("generalise", "e", "grasp", 3, "Prince · Understanding Deep Learning, measuring performance",
              "https://udlbook.github.io/udlbook/",
              "Train / validation / test and leakage. The same rules govern every eval set you will build."),
            R("mlmodels", "n", "grasp", 6, "James et al. · An Introduction to Statistical Learning, classification and trees",
              "https://www.statlearning.com/",
              "Logistic regression and gradient boosting: the cheap baselines that still beat an LLM on tabular data."),
        ]),
    dict(
        id="learn", title="How a network learns",
        after="Explain backpropagation from your own code, and debug a loss that will not go down.",
        done="Your hand-written autograd's gradients match finite differences on three functions.",
        weeks=[1],
        rows=[
            R("autograd", "e", "build", 8, "Karpathy · micrograd (Zero to Hero, lecture 1)",
              YT + "VMj-3S1tku0", "Type every line. This is the one build nothing else replaces."),
            R("optim", "e", "grasp", 3, "Karpathy · A Recipe for Training Neural Networks",
              "https://karpathy.github.io/2019/04/25/recipe/",
              "Learning rate, overfit one batch first, watch train vs validation."),
            R("ngram", "n", "build", 4, "Karpathy · makemore part 1 (bigram)",
              YT + "PaCmpygFfXo", "Counting → probabilities → perplexity. The first language model you can hold in your head."),
            R("dlarchs", "o", "skim", 4, "Zhang et al. · Dive into Deep Learning, CNN and RNN chapters",
              "https://d2l.ai/", "Residual connections are the only idea from here the Transformer keeps."),
        ]),
    dict(
        id="inside", title="Inside the Transformer",
        after="Say what one Transformer block computes, shape by shape, and predict what a model card's numbers mean for cost.",
        done="Your tiny GPT trains: loss starts near ln(vocab) and falls; you predict every tensor shape before you print it.",
        weeks=[2, 3, 4, 5],
        rows=[
            R("tokenize", "e", "build", 6, "Karpathy · Let's build the GPT Tokenizer",
              YT + "zduSFxRajkE", "Train a BPE on your own text, then make a token-tax table: tokens per word for each language you ship in."),
            R("embed", "e", "build", 5, "Alammar · The Illustrated Word2vec, then sentence-transformers",
              "https://jalammar.github.io/illustrated-word2vec/",
              "Embed 100 of your own sentences and find the nearest neighbours. Cosine similarity, by hand once."),
            R("seqmodel", "n", "build", 5, "Karpathy · makemore part 2 (MLP)",
              YT + "TCH_1BHY58I", "Embeddings + a hidden layer + context window. Shows the problem attention solves."),
            R("attention", "e", "build", 14, "Karpathy · Let's build GPT: from scratch, in code, spelled out",
              YT + "kCc8FmEb1nY", "Type all of it. Attention → multi-head → a block → a model that trains."),
            R("decode", "e", "build", 3, "Huyen · Generation configurations: temperature, top-k, top-p",
              "https://huyenchip.com/2024/01/16/sampling.html",
              "Add temperature and top-p to your GPT's sampler. Then 'temperature makes it creative' stops being a belief."),
            R("pretrainft", "e", "grasp", 4, "Karpathy · Deep Dive into LLMs like ChatGPT",
              "https://www.youtube.com/watch?v=7xTGNNLPyMI",
              "All 3.5 hours: pretraining → SFT → RLHF → hallucination → tools. The whole lifecycle once."),
            R("blockparts", "e", "grasp", 3, "Stanford CME295 · Lecture 2, LLMs",
              "https://cme295.stanford.edu/syllabus/",
              "GQA, RoPE, RMSNorm, SwiGLU: the words on every 2026 model card. GQA matters for the KV-cache maths later."),
            R("position", "n", "grasp", 2, "Stanford CME295 · Lecture 2 (RoPE, context length) + Chroma · Context rot",
              "https://research.trychroma.com/context-rot",
              "Why a 1M-token window is not 1M tokens of attention. Changes how you design context."),
            R("icl", "n", "grasp", 2, "Anthropic · In-context learning and induction heads",
              "https://transformer-circuits.pub/",
              "Why few-shot examples work, and why 'emergent' abilities are partly a measurement artefact."),
        ]),
    dict(
        id="call", title="The model call",
        after="Turn a model into a reliable function: typed output, tools, retries, caching, and the cheapest model that does the job.",
        done="30 real tasks run through your wrapper on 4 models, each scored as $ per successful task, every call logged with its cost.",
        weeks=[6],
        rows=[
            R("r-prompt", "e", "build", 6, "Anthropic · Prompt engineering docs",
              "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview",
              "Prompts as versioned files, examples, clear roles. The vendor guide for the model you use."),
            R("apilayer", "e", "build", 8, "Anthropic docs · Structured outputs and tool use",
              "https://platform.claude.com/docs/en/build-with-claude/structured-outputs",
              "JSON schema, function calling, every stop_reason handled, timeouts and retries only on retryable errors."),
            R("gateway", "e", "build", 8, "Anthropic docs · Prompt caching, batch + Huyen · Building a GenAI Platform",
              "https://huyenchip.com/2024/07/25/genai-platform.html",
              "Cache-friendly prompt layout, batch for offline work, a router with a fallback. Measure the saving."),
        ]),
    dict(
        id="measure", title="Measure before you build more",
        after="Tell a real improvement from a feeling: look at failures, label them, and run an eval in one command.",
        done="An eval of 40+ items you labelled yourself runs in one command; your LLM judge's agreement with your labels is measured, not assumed.",
        weeks=[11, 13, 14],
        rows=[
            R("judge", "e", "build", 10, "Husain & Shankar · AI Evals FAQ (+ the LLM-as-judge post)",
              "https://hamel.dev/blog/posts/evals-faq/",
              "Error analysis first, binary pass/fail checks, then a judge calibrated on your own labels."),
            R("bench", "e", "grasp", 3, "Huyen · AI Engineering, Ch. 3 evaluation methodology",
              "https://github.com/chiphuyen/aie-book",
              "What a leaderboard number can and cannot tell you; contamination; why your own 40 items beat MMLU."),
            R("obs", "e", "build", 5, "OpenTelemetry GenAI conventions + Langfuse (self-hosted)",
              "https://opentelemetry.io/docs/specs/semconv/gen-ai/",
              "Trace every model and tool call with tokens, cost and latency. You debug from traces, not from memory."),
        ]),
    dict(
        id="rag", title="Ground it in your data (RAG)",
        after="Answer questions over a real document set with citations, and prove which step of the pipeline mattered.",
        done="Retrieval recall and answer faithfulness measured separately on 40 questions; three ablations run; a refusal path when nothing relevant is found.",
        weeks=[7, 8],
        rows=[
            R("retrieval", "e", "build", 10, "Anthropic · Introducing Contextual Retrieval",
              "https://www.anthropic.com/news/contextual-retrieval",
              "BM25 + embeddings + a reranker. Measure recall@k before you touch the prompt."),
            R("rag", "e", "build", 14, "Huyen · AI Engineering, RAG and agents chapter",
              "https://github.com/chiphuyen/aie-book",
              "Chunk, retrieve, rerank, cite, refuse. Then run the ablations that show which step earned its place."),
            R("multimodal", "n", "grasp", 3, "Hugging Face · Vision Language Models explained",
              "https://huggingface.co/blog/vlms",
              "How an image becomes tokens. Enough to choose a model for scanned documents."),
            R("docai", "n", "build", 6, "Anthropic docs · PDF support and vision",
              "https://platform.claude.com/docs/en/build-with-claude/pdf-support",
              "Tables, scans and forms: parse one ugly client PDF set and measure extraction accuracy."),
            R("graphrag", "o", "skim", 2, "Huyen · AI Engineering, RAG chapter (structured knowledge)",
              "https://github.com/chiphuyen/aie-book",
              "Only for 'summarise the whole corpus' questions. Most clients never need it."),
        ]),
    dict(
        id="agents", title="Agents that act, safely",
        after="Build an agent loop with tools and an MCP server, decide what it sees on each turn, and threat-model it.",
        done="Your hand-written loop with 3 tools refuses an unsafe action; an MCP server over real data works in a client you use daily; a 30-task eval reports pass^k.",
        weeks=[9, 10, 11, 15],
        rows=[
            R("agents", "e", "build", 12, "Anthropic · Building effective agents (+ Writing tools for agents)",
              "https://www.anthropic.com/engineering/building-effective-agents",
              "Write the loop with no framework, then read mini-swe-agent. Know when a plain workflow is better."),
            R("r-context", "e", "grasp", 4, "Anthropic · Effective context engineering for AI agents, then Manus · lessons",
              "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents",
              "Select, compress, isolate, persist. Most agent failures are context failures."),
            R("protocols", "e", "build", 6, "MCP specification 2026-07-28",
              "https://modelcontextprotocol.io/specification/2026-07-28",
              "One server and one client in a day. Start from the stateless core; skip Roots, Sampling and Logging."),
            R("inject", "e", "build", 4, "Willison · prompt-injection series (the lethal trifecta) + OWASP Top 10 2026",
              "https://simonwillison.net/series/prompt-injection/",
              "Private data + untrusted content + a way out = breach. Write a one-page threat model for your agent."),
            R("r-harness", "e", "grasp", 4, "12-Factor Agents",
              "https://github.com/humanlayer/12-factor-agents",
              "Instructions, tool contracts, checks, gates, budgets. The production checklist around the model."),
            R("agenteval", "e", "build", 6, "Stanford CME295 · Lecture 7, agent evaluation",
              "https://cme295.stanford.edu/syllabus/",
              "Verifiable tasks, trajectory logs, pass@1 vs pass^k. Change the harness and the model separately."),
            R("memory", "n", "build", 5, "Anthropic docs · Memory tool",
              "https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool",
              "What persists across sessions, and how it goes stale. Build it only when users come back."),
            R("coding", "n", "build", 5, "mini-swe-agent (about 100 lines)",
              "https://github.com/SWE-agent/mini-swe-agent",
              "Explain every line. Then you can tune the coding agents you already use."),
        ]),
    dict(
        id="run", title="Run it: inference and money",
        after="Size the GPU memory a model needs, price API against self-hosting, and defend the choice to a client.",
        done="Your VRAM estimate for one open model is within 15% of measured, and your API vs self-host cost per 1k requests is within ±20%.",
        weeks=[5, 12],
        rows=[
            R("kvmem", "e", "build", 5, "Kipply · Transformer inference arithmetic (+ Osman · GPU Memory Math)",
              "https://kipp.ly/transformer-inference-arithmetic/",
              "Weights + KV cache + activations, per token and per user. Predict, then measure on your own card."),
            R("cost", "e", "build", 4, "Anthropic docs · prompt caching, batch, token counting + Artificial Analysis",
              "https://platform.claude.com/docs/en/build-with-claude/prompt-caching",
              "Cost per successful task, the deprecation calendar, and the build-vs-buy sheet for one real feature."),
            R("quant", "n", "build", 4, "Grootendorst · A Visual Guide to Quantization, then llama.cpp",
              "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization",
              "Quantise one model to GGUF and measure the quality drop on your own eval, not on a leaderboard."),
            R("serve", "n", "build", 6, "vLLM documentation",
              "https://docs.vllm.ai",
              "Serve one model, load-test it, read throughput vs latency. Paged KV cache and continuous batching in practice."),
            R("gpuperf", "n", "grasp", 4, "Horace He · Making Deep Learning Go Brrrr",
              "https://horace.io/brrr_intro.html",
              "Compute-, memory- or overhead-bound. Why decoding is memory-bound and batching is free throughput."),
        ]),
    dict(
        id="adapt", title="Adapt the model",
        after="Choose between prompting, RAG, fine-tuning and distillation with evidence, and run one LoRA yourself.",
        done="One QLoRA run on your own data, scored on your frozen eval against the base model and against a better prompt — with an honest verdict.",
        weeks=[16, 17, 18],
        rows=[
            R("sft", "e", "grasp", 3, "Stanford CME295 · Lecture 3, LLM training",
              "https://cme295.stanford.edu/syllabus/",
              "How a base model becomes an assistant, and when your data is worth training on."),
            R("peft", "e", "build", 8, "Unsloth docs · one QLoRA fine-tune on your own GPU",
              "https://docs.unsloth.ai/",
              "One run, one dataset you built, one eval you trust. That is enough to judge every fine-tuning pitch."),
            R("pref", "e", "grasp", 2, "Stanford CME295 · Lecture 3 (RLHF and DPO part)",
              "https://cme295.stanford.edu/syllabus/",
              "How preferences become a training signal, and why models flatter users."),
            R("rlreason", "e", "grasp", 2, "Grootendorst · A Visual Guide to Reasoning LLMs",
              "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-reasoning-llms",
              "Why thinking tokens help on some tasks and only cost money on others. Set the reasoning budget with data."),
            R("guard", "n", "grasp", 3, "OWASP Top 10 for LLM Applications 2026",
              "https://genai.owasp.org/llm-top-10/",
              "What classifiers and safety training stop, and what they do not. Guardrails are a layer, not the defence."),
            R("distil", "n", "build", 10, "Thinking Machines · Tinker distillation & Stanford CME295 L3",
              "https://tinker-docs.thinkingmachines.ai/",
              "Make a small model do a big model's job on one task, measured. Adapt the harness first, then distil."),
            R("r-loop", "n", "build", 6, "Osmani · Loop engineering, then Huntley · Ralph",
              "https://addyosmani.com/blog/loop-engineering/",
              "Heartbeat, checker, stop condition. The system that prompts the agent when nobody is typing."),
            R("codeeval", "n", "build", 5, "SWE-bench",
              "https://www.swebench.com",
              "Run a coding agent against tasks with tests. Measure your own repo's tasks, not the leaderboard."),
        ]),
    dict(
        id="ship", title="Capstone: ship it to real users",
        after="Everything above, in one product someone else uses. This is what makes you competent rather than well-read.",
        done="Real users, an eval gate in CI that blocks a regression you injected on purpose, traces, a cost per user, and a one-page write-up of what failed.",
        weeks=[11],
        capstone=dict(pri="e", h=35, text="One small product on a real user or client problem: a RAG or agent feature behind your gateway, with your eval set in CI, traces, a threat model and a cost sheet.",
                      url="https://huyenchip.com/2024/07/25/genai-platform.html", src="Huyen · Building a GenAI Platform"),
        rows=[]),
    dict(
        id="train", title="Train one yourself",
        after="Train, measure and explain a small model end to end, and read any frontier training paper with a calculator.",
        done="A GPT-2-grade model from nanochat with a CORE score within noise of GPT-2, and you can explain val_bpb vs CORE.",
        weeks=[19, 20, 21, 22, 23, 24],
        rows=[
            R("baserun", "n", "build", 22, "Karpathy · nanochat (the ~$48 GPT-2 speedrun)",
              "https://github.com/karpathy/nanochat",
              "Tokens → base model → SFT → eval on one GPU node. Set a spend cap and auto-shutdown first."),
            R("scaling", "n", "grasp", 4, "EleutherAI · Transformer Math 101",
              "https://blog.eleuther.ai/transformer-math/",
              "Compute = 6 × parameters × tokens. Size any training run on the back of an envelope."),
            R("pdata", "n", "grasp", 3, "Hugging Face · FineWeb",
              "https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1",
              "What the model learns from, how it was filtered, and why data beats architecture."),
            R("moe", "n", "grasp", 3, "Grootendorst · A Visual Guide to Mixture of Experts",
              "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts",
              "Total vs active parameters. Why a 1T model can be cheap to run and expensive to host."),
            R("rlbasics", "o", "grasp", 4, "Stanford CME295 · Lecture 4, RL with LLMs",
              "https://cme295.stanford.edu/syllabus/",
              "Policy gradients → PPO → GRPO. Lecture only; the lab is Raschka's reasoning book if you ever need it."),
            R("dist", "o", "grasp", 6, "Hugging Face · The Ultra-Scale Playbook",
              "https://huggingface.co/spaces/nanotron/ultrascale-playbook",
              "Data, tensor, pipeline and expert parallelism. Read to cost a cluster, not to run one."),
            R("kernels", "o", "build", 15, "Stanford CS336 · Lecture 6 and assignment 2 (Triton)",
              "https://cs336.stanford.edu/",
              "One fused attention kernel in Triton. Only if you will optimise inference for a living."),
            R("hybrid", "o", "skim", 2, "Grootendorst · A Visual Guide to Mamba and State Space Models",
              "https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mamba-and-state",
              "Recurrence vs attention, and what hybrids trade away."),
            R("agenticrl", "o", "skim", 3, "Berkeley · Agentic AI MOOC (training agents)",
              "https://agenticai-learning.org/f25",
              "How the model inside the loop is trained. Read to understand why agents improved, not to do it."),
        ]),
    dict(
        id="frontier", title="Specialist and frontier",
        after="Hold an informed opinion on where the field goes next, and know which of these to learn when a client brings one.",
        done="Not a checklist. Learn one of these when a project lands on it; otherwise one paper a week keeps you current.",
        weeks=[],
        rows=[
            R("multiagent", "o", "grasp", 3, "Anthropic · Multi-agent research system, then Cognition · Don't build multi-agents",
              "https://www.anthropic.com/engineering/multi-agent-research-system",
              "Read both sides. Split work across agents only when the parts are truly independent."),
            R("r-graph", "o", "skim", 2, "LangChain · 3 years of graph engineering",
              "https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph",
              "When a graph beats a loop, and when it is a trap."),
            R("deepresearch", "o", "skim", 2, "Anthropic · Multi-agent research system",
              "https://www.anthropic.com/engineering/multi-agent-research-system",
              "Agents that search and synthesise for hours, and how they are evaluated."),
            R("computeruse", "o", "skim", 3, "Berkeley · Agentic AI MOOC (computer use)",
              "https://agenticai-learning.org/f25",
              "Agents that drive a browser or a GUI. Slow and fragile; use an API when one exists."),
            R("interp", "o", "grasp", 8, "ARENA · Chapter 1 (TransformerLens, induction circuits)",
              "https://github.com/callummcdougall/ARENA_3.0",
              "What the model computes inside. Research-grade; not needed to ship."),
            R("genmodels", "o", "grasp", 8, "MIT 6.S184 · Flow Matching and Diffusion Models",
              "https://diffusion.csail.mit.edu/",
              "Diffusion and flow matching for images, audio and video."),
            R("difflm", "o", "skim", 2, "Stanford CME295 · Lecture 8, Diffusion LLMs",
              "https://cme295.stanford.edu/syllabus/",
              "Text generation as denoising. Watch it as the 'one frontier direction' slot."),
            R("worldmodels", "o", "skim", 2, "Berkeley · Agentic AI MOOC (embodied agents)",
              "https://agenticai-learning.org/f25",
              "Models that predict and act in the physical world."),
            R("autoresearch", "o", "skim", 2, "Karpathy · autoresearch",
              "https://github.com/karpathy/autoresearch",
              "Agent loops that change training code and keep what improves the loss. A loop-engineering case study."),
        ]),
]

FAST_GIVES = [
    "Build an LLM feature end to end: typed calls, tools, retries, caching, routing and cost per task.",
    "Ground answers in a client's documents with citations, and prove which pipeline step mattered.",
    "Build an agent with tools and an MCP server, decide what it sees, and threat-model it.",
    "Run evals you trust: error analysis, your own labels, a calibrated judge, a gate in CI.",
    "Explain a Transformer shape by shape, size a model's GPU memory, and price API against self-hosting.",
    "Decide between prompting, RAG and fine-tuning with numbers — having run one LoRA yourself.",
]
FAST_SKIPS = [
    "Training a model from scratch (Train one yourself, Nice to have).",
    "Self-hosted serving at scale and quantisation in production (Nice to have).",
    "Distillation, loop engineering and coding-agent evals (Nice to have).",
    "RL labs, GPU kernels, interpretability, multi-agent systems and the frontier (Optional).",
]


def build(topic_ids, topic_pre, weekdirs):
    """Validate the route against the map and return it as JSON-ready data."""
    placed, errors, warn = {}, [], []
    for i, s in enumerate(STEPS):
        for r in s["rows"]:
            t = r["topic"]
            if t not in topic_ids:
                errors.append(f"unknown topic {t!r} in step {s['id']}")
            if t in placed:
                errors.append(f"topic {t!r} placed twice")
            if r["pri"] not in PRIORITY or r["depth"] not in DEPTH:
                errors.append(f"bad priority or depth on {t!r}")
            placed[t] = (i, r["pri"])
    missing = sorted(set(topic_ids) - set(placed))
    if missing:
        errors.append("topics missing from the route: " + ", ".join(missing))
    rank = {"e": 0, "n": 1, "o": 2}
    for t, (i, p) in placed.items():
        for q in topic_pre.get(t, []):
            if q not in placed:
                continue
            j, qp = placed[q]
            if j > i and rank[qp] <= rank[p]:
                errors.append(f"{t!r} (step {i + 1}) needs {q!r}, which comes later (step {j + 1})")
            elif j > i:
                warn.append(f"{t} ({PRIORITY[p][0]}, step {i + 1}) is learnt before its deeper prerequisite {q} "
                            f"({PRIORITY[qp][0]}, step {j + 1})")
            elif rank[qp] > rank[p]:
                warn.append(f"{t} ({PRIORITY[p][0]}) builds on {q} ({PRIORITY[qp][0]})")
    if weekdirs:
        for s in STEPS:
            for w in s["weeks"]:
                if w not in weekdirs:
                    errors.append(f"step {s['id']} links to week {w}, which has no folder")
    if errors:
        raise SystemExit("route_data.py:\n  " + "\n  ".join(errors))
    hours = {p: sum(r["h"] for s in STEPS for r in s["rows"] if r["pri"] == p)
             + sum(s["capstone"]["h"] for s in STEPS if s.get("capstone") and s["capstone"]["pri"] == p) for p in PRIORITY}
    return dict(priority=PRIORITY, depth=DEPTH, steps=STEPS, gives=FAST_GIVES, skips=FAST_SKIPS,
                hours=hours, warnings=warn)


def markdown(route, topic_name, weekdirs):
    """ROUTE.md: the same route for Obsidian and for reading on GitHub."""
    P, Dp, h = route["priority"], route["depth"], route["hours"]
    fast, prac, full = h["e"], h["e"] + h["n"], h["e"] + h["n"] + h["o"]
    o = []
    w = o.append
    w("# The Route: from the field map to a working AI engineer")
    w("")
    w("> Generated by `src/build_map.py` from `src/route_data.py`. Edit the data, not this file. "
      "The interactive version is the **Route** tab of [`index.html`](index.html#route).")
    w("")
    w("Every one of the map's topics, in the order worth learning them, each labelled by how much it matters "
      "for someone who builds AI products. Take the essentials for the shortest path to competence; "
      "add the rest when you have the time or a project needs it.")
    w("")
    w("| Route | Covers | Hours | At 15 h/week | At 25 h/week |")
    w("| --- | --- | --- | --- | --- |")
    for nm, cov, hh in (("**Fast track**", "Essentials only", fast), ("**Practitioner**", "Essentials + nice to have", prac),
                        ("**Complete**", "Everything on the map", full)):
        w(f"| {nm} | {cov} | ~{hh} h | ~{round(hh / 15)} weeks | ~{round(hh / 25)} weeks |")
    w("")
    w("**Priority.** " + " · ".join(f"**{v[0]}**: {v[1]}" for v in P.values()))
    w("")
    w("**Depth.** " + " · ".join(f"**{v[0]}**: {v[1]}" for v in Dp.values()))
    w("")
    w("## What the fast track makes you able to do")
    w("")
    for g in route["gives"]:
        w(f"- {g}")
    w("")
    w("**What it deliberately leaves for later:**")
    w("")
    for g in route["skips"]:
        w(f"- {g}")
    w("")
    for n, s in enumerate(route["steps"], 1):
        rows = s["rows"]
        he = sum(r["h"] for r in rows if r["pri"] == "e") + (s["capstone"]["h"] if s.get("capstone") else 0)
        ha = sum(r["h"] for r in rows) + (s["capstone"]["h"] if s.get("capstone") else 0)
        w(f"## {n}. {s['title']}")
        w("")
        w(f"*Essentials ~{he} h · all ~{ha} h.* After this step you can: {s['after']}")
        w("")
        if s.get("capstone"):
            c = s["capstone"]
            w(f"**{P[c['pri']][0]} · ~{c['h']} h.** {c['text']} See [{c['src']}]({c['url'].replace('../', '')}).")
            w("")
        if rows:
            w("| | Topic | Depth | h | Source | Where to stop |")
            w("| --- | --- | --- | --- | --- | --- |")
            for r in rows:
                url = r["url"].replace("../", "") if r["url"].startswith("../") else r["url"]
                w(f"| {P[r['pri']][0]} | {topic_name[r['topic']]} | {Dp[r['depth']][0]} | {r['h']} | "
                  f"[{r['src'].replace('|', '/')}]({url}) | {r['stop']} |")
            w("")
        w(f"**Done when:** {s['done']}")
        if weekdirs and s["weeks"]:
            w("")
            w("**Curriculum weeks:** " + " · ".join(f"[{x}](curriculum/{weekdirs[x]}/README.md)" for x in s["weeks"] if x in weekdirs))
        w("")
    return "\n".join(o) + "\n"
