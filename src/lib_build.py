"""The Build lens — fourth pillar beside Foundations & Theory · Systems & Models · Agentic Production & Craft.

"What I cannot create, I do not understand." (Richard Feynman's last blackboard, 1988)

Build means learning a mechanism by implementing it yourself. It comes in three sizes:
  - exercises: one mechanism, 30–120 minutes (write backprop, attention, BM25, a KV cache …)
  - projects:  a working system with milestones, a few evenings to a few weekends
  - routes:    ordered paths of resources and projects, weeks to months

Agentic Production & Craft keeps the meaning "ship and operate with the model"; Build is "rebuild the model
(or the system) to understand it". A resource sits in Build when its primary mode is that YOU
write the mechanism: from-scratch books and repos, graded implementation assignments, puzzles
with tests, reimplement-the-paper series, type-along build videos, project-based courses.

This module:
  1. defines the Build pillar for each Philosophy & Lenses section,
  2. lists which items move into Build per section (`BUILD_LENS`) and the mover that applies it,
  3. holds the exercises, projects and routes shown in the Build view (`EXERCISES`, `PROJECTS`, `ROUTES`).

Validated by src/build_map.py against all topic, paper, pioneer and source IDs.
"""

from copy import deepcopy

import lib_build_data

BUILD_COLOR = "#9b51e0"
PILLAR_ORDER = ("foundations", "systems", "build", "production")

# Section-specific wording of the Build pillar (inserted between Systems & Models and Agentic Production & Craft).
BUILD_PILLAR_TEXT = {
    "books": ("From scratch & repos",
              "From-scratch books, runnable repos and GPU/tensor puzzles where you write every line of the model, kernel or agent yourself."),
    "courses": ("Assignments & build-alongs",
                "Courses whose core is graded implementation work or type-along builds: autograd engines, GPTs, kernels and agents written by you."),
    "guides": ("Build-along videos & repos",
               "Videos, open repos and tutorials that build the mechanism live, at a pace you can type along to."),
    "papers": ("Papers to reimplement",
               "The landmark papers most worth re-deriving in code: small enough to rebuild in a weekend, big enough to teach the whole idea."),
    "topics": ("Learn it by building it",
               "Topics best mastered by implementing them: backprop, tokenizers, attention, kernels, serving loops and agent loops."),
    "pioneers": ("Builders who teach by building",
                 "People whose from-scratch code, minimal repos and open systems became the way the field learns."),
}


