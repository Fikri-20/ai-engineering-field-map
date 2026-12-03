"""Unified Three-Lens Triad (Foundations & Theory · Systems & Models · Agentic Production & Craft) across AI Atlas.

Extends the Book Philosophy & Reading Lenses framework to every major section of
AI Atlas:
  - Topics (The Map & Graph): all 128 topics tagged + 7-stage curated Triad
  - Papers: 7-stage canonical paper Triad + deterministic fallback across all 717 papers
  - Pioneers: all 61 pioneers mapped across the 7 stages & 3 contribution lenses
  - Courses: 7-stage course Triad + full lens classification across all 110 courses
  - Guides & Feeds: 7-stage guide Triad + full lens classification across all 149 guides

Validated strictly by src/build_map.py against all topic, paper, pioneer, and
source IDs.
"""

PILLAR_COLORS = {
    "foundations": "#f59e0b",
    "systems": "#2a78d6",
    "production": "#1baf7a",
}

PILLARS = [
    {
        "id": "foundations",
        "name": "Foundations & Theory",
        "short": "Math, science, causality & mental models",
        "desc": "Linear algebra, probability, statistical learning, causality, interpretability, alignment science, and conceptual mental models.",
        "color": PILLAR_COLORS["foundations"],
    },
    {
        "id": "systems",
        "name": "Systems & Models",
        "short": "Architectures, post-training, RLVR & GPU physics",
        "desc": "Transformers, MoE, hybrid SSMs, scaling laws, RLHF/GRPO/RLVR, GPU kernels, distributed training, quantization & vLLM/SGLang serving.",
        "color": PILLAR_COLORS["systems"],
    },
    {
        "id": "production",
        "name": "Agentic Production & Craft",
        "short": "RAG, harnesses, MCP, evals & solo-founder shipping",
        "desc": "Context & harness engineering, agent loops, MCP tool contracts, golden evals, prompt-injection security, FinOps & 0->1 AI product craft.",
        "color": PILLAR_COLORS["production"],
    },
]

# Shared 7-stage conceptual spine (identical progression to Books Philosophy)
STAGE_META = [
    (
        "philosophy", 1, "Start Here", "Philosophy, Alignment & Science of the Field", "x",
        "What does it mean for a machine to learn, reason, and align with human intent — and how do we measure whether it works?",
        "Before scaling parameters or shipping agents, ground yourself in what learning systems actually compute, where causality and evaluation break down, and how safety and transparency govern real-world deployment.",
        "Once you have scientific judgment about learning, causality, evaluation, and alignment, step into the mathematical grammar underneath every model.",
    ),
    (
        "math", 2, "The Math View", "Mathematical Foundations", "ml",
        "How do vector spaces, probability distributions, information theory, and optimization turn raw data into learnable functions?",
        "Linear algebra represents state, probability and entropy define loss functions, and optimization moves parameters downhill. Seeing these tools geometrically, formally, and computationally removes the mystique from every later architecture.",
        "With vectors, distributions, entropy, and gradients fluent, move up to statistical learning and sequential decision-making.",
    ),
    (
        "ml-rl", 3, "Learning & Agency", "Classical ML & Reinforcement Learning", "ml",
        "How do algorithms generalize from finite data — and how do agents learn to act from delayed rewards?",
        "Classical ML established generalization theory, ensembles, probabilistic graphical models, and honest validation that still rule tabular data; reinforcement learning contributes the MDPs and policy gradients behind RLHF and reasoning models.",
        "When hand-crafted features hit their ceiling on images, speech, and text, end-to-end deep representation learning takes over.",
    ),
    (
        "dl-gen", 4, "Representations", "Deep Learning & Generative Models", "dl",
        "How do stacked differentiable layers learn representations from raw perception — and synthesize new data from noise?",
        "Backpropagation, residual highways, convolutions, and self-attention replace manual feature design, while VAEs, GANs, score-based diffusion, and flow matching unify generative modeling across vision, audio, and 3D.",
        "Once deep optimization, residual blocks, and attention click, scale sequence modeling into foundation language and reasoning models.",
    ),
    (
        "llm-reason", 5, "Language & Scale", "Language Models, LLMs & Reasoning", "llm",
        "How does next-token prediction scale into instruction-following, tool use, and verifiable multi-step reasoning?",
        "Subword tokenization, Transformer scaling laws, post-training alignment (SFT, RLHF, DPO), and verifiable-reward RL (GRPO, RLVR) transform raw sequence predictors into general reasoning engines.",
        "Understanding what a frontier LLM computes is half the job; making it train and serve fast requires GPU hardware physics.",
    ),
    (
        "systems", 6, "Hardware Physics", "Training & Inference Systems", "llm",
        "Where do memory bandwidth, GPU kernels, parallelism, quantization, and KV caches dictate speed, scale, and unit cost?",
        "At scale, machine learning is hardware physics: HBM bandwidth, SRAM tiling, 3D parallelism, continuous batching, and PagedAttention decide latency, throughput, and economic viability.",
        "With models fast and affordable to run, the engineering frontier shifts upward to applications, RAG, context harnesses, and autonomous agents.",
    ),
    (
        "aie-agents", 7, "Ship & Agentic", "AI Engineering, RAG & Agentic Systems", "app",
        "How do you turn raw models into reliable, evaluated, secure products, voice/multimodal apps, and autonomous agents?",
        "Modern AI engineering wraps models in retrieval, context engineering, tool contracts, sandboxes, evaluation harnesses, durable loops, and domain-specific UX — where system design often beats raw model scale.",
        "",
    ),
]


def _make_stages(triads_by_stage):
    out = []
    for sid, num, badge, title, dom, q, thesis, bridge in STAGE_META:
        out.append({
            "id": sid,
            "num": num,
            "badge": badge,
            "title": title,
            "dom": dom,
            "question": q,
            "thesis": thesis,
            "next_bridge": bridge,
            "triad": triads_by_stage[sid],
        })
    return out


