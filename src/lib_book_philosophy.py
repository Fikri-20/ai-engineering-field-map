"""Philosophy of the Field & Reading Lenses (Foundations & Theory · Systems & Models · Agentic Production & Craft).

Organizes the library into a 7-stage conceptual progression — starting with the
philosophy and science of AI, then climbing from mathematical foundations to
production AI engineering and agentic systems — viewing every layer through
three complementary lenses: Foundations & Theory, Systems & Models, and Agentic Production & Craft.

Validated by src/build_map.py against all book IDs and domain IDs.
"""

BOOK_PHILOSOPHY = {
    "intro": {
        "title": "Philosophy of the Field & Reading Lenses",
        "subtitle": "Start with why machines learn, then climb the seven layers of AI engineering through three complementary lenses: Foundations & Theory, Systems & Models, and Agentic Production & Craft.",
        "quote": "Mastery comes from seeing every layer three ways: why it holds in theory (Foundations & Theory), how models and GPUs compute it (Systems & Models), and how it ships reliably in production (Agentic Production & Craft).",
    },
    "pillars": [
        {
            "id": "foundations",
            "name": "Foundations & Theory",
            "short": "Math, science & mental models",
            "desc": "Conceptual clarity, statistical learning theory, causality, alignment science, and mathematical foundations.",
            "color": "#f59e0b",
        },
        {
            "id": "systems",
            "name": "Systems & Models",
            "short": "Architectures, training & GPU serving",
            "desc": "Formal derivations, model internals, post-training, RLVR reasoning, scaling physics, and inference systems.",
            "color": "#2a78d6",
        },
        {
            "id": "production",
            "name": "Agentic Production & Craft",
            "short": "RAG, harnesses, evals & shipping",
            "desc": "Runnable from-scratch builds, context/harness playbooks, evals, security, and solo-founder production AI systems.",
            "color": "#1baf7a",
        },
    ],
    "stages": [
        {
            "id": "philosophy",
            "num": 1,
            "badge": "Start Here",
            "title": "Philosophy & Science of the Field",
            "dom": "x",
            "question": "What does it mean for a machine to learn, reason, and align with human intent — and where are the limits?",
            "thesis": (
                "Before touching an equation or a PyTorch tensor, ground yourself in what learning systems actually compute, "
                "where statistical correlation breaks down, and why specifying human goals is the hardest problem in AI. "
                "This stage builds scientific judgment so you can separate genuine capability from benchmark theater and hype."
            ),
            "next_bridge": "Once you know what learning, causality, and alignment demand conceptually, you are ready for the mathematical language that makes them precise.",
            "triad": {
                "foundations": [
                    {"id": "ananthaswamy", "note": "Tells the human and conceptual story behind perceptrons, Bayes, kernels, and backprop so every later equation feels motivated."},
                    {"id": "mitchell-ai", "note": "Draws the line between statistical pattern matching and genuine human-like understanding across vision, language, and analogy."},
                    {"id": "christian", "note": "Traces how reward misspecification, bias, and uncertainty turn alignment into a deep scientific problem rather than a policy footnote."},
                    {"id": "snakeoil", "note": "Sharpens your skepticism about predictive claims, data leakage, and broken benchmarks before you trust any reported metric."},
                    {"id": "pearl-why", "note": "Introduces the Ladder of Causation to show why passive curve-fitting cannot answer interventional or counterfactual questions."},
                    {"id": "russell-hc", "note": "Reframes AI around preference uncertainty and human deference instead of optimizing brittle, fixed objectives."},
                    {"id": "susskind-howthink", "note": "Asks what AI does to professional expertise and institutions before any technical claim about capability."},
                    {"id": "kearns-roth", "note": "Shows fairness and privacy as algorithms with trade-offs, the ethical vocabulary the later safety books assume."},
                ],
                "systems": [
                    {"id": "hendrycks", "note": "Organizes robustness, monitoring, alignment, and systemic AI risk into a unified technical safety vocabulary."},
                    {"id": "atlas", "note": "Maps capabilities, threat models, interpretability, and governance evaluations into a continuously updated safety reference."},
                    {"id": "ppa", "note": "Interrogates what prediction is actually for, exposing how benchmark culture, feedback loops, and causality govern real ML."},
                    {"id": "dwork-roth", "note": "Gives privacy its formal definition and composition theorems, so governance talk has a unit to argue about."},
                    {"id": "prediction-machines", "note": "Explains AI as a fall in the price of prediction, the economic frame behind adoption decisions."},
                ],
                "production": [
                    {"id": "molnar", "note": "Turns philosophical questions about model explanations into concrete SHAP, partial-dependence, and permutation audits on real models."},
                    {"id": "arena-mechinterp", "note": "Puts safety and understanding directly into code through test-driven TransformerLens, SAE, and AI-control labs."},
                ],
            },
        },
        {
            "id": "math",
            "num": 2,
            "badge": "The Math View",
            "title": "Mathematical Foundations",
            "dom": "ml",
            "question": "How do linear spaces, probability distributions, information, and gradients turn data into learnable functions?",
            "thesis": (
                "Every modern AI system rests on four mathematical pillars: linear algebra for representations, calculus for learning signals, "
                "probability and information theory for losses, and optimization for fitting parameters. "
                "Seeing these tools geometrically, formally, and through tensor code removes the mystique from every paper that follows."
            ),
            "next_bridge": "With vectors, probabilities, entropy, and gradients fluent, you can build and analyze your first statistical and reinforcement learning models.",
            "triad": {
                "foundations": [
                    {"id": "strang", "note": "Builds lasting geometric intuition for matrices, subspaces, eigenvalues, and the SVD before abstract proofs."},
                    {"id": "blitzstein", "note": "Teaches probability through conditioning and stories so expectations, Bayes' rule, and joint distributions become second nature."},
                    {"id": "tpil4", "note": "The Lean 4 tutorial: dependent types and tactics before any proof is formalised."},
                    {"id": "math-in-lean", "note": "Formalises real mathematics in Mathlib, turning proof engineering into a daily exercise."},
                ],
                "systems": [
                    {"id": "mml", "note": "Consolidates linear algebra, vector calculus, probability, and continuous optimization in the exact notation ML textbooks use."},
                    {"id": "axler", "note": "Rebuilds linear algebra from vector spaces and linear maps up, giving proof-level precision behind matrix operations."},
                    {"id": "mackay", "note": "Unites entropy, coding theory, and Bayesian inference to prove why cross-entropy measures learning in bits."},
                    {"id": "boyd", "note": "Establishes the formal vocabulary of convexity, duality, and descent methods borrowed by every modern optimizer paper."},
                ],
                "production": [
                    {"id": "alice", "note": "Translates derivatives, tensors, and autodiff directly into composable differentiable programming blocks."},
                    {"id": "tensor-puzzles", "note": "Drills broadcasting, strides, and vectorized indexing in 21 PyTorch challenges so shape bugs stop slowing you down."},
                ],
            },
        },
        {
            "id": "ml-rl",
            "num": 3,
            "badge": "Learning & Agency",
            "title": "Classical ML & Reinforcement Learning",
            "dom": "ml",
            "question": "How do algorithms generalize from finite samples — and how do agents learn to act from sparse rewards?",
            "thesis": (
                "Before neural networks, classical machine learning established the core rules of generalization, bias–variance trade-offs, "
                "honest validation, and strong tabular baselines that still beat LLMs on structured data. "
                "Alongside it, reinforcement learning supplies the exact Markov decision and policy-gradient framework powering RLHF, RLVR, and modern agents."
            ),
            "next_bridge": "When hand-engineered features hit their ceiling on images, audio, and language, deep representation learning takes over.",
            "triad": {
                "foundations": [
                    {"id": "islr", "note": "Delivers the clearest intuition for regression, classification, trees, and resampling before heavy graduate derivations."},
                    {"id": "burkov-ml", "note": "Compresses the entire landscape of classical models, regularization, and evaluation into one high-clarity mental map."},
                    {"id": "suttonbarto", "note": "Builds the foundational mental model of MDPs, value functions, temporal differences, and policy gradients."},
                    {"id": "aima", "note": "Frames search, planning, uncertainty, and learning under the classical intelligent-agent definition that modern AI inherited."},
                    {"id": "shoham-mas", "note": "The multiagent textbook: protocols, auctions and social choice as formal objects."},
                ],
                "systems": [
                    {"id": "esl", "note": "Provides the full statistical derivations behind linear methods, trees, boosting, random forests, and model assessment."},
                    {"id": "prml", "note": "Grounds classical ML, kernels, and graphical models in rigorous Bayesian decision theory and inference."},
                    {"id": "pml1", "note": "Unifies classical supervised, unsupervised, and neural models under a single modern probabilistic framework."},
                    {"id": "pml2", "note": "Extends probabilistic ML to variational inference, bandits, decision-making under uncertainty, and formal causality."},
                    {"id": "uml", "note": "Proves what generalization guarantees actually say through PAC learning, VC dimension, and sample complexity."},
                    {"id": "zhao-rl", "note": "Derives Bellman equations and policy gradients with step-by-step mathematical clarity."},
                    {"id": "murphy-rl", "note": "Synthesizes classical value and policy methods directly into modern deep and LLM-era reinforcement learning."},
                    {"id": "bandit-book-cup", "note": "Regret bounds and the algorithms that attain them, behind every exploration heuristic."},
                    {"id": "nisan-agt", "note": "The algorithmic side of game theory: equilibria, auctions and mechanism design."},
                    {"id": "thrun-probrob", "note": "Recursive state estimation for robots, the Bayes-filter stack under embodied agents."},
                    {"id": "chen-liu-lifelong", "note": "A taxonomy of continual-learning methods and why their numbers are hard to compare."},
                ],
                "production": [
                    {"id": "geron", "note": "Walks through end-to-end scikit-learn and PyTorch pipelines with disciplined train/validation/test habits on real datasets."},
                    {"id": "raschka-ml", "note": "Implements classical algorithms from scratch in Python before wrapping them in scikit-learn and PyTorch."},
                    {"id": "lerobot-repo", "note": "Brings sequential control and policy learning into runnable PyTorch robotics and vision-language-action tutorials."},
                    {"id": "morales-gdrl", "note": "Builds DQN, A2C, DDPG and PPO in NumPy and again in PyTorch, one algorithm at a time."},
                    {"id": "lynch-park", "note": "Configuration space, kinematics and control: the mechanics a robot policy commands."},
                ],
            },
        },
        {
            "id": "dl-gen",
            "num": 4,
            "badge": "Representations",
            "title": "Deep Learning & Generative Models",
            "dom": "dl",
            "question": "How do stacked differentiable layers learn features from raw data — and sample new worlds from noise?",
            "thesis": (
                "Deep learning replaces manual feature design with end-to-end credit assignment via backpropagation across residual, "
                "convolutional, and attention architectures. "
                "Generative modeling pushes that machinery from classification to synthesis, unifying VAEs, flows, and diffusion across vision and multimodal data."
            ),
            "next_bridge": "Once backpropagation, residual architectures, and self-attention click, you are ready to scale sequence modeling to language and reasoning.",
            "triad": {
                "foundations": [
                    {"id": "nielsen", "note": "Derives gradient descent and backpropagation four patient ways until credit assignment across layers feels obvious."},
                    {"id": "lbdl", "note": "Distills every modern deep-learning layer, residual block, and attention mechanism into a crisp, visual pocket guide."},
                    {"id": "udl", "note": "Pairs the clearest architectural diagrams in print with intuitive explanations of double descent, Transformers, and diffusion."},
                    {"id": "foster", "note": "Builds mental models for VAEs, GANs, flows, and diffusion one generative family at a time."},
                    {"id": "math-dl", "note": "Approximation theory, expressivity and neural tangent kernels for readers who want the analysis."},
                ],
                "systems": [
                    {"id": "goodfellow", "note": "Remains the foundational treatment of computational-graph backprop, regularization, and why deep optimization is hard."},
                    {"id": "bishop", "note": "Revisits deep architectures, Transformers, and generative models through a principled probability-first lens."},
                    {"id": "pdlt", "note": "Applies theoretical physics to derive why initialization scale and width-to-depth ratios govern signal propagation."},
                    {"id": "podm", "note": "Unifies variational, score-based, flow-based, and discrete diffusion under a single rigorous mathematical derivation."},
                    {"id": "fmdm", "note": "Develops ODEs, SDEs, score matching, and flow matching into the clean mathematical backbone of modern generators."},
                    {"id": "focv", "note": "Connects image formation, convolutional inductive biases, self-supervised representations, and vision-language geometry."},
                    {"id": "szeliski-cv", "note": "The stable survey of vision from image formation to 3D reconstruction, around the deep-learning chapters."},
                    {"id": "ssl-cookbook", "note": "A taxonomy of self-supervised objectives, augmentations and evaluation protocols."},
                ],
                "production": [
                    {"id": "fastbook", "note": "Trains strong models top-down in chapter one, then rebuilds SGD, CNNs, and ResNets from scratch in PyTorch."},
                    {"id": "chollet", "note": "Teaches the universal deep-learning workflow from overfitting diagnostics to working vision and language models."},
                    {"id": "d2l", "note": "Turns core architectures, Muon optimization, diffusion, and flow matching into runnable multi-framework notebooks."},
                    {"id": "labml-ann", "note": "Places clean PyTorch implementations of Transformers, RoPE, AdamW, and DDPM side by side with their paper equations."},
                    {"id": "ann-diff", "note": "Translates the DDPM paper equation by equation into ~300 lines of readable, runnable PyTorch."},
                    {"id": "hogai", "note": "Shows how to run, adapt, and LoRA-tune real text, image, and audio generative models with open libraries."},
                    {"id": "hf-diff-tut", "note": "Walks through hands-on diffusion notebooks from scratch sampling and guidance to controllable Stable Diffusion."},
                    {"id": "pcg-book", "note": "Generation of levels, worlds and narrative as a set of search and grammar methods."},
                    {"id": "yannakakis-games", "note": "Playing, generating and modelling players, with LLM players added in the second edition."},
                    {"id": "bischof-yee", "note": "A recommender built end to end in JAX, including the evaluation that decides whether it ships."},
                ],
            },
        },
        {
            "id": "llm-reason",
            "num": 5,
            "badge": "Language & Scale",
            "title": "Language Models, LLMs & Reasoning",
            "dom": "llm",
            "question": "How does next-token prediction scale into general instruction-following and verifiable multi-step reasoning?",
            "thesis": (
                "Large language models emerge from combining subword tokenization, Transformer pretraining at scale, "
                "and post-training pipelines that turn raw predictors into aligned assistants and test-time reasoners. "
                "Understanding both the linguistic roots and the post-R1 RLVR training loop lets you open the model instead of treating it as an oracle."
            ),
            "next_bridge": "Knowing what a frontier LLM computes is half the battle; making it train and serve fast requires mastering GPU hardware physics.",
            "triad": {
                "foundations": [
                    {"id": "superstudy", "note": "Maps tokenization, attention variants, RLHF, and quantization onto dense visual spreads for rapid intuition."},
                    {"id": "burkov", "note": "Compresses the entire arc from n-grams and RNNs to decoder Transformers into a single lucid technical narrative."},
                    {"id": "raschka-reason-tut", "note": "Clarifies the four paths to reasoning models — inference scaling, pure RLVR, SFT+RL, and distillation — without jargon."},
                    {"id": "wolfe-deepfocus", "note": "Turns sprawling frontier paper clusters on GRPO, test-time training, and long context into cohesive conceptual guides."},
                    {"id": "eisenstein-nlp", "note": "Keeps the linguistic structure that neural recipes drop, task by task."},
                ],
                "systems": [
                    {"id": "slp3", "note": "Grounds language modeling in linguistic structure, BPE, embeddings, Transformers, and information retrieval."},
                    {"id": "xiao", "note": "Provides a formal textbook-length synthesis of pretraining, prompting, alignment, decoding, and reasoning theory."},
                    {"id": "rlhfbook", "note": "Details the mathematics and failure modes of SFT, reward modeling, PPO, DPO, and verifiable-reward RL."},
                    {"id": "raschka-arch-comp", "note": "Systematically dissects MLA, MoE routing, QK-norm, and hybrid attention trade-offs across frontier open models."},
                    {"id": "irbook", "note": "Supplies the rigorous inverted-index, BM25, and ranking theory that modern dense retrieval and RAG rediscover."},
                    {"id": "yu-deng-asr", "note": "Acoustic models, CTC and end-to-end ASR, the engineering under a speech pipeline."},
                    {"id": "nlidb-book", "note": "Schema linking and evaluation for natural-language interfaces to databases."},
                ],
                "production": [
                    {"id": "handson", "note": "Pairs visual explanations with runnable code for embeddings, prompting, RAG, and QLoRA adaptation."},
                    {"id": "raschka-llm", "note": "Builds a complete GPT tokenizer, attention stack, pretraining loop, and instruction tuner line by line in PyTorch."},
                    {"id": "llama3-scratch", "note": "Executes real Llama 3 weights matrix by matrix so RMSNorm, RoPE, GQA, and SwiGLU become concrete tensor shapes."},
                    {"id": "raschka-reason", "note": "Implements inference-time scaling, self-refinement, RLVR, and distillation on top of a pretrained base model."},
                    {"id": "grpo-zero", "note": "Reproduces DeepSeek-R1's verifiable-reward GRPO training loop in ~500 lines of clean PyTorch."},
                    {"id": "minimind", "note": "Runs an entire pretrain, SFT, DPO, GRPO, MoE, and VLM pipeline from scratch on a single consumer GPU."},
                    {"id": "build-deepseek", "note": "Codes Multi-Head Latent Attention, DeepSeekMoE routing, and GRPO reasoning blocks directly from first principles."},
                    {"id": "minbpe-repo", "note": "Teaches production byte-level BPE training and encoding by building a GPT-4-style tokenizer in ~200 lines."},
                ],
            },
        },
        {
            "id": "systems",
            "num": 6,
            "badge": "Hardware Physics",
            "title": "Training & Inference Systems",
            "dom": "llm",
            "question": "Where do memory bandwidth, GPU kernels, parallelism, and KV caches determine speed, scale, and unit cost?",
            "thesis": (
                "At scale, machine learning becomes hardware physics: compute FLOPs are abundant while HBM memory bandwidth, "
                "interconnects, and KV-cache capacity dictate real-world latency and dollars per token. "
                "Mastering rooflines, fused kernels, 3D/4D parallelism, and paged serving engines turns research prototypes into viable infrastructure."
            ),
            "next_bridge": "Once models are fast, affordable, and reliable to serve, the engineering frontier shifts upward to applications, context, evals, and agents.",
            "triad": {
                "foundations": [
                    {"id": "scalingbook", "note": "Builds back-of-the-envelope roofline intuition for compute- vs memory-bound Transformers and cluster sharding."},
                    {"id": "modal-gpu-gloss", "note": "Makes SMs, warps, SRAM vs HBM, occupancy, and tensor cores visual and immediately legible."},
                    {"id": "inferenceeng", "note": "Explains KV caching, continuous batching, quantization, and autoscaling in plain systems terms before touching engine flags."},
                ],
                "systems": [
                    {"id": "pmpp", "note": "Provides the definitive architectural and parallel-programming foundation for CUDA execution and memory hierarchies."},
                    {"id": "mlsys", "note": "Frames accelerators, model compression, deployment, and cluster operations as a principled systems discipline."},
                    {"id": "quant-fast-inf", "note": "Analyzes PTQ, QAT, activation outliers, FP4/NF4 formats, and KV-cache quantization with rigorous accuracy-speed trade-offs."},
                    {"id": "fregly", "note": "Systematizes profiling-first optimization across CUDA kernels, PyTorch compilation, multi-node training, and serving."},
                    {"id": "rice-container-security", "note": "Namespaces, capabilities and seccomp: what a sandbox actually isolates."},
                ],
                "production": [
                    {"id": "ultrascale", "note": "Benchmarks data, tensor, pipeline, and context parallelism across thousands of real GPU cluster runs."},
                    {"id": "smolplaybook", "note": "Documents real architecture ablations, data mixtures, and failed runs from an end-to-end frontier open training project."},
                    {"id": "triton-puzzles", "note": "Builds custom GPU tiling, fused softmax, and matmul kernels step by step with visual memory-access tests."},
                    {"id": "llmc-repo", "note": "Strips away framework abstractions by training GPT-2 directly in raw C and hand-tuned CUDA kernels."},
                    {"id": "modded-nanogpt", "note": "Captures frontier pretraining speedruns — Muon, FP8, and FlexAttention — as peer-reviewed, timed commits."},
                    {"id": "nano-vllm", "note": "Rebuilds PagedAttention, prefix caching, CUDA graphs, and continuous batching in ~1,200 readable lines of Python."},
                    {"id": "cs336-repos", "note": "Tests your systems mastery with graded assignments for BPE, Triton FlashAttention-2, DDP/ZeRO, and GRPO."},
                    {"id": "hotz-voice", "note": "Real-time voice system architecture and the latency budget that shapes it."},
                ],
            },
        },
        {
            "id": "aie-agents",
            "num": 7,
            "badge": "Production & Agents",
            "title": "AI Engineering & Agentic Systems",
            "dom": "app",
            "question": "How do you engineer prompts, context, harnesses, evals, and tool-using agents into trustworthy production software?",
            "thesis": (
                "Shipping AI products means engineering everything around the model: curating context windows, designing tool contracts, "
                "running disciplined error analysis, defending trust boundaries, and governing long-running agent loops. "
                "This final stage brings together product intuition, software-engineering rigor, and battle-tested agent architectures."
            ),
            "next_bridge": "",
            "triad": {
                "foundations": [
                    {"id": "huyen-aie", "note": "Maps the entire foundation-model application stack — evals, prompting, RAG, agents, and UX — in practitioner order."},
                    {"id": "berryman", "note": "Teaches you to see the context window from the model's perspective, treating prompting as budgeted context assembly."},
                    {"id": "bhagwat", "note": "Distills models, tools, memory, workflows, MCP, and evals into a clean, framework-agnostic agent mental model."},
                    {"id": "illustratedagents", "note": "Visualizes tool loops, memory architectures, planning, and multi-agent coordination through clear architectural diagrams."},
                    {"id": "osmani", "note": "Articulates the human engineering habits — specs, review, and testing — required to ship real software with coding agents."},
                    {"id": "mollick", "note": "Four working rules for treating a model as a colleague, tested in classrooms and offices."},
                    {"id": "topol-deep-medicine", "note": "The clinical view of AI in diagnosis and imaging, before the model metrics."},
                    {"id": "susskind-lawyers", "note": "How legal work changes when documents and advice become data and algorithms."},
                    {"id": "khan-brave", "note": "A builder's account of an AI tutor inside a real school system."},
                    {"id": "kiaer-metaverse", "note": "Embodied conversation and avatars, the human side of digital humans."},
                    {"id": "badler-digital-human", "note": "Builds believable virtual humans from bodies, faces and gestures up."},
                ],
                "systems": [
                    {"id": "huyen-dmls", "note": "Establishes enduring production ML discipline around data leakage, distribution shift, monitoring, and feedback loops."},
                    {"id": "kaestner", "note": "Applies software-engineering rigor — requirements, QA, hazard analysis, and operations — to systems containing models."},
                    {"id": "evalsbook", "note": "Formalizes trace inspection, failure taxonomies, binary checks, and calibrated LLM judges as the backbone of AI reliability."},
                    {"id": "wilson", "note": "Builds concrete OWASP threat models for prompt injection, confused-deputy attacks, and excessive agent permissions."},
                    {"id": "ctx-eng-manning", "note": "Unifies structured state management, context compression, harness contracts, and context-aware observability into one methodology."},
                    {"id": "mlhc-book", "note": "Clinical data, prediction models and the validation a clinical claim needs."},
                    {"id": "ashley-legal", "note": "Computational models of legal reasoning, argument and retrieval."},
                    {"id": "agrawal-power", "note": "Why decision rights, not models, decide whether AI adoption pays."},
                    {"id": "ramsundar-dlls", "note": "Molecules, proteins and genomics with the DeepChem stack."},
                    {"id": "chen-reliableml", "note": "SRE practice for model-backed services: reliability targets, rollback and incidents."},
                    {"id": "cartwright-mlchem", "note": "ML across chemistry, with the data problems chemists actually face."},
                ],
                "production": [
                    {"id": "ctx-handbook", "note": "Dissects real context failure modes and production system prompts from frontier coding agents like Claude Code and Codex."},
                    {"id": "dspy-official-tut", "note": "Turns brittle hand-tuned prompts into testable, metric-optimized Python programs and ReAct pipelines."},
                    {"id": "build-agent-scratch", "note": "Builds an autonomous research agent in plain Python with zero frameworks so you own every line of the tool loop."},
                    {"id": "agent-platforms", "note": "Blueprints multi-tenant orchestration, telemetry, security isolation, and token budgets for enterprise agent fleets."},
                    {"id": "agentbook", "note": "Implements Agent = LLM + context + tools across memory, MCP, coding harnesses, computer use, and evaluation."},
                    {"id": "llmhandbook", "note": "Ships one complete production system end to end from data ingestion and RAG to fine-tuning, evals, and LLMOps."},
                    {"id": "hf-agents-tut", "note": "Provides interactive labs building raw tool loops, CodeAgents, workflows, and GAIA benchmark evaluations."},
                    {"id": "hf-mcp-tut", "note": "Walks hands-on through building, securing, and deploying real Model Context Protocol servers and clients."},
                    {"id": "adv-rag-scratch", "note": "Implements chunking, hybrid retrieval, reranking, and grounded RAG evaluation from first principles."},
                    {"id": "teaching-ai", "note": "Assignment redesign and assessment that survive generative AI."},
                    {"id": "sikos-genai-cyber", "note": "Generative models as attack surface and as a defensive tool."},
                ],
            },
        },
    ],
}