# With Build added, each section's intro and Production pillar are reworded so the four lenses do not overlap:
# from-scratch building moves to Build; Agentic Production & Craft keeps shipping, operating and using.
INTRO_TEXT = {
    "books": dict(
        subtitle="Start with why machines learn, then climb the seven layers of AI engineering through four complementary lenses: Foundations & Theory, Systems & Models, Build, and Agentic Production & Craft.",
        quote="Mastery comes from seeing every layer four ways: why it holds in theory (Foundations & Theory), how models and GPUs compute it (Systems & Models), what you can rebuild from scratch (Build), and how it ships reliably (Agentic Production & Craft)."),
    "courses": dict(
        title="Courses through Four Lenses",
        subtitle="Navigate university lectures, lab academies, and practitioner cohorts along the same seven-stage spine — choosing conceptual lectures (Foundations & Theory), mathematical graduate depth (Systems & Models), graded implementation work (Build), or production engineering tracks (Agentic Production & Craft).",
        quote="Pair one intuitive lecture series with one rigorous syllabus, one course where you build it yourself, and one production track — each lens reinforces the other three."),
    "guides": dict(
        title="Guides, Visuals & Feeds through Four Lenses",
        subtitle="Separate visual intuition, deep technical analysis, build-along code you type yourself, and production cookbooks across all seven layers of the AI stack.",
        quote="Watch an animation to feel the geometry, read a survey to nail the math, rebuild it from a blank file, then open a cookbook to ship it."),
    "papers": dict(
        title="Research Papers through Four Lenses",
        subtitle="Read the 78-year literature with intent: conceptual breakthroughs (Foundations & Theory), theorems and scaling laws (Systems & Models), papers small enough to reimplement yourself (Build), and landmark systems that run at scale (Agentic Production & Craft).",
        quote="A field's canon has four kinds of papers: those that change how you think, those that prove why it works, those you should rebuild once, and those that make it run at scale."),
    "topics": dict(
        title="The AI Atlas Map through Four Lenses",
        subtitle="View every topic not just by domain but by mode of understanding: mental models (Foundations & Theory), mathematical and model foundations (Systems & Models), mechanisms best learned by implementing them (Build), and production systems (Agentic Production & Craft).",
        quote="Every domain on the map becomes clearer when you separate what builds intuition, what demands rigor, what you must build to understand, and what ships in production."),
    "pioneers": dict(
        title="Pioneers through Four Lenses",
        subtitle="Every breakthrough needed four kinds of people: visionaries and explainers (Foundations & Theory), theoretical architects (Systems & Models), builders who teach by building (Build), and systems and product engineers (Agentic Production & Craft).",
        quote="Behind every paradigm shift: someone who imagined it, someone who proved it, someone who rebuilt it so others could learn, and someone who made it real."),
}
APPLICATIONS_TEXT = {
    "books": ("RAG, harnesses, evals & shipping", "Context and harness playbooks, evals, security, and the production AI systems you deploy and operate."),
    "courses": ("Labs, platforms & production", "Lab academies, framework and platform tracks, and production agent cohorts for shipping real systems."),
    "guides": ("Cookbooks, SDKs & harnesses", "Framework docs, cookbooks, voice/RAG/agent shelves, sandboxes and production engineering playbooks."),
}


def build_pillar(section):
    short, desc = BUILD_PILLAR_TEXT[section]
    return {"id": "build", "name": "Build", "short": short, "desc": desc, "color": BUILD_COLOR}