# =============================================================================
# 1. COURSES — Philosophy & Three-Lens Curriculum (110 courses)
# =============================================================================
COURSES_PHILOSOPHY = {
    "intro": {
        "title": "Courses through Three Lenses",
        "subtitle": "Navigate university lectures, lab academies, and practitioner cohorts along the same seven-stage spine — choosing conceptual lectures (Foundations & Theory), mathematical graduate depth (Systems & Models), or code-first engineering builds (Agentic Production & Craft).",
        "quote": "Pair one intuitive lecture series with one rigorous university syllabus and one hands-on lab track — each lens reinforces the other two.",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Lectures, seminars & mental models",
            "desc": "Accessible first courses, visual explanations, guest seminars, and top-down syllabi that build the big picture fast.",
            "color": PILLAR_COLORS["foundations"],
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "University proofs & grad theory",
            "desc": "Full Stanford, MIT, Berkeley, CMU, ETH, Oxford, and Harvard sequences with mathematical derivations and problem sets.",
            "color": PILLAR_COLORS["systems"],
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "Labs, systems & production stacks",
            "desc": "Project-driven engineering bootcamps, lab academies, GPU/systems implementation courses, and production agent cohorts.",
            "color": PILLAR_COLORS["production"],
        },
    ],
    "stages": _make_stages({
        "philosophy": {
            "foundations": [
                {"id": "cs120", "note": "Stanford's accessible technical first course mapping reliability, interpretability, alignment, and AI governance."},
                {"id": "cs50ai", "note": "Harvard's gentlest complete AI introduction: search, uncertainty, optimization, neural nets, and language."},
                {"id": "cs221", "note": "Stanford's classic AI survey framing intelligence through search, MDPs, Bayes nets, and logic."},
                {"id": "tue-safety", "note": "Tübingen's open course laying out LLM and agent safety failure modes with public GitHub materials."},
            ],
            "systems": [
                {"id": "cs2881", "note": "Harvard graduate AI Safety seminar digging rigorously into alignment, scheming, robustness, and evals."},
                {"id": "cs221m", "note": "Stanford's mechanistic interpretability course framing internal circuits through formal causal abstraction."},
                {"id": "caltech-cs156", "note": "Eighteen rigorous lectures answering the foundational question: why can a machine learn from data at all?"},
            ],
            "production": [
                {"id": "cohort-evals", "note": "Turns abstract evaluation and reliability principles into axial error coding, binary assertions, and calibrated judges."},
                {"id": "dlai-eval-agents", "note": "Hands-on production trace analysis turning real agent failures into automated golden evaluation suites."},
            ],
        },
        "math": {
            "foundations": [
                {"id": "mit-1806", "note": "Gilbert Strang's legendary geometric linear algebra lectures — builds permanent visual intuition for matrices and SVD."},
                {"id": "yt-3b1b-dl", "note": "3Blue1Brown's iconic geometric animations of linear algebra, backpropagation, and Transformer attention."},
                {"id": "yt-statquest", "note": "Josh Starmer's step-by-step visual explanations of statistics, distributions, trees, and XGBoost."},
                {"id": "stat110", "note": "Joe Blitzstein's Harvard probability lectures teaching conditioning, expectation, and Bayes via memorable stories."},
                {"id": "cs109", "note": "Stanford's programmer-friendly probability course bridging distributions straight to MLE and logistic regression."},
            ],
            "systems": [
                {"id": "mit-18065", "note": "Strang's ML sequel connecting SVD, matrix calculus, and eigenvalues directly to gradient descent and deep nets."},
                {"id": "mit-6041", "note": "MIT's rigorous probabilistic systems analysis with full recitations and solved theoretical problem sets."},
                {"id": "ee364a", "note": "Stephen Boyd's definitive convex optimization lectures — duality, KKT conditions, and descent guarantees."},
                {"id": "cam-mackay", "note": "David MacKay lecturing his own classic on entropy, coding theory, and Bayesian inference."},
                {"id": "tue-mathml", "note": "Tübingen's complete mathematical sequence covering linear algebra, vector calculus, and statistics for ML."},
            ],
            "production": [
                {"id": "cmu-dlsys", "note": "Turns vector calculus and matrix ops into a working automatic differentiation and NDArray engine from scratch."},
            ],
        },
        "ml-rl": {
            "foundations": [
                {"id": "coursera-mls", "note": "Andrew Ng's classic 3-course Python ML specialization — unmatched conceptual clarity for supervised learning and trees."},
                {"id": "ucb-cs188", "note": "Berkeley's famous Pacman course making search, MDPs, RL, and Bayes nets intuitive through game projects."},
                {"id": "silver-rl", "note": "David Silver's iconic 10 UCL lectures that gave an entire generation its mental model of reinforcement learning."},
                {"id": "mit-6390", "note": "MIT's modern first ML course linking classical regression smoothly to neural networks and RL."},
            ],
            "systems": [
                {"id": "cs229", "note": "Stanford's flagship mathematical ML course: GLMs, SVMs, kernels, bias–variance, EM, and statistical theory."},
                {"id": "ucb-cs189", "note": "Berkeley's mathematically demanding ML sequence rebuilt around Bishop & Bishop through post-training."},
                {"id": "cmu-10601", "note": "CMU's rigorous core ML curriculum with full derivations from decision trees to deep learning and RL."},
                {"id": "cs4780", "note": "Kilian Weinberger's beloved Cornell ML lectures with crystal-clear mathematical proofs and notes."},
                {"id": "tue-pml", "note": "Philipp Hennig's probabilistic ML course grounding Gaussians, GPs, and variational inference in uncertainty."},
                {"id": "cs234", "note": "Emma Brunskill's Stanford RL course deriving MDPs, policy gradients, and exploration guarantees."},
                {"id": "ucb-cs285", "note": "Sergey Levine's reference graduate Deep RL course covering actor-critic, offline RL, and model-based control."},
                {"id": "dm-rl", "note": "DeepMind × UCL's modern 13-lecture theoretical and algorithmic successor to David Silver's RL series."},
            ],
            "production": [
                {"id": "cornell-5785", "note": "Applied ML where every single lecture is delivered as a runnable, real-data Jupyter notebook."},
                {"id": "kaggle-intro-ml", "note": "Zero-friction browser-graded notebooks building decision trees, Random Forests, and validation habits."},
                {"id": "kaggle-inter-ml", "note": "Hands-on tabular ML craft covering XGBoost, scikit-learn pipelines, and catching silent data leakage."},
                {"id": "hf-deep-rl", "note": "Hugging Face's free 8-unit hands-on Deep RL course training Q-learning, DQN, and PPO agents on live Hub leaderboards."},
                {"id": "cs224r", "note": "Hands-on Deep RL with robotics and LLM post-training labs covering imitation, PPO, and offline RL."},
            ],
        },
        "dl-gen": {
            "foundations": [
                {"id": "coursera-dls", "note": "The 5-course deep-learning standard building clean intuition for neural nets, CNNs, RNNs, and training strategy."},
                {"id": "mit-6s191", "note": "Fast-paced, annually refreshed MIT intro lectures covering modern deep architectures and generative AI."},
                {"id": "eecs498", "note": "Justin Johnson's lucid Michigan vision lectures explaining backprop, CNNs, attention, and generation step by step."},
                {"id": "cme296", "note": "Compact Stanford lecture series giving the broad mental model for diffusion, flow matching, and large vision models."},
                {"id": "tue-dl", "note": "Unusually clear visual slides and recorded lectures explaining modern deep learning mechanics."},
                {"id": "yt-welch-labs", "note": "Cinematic visual documentaries clarifying AlexNet, double descent, grokking, and sparse autoencoders."},
                {"id": "ntu-hylee", "note": "Hung-yi Lee's widely loved intuitive lectures continuously updated for generative AI and agents."},
            ],
            "systems": [
                {"id": "cs231n", "note": "Stanford's gold-standard written notes and lectures on backprop, optimization, CNNs, and vision Transformers."},
                {"id": "mit-6s184", "note": "Derives flow matching and diffusion cleanly from ODEs and SDEs before implementing image synthesis."},
                {"id": "cs236", "note": "Stefano Ermon's graduate deep generative models course covering VAEs, flows, EBMs, and score-based diffusion."},
                {"id": "mit-6s978", "note": "Kaiming He's graduate generative modeling seminar spanning autoregressive models, diffusion, and flow matching."},
                {"id": "ox-geodl", "note": "Michael Bronstein's Oxford theoretical course unifying CNNs, GNNs, and Transformers via symmetry groups."},
                {"id": "ucb-cs182", "note": "Berkeley's principled deep learning sequence with unusually deep coverage of optimization and in-context learning."},
                {"id": "ucb-cs294-158", "note": "Pieter Abbeel's Deep Unsupervised Learning covering every generative and self-supervised family in depth."},
                {"id": "toronto-csc413", "note": "Roger Grosse's rigorous Toronto notes in the Hinton lineage on neural optimization and generalization."},
                {"id": "mila-ift6135", "note": "Mila's graduate representation learning course covering deep optimization, generative models, and SSL."},
                {"id": "mit-67960", "note": "MIT's graduate deep learning theory and representation course with OpenCourseWare video."},
                {"id": "nyu-dl", "note": "Yann LeCun's energy-based framing of deep and self-supervised learning paired with Alfredo Canziani's practicals."},
            ],
            "production": [
                {"id": "yt-karpathy-z2h", "note": "Andrej Karpathy's iconic YouTube coding series: micrograd, makemore, GPT from scratch, BPE, and GPT-2."},
                {"id": "yt-umar-jamil", "note": "Equation-by-equation PyTorch builds from empty files: Transformer, LLaMA, PaliGemma VLM, and Stable Diffusion."},
                {"id": "cohort-fastai", "note": "Top-down code-first mastery: ship working models in lesson 1, then rebuild PyTorch and Stable Diffusion from scratch."},
                {"id": "yt-bourke-pytorch", "note": "freeCodeCamp's 25-hour zero-paywall PyTorch bootcamp building training loops, CNNs, and vision pipelines."},
                {"id": "hf-diffusion", "note": "Hugging Face's free Diffusion course teaching noise schedules, UNets, guidance, and custom diffusers pipelines."},
                {"id": "hf-robotics", "note": "Hugging Face LeRobot open course building real-world imitation learning, Diffusion Policy, and VLA robot controllers."},
                {"id": "cmu-11785", "note": "Heavyweight implementation course where homework requires writing autograd, CNNs, and attention from scratch."},
                {"id": "uva-dl", "note": "University of Amsterdam's clean PyTorch and JAX tutorial notebooks implementing every architecture cleanly."},
                {"id": "fleuret-dlc", "note": "François Fleuret's 20-hour course pairing concise lectures directly with hands-on PyTorch practicals."},
                {"id": "udemy-pytorch", "note": "Code-first PyTorch bootcamp building training loops, CNNs, and Vision Transformers from empty notebooks."},
                {"id": "cs230", "note": "Project-centered Stanford deep learning emphasizing practical error analysis and structuring real ML projects."},
                {"id": "mit-mm", "note": "MIT's hands-on multimodal discipline: aligning, fusing, and generating across vision, audio, and text."},
            ],
        },
        "llm-reason": {
            "foundations": [
                {"id": "yt-karpathy-llm", "note": "Karpathy's 3.5-hour code-free YouTube masterclass explaining pretraining, SFT, hallucinations, and RLVR reasoning."},
                {"id": "cme295", "note": "Nine-lecture conceptual vocabulary layer spanning Transformer architecture, RL, systems, agents, and diffusion."},
                {"id": "cs25", "note": "Stanford Transformers United — guest seminars directly from the researchers who invented the field's breakthroughs."},
                {"id": "cmu-10202", "note": "CMU's modern first AI course teaching how LLMs work by building a small language model from day one."},
                {"id": "cs324", "note": "Stanford's foundational conceptual map of LLM capabilities, data, scaling, adaptation, and societal risks."},
                {"id": "waterloo-cs886", "note": "Broad recorded seminar connecting Transformers, LLMs, vision-language models, and diffusion."},
            ],
            "systems": [
                {"id": "cs224n", "note": "Stanford's canonical academic NLP sequence from word vectors and seq2seq to Transformers and LLM pretraining."},
                {"id": "eth-llm", "note": "ETH Zurich's formally rigorous LLM course defining language models mathematically before architectures and security."},
                {"id": "cs329h", "note": "Stanford's graduate preference-alignment course deriving choice models, RLHF, and DPO with a free textbook."},
                {"id": "cmu-anlp", "note": "CMU 11-711 graduate NLP diving deeply into language modeling, pretraining, RAG, agents, and rigorous eval."},
                {"id": "ucb-cs288", "note": "Berkeley's graduate NLP course covering Transformers, retrieval, reasoning, and multimodal models."},
                {"id": "cos597r", "note": "Princeton's paper-driven graduate deep dive from Transformer internals to post-training alignment."},
                {"id": "cs276", "note": "Stanford's rigorous Information Retrieval course (indexing, BM25, learning-to-rank) underpinning modern RAG."},
                {"id": "cs685", "note": "UMass LLM-era NLP lectures covering fine-tuning, prompting, evaluation, and interpretability."},
            ],
            "production": [
                {"id": "cs336", "note": "The ultimate build-from-scratch LLM spine: code BPE, Transformer, Triton kernels, parallelism, and alignment."},
                {"id": "lab-hf-llm", "note": "Hugging Face's open hands-on LLM course covering tokenizers, PEFT/LoRA, DPO, and GRPO with runnable code."},
                {"id": "hf-smol-course", "note": "Hugging Face's focused single-GPU post-training course implementing SFT, DPO, ORPO, and synthetic data pipelines."},
                {"id": "dlai-posttrain", "note": "Practical full post-training curriculum implementing SFT, LoRA, reward models, PPO/GRPO, and synthetic data."},
                {"id": "dlai-posttrain-uw", "note": "Concise DeepLearning.AI × UW hands-on walkthrough of SFT, DPO, and online RL in TRL."},
                {"id": "dlai-grpo", "note": "Focused engineering deep dive implementing Group Relative Policy Optimization for math and code reasoning."},
                {"id": "coursera-genai-llm", "note": "Compact end-to-end applied LLM lifecycle from LoRA adaptation and RLHF to deployment."},
                {"id": "cmu-10423", "note": "Applied generative AI spanning Transformer fine-tuning, PEFT, RLHF, and multimodal diffusion pipelines."},
            ],
        },
        "systems": {
            "foundations": [
                {"id": "cs149", "note": "Builds mental models of SIMD, GPU warps, caches, and memory hierarchy before writing custom kernels."},
                {"id": "cs329s", "note": "Chip Huyen's systems-thinking course on data pipelines, deployment, monitoring, and distribution shift."},
            ],
            "systems": [
                {"id": "mit-eff", "note": "Song Han's MIT 6.5940 systematically analyzing pruning, quantization, distillation, and efficient LLM serving."},
                {"id": "cmu-sys", "note": "CMU 11-868 graduate LLM systems: distributed training, GPU memory, serving schedulers, and quantization."},
                {"id": "uw-599k", "note": "UW systems seminar dissecting KV-cache management, continuous batching, speculative decoding, and disaggregation."},
            ],
            "production": [
                {"id": "yt-gpu-mode", "note": "60+ free YouTube lectures by PyTorch, NVIDIA, and frontier kernel engineers covering CUDA, Triton, and FlashAttention."},
                {"id": "cs249r", "note": "Harvard's open 4-volume ML & Agentic Systems course with TinyTorch and hardware deployment labs."},
                {"id": "lab-nvidia-dli", "note": "NVIDIA's cloud-GPU hands-on labs for CUDA C++, multi-GPU distributed training, and TensorRT-LLM serving."},
                {"id": "cmu-mlip", "note": "CMU 17-645 software engineering for production ML & LLM systems: QA, MLOps, safety, and operations."},
            ],
        },
        "aie-agents": {
            "foundations": [
                {"id": "berkeley", "note": "Three public Berkeley MOOCs of guest talks from lab builders mapping agent reasoning, planning, tools, and safety."},
                {"id": "cs329z", "note": "Stanford's structured overview of compound AI systems: RAG, memory, tool harnesses, coding agents, and evals."},
                {"id": "cs146s", "note": "Stanford's course on the modern AI-assisted software developer: context, MCP, agent workflows, and code review."},
                {"id": "kaggle-genai-5day", "note": "Google × Kaggle 5-day foundation whitepapers and codelabs mapping prompting, embeddings, agents, and GenAI MLOps."},
            ],
            "systems": [
                {"id": "cs329a", "note": "Stanford graduate seminar on self-improving agents: test-time compute, evolutionary loops, and open-ended search."},
                {"id": "cmu-agents", "note": "CMU 11-768 from the OpenHands/WebArena team studying tool use, coding/web agents, and benchmark rigor."},
                {"id": "cs224v", "note": "Stanford graduate course on knowledge-grounded conversational agents that minimize hallucination."},
                {"id": "dlai-dspy", "note": "Omar Khattab's DeepLearning.AI course replacing hand-tuned prompts with programmatic DSPy signatures and optimizers."},
            ],
            "production": [
                {"id": "dlai-agentic-ai", "note": "Andrew Ng's pure-Python agent course implementing Reflection, Tool Use, Planning, and Multi-Agent workflows."},
                {"id": "course-dlai-rag", "note": "Full production RAG engineering course: hybrid BM25+dense retrieval, chunking, reranking, and evals."},
                {"id": "dlai-context-eng", "note": "2026 hands-on course fighting Context Rot by building custom Python agent harnesses, pruning, and search."},
                {"id": "dlai-claude-code", "note": "Official Anthropic × DeepLearning.AI course mastering CLAUDE.md, MCP wiring, and parallel worktree coding."},
                {"id": "dlai-agent-skills", "note": "Authoring reusable, progressively-disclosed SKILL.md agent skills alongside MCP and subagents."},
                {"id": "dlai-spec-dev", "note": "JetBrains × DeepLearning.AI course on spec-driven development and acceptance tests for coding agents."},
                {"id": "dlai-loop-eng", "note": "Dedicated short course implementing autonomous loop engineering, external checkers, and stop conditions."},
                {"id": "dlai-langgraph", "note": "Build an agent loop from scratch in Python, then rebuild it as a persistent stateful graph in LangGraph."},
                {"id": "dlai-mcp", "note": "Build and deploy local and remote Model Context Protocol servers and clients with Anthropic."},
                {"id": "dlai-e2b-coding", "note": "Build coding agents executing untrusted code safely inside isolated E2B cloud microVM sandboxes."},
                {"id": "cohort-aihero", "note": "Matt Pocock's practical TypeScript AI engineering track pairing Evalite, Vercel AI SDK, and mattpocock/skills."},
                {"id": "lab-anthropic", "note": "Anthropic Academy's official developer tracks on Claude API, Claude Code, subagents, and MCP servers."},
                {"id": "lab-openai", "note": "OpenAI Academy's self-paced pathways for Responses API, Codex engineering, and agentic workflows."},
                {"id": "lab-hf-agents", "note": "Open hands-on agent course building and evaluating smolagents, LangGraph, and LlamaIndex agents on GAIA."},
                {"id": "lab-hf-mcp", "note": "Official Hugging Face × Anthropic course building production Python and TypeScript MCP servers and clients."},
                {"id": "cohort-rag", "note": "Applied cohort moving RAG from fragile demo to measurable product with synthetic evals and query routing."},
                {"id": "udemy-llm-eng", "note": "Project-driven track shipping 8 full-stack LLM apps covering RAG, QLoRA, and autonomous agents."},
                {"id": "cohort-fsdl", "note": "Full Stack Deep Learning's production LLM engineering bootcamp on UX, LLMOps, and augmented models."},
                {"id": "lab-kaggle-agents", "note": "Google × Kaggle 5-day codelab intensive shipping tool-using, MCP-connected agents."},
            ],
        },
    }),
}

# Explicit lens overrides for remaining courses not listed in the 7-stage curated highlight
COURSE_LENS_EXTRA = {
    "cos484": "systems",
    "cos597g": "systems",
    "cs388": "systems",
    "jhu-471": "systems",
    "penn-cis7000": "systems",
    "cmu-11667": "foundations",
    "epfl-cs552": "systems",
    "tum-i2dl": "foundations",
    "udemy-agentic": "production",
    "udemy-langchain": "production",
    "dlai-a2a": "production",
    "dlai-langmem": "production",
    "dlai-crewai": "production",
    "dlai-voice-livekit": "production",
    "dlai-browser-agents": "production",
    "dlai-computer-use": "production",
    "dlai-vibe-replit": "production",
    "dlai-guardrails": "systems",
    "dlai-agentic-rag": "production",
    "dlai-agent-memory": "production",
    "dlai-multimodal-llama": "production",
    "hf-audio-course": "production",
    "hf-cv-course": "production",
    "kaggle-vibe-coding": "foundations",
    "kaggle-fe": "production",
    "kaggle-explain": "foundations",
    "kaggle-intro-dl": "foundations",
    "kaggle-cv": "production",
    "kaggle-timeseries": "production",
    "kaggle-game-rl": "foundations",
    "yt-raschka-llm": "production",
    "yt-aladdin-pytorch": "production",
    "yt-yannic": "systems",
    "yt-aleksa-gordic": "foundations",
}


# =============================================================================
# 2. GUIDES & FEEDS — Philosophy & Three-Lens Curriculum (149 guides)
# =============================================================================
GUIDES_PHILOSOPHY = {
    "intro": {
        "title": "Guides, Visuals & Feeds through Three Lenses",
        "subtitle": "Separate interactive visual intuition from deep technical analysis and runnable production cookbooks across all seven layers of the AI stack.",
        "quote": "Watch an animation to feel the geometry, read a technical survey to nail the math, then open a cookbook or harness repo to ship it.",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Visuals, animations & framing",
            "desc": "Animated videos, 3D Transformer walkthroughs, Distill essays, podcasts, and framing talks that make complex ideas click.",
            "color": PILLAR_COLORS["foundations"],
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "Surveys, benchmarks & analysis",
            "desc": "Dense research blogs, interpretability circuits, empirical reports, leaderboards, and evaluation/governance frameworks.",
            "color": PILLAR_COLORS["systems"],
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "Cookbooks, SDKs & harnesses",
            "desc": "Runnable code notebooks, framework docs, voice/RAG/agent shelves, sandboxes, and production engineering playbooks.",
            "color": PILLAR_COLORS["production"],
        },
    ],
    "stages": _make_stages({
        "philosophy": {
            "foundations": [
                {"id": "karpathy-sw3", "note": "Frames LLMs as Software 3.0 — a new programmable computer demanding partial-autonomy interfaces."},
                {"id": "dwarkesh", "note": "Long-form prepared interviews with frontier researchers and lab leaders debating scaling, agency, and timelines."},
                {"id": "swyx-rise", "note": "The defining essay naming AI Engineering as a distinct software discipline built on foundation models."},
                {"id": "pair-guidebook", "note": "Google PAIR's mental-model worksheets for human-AI trust, explainability, and graceful failure."},
            ],
            "systems": [
                {"id": "circuits", "note": "Anthropic's interpretability publication unpacking induction heads, superposition, and sparse autoencoder features."},
                {"id": "bluedot", "note": "Technical AI safety reading syllabus mapping alignment, oversight, and threat models systematically."},
                {"id": "epoch", "note": "Rigorous empirical datasets tracking training compute, hardware FLOPs, inference prices, and scaling trends."},
                {"id": "annualreports", "note": "Stanford HAI AI Index & State of AI — data-heavy yearly benchmarks bracketing scientific and industry progress."},
                {"id": "governance-shelf", "note": "NIST AI RMF and EU AI Act Explorer mapping enterprise risk management and regulatory tiers."},
                {"id": "euart50", "note": "EU AI Act Article 50 provenance and synthetic media disclosure obligations taking effect in 2026."},
                {"id": "euprov", "note": "C2PA cryptographic provenance standards and the EU transparency Code of Practice."},
            ],
            "production": [
                {"id": "arena", "note": "Test-driven hands-on curriculum where you code Transformers, locate circuits, and train sparse autoencoders."},
                {"id": "nanda", "note": "TransformerLens walkthroughs, mechanistic interpretability glossary, and starter projects."},
                {"id": "security", "note": "OWASP LLM Top 10 and Simon Willison's practical threat guides for defending against prompt injection."},
                {"id": "privacy-shelf", "note": "Microsoft Presidio PII redaction pipelines paired with Stanford's Foundation Model Transparency Index."},
                {"id": "hax", "note": "Microsoft's 18 actionable human-AI interaction guidelines with design patterns for real interfaces."},
            ],
        },
        "math": {
            "foundations": [
                {"id": "3b1b", "note": "Grant Sanderson's visual animations of linear algebra, gradients, backpropagation, and Transformer attention."},
                {"id": "colah", "note": "Timeless visual posts explaining information theory, cross-entropy, computational graphs, and LSTMs in pictures."},
                {"id": "statquest", "note": "Josh Starmer breaking down probability, statistics, and every equation one friendly concrete step at a time."},
            ],
            "systems": [
                {"id": "cme295cheat", "note": "Dense single-page mathematical and architectural reference sheets distilling core formulas cleanly."},
                {"id": "formal-shelf", "note": "Lean 4 proof assistant paired with DeepSeek-Prover-V2 for machine-checked mathematical reasoning."},
            ],
            "production": [
                {"id": "z2h", "note": "Andrej Karpathy coding micrograd's scalar autograd engine and backprop from scratch before building GPT."},
            ],
        },
        "ml-rl": {
            "foundations": [
                {"id": "ngspecs", "note": "Andrew Ng's gentle, universally shared conceptual vocabulary and notation for classical ML and deep learning."},
                {"id": "welchlabs", "note": "Carefully animated visual essays showing why double descent, scaling laws, and deep nets behave as they do."},
            ],
            "systems": [
                {"id": "weng", "note": "Lilian Weng's exhaustive technical surveys on RL, reward hacking, diffusion, agents, and inference math."},
                {"id": "sim-shelf", "note": "DeepMind's OpenSpiel suite for formal multi-agent game theory, negotiation, and strategic RL evaluation."},
            ],
            "production": [
                {"id": "spinningup", "note": "OpenAI's concise deep RL guide paired with clean reference PyTorch implementations of PPO and policy gradients."},
                {"id": "robotics-shelf", "note": "Hugging Face LeRobot & OpenVLA bringing real-world imitation learning and robot policies into PyTorch."},
                {"id": "ds-shelf", "note": "OpenAI MLE-bench packaging 75 real Kaggle ML competitions into a local grading harness."},
            ],
        },
        "dl-gen": {
            "foundations": [
                {"id": "distill", "note": "Interactive visual essays setting the gold standard for explaining neural features, attention, and optimization."},
                {"id": "alammar", "note": "Jay Alammar's iconic illustrated guides to word2vec, the Transformer, BERT, GPT-2, and DeepSeek-R1."},
                {"id": "bbycroft", "note": "Interactive 3D walk-through of a live GPT showing every tensor shape and matrix multiply step by step."},
                {"id": "txexplainer", "note": "GPT-2 running live inside your browser so you can inspect attention heads and token probabilities directly."},
                {"id": "lena", "note": "Lena Voita's illustrated NLP lectures pairing visual intuition with research-thinking exercises."},
            ],
            "systems": [
                {"id": "karpathy-recipe", "note": "The canonical empirical debugging protocol: inspect data, overfit one batch, then regularize systematically."},
                {"id": "yannic", "note": "Deep critical paper walkthroughs interrogating architectural claims, math, and ablations across landmark papers."},
                {"id": "worlds-shelf", "note": "DeepMind Genie 2 documenting interactive playable 3D world models with action control and physics."},
            ],
            "production": [
                {"id": "annotated", "note": "Sasha Rush's line-by-line PyTorch implementation sitting right in the margins of the Transformer paper."},
                {"id": "umarjamil", "note": "Whiteboard derivations immediately coded from an empty file: Transformer, LLaMA, LoRA, and diffusion."},
                {"id": "fastai", "note": "Jeremy Howard's top-down practical deep learning: train strong models immediately, unpack internals after."},
                {"id": "comfyui", "note": "Node-graph open studio for running Flux, Qwen Image Edit, and Wan video generation models locally."},
                {"id": "audio3d-shelf", "note": "Meta AudioCraft & Microsoft TRELLIS open-weight toolkits for audio and 3D Gaussian-splat generation."},
                {"id": "avatar-shelf", "note": "LivePortrait open portrait-animation engine for real-time lip and gaze retargeting."},
            ],
        },
        "llm-reason": {
            "foundations": [
                {"id": "deepdive", "note": "Karpathy's 3.5-hour code-free masterclass explaining pretraining, SFT, RLHF, hallucinations, and tool use."},
                {"id": "grootendorst", "note": "Crystal-clear illustrated visual guides to quantization, MoE routing, Mamba, and reasoning LLMs."},
                {"id": "thebatch", "note": "Andrew Ng's weekly digest and foundational letters that popularized modern agentic design patterns."},
                {"id": "latentspace", "note": "Newsletter and podcast synthesizing frontier LLM shifts and naming the modern AI engineering vocabulary."},
            ],
            "systems": [
                {"id": "rasbtmag", "note": "Sebastian Raschka's Ahead of AI: half-year paper syntheses and rigorous open-weight architecture comparisons."},
                {"id": "interconnects", "note": "Nathan Lambert's insider technical analysis of post-training, RLHF, RLVR, and open frontier models."},
                {"id": "hfpapers", "note": "Daily trending research papers linked directly to open weights, datasets, and community critique."},
                {"id": "leaderboards", "note": "Artificial Analysis, LMArena, and BenchLM comparing frontier quality, speed, and token economics."},
                {"id": "importai", "note": "Jack Clark's weekly research reading attentive to capability measurement, compute scaling, and policy."},
                {"id": "tinker", "note": "John Schulman & Thinking Machines Lab analyzing exactly when LoRA matches full fine-tuning without regret."},
                {"id": "ttt-shelf", "note": "Yu Sun et al.'s reference PyTorch implementation of Test-Time Training sequence layers."},
            ],
            "production": [
                {"id": "mlabonne", "note": "Hands-on open LLM roadmap with runnable Colab notebooks from LLM fundamentals to scientist and engineer."},
                {"id": "hfcourse", "note": "Free interactive Hugging Face courses covering Transformers, fine-tuning, RL, and agents."},
                {"id": "unsloth-docs", "note": "Fast single-GPU fine-tuning docs for LoRA, QLoRA, DPO, GRPO, and GGUF export across 500+ models."},
                {"id": "hf-cookbook", "note": "Community notebooks for function-calling fine-tunes, GRPO with TRL/vLLM, DSPy, and VLM post-training."},
                {"id": "nanochat", "note": "Karpathy's single-node end-to-end LLM pipeline and automated agentic research loop."},
            ],
        },
        "systems": {
            "foundations": [
                {"id": "perf", "note": "Horace He's Making Deep Learning Go Brrrr & Kipply's transformer math making compute vs bandwidth click."},
                {"id": "osman", "note": "Crisp practical breakdowns of VRAM math, bandwidth-bound decoding, and hardware sizing."},
                {"id": "openrouter-data", "note": "Real-world routing telemetry revealing token volumes, agentic share, and open-weight adoption."},
            ],
            "systems": [
                {"id": "serving", "note": "vLLM, SGLang, and TensorRT-LLM architecture docs detailing PagedAttention, continuous batching, and speculation."},
                {"id": "ocr-shelf", "note": "OmniDocBench systematic PDF-parsing benchmarks comparing compact document-OCR VLMs."},
                {"id": "speechboards", "note": "Open ASR and Artificial Analysis speech leaderboards tracking WER, latency, and streaming quality."},
            ],
            "production": [
                {"id": "gpumode", "note": "The community curriculum for writing custom CUDA and Triton GPU kernels plus an interactive GPU glossary."},
                {"id": "local-shelf", "note": "llama.cpp, Ollama, and LM Studio playbooks for running quantized GGUF models locally."},
                {"id": "browser-ai", "note": "Transformers.js v4 and WebLLM running models directly in the browser on WebGPU."},
                {"id": "apple-fm", "note": "Apple's Swift Foundation Models framework for provider-agnostic on-device inference."},
                {"id": "sandbox-shelf", "note": "E2B & Modal production microVM sandboxes with sub-second boot for safe agent code execution."},
                {"id": "obs", "note": "OpenTelemetry semantic conventions and Langfuse for full-trace LLM and agent observability."},
            ],
        },
        "aie-agents": {
            "foundations": [
                {"id": "simonw", "note": "Real-time field notes testing every new model on launch day alongside the clearest writing on LLM tooling."},
                {"id": "huyenblog", "note": "Long-form systems essays framing the modern generative AI platform, sampling, and agent architecture."},
                {"id": "huyen-platform", "note": "Five-layer architectural blueprint for context, guardrails, routing, caching, and write actions."},
                {"id": "aie-talks", "note": "Practitioner talks from AI Engineer Summit on 12-factor agents, context engineering, MCP, and evals."},
                {"id": "latentspace-rag", "note": "Builders comparing agentic code search vs vector indexes in real production deployments."},
                {"id": "roadmapsh", "note": "Clear visual role map laying out every skill expected of a modern AI Engineer."},
            ],
            "systems": [
                {"id": "hamel", "note": "Hamel Husain & Shreya Shankar's empirical eval methodology: look at traces, write binary checks, calibrate judges."},
                {"id": "chroma-research", "note": "Empirical research reports on Context Rot, chunking metrics, and golden retrieval benchmarking."},
                {"id": "hamel-rag", "note": "Seven deep talks dissecting modern IR evals, hybrid retrieval, and why naive dense-vector RAG failed."},
                {"id": "enterprise-bench", "note": "τ-bench & TheAgentCompany measuring policy adherence and multi-app reliability in enterprise agents."},
                {"id": "text2sql-lb", "note": "BIRD & Spider 2.0 leaderboards paired with annotation-error audits exposing fragile SQL benchmarks."},
                {"id": "mteb-lb", "note": "Multilingual embedding leaderboard for shortlisting retrieval models before domain-specific evals."},
                {"id": "health-shelf", "note": "OpenAI HealthBench's 48,000+ physician-written rubric criteria setting the bar for clinical AI eval."},
                {"id": "legal-shelf", "note": "LegalBench's 162 IRAC legal reasoning tasks for evaluating contract and compliance systems."},
                {"id": "secops-shelf", "note": "Cybench's subtask-graded CTF evaluation suite for autonomous cybersecurity agents."},
                {"id": "bio-shelf", "note": "AlphaFold 3 open inference paired with FutureHouse's LAB-Bench for scientific biology evaluation."},
            ],
            "production": [
                {"id": "anthropic", "note": "Anthropic Engineering's canonical posts on effective agents, tool design, contextual retrieval, and skills."},
                {"id": "applied-llms", "note": "Six veteran practitioners distilling tactical, operational, and strategic lessons for shipping LLMs."},
                {"id": "contextshelf", "note": "Playbooks on selecting, compressing, isolating, and persisting agent context windows."},
                {"id": "harnessshelf", "note": "Concrete blueprints for instructions, tool contracts, gates, and budgets wrapped around the model."},
                {"id": "mattpocock-skills", "note": "Matt Pocock's open-source Idea → Ship agent skills (/grill-with-docs, /to-spec, /implement, /retro) fixing misalignment and drift."},
                {"id": "superpowers-skills", "note": "Jesse Vincent's modular agent skills enforcing Socratic specs, explicit plans, Red-Green-Refactor TDD, and subagent review."},
                {"id": "tanstack-ai", "note": "Type-safe @tanstack/ai SDK with Code Mode isolates and sandboxed Claude Code adapters."},
                {"id": "orca-ade", "note": "Open-source Agent Development Environment automating git worktrees, parallel agent orchestration, diff feedback, and Design Mode."},
                {"id": "ball-agent", "note": "Build a working code-editing agent from scratch in ~300 lines of Go with just three tools and a loop."},
                {"id": "ng-agentic", "note": "Framework-free course coding reflection, tool use, planning, and evals in plain Python."},
                {"id": "rag-from-scratch", "note": "Lance Martin's runnable notebooks implementing a dozen retrieval and agentic-RAG papers cleanly."},
                {"id": "jxnl-rag", "note": "Eleven field-tested posts on fixing production RAG: recall first, query segmentation, and feedback loops."},
                {"id": "voiceprimer", "note": "Comprehensive free engineering guide to cascaded real-time voice agents, VAD, and turn-taking."},
                {"id": "claude-cookbooks", "note": "Anthropic's MIT-licensed notebooks for RAG, tool use, vision, citations, and latency optimization."},
                {"id": "openai-cookbook", "note": "Runnable production recipes for structured outputs, function calling, retrieval, evals, and agents."},
                {"id": "aisdk", "note": "Vercel AI SDK TypeScript toolkit for streaming chat UIs, structured output, and multi-provider tools."},
                {"id": "browser-shelf", "note": "Browser-Use & Stagehand open-source Playwright harnesses for vision + DOM web agents."},
                {"id": "pipecat", "note": "Open Python real-time frame pipeline for building WebRTC and telephony voice agents."},
                {"id": "livekit", "note": "Apache-2.0 WebRTC agent framework with adaptive turn detection and barge-in handling."},
                {"id": "evalops", "note": "Promptfoo & Langfuse workflows running automated eval gates on every prompt pull request."},
            ],
        },
    }),
}