# -----------------------------------------------------------------------------
# Items that move into the Build lens, per section.
# Each entry: {"id", "note", "stage" (optional: defaults to where the id already sits)}.
# The mover removes the id from every other lens in every stage, so each item keeps exactly one lens.
# -----------------------------------------------------------------------------
BUILD_LENS = {
    "topics": [
        {"id": "judge", "note": "Build your own annotation view and a binary LLM judge, then measure its agreement with your labels before trusting it."},
        {"id": "autograd", "note": "Write a scalar autograd engine and backprop through an MLP by hand; nothing else makes the chain rule stick."},
        {"id": "deeprl", "note": "Implement DQN and PPO in one file each (CleanRL style) and watch the learning curves you broke and fixed."},
        {"id": "ngram", "note": "Build a counting bigram model, then a neural one; perplexity stops being abstract once you compute it yourself."},
        {"id": "attention", "note": "Code scaled dot-product attention with a causal mask, then a full decoder block, and check it against PyTorch."},
        {"id": "tokenize", "note": "Train byte-level BPE merges from raw text and round-trip encode/decode; most LLM quirks trace back here."},
        {"id": "blockparts", "note": "Swap LayerNorm→RMSNorm, GELU→SwiGLU, MHA→GQA and add RoPE to your own GPT, one diff at a time."},
        {"id": "baserun", "note": "Pretrain a small GPT end to end on one GPU: data loader, loop, eval, checkpoints and a speedrun target."},
        {"id": "moe", "note": "Write a top-k router with a load-balancing loss and see expert collapse happen before you fix it."},
        {"id": "peft", "note": "Wrap nn.Linear with a LoRA adapter (A·B, scaling, merge) and fine-tune a small model with it."},
        {"id": "kernels", "note": "Write a tiled matmul and a fused softmax in Triton or CUDA, then an online-softmax attention kernel."},
        {"id": "serve", "note": "Build a toy inference server: KV cache, continuous batching and a paged block table, then measure tokens/s."},
        {"id": "retrieval", "note": "Implement BM25 and cosine top-k over embeddings, fuse them with RRF, and measure recall@k yourself."},
        {"id": "agents", "note": "Write the tool-call loop against a raw model API in under 100 lines before touching any framework."},
        {"id": "coding", "note": "Build a minimal coding agent (read, edit, run tests) and learn what a harness actually does."},
    ],
    "pioneers": [
        {"id": "rosenblatt", "note": "Built the Mark I Perceptron in hardware in 1958 — the first person to learn a neural network by building one."},
        {"id": "karpathy", "note": "micrograd, makemore, nanoGPT, llm.c and nanochat: the canonical from-scratch path, coded live on video."},
        {"id": "raschka", "stage": "llm-reason", "note": "Build a Large Language Model and Build a Reasoning Model (From Scratch): chapter-by-chapter runnable builds."},
        {"id": "tianqi-chen", "stage": "systems", "note": "XGBoost, TVM, MLC and the CMU Deep Learning Systems course where you build your own framework (needle)."},
        {"id": "willison", "note": "Learns in public by building hundreds of small tools and demos, prompt-injection exploits included."},
    ],
    "papers": [
        {"id": "monosemanticity-2023", "note": "Train a sparse autoencoder on a small model's activations and inspect the features you find."},
        {"id": "backprop-1986", "stage": "math", "note": "Derive reverse-mode differentiation on a computation graph, then code it and check it numerically."},
        {"id": "dqn-2013", "note": "Replay buffer, target network and ε-greedy in one file; solve CartPole before you try Atari."},
        {"id": "ppo-2017", "note": "The clipped objective is ten lines; the 37 implementation details around it are the real lesson."},
        {"id": "lecun-1998", "stage": "dl-gen", "note": "Rebuild LeNet-5 on MNIST: the first convnet is still the best first convnet to write."},
        {"id": "resnet-2015", "note": "Add residual connections to a 20-layer plain net and watch the degradation problem disappear."},
        {"id": "ddpm-2020", "note": "Forward noising, an ε-predicting U-Net and the sampling loop fit in one notebook on MNIST or CIFAR."},
        {"id": "vit-2020", "note": "Patchify, add a class token and positional embeddings, reuse your Transformer block: vision in an afternoon."},
        {"id": "attention-2017", "note": "The single most rebuilt paper in the field: write the encoder–decoder and train it on a toy translation task."},
        {"id": "gpt2-2019", "stage": "llm-reason", "note": "Reproduce GPT-2 (124M) from an empty file, load the OpenAI weights into it, then train your own."},
        {"id": "bpe-2016", "note": "The merge loop is a page of Python; write it, then compare your vocabulary with tiktoken's."},
        {"id": "lora-2021", "note": "Two small matrices and a scale: implement LoRA yourself and verify the merged weights give identical outputs."},
        {"id": "dpo-2023", "note": "The DPO loss is a few lines over policy and reference log-probs; implement it before reaching for TRL."},
        {"id": "grpo-2024", "note": "Group-relative advantages without a value model: write GRPO on a math task with a verifiable reward."},
        {"id": "flashattention-2022", "note": "Tile Q, K, V through SRAM with an online softmax; a minimal Triton version teaches IO-awareness for good."},
        {"id": "pagedattention-2023", "note": "Rebuild the block table and allocator in miniature to see why fragmentation, not FLOPs, limited serving."},
        {"id": "react-2022", "note": "Write the Thought → Action → Observation loop by hand against a raw API with two tools."},
        {"id": "sweagent-2024", "note": "Design a tiny agent-computer interface (view, edit, run) and see how much the interface matters."},
    ],
    "books": [
        {"id": "arena-mechinterp", "note": "Test-driven notebooks where you write the Transformer, the hooks, the SAE and the probes yourself."},
        {"id": "tensor-puzzles", "note": "Rebuild 21 NumPy/PyTorch functions using only broadcasting and arange: shape fluency, earned."},
        {"id": "d2l", "note": "Every model is written from scratch first and with the framework second, so you see what the library hides."},
        {"id": "labml-ann", "note": "Side-by-side annotated implementations of 60+ papers to read, run and then rewrite without looking."},
        {"id": "ann-diff", "note": "Builds a DDPM line by line — noise schedule, U-Net and sampler — in one annotated notebook."},
        {"id": "raschka-llm", "note": "Tokenizer, attention, GPT, pretraining and fine-tuning, each chapter a runnable build you type yourself."},
        {"id": "raschka-reason", "note": "Adds inference-time scaling, RLVR and distillation to a small model you build and train from scratch."},
        {"id": "build-deepseek", "note": "MLA, DeepSeekMoE and multi-token prediction rebuilt chapter by chapter."},
        {"id": "llama3-scratch", "note": "Loads the real Llama 3 weights and computes one forward pass matrix by matrix, with every shape printed."},
        {"id": "minbpe-repo", "note": "Byte-level BPE in a few hundred lines with exercises to rewrite it, then match GPT-4's tokenizer."},
        {"id": "minimind", "note": "Pretrain, SFT, LoRA, DPO and distill a 26M-parameter model on one consumer GPU in hours."},
        {"id": "grpo-zero", "note": "GRPO written without TRL or verl: rollouts, group advantages and the clipped loss in readable PyTorch."},
        {"id": "gpu-puzzles", "stage": "systems", "note": "14 Numba-CUDA puzzles that make threads, blocks, shared memory and reductions concrete."},
        {"id": "triton-puzzles", "note": "Progressive Triton puzzles ending in a fused FlashAttention-style kernel you write yourself."},
        {"id": "llmc-repo", "note": "GPT-2 training in raw C and CUDA: every kernel, the backward pass and the optimiser written by hand."},
        {"id": "modded-nanogpt", "note": "A public speedrun where each record is a small, explained diff you can reproduce and try to beat."},
        {"id": "nano-vllm", "note": "A ~1,200-line vLLM with paged KV cache, prefix caching and CUDA graphs that you can read in an evening."},
        {"id": "cs336-repos", "note": "Unit-tested assignments: BPE, a Transformer, Triton FlashAttention-2, DDP, data filtering and GRPO."},
        {"id": "build-agent-scratch", "note": "The agent loop, tools, memory and planning written without a framework, chapter by chapter."},
        {"id": "adv-rag-scratch", "note": "Chunking, hybrid retrieval, reranking and evaluation built and measured step by step."},
        {"id": "build-mas-scratch", "stage": "aie-agents", "note": "Multi-agent orchestration, handoffs and graph state implemented from first principles."},
    ],
    "courses": [
        {"id": "yt-karpathy-z2h", "note": "micrograd to GPT-2 in type-along lectures: the canonical build-it-yourself course."},
        {"id": "yt-umar-jamil", "note": "Long-form videos coding the Transformer, LLaMA, LoRA, Stable Diffusion and PaliGemma from an empty file."},
        {"id": "yt-aladdin-pytorch", "stage": "dl-gen", "note": "Short paper-to-PyTorch implementations from scratch: CNNs, GANs, YOLO, Transformers."},
        {"id": "cmu-11785", "note": "Homework 1 builds MyTorch, your own autograd library, before you are allowed to use PyTorch."},
        {"id": "hf-deep-rl", "note": "Hands-on units where you implement Q-learning and REINFORCE yourself before using libraries."},
        {"id": "yt-raschka-llm", "stage": "llm-reason", "note": "The video companion to Build a Large Language Model (From Scratch), coded live chapter by chapter."},
        {"id": "cs336", "note": "Five assignments where you build the whole LM stack from an empty repo, graded by unit tests."},
        {"id": "cmu-dlsys", "stage": "systems", "note": "Build needle, your own deep-learning framework: autograd, NDArray backends on CPU/GPU, and models on top."},
    ],
    "guides": [
        {"id": "arena", "note": "ARENA chapters are build exercises with tests: Transformers, interpretability, RL and evals, written by you."},
        {"id": "z2h", "note": "Start with micrograd: a scalar autograd engine in about 100 lines that makes backprop click."},
        {"id": "spinningup", "note": "Clean reference implementations and exercises to write VPG, PPO, DDPG and SAC yourself."},
        {"id": "annotated", "note": "The Annotated Transformer: the paper interleaved with the code, so you can rebuild it section by section."},
        {"id": "umarjamil", "note": "Papers coded from scratch on video: the derivation, then every line written in front of you."},
        {"id": "nanochat", "note": "A full ChatGPT-style pipeline (tokenizer, pretrain, SFT, RL, serve) in one hackable repo."},
        {"id": "ball-agent", "note": "A working code-editing agent in about 400 lines of Go: the clearest proof that the loop is simple."},
        {"id": "rag-from-scratch", "note": "Short notebooks that build indexing, query translation, routing and reranking without a framework doing the thinking."},
    ],
}