# Explicit lens overrides for remaining guides not listed in the 7-stage curated highlight
GUIDE_LENS_EXTRA = {
    "promptshelf": "production",
    "loopshelf": "production",
    "graphshelf": "production",
    "eugeneyan": "production",
    "agentprac": "production",
    "hf": "production",
    "dlai": "production",
    "anthropic-courses": "production",
    "kaggle5day": "production",
    "llmzoomcamp": "production",
    "msbeginners": "production",
    "fsdl": "production",
    "langchainacademy": "production",
    "openai-practical": "foundations",
    "fwshelf": "production",
    "durableshelf": "production",
    "toolshelf": "production",
    "memshelf": "production",
    "protoshelf": "production",
    "dlai-voice": "production",
    "oai-realtime": "production",
    "gemini-live": "production",
    "turntools": "production",
    "sesame": "systems",
    "kyutai": "production",
    "hf-s2s": "production",
    "hfaudio": "production",
    "pyannote": "production",
    "arabicspeech": "systems",
    "qdrant-essentials": "production",
    "dlai-rag": "production",
    "pinecone-learn": "foundations",
    "rag-techniques": "production",
    "vectordb-docs": "production",
    "text2sql-prac": "production",
    "ft-apis": "production",
    "mastering-llms": "production",
    "genuishelf": "production",
    "latentspace-list": "foundations",
    "google-promptwp": "foundations",
    "gemini-cookbook": "production",
    "awesome-llm-apps": "production",
    "appbuilder-shelf": "production",
    "aiops-shelf": "systems",
    "personal-shelf": "systems",
    "edu-shelf": "foundations",
}


# =============================================================================
# 3. PAPERS — Philosophy & Three-Lens Research Canon (717 papers)
# =============================================================================
PAPERS_PHILOSOPHY = {
    "intro": {
        "title": "Research Papers through Three Lenses",
        "subtitle": "Read the 78-year literature with intent: conceptual breakthroughs and phenomena (Foundations & Theory), mathematical theorems and scaling laws (Systems & Models), and landmark architectures, kernels, and benchmarks (Agentic Production & Craft).",
        "quote": "A field's canon has three kinds of papers: those that change how you think, those that prove why it works, and those that make it run at scale.",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Concepts, phenomena & surveys",
            "desc": "Paradigm-shifting ideas, mechanistic discoveries, empirical surprises, and unifying surveys that reshape mental models.",
            "color": PILLAR_COLORS["foundations"],
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "Theory, proofs & scaling laws",
            "desc": "Information theory, statistical learning bounds, optimization derivations, SDE/flow theory, alignment math, and eval methodology.",
            "color": PILLAR_COLORS["systems"],
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "Architectures, kernels & systems",
            "desc": "Breakthrough models, GPU kernels, serving engines, agent harnesses, and real-world benchmarks that moved the frontier.",
            "color": PILLAR_COLORS["production"],
        },
    ],
    "stages": _make_stages({
        "philosophy": {
            "foundations": [
                {"id": "turing-1950", "note": "Framed machine intelligence as an operational behavioral question before digital computers even matured."},
                {"id": "breiman-2001", "note": "Contrast of data modeling vs algorithmic prediction — the cultural debate behind modern machine learning."},
                {"id": "hidden-debt-2015", "note": "Revealed that real ML risk hides in data glue, feedback loops, and entanglement rather than model code."},
                {"id": "alignfaking-2024", "note": "Empirical demonstration that frontier models can strategically preserve preferences during training oversight."},
                {"id": "biology-2025", "note": "Traces complete multi-step reasoning circuits inside a live frontier LLM, making internals legible."},
                {"id": "superposition-2022", "note": "Explained why neural networks pack more conceptual features than neurons via nearly orthogonal directions."},
            ],
            "systems": [
                {"id": "pearl-causal-1995", "note": "Formalized causal DAGs and do-calculus to prove when observational data can identify interventional effects."},
                {"id": "circuits-2021", "note": "Established the mathematical framework decomposing Transformers into residual streams and compositional circuits."},
                {"id": "helm-2022", "note": "Formalized holistic multi-metric LLM evaluation across accuracy, calibration, robustness, fairness, and bias."},
                {"id": "llm-judge-2023", "note": "Quantified position, verbosity, and self-enhancement biases in LLM-as-a-Judge evaluation protocols."},
                {"id": "validators-2024", "note": "Demonstrated criteria drift and the necessity of human-calibrated alignment loops in automated evaluation."},
                {"id": "foundationsafety-2024", "note": "Cataloged 18 open scientific and assurance challenges required to make frontier AI safety verifiable."},
                {"id": "saltzer-1975", "note": "Classic computer-security design principles (least privilege, mediation) still governing agent sandboxing."},
            ],
            "production": [
                {"id": "monosemanticity-2023", "note": "Applied sparse autoencoders to extract interpretable, steerable monosemantic features from language models."},
                {"id": "circuittracing-2025", "note": "Built attribution graphs that trace concrete prompt-to-output computational paths in frontier models."},
                {"id": "camel-2025", "note": "Defeated prompt injection architecturally via capability separation and control-flow isolation."},
                {"id": "constclass-2025", "note": "Trained constitutional classifier guardrails surviving thousands of hours of live red-teaming."},
                {"id": "fmti-2025", "note": "Scored major foundation-model providers across 100 concrete transparency and governance indicators."},
                {"id": "metr-2025", "note": "Measured autonomous agent progress by the human-equivalent task-duration horizon models reliably complete."},
            ],
        },
        "math": {
            "foundations": [
                {"id": "tsne-2008", "note": "Turned high-dimensional representation spaces into visual neighborhood clusters humans can inspect."},
                {"id": "shap-2017", "note": "Unified feature attribution through game-theoretic Shapley values so model predictions make additive sense."},
                {"id": "doubledescent-2019", "note": "Broke the textbook U-shaped bias-variance curve by showing test error falls a second time past interpolation."},
            ],
            "systems": [
                {"id": "shannon-1948", "note": "Founded information theory — defining entropy and cross-entropy bits that every neural loss optimizes."},
                {"id": "kalman-1960", "note": "Derived recursive optimal Bayesian state estimation, an ancestor to modern state-space sequence models."},
                {"id": "em-1977", "note": "Formalized Expectation–Maximization for maximum-likelihood estimation with latent variables."},
                {"id": "pac-1984", "note": "Founded Probably Approximately Correct (PAC) learning, binding sample complexity to computational learnability."},
                {"id": "lasso-1996", "note": "Proved how L1 penalty induces simultaneous shrinkage and sparse feature selection in linear models."},
                {"id": "vi-review-2017", "note": "Clarified turning intractable Bayesian posteriors into tractable ELBO optimization problems."},
                {"id": "calibration-2017", "note": "Demonstrated modern deep nets are systematically overconfident and introduced temperature scaling."},
            ],
            "production": [
                {"id": "nuts-2014", "note": "Eliminated manual step-length tuning in Hamiltonian Monte Carlo, powering Stan and PyMC in practice."},
                {"id": "umap-2018", "note": "Fast Riemannian manifold projection scaling high-dimensional visualization to massive embedding datasets."},
                {"id": "dml-2018", "note": "Combined cross-fitting and orthogonal scores so black-box ML estimators produce valid causal estimates."},
            ],
        },
        "ml-rl": {
            "foundations": [
                {"id": "rf-2001", "note": "Showed that averaging randomized decision trees crushes variance while staying remarkably hard to overfit."},
                {"id": "lime-2016", "note": "Explained arbitrary black-box predictions by fitting simple interpretable local surrogates."},
                {"id": "ucb-2002", "note": "Crystallized optimism in the face of uncertainty as a clean principle balancing exploration and exploitation."},
            ],
            "systems": [
                {"id": "reinforce-1992", "note": "Derived the score-function policy gradient estimator underlying PPO, RLHF, and GRPO."},
                {"id": "svm-1995", "note": "Formulated maximum-margin hyperplanes and the kernel trick for convex nonlinear classification."},
                {"id": "gpml-2006", "note": "Unified nonparametric Bayesian function spaces and kernel uncertainty estimation."},
                {"id": "ppo-2017", "note": "Simplified trust-region policy optimization into a clipped surrogate objective powering modern RL."},
            ],
            "production": [
                {"id": "xgboost-2016", "note": "Engineered regularized, cache-aware gradient-boosted trees that still dominate tabular benchmarks."},
                {"id": "dqn-2013", "note": "Paired deep CNNs with replay buffers to learn Atari policies directly from raw pixels."},
                {"id": "alphago-2016", "note": "Combined policy/value neural networks with Monte Carlo tree search — the blueprint for test-time search."},
                {"id": "linucb-2010", "note": "Deployed contextual bandits into large-scale online personalization and dynamic routing."},
            ],
        },
        "dl-gen": {
            "foundations": [
                {"id": "word2vec-2013", "note": "Demonstrated that distributed neural embeddings encode semantic analogies as vector geometry."},
                {"id": "bahdanau-2015", "note": "Introduced soft content-based attention, freeing sequence models from fixed-length bottleneck vectors."},
                {"id": "jepa-2022", "note": "Argued for predicting abstract latent representations rather than wasting capacity on unpredictable pixels."},
                {"id": "simclr-2020", "note": "Showed simple contrastive augmentations alone rival supervised ImageNet representation learning."},
                {"id": "mae-2021", "note": "Revealed that reconstructing 75% masked image patches yields remarkably scalable visual learners."},
            ],
            "systems": [
                {"id": "backprop-1986", "note": "Popularized reverse-mode chain rule credit assignment, making multi-layer neural networks trainable."},
                {"id": "vae-2013", "note": "Introduced the reparameterization trick to backpropagate through continuous stochastic latent variables."},
                {"id": "adam-2014", "note": "Derived adaptive first- and second-moment gradient scaling — the default deep learning optimizer."},
                {"id": "ntk-2018", "note": "Proved infinitely wide neural networks evolve as linear kernel machines under gradient flow."},
                {"id": "mup-2022", "note": "Derived Maximal Update Parametrization enabling zero-shot hyperparameter transfer across width scales."},
                {"id": "scoresde-2020", "note": "Unified score matching and diffusion models cleanly under continuous-time stochastic differential equations."},
                {"id": "flowmatching-2022", "note": "Replaced noisy SDE diffusion paths with straight, simulation-free continuous normalizing flow objectives."},
                {"id": "geomdl-2021", "note": "Derived CNNs, GNNs, and Transformers from a single symmetry-and-equivariance Erlangen blueprint."},
                {"id": "muon-2025", "note": "Orthogonalized matrix-momentum updates delivering major pretraining speedups over AdamW."},
            ],
            "production": [
                {"id": "alexnet-2012", "note": "GPU-trained deep CNN that shattered ImageNet error rates and ignited the modern deep learning era."},
                {"id": "resnet-2015", "note": "Identity skip connections unlocking hundreds of layers — the residual backbone inside every Transformer."},
                {"id": "lstm-1997", "note": "Gated memory cells solving vanishing gradients across long sequential dependencies."},
                {"id": "ddpm-2020", "note": "Made iterative denoising diffusion practical for high-fidelity generative synthesis."},
                {"id": "ldm-2021", "note": "Moved diffusion into compressed latent space, making Stable Diffusion runnable on consumer GPUs."},
                {"id": "vit-2020", "note": "Treated 16×16 image patches as tokens, bringing standard Transformers to computer vision."},
                {"id": "clip-2021", "note": "Aligned image and text embeddings at web scale via contrastive learning, powering multimodal AI."},
                {"id": "sam-2023", "note": "Promptable foundation segmentation model backed by a billion-mask flywheel data engine."},
                {"id": "sd3-2024", "note": "Scaled rectified flow Transformers to become the standard 2025–26 image synthesis recipe."},
            ],
        },
        "llm-reason": {
            "foundations": [
                {"id": "bengio-2003", "note": "First neural probabilistic language model proving learned embeddings beat n-gram curse of dimensionality."},
                {"id": "gpt3-2020", "note": "Revealed in-context few-shot learning at scale — transforming language models into general APIs."},
                {"id": "emergent-2022", "note": "Documented sharp capability jumps with scale that reframed how researchers think about model size."},
                {"id": "mirage-2023", "note": "Challenged emergence by showing nonlinear metrics can make smooth per-token gains look like sudden jumps."},
                {"id": "induction-2022", "note": "Identified the exact two-layer attention circuit causing the phase change into in-context learning."},
                {"id": "lima-2023", "note": "Superficial alignment hypothesis: 1,000 curated examples can unlock capabilities already learned in pretraining."},
                {"id": "cot-2022", "note": "Showed eliciting intermediate reasoning steps unlocks multi-step arithmetic and logic at inference time."},
                {"id": "lost-middle-2023", "note": "Demonstrated that long-context LLMs systematically under-attend to information buried in the middle."},
                {"id": "contextrot-2025", "note": "Measured how growing context windows degrade reasoning precision well before hitting the nominal token limit."},
            ],
            "systems": [
                {"id": "scaling-2020", "note": "Empirical power-law scaling relationships linking loss predictably to parameters, tokens, and compute."},
                {"id": "chinchilla-2022", "note": "Derived compute-optimal token-to-parameter ratios, reshaping every frontier pretraining budget."},
                {"id": "rope-2021", "note": "Encoded relative token offsets via complex rotations, becoming the standard long-context positional scheme."},
                {"id": "s4-2021", "note": "Structured HiPPO state spaces making long-range linear recurrence mathematically stable and trainable."},
                {"id": "dpo-2023", "note": "Re-parameterized the RLHF objective in closed form so preference alignment needs no separate reward model."},
                {"id": "grpo-2024", "note": "Replaced the RL value critic with group-relative normalized rewards, slashing memory for reasoning RL."},
                {"id": "nucleus-2019", "note": "Diagnosed likelihood-maximization degeneration and introduced top-p nucleus sampling."},
                {"id": "distill-2015", "note": "Formalized transferring dark knowledge from teacher logit distributions into compact student models."},
                {"id": "gkd-2023", "note": "Fixed train-inference mismatch in distillation by training students on their own on-policy rollouts."},
            ],
            "production": [
                {"id": "attention-2017", "note": "Replaced recurrence with parallel multi-head self-attention — the foundational architecture of modern AI."},
                {"id": "bpe-2016", "note": "Subword byte-pair encoding that became the universal vocabulary layer of modern LLMs."},
                {"id": "bert-2018", "note": "Bidirectional masked pretraining establishing the encoder backbone for embeddings and search."},
                {"id": "instructgpt-2022", "note": "Scaled SFT → reward model → PPO RLHF into the blueprint behind ChatGPT and aligned assistants."},
                {"id": "llama-2023", "note": "Standardized the open LLM block recipe: RMSNorm, SwiGLU, RoPE, and inference-optimal overtraining."},
                {"id": "llama3-2024", "note": "Most comprehensive open technical report covering frontier dense pretraining, data, and post-training."},
                {"id": "deepseek-r1-2025", "note": "Proved pure verifiable-reward RL elicits emergent long-chain reasoning and self-correction in open weights."},
                {"id": "qwen3-2025", "note": "Open 0.6B–235B family unifying fast non-thinking and deep thinking modes in a single staged model."},
                {"id": "lora-2021", "note": "Low-rank weight adapters making domain fine-tuning affordable on modest GPU budgets."},
                {"id": "mamba-2023", "note": "Input-selective linear-time SSMs rivaling Transformer throughput on ultra-long sequences."},
                {"id": "fineweb-2024", "note": "Openly ablated web-scale pretraining curation pipeline proving data filtering beats raw volume."},
                {"id": "llada-2025", "note": "Demonstrated competitive masked diffusion language modeling as a non-autoregressive alternative."},
            ],
        },
        "systems": {
            "foundations": [
                {"id": "roofline-2009", "note": "Gave engineers the visual compute-vs-bandwidth ceiling model explaining why decoding is memory-bound."},
                {"id": "scaling-inference-2022", "note": "Clarified prefill vs decode arithmetic, batch-size regimes, and multi-chip inference partitioning."},
                {"id": "bf16death-2024", "note": "Large-scale empirical audit proving where FP8 and INT4 quantization preserve quality vs degrade reasoning."},
            ],
            "systems": [
                {"id": "zeros-2019", "note": "Analyzed memory redundancy across data-parallel replicas and derived optimizer/gradient/weight sharding."},
                {"id": "llmint8-2022", "note": "Discovered emergent large-magnitude activation outliers and solved them via mixed-precision decomposition."},
                {"id": "gptq-2022", "note": "Applied second-order Hessian compensation to make 4-bit post-training LLM quantization accurate."},
                {"id": "speculative-2022", "note": "Proved draft-then-verify rejection sampling accelerates decoding with mathematically identical output distributions."},
                {"id": "gqa-2023", "note": "Quantified the quality-vs-KV-cache Pareto frontier by sharing key/value heads across query groups."},
            ],
            "production": [
                {"id": "flashattention-2022", "note": "Tiled exact attention in GPU SRAM to eliminate HBM bottlenecks and unlock long-context scaling."},
                {"id": "fa4-2026", "note": "Hardware-co-designed fourth-generation attention kernels pushing Blackwell tensor-core utilization."},
                {"id": "pagedattention-2023", "note": "Virtual-memory KV cache paging eliminating fragmentation and launching vLLM high-throughput serving."},
                {"id": "orca-2022", "note": "Iteration-level continuous batching now built into every production LLM serving engine."},
                {"id": "megatron-2019", "note": "Intra-layer tensor parallelism splitting giant Transformer matrix multiplies across NVLink GPUs."},
                {"id": "mooncake-2024", "note": "Disaggregated prefill/decode KV-cache-centric serving architecture for production scale."},
                {"id": "flashinfer-2025", "note": "Composable customizable attention kernel engine powering modern serving runtimes."},
                {"id": "webllm-2024", "note": "Compiled quantized LLMs directly to WebGPU for zero-server in-browser inference."},
            ],
        },
        "aie-agents": {
            "foundations": [
                {"id": "react-2022", "note": "Unified reasoning traces and tool actions into the Thought → Action → Observation agent loop."},
                {"id": "memgpt-2023", "note": "Reframed LLM context windows as an OS virtual-memory hierarchy paging state in and out."},
                {"id": "ovadia-2023", "note": "Empirical rule of thumb: use retrieval to inject new knowledge and fine-tuning to change behavior."},
                {"id": "measuringagents-2025", "note": "Field study of real production agents revealing simple bounded loops beat elaborate autonomy."},
                {"id": "harnessdisclose-2026", "note": "Showed harness design choices can swing agent benchmark rankings more than switching the underlying LLM."},
                {"id": "ctxsurvey-2025", "note": "Organized 1,400 works into the retrieve → process → manage framework of context engineering."},
                {"id": "harnesscar-2026", "note": "Named the three structural responsibilities of an agent harness: control, agency, and runtime."},
                {"id": "rlm-2025", "note": "Recursive Language Models letting a model inspect and decompose arbitrary-length context programmatically."},
            ],
            "systems": [
                {"id": "bm25-2009", "note": "Probabilistic lexical relevance ranking that still beats dense embeddings on exact identifiers and code."},
                {"id": "ragas-2023", "note": "Decomposed RAG quality into faithfulness, answer relevance, and context precision metrics."},
                {"id": "ares-2023", "note": "Applied prediction-powered inference to give statistically valid confidence intervals on RAG judges."},
                {"id": "tau-bench-2024", "note": "Introduced pass^k consistency testing to expose how agent reliability collapses over repeated runs."},
                {"id": "hal-2025", "note": "Standardized cost-normalized, harness-transparent agent evaluation across major benchmarks."},
                {"id": "annoterr-2026", "note": "Audited leading Text-to-SQL benchmarks showing annotation errors frequently reshuffle leaderboard winners."},
                {"id": "healthbench-2025", "note": "Physician-authored 48,562-rubric clinical evaluation setting the gold standard for domain-expert evals."},
            ],
            "production": [
                {"id": "rag-2020", "note": "Defined retrieval-augmented generation pairing nonparametric search indexes with generative models."},
                {"id": "dpr-2020", "note": "Dual-encoder dense passage retrieval launching modern vector search for QA and RAG."},
                {"id": "hnsw-2016", "note": "Hierarchical Navigable Small World graph index powering nearly every modern vector database."},
                {"id": "outlines-2023", "note": "Compiled regex and JSON schemas into zero-overhead FSM token masks guaranteeing structured output."},
                {"id": "toolformer-2023", "note": "Self-supervised tool-calling framework turning external API invocation into a native model skill."},
                {"id": "sweagent-2024", "note": "Proved purpose-built Agent-Computer Interfaces dramatically boost autonomous software engineering."},
                {"id": "swebench-2023", "note": "Real GitHub issues with unit-test verification — the benchmark driving modern coding agents."},
                {"id": "codeact-2024", "note": "Replaced brittle JSON tool schemas with executable Python actions inside a sandbox."},
                {"id": "searchr1-2025", "note": "Trained LLMs end-to-end with outcome RL to decide when and how to issue multi-turn search queries."},
                {"id": "swegym-2024", "note": "Built executable training environments and verifiers for reinforcement learning of coding agents."},
                {"id": "colpali-2024", "note": "Retrieved complex PDFs directly as page images with VLMs, bypassing brittle OCR pipelines."},
                {"id": "whisper-2022", "note": "Weakly supervised sequence-to-sequence speech recognition standardizing open ASR."},
                {"id": "moshi-2024", "note": "Full-duplex speech-to-speech foundation model achieving natural low-latency spoken dialogue."},
                {"id": "pi0-2024", "note": "Vision-language-action flow-matching model bringing generalist control to real robots."},
            ],
        },
    }),
}