def apply_build_lens(phil, section):
    """Return a copy of a Philosophy dict with the Build pillar inserted and curated items moved into it."""
    out = deepcopy(phil)
    entries = BUILD_LENS.get(section, [])
    move_ids = {e["id"] for e in entries}

    # Where does each id currently sit? (first stage it appears in)
    home_stage = {}
    for st in out["stages"]:
        for pid in list(st["triad"].keys()):
            for it in st["triad"][pid]:
                home_stage.setdefault(it["id"], st["id"])

    # Remove moved ids from every other lens in every stage
    for st in out["stages"]:
        for pid in list(st["triad"].keys()):
            st["triad"][pid] = [it for it in st["triad"][pid] if it["id"] not in move_ids]
        st["triad"].setdefault("build", [])

    by_stage = {st["id"]: st for st in out["stages"]}
    for e in entries:
        sid = e.get("stage") or home_stage.get(e["id"])
        if sid not in by_stage:
            raise ValueError(f"build lens ({section}): '{e['id']}' has no stage and is not already placed")
        by_stage[sid]["triad"]["build"].append({"id": e["id"], "note": e["note"]})

    # Insert the pillar after Systems & Models, and keep the triad dicts in pillar order
    pillars = [p for p in out.get("pillars", []) if p["id"] != "build"]
    idx = next((i + 1 for i, p in enumerate(pillars) if p["id"] == "systems"), len(pillars))
    pillars.insert(idx, build_pillar(section))
    if section in APPLICATIONS_TEXT:
        for p in pillars:
            if p["id"] == "production":
                p["short"], p["desc"] = APPLICATIONS_TEXT[section]
    out["pillars"] = pillars
    out["intro"] = {**out["intro"], **INTRO_TEXT.get(section, {})}
    for st in out["stages"]:
        st["triad"] = {pid: st["triad"].get(pid, []) for pid in PILLAR_ORDER}
    return out


# Short stage labels for the Build view's filter chips (ids match lib_triad.STAGE_META).
STAGE_SHORT = {
    "philosophy": "Science & safety", "math": "Math", "ml-rl": "ML & RL", "dl-gen": "Deep & generative",
    "llm-reason": "LLMs & reasoning", "systems": "Systems & GPUs", "aie-agents": "AI eng & agents",
}

QUOTES = lib_build_data.QUOTES

# -----------------------------------------------------------------------------
# Exercises, projects and routes for the Build view (filled from the research pass).
# -----------------------------------------------------------------------------
# Research-curated Build-lens entries for books, courses and guides (new resources and accepted existing ones)
for _sec, _rows in lib_build_data.LENS.items():
    BUILD_LENS[_sec] = BUILD_LENS[_sec] + _rows

EXERCISES = lib_build_data.EXERCISES
PROJECTS = lib_build_data.PROJECTS
ROUTES = lib_build_data.ROUTES