# =============================================================================
# 4. TOPICS (THE MAP & GRAPH) — Philosophy & Three-Lens Map (128 topics)
# =============================================================================
TOPICS_PHILOSOPHY = {
    "intro": {
        "title": "The AI Atlas Map through Three Lenses",
        "subtitle": "View all 128 topics across the field not just by domain, but by mode of understanding: conceptual mental models (Foundations & Theory), mathematical & analytical foundations (Systems & Models), and runnable architectures & production systems (Agentic Production & Craft).",
        "quote": "Every domain on the map becomes twice as clear when you separate what builds intuition, what demands formal rigor, and what ships in production.",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Mental models & phenomena",
            "desc": "Conceptual framing, representation geometry, interpretability, UX trust, and product/architecture trade-offs.",
            "color": PILLAR_COLORS["foundations"],
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "Math, theory & evaluation",
            "desc": "Probability, optimization, learning theory, causality, alignment math, safety governance, and formal evaluation.",
            "color": PILLAR_COLORS["systems"],
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "Systems, harnesses & verticals",
            "desc": "Training/serving infrastructure, retrieval pipelines, agent harnesses, multimodal stacks, and deployed verticals.",
            "color": PILLAR_COLORS["production"],
        },
    ],
    "stages": _make_stages({
        "philosophy": {
            "foundations": [
                {"id": "interp", "note": "Opens the black box via circuits, superposition, and sparse features so internals make intuitive sense."},
                {"id": "icl", "note": "Explores how and why in-context learning and apparent capabilities emerge from next-token prediction."},
                {"id": "aiux", "note": "Mental models, streaming feedback, generative UI, and calibrated trust between humans and AI."},
                {"id": "eduai", "note": "Pedagogical scaffolding and cognitive-load principles turning chat models into effective tutors."},
            ],
            "systems": [
                {"id": "bench", "note": "Benchmark methodology, saturation, and contamination auditing so scores reflect real capability."},
                {"id": "judge", "note": "Axial error analysis, binary checks, and human-calibrated LLM-as-a-Judge evaluation rigor."},
                {"id": "agenteval", "note": "Multi-turn reliability, pass^k consistency, and cost-normalized evaluation for autonomous agents."},
                {"id": "governance", "note": "Risk frameworks, transparency auditing, IP, and regulatory compliance for deployed AI."},
                {"id": "privacy", "note": "Memorization audits, PII protection, differential privacy, and machine unlearning."},
                {"id": "causal", "note": "Structural causal DAGs, interventions, and counterfactuals beyond observational correlation."},
            ],
            "production": [
                {"id": "inject", "note": "Defending real tool-using applications against direct and indirect prompt injection."},
                {"id": "guard", "note": "Deploying input/output classifiers, constitutional filters, and policy gates in production."},
                {"id": "obs", "note": "End-to-end distributed tracing, span telemetry, and production regression monitoring."},
                {"id": "cost", "note": "Token unit economics, latency budgets, caching ROI, and model-lifecycle upgrades."},
            ],
        },
        "math": {
            "foundations": [
                {"id": "linalg", "note": "Vectors, subspaces, projections, and SVD — the geometric picture behind every representation."},
                {"id": "dimred", "note": "PCA, t-SNE, and UMAP making high-dimensional structure and manifolds visually inspectable."},
            ],
            "systems": [
                {"id": "mlmath", "note": "Probability distributions, Bayes' rule, entropy, and cross-entropy loss foundations."},
                {"id": "slt", "note": "PAC bounds, VC dimension, bias-variance, and modern double-descent generalization theory."},
                {"id": "bayesml", "note": "Graphical models, variational ELBO inference, and MCMC sampling under uncertainty."},
                {"id": "formalai", "note": "Formal theorem proving and machine-checked verification in Lean 4."},
            ],
            "production": [
                {"id": "autograd", "note": "Reverse-mode differentiation and dynamic computational graphs powering every neural framework."},
                {"id": "timeseries", "note": "Kalman filtering, state-space modeling, and foundation forecasting in real pipelines."},
            ],
        },
        "ml-rl": {
            "foundations": [
                {"id": "generalise", "note": "Train/val/test discipline, data leakage intuition, and honest model assessment."},
                {"id": "features", "note": "Feature engineering, data quality, and SHAP/LIME explainability for tabular models."},
                {"id": "rlbasics", "note": "Core mental model of agents, environments, MDPs, rewards, and value functions."},
                {"id": "clustering", "note": "Discovering latent structure via k-means, mixture models, EM, and density clustering."},
            ],
            "systems": [
                {"id": "linmodels", "note": "Ordinary least squares, generalized linear models, and L1/L2 regularization theory."},
                {"id": "kernelmethods", "note": "Maximum-margin SVMs, reproducing kernel Hilbert spaces, and Gaussian processes."},
                {"id": "bandits", "note": "Finite-time regret bounds, UCB, Thompson sampling, and Bayesian optimization."},
                {"id": "mlmodels", "note": "Trees, bagging, boosting, and classical decision boundaries across structured data."},
            ],
            "production": [
                {"id": "deeprl", "note": "Implementing DQN, PPO, actor-critic, and AlphaZero search in complex environments."},
                {"id": "datascienceai", "note": "Autonomous analytics and ML-engineering agents executing iterative Kaggle-grade experiments."},
                {"id": "simulations", "note": "Multi-agent behavioral, market, and user simulations grounded in rich persona models."},
            ],
        },
        "dl-gen": {
            "foundations": [
                {"id": "dlarchs", "note": "Inductive biases of MLPs, CNNs, RNNs, and residual highways across data modalities."},
                {"id": "embed", "note": "Meaning as geometry: dense vector spaces, cosine similarity, and Matryoshka representations."},
                {"id": "ssl", "note": "Learning transferable representations without labels through contrastive and masked objectives."},
                {"id": "ngram", "note": "Perplexity, smoothing, and statistical sequence intuition before neural language models."},
            ],
            "systems": [
                {"id": "optim", "note": "Gradient flow, normalization, learning-rate schedules, AdamW, Muon, and training stability."},
                {"id": "dltheory", "note": "Neural Tangent Kernels, μP scaling transfer, and feature-learning dynamics."},
                {"id": "gnn", "note": "Message passing, equivariance, and geometric deep learning on graphs and manifolds."},
                {"id": "genmodels", "note": "Unifying VAEs, GANs, score-based SDEs, and continuous flow matching mathematically."},
            ],
            "production": [
                {"id": "cvarchs", "note": "Deploying ViTs, detectors, SAM segmentation, and 3D Gaussian splatting in vision stacks."},
                {"id": "multimodal", "note": "Unified vision-language and native omni-modal architectures bridging pixels, audio, and text."},
                {"id": "genmedia", "note": "Shipping image and video generation and instruction-based editing pipelines in products."},
                {"id": "audiogen", "note": "Music synthesis, neural audio codecs, and 3D/spatial asset generation."},
                {"id": "avatars", "note": "Real-time portrait animation and audio-driven digital human video pipelines."},
                {"id": "genworlds", "note": "Interactive action-conditioned playable neural worlds and AI-native games."},
            ],
        },
        "llm-reason": {
            "foundations": [
                {"id": "seqmodel", "note": "How neural recurrence and soft attention bridged statistical n-grams to modern Transformers."},
                {"id": "attention", "note": "Self-attention, multi-head routing, and residual blocks — the core mental model of modern AI."},
                {"id": "pretrainft", "note": "The paradigm shift from task-specific models to general pretraining plus lightweight adaptation."},
                {"id": "nlpclassic", "note": "Linguistic structure, tagging, parsing, and lexical IR foundations still echoed in LLM stacks."},
                {"id": "models", "note": "Navigating frontier APIs, open-weight families, and self-hosting trade-offs clearly."},
                {"id": "adapt", "note": "Strategic decision tree: when to prompt, when to retrieve (RAG), and when to fine-tune."},
            ],
            "systems": [
                {"id": "scaling", "note": "Power-law scaling curves, Chinchilla compute optimality, and inference-optimal budgets."},
                {"id": "pref", "note": "Mathematical foundations of reward modeling, RLHF, DPO, and preference optimization."},
                {"id": "rlreason", "note": "Verifiable-reward RL (GRPO, RLVR) and test-time compute scaling for multi-step reasoning."},
                {"id": "hybrid", "note": "Linear attention, selective state spaces (Mamba), and sub-quadratic sequence theory."},
                {"id": "difflm", "note": "Discrete and block-cached diffusion language models challenging autoregressive decoding."},
                {"id": "continual", "note": "Test-time training, fast weights, and continual learning without catastrophic forgetting."},
            ],
            "production": [
                {"id": "tokenize", "note": "Byte-level BPE, vocabulary sizing, fertility, and multilingual tokenization engineering."},
                {"id": "pdata", "note": "Web-scale filtering, deduplication, curriculum mixing, and synthetic pretraining pipelines."},
                {"id": "blockparts", "note": "Implementing RMSNorm, SwiGLU, GQA, and Multi-Head Latent Attention (MLA) blocks."},
                {"id": "position", "note": "RoPE scaling, YaRN, and context-window extension techniques in practice."},
                {"id": "moe", "note": "Sparse Mixture-of-Experts routing, load balancing, and capacity engineering."},
                {"id": "baserun", "note": "Executing an end-to-end pretraining run: data, checkpoints, loss spikes, and ablations."},
                {"id": "sft", "note": "Curating instruction datasets and supervised fine-tuning workflows."},
                {"id": "peft", "note": "LoRA, QLoRA, and parameter-efficient adapter training on constrained GPUs."},
                {"id": "distil", "note": "Distilling frontier teachers into fast, specialized small models on-policy."},
                {"id": "agenticrl", "note": "Training models directly inside live code, tool, and multi-turn RL environments."},
                {"id": "nlptasks", "note": "Production extraction, QA, classification, and translation pipelines."},
            ],
        },
        "systems": {
            "foundations": [
                {"id": "gpuperf", "note": "Hardware rooflines, arithmetic intensity, and why prefill is compute-bound while decode is memory-bound."},
                {"id": "kvmem", "note": "Back-of-the-envelope VRAM and KV-cache memory math governing max batch size and context."},
            ],
            "systems": [
                {"id": "quant", "note": "FP8, INT8, INT4/NF4 quantization theory, activation outliers, and accuracy-speed trade-offs."},
                {"id": "decode", "note": "Temperature, top-p sampling, constrained grammar decoding, and exact speculative verification."},
            ],
            "production": [
                {"id": "kernels", "note": "Writing SRAM-tiled FlashAttention, fused Triton ops, and hardware-aware CUDA kernels."},
                {"id": "dist", "note": "ZeRO/FSDP, tensor/pipeline/context parallelism, and FP8 multi-node cluster training."},
                {"id": "serve", "note": "PagedAttention, continuous batching, prefix caching, and disaggregated serving engines."},
                {"id": "local", "note": "Quantized local, mobile, and WebGPU in-browser LLM deployments."},
            ],
        },
        "aie-agents": {
            "foundations": [
                {"id": "r-prompt", "note": "Rung 1: structuring instructions, examples, and reasoning elicitation cleanly."},
                {"id": "r-context", "note": "Rung 2: curating, compressing, and isolating the information inside the active window."},
                {"id": "r-harness", "note": "Rung 3: wrapping models in tool contracts, verification gates, and runtime budgets."},
                {"id": "r-loop", "note": "Rung 4: designing iterative generate-check-revise loops with clear stopping criteria."},
                {"id": "r-graph", "note": "Rung 5: modeling multi-step agent state and handoffs as explicit typed graphs."},
                {"id": "planning", "note": "Comparing upfront plans, ReWOO decoupling, and tree-search deliberation in agents."},
                {"id": "worldmodels", "note": "Physical-world simulation and vision-language-action grounding for embodied intelligence."},
            ],
            "systems": [
                {"id": "rageval", "note": "Measuring retrieval recall, faithfulness, and context relevance with domain-specific golden sets."},
                {"id": "codeeval", "note": "Verifiable repo-level evaluation harnesses (SWE-bench Pro, Terminal-Bench) for coding agents."},
                {"id": "autoresearch", "note": "Closed-loop hypothesis generation, experimental verification, and open-ended automated discovery."},
                {"id": "agentecon", "note": "Mechanism design, trust, and market dynamics for autonomous economic agents."},
            ],
            "production": [
                {"id": "l-sdd-skills", "note": "Building software with AI via specs, ADRs, and progressive-disclosure SKILL.md playbooks (mattpocock/skills, Superpowers)."},
                {"id": "l-ai-stacks", "note": "AI-native TypeScript/Python stacks & Code Mode (@tanstack/ai, Vercel AI SDK) where LLMs execute typed code in sandboxes."},
                {"id": "l-ade-worktrees", "note": "Supervising parallel coding agents in isolated git worktrees with Agent Development Environments like Orca."},
                {"id": "apilayer", "note": "Structured JSON outputs, schema validation, and reliable tool/function calling."},
                {"id": "gateway", "note": "Multi-model routing, semantic caching, fallbacks, and rate-limit gateways."},
                {"id": "retrieval", "note": "Hybrid BM25 + dense search, rerankers, and late-interaction ColBERT retrieval."},
                {"id": "ingest", "note": "Document chunking, metadata enrichment, and HNSW vector database operations."},
                {"id": "rag", "note": "End-to-end grounded generation pipelines with citations and retrieval diagnostics."},
                {"id": "agenticrag", "note": "Query rewriting, iterative search loops, and RAG-vs-long-context routing."},
                {"id": "graphrag", "note": "Entity-relationship knowledge graphs for corpus-wide multi-hop synthesis."},
                {"id": "docai", "note": "Multimodal PDF, table, chart, and visual-document parsing pipelines."},
                {"id": "text2sql", "note": "Schema linking, semantic layers, and verified SQL generation over enterprise warehouses."},
                {"id": "agents", "note": "Core tool-use execution loops, error recovery, and action orchestration."},
                {"id": "memory", "note": "Episodic, semantic, and file-backed cross-session memory architectures."},
                {"id": "protocols", "note": "Open interoperability via Model Context Protocol (MCP), A2A, and Agent Skills."},
                {"id": "frameworks", "note": "Choosing lightweight custom loops vs SDKs (OpenAI Agents, LangGraph, Claude Agent SDK)."},
                {"id": "workflows", "note": "Durable execution, checkpointing, human-in-the-loop approvals, and retries."},
                {"id": "sandboxes", "note": "Isolated microVMs, code-execution containers, and granular tool permissions."},
                {"id": "coding", "note": "Autonomous repository-editing harnesses, shell tools, and test-driven coding agents."},
                {"id": "computeruse", "note": "Multimodal GUI grounding and desktop OS automation agents."},
                {"id": "browseragents", "note": "Live-web Playwright + DOM + vision browsing automation harnesses."},
                {"id": "multiagent", "note": "Orchestrator-worker, subagent delegation, and specialized role topologies."},
                {"id": "deepresearch", "note": "Multi-hop web/corpus investigation and long-form citation-backed synthesis agents."},
                {"id": "asr", "note": "Streaming speech-to-text, diarization, and multilingual audio transcription."},
                {"id": "tts", "note": "Low-latency neural voice synthesis, cloning, and expressive prosody."},
                {"id": "voiceagents", "note": "Cascaded WebRTC voice pipelines balancing VAD, barge-in, and sub-second latency."},
                {"id": "s2s", "note": "Native full-duplex speech-to-speech audio dialogue architectures."},
                {"id": "visionapps", "note": "Shipping VLM-powered image, screen, and video understanding products."},
                {"id": "flywheels", "note": "Turning user edits, overrides, and traces into continuous model and prompt improvements."},
                {"id": "appbuilders", "note": "Prompt-to-app and full-stack live-preview software generation environments."},
                {"id": "devopsagents", "note": "Automated code review, test generation, incident triage, and SRE cloud agents."},
                {"id": "personalagents", "note": "Always-on ambient OS, mobile, and personal productivity assistants."},
                {"id": "recsysllm", "note": "Generative retrieval, semantic IDs, and conversational search & commerce."},
                {"id": "supportagents", "note": "Policy-adherent customer support agents with tool integration and escalation."},
                {"id": "workplaceai", "note": "Enterprise knowledge search, copilots, and permission-aware workspaces."},
                {"id": "bizauto", "note": "Back-office, finance, sales, and ERP workflow automation agents."},
                {"id": "healthai", "note": "Clinical decision support, diagnostic dialogue, and physician-graded medical AI."},
                {"id": "legalai", "note": "Contract review, citation-verified legal research, and compliance workflows."},
                {"id": "secopsai", "note": "Autonomous SOC triage, vulnerability discovery, and defensive security agents."},
                {"id": "bioscienceai", "note": "Protein folding, chemistry tool-agents, and automated lab-discovery pipelines."},
                {"id": "roboticsapps", "note": "Embodied manipulation, VLA policies, and spatial/XR assistants."},
                {"id": "evolvingapps", "note": "Self-evolving harnesses and continual-memory software that adapts after deployment."},
            ],
        },
    }),
}


# =============================================================================
# 5. PIONEERS — Philosophy & Three-Lens Lineage (all 61 pioneers)
# =============================================================================
PIONEERS_PHILOSOPHY = {
    "intro": {
        "title": "Pioneers through Three Lenses",
        "subtitle": "Every breakthrough in AI needed three kinds of builders: conceptual visionaries and great explainers (Foundations & Theory), mathematical and theoretical architects (Systems & Models), and systems, hardware, and product builders (Agentic Production & Craft).",
        "quote": "Behind every paradigm shift stands a triad: someone who imagined what was possible, someone who proved why it works, and someone who made it real.",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Visionaries & explainers",
            "desc": "Thinkers who reframed what intelligence means, uncovered internal phenomena, and taught the field how to see clearly.",
            "color": PILLAR_COLORS["foundations"],
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "Theorists & mathematicians",
            "desc": "Founders of information theory, statistical learning, causality, optimization, diffusion math, and scaling laws.",
            "color": PILLAR_COLORS["systems"],
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "Architects & systems builders",
            "desc": "Engineers and creators behind landmark architectures, GPU kernels, serving engines, open models, and agent stacks.",
            "color": PILLAR_COLORS["production"],
        },
    ],
    "stages": _make_stages({
        "philosophy": {
            "foundations": [
                {"id": "turing", "note": "Framed computability and the operational question of machine intelligence in 1950."},
                {"id": "chris-olah", "note": "Pioneered Distill visual explanations, Transformer Circuits, superposition, and sparse autoencoders."},
                {"id": "weng", "note": "Synthesized sprawling research frontiers into lucid conceptual surveys read across every lab."},
            ],
            "systems": [
                {"id": "pearl", "note": "Built Bayesian networks and formal causal do-calculus separating correlation from intervention."},
                {"id": "christiano", "note": "Formalized deep RL from human preferences (RLHF) and scalable oversight for alignment."},
                {"id": "percy-liang", "note": "Anchored foundation-model transparency, HELM holistic evaluation, and Stanford CS336."},
                {"id": "carlini", "note": "Brought adversarial security rigor to ML robustness, data extraction, and attack evaluation."},
            ],
            "production": [
                {"id": "husain-shankar", "note": "Turned abstract AI evaluation into practical error analysis and calibrated production judges."},
                {"id": "willison", "note": "Defined the prompt-injection security lexicon ('lethal trifecta') while shipping open LLM tools."},
            ],
        },
        "math": {
            "foundations": [
                {"id": "hastie-tibshirani", "note": "Gave generations statistical intuition through ISLR, ESL, GAMs, and Lasso regularization."},
            ],
            "systems": [
                {"id": "shannon", "note": "Created information theory, entropy, and cross-entropy — the mathematical bedrock of every loss."},
                {"id": "vapnik", "note": "Founded statistical learning theory, VC dimension, and Support Vector Machines."},
                {"id": "valiant", "note": "Established PAC learning and computational learning theory linking samples to compute."},
                {"id": "jordan", "note": "Unified probabilistic graphical models, variational inference, and modern statistical ML."},
                {"id": "bishop", "note": "Defined probabilistic pattern recognition and modern deep learning through PRML and Deep Learning."},
                {"id": "murphy", "note": "Synthesized the entire probabilistic ML landscape into the definitive two-volume PML reference."},
                {"id": "blei", "note": "Developed Latent Dirichlet Allocation and scalable variational inference for latent-variable models."},
                {"id": "scholkopf", "note": "Bridged kernel methods, Kernel PCA, and formal causal representation learning."},
            ],
            "production": [
                {"id": "sparck-jones", "note": "Invented Inverse Document Frequency (IDF), anchoring practical search and retrieval for decades."},
            ],
        },
        "ml-rl": {
            "foundations": [
                {"id": "sutton-barto", "note": "Created the conceptual language of reinforcement learning: TD learning, value functions, and policy gradients."},
                {"id": "breiman", "note": "Championed algorithmic prediction culture while inventing CART, bagging, and Random Forests."},
            ],
            "systems": [
                {"id": "friedman", "note": "Formulated Gradient Boosting Machines and co-authored The Elements of Statistical Learning."},
                {"id": "schulman", "note": "Derived TRPO and PPO and led RLHF alignment turning base models into ChatGPT."},
            ],
            "production": [
                {"id": "tianqi-chen", "note": "Engineered XGBoost, TVM, and MLC-LLM — uniting tabular dominance with ML compiler systems."},
                {"id": "silver", "note": "Built DQN, AlphaGo, and AlphaZero, proving deep RL plus tree search conquers grandmaster games."},
                {"id": "sergey-levine", "note": "Pushed deep RL into real-world physical robotics from SAC and CS285 to RT-2 and π0."},
            ],
        },
        "dl-gen": {
            "foundations": [
                {"id": "rosenblatt", "note": "Built the Perceptron — the original intuitive leap from biological neurons to trainable machines."},
                {"id": "hinton", "note": "Championed distributed representations, backpropagation, dropout, t-SNE, and knowledge distillation."},
                {"id": "lecun", "note": "Pioneered convolutional vision (LeNet), energy-based intuition, and JEPA world representations."},
                {"id": "feifei-li", "note": "Saw that data scale unlocks vision — creating ImageNet, CS231n, and spatial intelligence."},
            ],
            "systems": [
                {"id": "bengio", "note": "Co-created neural language models, attention, GANs, and the foundational Deep Learning textbook."},
                {"id": "hochreiter-schmidhuber", "note": "Diagnosed vanishing gradients mathematically and engineered Long Short-Term Memory (LSTM)."},
                {"id": "goodfellow", "note": "Invented Generative Adversarial Networks, adversarial examples, and co-authored Deep Learning."},
                {"id": "kingma", "note": "Derived Variational Autoencoders (reparameterization trick) and the Adam optimizer."},
                {"id": "bronstein", "note": "Unified CNNs, GNNs, and Transformers under the mathematical symmetry frame of Geometric Deep Learning."},
                {"id": "song-ho", "note": "Connected DDPM denoising and score-based SDEs into modern continuous diffusion theory."},
            ],
            "production": [
                {"id": "kaiming-he", "note": "Designed ResNet, Mask R-CNN, MoCo, and MAE — architectural staples across vision and LLMs."},
                {"id": "dosovitskiy", "note": "Brought pure patch-based Vision Transformers (ViT) to large-scale image recognition."},
            ],
        },
        "llm-reason": {
            "foundations": [
                {"id": "jurafsky-manning", "note": "Bridged linguistics and deep NLP through SLP3, GloVe, and Stanford CS224N."},
                {"id": "karpathy", "note": "Taught the world deep learning and LLMs from first principles via CS231n, Zero to Hero, and llm.c."},
                {"id": "sutskever", "note": "Saw the unifying power of scale across AlexNet, seq2seq, scaling laws, and the GPT lineage."},
                {"id": "jason-wei", "note": "Uncovered Chain-of-Thought prompting, FLAN instruction tuning, and emergent LLM behaviors."},
            ],
            "systems": [
                {"id": "kaplan-hoffmann", "note": "Established neural scaling laws and Chinchilla compute-optimal training ratios."},
                {"id": "albert-gu", "note": "Formulated S4 and Mamba selective state-space models challenging quadratic attention."},
                {"id": "edward-hu", "note": "Created LoRA low-rank adaptation and μTransfer zero-shot hyperparameter scaling."},
            ],
            "production": [
                {"id": "mikolov", "note": "Built RNN language models and word2vec, making dense word embeddings practical at scale."},
                {"id": "bahdanau", "note": "Implemented neural attention for seq2seq translation, sparking the attention revolution."},
                {"id": "vaswani-shazeer", "note": "Engineered the Transformer, Sparse MoE, MQA, and SwiGLU — the backbone of modern LLMs."},
                {"id": "devlin", "note": "Built BERT and masked language modeling, transforming NLP retrieval and representation stacks."},
                {"id": "radford", "note": "Shipped GPT-1/2/3, CLIP, and Whisper — setting the template for autoregressive, vision, and speech models."},
                {"id": "deepseek", "note": "Delivered MLA, DeepSeekMoE, GRPO, DeepSeek-R1, and Engram in frontier open-weight releases."},
            ],
        },
        "systems": {
            "foundations": [
                {"id": "raschka", "note": "Demystified LLM and reasoning-model engineering through transparent from-scratch books and benchmarks."},
            ],
            "systems": [
                {"id": "tri-dao", "note": "Turned GPU SRAM memory hierarchy math into FlashAttention 1–4 and Mamba-2 kernels."},
            ],
            "production": [
                {"id": "woosuk-kwon", "note": "Created PagedAttention and vLLM, turning KV-cache virtual memory into the serving standard."},
            ],
        },
        "aie-agents": {
            "foundations": [
                {"id": "chip-huyen", "note": "Articulated the systems architecture of ML and AI Engineering through landmark books and essays."},
                {"id": "shunyu-yao", "note": "Coined ReAct and Tree of Thoughts while creating SWE-bench and τ-bench agent benchmarks."},
            ],
            "systems": [
                {"id": "omar-khattab", "note": "Formalized ColBERT late interaction, DSPy programmatic optimization, and Recursive Language Models."},
            ],
            "production": [
                {"id": "patrick-lewis", "note": "Co-created Retrieval-Augmented Generation (RAG) and Dense Passage Retrieval."},
                {"id": "anthropic-eng", "note": "Authored Model Context Protocol (MCP) and canonical blueprints for context and agent harnesses."},
                {"id": "boris-cherny", "note": "Architected Claude Code, pioneering practical terminal coding-agent harnesses and loops."},
                {"id": "harrison-chase", "note": "Built LangChain and LangGraph, popularizing stateful graph engineering for production agents."},
            ],
        },
    }),
}


# =============================================================================
# Helper utilities for deterministic 100% coverage across all items
# =============================================================================
def extract_lens_map(philosophy_dict):
    """Return {item_id: pillar_id} for all curated items in a philosophy dict."""
    out = {}
    for st in philosophy_dict["stages"]:
        for pid in ("foundations", "systems", "build", "production"):
            for item in st["triad"].get(pid, []):
                out.setdefault(item["id"], pid)
    return out


# Deterministic paper-lens classifier for papers not explicitly listed in PAPERS_PHILOSOPHY
_INTUITION_KEYWORDS = (
    "survey", "landscape", "guide", "primer", "review", "understanding", "why ", "how ",
    "emergent", "mirage", "interpret", "circuit", "superposition", "monosemantic",
    "biology", "induction", "lost in the middle", "context rot", "mental", "illusion",
    "human-ai", "trust", "explain", "shap", "lime", "visualiz", "double descent",
    "culture", "debt", "harm", "faking", "proactive", "thought", "react", "memgpt",
    "personas", "simulations", "vibe coding", "flatten", "harness", "measuring agents",
)
_RIGOR_KEYWORDS = (
    "theory", "theorem", "proof", "prover", "bound", "formal", "mathematical", "pac ",
    "vc ", "convex", "bayes", "variational", "mcmc", "markov", "entropy", "information",
    "scaling law", "compute-optimal", "chinchilla", "neural tangent", "ntk", "μp", "mup",
    "sde", "ode", "flow matching", "score", "diffusion", "causal", "do-calculus",
    "regret", "bandit", "calibration", "unlearning", "privacy", "safety", "alignment",
    "preference", "rlhf", "dpo", "grpo", "ppo", "reinforce", "policy", "advantage",
    "optimization", "optimizer", "adam", "muon", "norm", "rope", "rotary", "state space",
    "ssm", "mamba", "linear attention", "quantization", "outlier", "speculative",
    "eval", "bench", "judge", "validator", "audit", "contamination", "annotation",
    "reliability", "horizon", "transparency", "pass^", "hallucination", "guard",
    "injection", "attack", "jailbreak", "red team", "adversarial", "verif", "lean",
)
_RIGOR_TOPICS = {
    "mlmath", "slt", "linmodels", "kernelmethods", "bayesml", "bandits", "causal",
    "optim", "dltheory", "gnn", "genmodels", "scaling", "pref", "rlreason", "hybrid",
    "quant", "decode", "bench", "judge", "agenteval", "governance", "privacy",
    "rageval", "codeeval", "formalai", "difflm", "continual", "autoresearch", "agentecon",
}
_INTUITION_TOPICS = {
    "linalg", "dimred", "generalise", "features", "rlbasics", "clustering", "dlarchs",
    "embed", "ssl", "ngram", "seqmodel", "attention", "pretrainft", "nlpclassic",
    "gpuperf", "kvmem", "interp", "icl", "r-prompt", "r-context", "r-harness",
    "r-loop", "r-graph", "planning", "aiux", "eduai", "models", "adapt", "worldmodels",
}


def classify_paper_lens(paper_key, paper_obj, home_topic_id, curated_map):
    """Return 'foundations', 'systems', or 'production' for any paper."""
    if paper_key in curated_map:
        return curated_map[paper_key]
    text = (paper_obj.get("t", "") + " " + paper_obj.get("w", "")).lower()
    if any(kw in text for kw in _INTUITION_KEYWORDS):
        return "foundations"
    if any(kw in text for kw in _RIGOR_KEYWORDS):
        return "systems"
    if home_topic_id in _INTUITION_TOPICS:
        return "foundations"
    if home_topic_id in _RIGOR_TOPICS:
        return "systems"
    return "production"
