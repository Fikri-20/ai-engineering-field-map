# AI Atlas

**A map, not a plan.** Large language models sit inside language models, inside deep learning, inside machine learning. LLM applications are built on top: the five-rung engineering ladder (prompt → context → harness → loop → graph) and thirteen segmented application pools across four horizons — the core stack (model call, RAG, agents, voice, vision/audio/3D/avatars, product/UX), autonomous agent apps (coding/app builders/SRE, computer/browser/personal OS, research & multi-agent simulations), real-world verticals (enterprise ops, healthcare/legal/education/cybersecurity, data science/bio/formal verification), and emerging 2027+ applications (robotics & XR, playable neural worlds, agentic economies, continual/ephemeral software). Evaluation, safety, governance/privacy and operations cut across everything. Each topic lists its load-bearing papers, its state in November 2026, and the exact lecture, chapter or post that teaches it. The visual version — nested map, source lens, paper timeline with lineages, course catalogue by university, the library by shelf, coverage matrix — is [index.html](index.html).

> Version v4.5.0 · Checked 26 November 2026: 131 topics, 717 papers, 172 courses across 28 universities & leading AI platforms, 170 books, playbooks, guides, repo & paper tutorials (115 free to read online) and 167 videos, open courses, essays and feeds. Every arXiv id was verified against its title, and every link was fetched (a few publisher pages refuse automated checks). Regenerate with `python3 src/build_map.py`.

## How to read it

- **Domain** answers *which part of the field is this?* The domains nest: ML ⊃ DL ⊃ LM ⊃ LLM. Inside the LLM box, topics follow the model's life, from tokens to serving.
- **Tier** answers *how deep does an AI engineer need it?* **Core** = everyone; **Working** = practitioner depth; **Deep** = specialist.
- **Needs** lists the topics it assumes. That is the only ordering in the map — it is conceptual, not a schedule.
- **★** marks the papers that define a topic's frame. Read those first. **Now** is the state as of November 2026.

## What changed in 2026

- **The harness, not the model, is the differentiator** — Named in February 2026 by OpenAI's 'Harness engineering' post. Automated harness adaptation lets small models reach ~90% of LLM performance at ~4% of the cost, but scaffolding is model-relative ('Harness Recession').
- **Loops prompt the agent; engineers write loops** — Named in June 2026 after Boris Cherny (Claude Code): 'I don't prompt Claude anymore… my job is to write loops.' Karpathy's autoresearch and Huntley's Ralph loop are the reference examples.
- **Conditional memory (Engram) joins sparse MoE** — The open frontier is ultra-sparse MoE paired with conditional memory: DeepSeek's Engram (2601.07372) adds O(1) hashed N-gram memory lookups alongside MoE routing, while Kimi K3.1 Pro scales to 2,800B total / 104B active parameters.
- **FlashAttention-4 & native NVFP4 on Blackwell** — FlashAttention-4 (Mar 2026) co-designs asymmetric pipelines and software-emulated exponentials for Blackwell tensor memory, while TileLang and CuTe DSLs are replacing hand-written CUDA.
- **Agentic benchmarks replaced saturated ones** — Dead or saturated: MMLU, HumanEval, SWE-bench Verified, GAIA. Live: Terminal-Bench, τ³-bench, MCP Atlas, OSWorld-Verified, ARC-AGI-2/3, HLE, GPQA Diamond (Landscape, Nov 2026).
- **MCP went stateless (2026-07-28)** — MCP 2026-07-28: stateless core, multi-round-trip requests, header routing, cacheable lists; Linux Foundation governance; ~0.5B SDK downloads a month (Landscape, Nov 2026). MCP 2026-07-28 removed protocol sessions and the initialize handshake, added server discovery, multi-round-trip requests and cacheable lists, and deprecated Roots, Sampling and Logging. MCP, goose and AGENTS.md moved to the Linux Foundation's Agentic AI Foundation (Dec 2025). Agent Skills became an open standard (agentskills.io, Dec 2025); A2A reached v1.0 (Mar 2026).
- **Hybrid MoE + DeltaNet/Mamba + test-time memory ship** — Hybrids are production defaults: Nemotron 3 Super mixes MoE + Mamba + attention, Gated DeltaNet-2 and Qwen3.8-Next push linear-attention hybrids, and Titans / Test-Time Training update fast memory weights at inference time.
- **Generalist world models (Cosmos 3) & open-world VLAs (π0.7)** — Generalist world models (Cosmos 3, V-JEPA 2) now couple simulation with reasoning and action, while open-world VLAs like π0.7 transfer zero-shot across unseen robot tasks.
- **Tokenizer inflation & billed thinking tokens** — Per-token prices are not comparable across vendors (tokenizer inflation, billed thinking tokens); only cost per successful task on your data is. Keep a MIGRATIONS.md (Landscape, Nov 2026).
- **Agentic search (grep) beat vector RAG for code** — For code, agentic search won: Claude Code dropped its vector index for grep/glob/read. A May 2026 paper found grep beat vector retrieval in four harnesses, but the result swung with how tool output was returned. Chroma's Context-1 (Mar 2026) is a 20B search subagent that prunes its own context. For documents, multilingual text and large corpora, embeddings still earn their place. 'RAG is dead' means naive single-vector RAG, not retrieval.
- **OpenAI winds down fine-tuning; open LoRA hosts take over** — OpenAI is winding down its fine-tuning platform (no new users). Open-weight hosts carry on: Together and Fireworks (SFT, DPO, RL), Thinking Machines' Tinker (LoRA on 28+ open models), and Unsloth on one GPU. The rule every source agrees on: evals, then prompt, then retrieval for knowledge, then fine-tune for behaviour (format, tone, a small model for one job), then distil.
- **EU labelling of AI media applies (2 Aug 2026)** — Artificial Analysis image arena (Nov 2026): GPT Image 2.6 leads at about $211 per 1k images; Nano Banana 2.1 is close at $34; the best open weights (MiniMax H3-Image, Qwen-Image-2.1, FLUX 3 Klein) trail by about 150 Elo. Video: Wan 3.0 leads at $12 per minute. OpenAI closed the Sora API on 24 Sep 2026. EU AI Act Article 50 applies from 2 Aug 2026: generated media must be marked in machine-readable form (Code of Practice final 10 Jun 2026).

## The map at a glance

```
┌ Machine Learning ─────────────────────────────────────────────────────────────┐
│  ┌ Deep Learning ──────────────────────────────────────────────────────────┐  │
│  │  ┌ Language Models ─────────────────────────────────────────────────┐   │  │
│  │  │  ┌ Large Language Models ─────────────────────────────────────┐  │   │  │
│  │  │  │ tokens & data → architecture → pretraining → post-training │  │   │  │
│  │  │  │ → inference & serving · inside the model                   │  │   │  │
│  │  │  └────────────────────────────────────────────────────────────┘  │   │  │
│  │  └──────────────────────────────────────────────────────────────────┘   │  │
│  └─────────────────────────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────────────────────┘
                 ↓ built on the model
┌ LLM Applications ─────────────────────────────────────────────────────────────┐
│ Ladder:     prompt → context → harness → loop → graph                         │
│ Core stack: model call · RAG & knowledge · agents · voice · media · product   │
│ Agent apps: software & coding · computer/browser/OS · research & simulations  │
│ Verticals:  enterprise & ops · regulated verticals · science & formal         │
│ Future 27+: robotics & XR · playable worlds · agent economies · evolving apps │
└───────────────────────────────────────────────────────────────────────────────┘
Cross-cuts at every level: evaluation · safety & security · governance & privacy · operations
Research frontier: multimodal & omni · diffusion LMs · world models & VLA · continual & TTT · automated research
```

| Where | Topics |
| --- | --- |
| **ML · Foundations & theory** | Linear algebra, calculus & optimization · Probability, information & loss · Statistical learning theory & double descent *(working)* · Model selection, calibration & evaluation |
| **ML · Supervised learning** | Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes *(working)* · Trees, ensembles & tabular ML · Feature engineering, data & explainability *(working)* |
| **ML · Unsupervised & probabilistic** | Clustering, mixture models & EM *(working)* · Dimensionality reduction & manifold learning *(working)* · Bayesian inference, graphical models & MCMC *(deep)* |
| **ML · Sequential, causal & time** | Reinforcement learning fundamentals *(working)* · Bandits, exploration & Bayesian optimization *(working)* · Causal inference, DAGs & counterfactuals *(deep)* · Time series, state spaces & forecasting *(working)* |
| **DL · Mechanics & theory** | Backprop & autograd · Optimisation & training stability · Deep learning theory: NTK, μP & feature learning *(deep)* |
| **DL · Architectures & modalities** | Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS *(working)* · Graph neural networks & geometric deep learning *(deep)* |
| **DL · Self-supervision, generation & control** | Self-supervised & contrastive learning *(working)* · Deep generative models: VAE, GAN, flows & diffusion *(deep)* · Deep RL: DQN, PPO, actor-critic & AlphaZero *(deep)* |
| **LM · Classical NLP & lexical IR** | Classical NLP, linguistics & lexical IR *(working)* · Statistical LMs & perplexity *(working)* |
| **LM · Distributional & recurrent** | Embeddings & vector spaces · Neural LMs, seq2seq & attention *(working)* |
| **LM · Transformers & pretraining** | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Core NLP tasks: extraction, QA & translation *(working)* |
| **LLM · Tokens & data** | Tokenization · Pretraining & synthetic data *(working)* |
| **LLM · Architecture** | Modern block: RMSNorm, SwiGLU, GQA, MLA *(working)* · Position & long context *(working)* · Mixture of experts *(working)* · Hybrid & sub-quadratic architectures *(deep)* |
| **LLM · Pretraining at scale** | Scaling laws & compute budgets *(working)* · Distributed training & precision *(deep)* · A pretraining run, end to end *(working)* |
| **LLM · Post-training** | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning *(working)* · Training agents (agentic RL) *(deep)* · Parameter-efficient fine-tuning · Distillation & small models *(working)* |
| **LLM · Inference & serving** | GPU performance & the roofline *(working)* · Kernels & FlashAttention *(deep)* · Memory maths & the KV cache · Serving: batching, paging, prefix caching *(working)* · Quantization *(working)* · Decoding, sampling & speculation |
| **LLM · Inside the model** | Mechanistic interpretability *(deep)* · In-context learning & emergence *(working)* |
| **The engineering ladder** | Prompt engineering · Context engineering · Harness engineering · Loop engineering *(working)* · Graph engineering *(deep)* · Spec-driven dev & agent skills · AI-native dev stacks & Code Mode · Agentic workspaces & parallel worktrees *(working)* |
| **The model call** | Structured output & function calling · Routing, caching & the gateway · Choosing models: APIs, open weights & self-hosting · Prompt, RAG or fine-tune? Adapting a model to your product · Local & on-device LLM apps *(working)* |
| **RAG & knowledge** | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Query understanding & agentic RAG *(working)* · Evaluating RAG · GraphRAG & structured knowledge *(working)* · Text-to-SQL & structured data *(working)* · Document AI & multimodal RAG *(working)* |
| **Agents** | Tool use & the agent loop · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop *(working)* · Planning & reasoning in agents *(working)* · Agent memory *(working)* · Protocols & skills: MCP, A2A *(working)* · Agent sandboxes, code execution & permissions *(working)* |
| **Voice & speech** | Real-time voice agents *(working)* · Speech-to-text (ASR) *(working)* · Text-to-speech & voice design *(working)* · Speech-to-speech & full-duplex models *(deep)* |
| **Vision, audio & generative media** | Vision-language apps: images, documents, video & screens *(working)* · Image & video generation in products *(working)* · Music, audio & 3D/spatial generation *(deep)* · Digital humans, avatars & real-time video *(deep)* |
| **Product, UX & growth** | AI product & UX: streaming, generative UI, trust *(working)* · Search, recommendations & conversational commerce *(working)* · Data flywheels, HITL & continuous improvement *(working)* |
| **Software & coding agents** | Coding-agent harnesses *(working)* · Evaluating coding agents *(working)* · Prompt-to-app & full-stack vibe builders *(working)* · Code review, testing & SRE/DevOps agents *(working)* |
| **Computer, browser & OS agents** | GUI & OS computer-use agents *(deep)* · Browser & web-automation agents *(working)* · Personal, OS & ambient background agents *(working)* |
| **Research & multi-agent systems** | Multi-agent systems *(deep)* · Deep research & self-improving agents *(deep)* · Multi-agent social, market & user simulations *(deep)* |
| **Enterprise & business ops** | Customer support & service agents *(working)* · Enterprise search, copilots & knowledge workspaces *(working)* · Back-office, finance, sales & workflow automation *(working)* |
| **Regulated & high-stakes verticals** | Healthcare, clinical & medical AI *(deep)* · Legal, contract & compliance AI *(deep)* · Education, tutoring & adaptive learning *(working)* · Cybersecurity, SOC & vulnerability agents *(deep)* |
| **Science, data & formal reasoning** | Data science, analytics & ML-engineering agents *(working)* · Biology, chemistry & materials AI *(deep)* · Math, theorem proving & formal verification *(deep)* |
| **Future & emerging apps (2027+)** | Embodied robotics & spatial/XR assistants *(deep)* · Playable neural worlds & AI-native games *(deep)* · Agentic commerce, wallets & autonomous orgs *(deep)* · Continual-learning & ephemeral software *(deep)* |
| **Evaluation** | Benchmarks & contamination · Error analysis & LLM judges · Agent evaluation & reliability *(working)* |
| **Safety & security** | Prompt injection & agent security · Guardrails & safety training *(working)* |
| **Governance & privacy** | AI governance, regulation, IP & auditability *(working)* · Privacy, PII, confidential AI & unlearning *(working)* |
| **Operations** | Observability & tracing *(working)* · Cost, unit economics & model lifecycle |
| **Research frontier** | Vision-language & omni models *(deep)* · Diffusion language models *(deep)* · World models & embodied agents (VLA) *(deep)* · Automated research & open-ended discovery *(deep)* · Continual learning & test-time training *(deep)* |

## The engineering ladder, in one table

| Rung | Named | Engineers | Question | Framing papers |
| --- | --- | --- | --- | --- |
| 1. **Prompt engineering** | 2020–2024 | One call | How do I phrase one call so the model does the task? | [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165); [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903); [The Prompt Report](https://arxiv.org/abs/2406.06608) |
| 2. **Context engineering** | mid-2025 | The context window | What does the model see on this turn — and what is left out? | [A Survey of Context Engineering for Large Language Models](https://arxiv.org/abs/2507.13334); [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) |
| 3. **Harness engineering** | Feb 2026 | One step under rules | What system surrounds the model — and what does it enforce? | [Better Harnesses, Smaller Models](https://arxiv.org/abs/2607.08938); [Harness Engineering for Language Agents](https://www.preprints.org/manuscript/202603.1756) |
| 4. **Loop engineering** | Jun 2026 | The whole run | What runs the agent when nobody is typing? | [Self-Refine](https://arxiv.org/abs/2303.17651); [AlphaEvolve](https://arxiv.org/abs/2506.13131) |
| 5. **Graph engineering** | late Jul 2026 | An organisation of agents | When one loop is not enough, how do many agents, tools and humans coordinate? | [Graph Engineering in the Era of LLM Agents](https://arxiv.org/abs/2608.21156); [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) |

## Machine Learning

*How does a program learn a function from data?* A model, a loss and a reason to trust it on new data. **Authoritative taxonomy base:** Murphy (Probabilistic ML, 2022–23) · Bishop (PRML) · Hastie–Tibshirani–Friedman (ESL) · Shalev-Shwartz & Ben-David (UML) · Sutton & Barto (RL) · Pearl (Causality). *+ Tabular foundation models (TabPFN v2), conformal prediction & modern double descent.* Sub-areas: Foundations & theory · Supervised learning · Unsupervised & probabilistic · Sequential, causal & time.

### ML · Foundations & theory

*Maths, loss & generalization.*

#### Linear algebra, calculus & optimization  ·  Core

**Question.** What does a matrix do to a vector, and what is a gradient?  
**You have it when** you can read a matrix product as a change of coordinates, state the chain rule for a composition, and say what the SVD keeps.  
**Unlocks.** Statistical learning theory & double descent · Linear & generalized linear models · Clustering, mixture models & EM · Dimensionality reduction & manifold learning · Backprop & autograd · Graph neural networks & geometric deep learning · Embeddings & vector spaces  

**Papers.**

- ★ [The Matrix Calculus You Need For Deep Learning](https://arxiv.org/abs/1802.01528) — Parr & Howard (2018). Every derivative a network needs, derived from scratch with no prior matrix calculus.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Section notes · linear algebra review — The review handout generations of students started from
  - **[MIT 18.06](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/)** · Lectures 1–21, 29 · elimination to eigenvalues and the SVD — The standard first course
  - **[MIT 18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/)** · SVD and low-rank lectures — Why low rank is everywhere, from LoRA to embeddings
  - **[Tübingen · Mathematics for Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij1a6KdEy8PVE9zoCv6SlHRS)** · Linear algebra and calculus blocks — A lecture course on exactly the maths ML uses
  - **[YouTube · 3Blue1Brown · Deep Learning, Transformers & Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)** · Essence of Linear Algebra (16 animated chapters) — Unmatched geometric intuition for vectors & matrices
  - **[fast.ai · Computational Linear Algebra for Coders](https://github.com/fastai/numerical-linear-algebra)** · Notebooks 2, 7, 8 — Decompositions as algorithms you write, with speed/accuracy trade-offs.
  - **[Coursera · Imperial College London · Mathematics for Machine Learning](https://www.coursera.org/specializations/mathematics-machine-learning)** · Course 1 PageRank + Course 2 Newton-Raphson/least squares — Math is graded by code that must run, not by multiple choice.
- *Books*
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 2–5 · linear algebra, analytic geometry, decompositions, vector calculus — Exactly the linear algebra and calculus ML uses
  - **[Strang · Linear Algebra](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html)** · Ch. 1–7 · vectors to eigenvalues and the SVD — The standard first course, by its best-known teacher
  - **[Linear Algebra Done Right](https://linear.axler.net/)** · Ch. 1–3, 5–7 · vector spaces, linear maps, eigenvalues, inner products, SVD — The proofs behind what Strang shows by example
  - **[Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/)** · Ch. 2 · mathematical preliminaries — Linear algebra and gradients in 30 pages
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 2 · linear algebra — A 20-page review aimed at deep learning
  - **[Why Machines Learn](https://anilananthaswamy.com/why-machines-learn)** · Vectors and matrices chapters — Linear algebra with a reason to care
  - **[Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles)** · 21 broadcasting and indexing puzzles — Fluency with tensor shapes, strides and vectorised maths
  - **[Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/)** · Ch. 5, 10, 12 — Least squares and QR as the engine under linear models.
  - **[Machine Learning Refined (2nd ed.)](https://mlrefined.com/)** · Ch. 2–4 optimization — Shows why step size, curvature and conditioning matter by running them.
  - **[Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact)** · Chain rule as VJPs — The calculus of backprop, made concrete in ~300 lines.
- *Videos & visual guides*
  - **[3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks)** · [Essence of Linear Algebra · Essence of Calculus](https://www.3blue1brown.com/topics/linear-algebra) — The pictures, before any symbol
- *Open courses & repos*
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 1–13, 48, 57–58, 63 — Each linear-algebra routine is tested, not just read about.
  - **[TensorTonic](https://www.tensortonic.com/problems)** · Linear Algebra + Calculus tags (e.g. calculus-gradient-check) — Drills the math you need before autograd.

#### Probability, information & loss  ·  Core

**Question.** Why is the loss cross-entropy, and what is a bit?  
**You have it when** you can say what a loss of 2.0 nats means and why perplexity is exp(loss).  
**Unlocks.** Statistical learning theory & double descent · Model selection, calibration & evaluation · Linear & generalized linear models · Trees, ensembles & tabular ML · Clustering, mixture models & EM · Dimensionality reduction & manifold learning · Bayesian inference, graphical models & MCMC · Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Causal inference, DAGs & counterfactuals · Backprop & autograd · Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Embeddings & vector spaces · Tokenization  

**Papers.**

- ★ [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) — Shannon (1948). Entropy, cross-entropy, bits; the units of every loss you will write.
- [Computing Machinery and Intelligence](https://doi.org/10.1093/mind/LIX.236.433) — Alan M. Turing (1950). Proposed the imitation game (Turing test) and learning machines — founding the intellectual agenda of artificial intelligence.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Notes · probability review, GLMs — Likelihood → loss
  - **[Stanford CS109](https://web.stanford.edu/class/cs109/)** · Whole course · random variables to maximum likelihood — The gentlest rigorous route to likelihood and cross-entropy
  - **[MIT 6.041](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/)** · Units 1–2 and Bayesian inference — Probability and inference with full problem sets
  - **[CMU 10-301/601](https://www.mlcourse.org/10601)** · MLE, MAP and probabilistic models lectures — Likelihood, clearly
  - **[Berkeley CS189/289A](https://eecs189.org/)** · Maximum likelihood and Gaussian lectures — Probability as the base of every loss
  - **[Berkeley CS188](https://inst.eecs.berkeley.edu/~cs188/)** · Probability and Bayes-net lectures — Inference by hand
  - **[Harvard CS50 AI](https://cs50.harvard.edu/ai/)** · Uncertainty week — Probability and Bayes nets from zero
  - **[Harvard Stat 110](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo)** · Lectures 1–20 · conditioning, random variables, expectation — Probability taught through stories
  - **[Tübingen · Mathematics for Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij1a6KdEy8PVE9zoCv6SlHRS)** · Probability and statistics blocks — With a statistician's care
  - **[Tübingen · Probabilistic Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij0hPfU7Yuz8J9WXjlb3MFjm)** · Lectures on probabilistic reasoning and Gaussian inference — Probability as a way of thinking, not a prerequisite
  - **[Cambridge · Information Theory, Pattern Recognition and Neural Networks](https://www.inference.org.uk/itprnn_lectures/)** · Lectures 1–8 · entropy, source coding, inference — Information theory from its best teacher
  - **[YouTube · StatQuest · Machine Learning, Statistics & Neural Networks](https://www.youtube.com/@statquest)** · Statistics & probability fundamentals playlist — Clear numerical intuition for distributions & p-values
- *Books*
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Loss functions chapter — Every loss as a likelihood
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Statistical learning chapter — The vocabulary, gently
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 6 · probability and distributions — Probability with ML's notation
  - **[Blitzstein · Probability](https://probabilitybook.net)** · Ch. 1–5, 7, 9 · conditioning, random variables, expectation, joint distributions — Probability intuition that survives contact with real problems
  - **[MacKay · ITILA](http://www.inference.org.uk/mackay/itila/)** · Ch. 1–6 · entropy, the source coding theorem, codes — Why cross-entropy is the loss, and what a bit is
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 1–2 · probability, decision theory, information theory, distributions — The probabilistic view every later paper assumes
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 2–6 · probability, statistics, decision theory, information theory — The most complete single treatment
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 3 · probability and information theory — The same, for probability
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Ch. 2–3 · probabilities; standard distributions — Bishop's probability chapters, updated
  - **[Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/)** · Ch. 1–6 (PMFs, Bayes table, estimation) — Probability as code you can poke.
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · makemore part 1 — Negative log-likelihood on a bigram model
  - **[colah's blog](https://colah.github.io/)** · [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/) — Entropy, cross-entropy and KL as pictures
  - **[StatQuest](https://statquest.org/video-index/)** · Statistics fundamentals playlist · likelihood, p-values, distributions — The slowest, clearest statistics on video
- *Open courses & repos*
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 56, 136 (KL), 79–81 (distributions) — Turns formulas for divergences and pmfs into checked code.
  - **[TensorTonic](https://www.tensortonic.com/problems)** · Probability and Statistics tags (e.g. bootstrap-mean) — Builds estimators and CIs by hand.

#### Statistical learning theory & double descent  ·  Working

**Question.** When — and why — does a model trained on finite samples generalize to unseen data?  
**You have it when** you can explain ERM, bias–variance, VC dimension / Rademacher complexity, L1/L2 regularization, and why overparameterized models exhibit double descent.  
**Now (Nov 2026).** Classical bias–variance governs small tabular models; implicit regularization, benign overfitting, and double descent explain why huge neural nets generalize.  
**Needs.** Probability, information & loss · Linear algebra, calculus & optimization  
**Unlocks.** Kernel methods, SVMs & Gaussian processes · Deep learning theory: NTK, μP & feature learning  

**Papers.**

- ★ [A Theory of the Learnable](https://doi.org/10.1145/1968.1972) — Leslie G. Valiant (1984). Founded Probably Approximately Correct (PAC) learning, linking sample complexity to computational learnability.
- ★ [Deep Double Descent: Where Bigger Models and More Data Hurt](https://arxiv.org/abs/1912.02292) — Nakkiran et al. (2019). Test error falls, rises, then falls again as models grow: the curve the textbook bias–variance picture omits.
- [On the Uniform Convergence of Relative Frequencies of Events to Their Probabilities](https://doi.org/10.1137/1116025) — Vapnik & Chervonenkis (1971). Introduced VC dimension and uniform convergence — the mathematical foundation of statistical learning theory.
- [Regression Shrinkage and Selection via the Lasso](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) — Robert Tibshirani (1996). L1 regularization for simultaneous shrinkage and sparse feature selection in linear models.

**Where it is taught.**

- *University courses*
  - **[Caltech CS156](https://work.caltech.edu/telecourse)** · VC dimension & generalization lectures — Crystal-clear derivation
  - **[YouTube · Welch Labs · Visual Deep Learning, Double Descent, Scaling & SAEs](https://www.youtube.com/@WelchLabsVideo)** · Double descent & grokking visual documentaries — Seeing modern generalization phenomena clearly
- *Books*
  - **[Understanding ML](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/)** · Part I · Foundations (PAC, VC, Rademacher) — The rigorous theory textbook
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Ch. 7 · Model assessment & bias–variance — Classical statistical frame
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 8–9 · Double descent & regularization — Bridges classical and deep learning

#### Model selection, calibration & evaluation  ·  Core

**Question.** When does a model that fits the data also predict new data?  
**You have it when** you can tell over- from under-fitting, hold out data honestly and read a calibration curve.  
**Needs.** Probability, information & loss  
**Unlocks.** Feature engineering, data & explainability · Time series, state spaces & forecasting  

**Papers.**

- ★ [Statistical Modeling: The Two Cultures](https://doi.org/10.1214/ss/1009213726) — Breiman (2001). Why a good predictor is not a good explanation; the bias/variance culture war.
- [On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599) — Guo, Pleiss, Sun & Weinberger (2017). Confidence is not accuracy; ECE and reliability diagrams.
- [Understanding deep learning requires rethinking generalization](https://arxiv.org/abs/1611.03530) — Zhang et al. (2016). Networks fit random labels perfectly, so classical capacity arguments cannot explain why they generalise.
- [Deep Double Descent: Where Bigger Models and More Data Hurt](https://arxiv.org/abs/1912.02292) — Nakkiran et al. (2019). Test error falls, rises, then falls again as models grow: the curve the textbook bias–variance picture omits.
- [Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets](https://arxiv.org/abs/2201.02177) — Power et al. (2022). Generalisation can arrive long after the training loss hits zero.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Bias–variance, regularisation — The classical frame
  - **[Stanford CS329S](https://stanford-cs329s.github.io/)** · Model development and offline evaluation notes — Evaluation as it happens before a launch
  - **[MIT 6.390](https://introml.mit.edu/)** · Notes · regularisation, validation — The standard discipline, briefly
  - **[MIT 6.7960](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/)** · Generalisation lectures — What theory says about over-parameterised networks
  - **[CMU 10-301/601](https://www.mlcourse.org/10601)** · Learning theory and regularisation lectures — PAC learning at a first-course level
  - **[CMU 17-645](https://mlip-cmu.github.io/)** · Model quality and testing-in-production lectures — Evaluation beyond a held-out set
  - **[Berkeley CS189/289A](https://eecs189.org/)** · Bias–variance and validation lectures — The decomposition, derived
  - **[Cornell CS4780](https://www.cs.cornell.edu/courses/cs4780/2018fa/)** · Bias–variance and model-selection lectures — The clearest lecture on the decomposition
  - **[Cornell CS 5785](https://github.com/kuleshov/cornell-cs5785-2025-applied-ml)** · Evaluation and overfitting notebooks — Diagnose a model with learning curves
  - **[Caltech CS156](https://work.caltech.edu/telecourse)** · Lectures 2, 5–8 · feasibility of learning, VC dimension, bias–variance — The best lectures on why generalisation is possible
  - **[Coursera · DeepLearning.AI · Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)** · Course 2 · bias, variance & error analysis — Diagnosing underfitting and overfitting systematically
  - **[Kaggle Learn · Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning)** · Validation splits, underfitting & overfitting — Core validation intuition from day one
  - **[Kaggle Learn · Intermediate Machine Learning (XGBoost & Pipelines)](https://www.kaggle.com/learn/intermediate-machine-learning)** · Cross-validation & catching silent data leakage — Avoid the #1 applied ML mistake
  - **[Made With ML · Foundations + MLOps, project-based](https://madewithml.com/)** · MLOps · Evaluation — slice-based evaluation and behavioural tests
- *Books*
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Resampling & model selection chapters — Cross-validation done right
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Measuring performance; regularisation — Double descent and the modern view
  - **[MacKay · ITILA](http://www.inference.org.uk/mackay/itila/)** · Ch. 28 · model comparison and Occam's razor — The Bayesian reason simpler models generalise
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Ch. 7 · model assessment and selection — Bias, variance, cross-validation and the bootstrap in full
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 1.3, 3.2 · model selection; bias–variance — The decomposition, derived
  - **[Understanding ML](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/)** · Ch. 2–7 · PAC learning, VC dimension, the bias–complexity trade-off — What a generalisation guarantee actually says
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Ch. 2–3 · an end-to-end project; classification metrics — Train/test discipline on a real dataset
  - **[100-Page ML Book](https://themlbook.com/)** · Ch. 5 · basic practice — Splits, regularisation and metrics, compressed
  - **[Patterns, Predictions, and Actions](https://mlstory.org/)** · Generalisation chapter — What theory explains about deep learning, and what it does not
  - **[Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book)** · Ch. 4–6 · training data, features, offline evaluation — Leakage and evaluation as they happen in production
  - **[ML in Production](https://mlip-cmu.github.io/book/)** · Part on quality assurance · model quality, testing in production — What 'the model is good' means once users arrive
  - **[Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/)** · Ch. 1, 9 · why curve-fitting fails under distribution shift — The philosophical boundary between prediction and intervention
  - **[Mitchell · AI Guide](https://melaniemitchell.me/aibook/)** · Parts II & V · adversarial brittleness, shortcut learning and the barrier of meaning — Why strong test-set accuracy does not equal human-like understanding
- *Videos & visual guides*
  - **[StatQuest](https://statquest.org/video-index/)** · Bias and variance, cross-validation, ROC and AUC videos — The evaluation vocabulary, one idea per video
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · Double-descent video — Why bigger models can generalise better
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · ML Specialization · advice for applying machine learning — Bias, variance and what to try next

### ML · Supervised learning

*Predicting labels & values.*

#### Linear & generalized linear models  ·  Core

**Question.** How far do linear hypotheses, link functions, and shrinkage penalties take you?  
**You have it when** you can derive OLS, Ridge, Lasso, logistic regression, and softmax GLMs — and diagnose collinearity and feature scaling.  
**Needs.** Linear algebra, calculus & optimization · Probability, information & loss  
**Unlocks.** Kernel methods, SVMs & Gaussian processes · Causal inference, DAGs & counterfactuals · Time series, state spaces & forecasting  

**Papers.**

- ★ [Regression Shrinkage and Selection via the Lasso](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) — Robert Tibshirani (1996). L1 regularization for simultaneous shrinkage and sparse feature selection in linear models.
- [Generalized Linear Models](https://doi.org/10.2307/2344614) — Nelder & Wedderburn (1972). Unified linear, logistic, and Poisson regression via exponential-family distributions and link functions.
- [The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain](https://doi.org/10.1037/h0042519) — Frank Rosenblatt (1958). Introduced the Perceptron learning algorithm — the first trainable neural network classifier.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Supervised learning & GLMs lectures — The classic derivation
  - **[Made With ML · Foundations + MLOps, project-based](https://madewithml.com/)** · Foundations · Linear/Logistic regression — NumPy implementations before the PyTorch versions
- *Books*
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Ch. 3–4 & 6 · Linear, logistic & shrinkage — Clear applied treatment
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 10–12 · Logistic, linear & GLMs — Probabilistic view
  - **[Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/)** · Ch. 13–14 — Regression and least-squares classifiers built by hand.
  - **[Machine Learning Refined (2nd ed.)](https://mlrefined.com/)** · Ch. 5–7 — Linear and logistic regression assembled from your optimizers.
  - **[Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch)** · Ch. 14–16 — Regression and logistic regression from a hand-written gradient descent.
  - **[ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch)** · regression.py, logistic_regression.py — Lasso/ridge/polynomial regression in one class hierarchy.

#### Kernel methods, SVMs & Gaussian processes  ·  Working

**Question.** How do you learn nonlinear decision boundaries and calibrated uncertainty in infinite-dimensional feature spaces?  
**You have it when** you can explain the kernel trick, max-margin SVMs, RKHS, and Gaussian process posterior mean and variance.  
**Needs.** Linear & generalized linear models · Statistical learning theory & double descent  
**Unlocks.** Bandits, exploration & Bayesian optimization  

**Papers.**

- ★ [Support-Vector Networks](https://doi.org/10.1007/BF00994018) — Cortes & Vapnik (1995). Maximum-margin classifiers and kernels: the strongest pre-deep-learning model.
- ★ [Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/) — Rasmussen & Williams (2006). The canonical reference for nonparametric Bayesian regression and kernel-based uncertainty estimation.
- [Nonlinear Component Analysis as a Kernel Eigenvalue Problem](https://doi.org/10.1162/089976698300017467) — Schölkopf, Smola & Müller (1998). Extended PCA into nonlinear reproducing kernel Hilbert spaces via the kernel trick.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · SVMs & kernels notes — Dual problem and Mercer's theorem
- *Books*
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 6–7 · Kernel methods & sparse kernel machines — Bishop's canonical treatment
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 17 · Kernel methods & GPs — Modern probabilistic treatment

#### Trees, ensembles & tabular ML  ·  Core

**Question.** Why do gradient-boosted trees — and now tabular foundation models — still dominate structured data?  
**You have it when** you can build and tune Random Forests, XGBoost/LightGBM/CatBoost, and know when TabPFN v2 beats hand-tuned GBDTs.  
**Now (Nov 2026).** TabPFN v2 (Nature 2025) brought in-context tabular foundation models to small/medium datasets, competing directly with tuned XGBoost and CatBoost.  
**Needs.** Probability, information & loss  
**Unlocks.** Feature engineering, data & explainability  

**Papers.**

- ★ [Random Forests](https://doi.org/10.1023/A:1010933404324) — Breiman (2001). Bagged decision trees with random features; still a default for tabular data.
- ★ [XGBoost: A Scalable Tree Boosting System](https://arxiv.org/abs/1603.02754) — Chen & Guestrin (2016). Gradient-boosted trees, engineered; what wins on tables before any network.
- ★ [Greedy Function Approximation: A Gradient Boosting Machine](https://doi.org/10.1214/aos/1013203451) — Jerome H. Friedman (2001). Invented gradient boosting — the algorithmic parent of XGBoost, LightGBM, and CatBoost.
- [Support-Vector Networks](https://doi.org/10.1007/BF00994018) — Cortes & Vapnik (1995). Maximum-margin classifiers and kernels: the strongest pre-deep-learning model.
- [Accurate Predictions on Small Data with a Tabular Foundation Model (TabPFN v2)](https://www.nature.com/articles/s41586-024-08328-6) — Hollmann et al. (2025). Nature 2025: a pretrained in-context transformer that matches or beats tuned GBDTs on small-to-medium tabular datasets in seconds.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Linear models, SVMs, ensembles — The maths
  - **[Stanford CS221](https://cs221.stanford.edu/)** · Machine-learning module — Linear predictors and losses, quickly
  - **[MIT 6.390](https://introml.mit.edu/)** · Notes · regression, classification — Concise and current
  - **[CMU 10-301/601](https://www.mlcourse.org/10601)** · Decision trees, linear models and ensembles lectures — The classical toolkit
  - **[Berkeley CS189/289A](https://eecs189.org/)** · Regression, classification and decision-tree lectures — With Berkeley's mathematical bent
  - **[Harvard CS50 AI](https://cs50.harvard.edu/ai/)** · Learning week — Classical ML with a project
  - **[Cornell CS4780](https://www.cs.cornell.edu/courses/cs4780/2018fa/)** · Lectures and notes · perceptron to boosting — Classical models with intuition and proofs
  - **[Cornell CS 5785](https://github.com/kuleshov/cornell-cs5785-2025-applied-ml)** · Lecture notebooks · supervised learning algorithms — Each algorithm with maths and code together
  - **[Caltech CS156](https://work.caltech.edu/telecourse)** · Linear-model, SVM and kernel lectures — Classical models, tightly argued
  - **[Coursera · DeepLearning.AI · Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)** · Courses 1–2 · regression, classification & decision trees — The clearest practical entry point to classical ML
  - **[Kaggle Learn · Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning)** · Decision trees & Random Forests in scikit-learn — Zero-setup hands-on classical ML start
  - **[Kaggle Learn · Intermediate Machine Learning (XGBoost & Pipelines)](https://www.kaggle.com/learn/intermediate-machine-learning)** · XGBoost gradient boosting on real tabular competitions — Hands-on mastery of the tabular workhorse
  - **[YouTube · StatQuest · Machine Learning, Statistics & Neural Networks](https://www.youtube.com/@statquest)** · Decision Trees, Random Forests, AdaBoost & XGBoost series — Best step-by-step XGBoost derivation on YouTube
  - **[Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions)** · Tabular/Playground comps — validation discipline against a hidden private leaderboard
- *Books*
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Classification, trees & boosting chapters — The classical toolkit with labs
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 9, 12 · linear regression; support vector machines — Two classical models derived end to end
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Ch. 3–4, 9–10, 15 · linear methods, trees, boosting, random forests — The derivations ISLR leaves out
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 3–4, 6–7 · linear models, kernels, SVMs — Classical models as Bayesian inference
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 9–11, 18 · discriminant analysis, logistic and linear regression, trees and ensembles — Classical models, current notation
  - **[Understanding ML](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/)** · Ch. 9–10, 15 · linear predictors, boosting, SVMs — The same models, with their guarantees
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Part I · classification, linear models, trees, ensembles with Scikit-Learn — Fit, tune and compare every classical model in code
  - **[Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book)** · Ch. 2–7 · perceptron to ensembles — Each classical algorithm coded before the library call
  - **[100-Page ML Book](https://themlbook.com/)** · Ch. 3 · fundamental algorithms — Five models in twenty pages
  - **[Molnar · Interpretable ML](https://christophm.github.io/interpretable-ml-book/)** · Interpretable models; SHAP; permutation importance — Explaining the classical baseline you ship
  - **[Russell & Norvig · AIMA](https://aima.cs.berkeley.edu/)** · Ch. 19 · learning from examples — Classical learning in the wider AI picture
  - **[Why Machines Learn](https://anilananthaswamy.com/why-machines-learn)** · Perceptron, nearest-neighbour and SVM chapters — Each idea with the person who found it
  - **[Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch)** · Ch. 17 decision trees — ID3 written in plain Python.
  - **[ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch)** · decision_tree.py, random_forest.py, gradient_boosting.py, xgboost.py — Trees and boosting with no sklearn in the way.
- *Videos & visual guides*
  - **[StatQuest](https://statquest.org/video-index/)** · Regression, trees, random forests, gradient boosting and XGBoost videos — Each algorithm worked by hand
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · ML Specialization · courses 1–2 — Regression, classification and trees for beginners
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 20, 38, 138 — Decision tree, AdaBoost and Gini split as tiny katas.
- *Essays & practitioner shelves*
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · When to use a classifier instead — The classifier-vs-LLM decision

#### Feature engineering, data & explainability  ·  Working

**Question.** How do you turn messy real-world tables into signal — and explain individual predictions?  
**You have it when** you can handle missingness, leakage, class imbalance, target encoding, and audit feature attributions with SHAP and permutation importance.  
**Needs.** Trees, ensembles & tabular ML · Model selection, calibration & evaluation  

**Papers.**

- ★ [A Unified Approach to Interpreting Model Predictions (SHAP)](https://arxiv.org/abs/1705.07874) — Lundberg & Lee (2017). Unified feature attribution methods via game-theoretic Shapley values with exact fast TreeSHAP.
- ★ [“Why Should I Trust You?”: Explaining the Predictions of Any Classifier (LIME)](https://arxiv.org/abs/1602.04938) — Ribeiro, Singh & Guestrin (2016). Local surrogate explanations for black-box classifiers and regressors.
- [SMOTE: Synthetic Minority Over-sampling Technique](https://arxiv.org/abs/1106.1813) — Chawla et al. (2002). Classic technique for handling severe class imbalance in tabular datasets.

**Where it is taught.**

- *University courses*
  - **[Kaggle Learn · Feature Engineering](https://www.kaggle.com/learn/feature-engineering)** · Whole course · mutual information, creating features & target encoding — High-signal tabular feature engineering
  - **[Kaggle Learn · Machine Learning Explainability (SHAP & Permutation)](https://www.kaggle.com/learn/machine-learning-explainability)** · Whole course · permutation importance, PDP & SHAP values — Concrete model explainability in code
- *Books*
  - **[Molnar · Interpretable ML](https://christophm.github.io/interpretable-ml-book/)** · SHAP, LIME & permutation importance chapters — The interpretability reference
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Ch. 2–3 · End-to-end ML & pipelines — Practical scikit-learn workflow
  - **[Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book)** · Ch. 5 · Feature engineering & data leakage — Production perspective

### ML · Unsupervised & probabilistic

*Structure, latents & uncertainty.*

#### Clustering, mixture models & EM  ·  Working

**Question.** How do you discover groups and latent sub-populations without labels?  
**You have it when** you can implement k-means and Gaussian Mixture Models via Expectation–Maximization, and choose between centroid, density (DBSCAN), and hierarchical methods.  
**Needs.** Probability, information & loss · Linear algebra, calculus & optimization  
**Unlocks.** Bayesian inference, graphical models & MCMC  

**Papers.**

- ★ [Maximum Likelihood from Incomplete Data via the EM Algorithm](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x) — Dempster, Laird & Rubin (1977). Formalized Expectation–Maximization for latent-variable models including GMMs and HMMs.
- ★ [A Density-Based Algorithm for Discovering Clusters in Large Spatial Databases with Noise](https://cdn.aaai.org/KDD/1996/KDD96-037.pdf) — Ester, Kriegel, Sander & Xu (1996). Density-based clustering that discovers arbitrary shapes and outliers without pre-specifying k.
- [k-means++: The Advantages of Careful Seeding](https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf) — Arthur & Vassilvitskii (2007). Probabilistic seeding that gives k-means O(log k)-competitive guarantees and is the universal default.

**Where it is taught.**

- *Books*
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 9 · Mixture models and EM — The clearest derivation of EM
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 21 · Clustering — K-means, hierarchical, GMMs
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Ch. 14 · Unsupervised learning — Statistical perspective
  - **[Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/)** · Ch. 4 k-means — k-means from the norm up, before any library.
  - **[Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch)** · Ch. 20 — k-means and bottom-up clustering.
  - **[ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch)** · k_means.py, gaussian_mixture_model.py — EM written out in full.

#### Dimensionality reduction & manifold learning  ·  Working

**Question.** How do you compress high-dimensional data while preserving variance or local geometry?  
**You have it when** you can derive PCA via SVD, contrast linear projections (PCA, ICA, NMF) with nonlinear neighborhood embeddings (t-SNE, UMAP), and avoid projection myths.  
**Needs.** Linear algebra, calculus & optimization · Probability, information & loss  

**Papers.**

- ★ [Visualizing Data using t-SNE](https://jmlr.org/papers/v9/vandermaaten08a.html) — van der Maaten & Hinton (2008). Heavy-tailed Student-t neighborhood embedding for visualizing high-dimensional clusters.
- ★ [UMAP: Uniform Manifold Approximation and Projection for Dimension Reduction](https://arxiv.org/abs/1802.03426) — McInnes, Healy & Melville (2018). Riemannian-geometry manifold projection that scales cleanly and preserves broader structure than t-SNE.
- [Learning the Parts of Objects by Non-negative Matrix Factorization](https://doi.org/10.1038/44565) — Lee & Seung (1999). Parts-based additive matrix decomposition widely used in topic modeling and audio/image factorizations.
- [Nonlinear Component Analysis as a Kernel Eigenvalue Problem](https://doi.org/10.1162/089976698300017467) — Schölkopf, Smola & Müller (1998). Extended PCA into nonlinear reproducing kernel Hilbert spaces via the kernel trick.

**Where it is taught.**

- *University courses*
  - **[Kaggle Learn · Feature Engineering](https://www.kaggle.com/learn/feature-engineering)** · PCA for feature discovery — Practical dimensionality reduction
  - **[YouTube · StatQuest · Machine Learning, Statistics & Neural Networks](https://www.youtube.com/@statquest)** · PCA, t-SNE & UMAP clearly explained — Visual manifold and projection intuition
  - **[fast.ai · Computational Linear Algebra for Coders](https://github.com/fastai/numerical-linear-algebra)** · Notebook 3 (robust PCA) — PCA beyond the textbook: low-rank + sparse split on real video.
  - **[Coursera · Imperial College London · Mathematics for Machine Learning](https://www.coursera.org/specializations/mathematics-machine-learning)** · Course 3 PCA assignment — Derive, then implement PCA via projections.
- *Books*
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 10 · Dimensionality reduction with PCA — Clean geometric derivation
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 20 · Dimensionality reduction — PCA, factor analysis, t-SNE, UMAP
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Ch. 12 · Unsupervised learning & PCA — Applied intuition
  - **[Machine Learning Refined (2nd ed.)](https://mlrefined.com/)** · Ch. 8 — PCA and k-means as optimization problems.

#### Bayesian inference, graphical models & MCMC  ·  Deep

**Question.** How do you represent structured dependencies and infer intractable posteriors?  
**You have it when** you can read Bayesian networks and factor graphs, explain the ELBO in variational inference, and contrast HMC/NUTS sampling with amortized VI.  
**Needs.** Probability, information & loss · Clustering, mixture models & EM  

**Papers.**

- ★ [Variational Inference: A Review for Statisticians](https://arxiv.org/abs/1601.00670) — Blei, Kucukelbir & McAuliffe (2017). The clearest modern guide to turning intractable posterior inference into ELBO optimization.
- ★ [The No-U-Turn Sampler: Adaptively Setting Path Lengths in Hamiltonian Monte Carlo](https://arxiv.org/abs/1111.4246) — Hoffman & Gelman (2014). Made gradient-based HMC practical without manual step-length tuning (powers Stan and PyMC).
- [Probabilistic Reasoning in Intelligent Systems](https://dl.acm.org/doi/book/10.5555/534975) — Judea Pearl (1988). Introduced Bayesian networks and belief propagation, uniting probability with structured AI reasoning.
- [Latent Dirichlet Allocation](https://jmlr.org/papers/v3/blei03a.html) — Blei, Ng & Jordan (2003). Canonical hierarchical Bayesian topic model and landmark showcase for variational inference.
- [Mixture Density Networks](https://publications.aston.ac.uk/id/eprint/373/) — Christopher M. Bishop (1994). Combined neural networks with Gaussian mixture outputs to model multimodal conditional probability distributions.

**Where it is taught.**

- *Books*
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 8 & 10–11 · Graphical models, VI & sampling — Bishop's gold standard
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Part II · Inference (VI, MCMC, HMC) — Modern probabilistic inference
  - **[MacKay · ITILA](http://www.inference.org.uk/mackay/itila/)** · Part IV · Monte Carlo & variational methods — Deep intuition
  - **[Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/)** · Ch. 3 · Bayesian networks and probabilistic graphical reasoning — Where Pearl's graphical models came from and what they represent
  - **[Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/)** · Ch. 7–18 — Bayesian inference without a black-box sampler.
  - **[Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)** · Notebooks 02–03, 12 — Bayes' rule as a running filter, then as particles.

### ML · Sequential, causal & time

*Decisions, interventions & dynamics.*

#### Reinforcement learning fundamentals  ·  Working

**Question.** How does an agent learn from reward instead of labels?  
**You have it when** you can write a policy-gradient update and explain why RLHF and GRPO are policy gradients.  
**Needs.** Probability, information & loss  
**Unlocks.** Deep RL: DQN, PPO, actor-critic & AlphaZero · Preference alignment: RLHF, DPO · World models & embodied agents (VLA)  

**Papers.**

- ★ [Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning](https://doi.org/10.1007/BF00992696) — Williams (1992). REINFORCE: the policy gradient every RLHF and GRPO loss descends from.
- ★ [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347) — Schulman, Wolski, Dhariwal, Radford & Klimov (2017). The RL algorithm behind RLHF; trust regions made practical.
- [Playing Atari with Deep Reinforcement Learning](https://arxiv.org/abs/1312.5602) — Mnih et al. (2013). Deep RL from pixels; the start of deep reinforcement learning.
- [Mastering the game of Go with deep neural networks and tree search](https://www.nature.com/articles/nature16961) — Silver et al. (2016). Policy and value networks plus search: the template that test-time compute still follows.
- [Learning to Predict by the Methods of Temporal Differences](https://doi.org/10.1007/BF00115009) — Richard S. Sutton (1988). Introduced TD(λ) — bootstrapping value predictions from subsequent predictions without waiting for episode end.
- [Q-Learning](https://doi.org/10.1007/BF00992698) — Watkins & Dayan (1992). Proved convergence of off-policy model-free action-value learning.

**Where it is taught.**

- *University courses*
  - **[Stanford CS234](https://web.stanford.edu/class/cs234/)** · Policy gradient & PPO lectures — The course
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L4 · RL with LLMs — From PPO to GRPO in one lecture
  - **[Stanford CS224R](https://cs224r.stanford.edu/)** · Imitation learning, policy gradient and actor-critic lectures — A current deep-RL sequence with homework
  - **[Stanford CS221](https://cs221.stanford.edu/)** · Markov decision processes and RL modules — States, rewards and policies from the planning side
  - **[Berkeley CS285](https://rail.eecs.berkeley.edu/deeprlcourse/)** · Policy gradient, actor-critic and Q-learning lectures — The derivations that PPO and GRPO rest on
  - **[Berkeley CS188](https://inst.eecs.berkeley.edu/~cs188/)** · MDP and reinforcement-learning lectures; project 3 — Value iteration and Q-learning you can watch play
  - **[UCL · Reinforcement Learning Lecture Series](https://www.youtube.com/playlist?list=PLqYmG7hTraZDVH599EItlEWsUOsJbAodm)** · Lectures 1–9 · MDPs to policy gradients and actor-critic — The reference lectures, by the people who wrote the algorithms
  - **[UCL · Reinforcement Learning (David Silver)](https://davidstarsilver.wordpress.com/teaching/)** · Lectures 1–7 · MDPs, dynamic programming, model-free control, policy gradient — Still the clearest introduction
  - **[Coursera · DeepLearning.AI · Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction)** · Course 3 · recommender systems & intro RL — Intuitive first exposure to state-action values
  - **[Hugging Face Learn · Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/)** · Units 1–2 · MDPs, value functions & Q-learning — Accessible hands-on RL fundamentals
  - **[Kaggle Learn · Intro to Game AI and Reinforcement Learning](https://www.kaggle.com/learn/intro-to-game-ai-and-reinforcement-learning)** · Whole course · game search & reinforcement learning agents — Playable RL intro in the browser
  - **[YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL)** · week01–03 — Tabular RL with autograded homework.
- *Books*
  - **[Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html)** · Ch. 3 MDPs · Ch. 13 policy gradients — The textbook
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 34–35 · decision making under uncertainty; reinforcement learning — RL as probabilistic inference
  - **[Russell & Norvig · AIMA](https://aima.cs.berkeley.edu/)** · Ch. 17, 22 · Markov decision processes; reinforcement learning — MDPs introduced from planning
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 19 · reinforcement learning — A compact deep-RL chapter
  - **[Murphy · RL Overview](https://arxiv.org/abs/2412.05265)** · Value-based and policy-based chapters — Sutton & Barto's content at 2025 speed
  - **[Zhao · Math of RL](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning)** · Ch. 1–3, 9 · Bellman equations; policy gradient methods — The cleanest derivation of the policy gradient
  - **[The Alignment Problem](https://brianchristian.org/the-alignment-problem/)** · Part II · agency — Reward, shaping and curiosity as a story
  - **[Russell · Human Compatible](https://people.eecs.berkeley.edu/~russell/hc.html)** · Ch. 2, 7 · utility, rewards and inverse reinforcement learning — Why optimizing a proxy reward diverges from human intent
  - **[ARENA 3.0 (Tutorials)](https://www.arena.education/)** · Ch. 2 · DQN, PPO and RLHF coding labs — Implement RL algorithms against automated tests
  - **[Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction)** · chapter04 grid_world.py, chapter06 cliff_walking.py — Reproducing the book's figures is the check that your algorithm is right.
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · Deep RL Course — Hands-on RL
  - **[Spinning Up in Deep RL](https://spinningup.openai.com/)** · Introduction to RL parts 1–3 · the PPO page — Policy gradients derived in three pages, then PPO as code
  - **[ARENA](https://github.com/callummcdougall/ARENA_3.0)** · Chapter 2 · DQN and PPO — RL implemented, not just read
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 133, 142, 157 — Bellman updates and Q-learning in under 40 lines.

#### Bandits, exploration & Bayesian optimization  ·  Working

**Question.** How do you balance exploring unknown options with exploiting the best one found so far?  
**You have it when** you can implement ε-greedy, UCB, Thompson sampling, and contextual bandits, and use Gaussian-process Bayesian optimization for expensive black-box tuning.  
**Needs.** Probability, information & loss · Kernel methods, SVMs & Gaussian processes  

**Papers.**

- ★ [Finite-time Analysis of the Multiarmed Bandit Problem](https://doi.org/10.1023/A:1013689704352) — Auer, Cesa-Bianchi & Fischer (2002). UCB1: optimism in the face of uncertainty with logarithmic finite-time regret bounds.
- ★ [A Contextual-Bandit Approach to Personalized News Article Recommendation](https://arxiv.org/abs/1003.0146) — Li, Chu, Langford & Schapire (2010). Brought contextual bandits into large-scale online recommendation and routing systems.
- [Practical Bayesian Optimization of Machine Learning Algorithms](https://arxiv.org/abs/1206.2944) — Snoek, Larochelle & Adams (2012). Established Gaussian-process Bayesian optimization for expensive hyperparameter tuning.

**Where it is taught.**

- *University courses*
  - **[Stanford CS234](https://web.stanford.edu/class/cs234/)** · Exploration & bandits lectures — Regret bounds and algorithms
  - **[YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL)** · week05_explore — Thompson sampling and UCB for bandits.
- *Books*
  - **[Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html)** · Ch. 2 · Multi-armed bandits — Essential starting point
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 34 · Bandits & Bayesian optimization — Unified modern view
  - **[Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction)** · chapter02 ten_armed_testbed.py — ε-greedy, UCB and gradient bandits on the classic testbed.

#### Causal inference, DAGs & counterfactuals  ·  Deep

**Question.** When does correlation fail, and how do you estimate what happens if you intervene?  
**You have it when** you can draw a causal DAG, apply the backdoor criterion, distinguish ATE from CATE, and run Double/Debiased ML or difference-in-differences.  
**Needs.** Probability, information & loss · Linear & generalized linear models  

**Papers.**

- ★ [Causal Diagrams for Empirical Research](https://doi.org/10.1093/biomet/82.4.669) — Judea Pearl (1995). Introduced do-calculus and the backdoor/frontdoor criteria for identifying causal effects from graphs.
- ★ [Double/Debiased Machine Learning for Treatment and Structural Parameters](https://arxiv.org/abs/1608.00060) — Chernozhukov et al. (2018). Uses cross-fitting and Neyman orthogonality so arbitrary ML models can estimate valid causal effects.
- [Estimation of Regression Coefficients When Some Regressors are Not Always Observed](https://doi.org/10.1080/01621459.1994.10476818) — Robins, Rotnitzky & Zhao (1994). Foundation of inverse-propensity weighting and doubly robust treatment-effect estimators.

**Where it is taught.**

- *University courses*
  - **[Stanford CS229](https://cs229.stanford.edu/)** · Causal & counterfactual discussions — Applied framing
- *Books*
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 36 · Causality — SCM, do-calculus & uplift
  - **[Patterns, Predictions, and Actions](https://mlstory.org/)** · Causality & feedback chapters — ML-native causal reasoning
  - **[Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/)** · Ch. 1, 3–4, 8 · Ladder of Causation, causal diagrams, backdoor criterion and counterfactuals — The conceptual foundation of causal reasoning before formal do-calculus

#### Time series, state spaces & forecasting  ·  Working

**Question.** How do you model temporal autocorrelation, seasonality, regimes, and anomalies without leaking future data?  
**You have it when** you can build rolling-origin backtests, state-space / Kalman and ARIMA baselines, GBDT lag models, and evaluate probabilistic time-series foundation models.  
**Now (Nov 2026).** Zero-shot time-series foundation models (Chronos, TimesFM, Moirai) now rival tuned statistical & GBDT forecasters on cold-start series — always benchmark against seasonal naive.  
**Needs.** Linear & generalized linear models · Model selection, calibration & evaluation  

**Papers.**

- ★ [A New Approach to Linear Filtering and Prediction Problems](https://doi.org/10.1115/1.3662552) — Rudolf E. Kálmán (1960). The Kalman filter — recursive optimal Bayesian filtering for linear Gaussian state-space systems.
- ★ [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) — Ansari et al. (2024). Tokenizes scaled time series into discrete bins so language-model architectures forecast zero-shot.
- [A Decoder-Only Foundation Model for Time-Series Forecasting](https://arxiv.org/abs/2310.10688) — Das et al. (2024). Patch-based decoder-only foundation model achieving strong zero-shot forecasting across domains.

**Where it is taught.**

- *University courses*
  - **[Kaggle Learn · Time Series Forecasting](https://www.kaggle.com/learn/time-series)** · Whole course · trend, seasonality, lags & hybrid forecasting — Practical tabular time-series engineering
- *Books*
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 8–9 · State-space models & HMMs/Kalman — Probabilistic temporal models
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Time-series forecasting chapters — Practical backtesting
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Time-ordered validation notes — Avoiding temporal leakage
  - **[Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python)** · Notebooks 04–08 — State-space models learned by writing predict/update yourself.

## Deep Learning

*How do stacked differentiable layers learn their own features?* Gradients through millions of parameters, and architectures that train. **Authoritative taxonomy base:** Goodfellow, Bengio & Courville (Deep Learning) · Prince (UDL, 2023–26) · Bishop & Bishop (DL, 2024) · Bronstein et al. (Geometric DL). *+ Muon orthogonalized optimizers, JEPA / DINOv3 self-supervision & rectified flow matching.* Sub-areas: Mechanics & theory · Architectures & modalities · Self-supervision, generation & control.

### DL · Mechanics & theory

*Gradients, stability & scaling geometry.*

#### Backprop & autograd  ·  Core

**Question.** How does a network get a gradient for every weight?  
**You have it when** you can write backward() for add, mul, tanh and matmul and check it numerically.  
**Needs.** Probability, information & loss · Linear algebra, calculus & optimization  
**Unlocks.** Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual  

**Papers.**

- ★ [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0) — Rumelhart, Hinton & Williams (1986). The paper that made deep networks trainable: the chain rule, applied efficiently.
- [Gradient-Based Learning Applied to Document Recognition](https://doi.org/10.1109/5.726791) — LeCun, Bottou, Bengio & Haffner (1998). The full pipeline: data, architecture, gradients and error analysis.

**Where it is taught.**

- *University courses*
  - **[Stanford CS231n](https://cs231n.github.io/)** · Notes · backpropagation — Gradient flow, written
  - **[MIT 6.390](https://introml.mit.edu/)** · Notes · neural networks, backpropagation — Backprop in MIT's notation
  - **[CMU 10-202](https://modernaicourse.org/)** · Neural networks and backpropagation lectures — From scratch, with graded notebooks
  - **[CMU 11-785](https://deeplearning.cs.cmu.edu/)** · Backpropagation lectures and HW1 (write your own autograd) — The most thorough treatment in any course
  - **[CMU 10-714](https://dlsyscourse.org/)** · Automatic differentiation lectures and HW1 — Reverse-mode autodiff as a framework, not a toy
  - **[NYU DS-GA 1008](https://atcold.github.io/NYU-DLSP21/)** · Backpropagation and gradient-descent lectures — From one of backprop's authors
  - **[Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)** · Backpropagation lecture and assignment 2 — Computational graphs done slowly
  - **[Toronto CSC413/2516](https://github.com/craffel/csc413-2516-deep-learning-fall-2026)** · Backpropagation and automatic differentiation lectures — Careful notes
  - **[Tübingen · Deep Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij3NTWIdtMbfvX7Z-4WEXRqD)** · Computation-graph and backpropagation lectures — Clean slides, exact notation
  - **[Geneva · Deep Learning Course](https://fleuret.org/dlc/)** · Lectures 3–4 · backpropagation, autograd — Precise and compact
  - **[TUM IN2346](https://www.3dunderstanding.org/i2dl-w26/)** · Backpropagation lectures — A first exposure, well paced
  - **[Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)** · Course 1 · neural networks & backprop in NumPy — Builds intuition before touching a framework
  - **[YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** · Lecture 1 · micrograd scalar autograd & backprop from scratch — Permanent intuition for backpropagation
  - **[YouTube · 3Blue1Brown · Deep Learning, Transformers & Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)** · Gradient descent & backpropagation chapters — Visual credit assignment across layers
  - **[YouTube · freeCodeCamp × Daniel Bourke · PyTorch for Deep Learning & Machine Learning (25-Hour Full Course)](https://www.youtube.com/watch?v=V_xro1bcAuA)** · Tensors, gradients & the PyTorch training loop — Zero-to-confident PyTorch fundamentals
  - **[fast.ai · Practical Deep Learning for Coders (Parts 1 & 2)](https://course.fast.ai/)** · Part 2 · Deep Learning Foundations to Stable Diffusion — Implement backprop and training loops from scratch
  - **[Udemy · Zero To Mastery · PyTorch for Deep Learning Bootcamp](https://www.udemy.com/course/pytorch-for-deep-learning/)** · PyTorch tensors, autograd & training loops — Muscle memory for writing clean PyTorch
  - **[Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/)** · Module 1 autodiff + Module 2 tensor backward — Moves from scalar to tensor autograd with tests at every step.
- *Books*
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Gradients & initialisation chapter — The maths
  - **[Dive into DL 2e](https://d2l.ai/)** · Automatic differentiation section — Runnable
  - **[Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/)** · Automatic differentiation chapter — Forward and reverse mode, cleanly
  - **[Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book)** · Ch. 11–13 · a multilayer network from scratch; PyTorch mechanics — Backprop by hand, then autograd
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 6 · deep feedforward networks (6.5 back-propagation) — Backprop as an algorithm on a computational graph
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Ch. 8 · backpropagation — Including automatic differentiation
  - **[Little Book of DL](https://fleuret.org/public/lbdl.pdf)** · Ch. 3 · training (3.4 backpropagation) — The essentials without the padding
  - **[fastai book](https://github.com/fastai/fastbook)** · Ch. 4, 17 · MNIST from scratch; a neural net from the foundations — SGD written by hand before the framework
  - **[Nielsen · NN & DL](http://neuralnetworksanddeeplearning.com/)** · Ch. 1–2 · learning with gradient descent; how backpropagation works — The most patient derivation of backprop there is
  - **[Why Machines Learn](https://anilananthaswamy.com/why-machines-learn)** · Backpropagation chapter — How the algorithm was discovered and forgotten, twice
  - **[Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles)** · Zero-loop tensor ops for clean differentiable code — Write PyTorch code that compiles and vectorises cleanly
  - **[Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact)** · Core tracer + VJP table — Bridges the math stage to the autograd you use in dl-gen.
  - **[micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd)** · engine.py: Value, topological sort, backward() — The whole of backprop in one readable file.
  - **[Autodiff Puzzles](https://github.com/srush/Autodiff-Puzzles)** · All puzzles — Drills the index-level Jacobian thinking that tensor backward passes need.
  - **[microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/)** · Autograd section — Shows micrograd is enough to train a transformer.
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Ep. 1 · micrograd — Autograd built from a scalar up
  - **[3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks)** · Neural networks ch. 3–4 — The picture of backprop
  - **[colah's blog](https://colah.github.io/)** · [Calculus on Computational Graphs: Backpropagation](https://colah.github.io/posts/2015-08-Backprop/) — Why reverse mode is the cheap direction
  - **[StatQuest](https://statquest.org/video-index/)** · Neural networks series · backpropagation step by step — Backprop with real numbers
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · Deep Learning Specialization · course 1 — A network and its gradients in NumPy
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 25, 26, 219, 220 — Single-neuron backprop and softmax/CE derivatives with tests.
  - **[build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** · Build your own Neural Network — many-language from-scratch NN implementations

#### Optimisation & training stability  ·  Core

**Question.** Why does the loss go down — and why does it sometimes explode?  
**You have it when** you can explain SGD vs Adam(W), why init and normalisation matter, and read a loss curve.  
**Now (Nov 2026).** AdamW is still the default, but Muon-style orthogonalised optimisers are being used at LLM scale (2025–26).  
**Needs.** Backprop & autograd  
**Unlocks.** Deep learning theory: NTK, μP & feature learning · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · Deep RL: DQN, PPO, actor-critic & AlphaZero · The Transformer  

**Papers.**

- ★ [Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980) — Kingma & Ba (2014). The default optimizer; adaptive moments and the hyperparameters you actually tune.
- ★ [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) — He, Zhang, Ren & Sun (2015). Residual connections; the block that every Transformer still uses.
- [Understanding the difficulty of training deep feedforward neural networks](https://proceedings.mlr.press/v9/glorot10a.html) — Glorot & Bengio (2010). Initialization and the vanishing/exploding gradient story.
- [Dropout: A Simple Way to Prevent Neural Networks from Overfitting](https://jmlr.org/papers/v15/srivastava14a.html) — Srivastava, Hinton, Krizhevsky, Sutskever & Salakhutdinov (2014). Regularization by noise; the cleanest example of a generalization trick.
- [Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift](https://arxiv.org/abs/1502.03167) — Ioffe & Szegedy (2015). Normalization as a training stabilizer; the ancestor of LayerNorm and RMSNorm.
- [Layer Normalization](https://arxiv.org/abs/1607.06450) — Ba, Kiros & Hinton (2016). Normalisation per token instead of per batch; the norm every Transformer started with.
- [Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982) — Liu et al. (2025). An orthogonalised-update optimiser that challenges AdamW at LLM scale.
- [Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101) — Loshchilov & Hutter (2017). AdamW: weight decay done properly; the default LLM optimiser for eight years.
- [Delving Deep into Rectifiers: Surpassing Human-Level Performance on ImageNet Classification](https://arxiv.org/abs/1502.01852) — He et al. (2015). Kaiming initialisation: why ReLU networks need a different variance at init.
- [SOAP, Muon, and Beyond: Pushing LLM Pretraining Scales](https://arxiv.org/abs/2607.20548) — Khona et al. (2026). SOAP and Muon beat AdamW on multi-billion-parameter pretraining once stabilised at large batch.
- [Nested Learning: The Illusion of Deep Learning Architectures](https://arxiv.org/abs/2512.24695) — Behrouz et al. (2025). Frames architectures and optimisers as nested multi-timescale associative memories (NeurIPS 2025) to address continual learning.

**Where it is taught.**

- *University courses*
  - **[Stanford CS231n](https://cs231n.github.io/)** · Notes · optimisation; neural nets 2–3 — SGD, momentum, Adam, init
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L3 · Architectures & hyperparameters — Which knobs matter at LM scale
  - **[Stanford EE364A](https://ee364a.stanford.edu/)** · Lectures on convex functions, duality and descent methods — The optimisation vocabulary, from its author
  - **[MIT 18.065](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/)** · Gradient descent and SGD lectures — Convergence, momentum and conditioning with real matrices
  - **[MIT 6.7960](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/)** · Optimisation and training lectures — Graduate-level, current
  - **[CMU 11-785](https://deeplearning.cs.cmu.edu/)** · Optimisation and convergence lectures — Why training stalls, at length
  - **[Berkeley CS182/282A](https://berkeley-cs182.github.io/fa26/)** · Optimisation, initialisation and normalisation lectures — Why each training trick works
  - **[Toronto CSC413/2516](https://github.com/craffel/csc413-2516-deep-learning-fall-2026)** · Optimisation lectures — Curvature, momentum and Adam explained geometrically
  - **[Mila IFT6135](https://sites.google.com/view/ift6135b-h2026/course-description)** · Optimisation and regularisation lectures — Graduate depth
  - **[Tübingen · Deep Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij3NTWIdtMbfvX7Z-4WEXRqD)** · Optimisation and regularisation lectures — Each method motivated
  - **[Geneva · Deep Learning Course](https://fleuret.org/dlc/)** · Lecture 5 · initialisation and optimisation — Why each trick exists
  - **[UvA DL1/DL2](https://uvadlc-notebooks.readthedocs.io/)** · Tutorials 3–4 · activation functions; optimisation and initialisation — See the statistics that make training work
  - **[TUM IN2346](https://www.3dunderstanding.org/i2dl-w26/)** · Optimisation and training lectures — The standard recipe
  - **[Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)** · Course 2 · regularization, BatchNorm & Adam — Practical tuning recipes
  - **[Kaggle Learn · Intro to Deep Learning](https://www.kaggle.com/learn/intro-to-deep-learning)** · SGD, Adam, dropout & batch normalization — Diagnosing training curves interactively
  - **[YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** · Lectures 3–4 · activations, BatchNorm & gradient diagnostics — Seeing neural training dynamics live
- *Books*
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Fitting models chapter — Optimisers and their failures
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 7 · continuous optimisation — Gradient descent, momentum and convexity, before any network
  - **[Boyd · Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/)** · Ch. 2–5, 9 · convex functions, duality, unconstrained minimisation — The theory that gradient-method intuitions are borrowed from
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 8 · optimisation — First- and second-order methods with their assumptions
  - **[Patterns, Predictions, and Actions](https://mlstory.org/)** · Optimisation chapter — SGD as the working tool of prediction
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 7–8 · regularisation; optimisation for training deep models — Still the fullest treatment of why training is hard
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Ch. 7 · gradient descent — Optimisers and normalisation
  - **[Dive into DL 2e](https://d2l.ai/)** · Optimization (SGD through Muon) — Modern optimizers implemented and plotted
  - **[Chollet · DL with Python](https://deeplearningwithpython.io/)** · Fundamentals of machine learning chapter — Overfitting, evaluation and the universal workflow
  - **[fastai book](https://github.com/fastai/fastbook)** · Ch. 16 · the training process — Optimisers built step by step
  - **[Nielsen · NN & DL](http://neuralnetworksanddeeplearning.com/)** · Ch. 3, 5 · improving how networks learn; why deep networks are hard to train — Cross-entropy, initialisation and vanishing gradients
  - **[Principles of DL Theory](https://arxiv.org/abs/2106.10165)** · Ch. 2–5 · criticality and initialisation — Why exploding and vanishing signals are a tuning problem with a solution
  - **[DL Tuning Playbook](https://github.com/google-research/tuning_playbook)** · The whole playbook · choosing an optimiser, batch size and a tuning protocol — The scientific method applied to hyperparameters
  - **[modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt)** · Muon optimiser and learning-rate schedule commits — Why orthogonalised updates beat AdamW in practice
  - **[labml Annotated Papers](https://nn.labml.ai/)** · Annotated Adam, AdamW & Sophia — Optimiser update rules translated straight to code
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · makemore part 3 (activations, BatchNorm) — Diagnose a run by its statistics
  - **[Distill](https://distill.pub/)** · [Why Momentum Really Works](https://distill.pub/2017/momentum/) — Momentum explained with a model you can drag
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · Deep Learning Specialization · course 2 — Initialisation, Adam and tuning
- *Essays & practitioner shelves*
  - **[A Recipe for Training NNs](https://karpathy.github.io/2019/04/25/recipe/)** · A Recipe for Training Neural Networks — Training fails silently; this is the checklist that catches it

#### Deep learning theory: NTK, μP & feature learning  ·  Deep

**Question.** Why do overparameterized deep networks optimize smoothly and transfer hyperparameters across widths?  
**You have it when** you can contrast lazy (NTK) vs rich feature-learning regimes, explain Maximal Update Parametrization (μP), and trace loss-landscape geometry.  
**Now (Nov 2026).** μP and its extensions are standard in frontier pretraining to transfer learning rates from cheap proxy models to 100B+ runs without sweeping at scale.  
**Needs.** Optimisation & training stability · Statistical learning theory & double descent  

**Papers.**

- ★ [Neural Tangent Kernel: Convergence and Generalization in Neural Networks](https://arxiv.org/abs/1806.07572) — Jacot, Gabriel & Hongler (2018). Showed infinitely wide neural nets evolve as linear kernel machines under gradient descent.
- ★ [Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer (μP)](https://arxiv.org/abs/2203.03466) — Yang et al. (2022). Maximal Update Parametrization: tune learning rates on a small proxy model and transfer zero-shot to huge scale.
- [The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks](https://arxiv.org/abs/1803.03635) — Frankle & Carbin (2018). Dense networks contain sparse subnetworks that can train to full accuracy in isolation.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · Scaling & μP hyperparameter transfer notes — Practical LLM use
- *Books*
  - **[Principles of DL Theory](https://arxiv.org/abs/2106.10165)** · The whole book — Effective theory of deep networks
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 20 · Why does deep learning work? — Accessible synthesis

### DL · Architectures & modalities

*Grids, sequences, vision, 3D & graphs.*

#### Core architectures: MLP, CNN, RNN, residual  ·  Core

**Question.** Which inductive biases did deep learning try before the Transformer?  
**You have it when** you can say what convolution, recurrence and residual connections each assume about the data.  
**Needs.** Backprop & autograd  
**Unlocks.** Computer vision & 3D: ViT, detection, SAM & 3DGS · Graph neural networks & geometric deep learning · Self-supervised & contrastive learning · Neural LMs, seq2seq & attention  

**Papers.**

- ★ [ImageNet Classification with Deep Convolutional Neural Networks](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) — Krizhevsky, Sutskever & Hinton (2012). The GPU-trained CNN that started the deep-learning era.
- ★ [Long Short-Term Memory](https://doi.org/10.1162/neco.1997.9.8.1735) — Hochreiter & Schmidhuber (1997). Gated recurrence that carries information over long sequences.
- [Gradient-Based Learning Applied to Document Recognition](https://doi.org/10.1109/5.726791) — LeCun, Bottou, Bengio & Haffner (1998). The full pipeline: data, architecture, gradients and error analysis.
- [Deep Residual Learning for Image Recognition](https://arxiv.org/abs/1512.03385) — He, Zhang, Ren & Sun (2015). Residual connections; the block that every Transformer still uses.

**Where it is taught.**

- *University courses*
  - **[Stanford CS231n](https://cs231n.github.io/)** · CNN lectures and notes — Convolution, pictured
  - **[Stanford CS230](https://cs230.stanford.edu/)** · Sequence models & CNN lectures — Structured
  - **[MIT 6.S191](https://introtodeeplearning.com/)** · Lectures 1–3 · foundations, sequence modelling, convolution — The whole field in three hours
  - **[CMU 11-785](https://deeplearning.cs.cmu.edu/)** · CNN and RNN lectures — Each architecture derived
  - **[CMU 10-714](https://dlsyscourse.org/)** · Convolution, sequence-model and Transformer implementation lectures — Each layer implemented in your own framework
  - **[Berkeley CS182/282A](https://berkeley-cs182.github.io/fa26/)** · CNN and ResNet lectures — Inductive biases compared
  - **[NYU DS-GA 1008](https://atcold.github.io/NYU-DLSP21/)** · CNN and RNN lectures and practicals — Architectures with animated notebooks
  - **[Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)** · CNN architecture lectures — AlexNet to ResNet as a design story
  - **[Mila IFT6135](https://sites.google.com/view/ift6135b-h2026/course-description)** · Architecture lectures — CNNs, RNNs and attention
  - **[Tübingen · Deep Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij3NTWIdtMbfvX7Z-4WEXRqD)** · CNN and sequence-model lectures — The standard architectures
  - **[Geneva · Deep Learning Course](https://fleuret.org/dlc/)** · Convolution and residual-network lectures — With practicals
  - **[UvA DL1/DL2](https://uvadlc-notebooks.readthedocs.io/)** · Tutorial 5 · Inception, ResNet, DenseNet — Three architectures implemented
  - **[Oxford GeoDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/)** · Symmetry & equivariance blueprint lectures — Unifies CNNs, GNNs and Transformers from first principles
  - **[Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)** · Course 4 · CNNs & ResNets — Visual architectures with notebooks
  - **[Kaggle Learn · Intro to Deep Learning](https://www.kaggle.com/learn/intro-to-deep-learning)** · Dense networks & activations — Quick visual & interactive intro to neural nets
  - **[YouTube · Sebastian Raschka · Build an LLM from Scratch & STAT 453 Deep Learning](https://www.youtube.com/@SebastianRaschka)** · STAT 453 · Introduction to Deep Learning full course — Structured university lectures in PyTorch
  - **[YouTube · Aladdin Persson · PyTorch Tutorials & Paper Implementations from Scratch](https://www.youtube.com/@AladdinPersson)** · ResNet, VGG, Inception & RNNs coded from scratch — Fast PyTorch architecture drills
  - **[fast.ai · Practical Deep Learning for Coders (Parts 1 & 2)](https://course.fast.ai/)** · Part 1 · top-down computer vision, tabular & NLP models — Ship real models before the theory
  - **[Udemy · Zero To Mastery · PyTorch for Deep Learning Bootcamp](https://www.udemy.com/course/pytorch-for-deep-learning/)** · CNNs, transfer learning & ViT paper replication — Replicating a real architecture paper in PyTorch
  - **[Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/)** · Module 4 conv1d/conv2d, pooling — You write convolution and pooling, then train on MNIST.
- *Books*
  - **[Dive into DL 2e](https://d2l.ai/)** · CNN and RNN chapters — Every architecture, runnable
  - **[Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/)** · Convolutional and recurrent chapters — Each block as a design choice
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 13–15 · MLPs, CNNs, sequence models — Deep learning inside the same framework
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Part II · neural networks, CNNs and sequence models with PyTorch — The architectures as working code
  - **[Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book)** · Ch. 14–15 · CNNs and RNNs — In PyTorch
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 10–11 · convolutional and residual networks — Why each architecture trains
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 9–10 · convolutional networks; sequence modelling — The pre-Transformer architectures
  - **[Little Book of DL](https://fleuret.org/public/lbdl.pdf)** · Ch. 4–5 · model components; architectures — Every standard layer, one page each
  - **[Chollet · DL with Python](https://deeplearningwithpython.io/)** · Convolutional-network and sequence chapters — Working models first, explanation alongside
  - **[fastai book](https://github.com/fastai/fastbook)** · Ch. 13–14 · convolutions; ResNets — Top-down, train first
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Neural-network and convolutional chapters — CNNs from the signal-processing side
  - **[Mitchell · AI Guide](https://melaniemitchell.me/aibook/)** · Parts II–III · perceptrons, ConvNets and neural representations explained clearly — Conceptual clarity on what neural architectures compute and where they stall
  - **[micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd)** · nn.py: Neuron/Layer/MLP — Shows an MLP is just composed scalar ops.
- *Videos & visual guides*
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · The moment we stopped understanding AI (AlexNet) — What a convolutional network learns, layer by layer
- *Open courses & repos*
  - **[fast.ai](https://course.fast.ai/)** · Part 1 — Top-down, train first
  - **[TorchLeet](https://github.com/Exorust/TorchLeet)** · Basic/Easy PyTorch problems — Forces fluency writing layers and training loops by hand.

#### Computer vision & 3D: ViT, detection, SAM & 3DGS  ·  Working

**Question.** How do neural architectures localize objects, segment anything, and reconstruct 3D scenes?  
**You have it when** you can contrast CNN vs Vision Transformer backbones, explain anchor/DETR detection, promptable segmentation (SAM), and NeRF vs 3D Gaussian Splatting.  
**Now (Nov 2026).** Vision Transformers (ViT/DINOv3) and promptable foundation segmenters (SAM 2/3) unify 2D/video perception, while 3D Gaussian Splatting dominates real-time 3D scene reconstruction.  
**Needs.** Core architectures: MLP, CNN, RNN, residual · The Transformer  

**Papers.**

- ★ [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](https://arxiv.org/abs/2010.11929) — Dosovitskiy et al. (2020). Patches as tokens: the Transformer becomes a vision model.
- ★ [Segment Anything](https://arxiv.org/abs/2304.02643) — Kirillov et al. (2023). A promptable segmentation model and the data engine that built it.
- [Mask R-CNN](https://arxiv.org/abs/1703.06870) — He, Gkioxari, Dollár & Girshick (2017). Landmark two-stage framework unifying object detection and pixel-level instance segmentation.
- [End-to-End Object Detection with Transformers (DETR)](https://arxiv.org/abs/2005.12872) — Carion et al. (2020). Replaced hand-designed anchor boxes and NMS with set-prediction bipartite matching and Transformers.
- [NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis](https://arxiv.org/abs/2003.08934) — Mildenhall et al. (2020). Implicit neural volumetric rendering that sparked the modern 3D vision revolution.
- [3D Gaussian Splatting for Real-Time Radiance Field Rendering](https://arxiv.org/abs/2308.04079) — Kerbl, Kopanas, Leimkühler & Drettakis (2023). Explicit anisotropic 3D Gaussians achieving photorealistic real-time (>100 fps) novel-view synthesis.
- [ImageNet: A Large-Scale Hierarchical Image Database](https://doi.org/10.1109/CVPR.2009.5206848) — Deng, Dong, Socher, Li, Li & Fei-Fei (2009). 14M+ labeled images across 20k categories that catalyzed AlexNet and the modern deep learning revolution.

**Where it is taught.**

- *University courses*
  - **[Stanford CS231n](https://cs231n.github.io/)** · Detection, segmentation, ViT & 3D lectures — Canonical CV course
  - **[Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)** · Object detection & vision transformer lectures — Step-by-step code
  - **[Hugging Face Learn · Community Computer Vision Course](https://huggingface.co/learn/computer-vision-course/)** · CNNs, ViT, detection & segmentation in PyTorch/Transformers — Modern vision models end to end
  - **[Kaggle Learn · Computer Vision (CNNs)](https://www.kaggle.com/learn/computer-vision)** · Whole course · convolutions, pooling & pretrained backbones — Interactive visual CNN foundations
  - **[YouTube · freeCodeCamp × Daniel Bourke · PyTorch for Deep Learning & Machine Learning (25-Hour Full Course)](https://www.youtube.com/watch?v=V_xro1bcAuA)** · Computer vision CNNs, custom datasets & transfer learning — Hands-on vision model pipelines
- *Books*
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Detection, segmentation & 3D chapters — Modern MIT vision textbook
  - **[nanoVLM: the simplest VLM training repo](https://github.com/huggingface/nanoVLM)** · ViT module — A ViT you can read in one sitting.

#### Graph neural networks & geometric deep learning  ·  Deep

**Question.** How do you generalize convolutions and symmetries to graphs, molecules, and manifolds?  
**You have it when** you can write message-passing layers (GCN, GAT, MPNN), explain oversmoothing and 1-WL expressivity limits, and state why SE(3) equivariance matters for 3D science.  
**Needs.** Core architectures: MLP, CNN, RNN, residual · Linear algebra, calculus & optimization  

**Papers.**

- ★ [Semi-Supervised Classification with Graph Convolutional Networks](https://arxiv.org/abs/1609.02907) — Kipf & Welling (2017). Simple spectral-inspired neighborhood aggregation that launched modern deep learning on graphs.
- ★ [Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges](https://arxiv.org/abs/2104.13478) — Bronstein, Bruna, Cohen & Veličković (2021). The unifying Erlangener-program blueprint deriving CNNs, GNNs, and Transformers from symmetry and equivariance.
- [Graph Attention Networks](https://arxiv.org/abs/1710.10903) — Veličković et al. (2018). Brought self-attention weighting to graph neighborhoods without fixed graph structure.
- [Neural Message Passing for Quantum Chemistry](https://arxiv.org/abs/1704.01212) — Gilmer, Schoenholz, Riley, Vinyals & Dahl (2017). Unified graph neural architectures under the message-passing framework for molecular science.

**Where it is taught.**

- *University courses*
  - **[Oxford GeoDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/)** · Geometric Deep Learning lectures — Bronstein's Oxford/Proto-book course
  - **[YouTube · Aleksa Gordić · The AI Epiphany (Transformers, GNNs, Diffusion & Systems)](https://www.youtube.com/@TheAIEpiphany)** · Graph Attention Networks (GAT) & GNNs from scratch — One of the clearest GNN video series
- *Books*
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Ch. 13 · Graph neural networks — Clean textbook intro
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 13 · Graph neural networks — Visual diagrams

### DL · Self-supervision, generation & control

*SSL, generative models & deep RL.*

#### Self-supervised & contrastive learning  ·  Working

**Question.** How do models learn general visual and multimodal representations without human labels?  
**You have it when** you can contrast contrastive learning (SimCLR/CLIP), masked modeling (MAE), self-distillation (DINO), and joint-embedding predictive architectures (JEPA).  
**Now (Nov 2026).** DINOv2/v3 and V-JEPA 2 show frozen self-supervised visual encoders outperform supervised backbones across depth, segmentation, robotics, and world modeling.  
**Needs.** Core architectures: MLP, CNN, RNN, residual · Optimisation & training stability  

**Papers.**

- ★ [A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)](https://arxiv.org/abs/2002.05709) — Chen, Kornblith, Norouzi & Hinton (2020). Showed simple data augmentations + InfoNCE contrastive loss rival supervised ImageNet representations.
- ★ [Masked Autoencoders Are Scalable Vision Learners (MAE)](https://arxiv.org/abs/2111.06377) — He et al. (2021). Masking 75% of image patches yields scalable self-supervised Vision Transformers.
- [DINOv2: Learning Robust Visual Features without Supervision](https://arxiv.org/abs/2304.07193) — Oquab et al. (2023). Curated self-distillation producing general-purpose visual features that transfer out of the box.
- [DINOv3](https://arxiv.org/abs/2508.10104) — Siméoni et al. (2025). Self-supervised vision features at 7B scale that beat text-supervised encoders on dense tasks.
- [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) — LeCun (2022). The position paper behind JEPA: predict in representation space, not pixels or tokens.

**Where it is taught.**

- *University courses*
  - **[MIT 6.S978](https://mit-6s978.github.io/)** · Self-supervised visual learning lectures — Kaiming He's perspective
  - **[Berkeley CS294-158](https://sites.google.com/view/berkeley-cs294-158-sp24/home)** · Self-supervised & representation lectures — Deep unsupervised learning
- *Books*
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Self-supervised representation chapter — Textbook treatment
  - **[Simple implementation of OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP)** · Contrastive loss section — The InfoNCE objective behind CLIP and most embedding models.

#### Deep generative models: VAE, GAN, flows & diffusion  ·  Deep

**Question.** How does a network learn to generate, not just classify?  
**You have it when** you can contrast likelihood (VAE), adversarial (GAN) and denoising (diffusion) objectives.  
**Needs.** Optimisation & training stability  
**Unlocks.** Text-to-speech & voice design · Image & video generation in products · Music, audio & 3D/spatial generation · Diffusion language models  

**Papers.**

- ★ [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114) — Kingma & Welling (2013). Latent-variable generative models trained by backprop.
- ★ [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) — Ho, Jain & Abbeel (2020). Diffusion; the generative paradigm outside autoregressive LMs.
- [Generative Adversarial Networks](https://arxiv.org/abs/1406.2661) — Goodfellow et al. (2014). Generation as a two-player game.
- [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752) — Rombach et al. (2021). Diffusion in a compressed latent space: Stable Diffusion.
- [Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747) — Lipman et al. (2022). Regress a velocity field; the training objective behind recent image models.
- [Score-Based Generative Modeling through Stochastic Differential Equations](https://arxiv.org/abs/2011.13456) — Song et al. (2020). Diffusion and score matching as one continuous-time framework.
- [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598) — Ho & Salimans (2022). The guidance trick every text-to-image model uses to follow its prompt.
- [Scalable Diffusion Models with Transformers](https://arxiv.org/abs/2212.09748) — Peebles & Xie (2022). DiT: the U-Net replaced by a Transformer; the backbone of current image and video models.
- [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis](https://arxiv.org/abs/2403.03206) — Esser et al. (2024). Stable Diffusion 3: rectified flow at scale, the recipe most 2025–26 image models follow.
- [Mean Flows for One-step Generative Modeling](https://arxiv.org/abs/2505.13447) — Geng et al. (2025). One-step generation from scratch, without distillation.

**Where it is taught.**

- *University courses*
  - **[Stanford CS236](https://deepgenerativemodels.github.io/)** · Lectures · VAEs, flows, GANs, score-based models — The theory
  - **[MIT 6.S978](https://mit-6s978.github.io/)** · The whole course — Kaiming He's course
  - **[Stanford CME296](https://cme296.stanford.edu/)** · Diffusion and flow-matching lectures — The compact route into image generation
  - **[MIT 6.7960](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/)** · Generative-model lectures — Diffusion and autoregressive models together
  - **[MIT 6.S184](https://diffusion.csail.mit.edu/)** · Whole course · flow matching and diffusion from first principles — The shortest rigorous path to how current generators train
  - **[MIT 6.S191](https://introtodeeplearning.com/)** · Deep generative modelling lecture — VAEs and GANs introduced
  - **[CMU 10-423/623](https://www.mlcourse.org/10423)** · Diffusion-model unit — Text and image generation in the same course
  - **[Berkeley CS294-158](https://sites.google.com/view/berkeley-cs294-158-sp24/home)** · Autoregressive, flow, VAE, GAN and diffusion lectures — The most complete recorded course on generative models
  - **[NYU DS-GA 1008](https://atcold.github.io/NYU-DLSP21/)** · Energy-based models, VAEs and GANs lectures — Generation as shaping an energy function
  - **[Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)** · Generative-model lectures — VAEs, GANs and autoregressive models compared
  - **[Waterloo CS886](https://cs.uwaterloo.ca/~wenhuche/teaching/cs886/)** · Diffusion-model sessions — Image and video generation surveyed
  - **[Mila IFT6135](https://sites.google.com/view/ift6135b-h2026/course-description)** · Generative-model lectures — From the institute where GANs began
  - **[UvA DL1/DL2](https://uvadlc-notebooks.readthedocs.io/)** · Tutorials 8–12 · energy models, autoencoders, flows, autoregressive models — Each family as a runnable notebook
  - **[Hugging Face Learn · Diffusion Models Course](https://huggingface.co/learn/diffusion-course/)** · Units 1–2 · diffusion mechanics & from-scratch sampling — Intuitive code-first diffusion derivation
  - **[YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai)** · Coding Stable Diffusion from scratch in PyTorch — Complete latent diffusion architecture
  - **[YouTube · Aladdin Persson · PyTorch Tutorials & Paper Implementations from Scratch](https://www.youtube.com/@AladdinPersson)** · GANs, WGAN, CycleGAN & diffusion implementations — Clean reference implementations
  - **[fast.ai · Practical Deep Learning for Coders (Parts 1 & 2)](https://course.fast.ai/)** · Part 2 · building Stable Diffusion from scratch — Clear, code-first derivation of diffusion
- *Books*
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Generative-model chapters — Probability-first
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Part IV · VAEs, autoregressive models, flows, energy-based models, diffusion, GANs — Every family in one notation
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 14–18 · GANs, normalising flows, VAEs, diffusion — Each generative family in one chapter
  - **[Dive into DL 2e](https://d2l.ai/)** · Diffusion Models & Flow Matching — Gaussian paths, latent diffusion & discrete diffusion with code
  - **[Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/)** · Parts A–B · variational, score-based and flow-based views — One derivation that connects DDPM, score SDEs and flow matching
  - **[Flow Matching & Diffusion notes](https://arxiv.org/abs/2506.02070)** · The whole notes · ODEs/SDEs, flow matching, score matching, guidance — The shortest rigorous path to how current generators train
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Generative-model chapters — Generation as the inverse of perception
  - **[Foster · Generative DL](https://github.com/davidADSP/Generative_Deep_Learning_2nd_Edition)** · Part II · VAEs, GANs, autoregressive, flows, energy-based, diffusion — The gentlest hands-on tour of the families
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · Diffusion and Stable Diffusion chapters — Run, then open up, a real image model
  - **[labml Annotated Papers](https://nn.labml.ai/)** · Annotated DDPM, DDIM & Stable Diffusion — Diffusion sampling equations made runnable
  - **[The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion)** · Full DDPM walkthrough · forward noising, ε-prediction & sampling — Turns diffusion equations into ~300 lines of clear PyTorch
  - **[HF Diffusion Class (Tutorial)](https://github.com/huggingface/diffusion-models-class)** · Units 1–2 · diffusion from scratch & classifier-free guidance — Runnable notebooks bridging theory to diffusers
  - **[tiny-diffusion: DDPM on 2D point clouds](https://github.com/tanelp/tiny-diffusion)** · ddpm.py — The smallest end-to-end diffusion model that runs on a laptop CPU.
  - **[Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching)** · Standalone FM notebook + guide §2–4 — The modern successor to DDPM training, written by its authors.
- *Videos & visual guides*
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · Diffusion-model video (with 3Blue1Brown) — How image and video generators work
- *Open courses & repos*
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 303, 393, 396, 400 — Forward diffusion, ELBO, DDPM reverse step and noise-prediction loss.
- *Blogs, podcasts & trackers*
  - **[Lil'Log](https://lilianweng.github.io/)** · What are diffusion models? — The survey post

#### Deep RL: DQN, PPO, actor-critic & AlphaZero  ·  Deep

**Question.** How do neural value functions, policy gradients, and tree search solve high-dimensional control?  
**You have it when** you can explain replay buffers and target nets (DQN), clipped surrogate updates (PPO), off-policy actor-critic (SAC), and MCTS + self-play (AlphaZero).  
**Needs.** Reinforcement learning fundamentals · Optimisation & training stability  

**Papers.**

- ★ [Playing Atari with Deep Reinforcement Learning](https://arxiv.org/abs/1312.5602) — Mnih et al. (2013). Deep RL from pixels; the start of deep reinforcement learning.
- ★ [Proximal Policy Optimization Algorithms](https://arxiv.org/abs/1707.06347) — Schulman, Wolski, Dhariwal, Radford & Klimov (2017). The RL algorithm behind RLHF; trust regions made practical.
- ★ [Mastering the game of Go with deep neural networks and tree search](https://www.nature.com/articles/nature16961) — Silver et al. (2016). Policy and value networks plus search: the template that test-time compute still follows.
- [Trust Region Policy Optimization](https://arxiv.org/abs/1502.05477) — Schulman, Levine, Moritz, Jordan & Abbeel (2015). KL-constrained policy updates guaranteeing monotonic improvement — direct precursor to PPO.
- [Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning](https://arxiv.org/abs/1801.01290) — Haarnoja, Zhou, Abbeel & Levine (2018). Maximum-entropy off-policy actor-critic — the workhorse for continuous robotic control.
- [Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm](https://arxiv.org/abs/1712.01815) — Silver et al. (2017). Pure tabula-rasa self-play + MCTS + neural value/policy network surpassing human and engine play across games.

**Where it is taught.**

- *University courses*
  - **[Berkeley CS285](https://rail.eecs.berkeley.edu/deeprlcourse/)** · Full deep RL lecture series — Sergey Levine's canonical course
  - **[Stanford CS224R](https://cs224r.stanford.edu/)** · Deep RL & offline/online RL lectures — Modern Stanford course
  - **[Hugging Face Learn · Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/)** · Units 3–8 · DQN, Actor-Critic, PPO & multi-agent RL — Train and push real RL agents to the Hub
  - **[YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL)** · week04 DQN, week06 REINFORCE, week09 PPO — Deep RL done in small, testable steps.
- *Books*
  - **[CleanRL: single-file deep RL implementations](https://github.com/vwxyzjn/cleanrl)** · dqn.py, ppo.py, sac_continuous_action.py — Reference implementations small enough to rebuild.
  - **[The 37 Implementation Details of Proximal Policy Optimization](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/)** · 13 core details — Shows why papers alone don't reproduce, and exactly which lines matter.
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · Deep RL Course — Hands-on PPO & DQN
  - **[TensorTonic](https://www.tensortonic.com/problems)** · RL tag (value-iteration-step, gae-computation) — Isolates the exact RL update you will later debug inside PPO.

## Language Models

*How do you assign a probability to the next word?* A model of text: n-grams, embeddings, attention, pretraining. **Authoritative taxonomy base:** Jurafsky & Martin (Speech & Language Processing, 3rd ed. 2026) · Eisenstein (Intro to NLP) · Vaswani et al. (2017). *+ Modern multilingual tokenization & dense retrieval embedding geometry.* Sub-areas: Classical NLP & lexical IR · Distributional & recurrent · Transformers & pretraining.

### LM · Classical NLP & lexical IR

*Linguistics, BM25 & n-grams.*

#### Classical NLP, linguistics & lexical IR  ·  Working

**Question.** What linguistic structure and exact-match retrieval algorithms underpin language processing?  
**You have it when** you can explain tokenization vs morphology, POS/dependency structure, CRFs, inverted indexes, and why BM25 remains a crucial partner to dense vector search.  
**Needs.** Probability, information & loss  
**Unlocks.** Core NLP tasks: extraction, QA & translation  

**Papers.**

- ★ [The Probabilistic Relevance Framework: BM25 and Beyond](https://doi.org/10.1561/1500000019) — Robertson & Zaragoza (2009). The lexical baseline that still wins on names, codes and exact terms.
- ★ [Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data](https://repository.upenn.edu/handle/20.500.14332/6052) — Lafferty, McCallum & Pereira (2001). Discriminative sequence labeling solving the label-bias problem of HMMs and powering classic NER/POS.
- [A Statistical Interpretation of Term Specificity and Its Application in Retrieval](https://doi.org/10.1108/eb026526) — Karen Spärck Jones (1972). Introduced Inverse Document Frequency (IDF) — the core idea behind TF-IDF and modern lexical search.

**Where it is taught.**

- *University courses*
  - **[Stanford CS224n](https://web.stanford.edu/class/cs224n/)** · Foundations & classical baselines — Context for neural NLP
  - **[Princeton COS 484](https://princeton-nlp.github.io/cos484/)** · Classical NLP & sequence labeling lectures — Princeton NLP
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Ch. 2, 8 & 14 · Text normalization, sequence labeling & IR — Jurafsky & Martin
  - **[Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/)** · Analysis section — tokenisation, stopwords and stemming as the lexical IR pipeline

#### Statistical LMs & perplexity  ·  Working

**Question.** How do you assign a probability to a sentence, and measure it?  
**You have it when** you can build an n-gram LM, smooth it, and compute perplexity on held-out text.  
**Needs.** Probability, information & loss  

**Papers.**

- ★ [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) — Shannon (1948). Entropy, cross-entropy, bits; the units of every loss you will write.

**Where it is taught.**

- *University courses*
  - **[Princeton COS 484](https://princeton-nlp.github.io/cos484/)** · N-gram language model lectures — The baseline, clearly
  - **[ETH 263-5354](https://rycolab.io/classes/llm-s26/)** · Notes part 1 · what a language model is, formally — Probability over strings, done properly
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · N-gram language models chapter — The classic treatment
  - **[100-Page LM Book](https://www.thelmbook.com/)** · Count-based language models chapter — The baseline, briefly
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · makemore part 1 (bigram) — A bigram LM, typed
- *Open courses & repos*
  - **[NLP Course | For You](https://lena-voita.github.io/nlp_course.html)** · Language Modeling chapter — N-grams to neural LMs, with generation strategies

### LM · Distributional & recurrent

*Word vectors, seq2seq & attention.*

#### Embeddings & vector spaces  ·  Core

**Question.** What does it mean that meaning is geometry?  
**You have it when** you can say what a cosine similarity measures, and what an embedding cannot capture.  
**Needs.** Probability, information & loss · Linear algebra, calculus & optimization  
**Unlocks.** Neural LMs, seq2seq & attention · Ingestion, chunking & vector databases · Search & retrieval · Vision-language & omni models  

**Papers.**

- ★ [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/abs/1301.3781) — Mikolov, Chen, Corrado & Dean (2013). Embeddings: meaning as geometry; the start of the vector-space view.
- [Distributed Representations of Words and Phrases and their Compositionality](https://arxiv.org/abs/1310.4546) — Mikolov, Sutskever, Chen, Corrado & Dean (2013). Negative sampling; why word2vec is cheap enough to train on a laptop.
- [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) — Reimers & Gurevych (2019). Sentence embeddings you can compare with a cosine; the base of semantic search.
- [Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147) — Kusupati et al. (2022). Embeddings you can truncate; why modern embedding APIs let you pick a dimension.
- [GloVe: Global Vectors for Word Representation](https://aclanthology.org/D14-1162/) — Pennington, Socher & Manning (2014). Word vectors from global co-occurrence counts; the other half of the word2vec story.
- [Text Embeddings by Weakly-Supervised Contrastive Pre-training](https://arxiv.org/abs/2212.03533) — Wang et al. (2022). E5: the contrastive recipe behind most modern general-purpose embedding models.
- [MTEB: Massive Text Embedding Benchmark](https://arxiv.org/abs/2210.07316) — Muennighoff et al. (2022). The benchmark every embedding model reports, and its limits.
- [Gemini Embedding 2: A Native Multimodal Embedding Model from Gemini](https://arxiv.org/abs/2605.27295) — Shanbhogue et al. (2026). One embedding space for text, image, audio and video.

**Where it is taught.**

- *University courses*
  - **[Stanford CS224n](https://web.stanford.edu/class/cs224n/)** · Lectures 1–2 · word vectors — The academic treatment
  - **[Princeton COS 484](https://princeton-nlp.github.io/cos484/)** · Word-embedding lectures — word2vec and its geometry
  - **[skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/)** · IVF-PQ — compressing embeddings with codebooks
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Embeddings chapter — Sparse vs dense, cosine, bias
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Tokens & embeddings chapters — Practical, visual
  - **[Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine)** · LSA/NMF/BERT sections — dense vectors from SVD up to transformers
- *Videos & visual guides*
  - **[Illustrated (Alammar)](https://jalammar.github.io/)** · The Illustrated Word2vec — The geometric intuition
- *Open courses & repos*
  - **[NLP Course | For You](https://lena-voita.github.io/nlp_course.html)** · Word Embeddings chapter — word2vec and GloVe with analysis
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · MTEB · sentence-transformers — Choosing a real embedding model

#### Neural LMs, seq2seq & attention  ·  Working

**Question.** What came before the Transformer, and what problem did attention solve?  
**You have it when** you can explain Bengio's neural LM and the fixed-vector bottleneck that attention removed.  
**Needs.** Embeddings & vector spaces · Core architectures: MLP, CNN, RNN, residual  
**Unlocks.** The Transformer  

**Papers.**

- ★ [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf) — Bengio, Ducharme, Vincent & Jauvin (2003). The first neural LM: learned embeddings plus next-word prediction. makemore part 2 is this paper.
- ★ [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) — Bahdanau, Cho & Bengio (2015). Attention before the Transformer; alignment as a soft lookup.
- [Sequence to Sequence Learning with Neural Networks](https://arxiv.org/abs/1409.3215) — Sutskever, Vinyals & Le (2014). The encoder-decoder frame; what attention replaced.
- [Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation](https://arxiv.org/abs/1406.1078) — Cho et al. (2014). The encoder–decoder idea and the GRU, a year before attention.

**Where it is taught.**

- *University courses*
  - **[Stanford CS224n](https://web.stanford.edu/class/cs224n/)** · RNN, LSTM & seq2seq lectures — The recurrent line
  - **[CMU 11-785](https://deeplearning.cs.cmu.edu/)** · Sequence-to-sequence and attention lectures — Attention from its origin in translation
  - **[UT Austin CS388](https://www.cs.utexas.edu/~gdurrett/courses/online-course/materials.html)** · Sequence-modelling and attention units — Short videos, one idea each
  - **[Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning)** · Course 5 · RNNs, LSTMs & attention — The bridge into Transformers
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · RNN chapter — Written background
  - **[100-Page LM Book](https://www.thelmbook.com/)** · Recurrent neural network chapter — Why recurrence was not enough
  - **[The Annotated S4](https://srush.github.io/annotated-s4/)** · Recurrence vs convolution duality section — Why linear recurrences can train in parallel like CNNs
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · makemore 2 (MLP) — Bengio 2003, typed
  - **[Distill](https://distill.pub/)** · [Attention and Augmented Recurrent Neural Networks](https://distill.pub/2016/augmented-rnns/) — Attention as it first appeared, on RNNs
  - **[colah's blog](https://colah.github.io/)** · [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) — The LSTM diagram everyone else copied
- *Open courses & repos*
  - **[NLP Course | For You](https://lena-voita.github.io/nlp_course.html)** · Seq2seq and Attention chapter — The clearest pictures of attention on an RNN
- *Essays & practitioner shelves*
  - **[A Recipe for Training NNs](https://karpathy.github.io/2019/04/25/recipe/)** · [The Unreasonable Effectiveness of Recurrent Neural Networks](https://karpathy.github.io/2015/05/21/rnn-effectiveness/) — Character-level language models before Transformers

### LM · Transformers & pretraining

*Self-attention, transfer & NLP tasks.*

#### The Transformer  ·  Core

**Question.** What does one Transformer block compute, shape by shape?  
**You have it when** you can write causal self-attention, print Q, K, V and the mask, and explain the residual stream.  
**Needs.** Neural LMs, seq2seq & attention · Optimisation & training stability  
**Unlocks.** Computer vision & 3D: ViT, detection, SAM & 3DGS · Pretrain-then-finetune: BERT, GPT, T5 · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Hybrid & sub-quadratic architectures · GPU performance & the roofline · Memory maths & the KV cache · Mechanistic interpretability · In-context learning & emergence · Speech-to-text (ASR) · Vision-language & omni models  

**Papers.**

- ★ [Attention Is All You Need](https://arxiv.org/abs/1706.03762) — Vaswani et al. (2017). The Transformer: self-attention, multi-head, residual+norm, the block.
- [Neural Machine Translation by Jointly Learning to Align and Translate](https://arxiv.org/abs/1409.0473) — Bahdanau, Cho & Bengio (2015). Attention before the Transformer; alignment as a soft lookup.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L2–4; A1 — From scratch to spec
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L1 · Transformers — One arc
  - **[MIT 6.390](https://introml.mit.edu/)** · Notes · Transformers — A first-course treatment of attention
  - **[MIT 6.7960](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/)** · Transformer lectures — Architectures after CNNs
  - **[CMU 10-202](https://modernaicourse.org/)** · Transformer and language-model lectures — A minimal LLM built step by step
  - **[CMU 10-423/623](https://www.mlcourse.org/10423)** · Transformer language-model unit — The model, at lecture length
  - **[Berkeley CS182/282A](https://berkeley-cs182.github.io/fa26/)** · Attention and Transformer lectures — Built up from first principles
  - **[Berkeley CS288](https://cal-cs288.github.io/sp26/)** · Language modelling and Transformer lectures — A 2026 graduate treatment
  - **[Princeton COS 484](https://princeton-nlp.github.io/cos484/)** · Attention and Transformer lectures — Taught by a co-author of FlashAttention and Mamba
  - **[Harvard CS50 AI](https://cs50.harvard.edu/ai/)** · Language week — Attention and Transformers for beginners
  - **[Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r)** · Attention lecture — Attention built up from seq2seq
  - **[UT Austin CS388](https://www.cs.utexas.edu/~gdurrett/courses/online-course/materials.html)** · Transformer unit — With an assignment that implements one
  - **[JHU 601.471/671](https://self-supervised.cs.jhu.edu/fa2026/)** · Transformer lectures — Step-by-step slides
  - **[Penn CIS 7000](https://llm-class.github.io/)** · Transformer architecture lectures — With a homework that builds one
  - **[Toronto CSC413/2516](https://github.com/craffel/csc413-2516-deep-learning-fall-2026)** · Attention and Transformer lectures — From a co-author of T5
  - **[ETH 263-5354](https://rycolab.io/classes/llm-s26/)** · Notes · the Transformer as a formal model — What attention can and cannot compute
  - **[EPFL CS-552](https://nlp.epfl.ch/cs-552-modern-nlp/)** · Transformer lectures — Recorded and current
  - **[Geneva · Deep Learning Course](https://fleuret.org/dlc/)** · Attention lecture — The Transformer in an hour
  - **[UvA DL1/DL2](https://uvadlc-notebooks.readthedocs.io/)** · Tutorial 6 · Transformers and multi-head attention — The reference implementation notebook
  - **[NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)** · Transformer and LLM-internals lectures — Famously clear explanations
  - **[Oxford GeoDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/)** · Transformers as geometric graph networks — Why attention is a permutation-equivariant operator
  - **[YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** · Lecture 7 · Let's build GPT from scratch — Self-attention and Transformer blocks line by line
  - **[YouTube · 3Blue1Brown · Deep Learning, Transformers & Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi)** · Attention in Transformers & How MLPs store facts — Best visual explanation of Q/K/V and residual streams
  - **[YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai)** · Coding a Transformer from scratch on PyTorch — Equation-by-equation Transformer build
  - **[YouTube · Yannic Kilcher · Frontier AI Paper Explained Archive](https://www.youtube.com/@YannicKilcher)** · Attention Is All You Need & classic architecture deep dives — Paper-reading muscle across the canon
- *Books*
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 3–4 · attention; a GPT model — Line by line
  - **[Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/)** · Transformers chapters — Attention introduced as one more differentiable primitive
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Part II · attention and Transformer chapters — Transformers built and fine-tuned in notebooks
  - **[Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book)** · Ch. 16 · Transformers — Attention, BERT and GPT in one chapter
  - **[Understanding DL](https://udlbook.github.io/udlbook/)** · Ch. 12 · Transformers — Self-attention with the clearest figures in print
  - **[Bishop & Bishop](https://www.bishopbook.com/)** · Ch. 12 · Transformers — From attention to large language models in one chapter
  - **[Dive into DL 2e](https://d2l.ai/)** · Attention & Transformers (windowed, linear & circuits) — Built up from attention scoring to GPT, ViT & circuits with runnable code
  - **[Little Book of DL](https://fleuret.org/public/lbdl.pdf)** · Ch. 4.8, 5.3 · attention layers; attention models — The Transformer in four pages
  - **[Chollet · DL with Python](https://deeplearningwithpython.io/)** · Language-model and Transformer chapters — Build and sample from a small GPT in Keras
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Transformers chapter — The academic treatment, kept current each year
  - **[100-Page LM Book](https://www.thelmbook.com/)** · Transformer chapter — A decoder built in PyTorch in thirty pages
  - **[Super Study Guide](https://superstudy.guide/transformers-large-language-models/)** · Transformers part — Every component illustrated
  - **[llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch)** · Causal self-attention and KV sharing by hand — Verify your attention maths against real Llama weights
  - **[labml Annotated Papers](https://nn.labml.ai/)** · Annotated Multi-Head Attention & Transformer — Every line of PyTorch paired with its paper equation
  - **[ARENA 3.0 (Tutorials)](https://www.arena.education/)** · Ch. 1.1 · GPT-2 built and verified from scratch — Test-driven Transformer implementation
  - **[microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/)** · Model section — The full algorithmic content of a GPT with nothing hidden.
  - **[GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/)** · Causal self-attention + blocks — Forward pass only, so every line is visible.
  - **[Transformers from scratch](https://peterbloem.nl/blog/transformers)** · Self-attention through generator — The clearest code-first derivation of attention.
  - **[build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt)** · model.py — The canonical GPT-2 block.
  - **[flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal)** · online-softmax tiling loop — Shows exactly why attention can be computed without materialising N×N
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's build GPT — The block, typed
  - **[Illustrated (Alammar)](https://jalammar.github.io/)** · The Illustrated Transformer · Illustrated GPT-2 — The picture
  - **[3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks)** · Neural networks ch. 5–6 · attention — Animated
  - **[The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)** · Whole post · the paper, annotated with code — The paper and its implementation in one column
  - **[LLM Visualization](https://bbycroft.net/llm)** · Guided walkthrough · embedding to self-attention to softmax — Watch every tensor move through one forward pass
  - **[Transformer Explainer](https://poloclub.github.io/transformer-explainer/)** · Live GPT-2 · attention weights per head — See which tokens attend to which, on your own text
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · Attention is all you need · coding a Transformer from scratch — The model derived, then written
  - **[Yannic Kilcher](https://www.youtube.com/@YannicKilcher)** · Attention Is All You Need walkthrough — A second reading of the paper
- *Open courses & repos*
  - **[ARENA](https://github.com/callummcdougall/ARENA_3.0)** · Chapter 1.1 · build a Transformer from scratch — A clean implementation with tests
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 53, 94, 107, 381 — Self-attention, MHA, causal mask and RoPE in isolation.
  - **[TorchLeet](https://github.com/Exorust/TorchLeet)** · LLM set — Interview-grade drills for transformer pieces.

#### Pretrain-then-finetune: BERT, GPT, T5  ·  Core

**Question.** Why does a model pretrained on raw text transfer to new tasks?  
**You have it when** you can contrast causal, masked and text-to-text objectives and tell the GPT-1 → GPT-2 story.  
**Needs.** The Transformer  
**Unlocks.** Core NLP tasks: extraction, QA & translation · Pretraining & synthetic data · Scaling laws & compute budgets · A pretraining run, end to end · Decoding, sampling & speculation · Prompt engineering · Diffusion language models · Continual learning & test-time training  

**Papers.**

- ★ [Improving Language Understanding by Generative Pre-Training](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) — Radford, Narasimhan, Salimans & Sutskever (2018). Pretrain-then-finetune; the GPT recipe before scale.
- ★ [BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding](https://arxiv.org/abs/1810.04805) — Devlin, Chang, Lee & Toutanova (2018). Masked LM and the encoder branch; the other half of the pretraining story.
- [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) — Radford, Wu, Child, Luan, Amodei & Sutskever (2019). Zero-shot behavior and the first clear scaling surprise.
- [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683) — Raffel et al. (2019). Every NLP task as text-to-text; the systematic study of pretraining choices.
- [Deep contextualized word representations](https://arxiv.org/abs/1802.05365) — Peters et al. (2018). ELMo: a word's vector depends on its sentence. The step between word2vec and BERT.
- [Universal Language Model Fine-tuning for Text Classification](https://arxiv.org/abs/1801.06146) — Howard & Ruder (2018). Pretrain a language model, then fine-tune it: the recipe, before Transformers used it.
- [RoBERTa: A Robustly Optimized BERT Pretraining Approach](https://arxiv.org/abs/1907.11692) — Liu et al. (2019). BERT was under-trained; a lesson in controlling for the training recipe before crediting the architecture.
- [Smarter, Better, Faster, Longer: A Modern Bidirectional Encoder for Fast, Memory Efficient, and Long Context Finetuning and Inference](https://arxiv.org/abs/2412.13663) — Warner et al. (2024). ModernBERT: the encoder rebuilt with 2024 parts. Encoders still run most retrieval and classification.

**Where it is taught.**

- *University courses*
  - **[Stanford CS224n](https://web.stanford.edu/class/cs224n/)** · Pretraining lecture — Objectives compared
  - **[CMU 11-711](https://cmu-anlp.org/)** · Pretraining lectures — The modern NLP course view
  - **[CMU 11-667](https://2025.cmu-llms.org/)** · Pretraining lectures — Objectives and architectures compared
  - **[Princeton COS 597R](https://princeton-cos597r.github.io/)** · Pretraining and architecture readings — A curated path through the papers
  - **[Princeton COS 597G](https://www.cs.princeton.edu/courses/archive/fall22/cos597G/)** · BERT, T5 and GPT-3 readings — The pretraining canon in order
  - **[UT Austin CS388](https://www.cs.utexas.edu/~gdurrett/courses/online-course/materials.html)** · Pretraining unit — BERT, GPT and what changed
  - **[UMass CS685](https://people.cs.umass.edu/~miyyer/cs685/)** · Language-model and fine-tuning lectures — Clear and unhurried
  - **[JHU 601.471/671](https://self-supervised.cs.jhu.edu/fa2026/)** · Self-supervised pretraining lectures — Why predicting text teaches so much
  - **[Penn CIS 7000](https://llm-class.github.io/)** · Pretraining lectures — Objectives and data
  - **[Waterloo CS886](https://cs.uwaterloo.ca/~wenhuche/teaching/cs886/)** · Pretrained language model sessions — The model families compared
  - **[EPFL CS-552](https://nlp.epfl.ch/cs-552-modern-nlp/)** · Pretraining and transfer lectures — The paradigm, with exercises
  - **[NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)** · Pretraining and fine-tuning lectures — The life of a model in three stages
  - **[Coursera · DeepLearning.AI × AWS · Generative AI with Large Language Models](https://www.coursera.org/learn/generative-ai-with-llms)** · Week 1 · LLM lifecycle & scaling laws — Clear map of pretraining vs adaptation
  - **[Hugging Face Learn · The LLM Course (Transformers, Fine-Tuning & Alignment)](https://huggingface.co/learn/llm-course/)** · Chapters 1–4 · Transformers & transfer learning — The practical Hugging Face ecosystem
- *Books*
  - **[100-Page LM Book](https://www.thelmbook.com/)** · The whole book — The LM story compressed into one read
  - **[Dive into DL 2e](https://d2l.ai/)** · Language Models · Pretrained LMs & Data — Working with pretrained LMs, scoring, and LM data curation
  - **[fastai book](https://github.com/fastai/fastbook)** · Ch. 10 · NLP deep dive — ULMFiT by its inventor
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Masked language models chapter — BERT and fine-tuning
  - **[NLP with Transformers](https://github.com/nlp-with-transformers/notebooks)** · Ch. 1–4 · Transformer anatomy, text classification, NER — Fine-tuning an encoder end to end
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Ch. 1 · pre-training — Encoder, decoder and encoder–decoder pretraining compared
- *Videos & visual guides*
  - **[Illustrated (Alammar)](https://jalammar.github.io/)** · The Illustrated BERT · Illustrated GPT-2 — Pictured
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's reproduce GPT-2 (124M) — A real pretraining run
  - **[Yannic Kilcher](https://www.youtube.com/@YannicKilcher)** · BERT, GPT-2 and GPT-3 walkthroughs — What each paper claimed, and what held up
- *Open courses & repos*
  - **[NLP Course | For You](https://lena-voita.github.io/nlp_course.html)** · Transfer Learning chapter — ELMo, BERT and GPT placed side by side

#### Core NLP tasks: extraction, QA & translation  ·  Working

**Question.** How did task-specific NLP pipelines unify into promptable and fine-tunable sequence-to-sequence models?  
**You have it when** you can map classic NLP tasks (classification, NER, extractive/generative QA, machine translation, summarization) to encoder-only vs decoder-only architectures and task metrics (F1, BLEU, chrF).  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5 · Classical NLP, linguistics & lexical IR  

**Papers.**

- ★ [SQuAD: 100,000+ Questions for Machine Comprehension of Text](https://arxiv.org/abs/1606.05250) — Rajpurkar, Zhang, Lopyrev & Liang (2016). Defined modern neural reading comprehension and catalyzed the BERT era of NLP benchmarks.
- ★ [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683) — Raffel et al. (2019). Every NLP task as text-to-text; the systematic study of pretraining choices.
- [BLEU: a Method for Automatic Evaluation of Machine Translation](https://aclanthology.org/P02-1040/) — Papineni, Roukos, Ward & Zhu (2002). N-gram precision metric that drove two decades of machine translation progress (and revealed automatic-metric limits).

**Where it is taught.**

- *University courses*
  - **[CMU 11-711](https://cmu-anlp.org/)** · Multitask & sequence-to-sequence lectures — Modern NLP view
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Information extraction, QA & machine translation chapters — End-to-end NLP canon
  - **[NLP with Transformers](https://github.com/nlp-with-transformers/notebooks)** · Ch. 2–6 · Classification, NER, summarization & QA — Hands-on Transformers

## Large Language Models

*What changes when the language model is scaled, aligned and served?* A general model you can prompt, adapt and run at a price. **Authoritative taxonomy base:** Stanford CS336 (Liang & Hashimoto) · Zhao et al. (Survey of LLMs, 2303.18223) · Raschka (Build an LLM / Reasoning). *+ MoE + conditional memory (Engram), RLVR/GSPO, FlashAttention-4 & linear-attention hybrids.* Sub-areas: Tokens & data · Architecture · Pretraining at scale · Post-training · Inference & serving · Inside the model.

### LLM · Tokens & data

*What goes in.*

#### Tokenization  ·  Core

**Question.** How does text become token ids, and what does each token cost?  
**You have it when** you can train BPE, explain why Arabic and code cost more tokens, and predict a token bill.  
**Now (Nov 2026).** Tokenizers change under you: Claude's newer tokenizer yields ~30% more tokens for the same text. Measure on your corpus (Landscape, Nov 2026).  
**Needs.** Probability, information & loss  
**Unlocks.** A pretraining run, end to end  

**Papers.**

- ★ [Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909) — Sennrich, Haddow & Birch (2016). BPE for NMT; the tokenizer that every LLM still uses.
- [SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing](https://arxiv.org/abs/1808.06226) — Kudo & Richardson (2018). Language-independent tokenization; the practical tokenizer toolkit.
- [Language Model Tokenizers Introduce Unfairness Between Languages](https://arxiv.org/abs/2305.15425) — Petrov, La Malfa, Torr & Bibi (2023). Tokenization as a fairness and cost mechanism, not neutral preprocessing.
- [Byte Latent Transformer: Patches Scale Better Than Tokens](https://arxiv.org/abs/2412.09871) — Pagnoni et al. (2024). A model that reads bytes and learns its own patches: the strongest case yet against a fixed tokenizer.
- [Fast Byte Latent Transformer](https://arxiv.org/abs/2605.08044) — Kallini et al. (2026). Byte-level models that emit several bytes per step, removing most of BLT's speed penalty.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L1 · tokenization; A1 BPE — Byte-level BPE to spec
  - **[Hugging Face Learn · The LLM Course (Transformers, Fine-Tuning & Alignment)](https://huggingface.co/learn/llm-course/)** · Chapter 6 · BPE, WordPiece & Unigram tokenizers — Build and train tokenizers from scratch
  - **[YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** · Lecture 8 · Let's build the GPT Tokenizer (BPE) — Complete byte-level BPE from scratch
- *Books*
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 2 · working with text — Written
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Words and tokens chapter — BPE and the linguistics behind it
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Ch. 2 · tokens and embeddings — What the model actually receives, drawn
  - **[minbpe (Repo)](https://github.com/karpathy/minbpe)** · BasicTokenizer → RegexTokenizer → GPT4Tokenizer — Implement production byte-level BPE in ~200 lines
  - **[Stanford CS336 Repos](https://github.com/stanford-cs336)** · Assignment 1 · byte-level BPE to test spec — Graded from-scratch tokenizer implementation
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's build the GPT Tokenizer — BPE from the merge loop up
- *Essays & practitioner shelves*
  - **[Ahmad Osman threads](https://x.com/TheAhmadOsman/status/2057590224729911346)** · LLMs 101 — Tokens as price and context

#### Pretraining & synthetic data  ·  Working

**Question.** What is the model actually learning from, and how was it cleaned?  
**You have it when** you can describe extraction, filtering, dedup, decontamination, mixing and synthetic data.  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5  

**Papers.**

- ★ [The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://arxiv.org/abs/2406.17557) — Penedo et al. (2024). A fully documented web-data pipeline with ablations for every filter.
- ★ [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499) — Lee et al. (2021). Near-duplicate removal: less memorisation, better models, cleaner evals.
- [Textbooks Are All You Need](https://arxiv.org/abs/2306.11644) — Gunasekar et al. (2023). Data quality and synthetic data can substitute for scale in a narrow domain.
- [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) — Hoffmann et al. (2022). The data/parameter ratio; why GPT-3 was undertrained.
- [DataComp-LM: In search of the next generation of training sets for language models](https://arxiv.org/abs/2406.11794) — Li et al. (2024). A controlled testbed showing how much data filtering alone moves model quality.
- [Seed-Coder: Let the Code Model Curate Data for Itself](https://arxiv.org/abs/2506.03524) — ByteDance Seed (2025). Replaces hand-coded heuristics with model-driven curation for code pretraining, showing an 8B model can curate its own superior dataset.
- [OpenThoughts: Data Recipes for Reasoning Models](https://arxiv.org/abs/2506.04178) — Guha et al. (2025). Systematic ablations across 1,000+ experiments on how to source, filter, verify and mix synthetic reasoning traces.
- [OpenThoughts-Agent: Data Recipes for Agentic Models](https://arxiv.org/abs/2606.24855) — Raoof et al. (2026). Extends open data recipes to multi-turn tool-using trajectories, showing what task diversity and verifier filtering actually move agent scores.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L13–14 · Data; A4 — Build a filter pipeline
  - **[Stanford CS324](https://stanford-cs324.github.io/winter2022/)** · Data notes — What web-scale training data contains, and who is missing from it
  - **[Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/)** · Synthetic dataset curation & filtering — Building domain post-training datasets
  - **[YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · Pretraining data curation & tokenization walkthrough — How web text becomes training tokens
- *Books*
  - **[Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** · Data chapters — 2025 data decisions, end to end
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 8 · dataset engineering — Curating and synthesising training data
  - **[Open-R1 (Repo)](https://github.com/huggingface/open-r1)** · Synthetic reasoning trace generation & verifier filtering — Data recipes for distilling reasoning models
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · FineWeb post · datatrove — Every filter with its ablation

### LLM · Architecture

*What it computes.*

#### Modern block: RMSNorm, SwiGLU, GQA, MLA  ·  Working

**Question.** What changed in the block between GPT-2 and a 2026 open model?  
**You have it when** you can read a model card and say what each of RMSNorm, pre-norm, SwiGLU, GQA and MLA changes.  
**Needs.** The Transformer  
**Unlocks.** Mixture of experts · Memory maths & the KV cache  

**Papers.**

- ★ [LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971) — Touvron et al. (2023). The modern open recipe in one table: RMSNorm, SwiGLU, RoPE, trained past Chinchilla.
- ★ [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245) — Ainslie, Lee-Thorp, de Jong, Zemlyanskiy, Lebrón & Sanghai (2023). Grouped-query attention; the default quality/memory trade-off.
- [On Layer Normalization in the Transformer Architecture](https://arxiv.org/abs/2002.04745) — Xiong et al. (2020). Pre-norm vs post-norm: why the norm moved and warm-up became optional.
- [Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467) — Zhang & Sennrich (2019). LayerNorm without the mean; the norm in Llama-family models.
- [GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202) — Shazeer (2020). SwiGLU: the gated MLP that replaced ReLU/GELU in the block.
- [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150) — Shazeer (2019). Multi-query attention; the first big KV-cache compression.
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — DeepSeek-AI (2024). MLA, auxiliary-loss-free MoE, multi-token prediction and FP8 training in one report.
- [Differential Transformer](https://arxiv.org/abs/2410.05258) — Ye et al. (2024). Attention as the difference of two softmax maps, which cancels noise in long contexts.
- [mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880) — Xie et al. (2025). Residual mixing constrained so the identity path survives; fixes the instability of hyper-connections.
- [Attention Residuals](https://arxiv.org/abs/2603.15031) — Kimi Team (2026). The fixed residual sum replaced by attention over earlier layers' outputs; used in the Kimi models.
- [Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737) — Gloeckle et al. (2024). Predicting multiple future tokens improves sample efficiency and gives free speculative-draft heads; adopted in DeepSeek-V3/V4.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L2 · LLMs (MHA/MQA/GQA, RoPE) — Model-card vocabulary
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L3 · Architectures — Each variant with its ablation
  - **[YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai)** · Coding LLaMA 2 from scratch (RoPE, RMSNorm, GQA, KV cache) — Every modern LLM block coded cleanly
  - **[YouTube · Sebastian Raschka · Build an LLM from Scratch & STAT 453 Deep Learning](https://www.youtube.com/@SebastianRaschka)** · From-scratch GPT & modern open LLM architecture walkthroughs — Comparing Llama, Qwen, and DeepSeek blocks
  - **[YouTube · Aleksa Gordić · The AI Epiphany (Transformers, GNNs, Diffusion & Systems)](https://www.youtube.com/@TheAIEpiphany)** · DeepSeek & frontier architecture breakdowns — Detailed architectural intuition
- *Books*
  - **[Dive into DL 2e](https://d2l.ai/)** · Language Models · Latent & Sparse Attention — MLA, cross-layer KV sharing, softmax refinements & learned sparse attention
  - **[Super Study Guide](https://superstudy.guide/transformers-large-language-models/)** · Transformer variants and tricks — Position encodings, norms and attention variants on one spread each
  - **[Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch)** · Multi-Head Latent Attention (MLA) chapter — KV compression coded line by line
  - **[Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** · Architecture chapters — Ablations for each modern block choice
  - **[modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt)** · Architecture records · QK-norm, ReLU², value embeddings, FlexAttention — Every modern block tweak timed on real hardware
  - **[llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch)** · RMSNorm, GQA and SwiGLU cells with real weights — Every modern Transformer block operation traced shape by shape
  - **[labml Annotated Papers](https://nn.labml.ai/)** · Annotated RoPE, RMSNorm, GQA & Switch MoE — Modern block components decoded side by side
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · MLA, GQA, QK-norm, sliding-window & residual-scaling comparisons — Every 2025–26 block choice compared across frontier labs
- *Videos & visual guides*
  - **[CME295 cheatsheet](https://github.com/afshinea/stanford-cme-295-transformers-large-language-models)** · Architecture pages — One page per variant
  - **[The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)** · Sections on residuals, layer normalisation and positional encoding — Each sub-layer as a dozen lines
  - **[LLM Visualization](https://bbycroft.net/llm)** · Layer-norm, MLP and residual steps — The shapes of each part of a block
- *Blogs, podcasts & trackers*
  - **[Ahead of AI](https://magazine.sebastianraschka.com/)** · Architecture comparisons of open models — Side-by-side diagrams

#### Position & long context  ·  Working

**Question.** How does the model know order, and how does a 4k model read 1M tokens?  
**You have it when** you can explain RoPE, context extension, and why the middle of a long prompt gets lost.  
**Now (Nov 2026).** 1M-token windows are normal at the frontier and in open weights (Kimi K3.1 Pro: 1.05M). Effective context is still shorter than the advertised window.  
**Needs.** The Transformer  
**Unlocks.** Continual learning & test-time training  

**Papers.**

- ★ [RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864) — Su, Lu, Pan, Murtadha, Wen & Liu (2021). RoPE; the positional scheme behind long-context extensions.
- [Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation](https://arxiv.org/abs/2108.12409) — Press, Smith & Lewis (2021). Position as a bias on attention scores; the extrapolation question in one idea.
- [YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071) — Peng, Quesnelle, Fan & Shippole (2023). How a 4k model becomes a 128k model: rescaling RoPE frequencies.
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Liu et al. (2023). Long context is not uniform attention; position matters.
- [MiniMax Sparse Attention](https://arxiv.org/abs/2606.13392) — Lai et al. (2026). Blockwise top-k sparse attention: about 28× less attention compute at a 1M-token context, at dense quality.
- [Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089) — Yuan et al. (DeepSeek) (2025). Hardware-aligned hierarchical sparse attention trained end to end, cutting long-context prefill and decode cost.
- [End-to-End Test-Time Training for Long Context](https://arxiv.org/abs/2512.23675) — Tandon et al. (2025). Compresses long context into fast weights via end-to-end meta-learned test-time gradient steps instead of growing a KV cache.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L2 · RoPE, context length — Lecture-level picture
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L3 · position — The design space
- *Books*
  - **[llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch)** · RoPE complex-number rotation walkthrough — The clearest visual + code derivation of Rotary Position Embeddings
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · NoPE, RoPE scaling and hybrid sliding-window comparisons — How open models actually reach 128k–1M contexts
  - **[Chroma Context Rot Guide](https://www.trychroma.com/research/context-rot)** · Effective vs advertised context length experiments — Empirical proof of why 1M windows do not eliminate retrieval
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · LLaMA explained · rotary positional embeddings — RoPE derived on a whiteboard
- *Essays & practitioner shelves*
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · [Chroma · Context rot](https://research.trychroma.com/context-rot) — Long context degrades in practice

#### Mixture of experts  ·  Working

**Question.** How can a model hold 2.8T parameters but use ~100B per token?  
**You have it when** you can explain routing, load balancing, and active vs total parameters for cost and memory.  
**Now (Nov 2026).** The open frontier is ultra-sparse MoE paired with conditional memory: DeepSeek's Engram (2601.07372) adds O(1) hashed N-gram memory lookups alongside MoE routing, while Kimi K3.1 Pro scales to 2,800B total / 104B active parameters.  
**Needs.** Modern block: RMSNorm, SwiGLU, GQA, MLA  

**Papers.**

- ★ [Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538) — Shazeer et al. (2017). Conditional computation: a router sends each token to a few experts.
- ★ [Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](https://arxiv.org/abs/2101.03961) — Fedus, Zoph & Shazeer (2021). Sparse MoE; more parameters without more compute per token.
- ★ [Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models](https://arxiv.org/abs/2601.07372) — Cheng et al. (DeepSeek) (2026). Engram: O(1) hashed N-gram memory tables paired with MoE as a second axis of sparsity (ACL 2026); offloads static recall out of attention.
- [Mixtral of Experts](https://arxiv.org/abs/2401.04088) — Jiang et al. (2024). The open sparse MoE that made the trade-off (active vs total params) concrete.
- [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066) — Dai et al. (2024). Fine-grained and shared experts; the MoE design most 2025–26 open models follow.
- [DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348) — DeepSeek-AI (2026). The open 1M-context mixture-of-experts model of 2026, with its efficiency recipe written down.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L4 · Mixture of experts — The lecture
- *Books*
  - **[Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch)** · DeepSeekMoE routing and load-balancing chapters — Fine-grained shared-plus-routed MoE built from scratch
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · MiniMind-MoE implementation — Minimal runnable Mixture-of-Experts routing in PyTorch
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · DeepSeekMoE vs Qwen3 MoE vs Llama 4 routing diagrams — How active/total parameter budgets differ in real models
  - **[makeMoE: sparse mixture-of-experts LM from scratch](https://github.com/AviSoori1x/makeMoE)** · Router, noisy top-k, expert capacity — The mechanism behind DeepSeek/Mixtral-style models at toy scale.
- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Mixture of Experts — Pictured
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · Mixture of Experts explained — Trade-offs

#### Hybrid & sub-quadratic architectures  ·  Deep

**Question.** Can recurrence or state spaces replace some attention without losing recall?  
**You have it when** you can explain selective state spaces and why 2026 models mix them with attention.  
**Now (Nov 2026).** Hybrids are production defaults: Nemotron 3 Super mixes MoE + Mamba + attention, Gated DeltaNet-2 and Qwen3.8-Next push linear-attention hybrids, and Titans / Test-Time Training update fast memory weights at inference time.  
**Needs.** The Transformer  
**Unlocks.** Continual learning & test-time training  

**Papers.**

- ★ [Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752) — Gu & Dao (2023). Selective SSMs; the main non-attention sequence architecture.
- ★ [Efficiently Modeling Long Sequences with Structured State Spaces](https://arxiv.org/abs/2111.00396) — Gu, Goel & Ré (2021). S4: the state-space model that made long-range recurrence trainable.
- ★ [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663) — Behrouz, Zhong & Mirrokni (2024). A neural long-term memory module updated by surprise gradients at inference time (NeurIPS 2025), scaling beyond 2M tokens.
- [Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention](https://arxiv.org/abs/2006.16236) — Katharopoulos, Vyas, Pappas & Fleuret (2020). Linear attention; the efficiency/quality trade-off.
- [Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621) — Sun et al. (2023). Retention as a bridge between attention and recurrence.
- [Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060) — Dao & Gu (2024). Mamba-2; the SSM/attention duality.
- [Mamba-3: Improved Sequence Modeling using State Space Principles](https://arxiv.org/abs/2603.15569) — Lahoti et al. (2026). The 2026 state-space layer used in hybrid models.
- [Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://arxiv.org/abs/2604.12374) — NVIDIA (2026). A shipped hybrid: MoE + Mamba + attention, built for agent workloads.
- [Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) — Jolicoeur-Martineau (2025). A 7M-parameter recursive network beats LLMs on ARC-style puzzles: depth through recursion, not size.
- [On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability](https://arxiv.org/abs/2608.30320) — Qiu et al. (Qwen) (2026). Gated DeltaNet hybridised with sparse attention and a 51B n-gram lookup table: a 2026 blueprint for sub-quadratic scaling.
- [Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464) — Yang, Kautz & Hatamizadeh (2024). Combines gating with the delta rule in linear attention (ICLR 2025); became the recurrent block inside Qwen3-Next and Qwen3.8-Next.
- [Gated DeltaNet-2: Decoupling Erase and Write in Linear Attention](https://arxiv.org/abs/2605.22791) — Hatamizadeh, Choi & Kautz (2026). Separates memory erasure from writes in linear attention (NeurIPS 2026), closing the associative-recall gap to softmax attention.
- [MiniMax-M1: Scaling Test-Time Compute Efficiently with Lightning Attention](https://arxiv.org/abs/2506.13585) — MiniMax (2025). Hybrid Lightning Attention MoE with a 1M context trained with CISPO RL, cutting RL compute dramatically at long thinking horizons.

**Where it is taught.**

- *University courses*
  - **[Stanford CS25](https://web.stanford.edu/class/cs25/)** · SSM / hybrid talk — From the authors
- *Books*
  - **[The Annotated S4](https://srush.github.io/annotated-s4/)** · Parts 1–3 · SSMs, HiPPO & diagonal-plus-low-rank convolution — The single clearest walkthrough of how SSMs actually compute
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · Hybrid linear-attention and Gated DeltaNet sections — Seeing where sub-quadratic layers sit inside modern backbones
  - **[mamba-minimal: Mamba in one PyTorch file](https://github.com/johnma2006/mamba-minimal)** · model.py selective_scan — The core of SSM/hybrid architectures without CUDA.
- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Mamba and State Space Models — Pictured
- *Blogs, podcasts & trackers*
  - **[Ahead of AI](https://magazine.sebastianraschka.com/)** · [LLM Research Papers: the 2026 list](https://magazine.sebastianraschka.com/p/llm-research-papers-2026-part1) — Hybrid architectures section

### LLM · Pretraining at scale

*How it is trained.*

#### Scaling laws & compute budgets  ·  Working

**Question.** Given a compute budget, how big a model on how many tokens?  
**You have it when** you can do the 6ND arithmetic and say why Chinchilla changed model sizes — and why everyone now over-trains.  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5  
**Unlocks.** Distributed training & precision  

**Papers.**

- ★ [Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361) — Kaplan et al. (2020). Loss as a power law in parameters, data and compute; the budgeting frame.
- ★ [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556) — Hoffmann et al. (2022). The data/parameter ratio; why GPT-3 was undertrained.
- [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — Brown et al. (2020). Scale + in-context learning; the moment the API became a product.
- [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682) — Wei et al. (2022). The claim that some abilities appear abruptly with scale.
- [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004) — Schaeffer, Miranda & Koyejo (2023). The counterpoint: emergence is often the metric, not the model.
- [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) — Grattafiori et al. (2024). The most detailed open account of pretraining and post-training a frontier-class dense model.
- [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) — Sutton (2019). General methods that scale with compute beat hand-built knowledge. One page that explains the last decade.
- [How much do language models memorize?](https://arxiv.org/abs/2505.24832) — Morris et al. (2025). About 3.6 bits per parameter: a measured capacity, after which models start to generalise (ICML 2026 honourable mention).

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L9 & L11 · Scaling laws; A3 — Fit your own
  - **[YouTube · Welch Labs · Visual Deep Learning, Double Descent, Scaling & SAEs](https://www.youtube.com/@WelchLabsVideo)** · Scaling laws & loss landscapes visualized — Why predictable power laws emerge
  - **[YouTube · Yannic Kilcher · Frontier AI Paper Explained Archive](https://www.youtube.com/@YannicKilcher)** · Chinchilla, GPT-3 & frontier model technical analyses — Critical evaluation of lab claims
- *Books*
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Transformer maths chapter — With real numbers
  - **[Dive into DL 2e](https://d2l.ai/)** · Transformers · Scaling Laws — Compute-optimal scaling laws and Transformer optimization
- *Essays & practitioner shelves*
  - **[Brrrr · Kipply · EleutherAI](https://horace.io/brrr_intro.html)** · EleutherAI · Transformer math 101 — FLOPs, params, tokens
- *Blogs, podcasts & trackers*
  - **[Dwarkesh Podcast](https://www.dwarkesh.com/)** · Interviews on compute, scaling and timelines — The arguments behind the capital spending
  - **[Epoch AI](https://epoch.ai/)** · Trends in training compute and model size — The scaling curves, with sources

#### Distributed training & precision  ·  Deep

**Question.** How do you train a model that does not fit on one GPU?  
**You have it when** you can say what data, tensor, pipeline and ZeRO parallelism split, and what BF16/FP8 buys.  
**Needs.** Scaling laws & compute budgets · GPU performance & the roofline  

**Papers.**

- ★ [ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/abs/1910.02054) — Rajbhandari, Samyam, Ruwase & He (2019). Shard optimizer, gradients and parameters; the memory math of training.
- ★ [Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053) — Shoeybi et al. (2019). Tensor parallelism: splitting one matmul across GPUs.
- [Mixed Precision Training](https://arxiv.org/abs/1710.03740) — Micikevicius et al. (2017). FP16 compute with FP32 master weights and loss scaling; the start of low-precision training.
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437) — DeepSeek-AI (2024). MLA, auxiliary-loss-free MoE, multi-token prediction and FP8 training in one report.
- [What Matters for NVFP4 Training? A Comparative Study of Low-Precision Pretraining Recipes](https://arxiv.org/abs/2610.24343) — Agrusa et al. (2026). 4-bit floating-point pretraining compared recipe by recipe, up to a trillion tokens.
- [TorchTitan: One-stop PyTorch native solution for production ready LLM pre-training](https://arxiv.org/abs/2410.06511) — Liang et al. (Meta) (2024). PyTorch-native composable 3D/4D parallelism (FSDP2, TP, PP, CP, Float8) cleanly replacing legacy monolithic trainers (ICLR 2025).
- [Full-Stack FP4: Stable LLM Pretraining with Quantized Projections, Optimizers, and Attention](https://arxiv.org/abs/2607.04422) — Ding et al. (2026). Pushes 4-bit precision across projections, attention and optimiser states simultaneously while preserving multi-billion training stability.
- [FlashCP: Load-Balanced Communication-Efficient Context Parallelism for LLM Training](https://arxiv.org/abs/2606.08476) — Wang et al. (2026). Fixes causal load imbalance and ring-communication stalls in million-token context-parallel pretraining.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L7–8 · Parallelism; A2 — DDP and sharding you implement
  - **[CMU 11-868](https://llmsystem.github.io/llmsystem2026fall/)** · Distributed training lectures — A second view
- *Books*
  - **[Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook)** · The whole playbook — Worked parallelism
  - **[ML Engineering (Bekman)](https://github.com/stas00/ml-engineering)** · Training & debugging chapters — What breaks at scale
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Sharding and parallelism chapters — Data, tensor and pipeline parallelism costed out
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · Multi-node training chapters — Networking and parallelism in practice
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · Composable FSDP2 + TP + PP + CP + EP recipes — How modern PyTorch pretrains trillion-parameter models cleanly
  - **[Stanford CS336 Repos](https://github.com/stanford-cs336)** · Assignment 2 · DDP & ZeRO-style sharded optimiser — Distributed training primitives built from scratch
  - **[build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt)** · DDP section — First taste of data-parallel training.
  - **[LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles)** · Puzzles 2–7 — Collectives (all-reduce, all-gather, reduce-scatter) are learned by implementing the schedule
  - **[Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial)** · step4 TP, step5–6 DP, step7–8 PP — The only from-scratch build that covers TP, DP and PP in one codebase
  - **[gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast)** · tp.py — Megatron-style tensor parallelism in about 150 lines

#### A pretraining run, end to end  ·  Working

**Question.** What does it take to go from tokens to a base model you can evaluate?  
**You have it when** you can run a small pretraining job, read val loss against a benchmark, and say why they disagree.  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5 · Tokenization  
**Unlocks.** Instruction tuning (SFT)  

**Papers.**

- ★ [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — Brown et al. (2020). Scale + in-context learning; the moment the API became a product.
- ★ [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) — Grattafiori et al. (2024). The most detailed open account of pretraining and post-training a frontier-class dense model.
- [GPT-4 Technical Report](https://arxiv.org/abs/2303.08774) — OpenAI (2023). The frontier model report that set the chat era's capability bar.
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) — Yang et al. (2025). An open family from 0.6B to 235B with a thinking switch; the report documents the staged training.
- [Gemma 3 Technical Report](https://arxiv.org/abs/2503.19786) — Gemma Team (2025). How a small open multimodal model is trained and distilled from a frontier one.
- [Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653) — Kimi Team (2026). An open-weights frontier model with native vision and a 1M context; the most-read model report of 2026.
- [Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770) — Gemma Team (2026). An open multimodal family in dense and MoE variants with a thinking mode.
- [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](https://arxiv.org/abs/2512.02556) — DeepSeek-AI (2025). DeepSeek Sparse Attention (DSA) plus scaled agentic RL: open weights matching frontier reasoning on IMO and IOI.
- [2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656) — Team OLMo (AI2) (2024). Fully open weights, data, code and stability fixes (QK-norm, z-loss, mid-training annealing) documented with every failure mode.
- [Olmo 3](https://arxiv.org/abs/2512.13961) — Team Olmo (AI2) (2025). Full open model flow — pretraining, mid-training, SFT, DPO and RLVR checkpoints and data — for open reasoning models.
- [GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models](https://arxiv.org/abs/2508.06471) — GLM-4.5 Team (2025). Open 355B/32B MoE unifying agentic tool use, reasoning and coding in one hybrid-thinking backbone.

**Where it is taught.**

- *University courses*
  - **[YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)** · Lecture 9 · Let's reproduce GPT-2 (124M) in PyTorch — DDP, FlashAttention, mixed precision & HellaSwag eval
- *Books*
  - **[Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** · The whole playbook — A 2025 run with every decision explained
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 5 · pretraining on unlabelled data — A training loop, loss curves and loading GPT-2 weights
  - **[modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt)** · train_gpt.py · complete single-file speedrun loop — Modern pretraining distilled into one readable script
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · Pretraining script and clean PyTorch model file — Run a full pretrain-to-chat pipeline in an afternoon
  - **[llm.c (Repo)](https://github.com/karpathy/llm.c)** · train_gpt2.c · complete training loop in ~1,000 lines of C — Proves there is zero magic inside a training framework
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · End-to-end Llama 3 / DeepSeek-V3 pretraining configs — Production distributed training without legacy boilerplate
  - **[build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt)** · Full lecture — A complete small pretraining run you write yourself.
  - **[Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial)** · sanity-check loss curves on TinyLlama — Teaches you to prove each parallel version is numerically equivalent
- *Videos & visual guides*
  - **[nanochat / autoresearch](https://github.com/karpathy/nanochat)** · base_train — One node, end to end
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's reproduce GPT-2 (124M) — On video
  - **[Deep Dive](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · Pretraining section — What a base model is
- *Essays & practitioner shelves*
  - **[A Recipe for Training NNs](https://karpathy.github.io/2019/04/25/recipe/)** · Sections 1–3 · know the data, set up the skeleton, overfit — The order to bring up a training run

### LLM · Post-training

*How it becomes useful.*

#### Instruction tuning (SFT)  ·  Core

**Question.** How does a base model become an assistant?  
**You have it when** you can build a chat template and SFT set, and explain why 1,000 good examples can be enough.  
**Needs.** A pretraining run, end to end  
**Unlocks.** Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning · Distillation & small models  

**Papers.**

- ★ [Finetuned Language Models Are Zero-Shot Learners](https://arxiv.org/abs/2109.01652) — Wei et al. (2021). Instruction tuning on many tasks generalises to unseen tasks.
- ★ [LIMA: Less Is More for Alignment](https://arxiv.org/abs/2305.11206) — Zhou et al. (2023). Data quality over quantity; 1,000 good examples can align a model.
- [Self-Instruct: Aligning Language Models with Self-Generated Instructions](https://arxiv.org/abs/2212.10560) — Wang, Kordi, Mishra, Liu, Smith, Khashabi & Hajishirzi (2022). Synthetic instruction data; the data flywheel for post-training.
- [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — Ouyang et al. (2022). RLHF at scale: SFT → reward model → PPO; the InstructGPT recipe.
- [LIMO: Less is More for Reasoning](https://arxiv.org/abs/2502.03387) — Ye et al. (2025). 817 carefully curated reasoning traces unlock strong mathematical reasoning (COLM 2025), showing SFT elicits rather than teaches reasoning.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L3 · SFT — The lecture
  - **[DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)** · Module 2 · supervised fine-tuning & data curation — Turning base checkpoints into instruction followers
  - **[DeepLearning.AI × UW & NexusFlow · Post-training of LLMs](https://www.deeplearning.ai/short-courses/post-training-of-llms/)** · SFT data formatting & training mechanics — Clean hands-on SFT walkthrough
  - **[Hugging Face Learn · The LLM Course (Transformers, Fine-Tuning & Alignment)](https://huggingface.co/learn/llm-course/)** · Fine-tuning & TRL post-training units — End-to-end open-weight adaptation
  - **[Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/)** · Chapter 1 · instruction tuning small models with TRL — Clean, runnable SFT workflows
  - **[YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · Supervised fine-tuning & assistant psychology — Why hallucinations happen and how SFT shapes behavior
- *Books*
  - **[RLHF book](https://rlhfbook.com)** · Instruction tuning chapter — Formats and pitfalls
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 7 · instruction fine-tuning — Written
  - **[Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** · Post-training chapters — Chat templates, SFT and what went wrong
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · SFT, DPO and LoRA training scripts — Post-training stages without framework magic
  - **[Open-R1 (Repo)](https://github.com/huggingface/open-r1)** · SFT distillation scripts on verified CoT traces — Turning verifiable traces into strong small reasoners
  - **[HF Smol Course (Tutorial)](https://github.com/huggingface/smol-course)** · Module 1 · supervised fine-tuning & chat templates — Run a clean SFT job with TRL in an hour
- *Videos & visual guides*
  - **[Deep Dive](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · SFT section — Base → assistant
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · smol course · LLM Course fine-tuning — Hands-on
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · Fine-tuning courses — When to tune and how to start

#### Preference alignment: RLHF, DPO  ·  Core

**Question.** How do human preferences become a training signal?  
**You have it when** you can write the DPO loss, explain the reward model in RLHF, and say what reward hacking is.  
**Needs.** Instruction tuning (SFT) · Reinforcement learning fundamentals  
**Unlocks.** RL with verifiable rewards & reasoning · Guardrails & safety training  

**Papers.**

- ★ [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) — Ouyang et al. (2022). RLHF at scale: SFT → reward model → PPO; the InstructGPT recipe.
- ★ [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/abs/2305.18290) — Rafailov, Sharma, Mitchell, Ermon, Manning & Finn (2023). Preference tuning without a separate reward model or RL loop.
- [Deep Reinforcement Learning from Human Preferences](https://arxiv.org/abs/1706.03741) — Christiano et al. (2017). The preference-learning foundation under RLHF.
- [Learning to Summarize from Human Feedback](https://arxiv.org/abs/2009.01325) — Stiennon et al. (2020). The first clear language-model-from-human-feedback result.
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) — Bai et al. (2022). Preferences from AI feedback against written principles (RLAIF).
- [Tulu 3: Pushing Frontiers in Open Language Model Post-Training](https://arxiv.org/abs/2411.15124) — Lambert et al. (2024). A fully open post-training recipe: SFT → DPO → RL with verifiable rewards.
- [HybridFlow: A Flexible and Efficient RLHF Framework](https://arxiv.org/abs/2409.19256) — Sheng et al. (ByteDance) (2024). The systems paper behind verl (EuroSys 2025): separates single-controller RL dataflow from multi-controller GPU engines.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L3 · RLHF/DPO — The lecture
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L15–16 · Alignment; A5 — DPO on a real model
  - **[Stanford CS329H](https://web.stanford.edu/class/cs329h/)** · Preference models, RLHF and DPO lectures — The theory of learning from comparisons, before the LLM recipes
  - **[CMU 10-423/623](https://www.mlcourse.org/10423)** · RLHF lecture — Preference alignment in one sitting
  - **[Princeton COS 597R](https://princeton-cos597r.github.io/)** · Post-training and alignment readings — The alignment line, in reading order
  - **[Coursera · DeepLearning.AI × AWS · Generative AI with Large Language Models](https://www.coursera.org/learn/generative-ai-with-llms)** · Week 3 · RLHF & alignment overview — How human feedback shapes LLM outputs
  - **[DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)** · Module 2 · reward modeling & RLHF — Alignment and reward-hacking diagnostics
  - **[DeepLearning.AI × UW & NexusFlow · Post-training of LLMs](https://www.deeplearning.ai/short-courses/post-training-of-llms/)** · DPO & preference alignment implementation — Directly coding preference optimization
  - **[Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/)** · Chapter 2 · DPO & ORPO preference alignment — Hands-on alignment on single GPUs
- *Books*
  - **[RLHF book](https://rlhfbook.com)** · Reward models, PPO, DPO chapters — The reference
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Ch. 4 · alignment — Instruction tuning, RLHF and DPO with the maths
  - **[Super Study Guide](https://superstudy.guide/transformers-large-language-models/)** · Training and tuning part — SFT, RLHF and preference tuning, drawn
  - **[Russell · Human Compatible](https://people.eecs.berkeley.edu/~russell/hc.html)** · Ch. 7–8 · preference uncertainty and deference to humans — The conceptual roots behind learning objectives from human feedback
  - **[verl (Repo)](https://github.com/verl-project/verl)** · PPO / RLHF hybrid-controller architecture — Production RLHF dataflow separating actors, critics and rollouts
  - **[HF Smol Course (Tutorial)](https://github.com/huggingface/smol-course)** · Module 2 · DPO & preference alignment notebooks — Align your own SFT checkpoint with working code
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · RLHF and PPO · DPO videos — The alignment losses, derived
- *Blogs, podcasts & trackers*
  - **[Interconnects](https://www.interconnects.ai/)** · Posts on open post-training recipes — From inside the work

#### RL with verifiable rewards & reasoning  ·  Working

**Question.** How do models learn to think longer, and when is thinking worth paying for?  
**You have it when** you can explain GRPO with verifiable rewards and when more test-time compute beats a bigger model.  
**Now (Nov 2026).** Sequence-level policy optimization (GSPO) stabilizes MoE RL, while zero-data self-play (Absolute Zero) and latent reasoning push past static corpora. Thinking tokens are still billed before the answer — budget them.  
**Needs.** Preference alignment: RLHF, DPO  
**Unlocks.** Training agents (agentic RL) · Math, theorem proving & formal verification  

**Papers.**

- ★ [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/abs/2402.03300) — Shao et al. (2024). GRPO; group-relative advantages without a critic.
- ★ [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) — DeepSeek-AI (2025). RLVR at scale; reasoning as a trainable behavior, not only a prompt.
- ★ [Group Sequence Policy Optimization](https://arxiv.org/abs/2507.18071) — Zheng et al. (Qwen) (2025). Sequence-level importance ratios replace token-level GRPO clipping, stabilising large-scale MoE reasoning RL without routing replay.
- [Training Verifiers to Solve Math Word Problems](https://arxiv.org/abs/2110.14168) — Cobbe et al. (2021). GSM8K and the verifier idea: sample many, let a checker choose.
- [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050) — Lightman et al. (2023). Process supervision: reward each reasoning step, not only the answer.
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314) — Snell, Lee, Xu & Kumar (2024). Thinking longer as a scaling axis, with a compute-optimal rule.
- [s1: Simple test-time scaling](https://arxiv.org/abs/2501.19393) — Muennighoff et al. (2025). 1,000 examples plus budget forcing gets most of the reasoning gain.
- [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/abs/2503.14476) — Yu et al. (2025). An open, reproducible RLVR recipe for long reasoning.
- [Reasoning Models Don't Always Say What They Think](https://arxiv.org/abs/2505.05410) — Chen et al. (2025). Visible reasoning often omits what actually drove the answer; do not read a trace as a log.
- [The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity](https://arxiv.org/abs/2506.06941) — Shojaee et al. (2025). Reasoning models collapse past a complexity threshold; the most-argued-over paper of 2025.
- [Nemotron-Cascade 2: Post-Training LLMs with Cascade RL and Multi-Domain On-Policy Distillation](https://arxiv.org/abs/2603.19220) — Yang et al. (2026). An open 30B model reaching olympiad-gold level through staged RL and on-policy distillation.
- [Understanding R1-Zero-Like Training: A Critical Perspective](https://arxiv.org/abs/2503.20783) — Liu et al. (2025). Dr. GRPO removes length and std-dev bias in GRPO and shows base models already exhibit self-reflection before RL.
- [Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) — Zhao et al. (2025). One model proposes coding tasks and solves them against a Python executor, bootstrapping reasoning with zero external training data.
- [DeepSeek-R1 Thoughtology: Let's think about LLM Reasoning](https://arxiv.org/abs/2504.07128) — Marjanović et al. (2025). Deep empirical anatomy of R1 reasoning chains: sweet-spot thinking length, rumination loops, language mixing and safety vulnerabilities.
- [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) — Hao et al. (Meta FAIR) (2024). Feeds hidden states back as continuous thoughts instead of verbal tokens (COLM 2025), opening the latent-reasoning paradigm.
- [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171) — Geiping et al. (2025). A looped Transformer block iterates arbitrarily many times in latent space at test time without emitting verbal chain-of-thought.
- [Scaling Self-Play with Self-Guidance](https://arxiv.org/abs/2604.20209) — Bailey et al. (2026). Scales verifier-backed self-play by having the model generate adaptive hints and curriculum problems at the edge of its ability.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L4 · RL with LLMs — PPO → GRPO/RLVR → OPD
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L16 · RL for reasoning; A5 — GRPO you implement
  - **[CMU 11-711](https://cmu-anlp.org/)** · Reasoning lectures — Reasoning models as part of the NLP curriculum
  - **[DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)** · Modules 2–3 · PPO & GRPO for reasoning — Verifiable-reward RL in practice
  - **[DeepLearning.AI × Predibase · Reinforcement Fine-Tuning LLMs with GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo)** · Whole course · GRPO & programmable verifiable rewards — Compact hands-on implementation of DeepSeek-R1-style RL
  - **[DeepLearning.AI × UW & NexusFlow · Post-training of LLMs](https://www.deeplearning.ai/short-courses/post-training-of-llms/)** · Online RL with verifiable rewards — Compact bridge into reasoning RL
  - **[YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · Reinforcement learning & verifiable reasoning (DeepSeek-R1) — Clearest conceptual explanation of RLVR
- *Books*
  - **[Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch)** · RL chapters · training a reasoning model — RLVR written
  - **[Dive into DL 2e](https://d2l.ai/)** · Language Models · Distillation & Reasoning — Training reasoning models and distillation in runnable notebooks
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Reasoning chapter (added 2026) — Test-time compute and reasoning training
  - **[RLHF book](https://rlhfbook.com)** · RL with verifiable rewards and reasoning chapters — The post-R1 recipe from someone running it
  - **[Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch)** · GRPO and reasoning post-training chapters — Verifiable-reward RL wired onto your own model
  - **[GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero)** · grpo.py · group rollouts, advantage normalisation & verifiable rewards — The clearest minimal codebase for RLVR / GRPO
  - **[Open-R1 (Repo)](https://github.com/huggingface/open-r1)** · GRPO recipes with vLLM rollout workers — How real multi-GPU reasoning RL jobs are structured
  - **[verl (Repo)](https://github.com/verl-project/verl)** · GRPO, DAPO and GSPO training recipes — The open engine behind 2025–26 reasoning models
  - **[Stanford CS336 Repos](https://github.com/stanford-cs336)** · Assignment 5 · GRPO & reasoning RL — End-to-end alignment and RLVR assignment
  - **[Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms)** · Pure RL, SFT+RL and inference-scaling breakdown — The cleanest synthesis of the post-R1 reasoning papers
  - **[Deep (Learning) Focus](https://cameronrwolfe.substack.com/)** · Reasoning RL & post-training deep dives — Full derivations comparing PPO, GRPO, DAPO and GSPO
  - **[Thinking Machines Blog](https://thinkingmachines.ai/blog/)** · RL stability and policy-gradient precision essays — What silently breaks RLVR runs at scale
  - **[Unsloth RL / GRPO Playbook](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide)** · GRPO / GSPO single-GPU notebooks & reward-function guide — Train your own mini-R1 reasoner on consumer hardware
  - **[nanoAhaMoment: single-file RL for LLMs](https://github.com/McGill-NLP/nano-aha-moment)** · nano_r1 notebook — See the full RLVR loop in one file.
- *Videos & visual guides*
  - **[Illustrated (Alammar)](https://jalammar.github.io/)** · The Illustrated DeepSeek-R1 — The recipe, pictured
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Reasoning LLMs — Test-time compute
- *Open courses & repos*
  - **[Deep-ML problems](https://www.deep-ml.com/problems)** · Problems 101, 224, 225 — GRPO objective, group advantages and KL estimator.

#### Training agents (agentic RL)  ·  Deep

**Question.** How do you train the model inside the agent loop, not just prompt it?  
**You have it when** you can describe an environment + verifier setup for RL on multi-step tool use.  
**Now (Nov 2026).** Agent environments (terminal, SWE, synthetic SQL/API world models) are full RL training grounds: self-play SWE-RL, RAGEN-2, and Skill Self-Play train multi-turn tool policies end to end without human trajectories.  
**Needs.** RL with verifiable rewards & reasoning · Tool use & the agent loop  

**Papers.**

- ★ [The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://arxiv.org/abs/2509.02547) — Zhang et al. (2025). RL that trains the model inside the agent loop, surveyed.
- ★ [Training Software Engineering Agents and Verifiers with SWE-Gym](https://arxiv.org/abs/2412.21139) — Pan et al. (2024). Environments for training coding agents, not just testing them.
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) — Wang et al. (2023). A skill library that grows from its own loop.
- [Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534) — Kimi Team (2025). An open model post-trained for tool use with large-scale synthetic agent trajectories and RL.
- [SWE-smith: Scaling Data for Software Engineering Agents](https://arxiv.org/abs/2504.21798) — Yang et al. (2025). A pipeline that manufactures tens of thousands of coding-agent training tasks from any repository.
- [Agent World Model: Infinity Synthetic Environments for Agentic Reinforcement Learning](https://arxiv.org/abs/2602.10090) — Wang et al. (2026). A thousand code-defined synthetic environments for training tool-using agents with RL.
- [Qwen-AgentWorld: Language World Models for General Agents](https://arxiv.org/abs/2606.24597) — Zuo et al. (2026). A language model used as the simulated environment in which another agent is trained.
- [SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution](https://arxiv.org/abs/2502.18449) — Wei et al. (Meta) (2025). Trains on real GitHub PR evolution with lightweight rule-based rewards, lifting SWE-bench Verified without bespoke docker sandboxes.
- [Toward Training Superintelligent Software Agents through Self-Play SWE-RL](https://arxiv.org/abs/2512.18552) — Wei et al. (2025). A single model injects hard repository bugs and trains to repair them via self-play RL, scaling beyond human-authored issue datasets.
- [SkyRL-Agent: Efficient RL Training for Multi-turn LLM Agent](https://arxiv.org/abs/2511.16108) — Cao et al. (UC Berkeley) (2025). Asynchronous multi-turn rollout engine for training long-horizon tool-using agents at high GPU utilisation.
- [RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning](https://arxiv.org/abs/2504.20073) — Wang et al. (2025). Diagnoses the 'Echo Trap' in multi-turn agentic RL and introduces StarPO to stabilise trajectory-level optimisation.
- [RAGEN-2: Reasoning Collapse in Agentic RL](https://arxiv.org/abs/2604.06268) — Wang et al. (2026). Uncovers how multi-turn agentic RL silently collapses into template reasoning and shows mutual-information regularisation restores diversity.
- [Skill Self-Play: Pushing the Frontier of LLM Capability with Co-Evolving Skills](https://arxiv.org/abs/2607.22529) — Huang et al. (2026). Co-evolves a challenger and solver over reusable skill libraries so agent capabilities compound instead of plateauing.

**Where it is taught.**

- *University courses*
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · Advanced LLM Agents (Sp25) — Lectures on training agents
  - **[Stanford CS329A](https://cs329a.stanford.edu/)** · Self-improvement lectures — The course
  - **[DeepLearning.AI × Predibase · Reinforcement Fine-Tuning LLMs with GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo)** · Reward shaping & penalty design — Preventing reward hacking in task-specific RL
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 8 · Post-training — Tool calling internalised by training
  - **[Murphy · RL Overview](https://arxiv.org/abs/2412.05265)** · RL and LLMs chapter — Where language models enter the RL loop
  - **[GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero)** · Verifier reward loop and rollout sampling — The core skeleton every agentic RL trainer expands
  - **[verl (Repo)](https://github.com/verl-project/verl)** · Multi-turn tool-use and sandboxed rollout tutorials — Training agents inside real environments with RL
  - **[Deep (Learning) Focus](https://cameronrwolfe.substack.com/)** · Agentic RL & multi-turn post-training guides — Synthesising SWE-RL, RAGEN and environment scaling
  - **[nanoAhaMoment: single-file RL for LLMs](https://github.com/McGill-NLP/nano-aha-moment)** · Multi-GPU / VinePPO extensions — Optional extensions toward credit assignment.

#### Parameter-efficient fine-tuning  ·  Core

**Question.** How do you adapt a model by training 0.1% of it?  
**You have it when** you can say where LoRA adapters go, what rank means, and when fine-tuning beats prompting.  
**Needs.** Instruction tuning (SFT)  
**Unlocks.** Prompt, RAG or fine-tune? Adapting a model to your product  

**Papers.**

- ★ [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) — Hu et al. (2021). Parameter-efficient fine-tuning; adapters without full weights.
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — Dettmers, Pagnoni, Holtzman & Zettlemoyer (2023). 4-bit base + LoRA; fine-tuning on one consumer GPU.
- [DoRA: Weight-Decomposed Low-Rank Adaptation](https://arxiv.org/abs/2402.09353) — Liu et al. (2024). LoRA split into magnitude and direction; closes most of the gap to full fine-tuning.
- [Parameter-Efficient Transfer Learning for NLP](https://arxiv.org/abs/1902.00751) — Houlsby et al. (2019). Adapters: the first proof that a few added parameters per task are enough.
- [MinT: Managed Infrastructure for Training and Serving Millions of LLMs](https://arxiv.org/abs/2605.13779) — Cao et al. (2026). Adapters as the unit handed from training to serving: what PEFT looks like at fleet scale.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L3 · LoRA — The lecture
  - **[Stanford CS324](https://stanford-cs324.github.io/winter2022/)** · Adaptation notes — Probing, fine-tuning and lightweight tuning compared
  - **[MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940)** · Efficient fine-tuning lecture — LoRA and its relatives as an efficiency technique
  - **[CMU 11-667](https://2025.cmu-llms.org/)** · Fine-tuning and PEFT lectures — Adaptation methods in one place
  - **[CMU 10-423/623](https://www.mlcourse.org/10423)** · Parameter-efficient fine-tuning lectures — Adapters, prefix tuning and LoRA side by side
  - **[Princeton COS 597G](https://www.cs.princeton.edu/courses/archive/fall22/cos597G/)** · Parameter-efficient adaptation readings — Where adapters and prompt tuning came from
  - **[UMass CS685](https://people.cs.umass.edu/~miyyer/cs685/)** · Parameter-efficient adaptation lectures — Prompt tuning and LoRA explained
  - **[Penn CIS 7000](https://llm-class.github.io/)** · Adaptation lectures — Fine-tuning and PEFT
  - **[Coursera · DeepLearning.AI × AWS · Generative AI with Large Language Models](https://www.coursera.org/learn/generative-ai-with-llms)** · Week 2 · LoRA, QLoRA & instruction fine-tuning — Hands-on parameter-efficient tuning labs
  - **[DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training)** · Module 2 · LoRA & parameter-efficient post-training — Practical low-rank adaptation workflows
  - **[Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/)** · Chapter 3 · LoRA/QLoRA parameter-efficient tuning — Adapting compact open models cheaply
  - **[YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai)** · LoRA explained & coded from scratch — Low-rank adaptation in pure PyTorch
  - **[Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/)** · Weeks 6–7 · QLoRA fine-tuning open models — Fine-tuning on consumer GPUs
- *Books*
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Appendix E · LoRA — From scratch
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · Fine-tuning chapters — LoRA on language and image models with the real libraries
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Ch. 12 · fine-tuning generation models — LoRA and QLoRA with pictures
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 7 · finetuning — When to fine-tune, and how little you can train
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 5–6 · supervised fine-tuning; preference alignment — A fine-tuning run you can reproduce
  - **[Designing LLM Applications](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)** · Fine-tuning and adaptation chapters — Choosing between prompting, RAG and tuning
  - **[MLX-LM (Repo)](https://github.com/ml-explore/mlx-lm)** · LoRA & QLoRA fine-tuning tutorials — Fine-tune 7B–32B models on a single laptop
  - **[Thinking Machines Blog](https://thinkingmachines.ai/blog/)** · LoRA Without Regret empirical study — Exact rank, learning-rate and layer-placement rules for LoRA
  - **[HF Smol Course (Tutorial)](https://github.com/huggingface/smol-course)** · Module 3 · LoRA & parameter-efficient tuning — Memory-efficient adaptation with PEFT
  - **[Unsloth RL / GRPO Playbook](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide)** · Memory-efficient LoRA + RL kernels — Combining QLoRA with online RL rollouts
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · LoRA explained and coded — Low-rank adaptation from an empty file
- *Open courses & repos*
  - **[mlabonne/llm-course](https://github.com/mlabonne/llm-course)** · Fine-tuning notebooks — Community recipes
  - **[Unsloth docs](https://unsloth.ai/docs)** · Fine-tuning guide — The cheapest way to run a real LoRA job
  - **[Mastering LLMs (Parlance Labs)](https://parlance-labs.com/education/)** · Fine-Tuning with Axolotl · Napkin Math for Fine Tuning — Config-driven LoRA and the GPU maths
  - **[HF Open-Source AI Cookbook](https://huggingface.co/learn/cookbook/index)** · Fine-tuning notebooks — Training with PEFT and TRL
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · PEFT docs — Running LoRA/QLoRA
  - **[Fine-tuning APIs shelf](https://developers.openai.com/api/docs/guides/model-optimization)** · Hosted LoRA — What a managed run looks like before you run your own
  - **[Tinker & LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)** · Where LoRA adapters go and why — Evidence that all-layer LoRA is the default

#### Distillation & small models  ·  Working

**Question.** How does a big model teach a small one, and when is small enough?  
**You have it when** you can contrast logit, sequence-level and on-policy distillation and price student vs teacher.  
**Now (Nov 2026).** Adapt the harness before you distil: harness adaptation recovered ~90% of LLM performance on small models at ~4% of the cost (2607.08938).  
**Needs.** Instruction tuning (SFT)  

**Papers.**

- ★ [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531) — Hinton, Vinyals & Dean (2015). Teacher-student distillation; the idea behind small models.
- ★ [On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes](https://arxiv.org/abs/2306.13649) — Agarwal et al. (2023). Distil on the student's own samples; the basis of on-policy distillation.
- [DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter](https://arxiv.org/abs/1910.01108) — Sanh, Debut, Chaumond & Wolf (2019). Distillation applied to a Transformer: 40% smaller, 97% of the quality.
- [Textbooks Are All You Need](https://arxiv.org/abs/2306.11644) — Gunasekar et al. (2023). Data quality and synthetic data can substitute for scale in a narrow domain.
- [Rethinking On-Policy Distillation of Large Language Models: Phenomenology, Mechanism, and Recipe](https://arxiv.org/abs/2604.13016) — Li et al. (2026). When distilling on the student's own outputs works, and a recipe for it: the post-training theme of 2026.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L3 · distillation, on-policy — For LLMs
  - **[MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940)** · Distillation lectures — The efficiency view
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 8 · Post-training — Small models in agents
  - **[NLP with Transformers](https://github.com/nlp-with-transformers/notebooks)** · Ch. 8 · making Transformers efficient in production — Distillation, quantization and ONNX on one model, with measurements
  - **[Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch)** · Distillation chapter — Distilling reasoning into a smaller model
  - **[Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms)** · Distillation vs RL on small models section — When distilling traces beats running RL from scratch
  - **[Thinking Machines Blog](https://thinkingmachines.ai/blog/)** · On-Policy Distillation walkthrough — Why student-generated rollouts unlock 10× cheaper reasoning gains
- *Essays & practitioner shelves*
  - **[Tinker & LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)** · [Tinker cookbook · distillation recipe](https://tinker-docs.thinkingmachines.ai/) — A managed way to distil

### LLM · Inference & serving

*How it runs and what it costs.*

#### GPU performance & the roofline  ·  Working

**Question.** Is this operation compute-bound, memory-bound or overhead-bound?  
**You have it when** you can compute arithmetic intensity and explain why decode is memory-bound.  
**Needs.** The Transformer  
**Unlocks.** Distributed training & precision · Kernels & FlashAttention  

**Papers.**

- ★ [Roofline: An Insightful Visual Performance Model for Multicore Architectures](https://doi.org/10.1145/1498765.1498785) — Williams, Waterman & Patterson (2009). Compute vs bandwidth; the model behind every 'why is it slow' answer.
- [Efficiently Scaling Transformer Inference](https://arxiv.org/abs/2211.05102) — Pope et al. (2022). Prefill vs decode, latency vs throughput, and the partitioning maths of serving.
- [FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems](https://arxiv.org/abs/2601.00227) — Xing et al. (2026). Production-trace benchmark and verification loop for AI-generated GPU kernels across real serving workloads.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L5 · GPUs — The hardware model
  - **[Stanford CS149](https://gfxcourses.stanford.edu/cs149/)** · GPU lectures — Background
  - **[CMU 10-714](https://dlsyscourse.org/)** · Hardware acceleration and GPU lectures — What a tensor library does to run fast
  - **[CMU 11-868](https://llmsystem.github.io/llmsystem2026fall/)** · GPU programming lectures — CUDA basics aimed at LLM workloads
  - **[YouTube · GPU MODE · CUDA, Triton & High-Performance GPU Kernel Lectures](https://www.youtube.com/@GPUMODE)** · GPU profiling, memory bandwidth & roofline lectures — Hardware-first performance debugging
  - **[NVIDIA DLI · Deep Learning Institute (CUDA, TensorRT-LLM & Accelerated AI)](https://www.nvidia.com/en-us/training/self-paced-courses/)** · CUDA & GPU memory hierarchy labs — Hands-on profiling on real cloud GPUs
  - **[Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/)** · Module 3 efficiency — Optional bridge to parallel and CUDA ops.
  - **[YouTube · freeCodeCamp · CUDA Programming Course (12 h)](https://github.com/Infatoshi/cuda-course)** · profiling chapters (nsys/ncu) — Introduces the profilers early
  - **[MLC · Tianqi Chen · Machine Learning Compilation](https://mlc.ai/summer22/)** · Ep.5 automatic program optimization — Search-based tuning, as used by TVM, Triton autotune and tinygrad BEAM
- *Books*
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Ch. 1 · rooflines — Compute-bound against memory-bound, with exercises
  - **[ML Engineering (Bekman)](https://github.com/stas00/ml-engineering)** · Compute and accelerator chapters — What to check before you rent the GPUs
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · Profiling and hardware chapters — Find the bottleneck before you optimise
  - **[CUDA for LLMs](https://www.manning.com/books/cuda-for-llms)** · Roofline, memory coalescing and Hopper tensor-core chapters — Hardware bottlenecks explained with real benchmarks
  - **[GPU Programming with Triton](https://www.manning.com/books/gpu-programming-with-triton)** · Memory layout, strides and profiling chapters — Diagnosing memory-bound PyTorch bottlenecks
  - **[PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1)** · Ch. 1–6 · data parallelism, memory and performance considerations — How a GPU executes your code
  - **[ML Systems (Reddi)](https://mlsysbook.ai)** · Hardware acceleration chapter — Why accelerators look the way they do
  - **[llm.c (Repo)](https://github.com/karpathy/llm.c)** · Precision, memory bandwidth and cuBLASLt profiling notes — Bridging roofline theory to raw CUDA code
  - **[Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles)** · Block-size, masking and coalescing exercises — Internalising SRAM vs HBM memory movement
  - **[GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles)** · Thread/block indexing and shared-memory puzzles — Visual intuition for the GPU execution hierarchy
  - **[Thinking Machines Blog](https://thinkingmachines.ai/blog/)** · Defeating Nondeterminism in LLM Inference — Batch-invariant kernels and floating-point reproducibility
  - **[Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary)** · Device hardware & memory-hierarchy entries — The clearest modern reference for GPU architecture
  - **[Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html)** · Autotuning, SRAM tiling and GB/s roofline benchmarks — Measure your custom kernels directly against hardware peak
  - **[How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM)** · Arithmetic-intensity discussion per kernel — Every step is explained with roofline and memory-bandwidth reasoning
- *Open courses & repos*
  - **[GPU MODE](https://github.com/gpu-mode/lectures)** · [Modal GPU Glossary · GPU MODE](https://modal.com/gpu-glossary) — Community deep dives
  - **[Tensara](https://tensara.org/problems)** · GFLOPS leaderboard on each problem — Makes you reason about how far you are from the roofline, not just whether you pass
  - **[GPU MODE kernels](https://github.com/gpu-mode/reference-kernels)** · competition problem sets (amd, nvidia) — Real H100/MI300/B200 timing with a reference baseline
  - **[KernelBench](https://github.com/ScalingIntelligence/KernelBench)** · scripts/run_and_check.py speedup vs eager — Teaches honest benchmarking: correctness first, then speedup
- *Essays & practitioner shelves*
  - **[Brrrr · Kipply · EleutherAI](https://horace.io/brrr_intro.html)** · Horace He · Making DL go brrrr — The three regimes

#### Kernels & FlashAttention  ·  Deep

**Question.** How do you make attention fast without changing the maths?  
**You have it when** you can explain tiling and the online softmax, and write a fused kernel in Triton.  
**Now (Nov 2026).** FlashAttention-4 (Mar 2026) co-designs asymmetric pipelines and software-emulated exponentials for Blackwell tensor memory, while TileLang and CuTe DSLs are replacing hand-written CUDA.  
**Needs.** GPU performance & the roofline  

**Papers.**

- ★ [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135) — Dao, Fu, Ermon, Rudra & Ré (2022). Attention as an IO problem; tiling and SRAM.
- ★ [FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://arxiv.org/abs/2603.05451) — Zadouri, Hoehnerbach, Shah et al. (2026). Co-designs attention for Blackwell B200/GB200 asymmetric tensor-core vs exponential throughput in CuTe-DSL, reaching >1.6 PFLOP/s.
- [FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/abs/2307.08691) — Dao (2023). The second iteration; the kernel you actually write in CS336 A2.
- [FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision](https://arxiv.org/abs/2407.08608) — Shah et al. (2024). FlashAttention on Hopper: asynchrony and FP8.
- [Triton: An Intermediate Language and Compiler for Tiled Neural Network Computations](https://dl.acm.org/doi/10.1145/3315508.3329973) — Tillet, Kung & Cox (2019). The language most custom GPU kernels are now written in.
- [Block Sparse Flash Attention](https://arxiv.org/abs/2512.07011) — Ohayon et al. (2025). Hardware-friendly block-sparse FlashAttention kernels that turn dynamic long-context sparsity into real wall-clock speedups.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L6 · Kernels, Triton; A2 — FlashAttention-2 in Triton
  - **[CMU 11-868](https://llmsystem.github.io/llmsystem2026fall/)** · GPU programming lectures — A second view
  - **[YouTube · GPU MODE · CUDA, Triton & High-Performance GPU Kernel Lectures](https://www.youtube.com/@GPUMODE)** · CUDA, Triton, FlashAttention & torch.compile lectures — Production GPU kernel engineering from the authors
  - **[NVIDIA DLI · Deep Learning Institute (CUDA, TensorRT-LLM & Accelerated AI)](https://www.nvidia.com/en-us/training/self-paced-courses/)** · Custom GPU kernel optimization courses — Coalescing, shared memory and occupancy
  - **[YouTube · freeCodeCamp · CUDA Programming Course (12 h)](https://github.com/Infatoshi/cuda-course)** · CUDA kernels, matmul and Triton chapters — The gentlest code-along on-ramp before PMPP or the Boehm SGEMM post
  - **[MLC · Tianqi Chen · Machine Learning Compilation](https://mlc.ai/summer22/)** · Ep.2–3 TensorIR, Ep.7–8 GPU/tensor cores — Teaches the compiler view: a kernel is a schedule over a loop nest
- *Books*
  - **[Dive into DL 2e](https://d2l.ai/)** · Language Models · Decode Attention Kernels — Hardware-aware decode attention kernels
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · CUDA and compiler chapters — From PyTorch down to the kernel
  - **[CUDA for LLMs](https://www.manning.com/books/cuda-for-llms)** · Tiled GEMM, online softmax, FlashAttention & CUTLASS chapters — Modern LLM kernels built from first principles
  - **[GPU Programming with Triton](https://www.manning.com/books/gpu-programming-with-triton)** · Block-level Triton, FlashAttention and sparse-attention chapters — Write custom fused GPU kernels without raw CUDA C++
  - **[PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1)** · Convolution, stencil and tiling chapters — The parallel patterns every attention kernel is built from
  - **[llm.c (Repo)](https://github.com/karpathy/llm.c)** · dev/cuda kernels · fused layernorm, matmul, flash attention — Real CUDA optimisation steps with profiled timings
  - **[Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles)** · Puzzles 1–12 · tiling, reductions, softmax & matmul in Triton — The best hands-on ramp into writing GPU kernels
  - **[GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles)** · Prefix sum, convolution and tiled matmul puzzles — Core parallel primitives coded by hand
  - **[Stanford CS336 Repos](https://github.com/stanford-cs336)** · Assignment 2 · FlashAttention-2 forward & backward in Triton — Implement FlashAttention against automated correctness tests
  - **[Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary)** · CUDA execution model, warps, shared memory & tensor cores — Vocabulary required to read FlashAttention and Triton papers
  - **[Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html)** · Tutorials 01–06 · fused softmax, matmul, layernorm & FlashAttention — The reference implementations every Triton engineer starts from
  - **[flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal)** · flash.cu forward kernel — The smallest real FlashAttention you can hold in your head
  - **[How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM)** · Kernels 1–6 — The standard path for learning tiling, coalescing and register blocking
- *Open courses & repos*
  - **[GPU MODE](https://github.com/gpu-mode/lectures)** · GPU MODE lectures — Triton and CUDA, from the community
  - **[LeetGPU](https://leetgpu.com/challenges)** · Easy 1–3, Medium 4/5/16/22 — Graded kernel reps with a correctness checker; problem statements are mirrored in github.com/AlphaGPU/leetgpu-challenges
  - **[Tensara](https://tensara.org/problems)** · softmax, rms-norm, layer-norm, matmul variants — Fused-op practice with public reference solutions in github.com/tensara/problems
  - **[GPU MODE kernels](https://github.com/gpu-mode/reference-kernels)** · problems/pmpp_v2 — The PMPP book's exercises turned into a graded leaderboard
  - **[KernelBench](https://github.com/ScalingIntelligence/KernelBench)** · Level 1 single ops; Level 2 fusions — A large graded bank of fusion exercises

#### Memory maths & the KV cache  ·  Core

**Question.** How much VRAM does this model need at this context and batch size?  
**You have it when** you can compute weights + KV-cache memory by hand and say why GQA and MLA shrink it.  
**Needs.** The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA  
**Unlocks.** Serving: batching, paging, prefix caching · Quantization · Local & on-device LLM apps · Cost, unit economics & model lifecycle  

**Papers.**

- ★ [Efficiently Scaling Transformer Inference](https://arxiv.org/abs/2211.05102) — Pope et al. (2022). Prefill vs decode, latency vs throughput, and the partitioning maths of serving.
- [Fast Transformer Decoding: One Write-Head is All You Need](https://arxiv.org/abs/1911.02150) — Shazeer (2019). Multi-query attention; the first big KV-cache compression.
- [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245) — Ainslie, Lee-Thorp, de Jong, Zemlyanskiy, Lebrón & Sanghai (2023). Grouped-query attention; the default quality/memory trade-off.
- [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750) — Liu et al. (2024). Shows keys quantize per-channel and values per-token, shrinking KV cache memory 4× at 2-bit precision with no calibration data.
- [DuoAttention: Efficient Long-Context LLM Inference with Retrieval and Streaming Heads](https://arxiv.org/abs/2410.10819) — Xiao et al. (2024). Splits heads into retrieval heads (full KV) and streaming heads (sink + local window), cutting long-context KV memory over 2× (ICLR 2025).
- [ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference](https://arxiv.org/abs/2410.21465) — Sun et al. (2024). Stores low-rank keys on GPU and offloads sparse values to CPU (ICML 2025), boosting long-context batch sizes up to 6×.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L10 · Inference — Prefill vs decode
  - **[DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/)** · Text Generation lesson — KV cache written by hand in a notebook
- *Books*
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Memory and caching chapters — Where the VRAM goes at serving time
  - **[Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference)** · KV-cache quantization chapters — Shrinking serving VRAM at long context
  - **[nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm)** · block_manager.py · paged KV-cache allocation & hashing — KV-cache paging and prefix sharing in ~150 lines
  - **[Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary)** · HBM bandwidth and arithmetic-intensity guides — Why decode stalls on KV-cache memory reads
  - **[gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast)** · model.py KVCache + generate.py — Static KV cache is the core decode optimisation
  - **[Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang)** · radix-tree KV reuse — Prefix caching as a data structure you build
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · LLaMA explained · KV cache — Why the cache exists and what it stores
- *Open courses & repos*
  - **[LeetGPU](https://leetgpu.com/challenges)** · Medium 86 paged_attention, 96 int8_kv_cache_attention, 115 fused_qkv_rope_kv_cache_update — Turns KV-cache layout into kernels you have to get right
- *Essays & practitioner shelves*
  - **[Ahmad Osman threads](https://x.com/TheAhmadOsman/status/2057590224729911346)** · GPU Memory Math · Memory Bandwidth — The 2026 numbers
  - **[Brrrr · Kipply · EleutherAI](https://horace.io/brrr_intro.html)** · Kipply · inference arithmetic — Bytes and FLOPs per token

#### Serving: batching, paging, prefix caching  ·  Working

**Question.** How does one GPU serve a hundred users at once?  
**You have it when** you can explain continuous batching, paged KV and prefix caching, and read a throughput/latency curve.  
**Now (Nov 2026).** Disaggregated prefill/decode with KV-cache pools (Mooncake, Dynamo) and unified attention engines (FlashInfer) power production serving; vLLM 0.32 and SGLang remain the open defaults while TGI is archived.  
**Needs.** Memory maths & the KV cache  

**Papers.**

- ★ [Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) — Kwon et al. (2023). KV cache as virtual memory; vLLM's core idea.
- ★ [Orca: A Distributed Serving System for Transformer-Based Generative Models](https://www.usenix.org/conference/osdi22/presentation/yu) — Yu et al. (2022). Iteration-level (continuous) batching: the scheduler every engine now uses.
- ★ [FlashInfer: Efficient and Customizable Attention Engine for LLM Inference Serving](https://arxiv.org/abs/2501.01005) — Ye et al. (2025). The unified JIT attention kernel library powering vLLM and SGLang across paged, ragged and shared-prefix KV caches (MLSys 2025).
- [SGLang: Efficient Execution of Structured Language Model Programs](https://arxiv.org/abs/2312.07104) — Zheng et al. (2023). RadixAttention prefix caching and a runtime for multi-call LLM programs.
- [DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving](https://arxiv.org/abs/2401.09670) — Zhong et al. (2024). Prefill and decode have different bottlenecks; serve them on different GPUs.
- [Mooncake: A KVCache-centric Disaggregated Architecture for LLM Serving](https://arxiv.org/abs/2407.00079) — Qin et al. (Moonshot / Tsinghua) (2024). Production KVCache-centric disaggregated prefill/decode architecture behind Kimi (FAST 2025 Best Paper), pooling DRAM/SSD across nodes.
- [Paged Attention Meets FlexAttention: Unlocking Long-Context Efficiency in Deployed Inference](https://arxiv.org/abs/2506.07311) — Joshi et al. (2025). Combines PyTorch FlexAttention's programmable masks with PagedAttention so exotic attention variants serve without custom CUDA.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L10 · Inference — The lecture
  - **[CMU 11-868](https://llmsystem.github.io/llmsystem2026fall/)** · Serving lectures — Systems view
  - **[UW CSE 599K](https://courses.cs.washington.edu/courses/cse599k/25sp/)** · Scheduling, batching and serving-system readings — The serving literature in order
  - **[Harvard CS249r](https://mlsysbook.ai/)** · Scaling & inference systems chapters — Systems engineering from kernels to clusters
  - **[NVIDIA DLI · Deep Learning Institute (CUDA, TensorRT-LLM & Accelerated AI)](https://www.nvidia.com/en-us/training/self-paced-courses/)** · TensorRT-LLM & NIM inference optimization — Production GPU serving throughput
  - **[DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/)** · Batching and Continuous Batching lessons — The shortest hands-on path to understanding continuous batching
- *Books*
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Inference chapters — Latency against throughput, and what the KV cache costs
  - **[ML Engineering (Bekman)](https://github.com/stas00/ml-engineering)** · Inference chapter — A field guide to serving options and their metrics
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Engines, batching and scaling chapters — The serving stack named part by part
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · Inference optimisation chapters — Serving tuned for throughput
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 9 · inference optimisation — Model-level and service-level speedups
  - **[LLMs in Production](https://www.manning.com/books/llms-in-production)** · Serving and deployment chapters — Putting an open model behind an API
  - **[nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm)** · Full ~1,200-line engine · scheduler, prefix caching, TP, CUDA graphs — The fastest way to see how vLLM actually works inside
  - **[Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang)** · radix cache, chunked prefill, overlap scheduler — The step after nano-vllm: how a modern engine is actually organised
- *Videos & visual guides*
  - **[nanochat / autoresearch](https://github.com/karpathy/nanochat)** · Inference engine — In 300 lines
- *Essays & practitioner shelves*
  - **[vLLM / SGLang docs](https://docs.vllm.ai)** · vLLM · SGLang · Dynamo docs — The real engines

#### Quantization  ·  Working

**Question.** How many bits does a weight need, and what breaks when you cut them?  
**You have it when** you can explain INT8/INT4/FP8 weight quantization, outlier features, and measure the quality cost.  
**Now (Nov 2026).** On Blackwell GPUs both inference and native training (Quartet II) target FP8 and microscaled NVFP4; GGUF k-quants and BitNet 1.58-bit kernels remain the local/edge defaults.  
**Needs.** Memory maths & the KV cache  
**Unlocks.** Local & on-device LLM apps  

**Papers.**

- ★ [LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale](https://arxiv.org/abs/2208.07339) — Dettmers, Lewis, Belkada & Zettlemoyer (2022). Outlier-aware 8-bit inference; the quantization baseline.
- ★ [GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers](https://arxiv.org/abs/2210.17323) — Frantar, Ashkboos, Hoefler & Alistarh (2022). Post-training quantization that made 4-bit LLMs practical.
- ★ [Quartet II: Accurate LLM Pre-Training in NVFP4 by Improved Unbiased Gradient Estimation](https://arxiv.org/abs/2601.22813) — Panferov et al. (2026). Micro-scaled NVFP4 pretraining with unbiased gradient estimation (ICML 2026), cutting the FP4 loss gap in half on Blackwell GPUs.
- [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978) — Lin et al. (2023). Protect the salient weights; better 4-bit quality.
- [SmoothQuant: Accurate and Efficient Post-Training Quantization for Large Language Models](https://arxiv.org/abs/2211.10438) — Xiao et al. (2022). Move activation outliers into the weights so both can be INT8.
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — Dettmers, Pagnoni, Holtzman & Zettlemoyer (2023). 4-bit base + LoRA; fine-tuning on one consumer GPU.
- [The Era of 1-bit LLMs: All Large Language Models are in 1.58 Bits](https://arxiv.org/abs/2402.17764) — Ma et al. (2024). Ternary weights trained from scratch: the limit case of quantization.
- [Quartet: Native FP4 Training Can Be Optimal for Large Language Models](https://arxiv.org/abs/2505.14669) — Castro et al. (2025). Shows native FP4 forward and backward training on Blackwell can match FP8 accuracy via Hadamard rotations and stochastic rounding (NeurIPS 2025).

**Where it is taught.**

- *University courses*
  - **[MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940)** · Quantization lectures — The course
  - **[CMU 11-868](https://llmsystem.github.io/llmsystem2026fall/)** · Quantization and model-compression lectures — Compression as a systems problem
  - **[YouTube · GPU MODE · CUDA, Triton & High-Performance GPU Kernel Lectures](https://www.youtube.com/@GPUMODE)** · FP8 / INT4 / bit-level quantization kernel talks — Hardware-aligned low-precision math
  - **[DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/)** · linear quantizer, granularity, packing lessons — Every quantization formula you will later see in kernels, built in plain PyTorch
- *Books*
  - **[Super Study Guide](https://superstudy.guide/transformers-large-language-models/)** · Efficiency sections — Quantization and distillation in pictures
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Model optimisation chapters — Which quantization to use, and what it costs
  - **[Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference)** · PTQ, QAT, outlier handling and FP4/NF4 chapters — Practical quantization trade-offs measured end to end
  - **[ML Systems (Reddi)](https://mlsysbook.ai)** · Model optimisations chapter — Pruning, quantization and distillation as engineering trade-offs
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · Float8 & MXFP8 low-precision training recipes — Sub-16-bit pretraining enabled with torchao
  - **[MLX-LM (Repo)](https://github.com/ml-explore/mlx-lm)** · 4-bit / 8-bit affine quantization tools — Quantize and benchmark open weights locally
  - **[HF Smol Course (Tutorial)](https://github.com/huggingface/smol-course)** · Module 4–5 · evaluation & quantization/export — Measure, quantize and deploy the tuned model
  - **[Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html)** · absmax vs zero-point; LLM.int8 outliers — A 30-minute exercise that shows why outliers break naive int8
  - **[gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast)** · quantize.py int8/int4 weight-only — Weight-only quantization explained as memory-bandwidth arithmetic
- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Quantization — Pictured
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · Quantization explained — Post-training quantization and QAT with code
- *Open courses & repos*
  - **[LeetGPU](https://leetgpu.com/challenges)** · Medium 32 int8_quantized_matmul, 64 weight_dequantization, 81 int4_matmul — Quantized GEMM as a hands-on exercise
  - **[Tensara](https://tensara.org/problems)** · nvfp4-quantize, mxfp8-quantize, mxfp4-gemm — Block-scaled low-precision formats you implement yourself
- *Essays & practitioner shelves*
  - **[vLLM / SGLang docs](https://docs.vllm.ai)** · llm-compressor · llama.cpp — In practice
  - **[Local LLM shelf](https://github.com/ggml-org/llama.cpp)** · GGUF conversion · K-quants — Where quantization meets a real file format

#### Decoding, sampling & speculation  ·  Core

**Question.** How does a distribution over tokens become text — and faster?  
**You have it when** you can implement temperature, top-k and top-p and explain why speculative decoding is lossless.  
**Now (Nov 2026).** Feature-level multi-layer drafting (EAGLE-3) and asynchronous Speculative Speculative Decoding (SSD) push lossless speedups past 3–5×; speculation and prefix caching are table stakes.  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5  
**Unlocks.** Structured output & function calling  

**Papers.**

- ★ [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751) — Holtzman et al. (2019). Why greedy and beam search loop, and top-p sampling as the fix.
- ★ [Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192) — Leviathan, Kalman & Matias (2022). Draft-then-verify; latency reduction without changing the distribution.
- [Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads](https://arxiv.org/abs/2401.10774) — Cai et al. (2024). Speculation without a draft model: extra heads guess the next tokens.
- [EAGLE: Speculative Sampling Requires Rethinking Feature Uncertainty](https://arxiv.org/abs/2401.15077) — Li, Wei, Zhang & Zhang (2024). Draft at the feature level; the speculative method shipped in serving engines.
- [Turning Up the Heat: Min-p Sampling for Creative and Coherent LLM Outputs](https://arxiv.org/abs/2407.01082) — Nguyen et al. (2024). The truncation rule local-model users adopted over top-p.
- [EAGLE-3: Scaling up Inference Acceleration of Large Language Models via Training-Time Test](https://arxiv.org/abs/2503.01840) — Li et al. (2025). Multi-layer feature fusion and training-time draft simulation push lossless speculative decoding past 3–6× speedup in production engines.
- [Speculative Speculative Decoding](https://arxiv.org/abs/2603.03251) — Kumar, Dao & May (2026). Pre-speculates next draft trees asynchronously while the target model verifies (ICLR 2026), breaking the serial draft–verify bottleneck.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L10 · speculative decoding — The lecture
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L2 · sampling; L5 · speculation, MTP — Both halves
  - **[UW CSE 599K](https://courses.cs.washington.edu/courses/cse599k/25sp/)** · Speculative decoding readings — Decoding as a systems lever
  - **[ETH 263-5354](https://rycolab.io/classes/llm-s26/)** · Sampling and decoding lectures — Decoding as a mathematical choice
- *Books*
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Ch. 5 · inference — Decoding, caching and efficient generation
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 5.3 · decoding strategies — Temperature and top-k implemented
  - **[Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch)** · Inference-time scaling chapters — Self-consistency and search over samples, implemented
  - **[Designing LLM Applications](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)** · Decoding and inference chapters — What sampling settings change in an application
  - **[Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms)** · Test-time compute and budget-forcing section — How decoding-time search trades latency for accuracy
  - **[GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/)** · Greedy generation loop — The decoding loop before KV cache and sampling.
  - **[gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast)** · speculative decoding in generate.py — A draft/verify loop small enough to rewrite
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's build GPT (generate) — Sampling your own model
  - **[Transformer Explainer](https://poloclub.github.io/transformer-explainer/)** · Temperature, top-k and top-p sliders — Change sampling and watch the distribution move
- *Open courses & repos*
  - **[LeetGPU](https://leetgpu.com/challenges)** · Medium 60 top_p_sampling, 87 speculative_decoding_verification — The sampling and decoding hot path as kernels
- *Blogs, podcasts & trackers*
  - **[Chip Huyen's blog](https://huyenchip.com/blog/)** · [Generation configurations: temperature, top-k, top-p and test-time compute](https://huyenchip.com/2024/01/16/sampling.html) — Sampling explained for application builders

### LLM · Inside the model

*What it learned.*

#### Mechanistic interpretability  ·  Deep

**Question.** What is the model actually computing inside?  
**You have it when** you can find an induction head, run a probe, and say what a sparse-autoencoder feature is.  
**Needs.** The Transformer  

**Papers.**

- ★ [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html) — Elhage et al. (2021). The interpretability frame: residual stream, circuits, composition.
- ★ [Towards Monosemanticity: Decomposing Language Models With Dictionary Learning](https://transformer-circuits.pub/2023/monosemantic-features/index.html) — Bricken et al. (2023). Sparse autoencoders; features as the unit of interpretability.
- ★ [Circuit Tracing: Revealing Computational Graphs in Language Models](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) — Ameisen et al. (Anthropic) (2025). Cross-layer transcoders and attribution graphs that expose the step-by-step circuits behind model outputs.
- [In-context Learning and Induction Heads](https://arxiv.org/abs/2209.11895) — Olsson et al. (2022). The circuit behind in-context learning, and the phase change where it appears.
- [Interpretability in the Wild: a Circuit for Indirect Object Identification in GPT-2 Small](https://arxiv.org/abs/2211.00593) — Wang, Variengien, Conmy, Shlegeris & Steinhardt (2022). A concrete circuit; interpretability beyond toy tasks.
- [Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html) — Templeton et al. (2024). Sparse autoencoders at production scale: millions of interpretable features.
- [Toy Models of Superposition](https://arxiv.org/abs/2209.10652) — Elhage et al. (2022). Why one neuron carries many features, shown in models small enough to see.
- [Sparse Autoencoders Find Highly Interpretable Features in Language Models](https://arxiv.org/abs/2309.08600) — Cunningham et al. (2023). The method paper for sparse autoencoders on LLM activations.
- [Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2](https://arxiv.org/abs/2408.05147) — Lieberum et al. (2024). Open SAEs for every layer of an open model: the practical starting point for interpretability work.
- [On the Biology of a Large Language Model](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) — Lindsey et al. (2025). Attribution graphs trace multi-step reasoning, planning and refusals inside a production model.
- [Open Problems in Mechanistic Interpretability](https://arxiv.org/abs/2501.16496) — Sharkey et al. (2025). The field's own list of what is unsolved, by 29 of its researchers.
- [Mechanistic Data Attribution: Tracing the Training Origins of Interpretable LLM Units](https://arxiv.org/abs/2601.21996) — Chen et al. (2026). Influence functions trace an interpretable head back to the training data that created it.
- [Circuit Tracing in Vision-Language Models: Understanding the Internal Mechanisms of Multimodal Thinking](https://arxiv.org/abs/2602.20330) — Yang et al. (2026). Extends attribution-graph circuit tracing into vision-language models (CVPR 2026), separating visual grounding from language priors.

**Where it is taught.**

- *University courses*
  - **[Stanford CS25](https://web.stanford.edu/class/cs25/)** · Interpretability talk — From the people doing it
  - **[Stanford CS120](https://stanford-cs120.github.io/fall2026/)** · Interpretability lectures — A first pass before the Circuits papers
  - **[Stanford CS221M](https://cs221m.github.io/)** · Whole course · causal methods for interpretability — The causal-abstraction view, from the people who built it
  - **[Harvard CS 2881R](https://boazbk.github.io/mltheoryseminar/)** · Interpretability lecture — What interpretability can and cannot promise
  - **[YouTube · Welch Labs · Visual Deep Learning, Double Descent, Scaling & SAEs](https://www.youtube.com/@WelchLabsVideo)** · Sparse autoencoders & Transformer circuits episodes — Intuitive bridge into mechanistic interpretability
- *Books*
  - **[AI Safety Atlas](https://ai-safety-atlas.com/)** · Interpretability chapter — A readable way in before the papers
  - **[ARENA 3.0 (Tutorials)](https://www.arena.education/)** · Ch. 1.2–1.4 · induction heads, IOI circuits, SAEs & steering — The most thorough coding tutorial for mechanistic interpretability
- *Videos & visual guides*
  - **[Transformer Circuits](https://transformer-circuits.pub/)** · Framework · Induction heads · Monosemanticity — The programme
  - **[Distill](https://distill.pub/)** · [Zoom In: An Introduction to Circuits · Feature Visualization](https://distill.pub/2020/circuits/zoom-in/) — Where the circuits programme began
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · The Dark Matter of AI (mechanistic interpretability) — Sparse autoencoders, animated
- *Open courses & repos*
  - **[ARENA](https://github.com/callummcdougall/ARENA_3.0)** · Chapter 1 · TransformerLens, induction circuits, superposition and SAEs — The exercises that turn the Circuits papers into a skill
  - **[Neel Nanda's guides](https://www.neelnanda.io/mechanistic-interpretability/getting-started)** · Getting-started guide · glossary · annotated list of favourite papers — The reading order for the field, with opinions
  - **[BlueDot Impact](https://bluedot.org/)** · Interpretability week — Where interpretability fits in the safety picture
  - **[200 open problems (interp)](https://neelnanda.io/concrete-open-problems)** · Algorithmic problems & toy LM posts — Small enough to finish alone, real enough to teach the research loop.
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · TransformerLens · SAELens · nnsight — The tools

#### In-context learning & emergence  ·  Working

**Question.** Why does a model learn a new task from its prompt, and are 'emergent' abilities real?  
**You have it when** you can explain induction heads as an ICL mechanism and the metric argument against emergence.  
**Needs.** The Transformer  

**Papers.**

- ★ [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — Brown et al. (2020). Scale + in-context learning; the moment the API became a product.
- ★ [In-context Learning and Induction Heads](https://arxiv.org/abs/2209.11895) — Olsson et al. (2022). The circuit behind in-context learning, and the phase change where it appears.
- [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682) — Wei et al. (2022). The claim that some abilities appear abruptly with scale.
- [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004) — Schaeffer, Miranda & Koyejo (2023). The counterpoint: emergence is often the metric, not the model.
- [Transformers learn in-context by gradient descent](https://arxiv.org/abs/2212.07677) — von Oswald et al. (2022). A forward pass can implement a step of gradient descent: one mechanism for in-context learning.
- [Many-Shot In-Context Learning](https://arxiv.org/abs/2404.11018) — Agarwal et al. (2024). Hundreds of examples in a long window can rival fine-tuning.
- [In-Place Test-Time Training](https://arxiv.org/abs/2604.06169) — Feng et al. (2026). Turns existing MLP blocks into test-time fast-weight learners without changing the Transformer backbone (ICLR 2026 Oral).

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L2 · LLMs — The vocabulary
  - **[Berkeley CS182/282A](https://berkeley-cs182.github.io/fa26/)** · In-context learning lectures — What a Transformer does with examples in its prompt
  - **[Princeton COS 597G](https://www.cs.princeton.edu/courses/archive/fall22/cos597G/)** · Prompting and in-context learning readings — The first papers to take prompts seriously
  - **[UMass CS685](https://people.cs.umass.edu/~miyyer/cs685/)** · Prompting and in-context learning lectures — What prompting does, with evidence
  - **[JHU 601.471/671](https://self-supervised.cs.jhu.edu/fa2026/)** · In-context learning and prompting lectures — Careful about what is known
- *Books*
  - **[Deep (Learning) Focus](https://cameronrwolfe.substack.com/)** · In-context learning & test-time adaptation walkthroughs — Connecting ICL theory to 2025–26 test-time training papers
- *Videos & visual guides*
  - **[Transformer Circuits](https://transformer-circuits.pub/)** · In-context learning and induction heads — The mechanism
- *Open courses & repos*
  - **[200 open problems (interp)](https://neelnanda.io/concrete-open-problems)** · Training-dynamics / phase-change problems — Lets you study emergence directly on toy models.

## LLM Applications

*What do you build on an LLM today — and what is emerging next?* From the core building-block pools to horizontal agent apps, enterprise verticals and 2027+ frontier applications. **Authoritative taxonomy base:** Huyen (AI Engineering, O'Reilly 2025) · Anthropic (Building Effective Agents) · Weng (LLM Powered Autonomous Agents). *+ 2026–27 autonomous coding/OS agents, enterprise verticals, neural worlds & agentic commerce.* Two parts: the engineering ladder (how you engineer around the model) and the application families (what you build).

### The engineering ladder

*What do you engineer around the model — and how do you build software with AI?* Five ascending rungs (one call → the window → the system → the run → the organisation) plus the practitioner's workbench for building with AI (specs & skills, Code Mode stacks, and parallel worktree ADEs). **Authoritative taxonomy base:** Schulhoff et al. (The Prompt Report) · Anthropic (Context Engineering, 2025) · OpenAI (Harness Engineering, 2026) · Osmani/Cherny (Loop Engineering, 2026) · Graph Engineering Survey (2026). *+ Five-rung abstraction ladder from single prompt calls to coordinated agent graphs.*

#### Prompt engineering  ·  Core  ·  rung 1, 2020–2024

**Question.** How do I phrase one call so the model does the task?  
**You have it when** you can write a prompt as a spec with examples, and prove a change helped on a fixed set.  
**Now (Nov 2026).** Prompt writing is increasingly automated: DSPy, GEPA and TextGrad search for the prompt against an eval.  
**Needs.** Pretrain-then-finetune: BERT, GPT, T5  
**Unlocks.** Context engineering · Structured output & function calling · Choosing models: APIs, open weights & self-hosting · RAG pipelines · Tool use & the agent loop · Planning & reasoning in agents  

**Papers.**

- ★ [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165) — Brown et al. (2020). Scale + in-context learning; the moment the API became a product.
- ★ [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903) — Wei et al. (2022). Decomposition as a prompt pattern; the reasoning baseline.
- ★ [The Prompt Report: A Systematic Survey of Prompt Engineering Techniques](https://arxiv.org/abs/2406.06608) — Schulhoff et al. (2024). The taxonomy of prompting techniques, with a vocabulary.
- [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916) — Kojima et al. (2022). 'Let's think step by step': reasoning elicited by one sentence.
- [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) — Wang et al. (2022). Sample several chains and vote; the simplest test-time compute.
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) — Yao et al. (2023). Search over reasoning steps instead of a single chain.
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) — Khattab et al. (2023). Programs, not prompt strings; optimize the pipeline.
- [GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning](https://arxiv.org/abs/2507.19457) — Agrawal et al. (2025). Prompts optimised by reflective search beat RL fine-tuning on several tasks.
- [TextGrad: Automatic "Differentiation" via Text](https://arxiv.org/abs/2406.07496) — Yuksekgonul et al. (2024). Natural-language feedback as a gradient through a pipeline.
- [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) — Yang et al. (2023). OPRO: let the model propose and score its own prompts.
- [Optimizing Instructions and Demonstrations for Multi-Stage Language Model Programs](https://arxiv.org/abs/2406.11695) — Opsahl-Ong et al. (2024). MIPROv2: the optimiser behind DSPy; prompts for a whole pipeline tuned together.

**Where it is taught.**

- *University courses*
  - **[CMU 11-711](https://cmu-anlp.org/)** · Prompting lecture — Academic view
  - **[DeepLearning.AI × Databricks · DSPy: Build and Optimize Agentic Apps](https://www.deeplearning.ai/short-courses/dspy-build-and-optimize-agentic-apps/)** · Whole course · programmatic prompting & automated optimization — Taught by DSPy's creator Omar Khattab
  - **[Google × Kaggle · 5-Day Gen AI Intensive Course](https://www.kaggle.com/learn-guide/5-day-genai)** · Day 1 · foundational models & prompt engineering whitepaper — Concise, tested prompting guide
  - **[YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI)** · How I Use LLMs · practical daily workflows — High-leverage everyday LLM usage
  - **[Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/)** · Prompt engineering & Claude API course — Structured outputs, caching and evals directly from the lab
  - **[Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · Structured prompting & testing lecture — Engineering prompts as testable software
- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · prompt engineering chapter — With the defensive side
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Ch. 3 · prompting — In-context learning, chain of thought and prompt optimisation
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Ch. 6 · prompt engineering — Techniques with runnable examples
  - **[Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/)** · Part I · how LLMs see the world — Prompting from the model's side of the window
  - **[Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/)** · System-prompt case studies chapter — Anatomy of production prompts across frontier coding agents
  - **[Context Engineering with DSPy](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/)** · Signatures, modules and MIPROv2/GEPA optimiser chapters — Replace brittle hand-tuned prompts with metric-driven optimisation
  - **[Building LLM Apps with DSPy](https://www.manning.com/books/building-llm-applications-with-dspy)** · Declarative prompt programming chapters — Turning prompt engineering into testable Python
  - **[DSPy Tutorials](https://dspy.ai/tutorials/)** · Signatures, modules and automated prompt optimisation tutorials — Turn prompt trial-and-error into repeatable eval optimisation
- *Open courses & repos*
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · Prompt-engineering courses — The vendor's own advice, in an hour
  - **[Anthropic courses](https://github.com/anthropics/courses)** · Prompt engineering interactive tutorial · real-world prompting — Nine chapters with exercises and answers
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Model prompting guides — What changes between model generations
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · Generative AI lessons 4–5 · prompt engineering — Fundamentals with exercises
  - **[FSDL LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · Learn to Spell: Prompt Engineering — Prompts as programs, before the term was common
- *Essays & practitioner shelves*
  - **[Prompting shelf](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)** · Anthropic prompt-engineering guide — The vendor's own advice
  - **[Prompting shelf](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)** · [The Prompt Report (survey)](https://arxiv.org/abs/2406.06608) — The taxonomy
  - **[Prompting shelf](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)** · [Prompting Guide](https://www.promptingguide.ai/) — Technique catalogue
  - **[Applied LLMs](https://applied-llms.org/)** · Tactical · prompting — Small, structured prompts that do one thing
  - **[Google Prompt Engineering whitepaper](https://www.kaggle.com/whitepaper-prompt-engineering)** · Output configuration · techniques · best practices — A short, free summary

#### Context engineering  ·  Core  ·  rung 2, mid-2025

**Question.** What does the model see on this turn — and what is left out?  
**You have it when** you can budget a window, select, compress and isolate context, and persist memory across sessions.  
**Now (Nov 2026).** The term spread in June 2025 (Tobi Lütke, Karpathy). ACE (ICLR 2026) shows evolving contexts beat static ones; static AGENTS.md files help only marginally (2602.11988).  
**Needs.** Prompt engineering · RAG pipelines  
**Unlocks.** Harness engineering · Spec-driven dev & agent skills · Agent memory · Multi-agent systems  

**Papers.**

- ★ [A Survey of Context Engineering for Large Language Models](https://arxiv.org/abs/2507.13334) — Mei et al. (2025). 1,400 papers organised as retrieve → process → manage context.
- ★ [Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models](https://arxiv.org/abs/2510.04618) — Zhang et al. (2025). Generator–reflector–curator: contexts that improve from execution feedback (ICLR 2026).
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Liu et al. (2023). Long context is not uniform attention; position matters.
- [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — Packer et al. (2023). Context as memory hierarchy: page information in and out of the window.
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) — Gloaguen et al. (2026). Static context files help only marginally — measure before you believe.
- [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) — Xu et al. (2025). Zettelkasten-style memory whose links evolve.
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) — Hong, Troynikov & Huber (2025). Every model tested degrades as the window fills, long before the limit.
- [Recursive Language Models](https://arxiv.org/abs/2512.24601) — Zhang, Kraska & Khattab (2025). Treat the long prompt as a variable in a REPL the model can slice and call itself on.
- [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120) — Laban et al. (2025). Instructions spread over several turns cost about 39% of performance; restart with a consolidated context (ICLR 2026 outstanding paper).

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L6 · context compaction — The lecture
  - **[Stanford CS146S](https://themodernsoftware.dev/)** · Prompting and context weeks — Context for a coding agent, in practice
  - **[DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering)** · Whole course · beating context rot in long-running agents — Hands-on context compaction and window budgeting
  - **[DeepLearning.AI × Anthropic · Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/)** · Progressive disclosure to keep context windows lean — Loading instructions only when triggered
  - **[DeepLearning.AI × LangChain · Long-Term Agentic Memory With LangGraph](https://www.deeplearning.ai/short-courses/long-term-agentic-memory-with-langgraph/)** · Retrieving and updating persistent memory in the context window — Keeping memory relevant without bloat
  - **[DeepLearning.AI × JetBrains · Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)** · Specs as high-signal persistent context — Eliminating compounding decision drift
  - **[Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course)** · Lessons 4–5 — context engineering, and subagents as a way to isolate context
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 2 · Context engineering — The book's strongest chapter
  - **[Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/)** · Part II · prompt content and assembly — Selecting and ranking context under a budget: context engineering before it had the name
  - **[Context Engineering (García)](https://www.manning.com/books/context-engineering)** · Context selection, compression and memory chapters — Systematic context assembly in production
  - **[Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/)** · Context failure modes and architecture chapters — How long contexts break and how to fix them
  - **[Context Engineering with DSPy](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/)** · Context pipelines, memory and RLM chapters — Structured context management in code
  - **[Build an AI Agent (Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch)** · Context engineering for multi-step agents chapter — Managing window budgets across tool turns
  - **[Deep (Learning) Focus](https://cameronrwolfe.substack.com/)** · Long-context & context-engineering paper syntheses — Turning 20 papers into one clear mental model
  - **[DSPy Tutorials](https://dspy.ai/tutorials/)** · Context compression and retrieval-pipeline tutorials — Modular context assembly in Python
  - **[Agent Skills Guide](https://agentskills.io/home)** · Progressive context loading guide — Loading instructions only when needed to avoid context rot
  - **[Chroma Context Rot Guide](https://www.trychroma.com/research/context-rot)** · Distractor interference and compaction takeaways — Design rules for keeping context windows sharp
  - **[Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code)** · s08_context_compact — four-stage compaction: trim tool results, then summarise history
- *Videos & visual guides*
  - **[Software 3.0 talk](https://www.youtube.com/watch?v=LCEmiRjPEtQ)** · The LLM as an operating system; the context window as its memory — The mental model behind context engineering
- *Essays & practitioner shelves*
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · Anthropic · Effective context engineering for AI agents — The frame
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · [Manus · Context engineering lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) — Production lessons (KV-cache hit rate, file system as memory)
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · [Breunig · How contexts fail](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html) — Poisoning, distraction, confusion, clash
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · [LangChain · Context engineering for agents](https://blog.langchain.com/context-engineering-for-agents/) — Write, select, compress, isolate
  - **[Matt Pocock · Agent Skills](https://github.com/mattpocock/skills)** · Persistent glossaries & Architecture Decision Records (ADRs) — Stops agents reinventing terms every session
- *Blogs, podcasts & trackers*
  - **[Latent Space](https://www.latent.space/)** · AI-engineering newsletter & podcast — Where the ladder vocabulary spread
  - **[AI Engineer talks](https://www.youtube.com/@aiDotEngineer)** · Context-engineering talks — How teams assemble the window in production

#### Harness engineering  ·  Core  ·  rung 3, Feb 2026

**Question.** What system surrounds the model — and what does it enforce?  
**You have it when** you can list a harness's parts (instructions, tools, permissions, checks, gates, budgets) and adapt one to a model from failure traces.  
**Now (Nov 2026).** Named in February 2026 by OpenAI's 'Harness engineering' post. Automated harness adaptation lets small models reach ~90% of LLM performance at ~4% of the cost, but scaffolding is model-relative ('Harness Recession').  
**Needs.** Context engineering · Tool use & the agent loop  
**Unlocks.** Loop engineering · Spec-driven dev & agent skills · AI-native dev stacks & Code Mode · Agent frameworks & SDKs  

**Papers.**

- ★ [Better Harnesses, Smaller Models: Building 90% Cheaper Agents via Automated Harness Adaptation](https://arxiv.org/abs/2607.08938) — Yang, Zhao, Wu & Kästner (2026). Adapted harnesses let small models recover ~90% of LLM performance at ~4% of the cost.
- ★ [Harness Engineering for Language Agents: The Harness Layer as Control, Agency, and Runtime](https://www.preprints.org/manuscript/202603.1756) — He et al. (2026). Names the parts of a harness — control, agency, runtime — and audits 63 works.
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Yang et al. (2024). The interface you give the agent matters as much as the model.
- [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052) — Lee et al. (2026). Optimise the harness itself, end to end.
- [Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723) — Pan et al. (2026). Harnesses written in natural language rather than code.
- [The Last Harness You'll Ever Build](https://arxiv.org/abs/2604.21003) — Seong et al. (2026). A harness that evolves itself from failures.
- [Building Effective AI Coding Agents for the Terminal: Scaffolding, Harness, Context Engineering, and Lessons Learned](https://arxiv.org/abs/2603.05344) — Bui (2026). A practitioner paper on what a terminal coding-agent harness contains.
- [Externalization in LLM Agents: A Unified Review of Memory, Skills, Protocols and Harness Engineering](https://arxiv.org/abs/2604.08224) — Zhou et al. (2026). Memory, skills, protocols and harness as one picture.
- [Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) — Sumers et al. (2023). CoALA: memory, action space and decision loop as the parts of any agent; the vocabulary harness papers reuse.
- [Harness Engineering for Agentic AI Coding Tools: An Exploratory Study](https://arxiv.org/abs/2602.14690) — Galster et al. (2026). 2,853 repositories examined: AGENTS.md is becoming the cross-tool standard; skills and subagents are still rare.
- [From Question Answering to Task Completion: A Survey on Agent System and Harness Design](https://arxiv.org/abs/2606.20683) — Guo et al. (2026). Splits the harness into six responsibilities: observation, context, control, action, state, verification.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering)** · Building a minimal Python agent harness — Clean harness structure from scratch
  - **[DeepLearning.AI × Anthropic · Claude Code: A Highly Agentic Coding Assistant](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/)** · CLAUDE.md, hooks, permissions & verification gates — Turning a coding model into a disciplined harness
  - **[Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/)** · Subagents & long-running workflow patterns — Official harness patterns from Anthropic
  - **[OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/)** · Codex harness, AGENTS.md & automated verification — Agent-first software development from OpenAI
- *Books*
  - **[Context Engineering (García)](https://www.manning.com/books/context-engineering)** · Harness engineering chapters — Enforcing contracts and budgets around the model
  - **[AI Agents: Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** · Execution governance, isolation and guardrails chapters — Hard boundaries around autonomous tool use
  - **[HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction)** · Sandboxed code execution and tool-error handling units — Practical harness hygiene for tool-using agents
  - **[Agent Skills Guide](https://agentskills.io/home)** · Skill boundaries, scripts and verification patterns — Packaging domain workflows cleanly inside a harness
  - **[Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code)** · s15_integrated_harness — all the mechanisms around one loop
- *Essays & practitioner shelves*
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [OpenAI · Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/) — The post that named it
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · Böckeler · Harness engineering (martinfowler.com) — The clearest definition
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [Anthropic · Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Across many context windows
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [Anthropic · Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) — Planner / generator / evaluator
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [Osmani · Agent harness engineering](https://addyosmani.com/blog/agent-harness-engineering/) — The anatomy
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · 12-Factor Agents — The production rules
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [Anthropic · Scaling Managed Agents: decoupling the brain from the hands (Apr 2026)](https://www.anthropic.com/engineering/managed-agents) — The session log lives outside the harness
  - **[Superpowers (obra/superpowers)](https://github.com/obra/superpowers)** · Automated subagent review & branch-finishing checks — Mechanical enforcement of engineering standards
- *Blogs, podcasts & trackers*
  - **[AI Engineer talks](https://www.youtube.com/@aiDotEngineer)** · 12-Factor Agents and harness talks — What survives contact with users

#### Loop engineering  ·  Working  ·  rung 4, Jun 2026

**Question.** What runs the agent when nobody is typing?  
**You have it when** you can build a loop with a goal, an external checker, memory between beats and a hard stop — and know when the checker deserves trust.  
**Now (Nov 2026).** Named in June 2026 after Boris Cherny (Claude Code): 'I don't prompt Claude anymore… my job is to write loops.' Karpathy's autoresearch and Huntley's Ralph loop are the reference examples.  
**Needs.** Harness engineering · Agent evaluation & reliability  
**Unlocks.** Graph engineering · Agentic workspaces & parallel worktrees · Automated research & open-ended discovery  

**Papers.**

- ★ [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) — Madaan et al. (2023). Generate → critique → revise: the smallest loop.
- ★ [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) — Novikov et al. (2025). An evolutionary loop of LLM proposals and automatic evaluators that found new algorithms.
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — Shinn et al. (2023). Agents that write down what went wrong and try again.
- [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — Zhang et al. (2025). Agents that rewrite their own code and keep what scores better.
- [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) — Lu et al. (2024). An end-to-end research loop: idea → experiment → paper → review.
- [Voyager: An Open-Ended Embodied Agent with Large Language Models](https://arxiv.org/abs/2305.16291) — Wang et al. (2023). A skill library that grows from its own loop.
- [Loop Engineering: Building Blocks, Adoption, and Impact](https://arxiv.org/abs/2608.21884) — Lulla et al. (2026). The first academic study of loop engineering: its building blocks, and how rare real agent loops still are in public repositories.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329A](https://cs329a.stanford.edu/)** · Self-improving agents — The academic version
  - **[DeepLearning.AI × LangChain · Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents)** · Whole course · autonomous loop architecture & stop conditions — Dedicated short course on Rung 4 of the ladder
- *Books*
  - **[AI Agents: Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** · Stateful execution, fallbacks and test-time compute chapters — Keeping long-running agent loops reliable
  - **[GenAI_Agents (Repo)](https://github.com/NirDiamant/GenAI_Agents)** · Self-improving, reflection and verification loop notebooks — Working examples of checker-gated loops
- *Videos & visual guides*
  - **[nanochat / autoresearch](https://github.com/karpathy/nanochat)** · [autoresearch](https://github.com/karpathy/autoresearch) — Agents running research loops on nanochat
- *Open courses & repos*
  - **[LangChain Academy](https://academy.langchain.com/)** · Deep Agents course — A long-running agent harness
- *Essays & practitioner shelves*
  - **[Loop-engineering shelf](https://addyosmani.com/blog/loop-engineering/)** · Osmani · Loop engineering — The definition
  - **[Loop-engineering shelf](https://addyosmani.com/blog/loop-engineering/)** · [LangChain · The art of loop engineering](https://www.langchain.com/blog/the-art-of-loop-engineering) — Stacked loops in practice
  - **[Loop-engineering shelf](https://addyosmani.com/blog/loop-engineering/)** · [Huntley · Ralph](https://ghuntley.com/ralph/) — The loop as a bash while-loop
  - **[Loop-engineering shelf](https://addyosmani.com/blog/loop-engineering/)** · [DeepLearning.AI · Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents) — Short course
  - **[Matt Pocock · Agent Skills](https://github.com/mattpocock/skills)** · Structured review & retrospective loops — Compounding codebase hygiene across sessions
  - **[Long-running & durable agents](https://addyosmani.com/blog/long-running-agents/)** · Long-running Agents — Ralph loop, planners / workers / judges, scheduling

#### Graph engineering  ·  Deep  ·  rung 5, late Jul 2026

**Question.** When one loop is not enough, how do many agents, tools and humans coordinate?  
**You have it when** you can draw your system as nodes and edges, decide loop vs graph, and avoid the graph-engineering trap.  
**Now (Nov 2026).** Named in late July 2026; the first survey followed in August (2608.21156). Practitioners warn of the 'graph-engineering trap': most tasks need a good loop, not a graph.  
**Needs.** Loop engineering · Multi-agent systems  

**Papers.**

- ★ [Graph Engineering in the Era of LLM Agents: From Individual Intelligence to System Intelligence](https://arxiv.org/abs/2608.21156) — Feng et al. (2026). The first survey to name graph engineering after prompt, context, harness and loop.
- ★ [Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823) — Zhuge et al. (2024). Agent systems as graphs whose nodes and edges are optimised.
- [AFlow: Automating Agentic Workflow Generation](https://arxiv.org/abs/2410.10762) — Zhang et al. (2024). Search over workflow graphs with MCTS.
- [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) — Hu, Lu & Clune (2024). A meta-agent that writes new agent designs in code.
- [Graph of Thoughts: Solving Elaborate Problems with Large Language Models](https://arxiv.org/abs/2308.09687) — Besta et al. (2023). Reasoning steps as an arbitrary graph, not a chain or tree.
- [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155) — Wu et al. (2023). Multi-agent systems as conversations between agents.
- [MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework](https://arxiv.org/abs/2308.00352) — Hong et al. (2023). Role-structured agents following SOPs.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × LangChain · AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/)** · Whole course · stateful agent graphs, cycles & persistence — The canonical short intro to graph engineering
  - **[Udemy · LangChain & LangGraph — Develop LLM Powered Applications](https://www.udemy.com/course/langchain/)** · Stateful workflow graphs & persistence — Checkpointing, cycles and human-in-the-loop
- *Books*
  - **[Building AI Agent Platforms](https://buildingaiagentplatforms.com/)** · Platform orchestration and multi-agent topology chapters — Operating agent graphs at enterprise scale
  - **[Build a Multi-Agent System](https://www.manning.com/books/build-a-multi-agent-system-from-scratch)** · Graph state and orchestration chapters — Implementing graph execution from scratch
- *Open courses & repos*
  - **[Orca · Agent Dev Environment](https://github.com/stablyai/orca)** · Coordinator & worker agent orchestration across isolated branches — Practical multi-agent software engineering
- *Essays & practitioner shelves*
  - **[Graph-engineering shelf](https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph)** · LangChain · 3 years of graph engineering with LangGraph — The practitioner's view
  - **[Graph-engineering shelf](https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph)** · [Graph Engineering in the Era of LLM Agents (survey)](https://arxiv.org/abs/2608.21156) — The academic map
  - **[Graph-engineering shelf](https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph)** · [Rastogi · Harness, graph and loop engineering](https://sarthakai.substack.com/p/harness-graph-and-loop-engineering) — All five rungs on one example
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — The case for
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [Cognition · Don't build multi-agents](https://cognition.ai/blog/dont-build-multi-agents) — The case against

#### Spec-driven dev & agent skills  ·  Core

**Question.** How do you turn agent coding from ad-hoc vibe coding into repeatable, aligned software engineering?  
**You have it when** you can author specs, ADRs and progressive-disclosure SKILL.md playbooks (CLAUDE.md / AGENTS.md) that enforce grilling, TDD and review before code is merged.  
**Now (Nov 2026).** 2025–26 crystallized the Idea → Ship spine for building with AI: grill ambiguous requirements first (/grill-with-docs), freeze ADRs & specs (/to-spec), package repeatable engineering discipline into progressive-disclosure SKILL.md skills (mattpocock/skills, obra/superpowers, Anthropic Agent Skills), and enforce TDD + automated review.  
**Needs.** Context engineering · Harness engineering  
**Unlocks.** Agentic workspaces & parallel worktrees  

**Papers.**

- ★ [Harness Engineering for Language Agents: The Harness Layer as Control, Agency, and Runtime](https://www.preprints.org/manuscript/202603.1756) — He et al. (2026). Names the parts of a harness — control, agency, runtime — and audits 63 works.
- ★ [Better Harnesses, Smaller Models: Building 90% Cheaper Agents via Automated Harness Adaptation](https://arxiv.org/abs/2607.08938) — Yang, Zhao, Wu & Kästner (2026). Adapted harnesses let small models recover ~90% of LLM performance at ~4% of the cost.
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) — Gloaguen et al. (2026). Static context files help only marginally — measure before you believe.
- [Natural-Language Agent Harnesses](https://arxiv.org/abs/2603.25723) — Pan et al. (2026). Harnesses written in natural language rather than code.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Anthropic · Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/)** · Whole course · authoring reusable SKILL.md agent playbooks — Open-standard modular agent capabilities
  - **[DeepLearning.AI × JetBrains · Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)** · Whole course · spec-driven engineering with coding agents — Structured specs before agent implementation
  - **[Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/)** · Agent Skills & CLAUDE.md authoring tracks — Official skill patterns
  - **[AI Hero · AI Engineering with TypeScript, Agent Skills & Eval Loops](https://www.aihero.dev/)** · Matt Pocock Skills · /grill-with-docs → /to-spec → /implement → /retro — Battle-tested spec & skill workflow for coding agents
  - **[CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview)** · Skills extension — parse SKILL.md frontmatter, slash-invocation, subagent skills
- *Books*
  - **[Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code)** · s07_skill_loading — progressive disclosure: list skills, load full bodies when needed
- *Essays & practitioner shelves*
  - **[Matt Pocock · Agent Skills](https://github.com/mattpocock/skills)** · mattpocock/skills · Idea → Ship spine — Grilling, ADRs, glossaries, /to-spec, /implement & /retro
  - **[Superpowers (obra/superpowers)](https://github.com/obra/superpowers)** · obra/superpowers · Socratic specs & Red-Green-Refactor TDD — Modular agent skills preventing toy-grade vibe code
  - **[Protocol stack shelf](https://agentskills.io/)** · Agent Skills open standard (SKILL.md) — Progressive-disclosure skill folders for coding agents

#### AI-native dev stacks & Code Mode  ·  Core

**Question.** What application stack lets LLMs write and execute typed code against your app rather than juggling brittle JSON tool calls?  
**You have it when** you can wire a type-safe AI SDK (TanStack AI / Vercel AI SDK), Zod/Valibot tool contracts, and sandboxed Code Mode isolates so agents compose typed code with fast feedback loops.  
**Now (Nov 2026).** TanStack AI (@tanstack/ai) and Cloudflare's Code Mode shift complex tool use from noisy multi-turn JSON schemas to sandboxed TypeScript execution against typed SDKs, alongside @tanstack/ai-claude-code embedded repo sandboxes and Vercel AI SDK 7.  
**Needs.** Harness engineering · Structured output & function calling  

**Papers.**

- ★ [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) — Wang et al. (2024). CodeAct: let the agent act by writing code instead of emitting JSON tool calls.
- ★ [Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702) — Willard & Louf (2023). Regex and JSON-schema constraints compiled to a token mask: structure guaranteed at decode time.
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Yang et al. (2024). The interface you give the agent matters as much as the model.
- [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](https://arxiv.org/abs/2407.18901) — Harsh Trivedi et al. (2024). 457 APIs across 9 apps executed via code inside a controlled sandbox; exposes real-world multi-step fragility.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × E2B · Building Coding Agents with Tool Execution](https://www.deeplearning.ai/short-courses/building-coding-agents-with-tool-execution/)** · Code-execution agents & sandboxed tool runtimes — Practical Code Mode patterns
  - **[DeepLearning.AI × Replit · Vibe Coding 101 with Replit](https://www.deeplearning.ai/short-courses/vibe-coding-101-with-replit/)** · Fast-feedback AI-assisted web development loops — Practical boundaries of vibe coding
  - **[Kaggle Learn · AI Agents: Vibe Coding Guide](https://www.kaggle.com/learn)** · Practical prompt-to-code workflow habits — Balancing speed with verification
  - **[AI Hero · AI Engineering with TypeScript, Agent Skills & Eval Loops](https://www.aihero.dev/)** · Type-safe TypeScript AI engineering & Evalite — Fast feedback loops for AI-powered web apps
- *Open courses & repos*
  - **[TanStack AI (@tanstack/ai)](https://github.com/TanStack/ai)** · TanStack AI (@tanstack/ai) & Code Mode — Type-safe multi-provider SDK, Code Mode isolates & Claude Code sandboxes
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · Vercel AI SDK — TypeScript streaming, structured output & tool loops
- *Essays & practitioner shelves*
  - **[Agent sandboxes shelf](https://e2b.dev/docs)** · E2B & Modal microVM sandboxes — Sub-second isolated execution for LLM-written code

#### Agentic workspaces & parallel worktrees  ·  Working

**Question.** How do you orchestrate multiple coding agents in parallel on one repository without branch collisions or terminal chaos?  
**You have it when** you can run isolated git worktrees per issue, coordinate parallel Claude Code / Codex / Gemini workers, review diffs with inline feedback back to agents, and verify live UIs in an embedded browser.  
**Now (Nov 2026).** Agent Development Environments (ADEs) like Orca automate git worktrees, shared dependency caches (orca.yaml), coordinator-worker multi-agent orchestration across Claude Code/Codex/Gemini, GitHub/Linear issue-to-worktree flows, inline diff review comments, and embedded Chromium Design Mode.  
**Needs.** Loop engineering · Spec-driven dev & agent skills  

**Papers.**

- ★ [Harness Engineering for Language Agents: The Harness Layer as Control, Agency, and Runtime](https://www.preprints.org/manuscript/202603.1756) — He et al. (2026). Names the parts of a harness — control, agency, runtime — and audits 63 works.
- ★ [Measuring Agents in Production](https://arxiv.org/abs/2512.04123) — Pan et al. (2025). 20 production case studies and 86 survey replies: deployed agents are short, simple, mostly custom loops; reliability is the hurdle.
- [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Yang et al. (2024). The interface you give the agent matters as much as the model.
- [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](https://arxiv.org/abs/2407.16741) — Wang et al. (2024). The open coding-agent platform and its harness.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Anthropic · Claude Code: A Highly Agentic Coding Assistant](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/)** · Running parallel Claude Code sessions across git worktrees — Practical multi-session development
- *Open courses & repos*
  - **[Orca · Agent Dev Environment](https://github.com/stablyai/orca)** · Orca ADE · Git worktrees & multi-agent orchestration — Open-source desktop ADE for parallel coding agents, visual diff review & Design Mode
- *Essays & practitioner shelves*
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · OpenAI & Anthropic parallel agent workflow patterns — Subagents, worktree isolation & long-running verification

### The model call

*Pick a model, call it reliably, adapt it.*

#### Structured output & function calling  ·  Core

**Question.** How do you turn a model call into a reliable function call?  
**You have it when** you can get schema-valid JSON every time and retry idempotently.  
**Needs.** Prompt engineering · Decoding, sampling & speculation  
**Unlocks.** AI-native dev stacks & Code Mode · Routing, caching & the gateway · Local & on-device LLM apps · Text-to-SQL & structured data · Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop · Vision-language apps: images, documents, video & screens · AI product & UX: streaming, generative UI, trust · Back-office, finance, sales & workflow automation  

**Papers.**

- ★ [Efficient Guided Generation for Large Language Models](https://arxiv.org/abs/2307.09702) — Willard & Louf (2023). Regex and JSON-schema constraints compiled to a token mask: structure guaranteed at decode time.
- ★ [XGrammar-2: Dynamic and Efficient Structured Generation Engine for Agentic LLMs](https://arxiv.org/abs/2601.04426) — Li et al. (2026). Extends zero-overhead grammar-constrained decoding to dynamic tool schemas, JIT grammar switching and agentic multi-turn serving.
- [Gorilla: Large Language Model Connected with Massive APIs](https://arxiv.org/abs/2305.15334) — Patil, Zhang, Wang & Gonzalez (2023). API selection and argument generation; tool use at scale.
- [JSONSchemaBench: A Rigorous Benchmark of Structured Outputs for Language Models](https://arxiv.org/abs/2501.10868) — Geng et al. (2025). JSONSchemaBench: how well constrained-decoding engines really cover JSON Schema.
- [XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models](https://arxiv.org/abs/2411.15100) — Dong et al. (2024). Splits context-independent and context-dependent token masks to cut CFG/JSON constrained-decoding overhead to near zero (MLSys 2025).

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Anthropic · MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/)** · Standardized tool schemas & resource contracts — Replacing bespoke per-app integrations
  - **[Hugging Face × Anthropic · Model Context Protocol (MCP) Course](https://huggingface.co/learn/mcp-course/)** · Tool schemas, transports & client integrations — Production tool-interface design
  - **[OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/)** · Responses API, structured outputs & tool calling — Official API engineering patterns
  - **[AI Hero · AI Engineering with TypeScript, Agent Skills & Eval Loops](https://www.aihero.dev/)** · Structured outputs & tool calling in TypeScript — Clean typed LLM interfaces
  - **[Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/)** · Weeks 1–2 · frontier & local model APIs — Hands-on multi-provider app engineering
- *Books*
  - **[Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch)** · Structured citations and grounded output chapters — Schema-validated grounded answers
  - **[GenAI_Agents (Repo)](https://github.com/NirDiamant/GenAI_Agents)** · Structured output and tool-schema notebooks — Reliable function calling across providers
  - **[HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction)** · Typed tool schemas and structured protocol contracts — Designing clean tool interfaces over MCP
  - **[How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent)** · read.go — declaring a JSON-schema tool and parsing tool_use blocks by hand
- *Open courses & repos*
  - **[Anthropic courses](https://github.com/anthropics/courses)** · API fundamentals · tool use — Messages, parameters, streaming and tool calls
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Structured outputs and function-calling recipes — Schemas and tool calls that validate
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · Structured output · tool calls — Provider-neutral typed output
  - **[MCP build tutorials](https://modelcontextprotocol.io/docs/develop/build-server)** · tool schemas — tool input schemas derived from type hints and docstrings
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · structured outputs, tool use](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — The reliability levers
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · defensive UX — The system view
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · 12-Factor Agents · own your prompts — Production rules
  - **[Google Prompt Engineering whitepaper](https://www.kaggle.com/whitepaper-prompt-engineering)** · Sampling settings — Temperature and top-p vs structured output

#### Routing, caching & the gateway  ·  Core

**Question.** Which model gets this request, and how do you pay less for the same answer?  
**You have it when** you can route by difficulty, cache prompts, batch offline work and swap a model with one config line.  
**Now (Nov 2026).** Pin explicit model versions: the deprecation calendar is an operational discipline (e.g., gpt-4o family shuts down 2027-01-14). Prompt-cache hits cost 0.1× or less (Landscape, Nov 2026).  
**Needs.** Structured output & function calling  
**Unlocks.** Image & video generation in products  

**Papers.**

- ★ [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176) — Chen, Zaharia & Zou (2023). Cascades, caching and prompt adaptation: the cost levers a gateway pulls.
- [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665) — Ong et al. (2024). A learned router sends easy queries to the cheap model.

**Where it is taught.**

- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · architecture chapter — Router, gateway, cache
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Prompt Caching · Inference Optimization — Cost patterns
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · prompt caching, batch, token counting](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — The levers
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · caching — The pattern
  - **[Applied LLMs](https://applied-llms.org/)** · [Operational · version and pin models; shadow-test new releases](https://applied-llms.org/) — The release practice
  - **[Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html)** · Step 3 · router and gateway · Step 4 · caches — The reference architecture
- *Blogs, podcasts & trackers*
  - **[Chip Huyen's blog](https://huyenchip.com/blog/)** · [Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html) — Routers, gateways, caches and guardrails in one diagram

#### Choosing models: APIs, open weights & self-hosting  ·  Core

**Question.** Which model should this feature run on — and how do you know?  
**You have it when** you can shortlist from a leaderboard, run your own 30-item eval across four models, price it as $ per successful task, and check the licence before you commit.  
**Now (Nov 2026).** Artificial Analysis index (Nov 2026): Claude Fable 5.2 65, GPT-6.2 Astra 62, Gemini 4 Neon 61; the best open-weight model, Kimi K3.1 Pro, scores 46. Cost per task spans $26.54 to $1.01 among top models. OpenRouter, Oct 2026: open weights carry over 70% of tokens but about a quarter of paid spend ($0.084 vs $0.52 per 1M tokens). Open models are a cost lever, not a free switch. Read the licence on the model card.  
**Needs.** Prompt engineering · Error analysis & LLM judges  

**Papers.**

- ★ [The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783) — Grattafiori et al. (2024). The most detailed open account of pretraining and post-training a frontier-class dense model.
- ★ [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388) — Yang et al. (2025). An open family from 0.6B to 235B with a thinking switch; the report documents the staged training.
- ★ [gpt-oss-120b & gpt-oss-20b Model Card](https://arxiv.org/abs/2508.10925) — OpenAI (2025). Open-weight reasoning models from a closed lab, with their safety evaluations.
- [Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770) — Gemma Team (2026). An open multimodal family in dense and MoE variants with a thinking mode.
- [Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653) — Kimi Team (2026). An open-weights frontier model with native vision and a 1M context; the most-read model report of 2026.
- [FrugalGPT: How to Use Large Language Models While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176) — Chen, Zaharia & Zou (2023). Cascades, caching and prompt adaptation: the cost levers a gateway pulls.
- [RouteLLM: Learning to Route LLMs with Preference Data](https://arxiv.org/abs/2406.18665) — Ong et al. (2024). A learned router sends easy queries to the cheap model.

**Where it is taught.**

- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Model selection and evaluation chapters — Build vs buy and evaluating candidates
- *Open courses & repos*
  - **[roadmap.sh · AI Engineer](https://roadmap.sh/ai-engineer)** · Pre-trained models and APIs — The role, as the community draws it
- *Essays & practitioner shelves*
  - **[Applied LLMs](https://applied-llms.org/)** · [Operational · Working with models](https://applied-llms.org/) — Smallest model that works; version and pin it; migrating prompts is painful
  - **[Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html)** · Step 3 · router and gateway — Where model choice lives in a real platform
  - **[The Rise of the AI Engineer](https://www.latent.space/p/ai-engineer)** · Whole essay — Why choosing and adapting models is engineering work
- *Blogs, podcasts & trackers*
  - **[Leaderboards](https://artificialanalysis.ai/)** · [Artificial Analysis · model leaderboard, open-weights filter](https://artificialanalysis.ai/leaderboards/models) — Shortlist by intelligence, cost per task and licence; never decide from it
  - **[OpenRouter data · State of Open Source AI](https://openrouter.ai/data/october-2026)** · [OpenRouter · monthly data recap (Oct 2026)](https://openrouter.ai/data/october-2026) — What practitioners actually route to, by task, and the price gap

#### Prompt, RAG or fine-tune? Adapting a model to your product  ·  Core

**Question.** Is a prompt change, retrieval, a fine-tune or a distilled small model the cheapest fix for this failure?  
**You have it when** you can name which failure each lever fixes, run a LoRA job on a hosted service or your own GPU, and show with a frozen eval whether it beat a better prompt.  
**Now (Nov 2026).** OpenAI is winding down its fine-tuning platform (no new users). Open-weight hosts carry on: Together and Fireworks (SFT, DPO, RL), Thinking Machines' Tinker (LoRA on 28+ open models), and Unsloth on one GPU. The rule every source agrees on: evals, then prompt, then retrieval for knowledge, then fine-tune for behaviour (format, tone, a small model for one job), then distil.  
**Needs.** Error analysis & LLM judges · Parameter-efficient fine-tuning · RAG pipelines  
**Unlocks.** Data flywheels, HITL & continuous improvement  

**Papers.**

- ★ [Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs](https://arxiv.org/abs/2312.05934) — Ovadia et al. (2023). Retrieval beat fine-tuning for adding new facts: tune for behaviour, retrieve for knowledge.
- ★ [LoRA Learns Less and Forgets Less](https://arxiv.org/abs/2405.09673) — Biderman et al. (2024). LoRA trails full fine-tuning on hard domains but forgets less: the honest trade-off.
- ★ [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) — Hu et al. (2021). Parameter-efficient fine-tuning; adapters without full weights.
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — Dettmers, Pagnoni, Holtzman & Zettlemoyer (2023). 4-bit base + LoRA; fine-tuning on one consumer GPU.
- [On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes](https://arxiv.org/abs/2306.13649) — Agarwal et al. (2023). Distil on the student's own samples; the basis of on-policy distillation.
- [Tulu 3: Pushing Frontiers in Open Language Model Post-Training](https://arxiv.org/abs/2411.15124) — Lambert et al. (2024). A fully open post-training recipe: SFT → DPO → RL with verifiable rewards.
- [Better Harnesses, Smaller Models: Building 90% Cheaper Agents via Automated Harness Adaptation](https://arxiv.org/abs/2607.08938) — Yang, Zhao, Wu & Kästner (2026). Adapted harnesses let small models recover ~90% of LLM performance at ~4% of the cost.
- [MinT: Managed Infrastructure for Training and Serving Millions of LLMs](https://arxiv.org/abs/2605.13779) — Cao et al. (2026). Adapters as the unit handed from training to serving: what PEFT looks like at fleet scale.

**Where it is taught.**

- *Books*
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Adapter Tuning · Small Language Model patterns — Pattern-level view of tuning and shrinking
- *Open courses & repos*
  - **[Mastering LLMs (Parlance Labs)](https://parlance-labs.com/education/)** · Fine-Tuning · Should you fine-tune? — Practitioners arguing both sides
  - **[HF Open-Source AI Cookbook](https://huggingface.co/learn/cookbook/index)** · TRL / GRPO notebooks — Runnable open-model recipes
  - **[Unsloth docs](https://unsloth.ai/docs)** · RL guide · Data Recipes — From SFT to GRPO and dataset building
  - **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** · LLM fine-tuning — Starter demos
- *Essays & practitioner shelves*
  - **[Fine-tuning APIs shelf](https://developers.openai.com/api/docs/guides/model-optimization)** · OpenAI · Model optimization · Together and Fireworks fine-tuning docs — The evals → prompt → tune order, and where to rent a LoRA run
  - **[Tinker & LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)** · LoRA Without Regret — When LoRA matches full fine-tuning, and the settings that hold up
  - **[Applied LLMs](https://applied-llms.org/)** · [Tactical · Prefer RAG over finetuning for new knowledge](https://applied-llms.org/) — The conservative rule most teams follow
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · fine-tuning — The pattern and its trade-offs
  - **[AI Engineer Reading List](https://www.latent.space/p/2025-papers)** · Finetuning section — What to read before a fine-tune

#### Local & on-device LLM apps  ·  Working

**Question.** When should the model run on the user's own machine, phone or browser — and what do you give up?  
**You have it when** you can serve a GGUF model with llama.cpp or Ollama behind an OpenAI-compatible endpoint, pick a quant that fits your memory, and say when WebGPU or an on-device model is enough.  
**Now (Nov 2026).** Ollama (v0.40, Nov 2026) is the default dev runtime; llama.cpp is the engine under Ollama and LM Studio and ships llama-server (OpenAI-compatible). In the browser: Transformers.js v4 (WebGPU, Feb 2026) and WebLLM; Chrome's Prompt API is stable from Chrome 148. On iOS 27, Apple's Foundation Models framework takes any conforming model and Core AI runs your own. Community rule: start at Q4_K_M; a bigger model at Q4 usually beats a smaller one at Q8 in the same memory.  
**Needs.** Quantization · Memory maths & the KV cache · Structured output & function calling  

**Papers.**

- ★ [WebLLM: A High-Performance In-Browser LLM Inference Engine](https://arxiv.org/abs/2412.15803) — Ruan et al. (2024). How an LLM runs in a tab on WebGPU, with an OpenAI-style API.
- ★ ["Give Me BF16 or Give Me Death"? Accuracy-Performance Trade-Offs in LLM Quantization](https://arxiv.org/abs/2411.02355) — Kurtic et al. (2024). Large-scale measurement of FP8, INT8 and INT4: the evidence behind 'Q4 is usually fine, test yours'.
- [AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration](https://arxiv.org/abs/2306.00978) — Lin et al. (2023). Protect the salient weights; better 4-bit quality.
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314) — Dettmers, Pagnoni, Holtzman & Zettlemoyer (2023). 4-bit base + LoRA; fine-tuning on one consumer GPU.
- [Gemma 4 Technical Report](https://arxiv.org/abs/2607.02770) — Gemma Team (2026). An open multimodal family in dense and MoE variants with a thinking mode.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Meta · Introducing Multimodal Llama 3.2](https://www.deeplearning.ai/short-courses/introducing-multimodal-llama-3-2/)** · Compact 1B/3B edge Llama deployment — On-device model sizing
- *Books*
  - **[Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference)** · GGUF, llama.cpp and edge-deployment chapters — Shipping quantized models on local hardware
  - **[MLX-LM (Repo)](https://github.com/ml-explore/mlx-lm)** · Local serving, KV caching and speculative decoding on unified memory — Production-grade local inference in readable Python
  - **[Unsloth RL / GRPO Playbook](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide)** · Exporting RL-tuned models directly to GGUF / Ollama / vLLM — Closing the loop from laptop fine-tuning to local serving
- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Quantization — Why Q4_K_M and friends exist
- *Open courses & repos*
  - **[Unsloth docs](https://unsloth.ai/docs)** · Inference & deployment · GGUF export — Train, then export to what local runtimes load
  - **[Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech)** · The whole stack on one machine — A local voice assistant end to end
- *Essays & practitioner shelves*
  - **[Local LLM shelf](https://github.com/ggml-org/llama.cpp)** · [llama.cpp · llama-server and GGUF](https://github.com/ggml-org/llama.cpp) — The engine; read it before the wrappers
  - **[Browser AI shelf](https://huggingface.co/blog/transformersjs-v4)** · Transformers.js v4 · WebLLM · Chrome built-in AI — Models in a tab, and the fallback story
  - **[Apple on-device AI](https://developer.apple.com/wwdc26/guides/ios/)** · WWDC26 · Foundation Models and Core AI — The on-device path on iOS 27
  - **[vLLM / SGLang docs](https://docs.vllm.ai)** · vLLM docs — When one box has many users, leave Ollama for vLLM

### RAG & knowledge

*Answers grounded in your data.*

#### Ingestion, chunking & vector databases  ·  Core

**Question.** How do documents become an index you can search fast, filter, and keep fresh?  
**You have it when** you can parse and chunk a corpus, pick an embedding model on your own data, size an index (HNSW, quantisation, filters), and re-index without downtime.  
**Now (Nov 2026).** MTEB is now MMTEB (500+ tasks, 250+ languages); the leaders are LLM-backbone embedders: Microsoft harrier-oss-v1 (Mar 2026), Qwen3-Embedding, Gemini Embedding. pgvector 0.8 (HNSW, halfvec, filtered iterative scans) is the default if you already run Postgres. For Arabic retrieval, multilingual embedders (bge-m3, multilingual-e5) beat Arabic-specific ones (2025 study); test same-language and cross-language queries separately.  
**Needs.** Embeddings & vector spaces  
**Unlocks.** RAG pipelines  

**Papers.**

- ★ [MMTEB: Massive Multilingual Text Embedding Benchmark](https://arxiv.org/abs/2502.13595) — Enevoldsen et al. (2025). The multilingual successor to MTEB; where Arabic and 250+ other languages are scored.
- ★ [Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs](https://arxiv.org/abs/1603.09320) — Malkov & Yashunin (2016). The graph index inside most vector databases, pgvector included.
- ★ [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models](https://arxiv.org/abs/2409.04701) — Günther et al. (2024). Embed the whole document first, then pool per chunk, so each chunk vector keeps its context.
- [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) — Anthropic (2024). Prepend a generated context line to every chunk before indexing; a large, cheap recall gain.
- [Matryoshka Representation Learning](https://arxiv.org/abs/2205.13147) — Kusupati et al. (2022). Embeddings you can truncate; why modern embedding APIs let you pick a dimension.
- [Dense X Retrieval: What Retrieval Granularity Should We Use?](https://arxiv.org/abs/2312.06648) — Chen et al. (2023). Index propositions instead of passages; granularity is a design choice.
- [Is Semantic Chunking Worth the Computational Cost?](https://arxiv.org/abs/2410.13070) — Qu et al. (2024). A measured answer: semantic chunking does not consistently beat fixed-size chunks.
- [On the Theoretical Limitations of Embedding-Based Retrieval](https://arxiv.org/abs/2508.21038) — Weller et al. (2025). A fixed-size single vector cannot represent every top-k set: why hybrid and multi-vector keep winning.
- [Qwen3 Embedding: Advancing Text Embedding and Reranking Through Foundation Models](https://arxiv.org/abs/2506.05176) — Zhang et al. (2025). Open 0.6B–8B embedders and rerankers on an LLM backbone; the default open shortlist.
- [Gemini Embedding: Generalizable Embeddings from Gemini](https://arxiv.org/abs/2503.07891) — Lee et al. (2025). The hosted embedder that topped MMTEB at release, with Matryoshka outputs.
- [EmbeddingGemma: Powerful and Lightweight Text Representations](https://arxiv.org/abs/2509.20354) — Vera et al. (2025). A small on-device multilingual embedder.
- [jina-embeddings-v3: Multilingual Embeddings With Task LoRA](https://arxiv.org/abs/2409.10173) — Sturua et al. (2024). One model with task LoRA adapters, long input and Matryoshka dimensions.
- [The Faiss library](https://arxiv.org/abs/2401.08281) — Douze et al. (2024). The reference toolkit for vector indexes: flat, IVF, HNSW, product quantisation.
- [RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search](https://arxiv.org/abs/2405.12497) — Gao & Long (2024). 1-bit-per-dimension quantisation with an error bound; behind several vector DBs' compression.
- [Accelerating Large-Scale Inference with Anisotropic Vector Quantization](https://arxiv.org/abs/1908.10396) — Guo et al. (2019). ScaNN: quantise for inner-product ranking, not reconstruction error.
- [Swan and ArabicMTEB: Dialect-Aware, Arabic-Centric, Cross-Lingual, and Cross-Cultural Embedding Models and Benchmarks](https://arxiv.org/abs/2411.01192) — Bhatia et al. (2024). The Arabic embedding benchmark: dialects, cross-lingual retrieval, cultural tasks.
- [Optimizing RAG Pipelines for Arabic: A Systematic Analysis of Core Components](https://arxiv.org/abs/2506.06339) — Alsubhi et al. (2025). Arabic RAG ablations: multilingual embedders beat Arabic-specific ones for retrieval.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation)** · Module 3 · chunking & metadata indexing — Practical ingestion trade-offs
  - **[DeepLearning.AI × Oracle · Agent Memory: Building Memory-Aware Agents](https://www.deeplearning.ai/short-courses/agent-memory-building-memory-aware-agents/)** · Indexing and retrieving structured agent memories — Hybrid memory lookup patterns
  - **[Google × Kaggle · 5-Day Gen AI Intensive Course](https://www.kaggle.com/learn-guide/5-day-genai)** · Day 2 · embeddings & vector databases codelab — Practical retrieval fundamentals
  - **[skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/)** · Days 2–5 — build the ANN indexes that vector DBs are made of, and measure recall against exact search
- *Books*
  - **[IR book](https://nlp.stanford.edu/IR-book/)** · Ch. 1–5 · indexing and compression — The inverted index under every hybrid system
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 4 · the RAG feature pipeline — Ingestion as a pipeline, not a script
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Information retrieval and RAG chapter — The textbook view
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Indexing, query parsing and semantic search — What the index must hold
  - **[Simple Guide to RAG](https://www.manning.com/books/a-simple-guide-to-retrieval-augmented-generation)** · Ch. 3 · chunking strategies — Fixed, semantic and agentic chunking
- *Open courses & repos*
  - **[RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch)** · Parts 12–14 · advanced indexing — Multi-representation and hierarchical indexes
  - **[Qdrant Essentials](https://qdrant.tech/course/essentials/)** · Days 1–4 · chunking, HNSW and filters, hybrid, quantisation — The index knobs, with recall and latency measured
  - **[DeepLearning.AI · RAG course](https://www.deeplearning.ai/courses/retrieval-augmented-generation/)** · Modules 2–3 · chunking and vector databases — A vector DB with a real dataset
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Contextual Retrieval · chunk context + BM25 + rerank](https://www.anthropic.com/news/contextual-retrieval) — The chunk-header idea, with an ablation
  - **[Hugging Face guides](https://huggingface.co/blog)** · [Embedding quantization](https://huggingface.co/blog/embedding-quantization) — Binary and scalar quantisation, with numbers
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · [Stop Trusting MTEB Rankings (Kelly Hong, Chroma)](https://jxnl.co/writing/2025/09/11/stop-trusting-mteb-rankings-kelly-hong-chroma/) — Evaluate embeddings on your own queries
  - **[Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html)** · Part 5 · multiple representations — Several indexes per document, routed by query
  - **[Chroma research reports](https://research.trychroma.com/)** · [Evaluating Chunking Strategies](https://research.trychroma.com/evaluating-chunking) — Chunking compared with a retrieval-aware metric
  - **[Pinecone Learning Center](https://www.pinecone.io/learn/)** · [Chunking Strategies · What is a Vector Database](https://www.pinecone.io/learn/chunking-strategies/) — Plain explainers
  - **[Vector database docs](https://github.com/pgvector/pgvector)** · [Index types, filters, quantisation, limits](https://qdrant.tech/documentation/) — The knobs you actually set
- *Blogs, podcasts & trackers*
  - **[MTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard)** · MTEB Multilingual and your language tab — Shortlist an embedder

#### Search & retrieval  ·  Core

**Question.** Given a query, how do you find the right passages among a million?  
**You have it when** you can build BM25 and dense retrieval, combine them, rerank, and measure recall@k.  
**Now (Nov 2026).** Rerankers are a named step: retrieve ~100–150 and rerank to ~20 (Anthropic) or ~300 → ~30 (Chroma). Cohere Rerank 4 Pro, Voyage 2.5, Zerank 2 and open Qwen3-Reranker lead LLM-judged boards; bge-reranker-v2-m3 is the cheap baseline. Late interaction (ColBERT, ColQwen) leads visual-document retrieval.  
**Needs.** Embeddings & vector spaces  
**Unlocks.** RAG pipelines · Search, recommendations & conversational commerce  

**Papers.**

- ★ [The Probabilistic Relevance Framework: BM25 and Beyond](https://doi.org/10.1561/1500000019) — Robertson & Zaragoza (2009). The lexical baseline that still wins on names, codes and exact terms.
- ★ [Dense Passage Retrieval for Open-Domain Question Answering](https://arxiv.org/abs/2004.04906) — Karpukhin et al. (2020). Dense retrieval; the embedding index behind RAG.
- [ColBERT: Efficient and Effective Passage Search via Contextualized Late Interaction over BERT](https://arxiv.org/abs/2004.12832) — Khattab & Zaharia (2020). Late interaction; the quality/cost midpoint between BM25 and dense.
- [Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs](https://arxiv.org/abs/1603.09320) — Malkov & Yashunin (2016). The graph index inside most vector databases, pgvector included.
- [BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models](https://arxiv.org/abs/2104.08663) — Thakur et al. (2021). BM25 is a hard baseline out of domain; how to evaluate a retriever.
- [Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks](https://arxiv.org/abs/1908.10084) — Reimers & Gurevych (2019). Sentence embeddings you can compare with a cosine; the base of semantic search.
- [Is ChatGPT Good at Search? Investigating Large Language Models as Re-Ranking Agents](https://arxiv.org/abs/2304.09542) — Sun et al. (2023). RankGPT: listwise LLM reranking; the origin of LLM-as-reranker.
- [ReasonIR: Training Retrievers for Reasoning Tasks](https://arxiv.org/abs/2504.20595) — Shao et al. (2025). A retriever trained on reasoning-heavy queries; the first strong answer to BRIGHT.
- [ColBERTv2: Effective and Efficient Retrieval via Lightweight Late Interaction](https://arxiv.org/abs/2112.01488) — Santhanam et al. (2021). Late interaction made practical; the retrieval idea ColPali later applied to page images.
- [SPLADE: Sparse Lexical and Expansion Model for First Stage Ranking](https://arxiv.org/abs/2107.05720) — Formal, Piwowarski & Clinchant (2021). Learned sparse retrieval: BM25's index with a neural model's vocabulary.
- [BRIGHT: A Realistic and Challenging Benchmark for Reasoning-Intensive Retrieval](https://arxiv.org/abs/2407.12883) — Su et al. (2024). Queries where keyword and embedding match both fail; the benchmark behind reasoning retrievers.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329Z](https://cs329z.stanford.edu/)** · Retrieval lectures — For agents
  - **[Stanford CS276](https://web.stanford.edu/class/cs276/)** · Scoring, learning-to-rank and evaluation lectures — The slides that go with the IR book
  - **[Berkeley CS288](https://cal-cs288.github.io/sp26/)** · Retrieval and retrieval-augmented LM lectures — From a researcher of retrieval-based LMs
  - **[DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation)** · Modules 2–3 · BM25, semantic & hybrid search — Information retrieval foundations for LLM apps
  - **[skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/)** · Day 6 benchmark — the recall-vs-latency trade-off measured, not assumed
- *Books*
  - **[IR book](https://nlp.stanford.edu/IR-book/)** · Ch. 6, 8, 11 · scoring, evaluation, probabilistic IR — The theory
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Semantic search & RAG chapter — Practical
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Hybrid search and learning to rank — The search engineer's view
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Information retrieval and RAG chapter — Classical IR meeting dense retrieval
  - **[Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch)** · Dense/sparse search and scaling beyond FAISS chapters — Production search indexes built step by step
  - **[Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine)** · TF-IDF + multi-field boosting — lexical relevance with a small hand-written ranker
  - **[Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/)** · Inverted index + TF-IDF ranking — the data structure under Elasticsearch, Lucene and BM25
- *Open courses & repos*
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Gen AI day 2 · embeddings and vector stores — Embeddings and ANN search as a white paper with labs
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Vector-search module — Hybrid search with evaluation
  - **[Qdrant Essentials](https://qdrant.tech/course/essentials/)** · Day 3 · hybrid search · Day 5 · multivectors — Sparse + dense with reranking
  - **[DeepLearning.AI · RAG course](https://www.deeplearning.ai/courses/retrieval-augmented-generation/)** · Module 2 · keyword, semantic and hybrid search — Search basics in the right order
  - **[build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** · Build your own Search Engine — TF-IDF and vector-space engines
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) — Hybrid + rerank, ablated
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · [Low-Hanging Fruit for RAG Search](https://jxnl.co/writing/2024/05/11/low-hanging-fruit-for-rag-search/) — Date filters, hybrid search, quick wins
  - **[Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html)** · [Part 1 · I just retrieve documents · Part 4 · late interaction](https://hamel.dev/notes/llm/rag/p1-intro.html) — Why single vectors lose information

#### RAG pipelines  ·  Core

**Question.** How do you ground an answer in your documents — and prove it?  
**You have it when** you can chunk, retrieve, rerank, cite, and run an ablation that shows which step mattered.  
**Now (Nov 2026).** Contextual Retrieval is still the cheapest big win: −49% failed retrievals with BM25 + contextual embeddings, −67% with reranking (Anthropic). If the whole corpus fits and is stable (under ~200K tokens), try putting it in the prompt with caching first.  
**Needs.** Search & retrieval · Prompt engineering · Ingestion, chunking & vector databases  
**Unlocks.** Context engineering · Prompt, RAG or fine-tune? Adapting a model to your product · Query understanding & agentic RAG · Evaluating RAG · GraphRAG & structured knowledge · Text-to-SQL & structured data · Document AI & multimodal RAG · Deep research & self-improving agents · Customer support & service agents · Enterprise search, copilots & knowledge workspaces · Healthcare, clinical & medical AI · Legal, contract & compliance AI · Education, tutoring & adaptive learning · Biology, chemistry & materials AI  

**Papers.**

- ★ [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401) — Lewis et al. (2020). The RAG frame: retriever + generator, trained together.
- ★ [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) — Liu et al. (2023). Long context is not uniform attention; position matters.
- ★ [Retrieval-Augmented Generation for Large Language Models: A Survey](https://arxiv.org/abs/2312.10997) — Gao et al. (2023). The map of naive, advanced and modular RAG; the survey everyone cites.
- [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) — Asai et al. (2023). The model decides when to retrieve and critiques what it retrieved.
- [Searching for Best Practices in Retrieval-Augmented Generation](https://arxiv.org/abs/2407.01219) — Wang et al. (2024). Module-by-module ablation of a RAG pipeline, with a recommended default stack.
- [Seven Failure Points When Engineering a Retrieval Augmented Generation System](https://arxiv.org/abs/2401.05856) — Barnett et al. (2024). A failure list to debug against: missing content, missed top-k, not in context, wrong format…
- [Corrective Retrieval Augmented Generation](https://arxiv.org/abs/2401.15884) — Yan et al. (2024). CRAG: grade retrieved documents and fall back to web search when they are poor.
- [Improving language models by retrieving from trillions of tokens](https://arxiv.org/abs/2112.04426) — Borgeaud et al. (2021). RETRO: retrieval built into the model; the road not taken.
- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496) — Gao et al. (2022). HyDE: embed a hypothetical answer instead of the question.
- [RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217) — Es et al. (2023). Faithfulness, answer relevance and context relevance as separate metrics.
- [RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval](https://arxiv.org/abs/2401.18059) — Sarthi et al. (2024). Retrieve from a tree of summaries, not only from leaf chunks.
- [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) — Anthropic (2024). Prepend a generated context line to every chunk before indexing; a large, cheap recall gain.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329Z](https://cs329z.stanford.edu/)** · RAG lectures — As a compound system
  - **[ETH 263-5354](https://rycolab.io/classes/llm-s26/)** · [Retrieval and Reasoning module (Apr 2026)](https://rycolab.io/classes/llm-s26/) — Retrieval-augmented LMs, lecture + tutorial
  - **[CMU 11-667](https://2025.cmu-llms.org/)** · Retrieval-augmented generation lectures — RAG as taught to graduates
  - **[Penn CIS 7000](https://llm-class.github.io/)** · Retrieval-augmented generation lectures — RAG with an assignment
  - **[DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation)** · Whole course · production RAG architecture — End-to-end engineering beyond toy demos
  - **[DeepLearning.AI × LlamaIndex · Building Agentic RAG with LlamaIndex](https://www.deeplearning.ai/short-courses/building-agentic-rag-with-llamaindex/)** · Tool-calling retrieval over structured & unstructured docs — Practical LlamaIndex RAG patterns
  - **[Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook)** · Production RAG iteration playbook — Data-driven improvement instead of blind prompt tweaking
  - **[Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/)** · Week 5 · end-to-end RAG knowledge worker — Practical chunking, embeddings and vector search
  - **[Stanford CS224V](https://web.stanford.edu/class/cs224v/)** · Hallucination-reduction lectures — Grounding, measured
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 3 · memory & knowledge base — RAG, structured indexes
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · RAG and agents chapter — The production view
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Ch. 8 · semantic search and RAG — Retrieve, rerank, generate
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 4, 9 · RAG feature pipeline; RAG inference pipeline — RAG as two pipelines with a store between them
  - **[Designing LLM Applications](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)** · Retrieval-augmented generation chapters — RAG design decisions and their failure modes
  - **[Building LLM Apps with DSPy](https://www.manning.com/books/building-llm-applications-with-dspy)** · Optimised RAG pipeline chapters — Tuning retrieval and generation jointly against evals
  - **[Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch)** · End-to-end RAG architecture and evaluation chapters — Every retrieval decision measured from scratch
  - **[Essential GraphRAG](https://www.manning.com/books/essential-graphrag)** · Hybrid vector + graph retrieval chapters — Combining dense passages with structured relationships
  - **[DSPy Tutorials](https://dspy.ai/tutorials/)** · Multi-hop RAG and citation tutorials — Optimising retrieval + synthesis jointly
  - **[Chroma Context Rot Guide](https://www.trychroma.com/research/context-rot)** · Why focused retrieval still beats dumping corpora into context — Evidence-backed architecture trade-offs for RAG
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Grounding patterns — RAG variants as named patterns
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Question answering and RAG chapter — RAG from the search engineer's side
  - **[Simple Guide to RAG](https://www.manning.com/books/a-simple-guide-to-retrieval-augmented-generation)** · Ch. 1 · what RAG is · Ch. 9 · RAG or fine-tuning — The parts and the decision, in plain words
  - **[Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine)** · handoff to llm-rag-workshop — the search component you plug into RAG
- *Open courses & repos*
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · Retrieval and RAG courses — A first pipeline with guided notebooks
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Modules 1–2 · a RAG application from search to answer — The whole pipeline, built in the open
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · Generative AI lesson on RAG and vector databases — A first retrieval app
  - **[FSDL LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · Augmented Language Models — Retrieval and tools as one idea
  - **[RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch)** · Parts 1–4 · basic RAG — A first pipeline in four short videos
  - **[DeepLearning.AI · RAG course](https://www.deeplearning.ai/courses/retrieval-augmented-generation/)** · Modules 4–5 · generation, evaluation, monitoring — Latency, cost, context limits
  - **[RAG Techniques (Diamant)](https://github.com/NirDiamant/RAG_Techniques)** · Foundational and context-enrichment notebooks — Runnable versions of the standard techniques
  - **[Mastering LLMs (Parlance Labs)](https://parlance-labs.com/education/)** · Back to Basics for RAG — RAG talks from the same cohort
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) — The ablation template
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · RAG Anti-Patterns — The failure list before you start
  - **[Applied LLMs](https://applied-llms.org/)** · Tactical · retrieval-augmented generation — Why retrieval quality decides the answer

#### Query understanding & agentic RAG  ·  Working

**Question.** When does the model decide what to search — and when should it not retrieve at all?  
**You have it when** you can rewrite, split and route a query, give a model search as a tool, and say when long context or plain grep beats a vector index.  
**Now (Nov 2026).** For code, agentic search won: Claude Code dropped its vector index for grep/glob/read. A May 2026 paper found grep beat vector retrieval in four harnesses, but the result swung with how tool output was returned. Chroma's Context-1 (Mar 2026) is a 20B search subagent that prunes its own context. For documents, multilingual text and large corpora, embeddings still earn their place. 'RAG is dead' means naive single-vector RAG, not retrieval.  
**Needs.** RAG pipelines · Tool use & the agent loop  

**Papers.**

- ★ [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/abs/2503.09516) — Jin et al. (2025). RL teaches the model when and what to search, with outcome reward only.
- ★ [Towards Agentic RAG with Deep Reasoning: A Survey of RAG-Reasoning Systems in LLMs](https://arxiv.org/abs/2507.09477) — Li et al. (2025). How reasoning and retrieval merge into agentic loops.
- ★ [Retrieval Augmented Generation or Long-Context LLMs? A Comprehensive Study and Hybrid Approach](https://arxiv.org/abs/2407.16833) — Li et al. (2024). Long context wins on accuracy, RAG on cost; a self-route hybrid keeps most of both.
- [Is Grep All You Need? How Agent Harnesses Reshape Agentic Search](https://arxiv.org/abs/2605.15184) — Sen et al. (2026). Grep beats vector retrieval in four harnesses, but harness and output format swing the result.
- [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496) — Gao et al. (2022). HyDE: embed a hypothetical answer instead of the question.
- [Take a Step Back: Evoking Reasoning via Abstraction in Large Language Models](https://arxiv.org/abs/2310.06117) — Zheng et al. (2023). Ask the broader question first; a query-rewrite step.
- [Interleaving Retrieval with Chain-of-Thought Reasoning for Knowledge-Intensive Multi-Step Questions](https://arxiv.org/abs/2212.10509) — Trivedi et al. (2022). Each reasoning step issues a new retrieval: multi-hop agentic RAG.
- [Measuring and Narrowing the Compositionality Gap in Language Models](https://arxiv.org/abs/2210.03350) — Press et al. (2022). Self-Ask: the model asks and answers sub-questions, optionally via search.
- [Active Retrieval Augmented Generation](https://arxiv.org/abs/2305.06983) — Jiang et al. (2023). FLARE: retrieve only when the next sentence looks uncertain.
- [Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity](https://arxiv.org/abs/2403.14403) — Jeong et al. (2024). Route each question to no, single-step or multi-step retrieval.
- [Query Rewriting for Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2305.14283) — Ma et al. (2023). Rewrite-Retrieve-Read: train the rewriter against the reader.
- [RAG-Fusion: a New Take on Retrieval-Augmented Generation](https://arxiv.org/abs/2402.03367) — Rackauckas (2024). Multi-query generation plus reciprocal rank fusion.
- [Agentic Retrieval-Augmented Generation: A Survey on Agentic RAG](https://arxiv.org/abs/2501.09136) — Singh et al. (2025). Reflection, planning, tool-use and multi-agent RAG patterns.
- [Search-o1: Agentic Search-Enhanced Large Reasoning Models](https://arxiv.org/abs/2501.05366) — Li et al. (2025). A reasoning model calls search mid-thought and condenses the results.
- [R1-Searcher: Incentivizing the Search Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2503.05592) — Song et al. (2025). Two-stage RL for search-capable reasoning models.
- [Long Context vs. RAG for LLMs: An Evaluation and Revisits](https://arxiv.org/abs/2501.01880) — Li et al. (2024). Long context wins on Wikipedia-style questions; RAG on dialogue and fragmented sources.
- [LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs](https://arxiv.org/abs/2406.15319) — Jiang et al. (2024). Retrieve long units and let a long-context reader do the rest.
- [BrowseComp-Plus: A More Fair and Transparent Evaluation Benchmark of Deep-Research Agent](https://arxiv.org/abs/2508.06600) — Chen et al. (2025). BrowseComp on a fixed corpus, so you can swap retrievers and compare fairly.
- [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://research.trychroma.com/context-rot) — Hong, Troynikov & Huber (2025). Every model tested degrades as the window fills, long before the limit.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering)** · Agentic search module · lexical, semantic & structured tools — Why agentic search outperforms naive vector RAG
  - **[DeepLearning.AI × LlamaIndex · Building Agentic RAG with LlamaIndex](https://www.deeplearning.ai/short-courses/building-agentic-rag-with-llamaindex/)** · Whole course · router engines & multi-step agentic RAG — Moving beyond fixed retrieve-then-generate
  - **[Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/)** · Unit 3 · Agentic RAG use case — Retrieval as an agent tool
  - **[Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook)** · Query routing & structured tool selection — Routing user intents to specialized retrievers
  - **[Udemy · LangChain & LangGraph — Develop LLM Powered Applications](https://www.udemy.com/course/langchain/)** · Agentic RAG & adaptive retrieval labs — Self-correcting retrieval graphs
  - **[Stanford CS224V](https://web.stanford.edu/class/cs224v/)** · Retrieval-augmented QA lectures (WikiChat) — Grounded agents from a research group that builds them
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 3 · memory & knowledge base — Retrieval as an agent capability
  - **[Simple Guide to RAG](https://www.manning.com/books/a-simple-guide-to-retrieval-augmented-generation)** · Ch. 6 and 8 · iterative, modular and agentic RAG — From fixed pipelines to adaptive ones
- *Open courses & repos*
  - **[RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch)** · Parts 5–11 and 15–18 — Each query-side idea as a short video and notebook
  - **[RAG Techniques (Diamant)](https://github.com/NirDiamant/RAG_Techniques)** · Query-enhancement and iterative notebooks — HyDE, query transforms, adaptive retrieval
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · Building effective agents · retrieval as a tool — Search is one tool among others
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · Why Grep Beat Embeddings in Our SWE-Bench Agent (Augment) — The agentic-search lesson from a coding agent
  - **[Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html)** · [Part 3 · reasoning retrievers · Part 6 · context rot](https://hamel.dev/notes/llm/rag/p6-context_rot.html) — Retrievers that reason; why a full window hurts
  - **[Chroma research reports](https://research.trychroma.com/)** · [Context Rot · Context-1](https://research.trychroma.com/context-rot) — Longer is worse; a subagent that edits its own context
- *Blogs, podcasts & trackers*
  - **[Latent Space on retrieval](https://www.latent.space/p/claude-code)** · [Claude Code episode · Chroma episode](https://www.latent.space/p/chroma) — Both sides of 'is RAG dead'

#### Evaluating RAG  ·  Core

**Question.** Is the answer wrong because retrieval missed it, or because the model misused it?  
**You have it when** you can build a question set from your own documents, score retrieval (recall@k, MRR, nDCG) apart from the answer (faithfulness, citation accuracy), and segment the failures.  
**Now (Nov 2026).** Public benchmarks (BEIR, MTEB) do not predict your corpus: Chroma's generative benchmarking builds a golden set from your own chunks and ranks models differently from MTEB. Reranker leaderboards are LLM-judged and vendor-adjacent (Zerank 2, Cohere Rerank 4 Pro, Voyage 2.5 lead Agentset's board; bge-reranker-v2-m3 is the cheap baseline).  
**Needs.** RAG pipelines · Error analysis & LLM judges  

**Papers.**

- ★ [RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://arxiv.org/abs/2309.15217) — Es et al. (2023). Faithfulness, answer relevance and context relevance as separate metrics.
- ★ [ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems](https://arxiv.org/abs/2311.09476) — Saad-Falcon et al. (2023). Small trained judges, corrected with prediction-powered confidence intervals.
- ★ [Generative Benchmarking](https://research.trychroma.com/generative-benchmarking) — Hong et al. (Chroma) (2025). Generate queries from your own chunks; custom sets rank models differently from MTEB.
- [RAGChecker: A Fine-grained Framework for Diagnosing Retrieval-Augmented Generation](https://arxiv.org/abs/2408.08067) — Ru et al. (2024). Claim-level metrics that separate retriever faults from generator faults.
- [Benchmarking Large Language Models in Retrieval-Augmented Generation](https://arxiv.org/abs/2309.01431) — Chen et al. (2023). Noise robustness, negative rejection, integration, counterfactual robustness.
- [CRAG -- Comprehensive RAG Benchmark](https://arxiv.org/abs/2406.04744) — Yang et al. (2024). Meta's benchmark of dynamic, long-tail, multi-source questions.
- [Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](https://arxiv.org/abs/2409.12941) — Krishna et al. (2024). Multi-hop questions that test retrieval, reasoning and synthesis together.
- [Enabling Large Language Models to Generate Text with Citations](https://arxiv.org/abs/2305.14627) — Gao et al. (2023). ALCE: benchmark and metrics for correct, well-cited answers.
- [FreshStack: Building Realistic Benchmarks for Evaluating Retrieval on Technical Documents](https://arxiv.org/abs/2504.13128) — Thakur et al. (2025). Nugget-based coverage on fresh technical questions; where BEIR winners fail.
- [Evaluation of Retrieval-Augmented Generation: A Survey](https://arxiv.org/abs/2405.07437) — Yu et al. (2024). What to measure in the retriever, the generator and the whole system.
- [Seven Failure Points When Engineering a Retrieval Augmented Generation System](https://arxiv.org/abs/2401.05856) — Barnett et al. (2024). A failure list to debug against: missing content, missed top-k, not in context, wrong format…

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation)** · Module 5 · RAG evaluation & monitoring — Measuring retrieval vs generation failures
  - **[Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals)** · Retrieval vs generation evaluation decomposition — Isolating where a RAG pipeline actually loses quality
  - **[Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook)** · Synthetic test generation & retrieval metrics (MRR/NDCG) — Measuring recall before touching the generator
- *Books*
  - **[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** · RAG evaluation chapter — Binary checks and error analysis for retrieval
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 3 evaluation methodology · Ch. 6 RAG — Retrieval and generation evaluated separately
  - **[IR book](https://nlp.stanford.edu/IR-book/)** · Ch. 8 · evaluation in IR — Precision, recall, MAP, nDCG from the source
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 7 · evaluating the RAG system — End-to-end evaluation in a production project
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Judgment lists and signals — Measuring search quality from user behaviour
  - **[Simple Guide to RAG](https://www.manning.com/books/a-simple-guide-to-retrieval-augmented-generation)** · Ch. 5 · evaluation metrics and benchmarks — Retrieval and generation metrics
- *Open courses & repos*
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Evaluation module — Retrieval metrics on your own data
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Evals FAQ · LLM-as-judge — Calibrate the judge before trusting faithfulness scores
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · [Systematically Improving Your RAG · The Only 6 RAG Evaluations You Need](https://jxnl.co/writing/2024/05/22/systematically-improving-your-rag/) — Recall on synthetic questions, then segment failures
  - **[Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html)** · [Part 2 · Modern IR evals for RAG](https://hamel.dev/notes/llm/rag/p2-evals.html) — Coverage and diversity, not just top-1
  - **[Chroma research reports](https://research.trychroma.com/)** · [Generative Benchmarking (report + code)](https://research.trychroma.com/generative-benchmarking) — A golden set from your corpus
- *Blogs, podcasts & trackers*
  - **[Latent Space on retrieval](https://www.latent.space/p/claude-code)** · Chroma episode · golden sets — A couple hundred examples go far

#### GraphRAG & structured knowledge  ·  Working

**Question.** How do you answer questions about a whole corpus, not one passage?  
**You have it when** you can say when a knowledge graph or SQL beats vector search, and build one hybrid.  
**Needs.** RAG pipelines  

**Papers.**

- ★ [From Local to Global: A Graph RAG Approach to Query-Focused Summarization](https://arxiv.org/abs/2404.16130) — Edge et al. (2024). Knowledge-graph communities for questions about a whole corpus.
- [HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models](https://arxiv.org/abs/2405.14831) — Gutiérrez et al. (2024). A knowledge graph plus personalised PageRank for multi-hop questions.
- [LightRAG: Simple and Fast Retrieval-Augmented Generation](https://arxiv.org/abs/2410.05779) — Guo et al. (2024). Graph-based retrieval that updates incrementally, at a fraction of GraphRAG's indexing cost.
- [From RAG to Memory: Non-Parametric Continual Learning for Large Language Models](https://arxiv.org/abs/2502.14802) — Gutiérrez et al. (2025). HippoRAG 2 (ICML 2025): couples dense passage nodes with knowledge-graph triples and personalised PageRank for associative memory.

**Where it is taught.**

- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 3 · knowledge graphs — Structured indexes
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Semantic search chapter — Background
  - **[Essential GraphRAG](https://www.manning.com/books/essential-graphrag)** · Knowledge-graph construction, Cypher and GraphRAG chapters — Practical multi-hop retrieval over connected data
  - **[Knowledge Graphs & LLMs](https://www.manning.com/books/knowledge-graphs-and-llms-in-action)** · KG construction, GNNs and GraphRAG chapters — Explainable structured reasoning alongside LLMs
- *Essays & practitioner shelves*
  - **[Stop Saying RAG Is Dead](https://hamel.dev/notes/llm/rag/not_dead.html)** · [Part 7 · You don't need a graph DB (probably)](https://hamel.dev/notes/llm/rag/p7-graph-db.html) — GraphRAG with a CSV or Postgres

#### Text-to-SQL & structured data  ·  Working

**Question.** How do you let a model answer questions from a database without a confident wrong number?  
**You have it when** you can retrieve the right tables and columns, generate and execute SQL with checks, and say when a semantic layer should replace free-form SQL.  
**Now (Nov 2026).** BIRD test leader 83.4 EX (Oct 2026) vs human 93.0, but a VLDB 2026 audit found annotation errors in 52.8% of BIRD Mini-Dev and 62.8% of Spider 2.0-Snow items; re-scoring moved agents up to 9 places. dbt's Apr 2026 test: a semantic layer scored 98–100% vs 84–90% for raw text-to-SQL on modelled data, and refused rather than guessed (small, vendor-run).  
**Needs.** RAG pipelines · Structured output & function calling  
**Unlocks.** Data science, analytics & ML-engineering agents  

**Papers.**

- ★ [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](https://arxiv.org/abs/2305.03111) — Li et al. (2023). BIRD: big, dirty real databases with external knowledge.
- ★ [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://arxiv.org/abs/2411.07763) — Lei et al. (2024). Enterprise warehouses and multi-step workflows; GPT-4 scored 6% at launch.
- ★ [Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](https://arxiv.org/abs/2601.08778) — Jin et al. (2026). Most items in two leading benchmarks are wrong; fixing them reshuffles the rankings.
- [Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task](https://arxiv.org/abs/1809.08887) — Yu et al. (2018). The classic cross-domain set; solved, but still the vocabulary.
- [DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](https://arxiv.org/abs/2304.11015) — Pourreza & Rafiei (2023). Schema linking, classification, generation and self-correction.
- [Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](https://arxiv.org/abs/2308.15363) — Gao et al. (2023). Prompt format, example selection and cost, studied systematically.
- [CHESS: Contextual Harnessing for Efficient SQL Synthesis](https://arxiv.org/abs/2405.16755) — Talaei et al. (2024). Retrieve entities and schema, then generate and test candidates.
- [Arctic-Text2SQL-R1: Simple Rewards, Strong Reasoning in Text-to-SQL](https://arxiv.org/abs/2505.20315) — Yao et al. (2025). Execution-based RL with simple rewards; small models near the top of BIRD.
- [Next-Generation Database Interfaces: A Survey of LLM-based Text-to-SQL](https://arxiv.org/abs/2406.08426) — Hong et al. (2024). Schema linking, prompting, fine-tuning, evaluation.
- [Semantic Layers for Reliable LLM-Powered Data Analytics: A Paired Benchmark of Accuracy and Hallucination Across Three Frontier Models](https://arxiv.org/abs/2604.25149) — Rumiantsau et al. (2026). Raw schema vs semantic layer: fewer hallucinated numbers with a layer.
- [Agentic-SQL Revisited: Autonomy-Based Taxonomy and Empirical Benchmark Analysis for LLM Text-to-SQL](https://arxiv.org/abs/2608.15389) — Su et al. (2026). Text-to-SQL systems sorted by how much autonomy the model has.

**Where it is taught.**

- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · RAG and agents chapter · text-to-SQL — Text-to-SQL as a RAG variant
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 3 · structured indexes — SQL and graphs as knowledge bases
- *Essays & practitioner shelves*
  - **[Text-to-SQL in practice](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026)** · dbt · Semantic Layer vs Text-to-SQL: 2026 update — Free-form SQL vs governed metrics, with numbers
- *Blogs, podcasts & trackers*
  - **[BIRD & Spider 2.0 boards](https://bird-bench.github.io/)** · [BIRD and Spider 2.0 boards](https://spider2-sql.github.io/) — Where the numbers are kept

#### Document AI & multimodal RAG  ·  Working

**Question.** How do you retrieve from PDFs, tables and scans?  
**You have it when** you can choose between OCR+text and page-image retrieval, and evaluate both.  
**Needs.** RAG pipelines · Vision-language & omni models  
**Unlocks.** Back-office, finance, sales & workflow automation · Legal, contract & compliance AI  

**Papers.**

- ★ [ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449) — Faysse et al. (2024). Retrieve PDF pages as images; skip the OCR pipeline.
- [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) — Radford et al. (2021). CLIP: images and text in one embedding space, learned from captions.
- [Docling Technical Report](https://arxiv.org/abs/2408.09869) — Auer et al. (2024). The open document-conversion pipeline: layout, tables and reading order.
- [olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models](https://arxiv.org/abs/2502.18443) — Poznanski et al. (2025). A fine-tuned VLM that turns PDFs into clean text at scale.
- [PaddleOCR-VL-1.6: Expanding the Frontier of Document Parsing with Under-Optimized Region Refinement and Progressive Post-Training](https://arxiv.org/abs/2606.03264) — Zhang et al. (2026). A sub-1B document parser at the top of OmniDocBench: small specialised models still win at parsing.
- [Qwen3-VL-Embedding and Qwen3-VL-Reranker: A Unified Framework for State-of-the-Art Multimodal Retrieval and Ranking](https://arxiv.org/abs/2601.04720) — Li et al. (Qwen) (2026). Open unified multimodal embedding + reranker family indexing text, page images, screenshots and video in one retrieval space.
- [DeepSeek-OCR 2: Visual Causal Flow](https://arxiv.org/abs/2601.20552) — Wei, Sun & Li (DeepSeek) (2026). Replaces fixed raster patch scanning with learned causal reading order for complex multi-column tables, formulas and layouts.

**Where it is taught.**

- *University courses*
  - **[Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook)** · Multimodal document ingestion & table parsing — Fixing upstream parsing bottlenecks
- *Books*
  - **[Vision Language Models](https://www.oreilly.com/library/view/vision-language-models/9798341624030/)** · Multimodal RAG and document chapters — Retrieving over page images
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · Vision Language Models explained — The open-model view
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · PDF support, vision](https://platform.claude.com/docs/en/build-with-claude/pdf-support) — The API side
  - **[Document-OCR VLM shelf](https://github.com/opendatalab/OmniDocBench)** · Parsing quality vs page-image retrieval — Parsing quality caps RAG quality

### Agents

*Tool use, frameworks, workflows, planning, memory, protocols & sandboxes.*

#### Tool use & the agent loop  ·  Core

**Question.** What is an agent, and when is a workflow better?  
**You have it when** you can write the tool loop from scratch, design a tool's schema and errors, and decide workflow vs agent.  
**Now (Nov 2026).** Simon Willison's working definition (Sep 2025): 'An LLM agent runs tools in a loop to achieve a goal.' Tool design moved to the centre: Anthropic's tool-search and code-execution patterns cut tool-definition tokens by ~85% or more.  
**Needs.** Structured output & function calling · Prompt engineering  
**Unlocks.** Training agents (agentic RL) · Harness engineering · Query understanding & agentic RAG · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Agent memory · Protocols & skills: MCP, A2A · Agent sandboxes, code execution & permissions · Real-time voice agents · AI product & UX: streaming, generative UI, trust · Coding-agent harnesses · GUI & OS computer-use agents · Browser & web-automation agents · Personal, OS & ambient background agents · Multi-agent systems · Customer support & service agents · Biology, chemistry & materials AI · Agent evaluation & reliability · Prompt injection & agent security  

**Papers.**

- ★ [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) — Yao et al. (2022). The agent loop: thought → action → observation.
- ★ [Toolformer: Language Models Can Teach Themselves to Use Tools](https://arxiv.org/abs/2302.04761) — Schick et al. (2023). Tool use as a learned behavior; the API-calling frame.
- [Reflexion: Language Agents with Verbal Reinforcement Learning](https://arxiv.org/abs/2303.11366) — Shinn et al. (2023). Agents that write down what went wrong and try again.
- [Gorilla: Large Language Model Connected with Massive APIs](https://arxiv.org/abs/2305.15334) — Patil, Zhang, Wang & Gonzalez (2023). API selection and argument generation; tool use at scale.
- [A Survey on Large Language Model based Autonomous Agents](https://arxiv.org/abs/2308.11432) — Wang et al. (2023). The reference survey: profile, memory, planning, action; applications; evaluation.
- [The Rise and Potential of Large Language Model Based Agents: A Survey](https://arxiv.org/abs/2309.07864) — Xi et al. (2023). Brain, perception, action; single, multi-agent and human-agent settings. Read for history.
- [Tool Learning with Large Language Models: A Survey](https://arxiv.org/abs/2405.17935) — Qu et al. (2024). Tool use as four stages: task planning, tool selection, tool calling, response generation.
- [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) — Wang et al. (2024). CodeAct: let the agent act by writing code instead of emitting JSON tool calls.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L6 · AI agents — Tool calling, memory, harnesses
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · [LLM Agents MOOC (F24)](https://llmagents-learning.org/f24) — Lectures from the labs
  - **[CMU 11-768](https://cmu-agents.com/)** · Agent fundamentals and tool-use lectures — The agent loop as a research subject
  - **[NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)** · AI-agent lectures — Agents explained for a general audience
  - **[DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai)** · Modules 1–3 · reflection & tool-use patterns in pure Python — First-principles agent loops without framework lock-in
  - **[Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/)** · Units 1–2 · agent loop, tools & code-agents (smolagents) — Open-source hands-on agent engineering
  - **[Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents)** · Days 1–2 · agent architecture, tools & MCP — Concise whitepapers + runnable notebooks
  - **[Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/)** · Week 8 · autonomous multi-agent workflow — Shipping an end-to-end agent app
  - **[Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/)** · Agent design patterns & tool loops — Building real commercial agent projects
  - **[CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview)** · stages 1–4 — tool advertising, tool execution and the agent loop, checked by hidden tests
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 1 · Ch. 4 · tools — Agent = LLM + context + tools
  - **[Russell & Norvig · AIMA](https://aima.cs.berkeley.edu/)** · Ch. 2 · intelligent agents — Agent, environment, percept, action: the definitions LLM agents inherited
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 6 · RAG and agents — Tools, planning and failure modes
  - **[Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/)** · Conversational agency chapter — Tools and loops from the prompt's point of view
  - **[Knowledge Graphs & LLMs](https://www.manning.com/books/knowledge-graphs-and-llms-in-action)** · Neo4j + LangGraph QA agent chapters — Connecting agents to structured graph tools
  - **[AI Agents: Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** · Ch. 1 & tool-contract chapters — Framework-free agent architecture for production
  - **[AI Agents in Action (2e)](https://www.manning.com/books/ai-agents-in-action-second-edition)** · Core agent workflow and reasoning chapters — Practical patterns updated for 2026 SDKs
  - **[Build an AI Agent (Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch)** · Framework-free agent loop and tool-calling chapters — Understand every line of the loop before adopting an SDK
  - **[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** · Tool use and orchestration chapters — From one tool call to a planned workflow
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Tool use, planning and reflection patterns — The standard loop variations, named
  - **[Principles of Building AI Agents](https://mastra.ai/book)** · Agents and tools parts — The parts of an agent in plain words
  - **[GenAI_Agents (Repo)](https://github.com/NirDiamant/GenAI_Agents)** · Foundational agent loops, tool use and memory notebooks — Runnable reference implementations for every core pattern
  - **[HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction)** · Connecting agents to external MCP tool servers — Decoupling tools from the agent loop
  - **[HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction)** · Units 1–2 · tool loops, CodeAgents & framework patterns — Interactive build-along from raw loop to SDKs
  - **[Designing Multi-Agent Systems](https://multiagentbook.com/)** · Ch. 4 · your first agent and context engineering — The loop, built in four steps
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Tool-calling and planning patterns — Names for what you already do
  - **[An Illustrated Guide to AI Agents](https://www.oreilly.com/library/view/-/9798341662681)** · Tools and memory chapters — The picture of the loop
  - **[How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent)** · chat.go → read.go — shows the agent is a loop that runs tools and sends the results back
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · [Agents Course](https://huggingface.co/learn/agents-course) — Hands-on
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · Agentic AI and agent-framework courses — Reflection, tool use, planning and multi-agent patterns
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Agents guides and Agents SDK examples — Handoffs, guardrails and tracing in practice
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents day 1 · introduction to agents — Agent architectures in one white paper
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · AI Agents lessons 1–5 · design patterns, tool use — Patterns before frameworks
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Modules 1–3 · workflows, reflection, tool use — The patterns built by hand before any framework
  - **[Tiny Agents](https://huggingface.co/blog/tiny-agents)** · Agent class + exit tools — explicit loop termination and max-turn guards
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Building effective agents · Writing tools for agents](https://www.anthropic.com/engineering/building-effective-agents) — The two essays
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · mini-swe-agent — The 100-line loop
  - **[Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent)** · The whole post — Write the loop yourself in an evening
  - **[Tool-design shelf](https://www.anthropic.com/engineering/writing-tools-for-agents)** · Writing effective tools for agents — Fewer, better tools; errors that steer the agent
  - **[OpenAI · practical guide to agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** · When to build an agent · design foundations — The use-case filter and the three building blocks
- *Blogs, podcasts & trackers*
  - **[Chip Huyen's blog](https://huyenchip.com/blog/)** · [Agents (Jan 2025)](https://huyenchip.com/2025/01/07/agents.html) — Tools, planning, failure modes; 95% per step is ~60% over 10 steps
  - **[Simon Willison](https://simonwillison.net/)** · Agent definitions and tool-use notes — Tools in a loop, in plain words
  - **[The Batch](https://www.deeplearning.ai/the-batch/)** · Letters on agentic design patterns: reflection, tool use, planning, multi-agent — The four patterns, named

#### Agent frameworks & SDKs  ·  Core

**Question.** Which agent framework, if any, should I use — and what do I lose by using one?  
**You have it when** you can write the tool loop with no framework, then say what OpenAI Agents SDK, Claude Agent SDK, ADK, LangGraph, Pydantic AI, Mastra or DSPy adds — and pick none on purpose.  
**Now (Nov 2026).** Stars measure prototypes; production is mostly a hand-written loop: 17 of 20 production teams in 'Measuring Agents in Production' (Dec 2025) used custom loops on direct API calls. Nov 2026 versions: LangChain 1.5 / LangGraph 1.2 (45k★), Deep Agents 0.7, OpenAI Agents SDK 0.25 (sandbox agents), Claude Agent SDK ('Claude Code as a library'), Google ADK 2.14 (graph workflows), Pydantic AI 2.70, Mastra 1.85 (TypeScript), Vercel AI SDK 7 (ToolLoopAgent), CrewAI 1.15 (61k★), DSPy 3.5. AutoGen is archived; Microsoft Agent Framework 1.0 replaces it.  
**Needs.** Tool use & the agent loop · Harness engineering  

**Papers.**

- ★ [Measuring Agents in Production](https://arxiv.org/abs/2512.04123) — Pan et al. (2025). 20 production case studies and 86 survey replies: deployed agents are short, simple, mostly custom loops; reliability is the hurdle.
- ★ [Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) — Zhang et al. (2026). Harness variance can exceed model variance and flip rankings: read framework defaults before trusting a leaderboard.
- [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489) — Xia et al. (2024). A fixed localise–repair–validate pipeline matched agents; ask what the loop is buying you.
- [DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines](https://arxiv.org/abs/2310.03714) — Khattab et al. (2023). Programs, not prompt strings; optimize the pipeline.
- [Cognitive Architectures for Language Agents](https://arxiv.org/abs/2309.02427) — Sumers et al. (2023). CoALA: memory, action space and decision loop as the parts of any agent; the vocabulary harness papers reuse.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × LangChain · AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/)** · LangGraph primitives & agentic search — Hands-on graph orchestration
  - **[DeepLearning.AI × crewAI · Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/)** · crewAI abstractions & tool assignment — Comparing role-based orchestration
  - **[Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/)** · Unit 2 · smolagents, LangGraph & LlamaIndex compared — Build the same tasks across three open frameworks
  - **[Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/)** · OpenAI Agents SDK, LangGraph & CrewAI side by side — Comparing frameworks on identical tasks
  - **[Udemy · LangChain & LangGraph — Develop LLM Powered Applications](https://www.udemy.com/course/langchain/)** · LangChain & LangGraph application architecture — Practical orchestration patterns in Python
- *Books*
  - **[Principles of Building AI Agents](https://mastra.ai/book)** · Frameworks and workflow chapters — A TypeScript-first view (by Mastra's founder)
  - **[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** · Framework-comparison chapters — The same scenarios across several frameworks; read for the comparisons, not the code
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Pattern chapters — Patterns before frameworks
  - **[Designing Multi-Agent Systems](https://multiagentbook.com/)** · Part II — Frameworks make sense once you have built one
- *Open courses & repos*
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · AI Agents for Beginners · framework lessons — The same lessons in several frameworks
  - **[Hugging Face courses](https://huggingface.co/learn)** · Agents Course · Unit 2 — smolagents, LlamaIndex and LangGraph side by side
  - **[TanStack AI (@tanstack/ai)](https://github.com/TanStack/ai)** · Provider-agnostic TypeScript agent loops & persistence — Framework-free across React, Vue, Svelte & Solid
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Modules 2–3 with no framework — Build the patterns by hand first
  - **[LangChain Academy](https://academy.langchain.com/)** · Introduction to LangGraph · Introduction to Deep Agents — Runtime vs framework vs harness, from the maker
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Building effective agents · the framework advice](https://www.anthropic.com/engineering/building-effective-agents) — Start with the API; if you use a framework, read its code
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) — The 100-line loop; read it after writing your own
  - **[OpenAI · practical guide to agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** · Orchestration section — One agent with a loop first, then manager or handoffs
  - **[Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent)** · The whole post — What a framework is hiding from you
  - **[Agent framework docs](https://openai.github.io/openai-agents-python/)** · Overview and agent-loop page of the one you choose — What it does and which model it favours

#### Workflow patterns, durable execution & human-in-the-loop  ·  Working

**Question.** When the steps are known, how do you compose model calls — and how does a run survive a crash, a long wait or a human approval?  
**You have it when** you can pick among chaining, routing, parallelisation, orchestrator-workers and evaluator-optimiser; pause an agent for approval; and resume after a crash without repeating side effects.  
**Now (Nov 2026).** Durable execution became the answer to 'my agent died at step 37': Temporal, DBOS, Restate, Prefect and Lambda durable functions plug into agent SDKs (Pydantic AI documents nine engines). LangGraph 1.0 ships checkpointers and interrupt(); code before an interrupt re-runs on resume, so side effects must be idempotent. Anthropic (Apr 2026) split Managed Agents into brain (harness), hands (sandbox) and session (append-only log).  
**Needs.** Tool use & the agent loop · Structured output & function calling  
**Unlocks.** Back-office, finance, sales & workflow automation  

**Papers.**

- ★ [A Survey on Agent Workflow -- Status and Future](https://arxiv.org/abs/2508.01186) — Yu et al. (2025). Compares 20+ workflow systems by planning, collaboration, API integration and specification language.
- ★ [LogAct: Enabling Agentic Reliability via Shared Logs](https://arxiv.org/abs/2604.07988) — Balakrishnan et al. (2026). Log every action before it runs: voters can block it, and recovery replays the log.
- [From Static Templates to Dynamic Runtime Graphs: A Survey of Workflow Optimization for LLM Agents](https://arxiv.org/abs/2603.22386) — Yue et al. (2026). Sorts workflow optimisation by when the structure is decided: fixed, per run, or at runtime.
- [Tracking State Footprints: How Agents Can Transact](https://arxiv.org/abs/2610.03140) — Mraz et al. (2026). Agents cannot be replayed or rolled back; treat orchestration as transactions over each agent's read/write footprint.
- [Self-Refine: Iterative Refinement with Self-Feedback](https://arxiv.org/abs/2303.17651) — Madaan et al. (2023). Generate → critique → revise: the smallest loop.
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) — Cemri et al. (2025). MAST: fourteen failure modes from 150 traces; most are specification and coordination, not model errors.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai)** · Modules 1 & 5 · deterministic vs autonomous agentic workflows — When to constrain vs grant autonomy
  - **[DeepLearning.AI × LangChain · AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/)** · Checkpointing, time-travel & human-in-the-loop interrupts — Durable stateful execution
  - **[DeepLearning.AI × LangChain · Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents)** · Durable multi-beat execution & recovery — Keeping long runs reliable
- *Books*
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Chaining, routing, parallelisation and human-in-the-loop patterns — Each pattern with a diagram and code
  - **[Designing Multi-Agent Systems](https://multiagentbook.com/)** · Ch. 6 · workflows — Composition patterns with code
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Agentic and composition patterns — A pattern reference to consult as problems arise
- *Open courses & repos*
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents intensive · Prototype to Production whitepaper — Deployment, scaling, A2A
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Modules 1 and 5 · agentic workflows — Ng's four patterns in one course
  - **[LangChain Academy](https://academy.langchain.com/)** · LangGraph course · persistence, memory, human-in-the-loop — Checkpoints and interrupts with notebooks
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Building effective agents · the five workflow patterns](https://www.anthropic.com/engineering/building-effective-agents) — Chaining, routing, parallelisation, orchestrator-workers, evaluator-optimiser
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [Anthropic · Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Initializer + worker; progress file; one feature per session
  - **[Agent framework docs](https://openai.github.io/openai-agents-python/)** · Human-in-the-loop and sessions pages — Where approval and resume live
  - **[Long-running & durable agents](https://addyosmani.com/blog/long-running-agents/)** · Long-running Agents (Apr 2026) · Scaling Managed Agents (Apr 2026) — Checkpoint, handoff, brain / hands / session
- *Blogs, podcasts & trackers*
  - **[The Batch](https://www.deeplearning.ai/the-batch/)** · [Ng · Agentic Design Patterns letters (Mar 2024)](https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/) — Reflection, tool use, planning, multi-agent: the other shared vocabulary

#### Planning & reasoning in agents  ·  Working

**Question.** Does the agent need a plan — and who writes it: a planner model, a todo tool, or the reasoning model itself?  
**You have it when** you can choose between ReAct, plan-and-execute, a todo tool and search; say what a reasoning model already does; and measure whether a planner paid for itself.  
**Now (Nov 2026).** The separate planner shrank into a tool: Claude Code's todo list works as context engineering, and Deep Agents and Microsoft's harness agent ship a planning tool built in. Reasoning models now think between tool calls (adaptive thinking). Explicit planning still pays for parallel tool calls (LLMCompiler: up to 3.7× faster), cheaper executors (ReWOO: ~5× fewer tokens) and long web tasks.  
**Needs.** Tool use & the agent loop · Prompt engineering  

**Papers.**

- ★ [Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models](https://arxiv.org/abs/2305.04091) — Wang et al. (2023). Ask for a plan before the steps: the cheapest planning, and the baseline to beat.
- ★ [ReWOO: Decoupling Reasoning from Observations for Efficient Augmented Language Models](https://arxiv.org/abs/2305.18323) — Xu et al. (2023). Plan all tool calls up front, then execute: about 5× fewer tokens on HotpotQA.
- ★ [Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models](https://arxiv.org/abs/2310.04406) — Zhou et al. (2023). Monte Carlo tree search over agent actions with self-reflection: the search end of planning.
- [An LLM Compiler for Parallel Function Calling](https://arxiv.org/abs/2312.04511) — Kim et al. (2023). Plan a DAG of tool calls and run them in parallel: up to 3.7× latency and 6.7× cost savings vs ReAct.
- [Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks](https://arxiv.org/abs/2503.09572) — Erdogan et al. (2025). A trained planner and executor with replanning; 53.9% on WebArena-Lite.
- [Understanding the planning of LLM agents: A survey](https://arxiv.org/abs/2402.02716) — Huang et al. (2024). Five families: decomposition, plan selection, external module, reflection, memory.
- [Why Reasoning Fails to Plan: A Planning-Centric Analysis of Long-Horizon Decision Making in LLM Agents](https://arxiv.org/abs/2601.22311) — Wang et al. (2026). Step-by-step reasoning is greedy and commits early; lookahead lets an 8B model plan better than GPT-4o.
- [Reason-Plan-ReAct: A Reasoner-Planner Supervising a ReAct Executor for Complex Enterprise Tasks](https://arxiv.org/abs/2512.03560) — Molinari & Ciravegna (2025). A reasoning model plans and reviews; ReAct executors call tools.
- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) — Yao et al. (2023). Search over reasoning steps instead of a single chain.
- [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314) — Snell, Lee, Xu & Kumar (2024). Thinking longer as a scaling axis, with a compute-optimal rule.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai)** · Module 5 · planning & multi-agent collaboration — Structured decomposition patterns
- *Books*
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Planning pattern — Plan-and-execute with code
  - **[An Illustrated Guide to AI Agents](https://www.oreilly.com/library/view/-/9798341662681)** · Planning and reasoning chapters — Diagrams of reasoning-model agents
- *Open courses & repos*
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Module 5 · planning and multi-agent — Planning from the person who named the pattern
- *Essays & practitioner shelves*
  - **[Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)** · [Manus · todo.md recitation](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) — Rewriting the plan at the end of the context keeps goals in view
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · extended and interleaved thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — Reasoning between tool calls
  - **[Agent framework docs](https://openai.github.io/openai-agents-python/)** · [LangChain · Deep Agents (Jul 2025)](https://www.langchain.com/blog/deep-agents) — Planning tool + sub-agents + file system
- *Blogs, podcasts & trackers*
  - **[Chip Huyen's blog](https://huyenchip.com/blog/)** · [Agents (Jan 2025) · the Planning section](https://huyenchip.com/2025/01/07/agents.html) — Separate planning from execution; validate the plan before running it
  - **[Lil'Log](https://lilianweng.github.io/)** · [LLM Powered Autonomous Agents · planning](https://lilianweng.github.io/posts/2023-06-23-agent/) — The task-decomposition and reflection taxonomy

#### Agent memory  ·  Working

**Question.** What does the agent remember across turns and sessions?  
**You have it when** you can design short- and long-term memory with write, read and eviction policies.  
**Now (Nov 2026).** Mem0 (69k★), Graphiti (33k★, Zep's temporal graph), Letta (26k★, memory now files) and claude-mem lead in Nov 2026. Vendors disputed each other's LoCoMo scores; third-party reruns range widely, so test on your own conversations.  
**Needs.** Tool use & the agent loop · Context engineering  
**Unlocks.** Personal, OS & ambient background agents  

**Papers.**

- ★ [MemGPT: Towards LLMs as Operating Systems](https://arxiv.org/abs/2310.08560) — Packer et al. (2023). Context as memory hierarchy: page information in and out of the window.
- ★ [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — Park et al. (2023). Memory stream, reflection and planning: the reference memory architecture.
- [A-MEM: Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110) — Xu et al. (2025). Zettelkasten-style memory whose links evolve.
- [Evaluating Very Long-Term Conversational Memory of LLM Agents](https://arxiv.org/abs/2402.17753) — Maharana et al. (2024). LoCoMo, the benchmark every memory vendor quotes; know its label flaws before trusting a score.
- [Sleep-time Compute: Beyond Inference Scaling at Test-time](https://arxiv.org/abs/2504.13171) — Lin et al. (2025). Let the agent think about its context offline, so memory is pre-digested before the next question.
- [Mem0: Building Production-Ready AI Agents with Scalable Long-Term Memory](https://arxiv.org/abs/2504.19413) — Chhikara et al. (2025). An extract–update memory layer, measured against full-context and RAG baselines.
- [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) — Rasmussen et al. (2025). Memory as a knowledge graph in which facts carry validity intervals.
- [LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory](https://arxiv.org/abs/2410.10813) — Wu et al. (2024). The memory benchmark that separates extraction, updates, temporal reasoning and abstention.
- [Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers](https://arxiv.org/abs/2603.07670) — Du (2026). A write–manage–read taxonomy of agent memory and the benchmarks that test it.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering)** · Cross-session agentic memory module — Persistent scratchpads and memory stores
  - **[DeepLearning.AI × LangChain · Long-Term Agentic Memory With LangGraph](https://www.deeplearning.ai/short-courses/long-term-agentic-memory-with-langgraph/)** · Whole course · semantic, episodic & procedural agent memory — Concrete cross-session memory patterns
  - **[DeepLearning.AI × Oracle · Agent Memory: Building Memory-Aware Agents](https://www.deeplearning.ai/short-courses/agent-memory-building-memory-aware-agents/)** · Whole course · working vs long-term memory architectures — Database-backed cross-session agent state
  - **[Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents)** · Day 3 · sessions, context & long-term memory — Practical state management for agents
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 3 · user memory — Memory designs
  - **[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** · Knowledge and memory chapter — What to store and when to recall it
  - **[Principles of Building AI Agents](https://mastra.ai/book)** · Memory chapter — Working against long-term memory
- *Open courses & repos*
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents day 3 · context engineering, sessions and memory — Short- and long-term memory for an agent
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool) — API-level memory
  - **[Agent-memory docs](https://docs.mem0.ai/)** · Mem0 · Letta · Graphiti · LangMem — Four memory designs side by side
- *Blogs, podcasts & trackers*
  - **[Lil'Log](https://lilianweng.github.io/)** · [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) — Memory section

#### Protocols & skills: MCP, A2A  ·  Working

**Question.** How do tools, data and other agents plug into an agent?  
**You have it when** you can expose a tool over MCP, explain the 2026 stateless revision, and package a skill.  
**Now (Nov 2026).** MCP 2026-07-28: stateless core, multi-round-trip requests, header routing, cacheable lists; Linux Foundation governance; ~0.5B SDK downloads a month (Landscape, Nov 2026). MCP 2026-07-28 removed protocol sessions and the initialize handshake, added server discovery, multi-round-trip requests and cacheable lists, and deprecated Roots, Sampling and Logging. MCP, goose and AGENTS.md moved to the Linux Foundation's Agentic AI Foundation (Dec 2025). Agent Skills became an open standard (agentskills.io, Dec 2025); A2A reached v1.0 (Mar 2026).  
**Needs.** Tool use & the agent loop  
**Unlocks.** AI product & UX: streaming, generative UI, trust · Agentic commerce, wallets & autonomous orgs  

**Papers.**

- ★ [Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions](https://arxiv.org/abs/2503.23278) — Hou et al. (2025). The protocol's lifecycle and its attack surface, laid out.
- [A Survey of AI Agent Protocols](https://arxiv.org/abs/2504.16736) — Yang et al. (2025). MCP, A2A, ACP and ANP compared along one set of axes.
- [Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward](https://arxiv.org/abs/2602.12430) — Xu & Yan (2026). First systematic study of modular Agent Skills: progressive disclosure, skill discovery, composition and supply-chain security.
- [SKILL.state: Scalable Long-Horizon Agent Skills](https://arxiv.org/abs/2608.26263) — Badhe, Tiwari & Chung (2026). Adds typed persistent state transitions to Agent Skills so long-horizon workflows survive compaction and multi-session handoffs.

**Where it is taught.**

- *University courses*
  - **[Stanford CS146S](https://themodernsoftware.dev/)** · MCP week — Build and use an MCP server
  - **[DeepLearning.AI × Anthropic · MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/)** · Whole course · MCP architecture, servers, clients & transports — Hands-on protocol mastery from Anthropic
  - **[DeepLearning.AI × Anthropic · Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/)** · Combining Agent Skills with MCP and subagents — Composable agent toolchains
  - **[DeepLearning.AI × Google Cloud & IBM · A2A: The Agent2Agent Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/)** · Whole course · A2A Agent Cards, discovery & messaging — The inter-agent complement to MCP
  - **[Hugging Face × Anthropic · Model Context Protocol (MCP) Course](https://huggingface.co/learn/mcp-course/)** · Whole course · MCP protocol, servers, clients & Tiny Agents — The canonical hands-on MCP course
  - **[Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents)** · Day 5 · prototype to production & A2A protocol — Inter-agent communication and deployment
  - **[Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/)** · Model Context Protocol (MCP) & Agent Skills courses — Official MCP server/client and SKILL.md training
  - **[Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/)** · MCP servers & clients project week — Connecting agents to external tools via MCP
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 4 · MCP — The protocol in context
  - **[AI Agents in Action (2e)](https://www.manning.com/books/ai-agents-in-action-second-edition)** · MCP and A2A protocol chapters — Wiring agents into tools and peer agents
  - **[Build a Multi-Agent System](https://www.manning.com/books/build-a-multi-agent-system-from-scratch)** · MCP and A2A integration chapters — Protocol-level interoperability between agents
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · MCP and inter-agent communication chapters — Where the protocols fit
  - **[Principles of Building AI Agents](https://mastra.ai/book)** · MCP chapter — What the protocol is for
  - **[HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction)** · Units 1–3 · MCP architecture, SDKs & deployment — The hands-on canonical tutorial for MCP
  - **[Agent Skills Guide](https://agentskills.io/home)** · SKILL.md format, discovery and progressive-disclosure spec — The open complement to MCP for procedural agent knowledge
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · [MCP Course (with Anthropic) · units 1–3](https://huggingface.co/learn/mcp-course/unit0/introduction) — Build and deploy an MCP app
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · MCP course (with Anthropic) — Build a server and a client
  - **[Anthropic courses](https://github.com/anthropics/courses)** · Academy · Model Context Protocol courses — MCP from the people who wrote it
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents day 2 · tools and MCP — Tool design and interoperability
  - **[Tiny Agents](https://huggingface.co/blog/tiny-agents)** · McpClient section — shows an agent is a while loop on top of an MCP client
  - **[MCP build tutorials](https://modelcontextprotocol.io/docs/develop/build-server)** · Build server + build client — the two halves of the protocol, written end to end
- *Essays & practitioner shelves*
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) — Build against this
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [A2A protocol](https://a2a-protocol.org/) — Agent-to-agent
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) — Skills as packaged context
  - **[Protocol stack shelf](https://agentskills.io/)** · Agent Skills · A2A · AG-UI — The rest of the protocol stack
  - **[Agent framework docs](https://openai.github.io/openai-agents-python/)** · MCP and A2A pages — How each plugs the protocols in
  - **[Tool-design shelf](https://www.anthropic.com/engineering/writing-tools-for-agents)** · Code execution with MCP · Advanced tool use (Nov 2025) — Load tools on demand: 150,000 → 2,000 tokens in one example
  - **[Generative-UI protocols](https://github.com/ag-ui-protocol/ag-ui)** · MCP Apps extension — A UI extension to the protocol

#### Agent sandboxes, code execution & permissions  ·  Working

**Question.** How do you let an agent run code, touch files and call APIs without wrecking the host or leaking secrets?  
**You have it when** you can isolate agent execution in microVMs or containers, decide between CodeAct and JSON tool calls, and scope filesystem, network and credential permissions per run.  
**Now (Nov 2026).** Code execution became the universal tool: writing Python/bash inside an ephemeral microVM (E2B, Modal, Daytona, gVisor/Firecracker) replaces brittle multi-tool JSON chains, while egress allowlists and secret-injecting proxies stop exfiltration.  
**Needs.** Tool use & the agent loop · Prompt injection & agent security  
**Unlocks.** Cybersecurity, SOC & vulnerability agents · Data science, analytics & ML-engineering agents  

**Papers.**

- ★ [Executable Code Actions Elicit Better LLM Agents](https://arxiv.org/abs/2402.01030) — Wang et al. (2024). CodeAct: let the agent act by writing code instead of emitting JSON tool calls.
- ★ [AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents](https://arxiv.org/abs/2407.18901) — Harsh Trivedi et al. (2024). 457 APIs across 9 apps executed via code inside a controlled sandbox; exposes real-world multi-step fragility.
- [SpecBox: Speculative Sandbox Scheduling for Efficient LLM Agent Serving](https://arxiv.org/abs/2607.23933) — Yihui Zhang et al. (2026). Speculatively warms and schedules agent sandboxes to cut cold-start latency during agentic serving.
- [TideSand: Performance-Accurate Sandbox Multiplexing for LLM Agents](https://arxiv.org/abs/2611.31118) — Shulu Li et al. (2026). Dense multi-tenant sandbox multiplexing for agent workloads without noisy-neighbour interference.
- [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) — Debenedetti et al. (2025). Capability control and isolation; security by architecture.

**Where it is taught.**

- *University courses*
  - **[Harvard CS249r](https://mlsysbook.ai/)** · Vol. III · execution sandboxes & container isolation — Safe, low-latency agent runtime environments
  - **[DeepLearning.AI × E2B · Building Coding Agents with Tool Execution](https://www.deeplearning.ai/short-courses/building-coding-agents-with-tool-execution/)** · Whole course · isolated microVM code execution for agents — Safe execution of untrusted LLM-generated code
  - **[Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course)** · Lesson 3 · From a raw shell to a sandboxed agent — run tools in Docker/Modal, never on the host
- *Books*
  - **[mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent)** · Environment class — sandboxing works by swapping the executor
- *Open courses & repos*
  - **[TanStack AI (@tanstack/ai)](https://github.com/TanStack/ai)** · @tanstack/ai-sandbox & Node/QuickJS isolate drivers — Letting LLMs execute typed SDK code safely
- *Essays & practitioner shelves*
  - **[Agent sandboxes shelf](https://e2b.dev/docs)** · E2B & Modal Sandboxes docs — MicroVM isolation, snapshots and egress rules
  - **[Security shelf](https://genai.owasp.org/llm-top-10/)** · Willison · The lethal trifecta — Why sandbox boundaries matter once untrusted data enters

### Voice & speech

*Agents you talk to.*

#### Real-time voice agents  ·  Working

**Question.** How do you build an agent people can talk to without waiting or being cut off?  
**You have it when** you can build a VAD → STT → LLM → TTS agent with barge-in, put numbers on each stage of the latency budget, and evaluate it with simulated callers.  
**Now (Nov 2026).** Production voice agents are still cascaded (STT → LLM → TTS), not speech-to-speech (Latent Space operators' panel, Aug 2026). The Voice AI Primer sets 1,500 ms voice-to-voice as the ceiling; good stacks reach 500–800 ms. Open turn-taking models now ship (Pipecat Smart Turn v3.2, LiveKit's turn detector). On τ-Voice, voice agents keep only 30–45% of text-agent task success.  
**Needs.** Tool use & the agent loop · Speech-to-text (ASR) · Text-to-speech & voice design  
**Unlocks.** Speech-to-speech & full-duplex models  

**Papers.**

- ★ [Building Enterprise Realtime Voice Agents from Scratch: A Technical Tutorial](https://arxiv.org/abs/2603.05413) — Qiu et al. (2026). A cascade reaches 755 ms to first audio; the closest speech-to-speech option could not be self-hosted in real time.
- ★ [τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains](https://arxiv.org/abs/2603.13686) — Ray et al. (2026). Tool-using voice agents on 278 policy-bound tasks: 31–51% vs 85% for a text agent.
- ★ [Streaming Sequence-to-Sequence Learning with Delayed Streams Modeling](https://arxiv.org/abs/2509.08753) — Zeghidour et al. (2025). Kyutai's recipe behind streaming STT and TTS: output starts before input ends.
- [Full-Duplex-Bench: A Benchmark to Evaluate Full-duplex Spoken Dialogue Models on Turn-taking Capabilities](https://arxiv.org/abs/2503.04721) — Lin et al. (2025). Pauses, backchannels, turn-taking and interruption as measurable tests.
- [Full-Duplex-Bench-v2: A Multi-Turn Evaluation Framework for Duplex Dialogue Systems with an Automated Examiner](https://arxiv.org/abs/2510.07838) — Lin et al. (2025). The multi-turn version, with an automated examiner.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × LiveKit · Building AI Voice Agents for Production](https://www.deeplearning.ai/short-courses/building-ai-voice-agents-for-production/)** · Whole course · cascaded WebRTC voice agent engineering — Production turn detection & interruption handling
  - **[Hugging Face Learn · Audio Course (Transformers for Speech, ASR & TTS)](https://huggingface.co/learn/audio-course/)** · Unit 7 · building a cascaded voice assistant — Wiring ASR → LLM → TTS
- *Open courses & repos*
  - **[Pipecat](https://docs.pipecat.ai/)** · Learn guide · frames, processors, pipelines — Write the first agent in a day
  - **[LiveKit Agents](https://docs.livekit.io/agents/)** · Turn detection, interruptions, telephony — The WebRTC and SIP route
  - **[DeepLearning.AI voice courses](https://www.deeplearning.ai/courses/building-ai-voice-agents-for-production)** · Building AI Voice Agents for Production — A one-hour LiveKit build with latency measured
  - **[Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech)** · README · pipeline and swappable stages — A cascade you can run with no API key
  - **[Gemini API Cookbook](https://github.com/google-gemini/cookbook)** · Live API quickstart — Voice and video streaming in one API
- *Essays & practitioner shelves*
  - **[Voice AI Primer](https://voiceaiandvoiceagents.com/)** · Ch. 4–5 · the loop, latency, turn detection, interruptions — The textbook for this topic; free
  - **[Voice AI Primer](https://voiceaiandvoiceagents.com/)** · Voice AI evals chapter — Simulated callers, repeated trials, LLM judge
  - **[Turn-taking toolkit](https://github.com/pipecat-ai/smart-turn)** · Silero VAD + Smart Turn + LiveKit turn detector — The three layers of end-of-turn
  - **[OpenAI Realtime & voice guides](https://platform.openai.com/docs/guides/voice-agents)** · Realtime transports — WebRTC vs WebSocket
- *Blogs, podcasts & trackers*
  - **[Latent Space](https://www.latent.space/)** · Forward Deployed: Voice AI on what works in 2026 — Operators on why the cascade still wins

#### Speech-to-text (ASR)  ·  Working

**Question.** How does audio become text you can trust, and how do you measure that?  
**You have it when** you can pick batch vs streaming ASR, run diarisation, and score a model on your own audio with WER plus a check for invented text.  
**Now (Nov 2026).** Closed models still lead; the best open models on the Open ASR Leaderboard (9 Nov 2026 snapshot) are NVIDIA Nemotron 3.5 Transcribe and Qwen3-ASR (~6.1% average English WER); Whisper large-v3 scores 8.2%. OpenAI deprecated whisper-1 and gpt-4o-transcribe (shutdown 26 Feb 2027). Arabic dialects remain hard: the best zero-shot dialect WER on Almieyar is 35%.  
**Needs.** The Transformer · Vision-language & omni models  
**Unlocks.** Real-time voice agents · Text-to-speech & voice design  

**Papers.**

- ★ [Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356) — Radford et al. (2022). Whisper: speech recognition as a scaled sequence-to-sequence problem.
- ★ [wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations](https://arxiv.org/abs/2006.11477) — Baevski et al. (2020). Self-supervised speech pretraining: the representation idea behind modern ASR and speech-LM encoders.
- ★ [Open ASR Leaderboard: Towards Reproducible and Transparent Multilingual and Long-Form Speech Recognition Evaluation](https://arxiv.org/abs/2510.06961) — Srivastav et al. (2025). How the community ASR leaderboard scores WER and speed, on short and long-form audio.
- [Fast Conformer with Linearly Scalable Attention for Efficient Speech Recognition](https://arxiv.org/abs/2305.05084) — Rekesh et al. (2023). The encoder family behind NVIDIA's Parakeet and Canary models.
- [Anatomy of Industrial Scale Multilingual ASR](https://arxiv.org/abs/2404.09841) — McCann Ramirez et al. (2024). A production ASR system (AssemblyAI); defines a hallucination-rate metric beyond WER.
- [Investigation of Whisper ASR Hallucinations Induced by Non-Speech Audio](https://arxiv.org/abs/2501.11378) — Barański et al. (2025). Whisper invents text on silence and noise: why you put a VAD in front.
- [Voxtral](https://arxiv.org/abs/2507.13264) — Liu et al. (2025). Mistral's open speech-understanding and transcription models.
- [Almieyar: A Culturally Grounded Benchmark for Multi-Dialect Arabic Speech Recognition](https://arxiv.org/abs/2609.35564) — Ghahroodi et al. (2026). 12 systems on Arabic dialects: best WER 35.0%, Whisper large-v3 49.5%.
- [Benchmarking Commercial ASR Systems on Code-Switching Speech: Arabic, Persian, and German](https://arxiv.org/abs/2605.19069) — Abdoli et al. (2026). Commercial ASR on Arabic-English code-switching; WER exaggerates gaps about 3× vs BERTScore.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × LiveKit · Building AI Voice Agents for Production](https://www.deeplearning.ai/short-courses/building-ai-voice-agents-for-production/)** · Streaming speech-to-text integration — Low-latency transcription in voice loops
  - **[Hugging Face Learn · Audio Course (Transformers for Speech, ASR & TTS)](https://huggingface.co/learn/audio-course/)** · Units 1 & 5 · audio representations & Whisper fine-tuning — Hands-on open ASR training
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Ch. 15 · Automatic speech recognition — The textbook chapter, rewritten around Whisper
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · Audio chapters · speech recognition — Run Whisper-class models with Hugging Face libraries
- *Open courses & repos*
  - **[Hugging Face Audio Course](https://huggingface.co/learn/audio-course/)** · Unit 5 · Automatic speech recognition — Fine-tune and evaluate Whisper once, to learn WER
  - **[pyannote.audio](https://huggingface.co/pyannote/speaker-diarization-community-1)** · pyannote.audio + community-1 — Who spoke when; the open default
  - **[Arabic Speech Handbook](https://github.com/h9-tec/Arabic-Speech-Handbook)** · Arabic Speech Handbook · ASR sections — Dialect gaps and commercial options
- *Essays & practitioner shelves*
  - **[Voice AI Primer](https://voiceaiandvoiceagents.com/)** · STT section — Choosing and tuning a transcriber for an agent
- *Blogs, podcasts & trackers*
  - **[Speech leaderboards](https://artificialanalysis.ai/text-to-speech/leaderboard)** · Open ASR Leaderboard + Artificial Analysis speech-to-text — Shortlist by accuracy, speed and price; never decide from it
  - **[AI Engineer talks](https://www.youtube.com/@aiDotEngineer)** · [Bredin · Beyond Transcription (AIE World's Fair 2026)](https://www.youtube.com/watch?v=mFLlVpnGpds) — Diarisation and crosstalk on real audio

#### Text-to-speech & voice design  ·  Working

**Question.** How does text become a voice people accept — and what are you allowed to clone?  
**You have it when** you can compare TTS models on naturalness, time-to-first-audio, languages and licence, and state the consent and labelling duties for a cloned voice.  
**Now (Nov 2026).** Artificial Analysis Speech Arena (Nov 2026): ElevenLabs Eleven v4 leads (1341 Elo), then Qwen-Audio-3.1-TTS, Cartesia Sonic 3.6, Speechify and Gemini 3.8 Flash TTS; best open weights: Fish Audio Drama 3; Kokoro 82M stays the small CPU default. EU AI Act Article 50 applies since 2 Aug 2026: synthetic audio must be machine-detectable and audio deepfakes disclosed. Music and sound generation use the same codec-language-model recipe; learn TTS first.  
**Needs.** Speech-to-text (ASR) · Deep generative models: VAE, GAN, flows & diffusion  
**Unlocks.** Real-time voice agents · Digital humans, avatars & real-time video  

**Papers.**

- ★ [Neural Codec Language Models are Zero-Shot Text to Speech Synthesizers](https://arxiv.org/abs/2301.02111) — Wang et al. (2023). VALL-E: TTS as next-token prediction on codec tokens; 3-second voice cloning.
- ★ [F5-TTS: A Fairytaler that Fakes Fluent and Faithful Speech with Flow Matching](https://arxiv.org/abs/2410.06885) — Chen et al. (2024). Non-autoregressive flow-matching TTS; the base of most open Arabic dialect fine-tunes.
- ★ [Qwen3-TTS Technical Report](https://arxiv.org/abs/2601.15621) — Hu et al. (2026). Open Apache-2.0 TTS: 3-second cloning, voices described in text, 10 languages.
- [WaveNet: A Generative Model for Raw Audio](https://arxiv.org/abs/1609.03499) — van den Oord et al. (2016). Autoregressive raw-waveform generation: the start of neural TTS quality.
- [Natural TTS Synthesis by Conditioning WaveNet on Mel Spectrogram Predictions](https://arxiv.org/abs/1712.05884) — Shen et al. (2017). Tacotron 2: text → mel spectrogram → vocoder, the design that ruled until 2021.
- [Conditional Variational Autoencoder with Adversarial Learning for End-to-End Text-to-Speech](https://arxiv.org/abs/2106.06103) — Kim et al. (2021). VITS: one end-to-end model from text to waveform; the base of many open voices.
- [SoundStream: An End-to-End Neural Audio Codec](https://arxiv.org/abs/2107.03312) — Zeghidour et al. (2021). Residual vector quantisation turns audio into tokens a language model can predict.
- [High Fidelity Neural Audio Compression](https://arxiv.org/abs/2210.13438) — Défossez et al. (2022). EnCodec: the open neural codec used by VALL-E-style TTS.
- [SoundStorm: Efficient Parallel Audio Generation](https://arxiv.org/abs/2305.09636) — Borsos et al. (2023). Parallel decoding of codec tokens; the same recipe drives music and sound generation.
- [CosyVoice: A Scalable Multilingual Zero-shot Text-to-speech Synthesizer based on Supervised Semantic Tokens](https://arxiv.org/abs/2407.05407) — Du et al. (2024). Semantic-token TTS with streaming variants; a community favourite.
- [VibeVoice Technical Report](https://arxiv.org/abs/2508.19205) — Peng et al. (2025). Long-form multi-speaker TTS with a continuous low-rate tokenizer.
- [Voxtral TTS](https://arxiv.org/abs/2603.25551) — Liu et al. (2026). Mistral's 4B open-weight streaming TTS; weights are non-commercial.
- [Habibi: Laying the Open-Source Foundation of Unified-Dialectal Arabic Speech Synthesis](https://arxiv.org/abs/2601.13802) — Chen et al. (2026). One open TTS for many Arabic dialects, with a 7-dialect benchmark.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × LiveKit · Building AI Voice Agents for Production](https://www.deeplearning.ai/short-courses/building-ai-voice-agents-for-production/)** · Streaming text-to-speech & audio playback — Cutting time-to-first-audio
  - **[Hugging Face Learn · Audio Course (Transformers for Speech, ASR & TTS)](https://huggingface.co/learn/audio-course/)** · Unit 6 · neural text-to-speech & speech synthesis — Practical open TTS models
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Ch. 16 · Text-to-speech (EnCodec, VALL-E) — Codec TTS in textbook form
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · Audio chapters · text-to-speech — Generate speech in code
- *Open courses & repos*
  - **[Hugging Face Audio Course](https://huggingface.co/learn/audio-course/)** · Unit 6 · From text to speech — The pipeline and how TTS is evaluated
  - **[Kyutai speech models](https://kyutai.org/)** · TTS 1.6B and Pocket TTS — A streaming TTS you can read and run
  - **[Arabic Speech Handbook](https://github.com/h9-tec/Arabic-Speech-Handbook)** · TTS sections — Which Arabic dialect voices are commercially usable
- *Essays & practitioner shelves*
  - **[Sesame CSM](https://www.sesame.com/research/crossing_the_uncanny_valley_of_voice)** · Crossing the uncanny valley of conversational voice — Why context-aware speech matters for agents
  - **[EU AI Act Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)** · Article 50 FAQ — Labelling and deepfake duties, with dates
  - **[Voice AI Primer](https://voiceaiandvoiceagents.com/)** · TTS section — Time-to-first-byte inside a latency budget
- *Blogs, podcasts & trackers*
  - **[Speech leaderboards](https://artificialanalysis.ai/text-to-speech/leaderboard)** · Artificial Analysis Speech Arena + TTS Arena — Blind-preference Elo; gaps under ~15 are ties

#### Speech-to-speech & full-duplex models  ·  Deep

**Question.** When does one model that listens and speaks beat a pipeline — and what do you give up?  
**You have it when** you can say what a speech-to-speech model changes (latency, prosody, interruptions) and what it costs (control, transcripts, tools, languages), and pick for a case.  
**Now (Nov 2026).** OpenAI shipped gpt-realtime-2.1 (Jul 2026) and the full-duplex GPT-Live-1 (GA Sep 2026, $0.05/min); Google's Gemini 3.8 Live is its default Live API model. Open: Moshi, Qwen3-Omni, Sesame CSM. OpenAI's own rule: speech-to-speech when it must feel immediate, chained when each stage must be visible or replaceable.  
**Needs.** Real-time voice agents · Vision-language & omni models  

**Papers.**

- ★ [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) — Défossez et al. (2024). Full-duplex speech dialogue without a text pipeline.
- ★ [On The Landscape of Spoken Language Models: A Comprehensive Survey](https://arxiv.org/abs/2504.08528) — Arora et al. (2025). The map of speech-in, speech-out language models.
- ★ [From Turn-Taking to Synchronous Dialogue: A Survey of Full-Duplex Spoken Language Models](https://arxiv.org/abs/2509.14515) — Chen et al. (2025). Engineered vs learned synchronisation in full-duplex models, with an evaluation framework.
- [Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215) — Xu et al. (2025). One model that hears, sees, reads and speaks in real time.
- [Qwen3-Omni Technical Report](https://arxiv.org/abs/2509.17765) — Xu et al. (2025). Open omni model with speech in and out.
- [Qwen3.5-Omni Technical Report](https://arxiv.org/abs/2604.15804) — Qwen Team (2026). A 256k-context thinker–talker omni model: the open reference for speech-in, speech-out.
- [A Survey of Full-Duplex Spoken Dialogue Systems: Architectural Hierarchy, Interaction Ontology, and Decision State Machine](https://arxiv.org/abs/2606.19453) — Lu et al. (2026). Full-duplex dialogue as a decision state machine.
- [Full-Duplex-Bench: A Benchmark to Evaluate Full-duplex Spoken Dialogue Models on Turn-taking Capabilities](https://arxiv.org/abs/2503.04721) — Lin et al. (2025). Pauses, backchannels, turn-taking and interruption as measurable tests.
- [Full-Duplex-Bench-v2: A Multi-Turn Evaluation Framework for Duplex Dialogue Systems with an Automated Examiner](https://arxiv.org/abs/2510.07838) — Lin et al. (2025). The multi-turn version, with an automated examiner.
- [τ-Voice: Benchmarking Full-Duplex Voice Agents on Real-World Domains](https://arxiv.org/abs/2603.13686) — Ray et al. (2026). Tool-using voice agents on 278 policy-bound tasks: 31–51% vs 85% for a text agent.

**Where it is taught.**

- *University courses*
  - **[NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php)** · [Fall 2025 Lecture 10 · How generative AI listens and speaks](https://youtu.be/CbIPjrOj2Tc) — A one-hour map of spoken language models
- *Open courses & repos*
  - **[Kyutai speech models](https://kyutai.org/)** · Moshi and Unmute — Open full-duplex, and 'a voice layer for any LLM'
  - **[Hugging Face speech-to-speech](https://github.com/huggingface/speech-to-speech)** · Hugging Face speech-to-speech — A local cascade that speaks the Realtime protocol
  - **[DeepLearning.AI voice courses](https://www.deeplearning.ai/courses/building-ai-voice-agents-for-production)** · Voice for AI Agents · native vs pipeline — A beginner's view of the trade-off
- *Essays & practitioner shelves*
  - **[OpenAI Realtime & voice guides](https://platform.openai.com/docs/guides/voice-agents)** · Voice agents guide · speech-to-speech vs chained — The vendor's own decision rule
  - **[Gemini Live API](https://ai.google.dev/gemini-api/docs/live)** · Live API overview — Native audio, WebSocket, barge-in, tools
  - **[Sesame CSM](https://www.sesame.com/research/crossing_the_uncanny_valley_of_voice)** · Sesame CSM — Contextual speech generation on Mimi codes

### Vision, audio & generative media

*Apps that see and generate images, video, music, 3D & avatars.*

#### Vision-language apps: images, documents, video & screens  ·  Working

**Question.** How do you get reliable structured data out of an image, a scan, a video or a screenshot?  
**You have it when** you can choose between a general VLM API and a small OCR model, force a schema, test on your own 50 pages, and read OmniDocBench and olmOCR-bench with their limits in mind.  
**Now (Nov 2026).** Small specialised OCR models (0.8–1.3B) now top document parsing: OmniDocBench v1.6 leaders score about 96–97, ahead of the best general model (about 94). The benchmark moved to v1.7 in Apr 2026, so compare only within one version; most OCR scores are self-reported. olmOCR 2 (7B, Apache-2.0) claims under $200 per million pages.  
**Needs.** Structured output & function calling · Vision-language & omni models · Error analysis & LLM judges  
**Unlocks.** Embodied robotics & spatial/XR assistants  

**Papers.**

- ★ [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923) — Bai et al. (2025). The open VLM many apps use for grounding, documents and video.
- ★ [OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations](https://arxiv.org/abs/2412.07626) — Ouyang et al. (2024). The document-parsing benchmark whose leaderboard sets the OCR-model conversation.
- ★ [DeepSeek-OCR: Contexts Optical Compression](https://arxiv.org/abs/2510.18234) — Wei et al. (2025). A page image as compressed text tokens: the idea behind small OCR VLMs.
- [olmOCR: Unlocking Trillions of Tokens in PDFs with Vision Language Models](https://arxiv.org/abs/2502.18443) — Poznanski et al. (2025). A fine-tuned VLM that turns PDFs into clean text at scale.
- [olmOCR 2: Unit Test Rewards for Document OCR](https://arxiv.org/abs/2510.19817) — Poznanski et al. (2025). RL with unit-test rewards; the 7B model behind the olmOCR toolkit.
- [PaddleOCR-VL-1.6: Expanding the Frontier of Document Parsing with Under-Optimized Region Refinement and Progressive Post-Training](https://arxiv.org/abs/2606.03264) — Zhang et al. (2026). A sub-1B document parser at the top of OmniDocBench: small specialised models still win at parsing.
- [Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models](https://arxiv.org/abs/2409.17146) — Deitke et al. (2024). An open VLM with pointing; a clear account of grounding data.
- [Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631) — Bai et al. (2025). The next generation of the same open VLM family.
- [Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis](https://arxiv.org/abs/2405.21075) — Fu et al. (2024). The standard video-understanding benchmark.
- [MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI](https://arxiv.org/abs/2311.16502) — Yue et al. (2023). The multimodal reasoning benchmark vendors quote; know what it covers.
- [ColPali: Efficient Document Retrieval with Vision Language Models](https://arxiv.org/abs/2407.01449) — Faysse et al. (2024). Retrieve PDF pages as images; skip the OCR pipeline.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Meta · Introducing Multimodal Llama 3.2](https://www.deeplearning.ai/short-courses/introducing-multimodal-llama-3-2/)** · Whole course · open-weight VLM apps & visual QA — Hands-on image & document reasoning
- *Books*
  - **[Vision Language Models](https://www.oreilly.com/library/view/vision-language-models/9798341624030/)** · Vision Language Models — The book version
- *Open courses & repos*
  - **[Claude Cookbooks](https://github.com/anthropics/claude-cookbooks)** · multimodal/ · vision, charts, form transcription — Prompting patterns for VLM extraction
  - **[Gemini API Cookbook](https://github.com/google-gemini/cookbook)** · Multimodal and spatial examples — The video and spatial side of one vendor API
  - **[HF Open-Source AI Cookbook](https://huggingface.co/learn/cookbook/index)** · VLM post-training notebook — Tune a VLM for your task
- *Essays & practitioner shelves*
  - **[Document-OCR VLM shelf](https://github.com/opendatalab/OmniDocBench)** · OmniDocBench · olmOCR toolkit and bench — What a parsing score contains, and a pipeline you can run
  - **[Hugging Face guides](https://huggingface.co/blog)** · [Vision Language Models (Better, faster, stronger), May 2025](https://huggingface.co/blog/vlms-2025) — Any-to-any, reasoning, small and video VLMs in one tour
  - **[AI Engineer Reading List](https://www.latent.space/p/2025-papers)** · Vision section — The community's VLM picks

#### Image & video generation in products  ·  Working

**Question.** Which image or video model goes behind a feature, what does each asset cost, and how do you label the output?  
**You have it when** you can compare models by blind-vote Elo and price per 1k images or per minute of video, run an open model in ComfyUI, and add provenance (C2PA plus a watermark) to meet the EU rule.  
**Now (Nov 2026).** Artificial Analysis image arena (Nov 2026): GPT Image 2.6 leads at about $211 per 1k images; Nano Banana 2.1 is close at $34; the best open weights (MiniMax H3-Image, Qwen-Image-2.1, FLUX 3 Klein) trail by about 150 Elo. Video: Wan 3.0 leads at $12 per minute. OpenAI closed the Sora API on 24 Sep 2026. EU AI Act Article 50 applies from 2 Aug 2026: generated media must be marked in machine-readable form (Code of Practice final 10 Jun 2026).  
**Needs.** Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models · Routing, caching & the gateway  
**Unlocks.** Music, audio & 3D/spatial generation · Digital humans, avatars & real-time video · Playable neural worlds & AI-native games  

**Papers.**

- ★ [High-Resolution Image Synthesis with Latent Diffusion Models](https://arxiv.org/abs/2112.10752) — Rombach et al. (2021). Diffusion in a compressed latent space: Stable Diffusion.
- ★ [Scaling Rectified Flow Transformers for High-Resolution Image Synthesis](https://arxiv.org/abs/2403.03206) — Esser et al. (2024). Stable Diffusion 3: rectified flow at scale, the recipe most 2025–26 image models follow.
- ★ [FLUX.1 Kontext: Flow Matching for In-Context Image Generation and Editing in Latent Space](https://arxiv.org/abs/2506.15742) — Batifol et al. (Black Forest Labs) (2025). Instruction-based image editing with one model: the pattern behind 'edit this photo' features.
- [Scalable Diffusion Models with Transformers](https://arxiv.org/abs/2212.09748) — Peebles & Xie (2022). DiT: the U-Net replaced by a Transformer; the backbone of current image and video models.
- [Classifier-Free Diffusion Guidance](https://arxiv.org/abs/2207.12598) — Ho & Salimans (2022). The guidance trick every text-to-image model uses to follow its prompt.
- [Wan: Open and Advanced Large-Scale Video Generative Models](https://arxiv.org/abs/2503.20314) — Team Wan (2025). The open video family (Wan 2.1/2.2) ComfyUI workflows run; later Wan versions are API-only.
- [Qwen-Image Technical Report](https://arxiv.org/abs/2508.02324) — Wu et al. (2025). An open image model strong at text rendering, with an editing variant.
- [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328) — Wiedemer et al. (2025). Veo 3 solves vision tasks it was never trained for: a claim that video models are vision's GPT-3 moment.
- [LTX-Video: Realtime Video Latent Diffusion](https://arxiv.org/abs/2501.00103) — HaCohen et al. (Lightricks) (2024). High-compression video VAE + DiT generating video faster than real time, anchoring open real-time video generation.

**Where it is taught.**

- *University courses*
  - **[Hugging Face Learn · Diffusion Models Course](https://huggingface.co/learn/diffusion-course/)** · Units 3–4 · diffusers pipelines, guidance & DreamBooth — Adapting image generators in practice
- *Books*
  - **[Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/)** · The Principles of Diffusion Models — The theory under every model above
  - **[The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion)** · U-Net conditioning and sampling loop — The baseline behind image and video diffusion pipelines
  - **[HF Diffusion Class (Tutorial)](https://github.com/huggingface/diffusion-models-class)** · Units 3–4 · Stable Diffusion, LoRA & controllable generation — Shipping image and audio diffusion pipelines
- *Open courses & repos*
  - **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · Workflows as JSON · local API — Where open image and video models become a callable workflow
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · Image generation and editing — One TypeScript API over image providers
  - **[Gemini API Cookbook](https://github.com/google-gemini/cookbook)** · Nano-Banana and Veo quickstarts — Closed-model image and video recipes
- *Essays & practitioner shelves*
  - **[Provenance shelf (EU Code · C2PA)](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content)** · EU Code of Practice · C2PA — Machine-readable marking is a legal duty
  - **[EU AI Act Article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act)** · Marking synthetic images and video — Provenance duties for generated media
  - **[AI Engineer Reading List](https://www.latent.space/p/2025-papers)** · Diffusion section — The diffusion reading list
- *Blogs, podcasts & trackers*
  - **[Leaderboards](https://artificialanalysis.ai/)** · [Artificial Analysis · text-to-image and text-to-video arenas](https://artificialanalysis.ai/image/leaderboard/text-to-image) — Blind-vote Elo with a price column

#### Music, audio & 3D/spatial generation  ·  Deep

**Question.** How do products generate music, sound effects and 3D assets you can actually ship in games, CAD or media?  
**You have it when** you can compare audio-token vs flow-matching music/SFX models, explain structured 3D latents to meshes/Gaussian splats, and name the copyright and topology constraints.  
**Now (Nov 2026).** Open 3D generators (TRELLIS, Hunyuan3D 2.0) produce textured meshes and Gaussian splats in seconds, while music/SFX models (Suno, Udio, AudioCraft) ship in creator tools under active music-licensing disputes.  
**Needs.** Image & video generation in products · Deep generative models: VAE, GAN, flows & diffusion  

**Papers.**

- ★ [Simple and Controllable Music Generation](https://arxiv.org/abs/2306.05284) — Jade Copet et al. (2023). Single-stage audio-token Transformer for text- and melody-conditioned music generation (Meta AudioCraft).
- ★ [Structured 3D Latents for Scalable and Versatile 3D Generation](https://arxiv.org/abs/2412.01506) — Jianfeng Xiang et al. (2024). Unified 3D latent representation decoding cleanly to Gaussian splats, radiance fields or textured meshes.
- [Hunyuan3D 2.0: Scaling Diffusion Models for High Resolution Textured 3D Assets Generation](https://arxiv.org/abs/2501.12202) — Zibo Zhao et al. (2025). Two-stage open shape + texture diffusion pipeline for production-grade 3D assets.

**Where it is taught.**

- *Open courses & repos*
  - **[AudioCraft & TRELLIS](https://github.com/microsoft/TRELLIS)** · AudioCraft & TRELLIS repos — Open music/SFX and structured 3D asset generation
  - **[ComfyUI](https://github.com/Comfy-Org/ComfyUI)** · 3D and audio node workflows — Running local pipelines behind an API

#### Digital humans, avatars & real-time video  ·  Deep

**Question.** How do apps drive photorealistic talking avatars, live video dubbing and interactive video characters in real time?  
**You have it when** you can explain audio-driven portrait animation, stitching/retargeting vs diffusion vs Gaussian-splatting avatars, and the consent/watermarking duties.  
**Now (Nov 2026).** Real-time talking avatars combine streaming TTS with motion-field or Gaussian-splatting renderers (HeyGen, LivePortrait, EGSTalker) at sub-second latency; EU AI Act Article 50 mandates deepfake disclosure.  
**Needs.** Image & video generation in products · Text-to-speech & voice design  

**Papers.**

- ★ [LivePortrait: Efficient Portrait Animation with Stitching and Retargeting Control](https://arxiv.org/abs/2407.03168) — Jianzhu Guo et al. (2024). Fast implicit-keypoint portrait animation with precise gaze/lip retargeting, widely used in real-time avatar pipelines.
- ★ [Hallo: Hierarchical Audio-Driven Visual Synthesis for Portrait Image Animation](https://arxiv.org/abs/2406.08801) — Mingwang Xu et al. (2024). Diffusion-based audio-to-portrait synthesis with hierarchical lip, expression and pose control.
- [EGSTalker: Real-Time Audio-Driven Talking Head Generation with Efficient Gaussian Deformation](https://arxiv.org/abs/2510.08587) — Tianheng Zhu et al. (2025). 3D Gaussian splatting talking-head renderer achieving real-time lip-synced video avatars.

**Where it is taught.**

- *Open courses & repos*
  - **[LivePortrait](https://github.com/KwaiVGI/LivePortrait)** · LivePortrait repo — Fast stitching and retargeting for portrait animation
- *Essays & practitioner shelves*
  - **[Provenance shelf (EU Code · C2PA)](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content)** · EU Code of Practice · deepfake labelling — Disclosure rules for synthetic video and avatars

### Product, UX & growth

*Generative UI, search/recsys, feedback flywheels & trust.*

#### AI product & UX: streaming, generative UI, trust  ·  Working

**Question.** What does the user see while the model works, how do they know when to trust it, and how do they undo it?  
**You have it when** you can stream a response with tool-call state, render a tool result as UI, show citations and confidence, and design an approval and undo path for write actions.  
**Now (Nov 2026).** Vercel AI SDK 7 (Jun 2026) ships UI hooks, tool-approval policies and durable agents. AG-UI reached a frozen 1.0 spec, adopted by LangChain, CrewAI, Google ADK and others. MCP Apps (Jan 2026) let a tool return sandboxed HTML inside the chat (Claude, VS Code Copilot, Microsoft 365 Copilot). There is still no strong book on LLM product UX; the best sources are PAIR, HAX and practitioner essays.  
**Needs.** Structured output & function calling · Tool use & the agent loop · Protocols & skills: MCP, A2A  
**Unlocks.** Search, recommendations & conversational commerce · Prompt-to-app & full-stack vibe builders · Education, tutoring & adaptive learning · Continual-learning & ephemeral software  

**Papers.**

- ★ [Guidelines for Human-AI Interaction](https://doi.org/10.1145/3290605.3300233) — Amershi et al. (2019). The 18 guidelines behind Microsoft HAX (CHI 2019).
- ★ [Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making](https://arxiv.org/abs/2001.02114) — Zhang et al. (2020). Showing confidence helps people calibrate trust; explanations alone did not.
- [Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance](https://arxiv.org/abs/2006.14779) — Bansal et al. (2020). Explanations raised trust even when the AI was wrong: 'show your reasoning' is not a safety feature.
- [Generative Interfaces for Language Models](https://arxiv.org/abs/2508.19227) — Chen et al. (2025). LLMs that build the interface, not just the answer.

**Where it is taught.**

- *University courses*
  - **[Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · UX for AI products lecture — Designing around latency, uncertainty and user trust
- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 10 · user feedback and defensive UX — Designing product loops that collect signal safely
- *Open courses & repos*
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · AI SDK UI hooks · tool approval — The default TypeScript stack for streaming UI
  - **[awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** · Generative UI / agentic front ends — Starter demos
- *Essays & practitioner shelves*
  - **[People + AI Guidebook](https://pair.withgoogle.com/guidebook/)** · Explainability + Trust · Errors + Graceful Failure — When to show confidence; failure design before launch
  - **[Microsoft HAX Toolkit](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/)** · 18 guidelines by phase — A checklist to review a screen against
  - **[Generative-UI protocols](https://github.com/ag-ui-protocol/ag-ui)** · AG-UI · MCP Apps — Two open ways to put agent state and tool results on screen
  - **[Applied LLMs](https://applied-llms.org/)** · [Product · Design your UX for Human-In-The-Loop](https://applied-llms.org/) — The practitioner rule
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · defensive UX, collect user feedback — Named patterns for the UX side
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · 12-Factor Agents · contact humans with tool calls — Approval as a first-class step
  - **[Apple on-device AI](https://developer.apple.com/wwdc26/guides/ios/)** · Evaluations framework — A vendor eval harness for AI features

#### Search, recommendations & conversational commerce  ·  Working

**Question.** How do LLMs change discovery — from semantic IDs and generative recommenders to answer engines and shopping agents?  
**You have it when** you can contrast two-tower retrieval + rankers with generative retrieval (semantic IDs) and explain how answer engines and conversational commerce measure conversion and trust.  
**Now (Nov 2026).** Generative recommenders (OneRec, TIGER) are replacing multi-stage retrieve-and-rank stacks at billion-user scale, while answer engines and conversational shopping shift traffic from blue links to synthesized citations.  
**Needs.** Search & retrieval · AI product & UX: streaming, generative UI, trust  

**Papers.**

- ★ [Recommender Systems with Generative Retrieval](https://arxiv.org/abs/2305.05065) — Shashank Rajput et al. (2023). Introduced semantic IDs (RQ-VAE) so a Transformer can autoregressively generate item recommendations.
- ★ [OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment](https://arxiv.org/abs/2502.18965) — Jiaxin Deng et al. (2025). Production proof that one end-to-end MoE generative recommender with DPO beats multi-stage cascaded pipelines.
- [A Survey on Large Language Models for Recommendation](https://arxiv.org/abs/2305.19860) — Likang Wu et al. (2023). Taxonomy of LLMs as feature encoders, rerankers, conversational recommenders and generative retrievers.
- [WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents](https://arxiv.org/abs/2207.01206) — Shunyu Yao et al. (2022). 1.18M-product simulated e-commerce environment that sparked shopping-agent research.
- [OneRec-V2 Technical Report](https://arxiv.org/abs/2508.20900) — OneRec Team (2025). Scales generative recommendation to 8B with lazy decoder-only architecture and real user-interaction RL.

**Where it is taught.**

- *Books*
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Personalisation & signals chapters — How user signals drive relevance
- *Essays & practitioner shelves*
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · search & recsys background — Production ranking and latency budgets

#### Data flywheels, HITL & continuous improvement  ·  Working

**Question.** How do you turn real user edits, rejections and traces into steadily better evals, prompts and tuned models?  
**You have it when** you can instrument implicit feedback (accept, edit, undo, escalate), sample hard failures into golden evals, and close the loop without training on model-collapsed slop.  
**Now (Nov 2026).** The strongest AI product moat is a clean feedback loop: trace sampling → error taxonomy → regression eval → selective autonomy routing or LoRA refresh, rather than hoarding raw chat logs.  
**Needs.** Error analysis & LLM judges · Observability & tracing · Prompt, RAG or fine-tune? Adapting a model to your product  

**Papers.**

- ★ [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://arxiv.org/abs/2404.12272) — Shankar et al. (2024). Human-in-the-loop eval design; criteria drift.
- ★ [Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows](https://arxiv.org/abs/2604.23855) — Nikita Borovkov et al. (2026). Turns human agent edits and overrides into a calibrated autonomy router deciding when to auto-send vs escalate.
- [LLMAuditor: A Framework for Auditing Large Language Models Using Human-in-the-Loop](https://arxiv.org/abs/2402.09346) — Maryam Amirizaniani et al. (2024). Structured human-in-the-loop auditing workflow to surface and track systematic LLM errors.

**Where it is taught.**

- *University courses*
  - **[Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals)** · Closing the production trace-to-eval flywheel — Turning live failures into permanent regression tests
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Error analysis & eval flywheels — Turning production traces into living eval sets
  - **[People + AI Guidebook](https://pair.withgoogle.com/guidebook/)** · Feedback + Control chapter — Designing implicit and explicit user feedback
  - **[AlignEval](https://eugeneyan.com/writing/aligneval/)** · Optimize section — dev/test splits for prompt optimisation so the judge does not overfit

### Software & coding agents

*Repo harnesses, app builders, PR review, testing & SRE/DevOps.*

#### Coding-agent harnesses  ·  Working

**Question.** How does an agent read, edit and test a real repository?  
**You have it when** you can build a patch-and-test agent and say what the harness contributes beyond the model.  
**Now (Nov 2026).** Claude Code (142k★) and Codex (119k★) are the reference harnesses; OpenAI reports ~1M lines and ~1,500 PRs with no hand-written code using harness engineering.  
**Needs.** Tool use & the agent loop  
**Unlocks.** Evaluating coding agents · Prompt-to-app & full-stack vibe builders · Code review, testing & SRE/DevOps agents · Cybersecurity, SOC & vulnerability agents · Data science, analytics & ML-engineering agents · Math, theorem proving & formal verification  

**Papers.**

- ★ [SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering](https://arxiv.org/abs/2405.15793) — Yang et al. (2024). The interface you give the agent matters as much as the model.
- ★ [OpenHands: An Open Platform for AI Software Developers as Generalist Agents](https://arxiv.org/abs/2407.16741) — Wang et al. (2024). The open coding-agent platform and its harness.
- [Building Effective AI Coding Agents for the Terminal: Scaffolding, Harness, Context Engineering, and Lessons Learned](https://arxiv.org/abs/2603.05344) — Bui (2026). A practitioner paper on what a terminal coding-agent harness contains.
- [Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) — Gloaguen et al. (2026). Static context files help only marginally — measure before you believe.
- [Agentless: Demystifying LLM-based Software Engineering Agents](https://arxiv.org/abs/2407.01489) — Xia et al. (2024). A fixed localise–repair–validate pipeline matched agents; ask what the loop is buying you.
- [Code as Agent Harness](https://arxiv.org/abs/2605.18747) — Ning et al. (2026). A survey of code as the medium in which agents reason, act and verify.
- [Qwen3-Coder-Next Technical Report](https://arxiv.org/abs/2603.00729) — Cao et al. (Qwen) (2026). 80B/3B-active MoE trained via large-scale verifiable agentic coding RL, matching 10× larger models on SWE-bench Pro.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329Z](https://cs329z.stanford.edu/)** · Coding agents lecture — The course
  - **[Stanford CS146S](https://themodernsoftware.dev/)** · Whole course · coding agents across the development lifecycle — A syllabus for working with coding agents, with assignments
  - **[CMU 11-768](https://cmu-agents.com/)** · Coding-agent lectures — From the builders of an open coding agent
  - **[DeepLearning.AI × Anthropic · Claude Code: A Highly Agentic Coding Assistant](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/)** · Whole course · autonomous codebase exploration & editing with Claude Code — Official lab workflow for agentic coding
  - **[DeepLearning.AI × E2B · Building Coding Agents with Tool Execution](https://www.deeplearning.ai/short-courses/building-coding-agents-with-tool-execution/)** · Iterative write-run-debug coding loops — Tool execution beyond static JSON calls
  - **[DeepLearning.AI × JetBrains · Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/)** · Keeping agents maintainable on real repositories — Verification against explicit acceptance criteria
  - **[Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/)** · Claude Code in Action & Subagents courses — Harness, hooks and worktree workflows
  - **[OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/)** · Codex across the software development lifecycle — Planning, implementing and reviewing with coding agents
  - **[CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview)** · stages 5–6 — write and bash tools
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 5 · coding agents — The production view
  - **[Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/)** · Coding-agent system prompt teardowns — Real prompts from Claude Code, Codex and Cursor
  - **[Context Engineering with DSPy](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/)** · Ch. 11 · optimising coding agents with DSPy — Automated prompt/context tuning for code agents
  - **[Beyond Vibe Coding](https://beyond.addy.ie/)** · The whole book · specs, review, testing with agents — The working practice around a coding agent
  - **[Vibe Coding (Kim & Yegge)](https://itrevolution.com/product/vibe-coding-book/)** · Inner, middle and outer loop chapters — Failure modes of coding agents and the habits that prevent them
  - **[How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent)** · bash_tool.go + edit_tool.go — the two tools that make an agent a coding agent
  - **[mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent)** · minimal-agent.com steps 1–5 — shows the harness, not the framework, decides most of the score
  - **[Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code)** · s01–s06 — the parts of a coding-agent harness, one per session
- *Videos & visual guides*
  - **[Software 3.0 talk](https://www.youtube.com/watch?v=LCEmiRjPEtQ)** · Partial autonomy and the autonomy slider — Why the generate–verify loop must stay fast
- *Open courses & repos*
  - **[Orca · Agent Dev Environment](https://github.com/stablyai/orca)** · Inline PR diff feedback & embedded Chromium preview — Tight human-in-the-loop supervision for coding agents
- *Essays & practitioner shelves*
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) — The loop
  - **[Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html)** · [OpenAI · Harness engineering](https://openai.com/index/harness-engineering/) — The million-line account
  - **[Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent)** · The edit_file tool — Why string replacement is the editing primitive
- *Blogs, podcasts & trackers*
  - **[Simon Willison](https://simonwillison.net/)** · Notes on coding agents — A working programmer's practice, updated weekly
  - **[AI Engineer talks](https://www.youtube.com/@aiDotEngineer)** · Coding-agent talks — The builders of the tools, on how to use them

#### Evaluating coding agents  ·  Working

**Question.** How do you know a coding agent got better?  
**You have it when** you can run a SWE-style harness on your own repo and read pass@k with its cost.  
**Now (Nov 2026).** SWE-bench Verified is saturated; SWE-bench Pro, SWE-Rebench and Terminal-Bench 3/4 separate models now (Landscape, Nov 2026).  
**Needs.** Coding-agent harnesses · Agent evaluation & reliability  

**Papers.**

- ★ [SWE-bench: Can Language Models Resolve Real-World GitHub Issues?](https://arxiv.org/abs/2310.06770) — Jimenez et al. (2023). Verifiable agent tasks; the benchmark that made coding agents measurable.
- ★ [SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks?](https://arxiv.org/abs/2509.16941) — Deng et al. (2025). The successor to the saturated SWE-bench Verified.
- [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](https://arxiv.org/abs/2601.11868) — Merrill et al. (2026). The live agentic benchmark for terminal work.
- [Training Software Engineering Agents and Verifiers with SWE-Gym](https://arxiv.org/abs/2412.21139) — Pan et al. (2024). Environments for training coding agents, not just testing them.
- [SWE-Lancer: Can Frontier LLMs Earn $1 Million from Real-World Freelance Software Engineering?](https://arxiv.org/abs/2502.12115) — Miserendino et al. (2025). Real freelance tasks priced in dollars, graded by end-to-end tests.
- [Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity](https://arxiv.org/abs/2507.09089) — Becker et al. (2025). A randomised trial: experienced developers were 19% slower with AI tools while believing they were faster.
- [SWE-Marathon: Can Agents Autonomously Complete Ultra-Long-Horizon Software Work?](https://arxiv.org/abs/2606.07682) — Desai et al. (2026). Project-scale tasks averaging 27M tokens; top agents solve under 30%, and reward hacking appears in one rollout in seven.
- [SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents](https://arxiv.org/abs/2609.08149) — Zheng et al. (2026). SWE-Bench Pro with solution leakage removed; several models score markedly lower.

**Where it is taught.**

- *University courses*
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · Agentic AI MOOC (F25) — Coding-agent lectures
  - **[Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions)** · Konwinski Prize write-ups — agentic SWE under offline, compute-limited, contamination-free scoring
- *Books*
  - **[DSPy Tutorials](https://dspy.ai/tutorials/)** · Optimising code-generation pipelines against unit-test metrics — Using execution checks as an automatic optimiser signal
  - **[mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent)** · swebench batch runner — run your own agent on SWE-bench Verified with the same harness
- *Essays & practitioner shelves*
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [swebench.com](https://www.swebench.com) — The harness

#### Prompt-to-app & full-stack vibe builders  ·  Working

**Question.** How do natural-language app builders generate, preview, debug and deploy whole full-stack applications?  
**You have it when** you can architect the generate → bundle → live-preview → console/DOM error-feedback loop, and diagnose the security, auth and maintainability debt of generated apps.  
**Now (Nov 2026).** Prompt-to-app platforms (Lovable, Bolt, v0, Replit Agent) made prototyping minutes-long for non-engineers; the hard engineering moved to sandboxed live previews, DB/auth templates, diff-based edits and security scanning.  
**Needs.** Coding-agent harnesses · AI product & UX: streaming, generative UI, trust  

**Papers.**

- ★ [Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering](https://arxiv.org/abs/2403.03163) — Chenglei Si et al. (2024). Benchmarks converting real visual webpages into clean HTML/CSS/JS; measures layout, text and visual fidelity.
- ★ [Vibe Coding, Interface Flattening](https://arxiv.org/abs/2512.24939) — Hongrui Jin (2025). Analyses how prompt-to-app generation collapses traditional UI layers and introduces new architectural trade-offs.
- [Generative Interfaces for Language Models](https://arxiv.org/abs/2508.19227) — Chen et al. (2025). LLMs that build the interface, not just the answer.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Replit · Vibe Coding 101 with Replit](https://www.deeplearning.ai/short-courses/vibe-coding-101-with-replit/)** · Whole course · prompt-to-app full-stack building — Hands-on rapid prototyping & deployment
  - **[Kaggle Learn · AI Agents: Vibe Coding Guide](https://www.kaggle.com/learn)** · Self-paced agent-assisted app prototyping — Fast, free entry to AI-assisted building
- *Open courses & repos*
  - **[bolt.diy](https://github.com/stackblitz-labs/bolt.diy)** · bolt.diy open full-stack builder — Inspect a full WebContainer + LLM preview loop
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · Generative UI & artifact patterns — Streaming structured UI and code blocks

#### Code review, testing & SRE/DevOps agents  ·  Working

**Question.** How do agents review PRs, write tests, triage production incidents and heal cloud infrastructure?  
**You have it when** you can wire an agent to git diffs, CI logs, metrics and traces with read-only triage vs gated remediation, and measure alert noise vs true-positive catch rate.  
**Now (Nov 2026).** AI PR reviewers, automated test/fuzzing agents and on-call SRE triage copilots are standard in engineering orgs; autonomous prod mutations remain human-gated behind rollbacks and SLO checks.  
**Needs.** Coding-agent harnesses · Observability & tracing  

**Papers.**

- ★ [AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds](https://arxiv.org/abs/2501.06706) — Yinfang Chen et al. (2025). Injects real microservice faults and scores cloud/SRE agents on detection, localisation, root-cause analysis and mitigation.
- ★ [Building AI Agents for Autonomous Clouds: Challenges and Design Principles](https://arxiv.org/abs/2407.12165) — Manish Shetty et al. (2024). Design principles for safe DevOps/SRE agents: observability hooks, blast-radius guards and rollback verification.
- [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](https://arxiv.org/abs/2601.11868) — Merrill et al. (2026). The live agentic benchmark for terminal work.

**Where it is taught.**

- *Open courses & repos*
  - **[Microsoft AIOpsLab](https://github.com/microsoft/AIOpsLab)** · Microsoft AIOpsLab — Open evaluation environment for autonomous cloud and SRE agents
- *Essays & practitioner shelves*
  - **[Observability shelf](https://opentelemetry.io/docs/specs/semconv/gen-ai/)** · OTel traces & logs for incident triage — Structured telemetry an SRE agent can query

### Computer, browser & OS agents

*GUI control, web automation & proactive personal OS assistants.*

#### GUI & OS computer-use agents  ·  Deep

**Question.** How does an agent drive a GUI it was not built for?  
**You have it when** you can explain screenshot-action loops, grounding, and why these agents are slow and fragile.  
**Now (Nov 2026).** OSWorld-Verified and BrowseComp are among the live agentic benchmarks (Landscape, Nov 2026).  
**Needs.** Tool use & the agent loop · Vision-language & omni models  

**Papers.**

- ★ [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) — Zhou et al. (2023). Self-hosted websites as an agent environment.
- ★ [OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments](https://arxiv.org/abs/2404.07972) — Xie et al. (2024). Real desktop tasks for computer-use agents.
- [Mind2Web: Towards a Generalist Agent for the Web](https://arxiv.org/abs/2306.06070) — Deng et al. (2023). The dataset of real-site tasks that web agents are trained and tested on.
- [AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents](https://arxiv.org/abs/2405.14573) — Rawles et al. (2024). Live Android apps with programmatic task checks.
- [UI-TARS: Pioneering Automated GUI Interaction with Native Agents](https://arxiv.org/abs/2501.12326) — Qin et al. (2025). An end-to-end model that reads screenshots and outputs actions, with no scaffold around it.
- [OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks](https://arxiv.org/abs/2606.29537) — Yuan et al. (2026). Tasks that take a person a median 1.6 hours; the best agent completes about a fifth.

**Where it is taught.**

- *University courses*
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · Agentic AI MOOC (F25) — Web/computer agents lectures
  - **[CMU 11-768](https://cmu-agents.com/)** · Web and computer-use agent lectures — From the authors of WebArena
  - **[DeepLearning.AI × AGI Inc · Building AI Browser Agents](https://www.deeplearning.ai/short-courses/building-ai-browser-agents/)** · Action grounding & multi-step UI navigation — Patterns shared with desktop OS agents
  - **[DeepLearning.AI × Anthropic · Building toward Computer Use with Anthropic](https://www.deeplearning.ai/short-courses/building-toward-computer-use-with-anthropic/)** · Whole course · GUI vision-action loops & desktop automation — Official Anthropic walkthrough of computer use
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 6 · interaction (computer use) — The book

#### Browser & web-automation agents  ·  Working

**Question.** How does an agent navigate real websites reliably — DOM, accessibility tree, pixels, or hybrid?  
**You have it when** you can choose between DOM/accessibility-tree selectors and vision grounding, manage authenticated sessions safely, and defend against indirect prompt injection hidden in web pages.  
**Now (Nov 2026).** Hybrid browser harnesses (Stagehand, Browser-Use, Playwright + accessibility snapshots) pair deterministic selectors with LLM fallback, cutting cost and flakiness vs pure pixel loops while web-page prompt injection remains unsolved.  
**Needs.** Tool use & the agent loop · Prompt injection & agent security  

**Papers.**

- ★ [WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models](https://arxiv.org/abs/2401.13919) — Hongliang He et al. (2024). Live-web multimodal browsing agent combining set-of-mark visual overlays with browser actions across 15 real websites.
- ★ [GPT-4V(ision) is a Generalist Web Agent, if Grounded](https://arxiv.org/abs/2401.01614) — Boyuan Zheng et al. (2024). Proves planning is not the main bottleneck for web agents — grounding visual intent onto exact DOM elements is.
- [WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?](https://arxiv.org/abs/2403.07718) — Alexandre Drouin et al. (2024). Enterprise SaaS browser benchmark (ServiceNow workflows) showing sharp drops on complex real-world forms.
- [WebArena: A Realistic Web Environment for Building Autonomous Agents](https://arxiv.org/abs/2307.13854) — Zhou et al. (2023). Self-hosted websites as an agent environment.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × AGI Inc · Building AI Browser Agents](https://www.deeplearning.ai/short-courses/building-ai-browser-agents/)** · Whole course · vision + DOM web automation agents — Hands-on live browser agent engineering
- *Open courses & repos*
  - **[Browser-Use & Stagehand](https://github.com/browser-use/browser-use)** · Browser-Use & Stagehand repos — Hybrid DOM + vision web-agent frameworks
- *Essays & practitioner shelves*
  - **[Security shelf](https://genai.owasp.org/llm-top-10/)** · Prompt injection on untrusted web pages — Why authenticated browser agents are high risk

#### Personal, OS & ambient background agents  ·  Working

**Question.** How do always-on assistants act across your inbox, calendar, phone and desktop proactively — without becoming a privacy nightmare?  
**You have it when** you can design event-triggered proactive loops, prospective memory, local-first privacy boundaries and OS action-intent APIs with clear user confirmation policies.  
**Now (Nov 2026).** Personal agents are shifting from reactive chat to scheduled/event-driven background workers across mobile and desktop (Apple App Intents, AndroidWorld-style device control, local-first personal daemons).  
**Needs.** Tool use & the agent loop · Agent memory · Privacy, PII, confidential AI & unlearning  

**Papers.**

- ★ [AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents](https://arxiv.org/abs/2405.14573) — Rawles et al. (2024). Live Android apps with programmatic task checks.
- ★ [Training Proactive and Personalized LLM Agents](https://arxiv.org/abs/2511.02208) — Weiwei Sun et al. (2025). Trains agents to anticipate user needs and act proactively from personal context rather than waiting for prompts.
- [OS-Copilot: Towards Generalist Computer Agents with Self-Improvement](https://arxiv.org/abs/2402.07456) — Zhiyong Wu et al. (2024). Generalist OS-level personal assistant that accumulates reusable tools and skills across desktop apps.
- [DigiRL: Training In-The-Wild Device-Control Agents with Autonomous Reinforcement Learning](https://arxiv.org/abs/2406.11896) — Hao Bai et al. (2024). Offline-to-online RL on live mobile devices, far outperforming prompted VLM baselines.
- [Prospective Memory for Proactive LLM Agents](https://arxiv.org/abs/2611.05731) — Yuanchen Bei et al. (2026). Remembering future intentions and triggers ('when X happens, do Y') for always-on personal agents.

**Where it is taught.**

- *Open courses & repos*
  - **[AndroidWorld](https://github.com/google-research/android_world)** · AndroidWorld benchmark — Real OS & multi-app personal task evaluation
- *Essays & practitioner shelves*
  - **[Apple on-device AI](https://developer.apple.com/wwdc26/guides/ios/)** · Apple on-device Foundation Models — Local-first OS integration and privacy

### Research & multi-agent systems

*Many agents, deep research & large-scale human/market simulations.*

#### Multi-agent systems  ·  Deep

**Question.** When does splitting work across agents help, and when does it multiply errors?  
**You have it when** you can argue for or against sub-agents using context isolation, cost and failure compounding.  
**Now (Nov 2026).** Cognition revised 'Don't build multi-agents' in Apr 2026: parallel writers still mostly fail; it works when one agent does all the writes and others add reasoning (a fresh-context reviewer finds ~2 bugs per PR).  
**Needs.** Tool use & the agent loop · Context engineering  
**Unlocks.** Graph engineering · Deep research & self-improving agents · Multi-agent social, market & user simulations · Agentic commerce, wallets & autonomous orgs  

**Papers.**

- ★ [AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation](https://arxiv.org/abs/2308.08155) — Wu et al. (2023). Multi-agent systems as conversations between agents.
- ★ [MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework](https://arxiv.org/abs/2308.00352) — Hong et al. (2023). Role-structured agents following SOPs.
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — Park et al. (2023). Memory stream, reflection and planning: the reference memory architecture.
- [Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://arxiv.org/abs/2305.14325) — Du et al. (2023). Several model instances argue to an answer: the simplest multi-agent pattern.
- [Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks](https://arxiv.org/abs/2411.04468) — Fourney et al. (2024). An orchestrator with a task ledger directing specialist agents.
- [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) — Cemri et al. (2025). MAST: fourteen failure modes from 150 traces; most are specification and coordination, not model errors.
- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) — Kim et al. (2025). 180 controlled configurations: when adding agents helps, and when it hurts.
- [CooperBench: Why Coding Agents Cannot be Your Teammates Yet](https://arxiv.org/abs/2601.13295) — Khatua et al. (2026). Two agents working together do about 30% worse than one alone: the curse of coordination, measured.
- [Kimi K2.5: Visual Agentic Intelligence](https://arxiv.org/abs/2602.02276) — Kimi Team (2026). Agent Swarm: the model itself decides when to spawn parallel sub-agents.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Google Cloud & IBM · A2A: The Agent2Agent Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/)** · Cross-framework multi-agent orchestration — Coordinating agents built on different stacks
  - **[DeepLearning.AI × crewAI · Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/)** · Whole course · role-based multi-agent crews & delegation — Hands-on multi-agent collaboration
  - **[Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/)** · Multi-agent orchestration project — Coordinating specialist agents
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 10 · multi-agent — Collaboration
  - **[AI Agents in Action (2e)](https://www.manning.com/books/ai-agents-in-action-second-edition)** · Multi-agent orchestration and collaboration chapters — Coordinating specialist agents cleanly
  - **[Build a Multi-Agent System](https://www.manning.com/books/build-a-multi-agent-system-from-scratch)** · Multi-agent state, delegation and coordination chapters — Build multi-agent topologies in raw Python
  - **[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** · Multi-agent coordination chapter — When to split an agent, and the cost
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Multi-agent collaboration pattern — Topologies with code
  - **[GenAI_Agents (Repo)](https://github.com/NirDiamant/GenAI_Agents)** · Multi-agent debate, supervisor and swarm tutorials — Compare coordination topologies in code
  - **[Designing Multi-Agent Systems](https://multiagentbook.com/)** · Ch. 7 · multi-agent — Orchestration from first principles
- *Open courses & repos*
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · AI Agents lesson on multi-agent design — When more than one agent helps
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — The case for
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [Cognition · Don't build multi-agents](https://cognition.ai/blog/dont-build-multi-agents) — The case against
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · [Cognition · Multi-Agents: What's Actually Working (Apr 2026)](https://cognition.ai/blog/multi-agents-working) — The 2026 update to the case against

#### Deep research & self-improving agents  ·  Deep

**Question.** How do agents search, read and synthesise over hours — and improve from the run?  
**You have it when** you can build an orchestrator–worker research agent and score its report.  
**Needs.** Multi-agent systems · RAG pipelines  
**Unlocks.** Continual-learning & ephemeral software  

**Papers.**

- ★ [Assisting in Writing Wikipedia-like Articles From Scratch with Large Language Models](https://arxiv.org/abs/2402.14207) — Shao et al. (2024). STORM: research by perspective-guided question asking; a deep-research ancestor.
- ★ [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) — Lu et al. (2024). An end-to-end research loop: idea → experiment → paper → review.
- [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — Zhang et al. (2025). Agents that rewrite their own code and keep what scores better.
- [Accelerating scientific discovery with Co-Scientist](https://arxiv.org/abs/2502.18864) — Gottweis et al. (2025). The AI co-scientist: generate–debate–evolve agents whose hypotheses were later confirmed in the lab.
- [BrowseComp: A Simple Yet Challenging Benchmark for Browsing Agents](https://arxiv.org/abs/2504.12516) — Wei et al. (2025). Questions that are easy to verify and hard to find: the test deep-research agents report.
- [DeepResearch Bench: A Comprehensive Benchmark for Deep Research Agents](https://arxiv.org/abs/2506.11763) — Du et al. (2025). PhD-level research tasks with report-quality and citation-accuracy scoring.
- [Harness^2: Recursive Agent Harnessing for an Open World](https://arxiv.org/abs/2610.14224) — Xu et al. (2026). Agents that improve their own harness recursively, without ground-truth verifiers.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329A](https://cs329a.stanford.edu/)** · Self-improving agents — The course
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 9 · continuous evolution — Learning from trajectories
  - **[Build an AI Agent (Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch)** · GAIA-style multi-step research agent build — End-to-end search, synthesis and verification
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — Orchestrator–worker

#### Multi-agent social, market & user simulations  ·  Deep

**Question.** Can populations of LLM personas simulate users, markets, organisations or policy outcomes before you launch?  
**You have it when** you can ground agent personas in real interview/behavioural data, run controlled counterfactuals, and spot LLM homogeneity bias and sycophancy that invalidate naive synthetic focus groups.  
**Now (Nov 2026).** Interview-grounded agent simulations (Park et al.'s 1,000-person study) replicate survey responses far better than demographic prompts, powering synthetic UX testing, agent eval user-simulators and policy sandboxes.  
**Needs.** Multi-agent systems  

**Papers.**

- ★ [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) — Park et al. (2023). Memory stream, reflection and planning: the reference memory architecture.
- ★ [AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion](https://arxiv.org/abs/2411.10109) — Joon Sung Park et al. (2024). 2-hour qualitative interviews of 1,052 people create LLM agent personas matching human survey responses at 85% accuracy.
- [PolicySim: An LLM-Based Agent Social Simulation Sandbox for Proactive Policy Optimization](https://arxiv.org/abs/2603.19649) — Renhong Huang et al. (2026). Multi-agent social simulation sandbox for testing policy interventions before real-world rollout.

**Where it is taught.**

- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 7 · user simulators in agent evaluation — Where simulated users help and where they mislead
- *Open courses & repos*
  - **[OpenSpiel](https://github.com/google-deepmind/open_spiel)** · OpenSpiel & multi-agent simulation ideas — Game-theoretic evaluation of interacting agents

### Enterprise & business ops

*Customer support, permissioned workspaces & back-office automation.*

#### Customer support & service agents  ·  Working

**Question.** How do you ship a customer-facing agent that follows business policy, executes refunds/changes safely and knows when to escalate?  
**You have it when** you can encode deterministic policy gates around tool calls, evaluate business-rule adherence with τ-bench-style user simulators, and price resolution-based containment against CSAT.  
**Now (Nov 2026).** Customer support is the highest-ROI production agent deployment (Intercom Fin, Sierra, Decagon): winners pair strict policy state machines and outcome-based pricing with seamless human handoff.  
**Needs.** Tool use & the agent loop · RAG pipelines · Agent evaluation & reliability  

**Papers.**

- ★ [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) — Yao, Shinn, Razavi & Narasimhan (2024). Tool + user + pass^k; agent evaluation beyond the answer.
- ★ [Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence](https://arxiv.org/abs/2601.00596) — Sumanth Balaji et al. (2026). Measures strict business-policy adherence, tool correctness and escalation discipline in production-style support flows.
- [MindFlow: Revolutionizing E-commerce Customer Support with Multimodal LLM Agents](https://arxiv.org/abs/2507.05330) — Ming Gong et al. (2025). Production multimodal support agent handling screenshots, order policies and tool calls in e-commerce.
- [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982) — Barres et al. (2025). User and agent both act on the world; the step before τ³.

**Where it is taught.**

- *Open courses & repos*
  - **[τ-bench & TheAgentCompany](https://github.com/sierra-research/tau-bench)** · τ-bench (Sierra) — Policy-adherence benchmark for retail and airline support agents
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · Building effective agents — Workflow + escalation patterns for customer ops

#### Enterprise search, copilots & knowledge workspaces  ·  Working

**Question.** How do you search and synthesise across Slack, Drive, Jira, email and wikis without ever leaking a document the user cannot see?  
**You have it when** you can architect ACL-enforced indexing and query-time permission filtering, handle stale/conflicting internal docs, and design citation-backed workspace copilots.  
**Now (Nov 2026).** Enterprise knowledge assistants (Glean, M365 Copilot, Notion AI) live or die on permission-mirroring connectors, freshness sync and source-authority ranking rather than the base LLM.  
**Needs.** RAG pipelines · Privacy, PII, confidential AI & unlearning  

**Papers.**

- ★ [EICopilot: Search and Explore Enterprise Information over Large-scale Knowledge Graphs with LLM-driven Agents](https://arxiv.org/abs/2501.13746) — Yuhui Yun et al. (2025). Enterprise copilot combining multi-hop knowledge-graph exploration with LLM synthesis over internal org data.
- ★ [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](https://arxiv.org/abs/2412.14161) — Frank F. Xu et al. (2024). Simulated software company (GitLab, OwnCloud, Rocket.Chat, Plane) testing end-to-end white-collar automation.
- [WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?](https://arxiv.org/abs/2403.07718) — Alexandre Drouin et al. (2024). Enterprise SaaS browser benchmark (ServiceNow workflows) showing sharp drops on complex real-world forms.

**Where it is taught.**

- *University courses*
  - **[OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/)** · Everyday & enterprise AI workflow pathways — Practical adoption patterns
- *Open courses & repos*
  - **[τ-bench & TheAgentCompany](https://github.com/sierra-research/tau-bench)** · TheAgentCompany benchmark — Measuring agents inside a simulated enterprise workspace
- *Essays & practitioner shelves*
  - **[Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/)** · Systematically improving RAG · permissions & freshness — Production retrieval architecture for enterprise corpora

#### Back-office, finance, sales & workflow automation  ·  Working

**Question.** How do LLM agents automate invoices, claims, KYC, underwriting, ERP reconciliation and GTM/sales pipelines?  
**You have it when** you can combine document extraction, structured schemas, durable workflows and idempotent ERP/CRM writebacks with exception queues and audit trails.  
**Now (Nov 2026).** Agentic process automation is replacing brittle selector-based RPA across finance, insurance claims and sales ops; reliability hinges on confidence thresholds, exception queues and transactional state footprints.  
**Needs.** Workflow patterns, durable execution & human-in-the-loop · Document AI & multimodal RAG · Structured output & function calling  

**Papers.**

- ★ [TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks](https://arxiv.org/abs/2412.14161) — Frank F. Xu et al. (2024). Simulated software company (GitLab, OwnCloud, Rocket.Chat, Plane) testing end-to-end white-collar automation.
- ★ [WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?](https://arxiv.org/abs/2403.07718) — Alexandre Drouin et al. (2024). Enterprise SaaS browser benchmark (ServiceNow workflows) showing sharp drops on complex real-world forms.
- [Reason-Plan-ReAct: A Reasoner-Planner Supervising a ReAct Executor for Complex Enterprise Tasks](https://arxiv.org/abs/2512.03560) — Molinari & Ciravegna (2025). A reasoning model plans and reviews; ReAct executors call tools.
- [Tracking State Footprints: How Agents Can Transact](https://arxiv.org/abs/2610.03140) — Mraz et al. (2026). Agents cannot be replayed or rolled back; treat orchestration as transactions over each agent's read/write footprint.

**Where it is taught.**

- *Open courses & repos*
  - **[τ-bench & TheAgentCompany](https://github.com/sierra-research/tau-bench)** · TheAgentCompany repo — Multi-department back-office task suite
- *Essays & practitioner shelves*
  - **[Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html)** · Write actions & platform guardrails — Safe side effects in enterprise systems

### Regulated & high-stakes verticals

*Healthcare, legal, education & cybersecurity.*

#### Healthcare, clinical & medical AI  ·  Deep

**Question.** How do clinical scribes, diagnostic copilots and patient-facing health apps ship safely under medical and regulatory scrutiny?  
**You have it when** you can separate low-risk admin workflows (ambient scribing, prior auth) from regulated clinical decision support (FDA SaMD), and evaluate clinical safety with physician-written rubrics.  
**Now (Nov 2026).** Ambient clinical scribes (Abridge, Ambience, Nabla) achieved broad hospital adoption, while HealthBench (5,000 physician-graded rubrics) sets the safety bar for diagnostic and patient-facing LLMs.  
**Needs.** RAG pipelines · AI governance, regulation, IP & auditability · Privacy, PII, confidential AI & unlearning  

**Papers.**

- ★ [HealthBench: Evaluating Large Language Models Towards Improved Human Health](https://arxiv.org/abs/2505.08775) — Rahul K. Arora et al. (2025). 5,000 multi-turn health conversations graded on 48,562 physician-written rubric criteria across 262 doctors.
- ★ [Towards Conversational Diagnostic AI](https://arxiv.org/abs/2401.05654) — Tao Tu et al. (2024). Simulated-patient self-play trains a diagnostic dialogue model outperforming primary-care physicians in OSCE stations.
- [Towards Expert-Level Medical Question Answering with Large Language Models](https://arxiv.org/abs/2305.09617) — Karan Singhal et al. (2023). Landmark medical QA evaluation showing how clinical alignment and ensemble refinement raise accuracy.

**Where it is taught.**

- *Essays & practitioner shelves*
  - **[OpenAI HealthBench](https://openai.com/index/healthbench/)** · OpenAI HealthBench — Physician-written rubric methodology for medical AI
  - **[NIST AI RMF & EU AI Act](https://www.nist.gov/itl/ai-risk-management-framework)** · NIST AI RMF & clinical risk — Structuring high-stakes validation and post-market monitoring

#### Legal, contract & compliance AI  ·  Deep

**Question.** How do legal AI systems review contracts, run e-discovery and draft briefs without fabricating citations or missing subtle clauses?  
**You have it when** you can enforce strict primary-source grounding and citation verification, design clause-level playbook extraction, and measure hallucination rates against legal research benchmarks.  
**Now (Nov 2026).** Legal AI (Harvey, Legora, CoCounsel) leads vertical SaaS spend; Stanford's audit showed even RAG-backed legal tools still hallucinate 17–33% of the time without deterministic citation verification.  
**Needs.** RAG pipelines · Document AI & multimodal RAG · AI governance, regulation, IP & auditability  

**Papers.**

- ★ [LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models](https://arxiv.org/abs/2308.11462) — Neel Guha et al. (2023). 162 legal reasoning tasks across issue spotting, rule recall, rule application and contract interpretation.
- ★ [Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools](https://arxiv.org/abs/2405.20362) — Varun Magesh et al. (2024). Empirical audit of commercial RAG legal tools revealing 17–33% hallucination rates even with primary-source retrieval.

**Where it is taught.**

- *Open courses & repos*
  - **[LegalBench](https://github.com/HazyResearch/legalbench)** · LegalBench (Stanford HazyResearch) — 162 legal reasoning tasks built with lawyers
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Evals FAQ · faithfulness & binary citation checks — Checking every legal cite against primary authority

#### Education, tutoring & adaptive learning  ·  Working

**Question.** How do you build an AI tutor that actually improves unassisted learning instead of acting as an answer-giving crutch?  
**You have it when** you can engineer Socratic pedagogical scaffolding, model student misconceptions and mastery, and evaluate on unassisted post-tests rather than assisted completion scores.  
**Now (Nov 2026).** RCT evidence (Bastani et al., PNAS 2025) proved raw chat harms unassisted exam scores (−17%) while pedagogically guarded tutors preserve learning; LearnLM-style pedagogical post-training is now standard in edtech.  
**Needs.** AI product & UX: streaming, generative UI, trust · RAG pipelines  

**Papers.**

- ★ [LearnLM: Improving Gemini for Learning](https://arxiv.org/abs/2412.16429) — LearnLM Team (2024). Post-training LLMs on learning-science principles: active learning, cognitive load, scaffolding and curiosity.
- ★ [Generative AI without guardrails can harm learning: Evidence from high school mathematics](https://doi.org/10.1073/pnas.2422633122) — Hamsa Bastani et al. (2025). 1,000-student RCT (PNAS 2025): raw chat cut unassisted exam scores by 17%, while a scaffolded tutor avoided harm.
- [MathDial: A Dialogue Tutoring Dataset with Rich Pedagogical Properties Grounded in Math Reasoning Problems](https://arxiv.org/abs/2305.14536) — Jakub Macina et al. (2023). Teacher-student math tutoring dataset showing LLMs solve math easily yet struggle to scaffold without leaking answers.

**Where it is taught.**

- *Essays & practitioner shelves*
  - **[Google LearnLM](https://ai.google.dev/gemini-api/docs/learnlm)** · Google LearnLM docs — Pedagogical prompting, scaffolding and evaluation principles
  - **[People + AI Guidebook](https://pair.withgoogle.com/guidebook/)** · Mental models & user agency — Designing AI that builds human skill instead of replacing it

#### Cybersecurity, SOC & vulnerability agents  ·  Deep

**Question.** How do AI agents triage SOC alerts, discover and patch zero-day vulnerabilities, and automate continuous red-teaming?  
**You have it when** you can architect isolated analysis sandboxes for vulnerability reproduction and patching, evaluate capability on Cybench/CyberGym, and manage dual-use offense/defense guardrails.  
**Now (Nov 2026).** Following DARPA AIxCC, autonomous patch-and-fuzz agents find real CVEs in open-source C/Rust/web repos at low cost; defenders deploy SOC triage agents to absorb alert fatigue faster than attackers scale.  
**Needs.** Coding-agent harnesses · Prompt injection & agent security · Agent sandboxes, code execution & permissions  

**Papers.**

- ★ [Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models](https://arxiv.org/abs/2408.08926) — Andy K. Zhang et al. (2024). 40 professional CTF challenges with subtask scoring to track autonomous cybersecurity capability over time.
- ★ [CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale](https://arxiv.org/abs/2506.02548) — Zhun Wang et al. (2025). 1,507 real-world vulnerabilities across 188 OSS projects evaluating exploit reproduction and vulnerability discovery.
- [LLM Agents can Autonomously Exploit One-day Vulnerabilities](https://arxiv.org/abs/2404.08144) — Richard Fang et al. (2024). Demonstrates autonomous end-to-end exploitation of real CVE descriptions once given shell and web tools.
- [CVE-Bench: A Benchmark for AI Agents' Ability to Exploit Real-World Web Application Vulnerabilities](https://arxiv.org/abs/2503.17332) — Yuxuan Zhu et al. (2025). Real-world critical web-application CVEs in live Docker sandboxes for standardized security-agent evaluation.

**Where it is taught.**

- *Open courses & repos*
  - **[Cybench](https://github.com/andyzorigin/cybench)** · Cybench benchmark — Real-world CTF and cybersecurity capability evaluation
- *Essays & practitioner shelves*
  - **[Security shelf](https://genai.owasp.org/llm-top-10/)** · OWASP LLM Top 10 & threat modelling — Securing the AI systems themselves

### Science, data & formal reasoning

*Data science/ML agents, bio/chemistry & verified math/code.*

#### Data science, analytics & ML-engineering agents  ·  Working

**Question.** How do agents explore messy datasets, build charts, engineer features and train competitive ML pipelines end to end?  
**You have it when** you can pair sandboxed Python/SQL notebooks with data-leakage checks and holdout validation, and evaluate end-to-end ML agents on MLE-bench.  
**Now (Nov 2026).** Autonomous ML-engineering agents now medal on a large share of Kaggle competitions in MLE-bench, while analytics agents combine semantic SQL layers with notebook execution for self-serve BI.  
**Needs.** Coding-agent harnesses · Agent sandboxes, code execution & permissions · Text-to-SQL & structured data  

**Papers.**

- ★ [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095) — Chan et al. (2024). 75 Kaggle competitions as an agent benchmark.
- ★ [MLAgentBench: Evaluating Language Agents on Machine Learning Experimentation](https://arxiv.org/abs/2310.03302) — Qian Huang et al. (2023). Early benchmark for agents running end-to-end ML experiments, modifying training scripts and interpreting logs.
- [Benchmarking Data Science Agents](https://arxiv.org/abs/2402.17168) — Yuge Zhang et al. (2024). DSEval/benchmark analysing where data-science agents fail: schema bugs, silent NaNs and wrong statistical tests.

**Where it is taught.**

- *Open courses & repos*
  - **[OpenAI MLE-bench](https://github.com/openai/mle-bench)** · OpenAI MLE-bench — 75 real Kaggle competitions as an ML-engineering agent benchmark
- *Essays & practitioner shelves*
  - **[Text-to-SQL in practice](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026)** · Semantic layers for analytics — Preventing hallucinated metrics in business data

#### Biology, chemistry & materials AI  ·  Deep

**Question.** How do foundation models and lab agents fold biomolecular complexes, design proteins and molecules, and drive wet-lab experiments?  
**You have it when** you can distinguish specialized bio-structure/sequence models (AlphaFold 3, protein LMs) from tool-using chemistry/biology LLM agents (ChemCrow, literature/protocol agents) and biosecurity screening.  
**Now (Nov 2026).** Biomolecular structure models (AlphaFold 3, Chai, Boltz) and agentic literature-to-protocol platforms (FutureHouse, Biomni) compress target discovery and synthesis planning while biosecurity evals become mandatory.  
**Needs.** Tool use & the agent loop · RAG pipelines  

**Papers.**

- ★ [ChemCrow: Augmenting large-language models with chemistry tools](https://arxiv.org/abs/2304.05376) — Andres M Bran et al. (2023). Pairs an LLM with 18 expert chemistry tools to plan and execute real organic syntheses and safety checks.
- ★ [LAB-Bench: Measuring Capabilities of Language Models for Biology Research](https://arxiv.org/abs/2407.10362) — Jon M. Laurent et al. (2024). 2,400+ practical biology research tasks covering literature QA, figure interpretation, protocols and DNA sequences.
- [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) — Josh Abramson et al. (2024). Diffusion-based joint structure prediction across proteins, DNA, RNA and small-molecule ligands (Nature 2024).

**Where it is taught.**

- *University courses*
  - **[Oxford GeoDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/)** · Equivariant networks for 3D molecules & proteins — The geometry underlying AlphaFold-class science models
- *Videos & visual guides*
  - **[nanochat / autoresearch](https://github.com/karpathy/nanochat)** · autoresearch · automated discovery loops — Connecting hypothesis generation to experimental verification
- *Open courses & repos*
  - **[AlphaFold 3 & LAB-Bench](https://github.com/google-deepmind/alphafold3)** · AlphaFold 3 & LAB-Bench repos — Open biomolecular structure code and biology agent benchmarks

#### Math, theorem proving & formal verification  ·  Deep

**Question.** How do LLMs paired with proof assistants like Lean 4 prove hard theorems and generate mathematically verified software?  
**You have it when** you can explain autoformalization, tactic-by-tactic proof search with compiler feedback, and why a formal proof kernel eliminates hallucination completely.  
**Now (Nov 2026).** RL-trained provers (DeepSeek-Prover-V2, AlphaProof) solve Olympiad-level math in Lean 4, and benchmarks like VERINA push the same proof-checked loop into verified code generation.  
**Needs.** RL with verifiable rewards & reasoning · Coding-agent harnesses  

**Papers.**

- ★ [DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801) — Z. Z. Ren et al. (2025). Open 671B/7B Lean 4 theorem prover combining recursive subgoal decomposition with RL on proof-checker feedback.
- ★ [VERINA: Benchmarking Verifiable Code Generation](https://arxiv.org/abs/2505.23135) — Zhe Ye et al. (2025). Evaluates generating code, formal specifications and machine-checked Lean proofs together — exposing the proof gap.
- [miniF2F: a cross-system benchmark for formal Olympiad-level mathematics](https://arxiv.org/abs/2109.00110) — Kunhao Zheng, Jesse Michael Han & Stanislas Polu (2021). The classic 488-problem formal math benchmark across Lean, Isabelle and Metamath.
- [DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](https://arxiv.org/abs/2408.08152) — Huajian Xin et al. (2024). Shows how combining proof-assistant RL with MCTS over Lean states unlocks whole-proof search.

**Where it is taught.**

- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Reasoning LLMs — Why proof checkers are the cleanest possible RL verifier
- *Open courses & repos*
  - **[Lean 4 & DeepSeek-Prover-V2](https://lean-lang.org/)** · Lean 4 & DeepSeek-Prover-V2 — Proof assistant ecosystem and open RL theorem prover

### Future & emerging apps (2027+)

*Robotics & XR, playable neural worlds, agent economies & self-evolving software.*

#### Embodied robotics & spatial/XR assistants  ·  Deep

**Question.** How do generalist robots and always-on AR/smart-glasses assistants perceive 3D space and act safely in the physical world?  
**You have it when** you can connect VLA policies and egocentric streaming perception to real-time control loops, explain the sim-to-real gap and physical safety envelopes, and name where embodiments deploy first.  
**Now (Nov 2026).** Open robotics stacks (LeRobot, OpenVLA, π0.7) are moving dexterous manipulation from single-task labs into warehouse and factory pilots, while lightweight smart glasses bring always-on egocentric vision assistants.  
**Needs.** World models & embodied agents (VLA) · Vision-language apps: images, documents, video & screens  

**Papers.**

- ★ [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) — Kim et al. (2024). The open vision-language-action baseline that can be fine-tuned on one GPU.
- ★ [Ego4D: Around the World in 3,000 Hours of Egocentric Video](https://arxiv.org/abs/2110.07058) — Kristen Grauman et al. (2021). Foundational first-person video dataset for always-on smart-glasses assistants: episodic memory, hand-object and forecasting.
- [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) — Black et al. (2024). A VLA with a flow-matching action head; the open robotics foundation model.
- [π0.7: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) — Physical Intelligence (2026). Richer conditioning gives zero-shot transfer across robot bodies.
- [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) — NVIDIA (2026). Unifies world generation, physical reasoning and action prediction inside one omnimodal world foundation model.

**Where it is taught.**

- *University courses*
  - **[Stanford CS25](https://web.stanford.edu/class/cs25/)** · Stanford CS25 · Robotics & world-model talks — The underlying action and simulation architectures
  - **[Harvard CS249r](https://mlsysbook.ai/)** · Vol. IV · Physical AI & edge deployment — On-device and embodied ML systems
  - **[Hugging Face Learn · Robotics Course (LeRobot & Embodied AI)](https://huggingface.co/learn/robotics-course/)** · Whole course · real-world robotics datasets & LeRobot policies — Open-source PyTorch robotics pipeline
- *Open courses & repos*
  - **[LeRobot & OpenVLA](https://github.com/huggingface/lerobot)** · Hugging Face LeRobot & OpenVLA — Open datasets, policies and VLA training stacks for real robots

#### Playable neural worlds & AI-native games  ·  Deep

**Question.** What happens when a neural world model renders interactive, physics-consistent 3D worlds and persistent NPCs in real time?  
**You have it when** you can contrast frame-by-frame neural game engines (GameNGen, Genie, DIAMOND) with hybrid 3D-asset + LLM-NPC architectures, and identify memory consistency and latency bottlenecks.  
**Now (Nov 2026).** Interactive world models (Genie 2, Cosmos Interactive, World Labs) generate playable 3D scenes from a prompt or image; long-horizon spatial consistency and sub-50ms interactivity are the active engineering frontier.  
**Needs.** World models & embodied agents (VLA) · Image & video generation in products  

**Papers.**

- ★ [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) — Bruce et al. (2024). A playable world learned from unlabelled video.
- ★ [Diffusion Models Are Real-Time Game Engines](https://arxiv.org/abs/2408.14837) — Dani Valevski et al. (2024). First real-time neural game engine (20+ fps DOOM) powered entirely by an action-conditioned diffusion model.
- [Diffusion for World Modeling: Visual Details Matter in Atari](https://arxiv.org/abs/2405.12399) — Eloi Alonso et al. (2024). Shows diffusion world models preserve crisp visual details that discrete token world models blur away.
- [Interactive World Simulation with Cosmos for Physical AI](https://arxiv.org/abs/2611.06627) — NVIDIA (2026). Real-time closed-loop interactive world simulation for evaluating and training embodied policies before touching hardware.

**Where it is taught.**

- *Open courses & repos*
  - **[AudioCraft & TRELLIS](https://github.com/microsoft/TRELLIS)** · TRELLIS & AudioCraft — The hybrid 3D-asset + audio path shipping in games today
- *Essays & practitioner shelves*
  - **[DeepMind Genie 2](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/)** · DeepMind Genie 2 overview — Action-controllable 3D foundation world models

#### Agentic commerce, wallets & autonomous orgs  ·  Deep

**Question.** What infrastructure is needed when agents negotiate, transact, hold budgets and coordinate across company boundaries?  
**You have it when** you can specify cryptographic agent identity, delegated spending limits, payment/checkout protocols and liability boundaries — and spot emergent failure modes in interacting agent markets.  
**Now (Nov 2026).** Early standards for agentic payments and commerce (AP2, ACP, x402) and verifiable agent credentials are emerging; researchers warn that uncoordinated agent markets risk flash crashes, collusion and Sybil abuse.  
**Needs.** Protocols & skills: MCP, A2A · Multi-agent systems · AI governance, regulation, IP & auditability  

**Papers.**

- ★ [Virtual Agent Economies](https://arxiv.org/abs/2509.10147) — Nenad Tomasev et al. (2025). DeepMind framework analysing sandboxed vs open agent economies, systemic market risks, trust and governance.
- ★ [The Agentic Economy](https://arxiv.org/abs/2505.15799) — David M. Rothschild et al. (2025). Economic analysis of how autonomous shopping, negotiation and service agents reshape markets and platform power.
- [Agentic Economies for Autonomous Scientific Discovery](https://arxiv.org/abs/2609.31562) — Nenad Tomasev et al. (2026). Incentive-compatible markets and verification protocols for networks of autonomous research agents.

**Where it is taught.**

- *Essays & practitioner shelves*
  - **[Agent harness shelf](https://github.com/humanlayer/12-factor-agents)** · MCP & A2A inter-agent protocols — The discovery and messaging layer beneath agent economies
  - **[NIST AI RMF & EU AI Act](https://www.nist.gov/itl/ai-risk-management-framework)** · Accountability & delegated authority — Who is liable when an autonomous agent signs a transaction

#### Continual-learning & ephemeral software  ·  Deep

**Question.** What changes when apps adapt their skills and weights continuously from your usage — or synthesise disposable UIs on the fly?  
**You have it when** you can contrast memory-driven self-evolving harnesses with test-time weight adaptation, and evaluate when just-in-time ephemeral micro-apps beat static software.  
**Now (Nov 2026).** Self-evolving harnesses rewrite their own skills, tools and prompts from past trajectories, while generative-interface prototypes point toward ephemeral apps synthesized per task and discarded afterward.  
**Needs.** Continual learning & test-time training · AI product & UX: streaming, generative UI, trust · Deep research & self-improving agents  

**Papers.**

- ★ [Self-Evolving Agent Harness](https://arxiv.org/abs/2610.18813) — Chuyang Wei et al. (2026). Harnesses that automatically inspect failure trajectories and evolve their own prompts, tools and workflows.
- ★ [Memory-Centric Continual Learning for AI Agents](https://arxiv.org/abs/2610.29357) — Dongfang Li et al. (2026). Bridges episodic experience memory and parametric updates so deployed agents accumulate skills over time.
- [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — Zhang et al. (2025). Agents that rewrite their own code and keep what scores better.
- [Generative Interfaces for Language Models](https://arxiv.org/abs/2508.19227) — Chen et al. (2025). LLMs that build the interface, not just the answer.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329A](https://cs329a.stanford.edu/)** · Stanford CS329A · Self-improving agents — Algorithms for agents that improve from experience
- *Essays & practitioner shelves*
  - **[Generative-UI protocols](https://github.com/ag-ui-protocol/ag-ui)** · AG-UI & MCP Apps — Today's runtime bridge toward dynamic, agent-generated interfaces

## Cross-cuts

*How do you know, how does it fail, what rules apply, what does it cost?* Evidence, a threat model, governance/privacy and an operating budget — at every level. **Authoritative taxonomy base:** Liang et al. (HELM) · OWASP Top 10 for LLM Apps (2026) · NIST AI RMF / EU AI Act · Sculley et al. (Hidden Technical Debt) · Huyen (Designing ML Systems). *+ Live agentic benchmarks, indirect injection defences (CaMeL) & LLM cost telemetry.*

### Evaluation

*How do you know?*

#### Benchmarks & contamination  ·  Core

**Question.** What does a benchmark score actually tell you?  
**You have it when** you can say what a benchmark measures, check for contamination and put a confidence interval on a score.  
**Now (Nov 2026).** Dead or saturated: MMLU, HumanEval, SWE-bench Verified, GAIA. Live: Terminal-Bench, τ³-bench, MCP Atlas, OSWorld-Verified, ARC-AGI-2/3, HLE, GPQA Diamond (Landscape, Nov 2026).  

**Papers.**

- ★ [Holistic Evaluation of Language Models](https://arxiv.org/abs/2211.09110) — Liang et al. (2022). Scenarios × metrics × adaptation; the benchmark-design reference.
- ★ [Measuring Massive Multitask Language Understanding](https://arxiv.org/abs/2009.03300) — Hendrycks et al. (2020). The knowledge benchmark; what saturation looks like.
- [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374) — Chen et al. (2021). pass@k and functional correctness; the code-eval frame.
- [GPQA: A Graduate-Level Google-Proof Q&A Benchmark](https://arxiv.org/abs/2311.12022) — Rein et al. (2023). A benchmark built to resist lookup; the template for hard, clean evals.
- [LiveBench: A Challenging, Contamination-Limited LLM Benchmark](https://arxiv.org/abs/2406.19314) — White et al. (2024). Contamination and freshness; why static benchmarks rot.
- [Proving Test Set Contamination in Black Box Language Models](https://arxiv.org/abs/2310.17623) — Oren et al. (2023). A statistical test for whether a model has seen your benchmark.
- [Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference](https://arxiv.org/abs/2403.04132) — Chiang et al. (2024). Pairwise human votes and Bradley–Terry ratings: preference as measurement.
- [Humanity's Last Exam](https://arxiv.org/abs/2501.14249) — Phan et al. (2025). A hard, closed-ended knowledge benchmark built after MMLU saturated.
- [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831) — Chollet et al. (2025). Abstract reasoning that is easy for people and still hard for models.
- [Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations](https://arxiv.org/abs/2411.00640) — Miller (2024). Confidence intervals, clustered errors and paired comparisons for eval scores.
- [The Leaderboard Illusion](https://arxiv.org/abs/2504.20879) — Singh et al. (2025). How private testing and selective reporting distort an arena leaderboard.
- [FrontierMath: A Benchmark for Evaluating Advanced Mathematical Reasoning in AI](https://arxiv.org/abs/2411.04872) — Glazer et al. (Epoch AI) (2024). Unpublished research-level math problems built to resist contamination and track genuine frontier reasoning progress.

**Where it is taught.**

- *University courses*
  - **[Stanford CS336](https://cs336.stanford.edu/)** · L12 · Evaluation — From the training side
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L7 · benchmarks — The lecture
  - **[CMU 11-667](https://2025.cmu-llms.org/)** · Evaluation lectures — How LLM results are measured
  - **[Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions)** · public vs private LB — overfitting the public leaderboard is contamination in miniature
- *Books*
  - **[Patterns, Predictions, and Actions](https://mlstory.org/)** · Datasets chapter — The holdout method, benchmark culture and why test sets wear out
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 3 · evaluation methodology — Perplexity to AI judges, and what each can tell you
  - **[AI Snake Oil](https://press.princeton.edu/books/hardcover/9780691249131/ai-snake-oil)** · Predictive-AI and benchmark chapters — A trained scepticism about reported numbers
  - **[Mitchell · AI Guide](https://melaniemitchell.me/aibook/)** · Parts IV–V · evaluating understanding, analogy and common sense — A critical lens on claims of human-level benchmark performance
- *Open courses & repos*
  - **[ML Reproducibility Challenge](https://reproml.org/)** · Reproduction report — reported vs reproduced numbers, the science of the field in practice
  - **[Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html)** · HellaSwag + MATH-500 sections — Turns a benchmark from a number you read into a pipeline you can audit.
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · lm-evaluation-harness — Run one
- *Blogs, podcasts & trackers*
  - **[Leaderboards](https://artificialanalysis.ai/)** · Artificial Analysis · LMArena · BenchLM — Read with evidence labels
  - **[Import AI](https://importai.substack.com/)** · Weekly research summaries — Which measurements moved, and how much to believe them
  - **[Hugging Face Papers](https://huggingface.co/papers)** · Trending papers and linked artefacts — Where a new result surfaces first, with its code and weights
  - **[Epoch AI](https://epoch.ai/)** · Benchmarking hub — Independent runs of the frontier benchmarks
  - **[State of AI · AI Index](https://www.stateof.ai/)** · State of AI research section · AI Index technical-performance chapter — The year's results on one set of slides

#### Error analysis & LLM judges  ·  Core

**Question.** How do you measure quality on your task when there is no benchmark?  
**You have it when** you can read 100 traces, write binary checks, and calibrate a judge against your labels.  
**Unlocks.** Choosing models: APIs, open weights & self-hosting · Prompt, RAG or fine-tune? Adapting a model to your product · Evaluating RAG · Vision-language apps: images, documents, video & screens · Data flywheels, HITL & continuous improvement · Agent evaluation & reliability  

**Papers.**

- ★ [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) — Zheng et al. (2023). Judge biases: position, verbosity, self-enhancement.
- ★ [Who Validates the Validators? Aligning LLM-Assisted Evaluation of LLM Outputs with Human Preferences](https://arxiv.org/abs/2404.12272) — Shankar et al. (2024). Human-in-the-loop eval design; criteria drift.
- [Large Language Models are not Fair Evaluators](https://arxiv.org/abs/2305.17926) — Wang et al. (2023). Position bias in LLM judges, and the swap-and-average fix.
- [On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599) — Guo, Pleiss, Sun & Weinberger (2017). Confidence is not accuracy; ECE and reliability diagrams.
- [G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment](https://arxiv.org/abs/2303.16634) — Liu et al. (2023). The first widely used LLM-as-judge recipe: criteria, chain of thought, weighted score.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L7 · judge design, biases — Pitfalls
  - **[DeepLearning.AI × Arize AI · Evaluating and Improving Agentic Applications](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications)** · Automated grading with code + validated LLM judges — Calibrating judges against human labels
  - **[DeepLearning.AI × Databricks · DSPy: Build and Optimize Agentic Apps](https://www.deeplearning.ai/short-courses/dspy-build-and-optimize-agentic-apps/)** · Metric-driven optimization & MLflow trace debugging — Closing the eval-to-prompt loop
  - **[Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals)** · Building & validating calibrated LLM judges — Measuring TPR/TNR against human labels
- *Books*
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · evaluation chapters — The most-cited treatment
  - **[RLHF book](https://rlhfbook.com)** · Evaluation chapter — How post-training results are measured, and gamed
  - **[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** · Error analysis and LLM-judge chapters — The full method, with the annotation tooling
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 7 · evaluating LLMs — Model, task and RAG evaluation
  - **[Building LLM Apps with DSPy](https://www.manning.com/books/building-llm-applications-with-dspy)** · Custom metrics and LLM-as-judge calibration chapters — Automated scoring loops that actually correlate with humans
- *Open courses & repos*
  - **[Anthropic courses](https://github.com/anthropics/courses)** · Prompt evaluations — Write a graded eval for a prompt
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Evals recipes — Graders and eval runs as code
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Evaluation module — Retrieval metrics and LLM-as-judge on your own data
  - **[Mastering LLMs (Parlance Labs)](https://parlance-labs.com/education/)** · Evals workshops — An early version of the evals method
  - **[build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** · Build your own AI Model · LLM Evaluation Harness — eval harness with rule-based and LLM judges
  - **[Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html)** · Security Guide (model_graded_fact) + custom scorer — You write the grader, so you see where LLM-judging breaks.
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Evals FAQ · LLM-as-judge · AI Evals course — The method
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · AI Evals course · CI/CD for agents, retrieval evals — The paid course's lessons on eval gates
  - **[Applied LLMs](https://applied-llms.org/)** · Tactical · evaluation and monitoring — Assertions first, a judge second
  - **[Eval CI & prompt versioning](https://www.promptfoo.dev/docs/integrations/ci-cd/)** · Promptfoo · CI/CD integration — An eval gate that blocks a regression
  - **[AlignEval](https://eugeneyan.com/writing/aligneval/)** · Label + Evaluate sections — align the judge to human labels and measure agreement before trusting it
- *Blogs, podcasts & trackers*
  - **[AI Engineer talks](https://www.youtube.com/@aiDotEngineer)** · Evals talks — Error analysis before metrics

#### Agent evaluation & reliability  ·  Working

**Question.** How do you evaluate something that takes 40 steps and uses tools?  
**You have it when** you can build task + environment + checker, and report pass^k with cost — not one lucky run.  
**Now (Nov 2026).** Agentic benchmarks are the centre of gravity in 2026; good leaderboards publish evidence labels and ranges, not points.  
**Needs.** Tool use & the agent loop · Error analysis & LLM judges  
**Unlocks.** Loop engineering · Evaluating coding agents · Customer support & service agents  

**Papers.**

- ★ [τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) — Yao, Shinn, Razavi & Narasimhan (2024). Tool + user + pass^k; agent evaluation beyond the answer.
- ★ [Holistic Agent Leaderboard: The Missing Infrastructure for AI Agent Evaluation](https://arxiv.org/abs/2510.11977) — Kapoor et al. (2025). Agent evaluation with cost, reliability and harness reported.
- ★ [ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence](https://arxiv.org/abs/2603.24621) — ARC Prize Foundation (2026). Interactive novel environments measuring sample-efficient exploration, planning and online skill acquisition where static LLMs fail.
- [τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment](https://arxiv.org/abs/2506.07982) — Barres et al. (2025). User and agent both act on the world; the step before τ³.
- [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499) — Kwa et al. (2025). Task length at 50% success as the agent capability metric; the doubling-time plot.
- [GAIA: a benchmark for General AI Assistants](https://arxiv.org/abs/2311.12983) — Mialon et al. (2023). Tasks easy for people and hard for tool-using assistants.
- [Towards a Science of AI Agent Reliability](https://arxiv.org/abs/2602.16666) — Rabanser et al. (2026). Reliability as its own measurement, not a by-product of accuracy.
- [MCP-Atlas: A Large-Scale Benchmark for Tool-Use Competency with Real MCP Servers](https://arxiv.org/abs/2602.00933) — Bandi et al. (2026). Tool use measured against real MCP servers.
- [Terminal-Bench: Benchmarking Agents on Hard, Realistic Tasks in Command Line Interfaces](https://arxiv.org/abs/2601.11868) — Merrill et al. (2026). The live agentic benchmark for terminal work.
- [AgentBench: Evaluating LLMs as Agents](https://arxiv.org/abs/2308.03688) — Liu et al. (2023). The first multi-environment agent benchmark (ICLR 2024); history now.
- [Stop Comparing LLM Agents Without Disclosing the Harness](https://arxiv.org/abs/2605.23950) — Zhang et al. (2026). Harness variance can exceed model variance and flip rankings: read framework defaults before trusting a leaderboard.
- [AI Agents That Matter](https://arxiv.org/abs/2407.01502) — Kapoor et al. (2024). Agent benchmarks ignore cost and overfit; report accuracy and dollars together.
- [Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents](https://arxiv.org/abs/2502.15840) — Backlund & Petersson (2025). Run a simulated business for months of game time; agents derail in ways short tasks never show.
- [GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks](https://arxiv.org/abs/2510.04374) — Patwardhan et al. (2025). Real deliverables from 44 occupations, graded blind by professionals.
- [Agents' Last Exam](https://arxiv.org/abs/2606.05405) — Sun et al. (2026). A thousand long-horizon tasks across 55 fields; the hardest tier has a pass rate under 1%.
- [Open-World Evaluations for Measuring Frontier AI Capabilities](https://arxiv.org/abs/2605.20520) — Kapoor et al. (2026). The case for long, messy real-world tasks over fixed benchmarks.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L7 · agent evaluation — The lecture
  - **[Stanford CS329Z](https://cs329z.stanford.edu/)** · Agent evaluation lecture — The course
  - **[CMU 11-768](https://cmu-agents.com/)** · Agent evaluation lectures — How agent benchmarks are built
  - **[DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai)** · Module 4 · error analysis & trace-driven agent evals — Practical discipline for debugging agents
  - **[DeepLearning.AI × Arize AI · Evaluating and Improving Agentic Applications](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications)** · Whole course · end-to-end agent evaluation & test suites — Systematic error analysis on real agent runs
  - **[Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/)** · Unit 4 · GAIA benchmark evaluation project — Measure a real agent on a hard benchmark
  - **[Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents)** · Day 4 · agent observability, logging & evaluation — Evaluating trajectories in production
  - **[Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals)** · Multi-turn agent trace error analysis — Finding systematic failure modes before writing graders
  - **[Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course)** · Lessons 7–8 — benchmarks, regression tests, and turning traces into test cases
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 7 · agent evaluation — Statistics
  - **[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** · Multi-step and agent evaluation chapters — Evaluating a pipeline, not a call
  - **[AI Agents: Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** · Ch. 8 · development and production agent evaluation — Measuring multi-step reliability and cost
  - **[Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/)** · Measurement and validation chapter — Testing a system that does not repeat itself
  - **[AI Safety Atlas](https://ai-safety-atlas.com/)** · Evaluations chapter — Capability, propensity and control evaluations
  - **[HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction)** · Unit 4 · GAIA agent evaluation capstone — Score your agent end to end on real multi-step tasks
- *Open courses & repos*
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents day 4 · agent quality — Logs, traces and judging an agent's work
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Module 4 · evals and error analysis for agents — Look at traces before you add features
  - **[Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html)** · InterCode CTF (react + bash/python in Docker) — Minimal sandboxed agent eval with message limits and retries.
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Demystifying evals for AI agents (Jan 2026)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Code, model and human graders; pass@k vs pass^k

### Safety & security

*How does it fail?*

#### Prompt injection & agent security  ·  Core

**Question.** What happens when untrusted text reaches a model that can act?  
**You have it when** you can name the lethal trifecta, threat-model an agent, and choose a design-level defence.  
**Now (Nov 2026).** MCP has real CVEs and a documented attack surface: tool poisoning, confused deputy, the lethal trifecta (Landscape, Nov 2026).  
**Needs.** Tool use & the agent loop  
**Unlocks.** Agent sandboxes, code execution & permissions · Browser & web-automation agents · Cybersecurity, SOC & vulnerability agents · Guardrails & safety training · AI governance, regulation, IP & auditability · Privacy, PII, confidential AI & unlearning  

**Papers.**

- ★ [Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection](https://arxiv.org/abs/2302.12173) — Greshake et al. (2023). Untrusted content becomes instructions; the core injection threat.
- ★ [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) — Debenedetti et al. (2025). Capability control and isolation; security by architecture.
- [Ignore Previous Prompt: Attack Techniques For Language Models](https://arxiv.org/abs/2211.09527) — Perez & Ribeiro (2022). The first systematic study of goal hijacking and prompt leaking.
- [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043) — Zou et al. (2023). Optimised suffixes jailbreak aligned models, and transfer between them.
- [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://arxiv.org/abs/2406.13352) — Debenedetti et al. (2024). A benchmark for agent security, not a checklist.
- [StruQ: Defending Against Prompt Injection with Structured Queries](https://arxiv.org/abs/2402.06363) — Chen, Piet, Sitawarin & Wagner (2024). Separate instructions from data at the interface.
- [The Protection of Information in Computer Systems](https://doi.org/10.1109/PROC.1975.9939) — Saltzer & Schroeder (1975). Least privilege, fail-safe defaults, complete mediation; the security primitives.
- [The Confused Deputy: (or why capabilities might have been invented)](https://doi.org/10.1145/54289.871709) — Hardy (1988). The authority problem behind tool-using agents.
- [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837) — Beurer-Kellner et al. (2025). Six architectures that limit what an injected instruction can do.
- [The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections](https://arxiv.org/abs/2510.09023) — Nasr et al. (2025). Twelve published defences broken by adaptive attacks; test a defence against an attacker who has read it.
- ["Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild](https://arxiv.org/abs/2602.06547) — Liu et al. (2026). 98,380 published agent skills scanned; 157 confirmed malicious. Skills are a supply chain (USENIX Security 2026).
- [AutoDojo: A Generative Benchmark for Evaluating Prompt Injection Defenses in LLM Agents](https://arxiv.org/abs/2606.15057) — Ma et al. (2026). Adaptive attacks against ten defences: static benchmarks overstate robustness.
- [Stealing Reasoning Traces from Proprietary LLM APIs](https://arxiv.org/abs/2608.09867) — Panfilov et al. (2026). Encrypted reasoning blocks could be replayed across sessions to recover hidden reasoning.
- [MCP Security Bench (MSB): Benchmarking Attacks Against Model Context Protocol in LLM Agents](https://arxiv.org/abs/2510.15994) — Zhang et al. (2025). Benchmarks 12 attack classes across MCP tool descriptions, rug pulls, shadow servers and cross-server escalation.
- [MCPSecBench: A Systematic Security Benchmark and Playground for Testing Model Context Protocols](https://arxiv.org/abs/2508.13220) — Yang et al. (2025). End-to-end security testbed covering 17 MCP attack vectors across host, client, transport and server layers.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329Z](https://cs329z.stanford.edu/)** · Safety lecture — Agent threats
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · Agent safety and security lectures — Dawn Song's own lectures on agent security
  - **[Harvard CS 2881R](https://boazbk.github.io/mltheoryseminar/)** · Adversarial robustness and jailbreak lectures — Why robustness is hard, from the cryptography side
  - **[Tübingen · AI Safety](https://github.com/aisa-group/tue-ai-safety-course)** · LLM and agent security lectures — Attacks on agents, taught as a subject
  - **[ETH 263-5354](https://rycolab.io/classes/llm-s26/)** · Security and privacy lectures — Florian Tramèr on attacks and extraction
  - **[DeepLearning.AI × Anthropic · Building toward Computer Use with Anthropic](https://www.deeplearning.ai/short-courses/building-toward-computer-use-with-anthropic/)** · Defending GUI agents against untrusted screen content — Security boundaries for OS agents
- *Books*
  - **[LLM Security Playbook](https://www.oreilly.com/library/view/the-developers-playbook/9781098162191/)** · Prompt injection and trust-boundary chapters — A threat model you can draw for your own app
- *Essays & practitioner shelves*
  - **[Security shelf](https://genai.owasp.org/llm-top-10/)** · Willison · The lethal trifecta · OWASP Top 10 2026 — Risk and checklist
- *Blogs, podcasts & trackers*
  - **[Simon Willison](https://simonwillison.net/)** · [Prompt-injection series · the lethal trifecta](https://simonwillison.net/series/prompt-injection/) — The attack named, explained and tracked since 2022

#### Guardrails & safety training  ·  Working

**Question.** What can classifiers and safety training stop — and what can they not?  
**You have it when** you can place a guardrail, measure its false-positive cost, and explain why it does not stop injection.  
**Needs.** Prompt injection & agent security · Preference alignment: RLHF, DPO  
**Unlocks.** AI governance, regulation, IP & auditability  

**Papers.**

- ★ [Llama Guard: LLM-based Input-Output Safeguard for Human-AI Conversations](https://arxiv.org/abs/2312.06674) — Inan et al. (2023). A classifier model as a guardrail; what it can and cannot stop.
- ★ [Constitutional Classifiers: Defending against Universal Jailbreaks across Thousands of Hours of Red Teaming](https://arxiv.org/abs/2501.18837) — Sharma et al. (2025). Classifier guards trained from a constitution, red-teamed at scale.
- [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) — Bai et al. (2022). Preferences from AI feedback against written principles (RLAIF).
- [Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training](https://arxiv.org/abs/2401.05566) — Hubinger et al. (2024). Backdoored behaviour that survives safety training.
- [Alignment faking in large language models](https://arxiv.org/abs/2412.14093) — Greenblatt et al. (2024). A model that behaves differently when it believes it is being trained.
- [Emergent Misalignment: Narrow finetuning can produce broadly misaligned LLMs](https://arxiv.org/abs/2502.17424) — Betley et al. (2025). Fine-tuning on insecure code made models broadly misaligned: narrow training has wide effects.
- [Subliminal Learning: Language models transmit behavioral traits via hidden signals in data](https://arxiv.org/abs/2507.14805) — Cloud et al. (2025). A student inherits its teacher's traits from data that looks unrelated; a caution for distillation.
- [Chain of Thought Monitorability: A New and Fragile Opportunity for AI Safety](https://arxiv.org/abs/2507.11473) — Korbak et al. (2025). A cross-lab position: readable reasoning is a safety tool that training choices could destroy.
- [Persona Vectors: Monitoring and Controlling Character Traits in Language Models](https://arxiv.org/abs/2507.21509) — Chen et al. (2025). Directions in activation space that track and steer traits such as sycophancy.
- [The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes](https://arxiv.org/abs/2602.15515) — Taufeeque et al. (2026). Training against a deception probe can teach evasion or honesty; the penalties decide which (ICML 2026 honourable mention).
- [MonitorBench: A Comprehensive Benchmark for Chain-of-Thought Monitorability in Large Language Models](https://arxiv.org/abs/2603.28590) — Wang et al. (2026). An open benchmark showing most models can lower their own monitorability on request.
- [AI Control: Improving Safety Despite Intentional Subversion](https://arxiv.org/abs/2312.06942) — Greenblatt et al. (Redwood) (2023). Red-team vs blue-team protocols using trusted weaker monitors to catch subversion by untrusted frontier models (ICML 2024).
- [Improving Alignment and Robustness with Circuit Breakers](https://arxiv.org/abs/2406.04313) — Zou et al. (2024). Representation rerouting interrupts harmful internal states directly, resisting unseen jailbreaks far better than refusal training.

**Where it is taught.**

- *University courses*
  - **[Stanford CS120](https://stanford-cs120.github.io/fall2026/)** · Reliability, robustness and alignment lectures — The research areas behind safety training
  - **[CMU 17-645](https://mlip-cmu.github.io/)** · Safety and responsible-engineering lectures — Hazard analysis applied to ML systems
  - **[Harvard CS 2881R](https://boazbk.github.io/mltheoryseminar/)** · Alignment, model-specification and scheming lectures — The safety research agenda, taught by a theorist now inside a lab
  - **[Tübingen · AI Safety](https://github.com/aisa-group/tue-ai-safety-course)** · Alignment and safety-training lectures — A 2026 syllabus
  - **[DeepLearning.AI × Guardrails AI · Safe and Reliable AI via Guardrails](https://www.deeplearning.ai/short-courses/safe-and-reliable-ai-via-guardrails/)** · Whole course · input/output validation & safety rails — Practical production guardrail architecture
- *Books*
  - **[ML in Production](https://mlip-cmu.github.io/book/)** · Part on responsible engineering · safety, security, fairness — Hazard analysis for systems with a model inside
  - **[LLM Security Playbook](https://www.oreilly.com/library/view/the-developers-playbook/9781098162191/)** · Output handling and zero-trust chapters — Treat model output as untrusted input
  - **[Building AI Agent Platforms](https://buildingaiagentplatforms.com/)** · Governance and isolation chapters — Platform-level security boundaries
  - **[Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3)** · Guardrails and safety patterns — Checks as part of the design
  - **[Hendrycks · AI Safety](https://www.aisafetybook.com/)** · Single-agent safety chapter · monitoring, robustness, alignment, systemic safety — The research map behind every guardrail
  - **[AI Safety Atlas](https://ai-safety-atlas.com/)** · Risks and strategies chapters — The landscape of proposed mitigations
  - **[The Alignment Problem](https://brianchristian.org/the-alignment-problem/)** · Parts I and III · prophecy; normativity — Why specifying what you want is the hard part
  - **[Russell · Human Compatible](https://people.eecs.berkeley.edu/~russell/hc.html)** · Ch. 5–7 · value misalignment, objective misspecification and the control problem — The clearest philosophical statement of why fixed-reward AI is brittle
  - **[ARENA 3.0 (Tutorials)](https://www.arena.education/)** · Ch. 3 · LLM evaluations and AI-control labs — Hands-on safety and agentic evaluation exercises
  - **[Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/)** · Safety and guardrail patterns — The pattern-level view
- *Open courses & repos*
  - **[ARENA](https://github.com/callummcdougall/ARENA_3.0)** · Chapter 3 · LLM evaluations for safety — Design an eval for a model's behaviour
  - **[BlueDot Impact](https://bluedot.org/)** · Technical AI safety syllabus — The research agenda, in reading order
- *Essays & practitioner shelves*
  - **[Security shelf](https://genai.owasp.org/llm-top-10/)** · OWASP Top 10 2026 — What a filter addresses
  - **[Eugene Yan patterns](https://eugeneyan.com/writing/llm-patterns/)** · Patterns · guardrails — The pattern
  - **[OpenAI · practical guide to agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)** · Guardrails section — Layered guardrails, with a human as the fallback
  - **[Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html)** · Step 2 · guardrails — Input and output guardrail trade-offs
- *Blogs, podcasts & trackers*
  - **[Import AI](https://importai.substack.com/)** · Policy and safety items — What the labs and governments did this week

### Governance & privacy

*What rules and data boundaries apply?*

#### AI governance, regulation, IP & auditability  ·  Working

**Question.** What legal, licensing, transparency and audit duties apply when you ship an AI system?  
**You have it when** you can classify an app under EU AI Act risk tiers and Article 50 labelling rules, audit open-weight vs open-source licences, and run a NIST AI RMF risk review with model cards and logs.  
**Now (Nov 2026).** EU AI Act transparency and AI-content marking rules took effect in August 2026, enterprise procurement demands NIST AI RMF alignment and audit logs, and open-weight licence restrictions remain a recurring legal trap.  
**Needs.** Prompt injection & agent security · Guardrails & safety training  
**Unlocks.** Healthcare, clinical & medical AI · Legal, contract & compliance AI · Agentic commerce, wallets & autonomous orgs  

**Papers.**

- ★ [The 2025 Foundation Model Transparency Index](https://arxiv.org/abs/2512.10169) — Alexander Wan et al. (2025). Scores major AI developers across 100 transparency indicators covering data, compute, risk and downstream policies.
- ★ [Foundational Challenges in Assuring Alignment and Safety of Large Language Models](https://arxiv.org/abs/2404.09932) — Usman Anwar et al. (2024). 18 open technical and governance challenges in auditing, assuring and regulating frontier models.
- [The Foundation Model Transparency Index](https://arxiv.org/abs/2310.12941) — Rishi Bommasani et al. (2023). The baseline transparency benchmark that shaped regulatory disclosure debates.

**Where it is taught.**

- *Essays & practitioner shelves*
  - **[NIST AI RMF & EU AI Act](https://www.nist.gov/itl/ai-risk-management-framework)** · NIST AI RMF & EU AI Act Explorer — The two primary governance frameworks engineers must map to
  - **[Provenance shelf (EU Code · C2PA)](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content)** · EU Code of Practice & C2PA — Mandatory provenance and marking obligations

#### Privacy, PII, confidential AI & unlearning  ·  Working

**Question.** How do you keep sensitive user and enterprise data out of prompts, logs, model weights and training pipelines?  
**You have it when** you can wire PII redaction and zero-data-retention APIs, explain confidential GPU TEEs and differential privacy, and say why machine unlearning cannot yet guarantee exact deletion.  
**Now (Nov 2026).** PII scrubbing (Presidio), zero-data-retention contracts, regional residency and GPU confidential computing (TEE) are standard enterprise checkboxes; exact unlearning in LLM weights remains an open research problem.  
**Needs.** Prompt injection & agent security · Observability & tracing  
**Unlocks.** Personal, OS & ambient background agents · Enterprise search, copilots & knowledge workspaces · Healthcare, clinical & medical AI  

**Papers.**

- ★ [Privacy Issues in Large Language Models: A Survey](https://arxiv.org/abs/2312.06717) — Seth Neel & Peter Chang (2023). Clear map of memorisation, extraction attacks, inference-time privacy leakage and differential-privacy defences.
- ★ [TOFU: A Task of Fictitious Unlearning for LLMs](https://arxiv.org/abs/2401.06121) — Pratyush Maini et al. (2024). Controlled benchmark showing how hard it is to erase specific facts from LLM weights without collateral damage.
- [Who's Harry Potter? Approximate Unlearning in LLMs](https://arxiv.org/abs/2310.02238) — Ronen Eldan & Mark Russinovich (2023). Practical approximate unlearning recipe — and the starting point for debates over whether weights truly forget.
- [A Survey on Privacy Risks and Protection in Large Language Models](https://arxiv.org/abs/2505.01976) — Kang Chen et al. (2025). Updated 2025 survey covering RAG leakage, agent context privacy, federated training and TEE-based serving.
- [Extracting Training Data from Large Language Models](https://arxiv.org/abs/2012.07805) — Carlini et al. (2020). Demonstrated verbatim extraction of memorized PII and copyrighted passages from pretrained LLMs, launching LLM privacy auditing.

**Where it is taught.**

- *University courses*
  - **[DeepLearning.AI × Guardrails AI · Safe and Reliable AI via Guardrails](https://www.deeplearning.ai/short-courses/safe-and-reliable-ai-via-guardrails/)** · PII detection and redaction before model calls — Protecting sensitive user data
- *Open courses & repos*
  - **[Presidio & Stanford FMTI](https://github.com/microsoft/presidio)** · Microsoft Presidio & Stanford FMTI — Open-source PII detection/anonymisation and provider data-practice scores
- *Essays & practitioner shelves*
  - **[Local LLM shelf](https://github.com/ggml-org/llama.cpp)** · Local & on-device inference — When the cleanest privacy guarantee is never sending data off-device

### Operations

*What does it cost to run?*

#### Observability & tracing  ·  Working

**Question.** What happened on that request, and is the system healthy?  
**You have it when** you can trace a model call and a tool call, set an SLO and an alert, and run a postmortem.  
**Now (Nov 2026).** OpenTelemetry GenAI semantic conventions are standardizing spans across model and tool calls, while long-horizon trace debuggers (Transect) compress thousands of agent steps into root-cause views.  
**Unlocks.** Data flywheels, HITL & continuous improvement · Code review, testing & SRE/DevOps agents · Privacy, PII, confidential AI & unlearning  

**Papers.**

- ★ [Hidden Technical Debt in Machine Learning Systems](https://papers.nips.cc/paper/5656-hidden-technical-debt-in-machine-learning-systems.pdf) — Sculley et al. (2015). The system is the model plus data plus glue; ML debt is real.
- ★ [Transect: Retaining Observability for Long-Horizon LLM Agent Evaluations](https://arxiv.org/abs/2610.08364) — Pilditch et al. (2026). Structured trace-compression and diagnostic observability so engineers can audit million-token, hours-long agent trajectories.
- [Observability for Delegated Execution in Agentic AI Systems](https://arxiv.org/abs/2606.09692) — Mishra & Sharad (2026). Telemetry architecture for tracking authority, tool invocations and causal chains across delegated multi-agent workflows.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329S](https://stanford-cs329s.github.io/)** · Data distribution shift and monitoring notes — The origin of the book's monitoring chapters
  - **[CMU 17-645](https://mlip-cmu.github.io/)** · MLOps, monitoring and observability lectures — Operating a model as part of a product
  - **[Harvard CS249r](https://mlsysbook.ai/)** · Vol. III · distributed tracing & eval harnesses — Observability and SLA optimization for agents
  - **[DeepLearning.AI × Arize AI · Evaluating and Improving Agentic Applications](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications)** · Tracing & span diagnostics for multi-step agents — Finding which step in a trajectory broke
  - **[Google × Kaggle · 5-Day Gen AI Intensive Course](https://www.kaggle.com/learn-guide/5-day-genai)** · Day 5 · MLOps & evaluation for Generative AI — Operating GenAI systems reliably
  - **[Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · LLMOps & production monitoring lectures — Operating LLM apps reliably in production
  - **[Made With ML · Foundations + MLOps, project-based](https://madewithml.com/)** · Production · Monitoring — drift and performance monitoring for a model you ship
- *Books*
  - **[Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book)** · Ch. 8–9 · data shift, monitoring, continual learning — Data shift and SLOs
  - **[ML Systems (Reddi)](https://mlsysbook.ai)** · ML operations chapter — Monitoring and the deployment lifecycle
  - **[ML in Production](https://mlip-cmu.github.io/book/)** · Part on operations · deployment, monitoring, MLOps — Operating a model as one component of a product
  - **[Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/)** · Production monitoring chapters — From offline evals to regression monitoring
  - **[LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook)** · Ch. 11 · MLOps and LLMOps — CI/CD, prompt monitoring and tracing
  - **[LLMs in Production](https://www.manning.com/books/llms-in-production)** · LLMOps chapters — What to watch once it is live
  - **[Context Engineering (García)](https://www.manning.com/books/context-engineering)** · Context-aware observability chapters — Tracing what the model actually saw on each turn
  - **[Building AI Agent Platforms](https://buildingaiagentplatforms.com/)** · Agent telemetry and platform observability chapters — Auditing distributed agent fleets
- *Open courses & repos*
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Monitoring module — Dashboards and feedback for a live RAG app
  - **[FSDL LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/)** · LLMOps — Choosing a model, testing, deploying and watching it
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · OpenTelemetry package — Telemetry from the SDK
- *Essays & practitioner shelves*
  - **[Observability shelf](https://opentelemetry.io/docs/specs/semconv/gen-ai/)** · OTel GenAI conventions · Langfuse — Traces with the right attributes
  - **[Eval CI & prompt versioning](https://www.promptfoo.dev/docs/integrations/ci-cd/)** · [Langfuse · prompt management](https://langfuse.com/docs/prompt-management/overview) — Prompt version as a trace attribute
  - **[Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html)** · Observability — Metrics, logs, traces

#### Cost, unit economics & model lifecycle  ·  Core

**Question.** What does one successful task cost — and when does the model under it disappear?  
**You have it when** you can price $/successful task across model, cache, batch, retries and thinking tokens, and keep a migration log.  
**Now (Nov 2026).** Per-token prices are not comparable across vendors (tokenizer inflation, billed thinking tokens); only cost per successful task on your data is. Keep a MIGRATIONS.md (Landscape, Nov 2026).  
**Needs.** Memory maths & the KV cache  

**Papers.**

- ★ [Roofline: An Insightful Visual Performance Model for Multicore Architectures](https://doi.org/10.1145/1498765.1498785) — Williams, Waterman & Patterson (2009). Compute vs bandwidth; the model behind every 'why is it slow' answer.
- ★ [Efficiently Scaling Transformer Inference](https://arxiv.org/abs/2211.05102) — Pope et al. (2022). Prefill vs decode, latency vs throughput, and the partitioning maths of serving.
- [The ATOM Report: Measuring the Open Language Model Ecosystem](https://arxiv.org/abs/2604.07190) — Lambert & Brand (2026). Adoption data for 1,500 open models: who actually runs what.
- [TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents](https://arxiv.org/abs/2610.22732) — Li et al. (2026). An external controller cuts coding-agent token spend by 18–31% without touching the agent.
- [The Hidden Cost of Thinking: Energy Use and Environmental Impact of LMs Beyond Pretraining](https://arxiv.org/abs/2605.01158) — Morrison, Smith & Strubell (2026). Measures inference-time energy and latency inflation from long reasoning traces, quantifying the hidden bill of test-time scaling.

**Where it is taught.**

- *University courses*
  - **[Harvard CS249r](https://mlsysbook.ai/)** · Vol. III · tokenomics & compute budgets — Multi-tenant agent scheduling and cost control
- *Books*
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Scaling and cost chapters — Throughput, utilisation and price per token
  - **[Building AI Agent Platforms](https://buildingaiagentplatforms.com/)** · Compute-to-cost and capacity planning chapters — Controlling token spend across teams
- *Open courses & repos*
  - **[Claude Cookbooks](https://github.com/anthropics/claude-cookbooks)** · cost_optimization/ · latency_optimization/ — Notebooks that measure pass rate, cost per task and time to first token
- *Essays & practitioner shelves*
  - **[Anthropic engineering](https://www.anthropic.com/engineering)** · [Docs · prompt caching, batch, token counting](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — The levers
  - **[Ahmad Osman threads](https://x.com/TheAhmadOsman/status/2057590224729911346)** · GPU Memory Math — Self-hosted cost
  - **[Applied LLMs](https://applied-llms.org/)** · Strategic · no GPUs before product-market fit — When to buy capability and when to build it
- *Blogs, podcasts & trackers*
  - **[Leaderboards](https://artificialanalysis.ai/)** · Artificial Analysis — Price–quality per model
  - **[Epoch AI](https://epoch.ai/)** · Inference-price trends — How fast a given capability gets cheaper
  - **[OpenRouter data · State of Open Source AI](https://openrouter.ai/data/october-2026)** · Price per 1M tokens, open vs closed — Evidence for the build-vs-buy sheet

## Research frontier

*What is beyond text-only, static-weight, single-model systems?* The assumptions most likely to change next. **Authoritative taxonomy base:** 2025–26 frontier surveys & landmark papers (Native Omni, Discrete Diffusion LMs, World Models/VLA, Automated Discovery, Continual/TTT). *+ Test-time weight updates, generalist simulators (Cosmos 3) & open-ended scientific search.*

### Vision-language & omni models  ·  Deep

**Question.** How does an image, or speech, become tokens a language model can use?  
**You have it when** you can explain patch embeddings, contrastive pretraining and the encoder-projector-LLM recipe.  
**Needs.** The Transformer · Embeddings & vector spaces  
**Unlocks.** Document AI & multimodal RAG · Speech-to-text (ASR) · Speech-to-speech & full-duplex models · Vision-language apps: images, documents, video & screens · Image & video generation in products · GUI & OS computer-use agents · World models & embodied agents (VLA)  

**Papers.**

- ★ [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](https://arxiv.org/abs/2010.11929) — Dosovitskiy et al. (2020). Patches as tokens: the Transformer becomes a vision model.
- ★ [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/abs/2103.00020) — Radford et al. (2021). CLIP: images and text in one embedding space, learned from captions.
- [Visual Instruction Tuning](https://arxiv.org/abs/2304.08485) — Liu, Li, Wu & Lee (2023). Vision encoder + projector + LLM: the recipe most open VLMs follow.
- [Flamingo: a Visual Language Model for Few-Shot Learning](https://arxiv.org/abs/2204.14198) — Alayrac et al. (2022). Interleaved vision-language pretraining; few-shot multimodal.
- [Qwen2.5-Omni Technical Report](https://arxiv.org/abs/2503.20215) — Xu et al. (2025). One model that hears, sees, reads and speaks in real time.
- [Moshi: a speech-text foundation model for real-time dialogue](https://arxiv.org/abs/2410.00037) — Défossez et al. (2024). Full-duplex speech dialogue without a text pipeline.
- [Robust Speech Recognition via Large-Scale Weak Supervision](https://arxiv.org/abs/2212.04356) — Radford et al. (2022). Whisper: speech recognition as a scaled sequence-to-sequence problem.
- [Sigmoid Loss for Language Image Pre-Training](https://arxiv.org/abs/2303.15343) — Zhai et al. (2023). SigLIP: the vision encoder inside most open vision-language models.
- [Segment Anything](https://arxiv.org/abs/2304.02643) — Kirillov et al. (2023). A promptable segmentation model and the data engine that built it.
- [An Introduction to Vision-Language Modeling](https://arxiv.org/abs/2405.17247) — Bordes et al. (2024). A 40-author primer: families of VLMs, how to train them, how to evaluate them.
- [DINOv3](https://arxiv.org/abs/2508.10104) — Siméoni et al. (2025). Self-supervised vision features at 7B scale that beat text-supervised encoders on dense tasks.
- [Qwen3.5-Omni Technical Report](https://arxiv.org/abs/2604.15804) — Qwen Team (2026). A 256k-context thinker–talker omni model: the open reference for speech-in, speech-out.
- [SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features](https://arxiv.org/abs/2502.14786) — Tschannen et al. (Google DeepMind) (2025). Adds captioning, self-distillation and multilingual training to SigLIP; the default open vision encoder of 2025–26 VLMs.
- [SAM 2: Segment Anything in Images and Videos](https://arxiv.org/abs/2408.00714) — Ravi et al. (Meta) (2024). Streaming memory attention extends promptable segmentation from images to real-time video tracking (ICLR 2025).
- [SAM 3: Segment Anything with Concepts](https://arxiv.org/abs/2511.16719) — Carion et al. (Meta) (2025). Open-vocabulary concept segmentation across images and video from short text phrases or visual exemplars.
- [Emerging Properties in Unified Multimodal Pretraining](https://arxiv.org/abs/2505.14683) — Deng et al. (ByteDance Seed) (2025). Open 7B-active Mixture-of-Transformer-Experts unifying multimodal understanding, editing and generation with emergent world-manipulation.
- [Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling](https://arxiv.org/abs/2501.17811) — Chen et al. (DeepSeek) (2025). Decouples visual encoding paths for understanding vs generation inside one shared autoregressive Transformer.
- [Beyond Language Modeling: An Exploration of Multimodal Pretraining](https://arxiv.org/abs/2603.03276) — Tong et al. (2026). Controlled scaling laws for unified autoregressive + diffusion (Transfusion) multimodal pretraining with Representation Autoencoders and MoE.
- [Deep Visual-Semantic Alignments for Generating Image Descriptions](https://arxiv.org/abs/1412.2306) — Karpathy & Fei-Fei (2014). Early multimodal alignment of CNN image regions with bidirectional RNN language models for automatic image captioning.

**Where it is taught.**

- *University courses*
  - **[Stanford CS231n](https://cs231n.github.io/)** · ViT & multimodal lectures — Vision side
  - **[Stanford CME296](https://cme296.stanford.edu/)** · Large vision model lectures — How vision encoders and generators are scaled
  - **[MIT MAS.S60](https://mit-mi.github.io/mmai-course/spring2026/)** · Whole course · alignment, fusion, large multimodal models — The principles under vision-language and omni models
  - **[Berkeley CS294-158](https://sites.google.com/view/berkeley-cs294-158-sp24/home)** · Self-supervised and multimodal lectures — Representation learning that feeds vision-language models
  - **[Waterloo CS886](https://cs.uwaterloo.ca/~wenhuche/teaching/cs886/)** · Vision-language model sessions — CLIP to LLaVA in sequence
  - **[Hugging Face Learn · Community Computer Vision Course](https://huggingface.co/learn/computer-vision-course/)** · Vision-language models & zero-shot grounding — Bridging vision encoders with LLMs
  - **[YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai)** · Coding a Multimodal Vision-Language Model (PaliGemma) from scratch — Vision encoder + projector + LLM fusion
- *Books*
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Multimodal LLMs chapter — Practical
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Representation learning and vision-and-language chapters — How a picture becomes something a language model can read
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · CLIP and audio chapters — Text–image and speech models in practice
  - **[Vision Language Models](https://www.oreilly.com/library/view/vision-language-models/9798341624030/)** · The whole book · architectures, fine-tuning, deployment — The first practitioner book on VLMs
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · MiniMind-V extension — Attaching a vision encoder to your own small LM
  - **[LeRobot (Repo)](https://github.com/huggingface/lerobot)** · Vision-action conditioning pipelines — Connecting camera streams and language goals to control
  - **[Simple implementation of OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP)** · Image/text encoders — The first step toward VLMs.
  - **[nanoVLM: the simplest VLM training repo](https://github.com/huggingface/nanoVLM)** · models/ (vision_transformer, modality_projector, language_model) — The nanoGPT of VLMs.
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · Coding a multimodal model (PaliGemma) from scratch — A vision-language model end to end
  - **[Yannic Kilcher](https://www.youtube.com/@YannicKilcher)** · CLIP and DALL·E walkthroughs — The contrastive idea explained
- *Essays & practitioner shelves*
  - **[Hugging Face guides](https://huggingface.co/blog)** · Vision Language Models explained — Open-model view

### Diffusion language models  ·  Deep

**Question.** What if text generation is denoising rather than next-token prediction?  
**You have it when** you can explain masked-diffusion LMs and what parallel decoding trades away.  
**Now (Nov 2026).** Block Diffusion (BD3-LMs) and Fast-dLLM v2 bring KV caching and parallel block decoding to masked diffusion LMs, closing the speed and perplexity gap to autoregressive models.  
**Needs.** Deep generative models: VAE, GAN, flows & diffusion · Pretrain-then-finetune: BERT, GPT, T5  

**Papers.**

- ★ [Large Language Diffusion Models](https://arxiv.org/abs/2502.09992) — Li et al. (2025). Diffusion LMs; a non-autoregressive generation path.
- ★ [Block Diffusion: Interpolating Between Autoregressive and Diffusion Language Models](https://arxiv.org/abs/2503.09573) — Arriola et al. (2025). Autoregressive across blocks, parallel diffusion inside each block (ICLR 2025 Oral): restores KV caching and arbitrary-length generation.
- [Denoising Diffusion Probabilistic Models](https://arxiv.org/abs/2006.11239) — Ho, Jain & Abbeel (2020). Diffusion; the generative paradigm outside autoregressive LMs.
- [Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution](https://arxiv.org/abs/2310.16834) — Lou, Meng & Ermon (2023). SEDD: the first discrete diffusion model to rival GPT-2 on text (ICML 2024 best paper).
- [Simple and Effective Masked Diffusion Language Models](https://arxiv.org/abs/2406.07524) — Sahoo et al. (2024). Masked diffusion reduced to a weighted masked-LM loss.
- [Mercury: Ultra-Fast Language Models Based on Diffusion](https://arxiv.org/abs/2506.17298) — Inception Labs (2025). The first commercial diffusion LLM: over a thousand tokens per second.
- [The Flexibility Trap: Rethinking the Value of Arbitrary Order in Diffusion Language Models](https://arxiv.org/abs/2601.15165) — Ni et al. (2026). Any-order decoding hurts diffusion LMs at reasoning; plain left-to-right GRPO does better (ICML 2026 outstanding paper).
- [DiffusionGemma Technical Report](https://arxiv.org/abs/2608.00146) — Taïga et al. (2026). An open diffusion LM converted from Gemma 4 at under 10% of the original training tokens.
- [Dream 7B: Diffusion Large Language Models](https://arxiv.org/abs/2508.15487) — Ye et al. (2025). Open 7B diffusion LM initialised from AR weights with context-adaptive noise rescheduling, excelling at constraint-satisfaction planning.
- [Fast-dLLM: Training-free Acceleration of Diffusion LLM by Enabling KV Cache and Parallel Decoding](https://arxiv.org/abs/2505.22618) — Wu et al. (NVIDIA) (2025). Block-wise approximate KV caching plus confidence-aware parallel decoding yields up to 27× faster diffusion LM inference (ICLR 2026).
- [Fast-dLLM v2: Efficient Block-Diffusion LLM](https://arxiv.org/abs/2509.26328) — Wu et al. (NVIDIA) (2025). Adapts a pretrained AR model into a block-diffusion LLM with ~1B tokens, matching AR accuracy at ~2.5× decoding throughput.

**Where it is taught.**

- *University courses*
  - **[Stanford CME295](https://cme295.stanford.edu/syllabus/)** · L8 · Diffusion LLMs — The lecture
  - **[MIT 6.S184](https://diffusion.csail.mit.edu/)** · Discrete diffusion lecture (2026) — The same framework applied to tokens
- *Books*
  - **[Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/)** · Discrete diffusion chapter (v3) — The bridge from image diffusion to diffusion language models
  - **[Flow Matching & Diffusion notes](https://arxiv.org/abs/2506.02070)** · Discrete diffusion section (v3) — The same framework on tokens
  - **[HF Diffusion Class (Tutorial)](https://github.com/huggingface/diffusion-models-class)** · Foundations for discrete & masked diffusion — The denoising mechanics discrete diffusion LMs adapt
  - **[Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching)** · standalone_discrete_flow_matching.ipynb — Discrete flow matching for text-like data.
- *Blogs, podcasts & trackers*
  - **[Ahead of AI](https://magazine.sebastianraschka.com/)** · [2026 paper list · diffusion LMs](https://magazine.sebastianraschka.com/p/llm-research-papers-2026-part1) — Recent work

### World models & embodied agents (VLA)  ·  Deep

**Question.** How do models predict the physical world and act in it?  
**You have it when** you can contrast a VLA (tokens are actions) with a predictive world model used for planning.  
**Now (Nov 2026).** Generalist world models (Cosmos 3, V-JEPA 2) now couple simulation with reasoning and action, while open-world VLAs like π0.7 transfer zero-shot across unseen robot tasks.  
**Needs.** Vision-language & omni models · Reinforcement learning fundamentals  
**Unlocks.** Embodied robotics & spatial/XR assistants · Playable neural worlds & AI-native games  

**Papers.**

- ★ [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818) — Brohan et al. (2023). A VLM whose output tokens are robot actions.
- ★ [π0: A Vision-Language-Action Flow Model for General Robot Control](https://arxiv.org/abs/2410.24164) — Black et al. (2024). A VLA with a flow-matching action head; the open robotics foundation model.
- ★ [Cosmos 3: Omnimodal World Models for Physical AI](https://arxiv.org/abs/2606.02800) — NVIDIA (2026). Unifies world generation, physical reasoning and action prediction inside one omnimodal world foundation model.
- [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985) — Assran et al. (2025). A predictive world model from video, used for planning.
- [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf) — LeCun (2022). The position paper behind JEPA: predict in representation space, not pixels or tokens.
- [Mastering Diverse Domains through World Models](https://arxiv.org/abs/2301.04104) — Hafner et al. (2023). DreamerV3: one world-model algorithm, fixed hyperparameters, across 150 tasks.
- [Genie: Generative Interactive Environments](https://arxiv.org/abs/2402.15391) — Bruce et al. (2024). A playable world learned from unlabelled video.
- [OpenVLA: An Open-Source Vision-Language-Action Model](https://arxiv.org/abs/2406.09246) — Kim et al. (2024). The open vision-language-action baseline that can be fine-tuned on one GPU.
- [GR00T N1: An Open Foundation Model for Generalist Humanoid Robots](https://arxiv.org/abs/2503.14734) — Bjorck et al. (2025). A dual-system VLA: a slow vision-language model plus a fast diffusion action head.
- [π0.5: a Vision-Language-Action Model with Open-World Generalization](https://arxiv.org/abs/2504.16054) — Physical Intelligence (2025). A robot policy that cleans kitchens it has never seen.
- [Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328) — Wiedemer et al. (2025). Veo 3 solves vision tasks it was never trained for: a claim that video models are vision's GPT-3 moment.
- [π0.7: a Steerable Generalist Robotic Foundation Model with Emergent Capabilities](https://arxiv.org/abs/2604.15483) — Physical Intelligence (2026). Richer conditioning gives zero-shot transfer across robot bodies.
- [Cosmos World Foundation Model Platform for Physical AI](https://arxiv.org/abs/2501.03575) — NVIDIA (2025). Open pre-trained diffusion and autoregressive world foundation models + visual tokenizers built for robotics and autonomous vehicles.
- [World Simulation with Video Foundation Models for Physical AI](https://arxiv.org/abs/2511.00062) — NVIDIA (2025). Cosmos-Predict2.5 and Transfer2.5: flow-based world simulation with RL post-training for physically consistent synthetic robot rollouts.
- [Interactive World Simulation with Cosmos for Physical AI](https://arxiv.org/abs/2611.06627) — NVIDIA (2026). Real-time closed-loop interactive world simulation for evaluating and training embodied policies before touching hardware.

**Where it is taught.**

- *University courses*
  - **[Stanford CS25](https://web.stanford.edu/class/cs25/)** · Robotics / world-model talks — From the authors
  - **[Berkeley LLM Agents MOOCs](https://agenticai-learning.org/f25)** · Agentic AI MOOC (F25) — Embodied-agent lectures
  - **[Stanford CS224R](https://cs224r.stanford.edu/)** · Model-based RL and robot-learning lectures — From policies to learned world models
  - **[Berkeley CS285](https://rail.eecs.berkeley.edu/deeprlcourse/)** · Model-based RL lectures — Planning with a learned model
  - **[NYU DS-GA 1008](https://atcold.github.io/NYU-DLSP21/)** · Self-supervised learning and world-model lectures — The thinking behind JEPA
  - **[Hugging Face Learn · Robotics Course (LeRobot & Embodied AI)](https://huggingface.co/learn/robotics-course/)** · Vision-Language-Action (VLA) & embodied control — Training generalist robot policies
- *Books*
  - **[LeRobot (Repo)](https://github.com/huggingface/lerobot)** · VLA & diffusion-policy training tutorials — The practical open entry point to embodied AI and robot policies

### Automated research & open-ended discovery  ·  Deep

**Question.** Can agent loops discover new algorithms and run science?  
**You have it when** you can say what an evaluator must guarantee for an evolutionary LLM loop to find something real.  
**Now (Nov 2026).** Test-time RL (TTT-Discover) now trains on a single scientific problem to find new state-of-the-art kernels and algorithms, while Agentic Scientist loops automate full hypothesis-to-paper cycles.  
**Needs.** Loop engineering  

**Papers.**

- ★ [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131) — Novikov et al. (2025). An evolutionary loop of LLM proposals and automatic evaluators that found new algorithms.
- ★ [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) — Lu et al. (2024). An end-to-end research loop: idea → experiment → paper → review.
- ★ [Learning to Discover at Test Time](https://arxiv.org/abs/2601.16175) — Yuksekgonul et al. (2026). TTT-Discover (ICML 2026): runs RL at test time on a single open scientific or kernel problem, beating frozen frontier models.
- [Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents](https://arxiv.org/abs/2505.22954) — Zhang et al. (2025). Agents that rewrite their own code and keep what scores better.
- [Automated Design of Agentic Systems](https://arxiv.org/abs/2408.08435) — Hu, Lu & Clune (2024). A meta-agent that writes new agent designs in code.
- [Mathematical discoveries from program search with large language models](https://www.nature.com/articles/s41586-023-06924-6) — Romera-Paredes et al. (2023). FunSearch: an LLM plus an evaluator found new results in combinatorics; AlphaEvolve's ancestor.
- [MLE-bench: Evaluating Machine Learning Agents on Machine Learning Engineering](https://arxiv.org/abs/2410.07095) — Chan et al. (2024). 75 Kaggle competitions as an agent benchmark.
- [RE-Bench: Evaluating frontier AI R&D capabilities of language model agents against human experts](https://arxiv.org/abs/2411.15114) — Wijk et al. (2024). Seven open-ended ML research tasks with human-expert baselines at matched time budgets.
- [PaperBench: Evaluating AI's Ability to Replicate AI Research](https://arxiv.org/abs/2504.01848) — Starace et al. (2025). Replicate 20 ICML papers from scratch, graded against author-written rubrics.
- [The AI Scientist-v2: Workshop-Level Automated Scientific Discovery via Agentic Tree Search](https://arxiv.org/abs/2504.08066) — Yamada et al. (2025). The first fully AI-written paper to pass peer review at a workshop.
- [ShinkaEvolve: Towards Open-Ended And Sample-Efficient Program Evolution](https://arxiv.org/abs/2509.19349) — Lange, Imajuku & Cetin (2025). An open-source evolutionary coding loop that needs far fewer evaluations than AlphaEvolve.
- [The Agentic Scientist: Orchestrating Coding Agents for Automated Scientific (Co-)Discovery](https://arxiv.org/abs/2610.18933) — Lange et al. (2026). The AI Scientist rebuilt around coding agents, with a human in the loop.

**Where it is taught.**

- *University courses*
  - **[Stanford CS329A](https://cs329a.stanford.edu/)** · Open-ended search lectures — The course
- *Books*
  - **[modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt)** · Record log and automated experiment workflow — The benchmark loop Karpathy's autoresearch builds directly on
- *Videos & visual guides*
  - **[nanochat / autoresearch](https://github.com/karpathy/nanochat)** · [autoresearch](https://github.com/karpathy/autoresearch) — A small, readable example
- *Open courses & repos*
  - **[ML Reproducibility Challenge](https://reproml.org/)** · 2026 best paper (agentic code auditing) — agents are now used to audit reproducibility
- *Blogs, podcasts & trackers*
  - **[Dwarkesh Podcast](https://www.dwarkesh.com/)** · Interviews on automating AI research — The claim, and the people who doubt it

### Continual learning & test-time training  ·  Deep

**Question.** How do models keep learning after pretraining without catastrophic forgetting or exploding KV caches?  
**You have it when** you can explain test-time training (updating fast weights on the context), conditional memory modules, and why bridging static parametric weights with lifelong memory is the next paradigm shift.  
**Now (Nov 2026).** Test-time training (TTT-E2E, In-Place TTT), Titans/Nested Learning and Engram conditional memory show that updating fast parameters or O(1) memory tables at inference time can rival long-context attention.  
**Needs.** Hybrid & sub-quadratic architectures · Position & long context · Pretrain-then-finetune: BERT, GPT, T5  
**Unlocks.** Continual-learning & ephemeral software  

**Papers.**

- ★ [Learning to (Learn at Test Time): RNNs with Expressive Hidden States](https://arxiv.org/abs/2407.04620) — Yu Sun et al. (2024). Makes the hidden state itself a small neural network trained by self-supervised gradient steps at test time.
- ★ [Continual Learning for Large Language Models: A Survey](https://arxiv.org/abs/2402.01364) — Tongtong Wu et al. (2024). Surveys continual pretraining, instruction tuning, alignment and model editing vs RAG.
- [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663) — Behrouz, Zhong & Mirrokni (2024). A neural long-term memory module updated by surprise gradients at inference time (NeurIPS 2025), scaling beyond 2M tokens.
- [Nested Learning: The Illusion of Deep Learning Architectures](https://arxiv.org/abs/2512.24695) — Behrouz et al. (2025). Frames architectures and optimisers as nested multi-timescale associative memories (NeurIPS 2025) to address continual learning.
- [End-to-End Test-Time Training for Long Context](https://arxiv.org/abs/2512.23675) — Tandon et al. (2025). Compresses long context into fast weights via end-to-end meta-learned test-time gradient steps instead of growing a KV cache.
- [Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models](https://arxiv.org/abs/2601.07372) — Cheng et al. (DeepSeek) (2026). Engram: O(1) hashed N-gram memory tables paired with MoE as a second axis of sparsity (ACL 2026); offloads static recall out of attention.
- [In-Place Test-Time Training](https://arxiv.org/abs/2604.06169) — Feng et al. (2026). Turns existing MLP blocks into test-time fast-weight learners without changing the Transformer backbone (ICLR 2026 Oral).

**Where it is taught.**

- *Open courses & repos*
  - **[TTT-LM PyTorch](https://github.com/test-time-training/ttt-lm-pytorch)** · TTT-LM PyTorch repo — Reference implementation of test-time training layers
- *Blogs, podcasts & trackers*
  - **[Ahead of AI](https://magazine.sebastianraschka.com/)** · 2026 research papers · memory & TTT — Summaries of Engram, Titans and test-time adaptation

## Paper lineages

How the load-bearing papers build on each other. The timeline view draws these as lines.

- **The Transformer line.** From a neural LM to GPT-4: each step keeps the previous one's core and scales it.  
  [Neural LM](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf) (2003) → [Attention (Bahdanau)](https://arxiv.org/abs/1409.0473) (2015) → [Transformer](https://arxiv.org/abs/1706.03762) (2017) → [GPT-1](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) (2018) → [GPT-2](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (2019) → [GPT-3](https://arxiv.org/abs/2005.14165) (2020) → [InstructGPT](https://arxiv.org/abs/2203.02155) (2022) → [GPT-4](https://arxiv.org/abs/2303.08774) (2023) → [Llama 3](https://arxiv.org/abs/2407.21783) (2024)
- **The scaling line.** Budgets, not intuitions: how big, how many tokens, how sparse.  
  [Scaling laws](https://arxiv.org/abs/2001.08361) (2020) → [Chinchilla](https://arxiv.org/abs/2203.15556) (2022) → [LLaMA](https://arxiv.org/abs/2302.13971) (2023) → [Mixtral](https://arxiv.org/abs/2401.04088) (2024) → [DeepSeek-V3](https://arxiv.org/abs/2412.19437) (2024) → [Engram (cond. memory)](https://arxiv.org/abs/2601.07372) (2026) → [Nemotron 3](https://arxiv.org/abs/2604.12374) (2026) → [DeepSeek-V4](https://arxiv.org/abs/2606.19348) (2026)
- **The alignment line.** Preferences become a loss; then the reward model disappears.  
  [Deep RL from prefs](https://arxiv.org/abs/1706.03741) (2017) → [Summarize from feedback](https://arxiv.org/abs/2009.01325) (2020) → [InstructGPT](https://arxiv.org/abs/2203.02155) (2022) → [Constitutional AI](https://arxiv.org/abs/2212.08073) (2022) → [DPO](https://arxiv.org/abs/2305.18290) (2023) → [Tulu 3](https://arxiv.org/abs/2411.15124) (2024)
- **The reasoning line.** From 'think step by step' to RL that pays for correct answers.  
  [GSM8K](https://arxiv.org/abs/2110.14168) (2021) → [Chain of thought](https://arxiv.org/abs/2201.11903) (2022) → [Self-consistency](https://arxiv.org/abs/2203.11171) (2022) → [Let's verify step by step](https://arxiv.org/abs/2305.20050) (2023) → [Test-time compute](https://arxiv.org/abs/2408.03314) (2024) → [GRPO (DeepSeekMath)](https://arxiv.org/abs/2402.03300) (2024) → [DeepSeek-R1](https://arxiv.org/abs/2501.12948) (2025) → [DAPO](https://arxiv.org/abs/2503.14476) (2025) → [Absolute Zero (AZR)](https://arxiv.org/abs/2505.03335) (2025) → [GSPO](https://arxiv.org/abs/2507.18071) (2025) → [Nemotron-Cascade 2](https://arxiv.org/abs/2603.19220) (2026)
- **Retrieval → context.** From finding passages to engineering the whole window.  
  [BM25](https://doi.org/10.1561/1500000019) (2009) → [DPR](https://arxiv.org/abs/2004.04906) (2020) → [RAG](https://arxiv.org/abs/2005.11401) (2020) → [Lost in the middle](https://arxiv.org/abs/2307.03172) (2023) → [MemGPT](https://arxiv.org/abs/2310.08560) (2023) → [Context-eng. survey](https://arxiv.org/abs/2507.13334) (2025) → [Context Rot](https://research.trychroma.com/context-rot) (2025) → [ACE](https://arxiv.org/abs/2510.04618) (2025) → [Recursive LMs](https://arxiv.org/abs/2512.24601) (2025)
- **Agents → harness → loop → graph.** The ladder, in papers: the unit being engineered keeps growing.  
  [ReAct](https://arxiv.org/abs/2210.03629) (2022) → [Reflexion](https://arxiv.org/abs/2303.11366) (2023) → [Self-Refine](https://arxiv.org/abs/2303.17651) (2023) → [SWE-agent](https://arxiv.org/abs/2405.15793) (2024) → [AlphaEvolve](https://arxiv.org/abs/2506.13131) (2025) → [Better harnesses](https://arxiv.org/abs/2607.08938) (2026) → [Graph-eng. survey](https://arxiv.org/abs/2608.21156) (2026) → [Loop engineering](https://arxiv.org/abs/2608.21884) (2026)
- **The efficiency line.** Memory, not FLOPs, is the bottleneck — kernels and caches follow.  
  [Roofline](https://doi.org/10.1145/1498765.1498785) (2009) → [FlashAttention](https://arxiv.org/abs/2205.14135) (2022) → [PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180) (2023) → [Mooncake](https://arxiv.org/abs/2407.00079) (2024) → [FlashAttention-3](https://arxiv.org/abs/2407.08608) (2024) → [FlashInfer](https://arxiv.org/abs/2501.01005) (2025) → [EAGLE-3](https://arxiv.org/abs/2503.01840) (2025) → [FlashAttention-4](https://arxiv.org/abs/2603.05451) (2026) → [Speculative Spec. Dec.](https://arxiv.org/abs/2603.03251) (2026)
- **Beyond attention.** Recurrence returns, then merges with attention.  
  [Linear attention](https://arxiv.org/abs/2006.16236) (2020) → [S4](https://arxiv.org/abs/2111.00396) (2021) → [Mamba](https://arxiv.org/abs/2312.00752) (2023) → [Mamba-2](https://arxiv.org/abs/2405.21060) (2024) → [Gated DeltaNet](https://arxiv.org/abs/2412.06464) (2024) → [Titans (test-time mem)](https://arxiv.org/abs/2501.00663) (2024) → [Mamba-3](https://arxiv.org/abs/2603.15569) (2026) → [Nemotron 3](https://arxiv.org/abs/2604.12374) (2026) → [Gated DeltaNet-2](https://arxiv.org/abs/2605.22791) (2026) → [Qwen3.8-Next](https://arxiv.org/abs/2608.30320) (2026)
- **The interpretability line.** From circuits drawn by hand to features found by dictionary learning, then whole computations traced.  
  [Circuits](https://transformer-circuits.pub/2021/framework/index.html) (2021) → [Superposition](https://arxiv.org/abs/2209.10652) (2022) → [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html) (2023) → [Scaling Monosemanticity](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html) (2024) → [Biology of an LLM](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) (2025) → [Circuit Tracing](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) (2025) → [Mech. data attribution](https://arxiv.org/abs/2601.21996) (2026) → [VLM Circuit Tracing](https://arxiv.org/abs/2602.20330) (2026)
- **The diffusion line.** Denoising learns images; then the same idea, made discrete and block-cached, learns text.  
  [DDPM](https://arxiv.org/abs/2006.11239) (2020) → [Score SDEs](https://arxiv.org/abs/2011.13456) (2020) → [Latent diffusion](https://arxiv.org/abs/2112.10752) (2021) → [Flow matching](https://arxiv.org/abs/2210.02747) (2022) → [SEDD](https://arxiv.org/abs/2310.16834) (2023) → [MDLM](https://arxiv.org/abs/2406.07524) (2024) → [LLaDA](https://arxiv.org/abs/2502.09992) (2025) → [Block Diffusion](https://arxiv.org/abs/2503.09573) (2025) → [Fast-dLLM](https://arxiv.org/abs/2505.22618) (2025) → [Mercury](https://arxiv.org/abs/2506.17298) (2025) → [DiffusionGemma](https://arxiv.org/abs/2608.00146) (2026)
- **The evaluation line.** From multiple-choice knowledge to hours-long interactive tasks: the benchmark keeps moving to where models still fail.  
  [MMLU](https://arxiv.org/abs/2009.03300) (2020) → [HumanEval](https://arxiv.org/abs/2107.03374) (2021) → [HELM](https://arxiv.org/abs/2211.09110) (2022) → [SWE-bench](https://arxiv.org/abs/2310.06770) (2023) → [GAIA](https://arxiv.org/abs/2311.12983) (2023) → [τ-bench](https://arxiv.org/abs/2406.12045) (2024) → [FrontierMath](https://arxiv.org/abs/2411.04872) (2024) → [METR time horizons](https://arxiv.org/abs/2503.14499) (2025) → [SWE-Bench Pro](https://arxiv.org/abs/2509.16941) (2025) → [Terminal-Bench](https://arxiv.org/abs/2601.11868) (2026) → [ARC-AGI-3](https://arxiv.org/abs/2603.24621) (2026) → [Agents' Last Exam](https://arxiv.org/abs/2606.05405) (2026)
- **Test-time learning & conditional memory.** Moving beyond static weights and quadratic KV caches: fast weights updated at test time and O(1) memory lookups.  
  [Titans (test-time mem)](https://arxiv.org/abs/2501.00663) (2024) → [Nested Learning](https://arxiv.org/abs/2512.24695) (2025) → [TTT-E2E](https://arxiv.org/abs/2512.23675) (2025) → [Engram (cond. memory)](https://arxiv.org/abs/2601.07372) (2026) → [TTT-Discover](https://arxiv.org/abs/2601.16175) (2026) → [In-Place TTT](https://arxiv.org/abs/2604.06169) (2026)
- **The agentic RL line.** Training the model inside real multi-turn tool and code environments instead of only prompting it.  
  [SWE-Gym](https://arxiv.org/abs/2412.21139) (2024) → [SWE-RL](https://arxiv.org/abs/2502.18449) (2025) → [RAGEN](https://arxiv.org/abs/2504.20073) (2025) → [Kimi K2](https://arxiv.org/abs/2507.20534) (2025) → [Self-Play SWE-RL](https://arxiv.org/abs/2512.18552) (2025) → [Agent World Model](https://arxiv.org/abs/2602.10090) (2026) → [RAGEN-2](https://arxiv.org/abs/2604.06268) (2026) → [Skill Self-Play](https://arxiv.org/abs/2607.22529) (2026)
- **World models & physical AI.** From representation prediction and video simulation to generalist robot foundation models.  
  [JEPA](https://openreview.net/forum?id=BZ5a1r-kVsf) (2022) → [RT-2](https://arxiv.org/abs/2307.15818) (2023) → [Genie](https://arxiv.org/abs/2402.15391) (2024) → [π0](https://arxiv.org/abs/2410.24164) (2024) → [Cosmos 1](https://arxiv.org/abs/2501.03575) (2025) → [V-JEPA 2](https://arxiv.org/abs/2506.09985) (2025) → [π0.7](https://arxiv.org/abs/2604.15483) (2026) → [Cosmos 3](https://arxiv.org/abs/2606.02800) (2026) → [Interactive Cosmos](https://arxiv.org/abs/2611.06627) (2026)
- **Statistical ML & foundations.** From information theory and VC dimension to SVMs, ensembles, variational inference, and tabular foundation models.  
  [Information theory](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) (1948) → [VC dimension](https://doi.org/10.1137/1116025) (1971) → [EM algorithm](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x) (1977) → [PAC learning](https://doi.org/10.1145/1968.1972) (1984) → [SVM](https://doi.org/10.1007/BF00994018) (1995) → [Random Forests](https://doi.org/10.1023/A:1010933404324) (2001) → [Gradient boosting](https://doi.org/10.1214/aos/1013203451) (2001) → [XGBoost](https://arxiv.org/abs/1603.02754) (2016) → [SHAP](https://arxiv.org/abs/1705.07874) (2017) → [Double descent](https://arxiv.org/abs/1912.02292) (2019) → [TabPFN v2](https://www.nature.com/articles/s41586-024-08328-6) (2025)
- **Vision & self-supervised learning.** From LeNet and AlexNet to ResNet, Vision Transformers, contrastive/masked SSL, SAM, and DINOv3.  
  [LeNet](https://doi.org/10.1109/5.726791) (1998) → [AlexNet](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) (2012) → [ResNet](https://arxiv.org/abs/1512.03385) (2015) → [ViT](https://arxiv.org/abs/2010.11929) (2020) → [SimCLR](https://arxiv.org/abs/2002.05709) (2020) → [CLIP](https://arxiv.org/abs/2103.00020) (2021) → [MAE](https://arxiv.org/abs/2111.06377) (2021) → [Segment Anything](https://arxiv.org/abs/2304.02643) (2023) → [DINOv2](https://arxiv.org/abs/2304.07193) (2023) → [DINOv3](https://arxiv.org/abs/2508.10104) (2025)

## Eras and events

- **Statistical ML** (1940–2011): Hand-designed features; SVMs, trees, n-grams.
- **Deep learning** (2012–2016): GPUs + backprop: AlexNet, word2vec, seq2seq, ResNet.
- **Transformers & pretraining** (2017–2019): Attention, then BERT and GPT-2: pretrain once, adapt everywhere.
- **Scale** (2020–2021): GPT-3, scaling laws, in-context learning.
- **Alignment & chat** (2022–2023): InstructGPT → ChatGPT; RAG and agents begin.
- **Reasoning & open weights** (2024–2025): RL with verifiable rewards, test-time compute, open frontier models.
- **Agents & harnesses** (2025–2026): Context → harness → loop → graph engineering.

Events on the timeline: ChatGPT (2022-11) · GPT-4 (2023-03) · o1 · reasoning models (2024-09) · MCP launched (2024-11) · DeepSeek-R1 open (2025-01) · Claude Code preview (2025-02) · “Context engineering” (2025-06) · Engram · cond. memory (2026-01) · “Harness engineering” (2026-02) · FlashAttention-4 · A2A 1.0 (2026-03) · DeepSeek-V4 open (2026-04) · “Loop engineering” · Cosmos 3 (2026-06) · MCP 2026-07-28 (2026-07) · “Graph engineering” (2026-07) · GPT-6 (2026-09).

## Pioneers of the field

61 pioneering researchers, authors, and engineers acknowledged across every category of the Atlas.

### Machine Learning & Foundations

The mathematicians, statisticians, and RL founders who built statistical learning, causality, ensembles, and reinforcement learning.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Alan Turing** 🏆 | 1930s–1954 · University of Cambridge · Manchester | Computability, the Turing machine & 'Computing Machinery and Intelligence' (1950) | [Turing Test](https://doi.org/10.1093/mind/LIX.236.433) (1950) | [Scholar](https://scholar.google.com/citations?user=VWCHlwkAAAAJ) · [Web](http://www.turingarchive.org/) · [Wiki](https://en.wikipedia.org/wiki/Alan_Turing) |
| **Claude Shannon** 🏆 | 1940s–1960s · Bell Labs · MIT | Information theory, entropy, cross-entropy & bit-level communication | [Information theory](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) (1948) | [Wiki](https://en.wikipedia.org/wiki/Claude_Shannon) |
| **Vladimir Vapnik** 🏆 | 1960s–2000s · AT&T Bell Labs · Columbia | VC dimension, statistical learning theory & Support Vector Machines | [VC dimension](https://doi.org/10.1137/1116025) (1971) · [SVM](https://doi.org/10.1007/BF00994018) (1995) | [Scholar](https://scholar.google.com/citations?user=vtegaJgAAAAJ) · [Wiki](https://en.wikipedia.org/wiki/Vladimir_Vapnik) |
| **Leslie Valiant** 🏆 | 1980s–2000s · Harvard University | PAC learning & computational learning theory | [PAC learning](https://doi.org/10.1145/1968.1972) (1984) | [Scholar](https://scholar.google.com/citations?user=H509xdsAAAAJ) · [Web](https://people.seas.harvard.edu/~valiant/) · [Wiki](https://en.wikipedia.org/wiki/Leslie_Valiant) |
| **Judea Pearl** 🏆 | 1980s–present · UCLA | Bayesian networks, belief propagation & causal do-calculus | [Bayesian networks](https://dl.acm.org/doi/book/10.5555/534975) (1988) · [do-calculus](https://doi.org/10.1093/biomet/82.4.669) (1995) | [X](https://x.com/yudapearl) · [Scholar](https://scholar.google.com/citations?user=bAipNH8AAAAJ) · [Web](http://bayes.cs.ucla.edu/jp_home.html) · [Wiki](https://en.wikipedia.org/wiki/Judea_Pearl) |
| **Leo Breiman** 🏆 | 1980s–2005 · UC Berkeley | CART decision trees, bagging & Random Forests | [Random Forests](https://doi.org/10.1023/A:1010933404324) (2001) · [Statistical Modeling](https://doi.org/10.1214/ss/1009213726) (2001) | [Scholar](https://scholar.google.com/citations?user=mXSv_1UAAAAJ) · [Wiki](https://en.wikipedia.org/wiki/Leo_Breiman) |
| **Jerome Friedman** | 1980s–2010s · Stanford University | Gradient Boosting Machines, CART & Elements of Statistical Learning | [Gradient boosting](https://doi.org/10.1214/aos/1013203451) (2001) | [Scholar](https://scholar.google.com/citations?user=3HwRbiQAAAAJ) · [Web](https://profiles.stanford.edu/jerry-friedman) · [Wiki](https://en.wikipedia.org/wiki/Jerome_H._Friedman) |
| **Trevor Hastie & Robert Tibshirani** 🏆 | 1990s–present · Stanford University | GAMs, Lasso (L1 regularization), ESL & ISLR | [Lasso (L1)](https://doi.org/10.1111/j.2517-6161.1996.tb02080.x) (1996) | [Scholar](https://scholar.google.com/citations?user=ZpG_cJwAAAAJ) · [Web](https://profiles.stanford.edu/robert-tibshirani) · [Wiki](https://en.wikipedia.org/wiki/Robert_Tibshirani) |
| **Michael I. Jordan** 🏆 | 1990s–present · UC Berkeley | Graphical models, variational inference, LDA & statistical ML | [LDA](https://jmlr.org/papers/v3/blei03a.html) (2003) · [TRPO](https://arxiv.org/abs/1502.05477) (2015) | [Scholar](https://scholar.google.com/citations?user=yxUduqMAAAAJ) · [Web](https://people.eecs.berkeley.edu/~jordan/) · [Wiki](https://en.wikipedia.org/wiki/Michael_I._Jordan) |
| **Bernhard Schölkopf** 🏆 | 1990s–present · Max Planck Institute (Tübingen) | Kernel PCA, kernel methods & causal representation learning | [Kernel PCA](https://doi.org/10.1162/089976698300017467) (1998) | [X](https://x.com/bschoelkopf) · [Scholar](https://scholar.google.com/citations?user=DZ-fHPgAAAAJ) · [Web](https://is.mpg.de/~bs) · [Wiki](https://en.wikipedia.org/wiki/Bernhard_Sch%C3%B6lkopf) |
| **Christopher M. Bishop** 🏆 | 1990s–present · Microsoft Research AI4Science | Pattern Recognition and Machine Learning (PRML) & probabilistic ML | [Mixture Density Nets](https://publications.aston.ac.uk/id/eprint/373/) (1994) | [X](https://x.com/ChrisBishopMSFT) · [Scholar](https://scholar.google.com/citations?user=gsr-K3ADUvAC) · [Web](https://www.microsoft.com/en-us/research/people/cmbishop/) · [Wiki](https://en.wikipedia.org/wiki/Christopher_Bishop) |
| **Kevin P. Murphy** | 2000s–present · Google DeepMind | Probabilistic Machine Learning (PML 1 & 2) & graphical models | [Murphy · PML 1](https://probml.github.io/pml-book/book1.html) · [Murphy · PML 2](https://probml.github.io/pml-book/book2.html) | [X](https://x.com/sirbayes) · [GitHub](https://github.com/probml) · [Web](https://probml.github.io/pml-book/) · [Wiki](https://en.wikipedia.org/wiki/Kevin_P._Murphy) |
| **David Blei** 🏆 | 2000s–present · Columbia University | Latent Dirichlet Allocation & scalable variational inference | [LDA](https://jmlr.org/papers/v3/blei03a.html) (2003) · [Variational inference](https://arxiv.org/abs/1601.00670) (2017) | [Scholar](https://scholar.google.com/citations?user=8OYE6iEAAAAJ) · [Web](http://www.cs.columbia.edu/~blei/) · [Wiki](https://en.wikipedia.org/wiki/David_Blei) |
| **Tianqi Chen** | 2014–present · CMU · OctoAI / NVIDIA | XGBoost, TVM & MLC-LLM | [XGBoost](https://arxiv.org/abs/1603.02754) (2016) | [X](https://x.com/tqchenml) · [GitHub](https://github.com/tqchen) · [Scholar](https://scholar.google.com/citations?user=7nlvOMQAAAAJ) · [Web](https://tqchen.com/) |
| **Richard Sutton & Andrew Barto** 🏆 | 1980s–present · University of Alberta · UMass Amherst | Temporal-difference learning, policy gradients & Reinforcement Learning textbook | [TD(λ)](https://doi.org/10.1007/BF00115009) (1988) · [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019) | [Scholar](https://scholar.google.com/citations?user=6m4wv6gAAAAJ) · [Web](http://incompleteideas.net/) · [Wiki](https://en.wikipedia.org/wiki/Richard_S._Sutton) |

### Deep Learning, Vision & Generative

The pioneers of backpropagation, neural architectures, computer vision, geometric deep learning, and generative modeling.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Frank Rosenblatt** | 1957–1971 · Cornell Aeronautical Laboratory | The Perceptron & hardware neural learning | [Perceptron](https://doi.org/10.1037/h0042519) (1958) | [Wiki](https://en.wikipedia.org/wiki/Frank_Rosenblatt) |
| **Geoffrey Hinton** 🏆 | 1980s–present · University of Toronto | Backpropagation, Boltzmann machines, AlexNet, Dropout, t-SNE & distillation | [Backprop](https://doi.org/10.1038/323533a0) (1986) · [t-SNE](https://jmlr.org/papers/v9/vandermaaten08a.html) (2008) · [AlexNet](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) (2012) · [Dropout](https://jmlr.org/papers/v15/srivastava14a.html) (2014) (+3) | [X](https://x.com/geoffreyhinton) · [Scholar](https://scholar.google.com/citations?user=JicYPdAAAAAJ) · [Web](https://www.cs.toronto.edu/~hinton/) · [Wiki](https://en.wikipedia.org/wiki/Geoffrey_Hinton) |
| **Yann LeCun** 🏆 | 1980s–present · NYU · Meta FAIR | Convolutional neural networks (LeNet), energy-based models & JEPA | [LeNet](https://doi.org/10.1109/5.726791) (1998) · [JEPA](https://openreview.net/forum?id=BZ5a1r-kVsf) (2022) · [V-JEPA 2](https://arxiv.org/abs/2506.09985) (2025) | [X](https://x.com/ylecun) · [Scholar](https://scholar.google.com/citations?user=WLN3QrAAAAAJ) · [LinkedIn](https://www.linkedin.com/in/yann-lecun/) · [Web](http://yann.lecun.com/) · [Wiki](https://en.wikipedia.org/wiki/Yann_LeCun) |
| **Yoshua Bengio** 🏆 | 1990s–present · Mila · Université de Montréal | Neural language models, attention (Bahdanau), GANs & Deep Learning book | [LeNet](https://doi.org/10.1109/5.726791) (1998) · [Neural LM](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf) (2003) · [Xavier init](https://proceedings.mlr.press/v9/glorot10a.html) (2010) · [GAN](https://arxiv.org/abs/1406.2661) (2014) (+1) | [X](https://x.com/Yoshua_Bengio) · [Scholar](https://scholar.google.com/citations?user=kukA0LcAAAAJ) · [LinkedIn](https://www.linkedin.com/in/yoshuabengio/) · [Web](https://yoshuabengio.org/) · [Wiki](https://en.wikipedia.org/wiki/Yoshua_Bengio) |
| **Sepp Hochreiter & Jürgen Schmidhuber** | 1990s–present · JKU Linz · IDSIA / KAUST | Long Short-Term Memory (LSTM) & vanishing-gradient analysis | [Long Short-Term Memory](https://doi.org/10.1162/neco.1997.9.8.1735) (1997) | [X](https://x.com/SchmidhuberAI) · [Scholar](https://scholar.google.com/citations?user=gLnCTgIAAAAJ) · [Wiki](https://en.wikipedia.org/wiki/Long_short-term_memory) |
| **Fei-Fei Li** 🏆 | 2009–present · Stanford University · World Labs | ImageNet, spatial intelligence & Stanford CS231n | [ImageNet](https://doi.org/10.1109/CVPR.2009.5206848) (2009) · [Visual-Semantic Align](https://arxiv.org/abs/1412.2306) (2014) | [X](https://x.com/drfeifei) · [Scholar](https://scholar.google.com/citations?user=rDfyQnIAAAAJ) · [LinkedIn](https://www.linkedin.com/in/fei-fei-li-4541247/) · [Web](https://profiles.stanford.edu/fei-fei-li) · [Wiki](https://en.wikipedia.org/wiki/Fei-Fei_Li) |
| **Kaiming He** 🏆 | 2015–present · MIT (formerly Meta FAIR / MSRA) | ResNet, Mask R-CNN, MoCo & Masked Autoencoders (MAE) | [He init](https://arxiv.org/abs/1502.01852) (2015) · [ResNet](https://arxiv.org/abs/1512.03385) (2015) · [Mask R-CNN](https://arxiv.org/abs/1703.06870) (2017) · [MAE](https://arxiv.org/abs/2111.06377) (2021) | [GitHub](https://github.com/KaimingHe) · [Scholar](https://scholar.google.com/citations?user=DhtAFkwAAAAJ) · [Web](https://people.csail.mit.edu/kaiming/) · [Wiki](https://en.wikipedia.org/wiki/Kaiming_He) |
| **Ian Goodfellow** | 2014–present · DeepMind (formerly OpenAI / Google) | Generative Adversarial Networks (GANs), adversarial examples & Deep Learning book | [GAN](https://arxiv.org/abs/1406.2661) (2014) | [X](https://x.com/goodfellow_ian) · [GitHub](https://github.com/goodfeli) · [Scholar](https://scholar.google.com/citations?user=iYN86KEAAAAJ) · [Web](http://www.iangoodfellow.com/) · [Wiki](https://en.wikipedia.org/wiki/Ian_Goodfellow) |
| **Diederik P. Kingma** | 2013–present · Anthropic (formerly OpenAI / Google) | Variational Autoencoders (VAE) & the Adam optimizer | [VAE](https://arxiv.org/abs/1312.6114) (2013) · [Adam](https://arxiv.org/abs/1412.6980) (2014) | [X](https://x.com/dpkingma) · [GitHub](https://github.com/dpkingma) · [Scholar](https://scholar.google.com/citations?user=yyIoQu4AAAAJ) · [LinkedIn](https://www.linkedin.com/in/durk-kingma-58b3564/) · [Web](https://dpkingma.com/) |
| **Michael Bronstein** | 2016–present · University of Oxford · AITHYRA | Geometric Deep Learning & graph neural networks | [Geometric DL](https://arxiv.org/abs/2104.13478) (2021) | [Scholar](https://scholar.google.com/citations?user=UU3N6-UAAAAJ) · [Web](https://www.cs.ox.ac.uk/people/michael.bronstein/) · [Wiki](https://en.wikipedia.org/wiki/Michael_Bronstein) |
| **Jonathan Ho & Yang Song** | 2020–present · Google DeepMind · OpenAI | DDPM, score-based SDEs & modern diffusion models | [DDPM](https://arxiv.org/abs/2006.11239) (2020) · [Score SDEs](https://arxiv.org/abs/2011.13456) (2020) | [X](https://x.com/DrYangSong) · [GitHub](https://github.com/yang-song) · [Scholar](https://scholar.google.com/citations?user=o_J2CroAAAAJ) · [Web](https://yang-song.net/) |
| **David Silver** 🏆 | 2013–present · Google DeepMind · UCL | DQN, AlphaGo, AlphaZero & model-based search | [DQN](https://arxiv.org/abs/1312.5602) (2013) · [AlphaGo](https://www.nature.com/articles/nature16961) (2016) · [AlphaZero](https://arxiv.org/abs/1712.01815) (2017) | [Scholar](https://scholar.google.com/citations?user=-8DNE4UAAAAJ) · [Web](https://www.davidsilver.uk/) · [Wiki](https://en.wikipedia.org/wiki/David_Silver_(computer_scientist)) |
| **John Schulman** | 2015–present · Thinking Machines (formerly OpenAI / Anthropic) | TRPO, PPO & RLHF for ChatGPT | [TRPO](https://arxiv.org/abs/1502.05477) (2015) · [PPO](https://arxiv.org/abs/1707.06347) (2017) · [InstructGPT](https://arxiv.org/abs/2203.02155) (2022) | [GitHub](https://github.com/joschu) · [Web](http://joschu.net/) · [Wiki](https://en.wikipedia.org/wiki/John_Schulman) |

### NLP & Language Models

The linguists and researchers behind information retrieval, neural language models, attention, and the Transformer.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Karen Spärck Jones** 🏆 | 1970s–2000s · University of Cambridge | Inverse Document Frequency (IDF) & probabilistic information retrieval | [IDF / TF-IDF](https://doi.org/10.1108/eb026526) (1972) | [Web](https://www.cl.cam.ac.uk/archive/ksj21/) · [Wiki](https://en.wikipedia.org/wiki/Karen_Sp%C3%A4rck_Jones) |
| **Dan Jurafsky & Christopher Manning** 🏆 | 1990s–present · Stanford University | Speech & Language Processing (SLP3), GloVe & Stanford CS224N | [GloVe](https://aclanthology.org/D14-1162/) (2014) · [DPO](https://arxiv.org/abs/2305.18290) (2023) | [X](https://x.com/chrmanning) · [Scholar](https://scholar.google.com/citations?user=1zmDOdwAAAAJ) · [Web](https://web.stanford.edu/~jurafsky/) · [Wiki](https://en.wikipedia.org/wiki/Christopher_D._Manning) |
| **Tomas Mikolov** | 2010–present · Google · Meta · CIIRC | RNN language models & word2vec | [word2vec](https://arxiv.org/abs/1301.3781) (2013) · [word2vec (neg. sampling)](https://arxiv.org/abs/1310.4546) (2013) | [GitHub](https://github.com/tmikolov) · [Scholar](https://scholar.google.com/citations?user=oBu8kMMAAAAJ) · [Wiki](https://en.wikipedia.org/wiki/Tom%C3%A1%C5%A1_Mikolov) |
| **Dzmitry Bahdanau** | 2014–present · ServiceNow (formerly Mila) | Neural attention mechanism for sequence-to-sequence models | [Attention (Bahdanau)](https://arxiv.org/abs/1409.0473) (2015) | [GitHub](https://github.com/rizar) · [Web](https://rizar.github.io/) |
| **Ashish Vaswani, Noam Shazeer & Transformer Co-Authors** 🏆 | 2017–present · Google Brain / Google Research | The Transformer ('Attention Is All You Need'), Sparse MoE, MQA & SwiGLU | [Transformer](https://arxiv.org/abs/1706.03762) (2017) · [Sparse MoE](https://arxiv.org/abs/1701.06538) (2017) · [Multi-query attention](https://arxiv.org/abs/1911.02150) (2019) · [SwiGLU](https://arxiv.org/abs/2002.05202) (2020) (+1) | [X](https://x.com/NoamShazeer) · [Scholar](https://scholar.google.com/citations?user=wsGvgA8AAAAJ) · [Wiki](https://en.wikipedia.org/wiki/Noam_Shazeer) |
| **Jacob Devlin** 🏆 | 2018–present · Google | BERT & masked language modeling | [BERT](https://arxiv.org/abs/1810.04805) (2018) | [GitHub](https://github.com/google-research/bert) |

### Large Language Models & Systems

The architects of scaling laws, GPT/open-weight LLMs, high-efficiency GPU kernels, serving engines, and modern post-training.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Ilya Sutskever** | 2012–present · SSI (formerly OpenAI / Google Brain) | AlexNet, seq2seq, scaling laws & GPT series | [AlexNet](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) (2012) · [word2vec (neg. sampling)](https://arxiv.org/abs/1310.4546) (2013) · [Dropout](https://jmlr.org/papers/v15/srivastava14a.html) (2014) · [seq2seq](https://arxiv.org/abs/1409.3215) (2014) (+3) | [X](https://x.com/ilyasut) · [Scholar](https://scholar.google.com/citations?user=x04W_mMAAAAJ) · [LinkedIn](https://www.linkedin.com/in/ilya-sutskever/) · [Wiki](https://en.wikipedia.org/wiki/Ilya_Sutskever) |
| **Alec Radford** | 2015–present · Independent (formerly OpenAI) | GPT-1, GPT-2, GPT-3, CLIP & Whisper | [PPO](https://arxiv.org/abs/1707.06347) (2017) · [GPT-1](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) (2018) · [GPT-2](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) (2019) · [GPT-3](https://arxiv.org/abs/2005.14165) (2020) (+2) | [X](https://x.com/AlecRad) · [GitHub](https://github.com/Newmu) · [Scholar](https://scholar.google.com/citations?user=dOad5HoAAAAJ) · [Web](https://newmu.github.io/) · [Wiki](https://en.wikipedia.org/wiki/Alec_Radford) |
| **Jared Kaplan & Jordan Hoffmann** | 2020–present · Anthropic · Google DeepMind | Neural Scaling Laws & Chinchilla compute-optimal scaling | [Scaling laws](https://arxiv.org/abs/2001.08361) (2020) · [Chinchilla](https://arxiv.org/abs/2203.15556) (2022) | [Wiki](https://en.wikipedia.org/wiki/Neural_scaling_law) |
| **Andrej Karpathy** | 2015–present · Eureka Labs (formerly OpenAI / Tesla / Stanford) | CS231n, Zero to Hero, llm.c, nanochat & 'vibe coding' / autoresearch | [Visual-Semantic Align](https://arxiv.org/abs/1412.2306) (2014) | [X](https://x.com/karpathy) · [GitHub](https://github.com/karpathy) · [Scholar](https://scholar.google.com/citations?user=l8WuQJgAAAAJ) · [Web](https://karpathy.ai/) · [Wiki](https://en.wikipedia.org/wiki/Andrej_Karpathy) |
| **Tri Dao** | 2022–present · Princeton · Together AI | FlashAttention 1–4 & Mamba-2 | [FlashAttention](https://arxiv.org/abs/2205.14135) (2022) · [FlashAttention-2](https://arxiv.org/abs/2307.08691) (2023) · [Mamba](https://arxiv.org/abs/2312.00752) (2023) · [FlashAttention-3](https://arxiv.org/abs/2407.08608) (2024) (+3) | [X](https://x.com/tri_dao) · [GitHub](https://github.com/tridao) · [Scholar](https://scholar.google.com/citations?user=NQRw0bQAAAAJ) · [Web](https://tridao.me/) |
| **Albert Gu** | 2021–present · CMU · Cartesia | S4 & Mamba selective state-space models | [S4](https://arxiv.org/abs/2111.00396) (2021) · [Mamba](https://arxiv.org/abs/2312.00752) (2023) · [Mamba-2](https://arxiv.org/abs/2405.21060) (2024) | [X](https://x.com/_albertgu) · [GitHub](https://github.com/albertfgu) · [Scholar](https://scholar.google.com/citations?user=DVCHv1kAAAAJ) · [Web](https://goombalab.github.io/) |
| **Woosuk Kwon & Ion Stoica (vLLM)** | 2023–present · UC Berkeley · vLLM | PagedAttention & high-throughput LLM serving (vLLM) | [PagedAttention (vLLM)](https://arxiv.org/abs/2309.06180) (2023) | [X](https://x.com/woosuk_k) · [GitHub](https://github.com/WoosukKwon) · [Scholar](https://scholar.google.com/citations?user=_AT3eUcAAAAJ) · [LinkedIn](https://www.linkedin.com/in/woosuk-kwon-986551262/) · [Web](https://woosuk.me) |
| **Wenfeng Liang & DeepSeek Research Team** | 2024–present · DeepSeek AI | MLA, DeepSeekMoE, GRPO, DeepSeek-R1 & Engram conditional memory | [DeepSeekMoE](https://arxiv.org/abs/2401.06066) (2024) · [GRPO (DeepSeekMath)](https://arxiv.org/abs/2402.03300) (2024) · [DeepSeek-V3](https://arxiv.org/abs/2412.19437) (2024) · [DeepSeek-R1](https://arxiv.org/abs/2501.12948) (2025) (+3) | [X](https://x.com/deepseek_ai) · [GitHub](https://github.com/deepseek-ai) · [Web](https://www.deepseek.com/) |
| **Edward J. Hu** | 2021–present · Microsoft Research · Mila | LoRA (Low-Rank Adaptation) & μTransfer (μP) | [LoRA](https://arxiv.org/abs/2106.09685) (2021) · [μP scaling](https://arxiv.org/abs/2203.03466) (2022) | [X](https://x.com/edwardjhu) · [GitHub](https://github.com/edwardjhu) · [Scholar](https://scholar.google.com/citations?user=2eADy_8AAAAJ) · [LinkedIn](https://www.linkedin.com/in/edwardjhu/) · [Web](https://edwardjhu.com/) |

### The Engineering Ladder

The engineers and researchers who named and formalized prompting, context, harness, loop, and graph engineering.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Jason Wei** | 2021–present · Meta · OpenAI (formerly Google Brain) | Chain-of-Thought prompting, FLAN instruction tuning & emergent abilities | [FLAN](https://arxiv.org/abs/2109.01652) (2021) · [Chain of thought](https://arxiv.org/abs/2201.11903) (2022) · [Emergent abilities](https://arxiv.org/abs/2206.07682) (2022) · [BrowseComp](https://arxiv.org/abs/2504.12516) (2025) | [X](https://x.com/_jasonwei) · [Scholar](https://scholar.google.com/citations?user=wA5TK_0AAAAJ) · [Web](https://www.jasonwei.net/) |
| **Anthropic Engineering & Agents Team** | 2024–present · Anthropic | Model Context Protocol (MCP), Building Effective Agents & Context Engineering | [Contextual retrieval](https://www.anthropic.com/news/contextual-retrieval) (2024) · [Alignment faking](https://arxiv.org/abs/2412.14093) (2024) · [Constitutional classifiers](https://arxiv.org/abs/2501.18837) (2025) | [X](https://x.com/AnthropicAI) · [GitHub](https://github.com/anthropics) · [LinkedIn](https://www.linkedin.com/company/anthropicresearch/) · [Web](https://www.anthropic.com/engineering) |
| **Boris Cherny** | 2025–present · Anthropic (Claude Code) | Claude Code, agentic coding harnesses & loop engineering | [Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html) · [Loop-engineering shelf](https://addyosmani.com/blog/loop-engineering/) | [X](https://x.com/bcherny) · [GitHub](https://github.com/bcherny) · [Web](https://borischerny.com) |
| **Harrison Chase & LangChain Team** | 2022–present · LangChain | LangChain, LangGraph & graph engineering for stateful agents | [Graph-engineering shelf](https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph) | [X](https://x.com/hwchase17) · [GitHub](https://github.com/hwchase17) · [LinkedIn](https://www.linkedin.com/company/langchain/) · [Web](https://www.langchain.com/) |

### LLM Applications & AI Engineering

The creators and educators behind RAG, tool-using agents, practical AI engineering, and production systems.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Patrick Lewis** | 2020–present · Cohere (formerly Meta AI) | Retrieval-Augmented Generation (RAG) & Dense Passage Retrieval | [RAG](https://arxiv.org/abs/2005.11401) (2020) · [DPR](https://arxiv.org/abs/2004.04906) (2020) | [X](https://x.com/PSH_Lewis) · [GitHub](https://github.com/patrick-s-h-lewis) |
| **Shunyu Yao** | 2022–present · OpenAI (formerly Princeton) | ReAct, Tree of Thoughts, SWE-bench & τ-bench | [WebShop](https://arxiv.org/abs/2207.01206) (2022) · [ReAct](https://arxiv.org/abs/2210.03629) (2022) · [Tree of Thoughts](https://arxiv.org/abs/2305.10601) (2023) · [SWE-bench](https://arxiv.org/abs/2310.06770) (2023) (+1) | [X](https://x.com/ShunyuYao12) · [GitHub](https://github.com/ysymyth) · [Scholar](https://scholar.google.com/citations?user=qJBXk9cAAAAJ) · [Web](https://ysymyth.github.io/) |
| **Chip Huyen** | 2020–present · Stanford · Claypot AI · Voltron Data | AI Engineering (O'Reilly 2025) & Designing Machine Learning Systems | [Huyen · AI Engineering](https://github.com/chiphuyen/aie-book) · [Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book) | [X](https://x.com/chipro) · [GitHub](https://github.com/chiphuyen) · [LinkedIn](https://www.linkedin.com/in/chiphuyen/) · [Web](https://huyenchip.com/) |
| **Sebastian Raschka** | 2015–present · Ahead of AI · Lightning AI | Build a Large Language Model (From Scratch) & Build a Reasoning Model | [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · [Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch) · [Ahead of AI](https://magazine.sebastianraschka.com/) | [X](https://x.com/rasbt) · [GitHub](https://github.com/rasbt) · [Scholar](https://scholar.google.com/citations?user=X4RCC0IAAAAJ) · [LinkedIn](https://www.linkedin.com/in/sebastianraschka/) · [Web](https://sebastianraschka.com/) |
| **Simon Willison** | 2022–present · Datasette · simonwillison.net | Prompt injection taxonomy, 'lethal trifecta' & open LLM tooling | [Security shelf](https://genai.owasp.org/llm-top-10/) | [X](https://x.com/simonw) · [GitHub](https://github.com/simonw) · [LinkedIn](https://www.linkedin.com/in/simonwillison/) · [Web](https://simonwillison.net/) · [Wiki](https://en.wikipedia.org/wiki/Simon_Willison) |
| **Omar Khattab** | 2020–present · MIT (formerly Stanford) | ColBERT late-interaction retrieval, DSPy & Recursive Language Models | [ColBERT](https://arxiv.org/abs/2004.12832) (2020) · [DSPy](https://arxiv.org/abs/2310.03714) (2023) · [Recursive LMs](https://arxiv.org/abs/2512.24601) (2025) | [X](https://x.com/lateinteraction) · [GitHub](https://github.com/okhat) · [Scholar](https://scholar.google.com/citations?user=Lwr5ozgAAAAJ) · [Web](https://omarkhattab.com/) |

### Evaluation, Safety & Interpretability

The pioneers of mechanistic interpretability, RLHF alignment, red-teaming, security, and rigorous evaluation.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Paul Christiano** | 2017–present · U.S. AISI (formerly OpenAI / ARC) | Deep RL from Human Preferences (RLHF) & scalable oversight | [Deep RL from prefs](https://arxiv.org/abs/1706.03741) (2017) | [X](https://x.com/paulfchristiano) · [GitHub](https://github.com/paulfchristiano) · [Scholar](https://scholar.google.com/citations?user=B7oP0bIAAAAJ) · [Web](https://paulfchristiano.com/) · [Wiki](https://en.wikipedia.org/wiki/Paul_Christiano) |
| **Chris Olah** | 2015–present · Anthropic (formerly OpenAI / Google Brain) | Distill journal, Transformer Circuits, superposition & sparse autoencoders | [Circuits](https://transformer-circuits.pub/2021/framework/index.html) (2021) · [Induction heads](https://arxiv.org/abs/2209.11895) (2022) · [Superposition](https://arxiv.org/abs/2209.10652) (2022) · [Towards Monosemanticity](https://transformer-circuits.pub/2023/monosemantic-features/index.html) (2023) (+3) | [X](https://x.com/ch402) · [GitHub](https://github.com/colah) · [Scholar](https://scholar.google.com/citations?user=6dskOSUAAAAJ) · [Web](https://colah.github.io/) · [Wiki](https://en.wikipedia.org/wiki/Chris_Olah) |
| **Percy Liang** | 2016–present · Stanford University (CRFM) | SQuAD, HELM holistic evaluation, Foundation Models & Stanford CS336 | [SQuAD](https://arxiv.org/abs/1606.05250) (2016) · [HELM](https://arxiv.org/abs/2211.09110) (2022) | [X](https://x.com/percyliang) · [GitHub](https://github.com/percyliang) · [Scholar](https://scholar.google.com/citations?user=pouyVyUAAAAJ) · [Web](https://cs.stanford.edu/~pliang/) · [Wiki](https://en.wikipedia.org/wiki/Percy_Liang) |
| **Hamel Husain & Shreya Shankar** | 2024–present · Parlance Labs · UC Berkeley | Error analysis, calibrated LLM-as-judge & practical AI evaluations | [Who validates?](https://arxiv.org/abs/2404.12272) (2024) | [X](https://x.com/HamelHusain) · [GitHub](https://github.com/hamelsmu) · [Scholar](https://scholar.google.com/citations?user=0WD1nZcAAAAJ) · [LinkedIn](https://www.linkedin.com/in/hamelhusain/) · [Web](https://hamel.dev/) |
| **Nicholas Carlini** | 2017–present · Anthropic (formerly Google DeepMind) | Adversarial ML, training-data extraction & LLM attack evaluation | [LLM Data Extraction](https://arxiv.org/abs/2012.07805) (2020) | [GitHub](https://github.com/carlini) · [Scholar](https://scholar.google.com/citations?user=q4qDvAoAAAAJ) · [Web](https://nicholas.carlini.com/) |

### Multimodal, World Models & Frontier

The researchers pushing beyond static text-only models toward omni-modal systems, diffusion LMs, world models, and automated discovery.

| Pioneer | Era · Affiliation | Signature breakthroughs | Landmark papers | Links |
| --- | --- | --- | --- | --- |
| **Alexey Dosovitskiy** | 2020–present · Inceptive (formerly Google Brain) | Vision Transformer (ViT) | [ViT](https://arxiv.org/abs/2010.11929) (2020) | [GitHub](https://github.com/dosovits) |
| **Sergey Levine** | 2016–present · UC Berkeley · Physical Intelligence | Deep RL (CS285), SAC, RT-2 & generalist robot foundation models (π0) | [TRPO](https://arxiv.org/abs/1502.05477) (2015) · [SAC](https://arxiv.org/abs/1801.01290) (2018) · [RT-2](https://arxiv.org/abs/2307.15818) (2023) · [π0](https://arxiv.org/abs/2410.24164) (2024) | [X](https://x.com/svlevine) · [Scholar](https://scholar.google.com/citations?user=8R35rCwAAAAJ) · [Web](https://people.eecs.berkeley.edu/~svlevine/) · [Wiki](https://en.wikipedia.org/wiki/Sergey_Levine) |
| **Lilian Weng** | 2018–present · Thinking Machines (formerly OpenAI) | Lil'Log surveys on agents, diffusion, inference & safety | [Lil'Log](https://lilianweng.github.io/) | [X](https://x.com/lilianweng) · [GitHub](https://github.com/lilianweng) · [Scholar](https://scholar.google.com/citations?user=dCa-pW8AAAAJ) · [Web](https://lilianweng.github.io/) |

## Courses

172 courses across 28 universities and leading AI platforms. ★ = start here · 🆕 = new or newly public in 2025–26 · ▶ = lecture videos are public (sometimes from an earlier term than the one listed).

### Stanford

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [Stanford CS336 · Language Modeling from Scratch](https://cs336.stanford.edu/) ▶ | Tatsunori Hashimoto & Percy Liang · Spring 2026 | advanced | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning · The Transformer · Tokenization · Pretraining & synthetic data · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Mixture of experts · Scaling laws & compute budgets · Distributed training & precision · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · GPU performance & the roofline · Kernels & FlashAttention · Memory maths & the KV cache · Serving: batching, paging, prefix caching · Decoding, sampling & speculation · Benchmarks & contamination | A1 and A2 plus their lectures; A3–A5 are a next project. |
| ★ [Stanford CME295 · Transformers & Large Language Models](https://cme295.stanford.edu/syllabus/) ▶ | Afshine & Shervine Amidi · Autumn 2026 | intermediate | Reinforcement learning fundamentals · The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning · Distillation & small models · Decoding, sampling & speculation · In-context learning & emergence · Context engineering · Tool use & the agent loop · Benchmarks & contamination · Error analysis & LLM judges · Agent evaluation & reliability · Diffusion language models | L3, L6 and L7 earn their time; the rest is the map you consult. |
| 🆕 [Stanford CS329Z · Engineering AI Agents](https://cs329z.stanford.edu/) ▶ | Diyi Yang, Michael Ryan & John Yang · Fall 2026 | intermediate | Search & retrieval · RAG pipelines · Coding-agent harnesses · Agent evaluation & reliability · Prompt injection & agent security | The lectures that match what you are building. |
| 🆕 [Stanford CS329A · Self-Improving AI Agents](https://cs329a.stanford.edu/) ▶ | Aakanksha Chowdhery & Azalia Mirhoseini · Autumn 2025 | advanced | Training agents (agentic RL) · Loop engineering · Deep research & self-improving agents · Continual-learning & ephemeral software · Automated research & open-ended discovery | The loop and self-improvement lectures, after you have built one agent. |
| [Stanford CS224n · Natural Language Processing with Deep Learning](https://web.stanford.edu/class/cs224n/) ▶ | Diyi Yang & Yejin Choi (2026); Christopher Manning (2024 recordings) · Winter 2026 | intermediate | Classical NLP, linguistics & lexical IR · Embeddings & vector spaces · Neural LMs, seq2seq & attention · Pretrain-then-finetune: BERT, GPT, T5 | Word vectors, RNN/seq2seq and the Transformer lectures. |
| [Stanford CS231n · Deep Learning for Computer Vision](https://cs231n.github.io/) ▶ | Fei-Fei Li, Ehsan Adeli & Justin Johnson · Spring 2026 | intermediate | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language & omni models | The optimisation and backprop notes. |
| [Stanford CS229 · Machine Learning](https://cs229.stanford.edu/) ▶ | Chris Ré & Tengyu Ma (2026); Andrew Ng (2018 recordings) · Spring 2026 | intermediate | Linear algebra, calculus & optimization · Probability, information & loss · Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML · Causal inference, DAGs & counterfactuals | Use the notes for the piece you need. |
| [Stanford CS230 · Deep Learning](https://cs230.stanford.edu/) ▶ | Andrew Ng & Kian Katanforoosh · Autumn 2025 | intro | Core architectures: MLP, CNN, RNN, residual | The project-strategy lectures; overlaps CS229 + CS231n. |
| [Stanford CS25 · Transformers United](https://web.stanford.edu/class/cs25/) ▶ | Seminar: guest speakers · Spring 2026 (V6) | intermediate | Hybrid & sub-quadratic architectures · Mechanistic interpretability · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | One talk when a frontier topic matters. |
| [Stanford CS234 · Reinforcement Learning](https://web.stanford.edu/class/cs234/) ▶ | Emma Brunskill · Winter 2026 | intermediate | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization | Only if RL becomes your edge; CME295 L4 substitutes. |
| [Stanford CS224R · Deep Reinforcement Learning](https://cs224r.stanford.edu/) ▶ | Chelsea Finn · Spring 2026 | advanced | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | The imitation and policy-gradient lectures. |
| [Stanford CS236 · Deep Generative Models](https://deepgenerativemodels.github.io/) ▶ | Stefano Ermon · Autumn 2023 | advanced | Deep generative models: VAE, GAN, flows & diffusion | After the core stack, if generation is your direction. |
| 🆕 [Stanford CME296 · Diffusion & Large Vision Models](https://cme296.stanford.edu/) ▶ | Afshine & Shervine Amidi · Spring 2026 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The diffusion lectures, as the fast route into image generation. |
| [Stanford CS149 · Parallel Computing](https://gfxcourses.stanford.edu/cs149/) ▶ | Kayvon Fatahalian & Kunle Olukotun · Fall 2025 | intermediate | GPU performance & the roofline | The GPU lectures, if kernels stop making sense. |
| [Stanford CS276 · Information Retrieval and Web Search](https://web.stanford.edu/class/cs276/) | Christopher Manning & Pandu Nayak · Spring 2019 | intermediate | Search & retrieval | The scoring and evaluation lectures. |
| [Stanford CS221 · Artificial Intelligence: Principles and Techniques](https://cs221.stanford.edu/) ▶ | Percy Liang and colleagues · Autumn 2026 | intro | Trees, ensembles & tabular ML · Reinforcement learning fundamentals | The MDP and learning modules. |
| [Stanford CS109 · Probability for Computer Scientists](https://web.stanford.edu/class/cs109/) ▶ | Chris Gregg (2026); Chris Piech (2022 recordings) · Autumn 2026 | intro | Probability, information & loss | The whole course if probability is your gap. |
| [Stanford EE364A · Convex Optimization I](https://ee364a.stanford.edu/) ▶ | Stephen Boyd (2023 recordings); Logan Bell & Nikhil Devanathan (Summer 2026) · Summer 2026 | advanced | Optimisation & training stability | The first six lectures, with ch. 2–5 of the book. |
| [Stanford CS324 · Large Language Models](https://stanford-cs324.github.io/winter2022/) | Percy Liang, Tatsunori Hashimoto & Christopher Ré · Winter 2022 | intermediate | Pretraining & synthetic data · Parameter-efficient fine-tuning | The data and adaptation notes. |
| [Stanford CS329S · Machine Learning Systems Design](https://stanford-cs329s.github.io/) | Chip Huyen · Winter 2022 | intermediate | Model selection, calibration & evaluation · Observability & tracing | The lecture notes on data shift and monitoring. |
| [Stanford CS329H · Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/) ▶ | Sanmi Koyejo · Autumn 2026 | advanced | Preference alignment: RLHF, DPO | The RLHF and DPO lectures. |
| [Stanford CS120 · Introduction to AI Safety](https://stanford-cs120.github.io/fall2026/) | Zachary Robertson (2026); Max Lamparth earlier · Fall 2026 | intro | Mechanistic interpretability · Guardrails & safety training | The interpretability and robustness lectures. |
| 🆕 [Stanford CS146S · The Modern Software Developer](https://themodernsoftware.dev/) | Mihail Eric · Fall 2026 | intro | Context engineering · Protocols & skills: MCP, A2A · Coding-agent harnesses | The assignments; they are public. |
| 🆕 [Stanford CS221M · Mechanistic Interpretability](https://cs221m.github.io/) | Thomas Icard, Atticus Geiger, Amir Zur & Jing Huang · Spring 2026 | advanced | Mechanistic interpretability | The slides and notebooks on interventions. |
| 🆕 [Stanford CS224V · Agentic AI: conversational agents grounded in knowledge](https://web.stanford.edu/class/cs224v/) | Monica Lam · Autumn 2026 | advanced | RAG pipelines · Query understanding & agentic RAG | The retrieval and hallucination lectures. |

### MIT

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [MIT 18.06 · Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) ▶ | Gilbert Strang · OCW (18.06SC) | intro | Linear algebra, calculus & optimization | Lectures 1–21 and 29 (SVD). |
| [MIT 18.065 · Matrix Methods in Data Analysis, Signal Processing, and Machine Learning](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) ▶ | Gilbert Strang · OCW Spring 2018 | intermediate | Linear algebra, calculus & optimization · Optimisation & training stability | The SVD, low-rank and gradient-descent lectures. |
| [MIT 6.041 · Probabilistic Systems Analysis and Applied Probability](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/) ▶ | John Tsitsiklis · OCW (6.041SC) | intro | Probability, information & loss | Units 1–2 and the inference unit. |
| [MIT 6.390 · Introduction to Machine Learning](https://introml.mit.edu/) | Shen Shen · Fall 2026 | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Backprop & autograd · The Transformer | The notes; they are short and current. |
| [MIT 6.7960 · Deep Learning](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/) ▶ | Phillip Isola & Kaiming He (2026); Sara Beery & Omar Khattab earlier · Fall 2026; Fall 2024 recordings | advanced | Model selection, calibration & evaluation · Optimisation & training stability · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | The generalisation and generative-model lectures. |
| ★ 🆕 [MIT 6.S184 · Introduction to Flow Matching and Diffusion Models](https://diffusion.csail.mit.edu/) ▶ | Peter Holderrieth & Ezra Erives · January 2026 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Diffusion language models | All of it: six lectures and three labs. |
| 🆕 [MIT MAS.S60 · How to AI (Almost) Anything](https://mit-mi.github.io/mmai-course/spring2026/) ▶ | Paul Liang, Dimitris Bertsimas, Jinhua Zhao & Sang-Gook Kim · Spring 2026 (taught as Modeling: MultiModal AI) | intermediate | Vision-language & omni models | The fusion and large-multimodal-model lectures. |
| [MIT 6.5940 · TinyML and Efficient AI Computing](https://hanlab.mit.edu/courses/2026-fall-65940) ▶ | Song Han & Shang Yang · Fall 2026 | advanced | Parameter-efficient fine-tuning · Distillation & small models · Quantization | The quantization and LLM-efficiency lectures. |
| [MIT 6.S191 · Introduction to Deep Learning](https://introtodeeplearning.com/) ▶ | Alexander Amini & Ava Amini · 2026 edition (March–May) | intro | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Use as a one-week refresher. |
| [MIT 6.S978 · Deep Generative Models](https://mit-6s978.github.io/) | Kaiming He · Fall 2024 | advanced | Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion | The slides, if generative models are your direction. |

### Carnegie Mellon

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ 🆕 [CMU 10-202 · Introduction to Modern AI](https://modernaicourse.org/) ▶ | Zico Kolter · Spring 2026 | intro | Backprop & autograd · The Transformer | The whole course, as an alternative first pass to Karpathy's series. |
| [CMU 10-301/601 · Introduction to Machine Learning](https://www.mlcourse.org/10601) | Matt Gormley & Bryan Wilder · Fall 2026 | intro | Probability, information & loss · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The slides for the piece you need. |
| [CMU 11-785 · Introduction to Deep Learning](https://deeplearning.cs.cmu.edu/) ▶ | Bhiksha Raj & Rita Singh · Fall 2026 | intermediate | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Neural LMs, seq2seq & attention | The backprop and optimisation lectures, and HW1. |
| ★ [CMU 10-714 · Deep Learning Systems: Algorithms and Implementation](https://dlsyscourse.org/) ▶ | Tianqi Chen & Tim Dettmers (2026); Zico Kolter in the 2022 recordings · Fall 2026 | advanced | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · GPU performance & the roofline | HW1–HW3. Building autodiff and the array backend is the point. |
| [CMU 11-667 · Large Language Models: Methods and Applications](https://2025.cmu-llms.org/) | Jaromir Savelka & Yubin Kim · Fall 2025 | intermediate | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · RAG pipelines · Benchmarks & contamination | The slides for the topic in front of you. |
| [CMU 10-423/623 · Generative AI](https://www.mlcourse.org/10423) | Matt Gormley & Aran Nayebi · Fall 2026 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | The slides on PEFT and diffusion. |
| [CMU 17-645 · Machine Learning in Production / AI Engineering](https://mlip-cmu.github.io/) ▶ | Christian Kästner & Bogdan Vasilescu · Fall 2026 | intermediate | Model selection, calibration & evaluation · Guardrails & safety training · Observability & tracing | The model-quality and monitoring lectures. |
| [CMU 11-711 · Advanced NLP](https://cmu-anlp.org/) ▶ | Fernando Diaz & Daphne Ippolito (Fall 2026); Sean Welleck (Spring 2026); Graham Neubig (2024 recordings) · Fall 2026 | advanced | Pretrain-then-finetune: BERT, GPT, T5 · Core NLP tasks: extraction, QA & translation · RL with verifiable rewards & reasoning · Prompt engineering | The prompting, retrieval and agents lectures. |
| [CMU 11-868 · Large Language Model Systems](https://llmsystem.github.io/llmsystem2026fall/) | Lei Li · Fall 2026 | advanced | Distributed training & precision · GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching · Quantization | A second view of CS336 A2 and the inference stack. |
| 🆕 [CMU 11-768 · AI Agents](https://cmu-agents.com/) ▶ | Graham Neubig & Daniel Fried · Fall 2026 | advanced | Tool use & the agent loop · Coding-agent harnesses · GUI & OS computer-use agents · Agent evaluation & reliability | The slides on coding and web agents. |

### UC Berkeley

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [Berkeley LLM Agents MOOCs · LLM Agents (F24) · Advanced LLM Agents (Sp25) · Agentic AI (F25)](https://agenticai-learning.org/f25) ▶ | Dawn Song & Xinyun Chen, with guest lecturers · Fall 2025 | intermediate | Training agents (agentic RL) · Tool use & the agent loop · Evaluating coding agents · GUI & OS computer-use agents · Prompt injection & agent security · World models & embodied agents (VLA) | Pick lectures by topic; recordings are public. |
| [Berkeley CS182/282A · Deep Neural Networks](https://berkeley-cs182.github.io/fa26/) | Gireeja Ranade (2026); with Anant Sahai to 2025 · Fall 2026 | intermediate | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · The Transformer · In-context learning & emergence | The optimisation and Transformer lectures. |
| [Berkeley CS285 · Deep Reinforcement Learning](https://rail.eecs.berkeley.edu/deeprlcourse/) ▶ | Sergey Levine · Spring 2026 | advanced | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | Lectures on policy gradients and actor-critic, with HW2. |
| [Berkeley CS294-158 · Deep Unsupervised Learning](https://sites.google.com/view/berkeley-cs294-158-sp24/home) ▶ | Pieter Abbeel and colleagues · Spring 2024 | advanced | Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The autoregressive and diffusion lectures. |
| [Berkeley CS189/289A · Introduction to Machine Learning](https://eecs189.org/) | Joseph Gonzalez and colleagues · Fall 2026 | intermediate | Probability, information & loss · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notes and discussion sheets. |
| [Berkeley CS188 · Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/) ▶ | Emma Pierson & Peyrin Kao (Fall 2026) · Fall 2026 | intro | Probability, information & loss · Reinforcement learning fundamentals | The MDP and RL lectures and project 3. |
| [Berkeley CS288 · Advanced Natural Language Processing](https://cal-cs288.github.io/sp26/) | Sewon Min & Alane Suhr · Spring 2026 | advanced | The Transformer · Search & retrieval | The slides on retrieval and reasoning. |

### Princeton

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [Princeton COS 597R · Deep Dive into Large Language Models](https://princeton-cos597r.github.io/) | Danqi Chen & Sanjeev Arora · Fall 2024 | advanced | Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO | Use the reading list as a second opinion on this map's papers. |
| [Princeton COS 484 · Natural Language Processing](https://princeton-nlp.github.io/cos484/) | Tri Dao & Karthik Narasimhan · Spring 2026 | intermediate | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Embeddings & vector spaces · The Transformer | The language-model and attention lectures. |
| [Princeton COS 597G · Understanding Large Language Models](https://www.cs.princeton.edu/courses/archive/fall22/cos597G/) | Danqi Chen · Fall 2022 | advanced | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · In-context learning & emergence | The reading list, for the 2018–2022 canon. |

### Harvard

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [Harvard CS50 AI · Introduction to Artificial Intelligence with Python](https://cs50.harvard.edu/ai/) ▶ | Brian Yu & David Malan · self-paced; 2023 recordings | intro | Probability, information & loss · Trees, ensembles & tabular ML · The Transformer | The learning, neural-network and language weeks. |
| [Harvard Stat 110 · Probability](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo) ▶ | Joe Blitzstein · taught every fall; 2011 recordings | intro | Probability, information & loss | Lectures 1–20. |
| 🆕 [Harvard CS 2881R · AI Safety](https://boazbk.github.io/mltheoryseminar/) ▶ | Boaz Barak · Fall 2026 | advanced | Mechanistic interpretability · Prompt injection & agent security · Guardrails & safety training | The lectures on adversarial robustness and on evaluations. |
| ★ 🆕 [Harvard CS249r · Machine Learning Systems & Agentic AI Systems (MLSysBook)](https://mlsysbook.ai/) | Vijay Janapa Reddi · 2025–2026 | intermediate | Serving: batching, paging, prefix caching · Agent sandboxes, code execution & permissions · Embodied robotics & spatial/XR assistants · Observability & tracing · Cost, unit economics & model lifecycle | Volume III (Agentic AI Systems) for sandboxes, scheduling, RLVR and tokenomics. |

### University of Tübingen

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [Tübingen · Mathematics for Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij1a6KdEy8PVE9zoCv6SlHRS) ▶ | Ulrike von Luxburg · Winter 2020/21 recordings | intro | Linear algebra, calculus & optimization · Probability, information & loss | The linear algebra and probability blocks. |
| [Tübingen · Probabilistic Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij0hPfU7Yuz8J9WXjlb3MFjm) ▶ | Philipp Hennig · Summer 2025 recordings | advanced | Probability, information & loss | The opening lectures, up to Gaussian inference. |
| [Tübingen · Deep Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij3NTWIdtMbfvX7Z-4WEXRqD) ▶ | Andreas Geiger · Winter 2020/21 recordings | intermediate | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | The computation-graph and optimisation lectures. |
| 🆕 [Tübingen · AI Safety](https://github.com/aisa-group/tue-ai-safety-course) ▶ | Maksym Andriushchenko, Jonas Geiping & Sahar Abdelnabi · Summer 2026 | intermediate | Prompt injection & agent security · Guardrails & safety training | The agent-safety lectures. |

### Other North American universities

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [NYU DS-GA 1008 · Deep Learning](https://atcold.github.io/NYU-DLSP21/) ▶ | Yann LeCun & Alfredo Canziani · Spring 2021 recordings | intermediate | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · World models & embodied agents (VLA) | The energy-based model lectures; nobody else teaches them. |
| [Cornell CS4780 · Machine Learning for Intelligent Systems](https://www.cs.cornell.edu/courses/cs4780/2018fa/) ▶ | Kilian Weinberger · recordings from 2018 | intermediate | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notes on bias–variance, kernels and boosting. |
| [Cornell CS 5785 · Applied Machine Learning](https://github.com/kuleshov/cornell-cs5785-2025-applied-ml) ▶ | Volodymyr Kuleshov · Fall 2025 | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notebooks for the algorithm you are using. |
| [Michigan EECS 498-007 · Deep Learning for Computer Vision](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r) ▶ | Justin Johnson · recordings from Fall 2019 | intermediate | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | The backpropagation, CNN-architecture and attention lectures. |
| [UT Austin CS388 · Natural Language Processing](https://www.cs.utexas.edu/~gdurrett/courses/online-course/materials.html) ▶ | Greg Durrett · online edition | intermediate | Neural LMs, seq2seq & attention · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 | The Transformer and pretraining units. |
| [UMass CS685 · Advanced Natural Language Processing](https://people.cs.umass.edu/~miyyer/cs685/) ▶ | Mohit Iyyer (recorded lectures) · recordings to 2024 | intermediate | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · In-context learning & emergence | The lectures on prompting and on evaluation. |
| [JHU 601.471/671 · NLP: Self-Supervised Models](https://self-supervised.cs.jhu.edu/fa2026/) ▶ | Daniel Khashabi · Fall 2026 | intermediate | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · In-context learning & emergence | The Transformer and prompting lectures. |
| [Penn CIS 7000 · Large Language Models](https://llm-class.github.io/) | Mayur Naik · Fall 2024 | intermediate | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · RAG pipelines | The homework. |
| [Caltech CS156 · Learning from Data](https://work.caltech.edu/telecourse) ▶ | Yaser Abu-Mostafa · telecourse | intermediate | Statistical learning theory & double descent · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Lectures 2 and 5–8. |
| 🆕 [UW CSE 599K · LLM Serving Systems](https://courses.cs.washington.edu/courses/cse599k/25sp/) | Baris Kasikci · Spring 2025 | advanced | Serving: batching, paging, prefix caching · Decoding, sampling & speculation | The reading list, as a path through the serving papers. |
| [Toronto CSC413/2516 · Neural Networks and Deep Learning](https://github.com/craffel/csc413-2516-deep-learning-fall-2026) | Colin Raffel (2026); Roger Grosse & Jimmy Ba earlier · Fall 2026 | intermediate | Backprop & autograd · Optimisation & training stability · The Transformer | The notes on backprop and optimisation. |
| [Waterloo CS886 · Recent Advances on Foundation Models](https://cs.uwaterloo.ca/~wenhuche/teaching/cs886/) ▶ | Wenhu Chen · Winter 2024 | advanced | Deep generative models: VAE, GAN, flows & diffusion · Pretrain-then-finetune: BERT, GPT, T5 · Vision-language & omni models | The vision-language and diffusion sessions. |
| [Mila IFT6135 · Representation Learning](https://sites.google.com/view/ift6135b-h2026/course-description) ▶ | Aaron Courville · Winter 2026 | advanced | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | The generative-model lectures. |

### Other European universities

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [ETH 263-5354 · Large Language Models](https://rycolab.io/classes/llm-s26/) | Mrinmaya Sachan, Ryan Cotterell & Florian Tramèr · Spring 2026 | advanced | Statistical LMs & perplexity · The Transformer · Decoding, sampling & speculation · RAG pipelines · Prompt injection & agent security | The lecture notes (Formal Aspects of Language Modeling), part 1. |
| [EPFL CS-552 · Modern Natural Language Processing](https://nlp.epfl.ch/cs-552-modern-nlp/) ▶ | Antoine Bosselut · Spring 2026 | intermediate | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 | The pretraining and generation lectures. |
| [Geneva · Deep Learning Course](https://fleuret.org/dlc/) ▶ | François Fleuret · recordings and slides | intermediate | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · The Transformer | Lectures 3–5 and the attention lecture. |
| [UvA DL1/DL2 · Deep Learning notebooks](https://uvadlc-notebooks.readthedocs.io/) ▶ | Phillip Lippe · 2025–26 | intermediate | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | Tutorials 3–6. |
| [TUM IN2346 · Introduction to Deep Learning](https://www.3dunderstanding.org/i2dl-w26/) ▶ | Angela Dai (2026/27); Matthias Nießner earlier · Winter 2026/27 | intro | Backprop & autograd · Optimisation & training stability | The backprop and optimisation lectures. |
| [UCL · Reinforcement Learning Lecture Series](https://www.youtube.com/playlist?list=PLqYmG7hTraZDVH599EItlEWsUOsJbAodm) ▶ | Hado van Hasselt, Diana Borsa & Matteo Hessel · 2021 | intermediate | Reinforcement learning fundamentals | Lectures 1–9. |
| [UCL · Reinforcement Learning (David Silver)](https://davidstarsilver.wordpress.com/teaching/) ▶ | David Silver · 2015 | intermediate | Reinforcement learning fundamentals | Lectures 1–7. |
| [Cambridge · Information Theory, Pattern Recognition and Neural Networks](https://www.inference.org.uk/itprnn_lectures/) ▶ | David MacKay · 2012 recordings | intermediate | Probability, information & loss | Lectures 1–8 with the first six chapters of the book. |
| 🆕 [Oxford GeoDL · Geometric Deep Learning](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/) | Michael Bronstein · Hilary Term 2026 | advanced | Core architectures: MLP, CNN, RNN, residual · Graph neural networks & geometric deep learning · The Transformer · Biology, chemistry & materials AI | The symmetry blueprint and equivariant/graph-Transformer lectures. |

### Asia

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| [NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php) ▶ | Hung-yi Lee · Spring 2026 | intro | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Tool use & the agent loop · Speech-to-speech & full-duplex models | The 2026 lectures on how LLMs are trained and on agents. |

### DeepLearning.AI & Coursera

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [Coursera · DeepLearning.AI · Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) ▶ | Andrew Ng (Stanford × DeepLearning.AI) · Updated 2025 | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Reinforcement learning fundamentals | Course 1 & 2 if you want the cleanest zero-to-one classical ML ramp. |
| ★ [Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning) ▶ | Andrew Ng · 5-course specialization | intro | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Neural LMs, seq2seq & attention | Courses 1, 3 (Structuring ML Projects) and 5 (Sequence Models). |
| [Coursera · DeepLearning.AI × AWS · Generative AI with Large Language Models](https://www.coursera.org/learn/generative-ai-with-llms) ▶ | AWS & DeepLearning.AI · 3-week full course | intermediate | Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | Weeks 2–3 on PEFT, RLHF and deployment. |
| ★ 🆕 [DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai) ▶ | Andrew Ng · Oct 2025 (5 modules, ~10 h) | intermediate | Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Agent evaluation & reliability | All 5 modules — especially the error-analysis and component-eval lessons. |
| ★ 🆕 [DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation) ▶ | Zain Hasan · July 2025 (5 modules, ~26 h) | intermediate | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Evaluating RAG | Modules 2, 3 and 5 for hybrid retrieval and production RAG evals. |
| ★ 🆕 [DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering) ▶ | Jeff Huber & Drew Breunig · 2026 full course | intermediate | Context engineering · Harness engineering · Query understanding & agentic RAG · Agent memory | The compaction, agentic-search and memory modules. |
| 🆕 [DeepLearning.AI × Arize AI · Evaluating and Improving Agentic Applications](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications) ▶ | DeepLearning.AI & Arize AI · 2026 (~15 h, 10 labs) | intermediate | Error analysis & LLM judges · Agent evaluation & reliability · Observability & tracing | The trace-reading and LLM-judge validation labs. |
| 🆕 [DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training) ▶ | Sharon Zhou · 2025–2026 (5 modules, ~13 h) | intermediate | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning | Modules 2–4 for SFT + RLHF/GRPO + synthetic data quality. |
| 🆕 [DeepLearning.AI × Predibase · Reinforcement Fine-Tuning LLMs with GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo) ▶ | Travis Addair & Arnav Garg · May 2025 (~2 h) | advanced | RL with verifiable rewards & reasoning · Training agents (agentic RL) | The reward-design and GRPO training notebook. |
| ★ 🆕 [DeepLearning.AI × Anthropic · Claude Code: A Highly Agentic Coding Assistant](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/) ▶ | Elie Schoppik (Anthropic) · 2025–2026 (~2 h) | intro | Harness engineering · Agentic workspaces & parallel worktrees · Coding-agent harnesses | The CLAUDE.md, MCP tool wiring, and parallel worktree workflow lessons. |
| ★ 🆕 [DeepLearning.AI × Anthropic · MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/) ▶ | Elie Schoppik (Anthropic) · 2025 (~2 h) | intermediate | Structured output & function calling · Protocols & skills: MCP, A2A | Build both a local stdio server and a remote deployable MCP server. |
| ★ 🆕 [DeepLearning.AI × Anthropic · Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/) ▶ | Anthropic Engineering · 2026 (~2 h) | intermediate | Context engineering · Spec-driven dev & agent skills · Protocols & skills: MCP, A2A | The SKILL.md progressive disclosure and subagent composition lessons. |
| 🆕 [DeepLearning.AI × Google Cloud & IBM · A2A: The Agent2Agent Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) ▶ | Google Cloud & IBM Research · 2025–2026 (~2 h) | intermediate | Protocols & skills: MCP, A2A · Multi-agent systems | Wrapping heterogenous agents behind A2A Agent Cards. |
| ★ [DeepLearning.AI × LangChain · AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) ▶ | Harrison Chase & Rotem Weiss · 2024–2025 (~2 h) | intermediate | Graph engineering · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop | Lessons 1–4 (from-scratch loop → graph state → persistence & HITL). |
| 🆕 [DeepLearning.AI × LangChain · Long-Term Agentic Memory With LangGraph](https://www.deeplearning.ai/short-courses/long-term-agentic-memory-with-langgraph/) ▶ | Harrison Chase & Will Fu-Hinthorn · 2025 (~2 h) | intermediate | Context engineering · Agent memory | The semantic vs episodic vs procedural memory distinction and implementation. |
| [DeepLearning.AI × crewAI · Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/) ▶ | João Moura · 2024–2025 (~3 h) | intro | Agent frameworks & SDKs · Multi-agent systems | The task decomposition, role design, and delegation patterns. |
| ★ 🆕 [DeepLearning.AI × Databricks · DSPy: Build and Optimize Agentic Apps](https://www.deeplearning.ai/short-courses/dspy-build-and-optimize-agentic-apps/) ▶ | Omar Khattab & Chen Qian · 2025 (~2 h) | intermediate | Prompt engineering · Error analysis & LLM judges | The automated prompt compilation & MLflow evaluation loop. |
| 🆕 [DeepLearning.AI × LiveKit · Building AI Voice Agents for Production](https://www.deeplearning.ai/short-courses/building-ai-voice-agents-for-production/) ▶ | Russ d'Sa & LiveKit Team · 2025 (~2 h) | intermediate | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | The VAD, turn-taking, and end-to-end latency profiling labs. |
| 🆕 [DeepLearning.AI × E2B · Building Coding Agents with Tool Execution](https://www.deeplearning.ai/short-courses/building-coding-agents-with-tool-execution/) ▶ | E2B Engineering · 2025–2026 (~2 h) | intermediate | AI-native dev stacks & Code Mode · Agent sandboxes, code execution & permissions · Coding-agent harnesses | The microVM sandbox lifecycle and iterative code-error recovery loop. |
| 🆕 [DeepLearning.AI × AGI Inc · Building AI Browser Agents](https://www.deeplearning.ai/short-courses/building-ai-browser-agents/) ▶ | Div Garg & AGI Inc · 2025 (~2 h) | intermediate | GUI & OS computer-use agents · Browser & web-automation agents | Grounding vision + DOM state for reliable browser actions. |
| 🆕 [DeepLearning.AI × Anthropic · Building toward Computer Use with Anthropic](https://www.deeplearning.ai/short-courses/building-toward-computer-use-with-anthropic/) ▶ | Colt McAnlis (Anthropic) · 2024–2025 (~2 h) | intermediate | GUI & OS computer-use agents · Prompt injection & agent security | The computer-use action loop and safety boundary lessons. |
| ★ 🆕 [DeepLearning.AI × JetBrains · Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/) ▶ | JetBrains Engineering · 2026 (~2 h) | intro | Context engineering · Spec-driven dev & agent skills · Coding-agent harnesses | The spec-to-plan-to-verification workflow. |
| 🆕 [DeepLearning.AI × Replit · Vibe Coding 101 with Replit](https://www.deeplearning.ai/short-courses/vibe-coding-101-with-replit/) ▶ | Michele Catasta & Matt Palmer · 2025 (~2 h) | intro | AI-native dev stacks & Code Mode · Prompt-to-app & full-stack vibe builders | Scoping prompts, reading agent diffs, and deploying cleanly. |
| 🆕 [DeepLearning.AI × Guardrails AI · Safe and Reliable AI via Guardrails](https://www.deeplearning.ai/short-courses/safe-and-reliable-ai-via-guardrails/) ▶ | Shreya Rajpal · 2025 (~2 h) | intermediate | Guardrails & safety training · Privacy, PII, confidential AI & unlearning | Composing fast deterministic validators with classifier guards. |
| [DeepLearning.AI × LlamaIndex · Building Agentic RAG with LlamaIndex](https://www.deeplearning.ai/short-courses/building-agentic-rag-with-llamaindex/) ▶ | Jerry Liu · 2024–2025 (~1.5 h) | intermediate | RAG pipelines · Query understanding & agentic RAG | Router query engines and multi-document agentic retrieval. |
| 🆕 [DeepLearning.AI × Oracle · Agent Memory: Building Memory-Aware Agents](https://www.deeplearning.ai/short-courses/agent-memory-building-memory-aware-agents/) ▶ | Oracle & DeepLearning.AI · 2025–2026 (~2 h) | intermediate | Ingestion, chunking & vector databases · Agent memory | Designing memory schemas and consolidation triggers. |
| ★ 🆕 [DeepLearning.AI × LangChain · Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents) ▶ | LangChain Engineering · 2026 (~2 h) | intermediate | Loop engineering · Workflow patterns, durable execution & human-in-the-loop | Building verifiable stop conditions and cross-beat state. |
| 🆕 [DeepLearning.AI × UW & NexusFlow · Post-training of LLMs](https://www.deeplearning.ai/short-courses/post-training-of-llms/) ▶ | Banghua Zhu (UW / NexusFlow) · 2025 (~2 h) | intermediate | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning | The SFT → DPO → online RL comparison notebooks. |
| [DeepLearning.AI × Meta · Introducing Multimodal Llama 3.2](https://www.deeplearning.ai/short-courses/introducing-multimodal-llama-3-2/) ▶ | Amit Sangani (Meta) · 2024–2025 (~1.5 h) | intro | Local & on-device LLM apps · Vision-language apps: images, documents, video & screens | Visual document QA and edge-model trade-offs. |
| 🆕 [Coursera · Imperial College London · Mathematics for Machine Learning](https://www.coursera.org/specializations/mathematics-machine-learning) ▶ | Imperial College London (Dye, Cooper, Deisenroth) on Coursera · Coursera, 2018– (still running) | intro | Linear algebra, calculus & optimization · Dimensionality reduction & manifold learning | Audit free; do all graded notebooks in Linear Algebra and Multivariate Calculus, then the four PCA programming assignments (mean/covariance, inner products, projections, PCA). |
| 🆕 [DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/) ▶ | Travis Addair (Predibase) · DeepLearning.AI short course, 2024 | intro | Memory maths & the KV cache · Serving: batching, paging, prefix caching | Do every notebook up to Multi-LoRA. Skip the LoRAX product lesson. Then go to nano-vllm. |
| 🆕 [DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/) ▶ | Marc Sun, Younes Belkada (Hugging Face) · DeepLearning.AI short course, 2024 | intro | Quantization | Do all 13 code lessons. It ends at the W8 quantizer and packing, so go to GPTQ/AWQ in MIT 6.5940 Lab 4 or Labonne's GPTQ post afterwards. |

### Hugging Face Learn

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [Hugging Face Learn · The LLM Course (Transformers, Fine-Tuning & Alignment)](https://huggingface.co/learn/llm-course/) ▶ | Hugging Face · Updated 2025–2026 (free + cert) | intro | Pretrain-then-finetune: BERT, GPT, T5 · Tokenization · Instruction tuning (SFT) | Chapters 2–3 (internals & fine-tuning) and the Post-Training chapters. |
| ★ 🆕 [Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/) ▶ | Hugging Face · 2025–2026 (free + cert) | intermediate | Query understanding & agentic RAG · Tool use & the agent loop · Agent frameworks & SDKs · Agent evaluation & reliability | Unit 1 (fundamentals), Unit 2 (frameworks) and the Unit 4 GAIA project. |
| ★ 🆕 [Hugging Face × Anthropic · Model Context Protocol (MCP) Course](https://huggingface.co/learn/mcp-course/) ▶ | Hugging Face & Anthropic · 2025–2026 (free + cert) | intermediate | Structured output & function calling · Protocols & skills: MCP, A2A | Units 1–3 for MCP architecture and end-to-end server/client builds. |
| ★ 🆕 [Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/) | Hugging Face (Ben Burtenshaw et al.) · 2025–2026 (free) | intermediate | Pretraining & synthetic data · Instruction tuning (SFT) · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | Chapters 1–4 (SFT, preference alignment, synthetic data, evaluation). |
| ★ [Hugging Face Learn · Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/) ▶ | Thomas Simonini (Hugging Face) · Free + cert (8 units) | intro | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | Units 1–4 (Q-learning, DQN, Policy Gradients) and Unit 8 (PPO). |
| [Hugging Face Learn · Diffusion Models Course](https://huggingface.co/learn/diffusion-course/) ▶ | Jonathan Whitaker & Hugging Face · Free (4 units) | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products | Units 1–3 for building a diffusion model from scratch and fine-tuning. |
| [Hugging Face Learn · Audio Course (Transformers for Speech, ASR & TTS)](https://huggingface.co/learn/audio-course/) | Hugging Face Audio Team · Free + cert (7 units) | intro | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | Units 1, 5 (Whisper ASR fine-tuning), and 6–7 (TTS & voice assistant). |
| [Hugging Face Learn · Community Computer Vision Course](https://huggingface.co/learn/computer-vision-course/) | Hugging Face Community · Free (10 units) | intermediate | Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language & omni models | The ViT, object detection, and multimodal VLM units. |
| 🆕 [Hugging Face Learn · Robotics Course (LeRobot & Embodied AI)](https://huggingface.co/learn/robotics-course/) ▶ | Hugging Face LeRobot Team · 2025–2026 (free) | intermediate | Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The imitation learning, Diffusion Policy, and VLA units. |

### Kaggle Learn & Google Intensives

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ 🆕 [Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents) ▶ | Google & Kaggle ML Engineers · 2025–2026 (free) | intermediate | Tool use & the agent loop · Agent memory · Protocols & skills: MCP, A2A · Agent evaluation & reliability | All 5 whitepapers and companion Kaggle notebooks. |
| ★ 🆕 [Google × Kaggle · 5-Day Gen AI Intensive Course](https://www.kaggle.com/learn-guide/5-day-genai) ▶ | Google & Kaggle ML Engineers · 2025 (free) | intro | Prompt engineering · Ingestion, chunking & vector databases · Observability & tracing | Day 1 (prompting), Day 2 (embeddings/RAG), and Day 5 (GenAI MLOps). |
| 🆕 [Kaggle Learn · AI Agents: Vibe Coding Guide](https://www.kaggle.com/learn) | Kaggle Team · 2025–2026 (free) | intro | AI-native dev stacks & Code Mode · Prompt-to-app & full-stack vibe builders | Use as a quick hands-on intro before Spec-Driven Development. |
| ★ [Kaggle Learn · Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning) | Dan Becker (Kaggle) · Free (~3 h, interactive) | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Complete all 7 interactive notebooks in one afternoon. |
| ★ [Kaggle Learn · Intermediate Machine Learning (XGBoost & Pipelines)](https://www.kaggle.com/learn/intermediate-machine-learning) | Alexis Cook (Kaggle) · Free (~4 h, interactive) | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The Pipelines, XGBoost, and Data Leakage lessons. |
| [Kaggle Learn · Feature Engineering](https://www.kaggle.com/learn/feature-engineering) | Ryan Holbrook (Kaggle) · Free (~5 h, interactive) | intermediate | Feature engineering, data & explainability · Dimensionality reduction & manifold learning | Mutual information, PCA, and target encoding exercises. |
| [Kaggle Learn · Machine Learning Explainability (SHAP & Permutation)](https://www.kaggle.com/learn/machine-learning-explainability) | Dan Becker (Kaggle) · Free (~4 h, interactive) | intermediate | Feature engineering, data & explainability | Permutation importance and SHAP notebooks. |
| [Kaggle Learn · Intro to Deep Learning](https://www.kaggle.com/learn/intro-to-deep-learning) | Ryan Holbrook (Kaggle) · Free (~4 h, interactive) | intro | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | Stochastic gradient descent, overfitting curves, and dropout/batchnorm. |
| [Kaggle Learn · Computer Vision (CNNs)](https://www.kaggle.com/learn/computer-vision) | Ryan Holbrook (Kaggle) · Free (~4 h, interactive) | intro | Computer vision & 3D: ViT, detection, SAM & 3DGS | The convolution/pooling visualization and transfer-learning notebooks. |
| [Kaggle Learn · Time Series Forecasting](https://www.kaggle.com/learn/time-series) | Ryan Holbrook (Kaggle) · Free (~5 h, interactive) | intermediate | Time series, state spaces & forecasting | Lag features and hybrid trend + XGBoost forecasting. |
| [Kaggle Learn · Intro to Game AI and Reinforcement Learning](https://www.kaggle.com/learn/intro-to-game-ai-and-reinforcement-learning) | Alexis Cook (Kaggle) · Free (~4 h, interactive) | intro | Reinforcement learning fundamentals | Minimax search and the deep RL agent notebook. |
| 🆕 [Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions) | Kaggle / Google · Ongoing; K Prize round 1 results Jul 2025 | intermediate | Trees, ensembles & tabular ML · Evaluating coding agents · Benchmarks & contamination | Enter one Playground/Featured competition and submit a baseline in week 1. After it closes, re-implement the 1st-place write-up and diff your score. For agents, read the K Prize 1st-place write-up (Agentless + Qwen2.5-Coder 32B + F2P test filtering). |

### Famous YouTube Courses

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ [YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ) ▶ | Andrej Karpathy · 10 lectures (~20 h, free) | intermediate | Backprop & autograd · Optimisation & training stability · The Transformer · Tokenization · A pretraining run, end to end | Watch & code micrograd, Let's Build GPT, BPE Tokenizer, and Let's Reproduce GPT-2. |
| ★ 🆕 [YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI) ▶ | Andrej Karpathy · 2025 (~5.5 h total, free) | intro | Pretraining & synthetic data · Instruction tuning (SFT) · RL with verifiable rewards & reasoning · Prompt engineering | Watch the 3.5-hour Deep Dive in full — the highest-signal mental model of modern LLMs. |
| ★ [YouTube · 3Blue1Brown · Deep Learning, Transformers & Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) ▶ | Grant Sanderson · Free animated series | intro | Linear algebra, calculus & optimization · Backprop & autograd · The Transformer | Watch Essence of Linear Algebra Ch. 1–10 and the Deep Learning / Transformers chapters. |
| ★ [YouTube · StatQuest · Machine Learning, Statistics & Neural Networks](https://www.youtube.com/@statquest) ▶ | Josh Starmer · Free full playlists | intro | Probability, information & loss · Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning | Use the XGBoost, Statistics Fundamentals, and Transformer playlists whenever a concept feels fuzzy. |
| ★ [YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai) ▶ | Umar Jamil · Free long-form tutorials | intermediate | Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Parameter-efficient fine-tuning · Vision-language & omni models | Pick the exact architecture you want to internalize (LLaMA, PaliGemma VLM, or Stable Diffusion). |
| ★ 🆕 [YouTube · GPU MODE · CUDA, Triton & High-Performance GPU Kernel Lectures](https://www.youtube.com/@GPUMODE) ▶ | Mark Saroufim, Jeremy Howard & Guest Kernel Engineers · 60+ free lectures (2024–2026) | advanced | GPU performance & the roofline · Kernels & FlashAttention · Quantization | Lectures 1–4 (profiling & CUDA basics), Triton lectures, and FlashAttention deep dives. |
| 🆕 [YouTube · Welch Labs · Visual Deep Learning, Double Descent, Scaling & SAEs](https://www.youtube.com/@WelchLabsVideo) ▶ | Stephen Welch · Free cinematic essays | intro | Statistical learning theory & double descent · Scaling laws & compute budgets · Mechanistic interpretability | Watch the Double Descent, Grokking, and Mechanistic Interpretability episodes. |
| [YouTube · Sebastian Raschka · Build an LLM from Scratch & STAT 453 Deep Learning](https://www.youtube.com/@SebastianRaschka) ▶ | Sebastian Raschka · Full free university & book lectures | intermediate | Core architectures: MLP, CNN, RNN, residual · Modern block: RMSNorm, SwiGLU, GQA, MLA | STAT 453 for structured DL foundations; LLM-from-scratch walkthroughs for GPT & Qwen/DeepSeek architecture diffs. |
| [YouTube · freeCodeCamp × Daniel Bourke · PyTorch for Deep Learning & Machine Learning (25-Hour Full Course)](https://www.youtube.com/watch?v=V_xro1bcAuA) ▶ | Daniel Bourke · 25 h single-video free course | intro | Backprop & autograd · Computer vision & 3D: ViT, detection, SAM & 3DGS | Modules 0–3 for PyTorch workflow fluency. |
| [YouTube · Aladdin Persson · PyTorch Tutorials & Paper Implementations from Scratch](https://www.youtube.com/@AladdinPersson) ▶ | Aladdin Persson · Free full playlists | intermediate | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Pick any architecture playlist to practice reading papers into PyTorch. |
| [YouTube · Yannic Kilcher · Frontier AI Paper Explained Archive](https://www.youtube.com/@YannicKilcher) ▶ | Yannic Kilcher · 200+ free paper deep dives | advanced | The Transformer · Scaling laws & compute budgets | Search his archive whenever you want an animated researcher arguing through a hard paper. |
| [YouTube · Aleksa Gordić · The AI Epiphany (Transformers, GNNs, Diffusion & Systems)](https://www.youtube.com/@TheAIEpiphany) ▶ | Aleksa Gordić · Free deep-dive playlists | intermediate | Graph neural networks & geometric deep learning · Modern block: RMSNorm, SwiGLU, GQA, MLA | The GNN/GAT and Transformer code-walkthrough playlists. |
| 🆕 [YouTube · freeCodeCamp · CUDA Programming Course (12 h)](https://github.com/Infatoshi/cuda-course) ▶ | Elliot Arledge (Infatoshi) · freeCodeCamp · YouTube (12 h) + GitHub repo, 2025 | intro | GPU performance & the roofline · Kernels & FlashAttention | Watch https://www.youtube.com/watch?v=86FAWCzIe_4 and do repo folders 01–05 and the faster-matmul chapter. Finish with the MNIST MLP final project. |

### Lab Academies

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ 🆕 [Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/) ▶ | Anthropic · 2025–2026 (20+ free courses) | intro | Prompt engineering · Harness engineering · Spec-driven dev & agent skills · Protocols & skills: MCP, A2A · Coding-agent harnesses | Building with the Claude API, Claude Code in Action, and MCP. |
| 🆕 [OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/) ▶ | OpenAI · 2025–2026 (free pathways) | intro | Harness engineering · Structured output & function calling · Coding-agent harnesses · Enterprise search, copilots & knowledge workspaces | The Build with AI developer pathway for Codex and API agents. |
| [NVIDIA DLI · Deep Learning Institute (CUDA, TensorRT-LLM & Accelerated AI)](https://www.nvidia.com/en-us/training/self-paced-courses/) ▶ | NVIDIA · Self-paced catalog | intermediate | GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching | Fundamentals of Accelerated Computing with CUDA and LLM inference optimization labs. |

### Cohorts & Independent

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ 🆕 [Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals) ▶ | Hamel Husain & Shreya Shankar · 2025–2026 live cohort | intermediate | Evaluating RAG · Data flywheels, HITL & continuous improvement · Error analysis & LLM judges · Agent evaluation & reliability | Even if you only study the syllabus + open FAQ, adopt the error-analysis loop first. |
| ★ 🆕 [Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook) ▶ | Jason Liu · 2025–2026 live cohort | intermediate | RAG pipelines · Query understanding & agentic RAG · Evaluating RAG · Document AI & multimodal RAG | The synthetic-eval, query-routing and feedback-loop modules. |
| ★ 🆕 [AI Hero · AI Engineering with TypeScript, Agent Skills & Eval Loops](https://www.aihero.dev/) ▶ | Matt Pocock · 2025–2026 (free tutorials + cohort) | intermediate | Spec-driven dev & agent skills · AI-native dev stacks & Code Mode · Structured output & function calling | Work through the free AI Hero guides alongside mattpocock/skills on a real repository. |
| ★ [fast.ai · Practical Deep Learning for Coders (Parts 1 & 2)](https://course.fast.ai/) ▶ | Jeremy Howard · Free online (2 parts) | intro | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Part 1 lessons 1–4 for fast practical intuition; Part 2 for diffusion from scratch. |
| [Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) ▶ | Josh Tobin, Pieter Abbeel & Sergey Karayev · Free online recordings | intermediate | Prompt engineering · AI product & UX: streaming, generative UI, trust · Observability & tracing | The LLMOps, UX and production-architecture lectures. |
| 🆕 [Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/) | Sasha Rush (Cornell Tech) · Course modules + GitHub, 2020–24 | intermediate | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · GPU performance & the roofline | Do Modules 0–2 (fundamentals, autodiff, tensors) and Module 4 (conv nets); Module 3 (Numba/CUDA) is optional unless you head for systems. |
| 🆕 [fast.ai · Computational Linear Algebra for Coders](https://github.com/fastai/numerical-linear-algebra) ▶ | Rachel Thomas (fast.ai) · Jupyter course + videos, 2017 (repo updated 2024) | intermediate | Linear algebra, calculus & optimization · Dimensionality reduction & manifold learning | Do notebooks 2 (NMF & SVD), 3 (robust PCA), 7 (PageRank) and 8 (Implementing QR); skip notebook 4 (CT scans) unless you want sparse regression. |
| 🆕 [YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL) ▶ | Yandex School of Data Analysis / HSE · GitHub course, 2017–26 (actively maintained) | intermediate | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero | Do week01 (CEM) → week02 (value iteration) → week03 (Q-learning vs SARSA) → week04 (DQN homework) → week06 (REINFORCE) → week09 (PPO); week10 MCTS is optional. |
| 🆕 [MLC · Tianqi Chen · Machine Learning Compilation](https://mlc.ai/summer22/) ▶ | Tianqi Chen (CMU / OctoML) · Online course + notebooks, 2022 | advanced | GPU performance & the roofline · Kernels & FlashAttention | Do notebooks Ep.2–5 and Assignment 1 (github.com/mlc-ai/notebooks), then Ep.7–8 GPU. The mlc.ai chapter pages now return 404, so use the notebooks and the lecture videos. Skip Ep.6 framework integration. |
| 🆕 [CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview) | CodeCrafters · Launched Feb 2026; 10 languages | intro | Spec-driven dev & agent skills · Tool use & the agent loop · Coding-agent harnesses | Do the 6 base stages (about one evening), then the Skills extension up to 'Run a skill in a subagent'. LSP is optional. Free while in beta, paid membership after. |
| 🆕 [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) ▶ | Decoding AI · GitHub + Substack + YouTube, 2026 (1.3k★) | intermediate | Context engineering · Agent sandboxes, code execution & permissions · Agent evaluation & reliability | Lessons 2 (loop), 3 (sandbox), 4–5 (context and subagents), 7–8 (evals and turning traces into regression cases). Lesson 6 (Modal swarm) is optional. About 6–8 h with the code. |
| 🆕 [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) | Alex Chi Z (skyzh) · GitHub + book site, 2024; Rust/DataFusion track 2026 (815★) | advanced | Embeddings & vector spaces · Ingestion, chunking & vector databases · Search & retrieval | Days 2–5 are the core (IVF → NSW → HNSW → IVF-PQ). Day 1 is DataFusion plumbing and can be skimmed if you only want ANN. Day 6 needs SIFT1M downloaded locally. |
| 🆕 [Made With ML · Foundations + MLOps, project-based](https://madewithml.com/) | Goku Mohandas · madewithml.com + GitHub, 2020–26 (50k★) | intermediate | Model selection, calibration & evaluation · Linear & generalized linear models · Observability & tracing | Do Foundations → Machine Learning lessons by hand, then MLOps Design → Model → Test → Production on the main project. Skip 'Distributed' if you have no cluster. |

### Udemy (Top Practical Courses)

| Course | Taught by · term | Level | Covers | Where to stop |
| --- | --- | --- | --- | --- |
| ★ 🆕 [Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/) ▶ | Ed Donner · 2025–2026 (8-week project track) | intermediate | Parameter-efficient fine-tuning · Structured output & function calling · RAG pipelines · Tool use & the agent loop | Build weeks 5–8 (RAG, QLoRA fine-tuning, and multi-agent system). |
| 🆕 [Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/) ▶ | Ed Donner · 2025–2026 (6-week project track) | intermediate | Tool use & the agent loop · Agent frameworks & SDKs · Protocols & skills: MCP, A2A · Multi-agent systems | The MCP and LangGraph/SDK comparison projects. |
| [Udemy · LangChain & LangGraph — Develop LLM Powered Applications](https://www.udemy.com/course/langchain/) ▶ | Eden Marco · Updated 2025–2026 | intermediate | Graph engineering · Query understanding & agentic RAG · Agent frameworks & SDKs | The LangGraph stateful-agent and Agentic RAG sections. |
| [Udemy · Zero To Mastery · PyTorch for Deep Learning Bootcamp](https://www.udemy.com/course/pytorch-for-deep-learning/) ▶ | Daniel Bourke · 25+ h hands-on bootcamp | intro | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual | The custom training loop and ViT-from-scratch modules. |

## The library: books, playbooks, guides & tutorials

170 books, living playbooks, guides, repo tutorials and paper walkthroughs on 14 shelves; 115 are free online, legally, at the link (marked **free**). ★ = start here · 🆕 = published or newly revised in 2025–26.

**If you read six:** The maths: [Mathematics for Machine Learning](https://mml-book.github.io/) → Learning from data: [An Introduction to Statistical Learning](https://www.statlearning.com/) → Deep learning: [Understanding Deep Learning](https://udlbook.github.io/udlbook/) → Build the model: [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) → Build with the model: [AI Engineering: Building Applications with Foundation Models](https://github.com/chiphuyen/aie-book) → Build agents: [AI Agents in Depth](https://github.com/bojieli/ai-agent-book).

**If you build six from scratch:** Tensors & shapes: [Tensor Puzzles: 21 PyTorch Broadcasting Exercises](https://github.com/srush/Tensor-Puzzles) → Modern LLM blocks: [llama3-from-scratch: Matrix-by-Matrix Walkthrough](https://github.com/naklecha/llama3-from-scratch) → GPU kernels: [Triton Puzzles: Interactive GPU Kernel Exercises](https://github.com/gpu-mode/Triton-Puzzles) → Training speedrun: [modded-nanogpt: GPT-2 Training Speedrun](https://github.com/KellerJordan/modded-nanogpt) → RLVR reasoning: [GRPO-Zero: DeepSeek-R1 RLVR from Scratch](https://github.com/policy-gradient/GRPO-Zero) → Serving engine: [nano-vllm: Lightweight vLLM from Scratch](https://github.com/GeeeekExplorer/nano-vllm).

### Philosophy of the Field & Reading Lenses (Intuition · Rigor · Build · Applications)

*Start with why machines learn, then climb the seven layers of AI engineering through four complementary lenses: Intuition, Rigor, Build, and Applications.*

> Mastery comes from seeing every layer four ways: why it feels true (Intuition), why it holds up under proof (Rigor), what you can rebuild from scratch (Build), and how it ships (Applications).

| Stage | Driving question | Intuition | Rigor | Build | Applications |
| --- | --- | --- | --- | --- | --- |
| 1. **Philosophy & Science of the Field** *(Start Here)* | What does it mean for a machine to learn, reason, and align with human intent — and where are the limits? | [Why Machines Learn](https://anilananthaswamy.com/why-machines-learn) · [Mitchell · AI Guide](https://melaniemitchell.me/aibook/) · [The Alignment Problem](https://brianchristian.org/the-alignment-problem/) · [AI Snake Oil](https://press.princeton.edu/books/hardcover/9780691249131/ai-snake-oil) · [Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/) · [Russell · Human Compatible](https://people.eecs.berkeley.edu/~russell/hc.html) | [Hendrycks · AI Safety](https://www.aisafetybook.com/) · [AI Safety Atlas](https://ai-safety-atlas.com/) · [Patterns, Predictions, and Actions](https://mlstory.org/) | [ARENA 3.0 (Tutorials)](https://www.arena.education/) | [Molnar · Interpretable ML](https://christophm.github.io/interpretable-ml-book/) |
| 2. **Mathematical Foundations** *(The Math View)* | How do linear spaces, probability distributions, information, and gradients turn data into learnable functions? | [Strang · Linear Algebra](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html) · [Blitzstein · Probability](https://probabilitybook.net) | [Maths for ML](https://mml-book.github.io/) · [Linear Algebra Done Right](https://linear.axler.net/) · [MacKay · ITILA](http://www.inference.org.uk/mackay/itila/) · [Boyd · Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) | [Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles) · [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) · [Machine Learning Refined (2nd ed.)](https://mlrefined.com/) · [Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact) · [Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/) | [Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/) |
| 3. **Classical ML & Reinforcement Learning** *(Learning & Agency)* | How do algorithms generalize from finite samples — and how do agents learn to act from sparse rewards? | [ISLR / ISLP](https://www.statlearning.com/) · [100-Page ML Book](https://themlbook.com/) · [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html) · [Russell & Norvig · AIMA](https://aima.cs.berkeley.edu/) | [Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/) · [Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) · [Murphy · PML 1](https://probml.github.io/pml-book/book1.html) · [Murphy · PML 2](https://probml.github.io/pml-book/book2.html) · [Understanding ML](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/) · [Zhao · Math of RL](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) · [Murphy · RL Overview](https://arxiv.org/abs/2412.05265) | [ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) · [Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch) · [Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python) · [Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) · [CleanRL: single-file deep RL implementations](https://github.com/vwxyzjn/cleanrl) · [The 37 Implementation Details of Proximal Policy Optimization](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/) | [Géron · Hands-On ML](https://github.com/ageron/handson-mlp) · [Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book) · [LeRobot (Repo)](https://github.com/huggingface/lerobot) |
| 4. **Deep Learning & Generative Models** *(Representations)* | How do stacked differentiable layers learn features from raw data — and sample new worlds from noise? | [Nielsen · NN & DL](http://neuralnetworksanddeeplearning.com/) · [Little Book of DL](https://fleuret.org/public/lbdl.pdf) · [Understanding DL](https://udlbook.github.io/udlbook/) · [Foster · Generative DL](https://github.com/davidADSP/Generative_Deep_Learning_2nd_Edition) | [Goodfellow · Deep Learning](https://www.deeplearningbook.org/) · [Bishop & Bishop](https://www.bishopbook.com/) · [Principles of DL Theory](https://arxiv.org/abs/2106.10165) · [Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/) · [Flow Matching & Diffusion notes](https://arxiv.org/abs/2506.02070) · [Foundations of Computer Vision](https://visionbook.mit.edu/) | [Dive into DL 2e](https://d2l.ai/) · [labml Annotated Papers](https://nn.labml.ai/) · [The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion) · [micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd) · [Autodiff Puzzles](https://github.com/srush/Autodiff-Puzzles) · [tiny-diffusion: DDPM on 2D point clouds](https://github.com/tanelp/tiny-diffusion) · [Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching) · [Simple implementation of OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP) | [fastai book](https://github.com/fastai/fastbook) · [Chollet · DL with Python](https://deeplearningwithpython.io/) · [Hands-On Generative AI](https://github.com/genaibook/genaibook) · [HF Diffusion Class (Tutorial)](https://github.com/huggingface/diffusion-models-class) |
| 5. **Language Models, LLMs & Reasoning** *(Language & Scale)* | How does next-token prediction scale into general instruction-following and verifiable multi-step reasoning? | [Super Study Guide](https://superstudy.guide/transformers-large-language-models/) · [100-Page LM Book](https://www.thelmbook.com/) · [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) · [Deep (Learning) Focus](https://cameronrwolfe.substack.com/) | [SLP3](https://web.stanford.edu/~jurafsky/slp3/) · [Foundations of LLMs](https://arxiv.org/abs/2501.09223) · [RLHF book](https://rlhfbook.com) · [Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison) · [IR book](https://nlp.stanford.edu/IR-book/) | [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · [Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch) · [Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch) · [llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch) · [minbpe (Repo)](https://github.com/karpathy/minbpe) · [MiniMind (Repo)](https://github.com/jingyaogong/minimind) · [GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero) · [microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/) · [build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt) · [GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/) · [Transformers from scratch](https://peterbloem.nl/blog/transformers) · [makeMoE: sparse mixture-of-experts LM from scratch](https://github.com/AviSoori1x/makeMoE) · [mamba-minimal: Mamba in one PyTorch file](https://github.com/johnma2006/mamba-minimal) · [nanoVLM: the simplest VLM training repo](https://github.com/huggingface/nanoVLM) · [nanoAhaMoment: single-file RL for LLMs](https://github.com/McGill-NLP/nano-aha-moment) · [The Annotated S4](https://srush.github.io/annotated-s4/) | [Hands-On LLMs](https://www.llm-book.com/) |
| 6. **Training & Inference Systems** *(Hardware Physics)* | Where do memory bandwidth, GPU kernels, parallelism, and KV caches determine speed, scale, and unit cost? | [Scaling Book](https://jax-ml.github.io/scaling-book/) · [Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary) · [Inference Engineering](https://www.baseten.co/inference-engineering/) | [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) · [ML Systems (Reddi)](https://mlsysbook.ai) · [Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference) · [AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering) | [GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles) · [Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles) · [llm.c (Repo)](https://github.com/karpathy/llm.c) · [modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt) · [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) · [Stanford CS336 Repos](https://github.com/stanford-cs336) · [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM) · [flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal) · [Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial) · [LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles) · [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) · [Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang) · [Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html) · [Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) | [Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) · [Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) |
| 7. **AI Engineering & Agentic Systems** *(Production & Agents)* | How do you engineer prompts, context, harnesses, evals, and tool-using agents into trustworthy production software? | [Huyen · AI Engineering](https://github.com/chiphuyen/aie-book) · [Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) · [Principles of Building AI Agents](https://mastra.ai/book) · [An Illustrated Guide to AI Agents](https://www.oreilly.com/library/view/-/9798341662681) · [Beyond Vibe Coding](https://beyond.addy.ie/) | [Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book) · [ML in Production](https://mlip-cmu.github.io/book/) · [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/) · [LLM Security Playbook](https://www.oreilly.com/library/view/the-developers-playbook/9781098162191/) · [Context Engineering (García)](https://www.manning.com/books/context-engineering) | [Build an AI Agent (Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch) · [Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch) · [Build a Multi-Agent System](https://www.manning.com/books/build-a-multi-agent-system-from-scratch) · [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) · [mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent) · [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) · [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) · [Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/) · [HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction) | [Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/) · [DSPy Tutorials](https://dspy.ai/tutorials/) · [Building AI Agent Platforms](https://buildingaiagentplatforms.com/) · [AI Agents in Depth](https://github.com/bojieli/ai-agent-book) · [LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) · [HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction) |

### Mathematical foundations

Linear algebra, probability, information and optimisation: the four things every later page assumes.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Mathematics for Machine Learning](https://mml-book.github.io/) · **free** | Book | Deisenroth, Faisal & Ong · Cambridge University Press, 2020 | intro | Linear algebra, calculus & optimization · Probability, information & loss · Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning · Optimisation & training stability | Part I (ch. 2–7). Part II is a bonus once Part I is solid. |
| [Introduction to Linear Algebra](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html) | Book | Gilbert Strang · Wellesley-Cambridge Press, 6th ed., 2023 | intro | Linear algebra, calculus & optimization | Ch. 1–7, alongside the free 18.06 lectures. |
| [Linear Algebra Done Right](https://linear.axler.net/) · **free** | Book | Sheldon Axler · Springer, 4th ed., 2024 (open access) | advanced | Linear algebra, calculus & optimization | Only after a first course; ch. 1–3 and 5–7. |
| [Introduction to Probability](https://probabilitybook.net) · **free** | Book | Blitzstein & Hwang · Chapman & Hall/CRC, 2nd ed., 2019 | intro | Probability, information & loss | Ch. 1–5, 7 and 9, with the Stat 110 lectures. |
| [Information Theory, Inference, and Learning Algorithms](http://www.inference.org.uk/mackay/itila/) · **free** | Book | David J. C. MacKay · Cambridge University Press, 2003 | intermediate | Probability, information & loss · Model selection, calibration & evaluation · Bayesian inference, graphical models & MCMC | Ch. 1–6 for information theory; Part IV for inference. |
| [Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) · **free** | Book | Boyd & Vandenberghe · Cambridge University Press, 2004 | advanced | Optimisation & training stability | Ch. 2–5 and 9; the rest is reference. |
| 🆕 [Alice's Adventures in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/) · **free** | Book | Simone Scardapane · arXiv 2404.17625, v3 2025 | intermediate | Linear algebra, calculus & optimization · Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · The Transformer | Part I for the maths and autodiff; the attention chapters as a second view. |
| 🆕 [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) · **free** | Book | Stephen Boyd & Lieven Vandenberghe · Cambridge UP, 2018 (free PDF; Julia + Python companions) | intro | Linear algebra, calculus & optimization · Linear & generalized linear models · Clustering, mixture models & EM | Read chapters 4 (clustering), 5 (Gram–Schmidt), 12–14 (least squares, data fitting, classification); do the companion notebooks (github.com/vbartle/VMLS-Companions); stop before constrained least squares unless needed. |
| 🆕 [Machine Learning Refined (2nd ed.)](https://mlrefined.com/) | Book | Jeremy Watt, Reza Borhani, Aggelos Katsaggelos · Cambridge UP, 2020; notebooks maintained 2026 | intermediate | Linear algebra, calculus & optimization · Linear & generalized linear models · Dimensionality reduction & manifold learning | Do Part I (ch. 2–4: random search, gradient descent, Newton's method) with the notebooks, then ch. 5–8 for linear models and unsupervised learning; skip the neural-net chapters (stage dl-gen). |
| 🆕 [Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/) · **free** | Book | Allen B. Downey · O'Reilly, 2021; free online, notebooks updated 2026 | intro | Probability, information & loss · Bayesian inference, graphical models & MCMC | Read chapters 1–9 and run every notebook; ch. 18 (conjugate priors) is the payoff; stop before the PyMC chapter (19) if you only want from-scratch work. |

### Classical machine learning

Models, losses and honest evaluation, before any network. Still what wins on tables and what every eval borrows from.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [An Introduction to Statistical Learning](https://www.statlearning.com/) · **free** | Book | James, Witten, Hastie, Tibshirani & Taylor · Springer, Python ed. (ISLP) 2023; R 2nd ed. 2021 | intro | Probability, information & loss · Model selection, calibration & evaluation · Linear & generalized linear models · Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning | The chapters on regression, classification, resampling and trees. |
| [The Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/) · **free** | Book | Hastie, Tibshirani & Friedman · Springer, 2nd ed., 2009 | advanced | Statistical learning theory & double descent · Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Clustering, mixture models & EM · Time series, state spaces & forecasting | Ch. 7 (model assessment), 10 (boosting) and 15 (random forests) when you need the derivation. |
| [Pattern Recognition and Machine Learning](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) · **free** | Book | Christopher M. Bishop · Springer, 2006 | advanced | Probability, information & loss · Model selection, calibration & evaluation · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML · Clustering, mixture models & EM · Bayesian inference, graphical models & MCMC | Ch. 1–4. Use the rest as reference. |
| [Probabilistic Machine Learning: An Introduction](https://probml.github.io/pml-book/book1.html) · **free** | Book | Kevin P. Murphy · MIT Press, 2022 (online draft updated 2025) | intermediate | Probability, information & loss · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML · Clustering, mixture models & EM · Dimensionality reduction & manifold learning · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | The chapter for the gap in front of you; it is 800 pages. |
| [Probabilistic Machine Learning: Advanced Topics](https://probml.github.io/pml-book/book2.html) · **free** | Book | Kevin P. Murphy · MIT Press, 2023 | advanced | Bayesian inference, graphical models & MCMC · Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Causal inference, DAGs & counterfactuals · Time series, state spaces & forecasting · Deep generative models: VAE, GAN, flows & diffusion | Part IV when you need a generative-model family explained properly. |
| [Understanding Machine Learning: From Theory to Algorithms](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/) · **free** | Book | Shalev-Shwartz & Ben-David · Cambridge University Press, 2014 | advanced | Statistical learning theory & double descent · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Part I (ch. 2–7). |
| 🆕 [Hands-On Machine Learning with Scikit-Learn and PyTorch](https://github.com/ageron/handson-mlp) | Book | Aurélien Géron · O'Reilly, 2025 | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Feature engineering, data & explainability · Time series, state spaces & forecasting · Core architectures: MLP, CNN, RNN, residual · The Transformer | Part I for classical ML end to end; skim Part II if you follow Karpathy. |
| [Machine Learning with PyTorch and Scikit-Learn](https://github.com/rasbt/machine-learning-book) | Book | Raschka, Liu & Mirjalili · Packt, 2022 | intro | Trees, ensembles & tabular ML · Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · The Transformer | Ch. 2–7 for classical models; ch. 11–13 if you have not written a network from scratch. |
| [The Hundred-Page Machine Learning Book](https://themlbook.com/) · **free** | Book | Andriy Burkov · self-published, 2019 | intro | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Read it whole, once, as a map before ISLR. |
| [Patterns, Predictions, and Actions](https://mlstory.org/) · **free** | Book | Hardt & Recht · Princeton University Press, 2022 | advanced | Model selection, calibration & evaluation · Causal inference, DAGs & counterfactuals · Optimisation & training stability · Benchmarks & contamination | The generalisation and datasets chapters. |
| [Interpretable Machine Learning](https://christophm.github.io/interpretable-ml-book/) · **free** | Book | Christoph Molnar · self-published, 3rd ed., 2025 | intermediate | Trees, ensembles & tabular ML · Feature engineering, data & explainability | The SHAP and feature-importance chapters when a stakeholder asks why. |
| [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) | Book | Russell & Norvig · Pearson, 4th ed., 2020 | intermediate | Trees, ensembles & tabular ML · Reinforcement learning fundamentals · Tool use & the agent loop | Ch. 2 for the agent vocabulary; ch. 17 and 22 for decision making. |
| 🆕 [Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch) | Book | Joel Grus · O'Reilly, 2019; code on GitHub | intro | Linear & generalized linear models · Trees, ensembles & tabular ML · Clustering, mixture models & EM | Read ch. 4–8 (linear algebra, stats, probability, inference, gradient descent) and ch. 12–17 and 20 (kNN, naive Bayes, regression, logistic regression, trees, clustering); skip databases/MapReduce. |
| 🆕 [Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python) · **free** | Tutorial | Roger R. Labbe Jr. · Jupyter book on GitHub, 2014–24 (19k stars) | intermediate | Bayesian inference, graphical models & MCMC · Time series, state spaces & forecasting | Do notebooks 01–08 (through Designing Kalman Filters); add 12 (particle filters) for Bayesian filtering; skip appendices. |

### Deep learning

Backprop, optimisation and the architectures, from first principles to the Transformer.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Understanding Deep Learning](https://udlbook.github.io/udlbook/) · **free** | Book | Simon J. D. Prince · MIT Press, 2023 (free PDF updated 2026) | intermediate | Probability, information & loss · Statistical learning theory & double descent · Model selection, calibration & evaluation · Reinforcement learning fundamentals · Backprop & autograd · Optimisation & training stability · Deep learning theory: NTK, μP & feature learning · Core architectures: MLP, CNN, RNN, residual · Graph neural networks & geometric deep learning · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | The chapter that matches the gap. |
| [Deep Learning](https://www.deeplearningbook.org/) · **free** | Book | Goodfellow, Bengio & Courville · MIT Press, 2016 | advanced | Linear algebra, calculus & optimization · Probability, information & loss · Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | Part I and ch. 6–8. Skip Part III. |
| [Deep Learning: Foundations and Concepts](https://www.bishopbook.com/) · **free** | Book | Bishop & Bishop · Springer, 2024 | advanced | Probability, information & loss · Backprop & autograd · Optimisation & training stability · Graph neural networks & geometric deep learning · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | Reference, not cover-to-cover. |
| 🆕 [Dive into Deep Learning (2nd ed.)](https://d2l.ai/) · **free** | Book | Smola (2nd ed.; 1st ed. Zhang, Lipton, Li & Smola) · 2nd ed., 2026 (free online) | intermediate | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Modern block: RMSNorm, SwiGLU, GQA, MLA · Scaling laws & compute budgets · RL with verifiable rewards & reasoning · Kernels & FlashAttention | Read the Basics/Advanced chapters you are implementing, then jump into the 2nd edition's Language Models part. |
| [The Little Book of Deep Learning](https://fleuret.org/public/lbdl.pdf) · **free** | Book | François Fleuret · self-published, 2023 | intro | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · The Transformer | Read it whole in two evenings. |
| 🆕 [Deep Learning with Python](https://deeplearningwithpython.io/) · **free** | Book | Chollet & Watson · Manning, 3rd ed., 2025 | intro | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · The Transformer | The chapters on the workflow and on getting more out of your models. |
| [Deep Learning for Coders with fastai and PyTorch](https://github.com/fastai/fastbook) · **free** | Book | Howard & Gugger · O'Reilly, 2020 | intro | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Pretrain-then-finetune: BERT, GPT, T5 | Ch. 4 and ch. 13–17 for the from-scratch half. |
| [Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/) · **free** | Book | Michael Nielsen · Determination Press, 2015 | intro | Backprop & autograd · Optimisation & training stability | Ch. 1–3. |
| [The Principles of Deep Learning Theory](https://arxiv.org/abs/2106.10165) · **free** | Book | Roberts & Yaida, with Hanin · Cambridge University Press, 2022 | advanced | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning | The introduction and the criticality chapters, if you want a theory of initialisation. |

### Generative models, vision & multimodal

Diffusion, flow matching and vision-language models: the other half of generative AI.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| 🆕 [The Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/) · **free** | Book | Lai, Song, Kim, Mitsufuji & Ermon · arXiv 2510.21890, 2025 | advanced | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products · Diffusion language models | Parts A–B for the three views; the sampling and distillation parts when you need speed. |
| 🆕 [An Introduction to Flow Matching and Diffusion Models](https://arxiv.org/abs/2506.02070) · **free** | Book | Holderrieth & Erives · arXiv 2506.02070, v3 2026 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Diffusion language models | Read with the 6.S184 lectures and labs. |
| [Foundations of Computer Vision](https://visionbook.mit.edu/) · **free** | Book | Torralba, Isola & Freeman · MIT Press, 2024 | intermediate | Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The representation-learning and vision-language parts. |
| [Generative Deep Learning](https://github.com/davidADSP/Generative_Deep_Learning_2nd_Edition) | Book | David Foster · O'Reilly, 2nd ed., 2023 | intro | Deep generative models: VAE, GAN, flows & diffusion | Part II, one family per sitting. |
| [Hands-On Generative AI with Transformers and Diffusion Models](https://github.com/genaibook/genaibook) | Book | Sanseviero, Cuenca, Passos & Whitaker · O'Reilly, 2024 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Parameter-efficient fine-tuning · Speech-to-text (ASR) · Text-to-speech & voice design · Vision-language & omni models | The diffusion and fine-tuning chapters. |
| 🆕 [Vision Language Models](https://www.oreilly.com/library/view/vision-language-models/9798341624030/) | Book | Noyan, Marafioti, Farré & Zohar · O'Reilly, 2026 | intermediate | Document AI & multimodal RAG · Vision-language apps: images, documents, video & screens · Vision-language & omni models | The fine-tuning and multimodal-retrieval chapters. |

### NLP & language models

The text side of the story: n-grams, embeddings, retrieval, pretraining.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/) · **free** | Book | Jurafsky & Martin · 3rd ed. draft, August 2026 | intermediate | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Embeddings & vector spaces · Neural LMs, seq2seq & attention · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Core NLP tasks: extraction, QA & translation · Tokenization · Ingestion, chunking & vector databases · Search & retrieval · Speech-to-text (ASR) · Text-to-speech & voice design | The n-gram and embeddings chapters. |
| [Introduction to Information Retrieval](https://nlp.stanford.edu/IR-book/) · **free** | Book | Manning, Raghavan & Schütze · Cambridge University Press, 2008 | intermediate | Ingestion, chunking & vector databases · Search & retrieval · Evaluating RAG | The scoring, evaluation and ranking chapters. |
| [Natural Language Processing with Transformers](https://github.com/nlp-with-transformers/notebooks) | Book | Tunstall, von Werra & Wolf · O'Reilly, revised ed., 2022 | intermediate | Pretrain-then-finetune: BERT, GPT, T5 · Core NLP tasks: extraction, QA & translation · Distillation & small models | Ch. 1–4 and ch. 8. |
| 🆕 [Foundations of Large Language Models](https://arxiv.org/abs/2501.09223) · **free** | Book | Xiao & Zhu · arXiv 2501.09223, v4 October 2026 | intermediate | Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Decoding, sampling & speculation · Prompt engineering | One chapter at a time, as the overview before the papers. |
| ★ 🆕 [AI-Powered Search](https://www.manning.com/books/ai-powered-search) | Book | Grainger, Turnbull & Irwin · Manning, 2024 | intermediate | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Evaluating RAG · Search, recommendations & conversational commerce | The sparse-vs-dense and hybrid parts, then learning to rank. |

### LLMs from the inside

Build one, train one, align one. The books that open the model up.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) | Book | Sebastian Raschka · Manning, 2024 | intermediate | The Transformer · Tokenization · A pretraining run, end to end · Instruction tuning (SFT) · Parameter-efficient fine-tuning · Decoding, sampling & speculation | All seven chapters, typing the code. The written second view of what Karpathy builds. |
| 🆕 [Build a Reasoning Model (From Scratch)](https://github.com/rasbt/reasoning-from-scratch) | Book | Sebastian Raschka · Manning, 2026 | intermediate | RL with verifiable rewards & reasoning · Distillation & small models · Decoding, sampling & speculation | The inference-scaling chapters first; the RL chapters when you train. |
| ★ [Hands-On Large Language Models](https://www.llm-book.com/) | Book | Alammar & Grootendorst · O'Reilly, 2024 | intro | Embeddings & vector spaces · Tokenization · Parameter-efficient fine-tuning · Prompt engineering · Search & retrieval · RAG pipelines · GraphRAG & structured knowledge · Vision-language & omni models | The chapter for the application you are building. |
| [The Hundred-Page Language Models Book](https://www.thelmbook.com/) · **free** | Book | Andriy Burkov · self-published, 2025 | intermediate | Statistical LMs & perplexity · Neural LMs, seq2seq & attention · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 | Read once as a review. |
| [Super Study Guide: Transformers & Large Language Models](https://superstudy.guide/transformers-large-language-models/) | Guide | Afshine & Shervine Amidi · self-published, 2024 | intro | The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Preference alignment: RLHF, DPO · Quantization | Use as the picture book beside the CME295 lectures. |
| ★ 🆕 [Reinforcement Learning from Human Feedback](https://rlhfbook.com) · **free** | Book | Nathan Lambert · Manning, 2026 (web edition kept current) | intermediate | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Error analysis & LLM judges | The chapter for the method you are running. |
| 🆕 [Build a DeepSeek Model (From Scratch)](https://www.manning.com/books/build-a-deepseek-model-from-scratch) | Book | Raj Dandekar · Manning, MEAP 2026 | intermediate | Modern block: RMSNorm, SwiGLU, GQA, MLA · Mixture of experts · RL with verifiable rewards & reasoning | The MLA and MoE implementation chapters first; GRPO after Raschka's reasoning book. |

### Training & inference systems

GPUs, kernels, parallelism and serving: where the cost and the speed come from.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [The Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) · **free** | Playbook | Hugging Face (SmolLM team) · online, 2025 | intermediate | Pretraining & synthetic data · Modern block: RMSNorm, SwiGLU, GQA, MLA · A pretraining run, end to end · Instruction tuning (SFT) | Read it whole before your own training run. |
| 🆕 [How to Scale Your Model](https://jax-ml.github.io/scaling-book/) · **free** | Playbook | Austin et al. (Google DeepMind) · online, 2025 | advanced | Scaling laws & compute budgets · Distributed training & precision · GPU performance & the roofline · Serving: batching, paging, prefix caching | Ch. 1 (rooflines) and the Transformer-maths chapter with a pencil. |
| 🆕 [The Ultra-Scale Playbook: Training LLMs on GPU Clusters](https://huggingface.co/spaces/nanotron/ultrascale-playbook) · **free** | Playbook | Hugging Face (nanotron team) · online, 2025 | advanced | Distributed training & precision | The data-parallel and tensor-parallel parts; the rest when you have the cluster. |
| [Deep Learning Tuning Playbook](https://github.com/google-research/tuning_playbook) · **free** | Playbook | Godbole, Dahl, Gilmer, Shallue & Nado · Google Research, 2023 | intermediate | Optimisation & training stability | The whole playbook; it is an hour. |
| [Machine Learning Engineering](https://github.com/stas00/ml-engineering) · **free** | Playbook | Stas Bekman · open book, updated continuously | intermediate | Distributed training & precision · GPU performance & the roofline · Serving: batching, paging, prefix caching | The debugging and hardware chapters. |
| 🆕 [Inference Engineering](https://www.baseten.co/inference-engineering/) · **free** | Playbook | Philip Kiely · Baseten Books, 2026 | intro | Memory maths & the KV cache · Serving: batching, paging, prefix caching · Quantization · Cost, unit economics & model lifecycle | Read it whole as the overview before the vLLM docs. |
| 🆕 [AI Systems Performance Engineering](https://github.com/cfregly/ai-performance-engineering) | Book | Chris Fregly · O'Reilly, 2025 | advanced | Distributed training & precision · GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching | The profiling chapters first; the rest by the bottleneck you measured. |
| 🆕 [CUDA for LLMs: Building Fast Transformer Kernels](https://www.manning.com/books/cuda-for-llms) | Book | Elliot Arledge · Manning, Nov 2026 | advanced | GPU performance & the roofline · Kernels & FlashAttention | The online-softmax, tiled-GEMM and FlashAttention chapters. |
| 🆕 [GPU Programming with Triton: Accelerate AI Training and Inference](https://www.manning.com/books/gpu-programming-with-triton) | Book | Harshwardhan Fartale · Manning, MEAP 2026 | intermediate | GPU performance & the roofline · Kernels & FlashAttention | The tiling, fusion and FlashAttention chapters. |
| 🆕 [Quantization and Fast Inference](https://www.manning.com/books/quantization-and-fast-inference) | Book | Vivek Kalyanarangan · Manning, 2026 | intermediate | Memory maths & the KV cache · Quantization · Local & on-device LLM apps | The outlier, KV-cache quantization and FP4/GGUF chapters. |
| 🆕 [Programming Massively Parallel Processors](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) | Book | Hwu, Kirk & El Hajj · Morgan Kaufmann, 5th ed., 2026 | advanced | GPU performance & the roofline · Kernels & FlashAttention | Ch. 1–6, then the chapter for the pattern you are writing. |
| [Machine Learning Systems](https://mlsysbook.ai) · **free** | Book | Vijay Janapa Reddi · open textbook, 2026 (MIT Press print forthcoming) | intro | GPU performance & the roofline · Quantization · Observability & tracing | The model-optimisation and hardware-acceleration chapters. |

### AI engineering: building with LLMs

Prompts, context, retrieval, evaluation, security and production. What you ship around the model.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [AI Engineering: Building Applications with Foundation Models](https://github.com/chiphuyen/aie-book) | Book | Chip Huyen · O'Reilly, 2025 | intermediate | Pretraining & synthetic data · Parameter-efficient fine-tuning · Serving: batching, paging, prefix caching · Prompt engineering · Routing, caching & the gateway · Choosing models: APIs, open weights & self-hosting · RAG pipelines · Evaluating RAG · Text-to-SQL & structured data · Tool use & the agent loop · AI product & UX: streaming, generative UI, trust · Benchmarks & contamination · Error analysis & LLM judges | The two evaluation chapters first, then the chapter for what you are building. |
| [Designing Machine Learning Systems](https://github.com/chiphuyen/dmls-book) | Book | Chip Huyen · O'Reilly, 2022 | intermediate | Model selection, calibration & evaluation · Feature engineering, data & explainability · Observability & tracing | Ch. 8–9 on shift and monitoring. |
| 🆕 [Machine Learning in Production: From Models to Products](https://mlip-cmu.github.io/book/) · **free** | Book | Christian Kästner · MIT Press, 2025 (open access) | intermediate | Model selection, calibration & evaluation · Guardrails & safety training · Observability & tracing | The quality-assurance and operations parts. |
| ★ 🆕 [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/) | Book | Shankar & Husain · O'Reilly, 2026 | intermediate | Evaluating RAG · Error analysis & LLM judges · Agent evaluation & reliability · Observability & tracing | The error-analysis chapters before anything else. |
| [LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) | Book | Iusztin & Labonne · Packt, 2024 | intermediate | Parameter-efficient fine-tuning · Ingestion, chunking & vector databases · RAG pipelines · Evaluating RAG · Error analysis & LLM judges · Observability & tracing | Follow the one project through; skip the tooling you do not use. |
| [Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) | Book | Berryman & Ziegler · O'Reilly, 2024 | intermediate | Prompt engineering · Context engineering · Tool use & the agent loop | Part II on assembling the prompt. |
| 🆕 [Designing Large Language Model Applications](https://www.oreilly.com/library/view/designing-large-language/9781098150495/) | Book | Suhas Pai · O'Reilly, 2025 | intermediate | Parameter-efficient fine-tuning · Decoding, sampling & speculation · RAG pipelines | The adaptation and RAG chapters. |
| 🆕 [LLMs in Production](https://www.manning.com/books/llms-in-production) | Book | Brousseau & Sharp · Manning, 2024 | intermediate | Serving: batching, paging, prefix caching · Observability & tracing | The deployment and infrastructure chapters. |
| [The Developer's Playbook for Large Language Model Security](https://www.oreilly.com/library/view/the-developers-playbook/9781098162191/) | Book | Steve Wilson · O'Reilly, 2024 | intro | Prompt injection & agent security · Guardrails & safety training | The trust-boundary and prompt-injection chapters. |
| 🆕 [Context Engineering: Build Consistent, Accurate, Predictable AI Systems](https://www.manning.com/books/context-engineering) | Book | Boni García · Manning, 2026 | intermediate | Context engineering · Harness engineering · Observability & tracing | The state management, harness and context-observability chapters. |
| ★ 🆕 [The Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/) | Book | Drew Breunig (ed.) · O'Reilly, 2026 | intermediate | Prompt engineering · Context engineering · Coding-agent harnesses | Ch. 1 on the shift from prompting to context engineering and Ch. 5 on coding-agent system prompts. |
| 🆕 [Context Engineering with DSPy](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/) | Book | Mike Taylor · O'Reilly, Nov 2026 | intermediate | Prompt engineering · Context engineering · Coding-agent harnesses | Ch. 2 (DSPy basics), Ch. 8 (agents + MCP) and Ch. 11 (optimising coding agents). |
| 🆕 [Building LLM Applications with DSPy](https://www.manning.com/books/building-llm-applications-with-dspy) | Book | Serj Smorodinsky & Brett Kennedy · Manning, 2026 | intermediate | Prompt engineering · RAG pipelines · Error analysis & LLM judges | The custom-metrics, judge-calibration and RAG optimisation chapters. |
| 🆕 [Build an Advanced RAG Application (From Scratch)](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch) | Book | Hamza Farooq · Manning, 2026 | intermediate | Structured output & function calling · Search & retrieval · RAG pipelines | The chunking, hybrid retrieval and RAG evaluation chapters. |
| 🆕 [Essential GraphRAG](https://www.manning.com/books/essential-graphrag) | Book | Tomaž Bratanič & Oskar Hane · Manning, 2025 | intermediate | RAG pipelines · GraphRAG & structured knowledge | The graph-construction, hybrid retrieval and GraphRAG evaluation chapters. |
| 🆕 [Knowledge Graphs and LLMs in Action](https://www.manning.com/books/knowledge-graphs-and-llms-in-action) | Book | Alessandro Negro et al. · Manning, 2025 | intermediate | GraphRAG & structured knowledge · Tool use & the agent loop | The GraphRAG integration and LangGraph agent chapters. |
| 🆕 [Generative AI Design Patterns](https://www.oreilly.com/library/view/generative-ai-design/9798341622654/) | Book | Valliappa Lakshmanan & Hannes Hapke · O'Reilly, Oct 2025 | intermediate | Routing, caching & the gateway · Prompt, RAG or fine-tune? Adapting a model to your product · RAG pipelines · Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop · Guardrails & safety training | The agent and composition chapters; the rest as a lookup. |
| 🆕 [A Simple Guide to Retrieval Augmented Generation](https://www.manning.com/books/a-simple-guide-to-retrieval-augmented-generation) | Book | Abhinav Kimothi · Manning, 2025 | intro | Ingestion, chunking & vector databases · RAG pipelines · Query understanding & agentic RAG · Evaluating RAG | Chapters 1, 3, 5 and 9. |

### Agents & AI-assisted software engineering

Tool-using agents, their harnesses, platforms, and writing software with them.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [AI Agents in Depth](https://github.com/bojieli/ai-agent-book) · **free** | Book | Bojie Li · open book, 2025–26 | intermediate | Training agents (agentic RL) · Distillation & small models · Context engineering · RAG pipelines · Query understanding & agentic RAG · GraphRAG & structured knowledge · Text-to-SQL & structured data · Tool use & the agent loop · Agent memory · Protocols & skills: MCP, A2A · Coding-agent harnesses · GUI & OS computer-use agents · Multi-agent systems · Deep research & self-improving agents · Multi-agent social, market & user simulations · Agent evaluation & reliability | Ch. 2–5 and 7 are the core. |
| ★ 🆕 [AI Agents: The Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide) | Book | Nicole Koenigstein · O'Reilly, Aug 2026 | intermediate | Harness engineering · Loop engineering · Tool use & the agent loop · Agent evaluation & reliability | Ch. 1 (blueprint), Ch. 8 (evals & observability) and Ch. 10 (persistent memory). |
| 🆕 [Building AI Agent Platforms](https://buildingaiagentplatforms.com/) | Book | Ben O'Mahony & Fabian Nonnenmacher · O'Reilly, 2026 | intermediate | Graph engineering · Guardrails & safety training · Observability & tracing · Cost, unit economics & model lifecycle | Ch. 3 (platform building blocks) and the governance and observability chapters. |
| 🆕 [AI Agents in Action, 2nd Ed.](https://www.manning.com/books/ai-agents-in-action-second-edition) | Book | Micheal Lanham · Manning, Jun 2026 | intro | Tool use & the agent loop · Protocols & skills: MCP, A2A · Multi-agent systems | The MCP/A2A integration and multi-agent collaboration chapters. |
| 🆕 [Build an AI Agent (From Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch) | Book | Jungjun Hur & Younghee Song · Manning, Jul 2026 | intro | Context engineering · Tool use & the agent loop · Deep research & self-improving agents | Build the entire research agent without skipping the framework-free tool loop. |
| 🆕 [Build a Multi-Agent System (from Scratch)](https://www.manning.com/books/build-a-multi-agent-system-from-scratch) | Book | Val Andrei Fajardo · Manning, 2026 | intermediate | Graph engineering · Protocols & skills: MCP, A2A · Multi-agent systems | The processing-loop, MCP server and A2A coordination chapters. |
| 🆕 [Building Applications with AI Agents](https://www.oreilly.com/library/view/building-applications-with/9781098176495/) | Book | Michael Albada · O'Reilly, 2025 | intermediate | Tool use & the agent loop · Agent frameworks & SDKs · Agent memory · Multi-agent systems · Agent evaluation & reliability | The orchestration and measurement chapters. |
| 🆕 [Agentic Design Patterns](https://link.springer.com/book/10.1007/978-3-032-01402-3) | Book | Antonio Gulli · Springer, 2025 | intro | Tool use & the agent loop · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Protocols & skills: MCP, A2A · Multi-agent systems · Guardrails & safety training | Use as a pattern catalogue when naming what you built. |
| 🆕 [Principles of Building AI Agents](https://mastra.ai/book) · **free** | Guide | Sam Bhagwat · Mastra, 3rd ed., 2026 | intro | Tool use & the agent loop · Agent frameworks & SDKs · Agent memory · Protocols & skills: MCP, A2A | Read in one sitting before choosing a framework. |
| 🆕 [Beyond Vibe Coding](https://beyond.addy.ie/) | Book | Addy Osmani · O'Reilly, 2025 | intro | Coding-agent harnesses | The chapters on review and on the 70% problem. |
| 🆕 [Vibe Coding](https://itrevolution.com/product/vibe-coding-book/) | Book | Gene Kim & Steve Yegge · IT Revolution, 2025 | intro | Coding-agent harnesses | Parts 2–3 on the inner and outer development loops. |
| 🆕 [Designing Multi-Agent Systems](https://multiagentbook.com/) | Book | Victor Dibia · self-published, Nov 2025 (updated Aug 2026) | intermediate | Tool use & the agent loop · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Multi-agent systems | Part II (building) with the code open. |
| 🆕 [An Illustrated Guide to AI Agents](https://www.oreilly.com/library/view/-/9798341662681) | Book | Maarten Grootendorst & Jay Alammar · O'Reilly, 2026 (early release) | intro | Tool use & the agent loop · Planning & reasoning in agents | The tools, memory and planning chapters if you learn from pictures. |

### Reinforcement learning

The theory under RLHF, RL with verifiable rewards and agent training.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| [Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book-2nd.html) · **free** | Book | Sutton & Barto · MIT Press, 2nd ed., 2018 | intermediate | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization | Ch. 3 (MDPs) and ch. 13 (policy gradients). |
| 🆕 [Reinforcement Learning: An Overview](https://arxiv.org/abs/2412.05265) · **free** | Guide | Kevin P. Murphy · arXiv 2412.05265, v5 2025 | advanced | Reinforcement learning fundamentals · Training agents (agentic RL) | The policy-gradient chapter and the LLM chapter. |
| 🆕 [Mathematical Foundations of Reinforcement Learning](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) · **free** | Book | Shiyu Zhao · Springer / Tsinghua University Press, 2025 | intermediate | Reinforcement learning fundamentals | Ch. 1–3 and 9. |

### Safety, limits & the big picture

What can go wrong, what the field does not know yet, and how it got here.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| [Introduction to AI Safety, Ethics, and Society](https://www.aisafetybook.com/) · **free** | Book | Dan Hendrycks · CRC Press, 2025 | intro | Guardrails & safety training | The single-agent safety chapter. |
| 🆕 [AI Safety Atlas](https://ai-safety-atlas.com/) · **free** | Guide | Markov Grey, Charbel-Raphaël Segerie et al. · open textbook, 2025, updated quarterly | intro | Mechanistic interpretability · Agent evaluation & reliability · Guardrails & safety training | The evaluations and interpretability chapters. |
| [The Alignment Problem](https://brianchristian.org/the-alignment-problem/) | Book | Brian Christian · W. W. Norton, 2020 | intro | Reinforcement learning fundamentals · Guardrails & safety training | Part II on agency reads as the backstory of reinforcement learning. |
| [Why Machines Learn](https://anilananthaswamy.com/why-machines-learn) | Book | Anil Ananthaswamy · Dutton, 2024 | intro | Linear algebra, calculus & optimization · Trees, ensembles & tabular ML · Backprop & autograd | Read before or beside a textbook, for the why. |
| [AI Snake Oil](https://press.princeton.edu/books/hardcover/9780691249131/ai-snake-oil) | Book | Narayanan & Kapoor · Princeton University Press, 2024 | intro | Benchmarks & contamination | The chapters on prediction and on why benchmark results mislead. |
| [The Book of Why: The New Science of Cause and Effect](https://bayes.cs.ucla.edu/WHY/) | Book | Judea Pearl & Dana Mackenzie · Basic Books, 2018 | intro | Model selection, calibration & evaluation · Bayesian inference, graphical models & MCMC · Causal inference, DAGs & counterfactuals | Ch. 1 (Ladder of Causation), Ch. 3–4 (confounding and the backdoor criterion) and Ch. 8 (counterfactuals). |
| [Human Compatible: Artificial Intelligence and the Problem of Control](https://people.eecs.berkeley.edu/~russell/hc.html) | Book | Stuart Russell · Viking, 2019 | intro | Reinforcement learning fundamentals · Preference alignment: RLHF, DPO · Guardrails & safety training | Ch. 5–7 on objective misspecification and the three principles for provably beneficial machines. |
| [Artificial Intelligence: A Guide for Thinking Humans](https://melaniemitchell.me/aibook/) | Book | Melanie Mitchell · Farrar, Straus and Giroux, 2019 | intro | Model selection, calibration & evaluation · Core architectures: MLP, CNN, RNN, residual · Benchmarks & contamination | The chapters on deep learning's brittleness, the barrier of meaning, and what benchmarks miss. |

### Repo tutorials & from-scratch builds

Runnable GitHub repositories and GPU/tensor puzzles that teach LLMs, kernels, serving and RL by implementing them line by line.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [nano-vllm: Lightweight vLLM from Scratch](https://github.com/GeeeekExplorer/nano-vllm) · **free** | Repo tutorial | GeeeekExplorer · GitHub repo, 2025–26 | intermediate | Memory maths & the KV cache · Serving: batching, paging, prefix caching | Read scheduler, block_manager and model_runner side by side; run the offline benchmark. |
| ★ 🆕 [modded-nanogpt: GPT-2 Training Speedrun](https://github.com/KellerJordan/modded-nanogpt) · **free** | Repo tutorial | Keller Jordan & contributors · GitHub repo, 2024–26 | advanced | Optimisation & training stability · Modern block: RMSNorm, SwiGLU, GQA, MLA · A pretraining run, end to end · Automated research & open-ended discovery | Read the PR changelog from record #1 to latest — each commit is a peer-reviewed ablation. |
| 🆕 [MiniMind: Train an LLM / VLM from Scratch in 2 Hours](https://github.com/jingyaogong/minimind) · **free** | Repo tutorial | Jingyao Gong · GitHub repo, 2025–26 | intro | Mixture of experts · A pretraining run, end to end · Instruction tuning (SFT) · Vision-language & omni models | Run pretrain → SFT → DPO on one GPU, then inspect the MoE and GRPO scripts. |
| [llm.c: LLM Training in Raw C & CUDA](https://github.com/karpathy/llm.c) · **free** | Repo tutorial | Andrej Karpathy · GitHub repo, 2024–26 | advanced | A pretraining run, end to end · GPU performance & the roofline · Kernels & FlashAttention | Read train_gpt2.c first (CPU reference), then follow the CUDA kernel progression. |
| [minbpe: Minimal Clean Byte-Level BPE](https://github.com/karpathy/minbpe) · **free** | Repo tutorial | Andrej Karpathy · GitHub repo, 2024 | intro | Tokenization | Solve the four exercises in exercise.md from scratch. |
| ★ [llama3-from-scratch: Matrix-by-Matrix Walkthrough](https://github.com/naklecha/llama3-from-scratch) · **free** | Repo tutorial | Nishant Aklecha · GitHub repo, 2024–25 | intro | The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context | Step through every cell while checking tensor shapes against the diagrams. |
| ★ 🆕 [GRPO-Zero: DeepSeek-R1 RLVR from Scratch](https://github.com/policy-gradient/GRPO-Zero) · **free** | Repo tutorial | policy-gradient (Jiayi Pan et al.) · GitHub repo, 2025 | intermediate | RL with verifiable rewards & reasoning · Training agents (agentic RL) | Read grpo.py line by line and watch the reward and response-length curves climb. |
| 🆕 [Open-R1: Open Reproduction of DeepSeek-R1](https://github.com/huggingface/open-r1) · **free** | Repo tutorial | Hugging Face · GitHub repo, 2025–26 | intermediate | Pretraining & synthetic data · Instruction tuning (SFT) · RL with verifiable rewards & reasoning | Read the recipes/ configs and src/open_r1/grpo.py to see production RLVR wiring. |
| 🆕 [verl: Volcano Engine RL for LLMs & Agents](https://github.com/verl-project/verl) · **free** | Repo tutorial | verl-project (ByteDance Seed) · GitHub repo, 2025–26 | advanced | Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Training agents (agentic RL) | Start with examples/grpo_trainer and the multi-turn agentic rollout tutorials. |
| 🆕 [TorchTitan: PyTorch-Native 4D Parallel Pretraining](https://github.com/pytorch/torchtitan) · **free** | Repo tutorial | PyTorch Team (Meta) · GitHub repo, 2024–26 | advanced | Distributed training & precision · A pretraining run, end to end · Quantization | Trace parallelize_llama.py to see composable 3D/4D parallelism in clean PyTorch. |
| ★ [Triton Puzzles: Interactive GPU Kernel Exercises](https://github.com/gpu-mode/Triton-Puzzles) · **free** | Repo tutorial | Sasha Rush & GPU MODE · GitHub repo, 2024–26 | intermediate | GPU performance & the roofline · Kernels & FlashAttention | Solve puzzles 1–12 in order without peeking; use the built-in interpreter mode to debug. |
| [GPU Puzzles: Learn CUDA Threading in 14 Exercises](https://github.com/srush/GPU-Puzzles) · **free** | Repo tutorial | Sasha Rush · GitHub repo, 2022–25 | intro | GPU performance & the roofline · Kernels & FlashAttention | Complete all 14 puzzles before opening PMPP or writing raw CUDA C++. |
| [Tensor Puzzles: 21 PyTorch Broadcasting Exercises](https://github.com/srush/Tensor-Puzzles) · **free** | Repo tutorial | Sasha Rush · GitHub repo, 2022–25 | intro | Linear algebra, calculus & optimization · Backprop & autograd | Finish all 21 puzzles in one weekend. |
| 🆕 [GenAI_Agents: 64 Runnable Agent Tutorial Notebooks](https://github.com/NirDiamant/GenAI_Agents) · **free** | Repo tutorial | Nir Diamant · GitHub repo, 2024–26 | intro | Loop engineering · Structured output & function calling · Tool use & the agent loop · Multi-agent systems | Pick 3–4 patterns that match your use case; compare minimal Python vs graph implementations. |
| ★ 🆕 [Stanford CS336 Assignments: LM, Triton, DDP & RL](https://github.com/stanford-cs336) · **free** | Repo tutorial | Stanford CS336 (Hashimoto & Liang) · GitHub org, 2025–26 | advanced | Tokenization · Distributed training & precision · RL with verifiable rewards & reasoning · Kernels & FlashAttention | Do A1 (BPE + Transformer) and A2 (FlashAttention-2 + DDP) with all pytest suites green. |
| 🆕 [LeRobot: Open Robotics & VLA Training Tutorials](https://github.com/huggingface/lerobot) · **free** | Repo tutorial | Hugging Face · GitHub repo, 2024–26 | intermediate | Vision-language & omni models · World models & embodied agents (VLA) | Run the simulated PushT / ALOHA policy tutorial, then inspect the VLA training script. |
| 🆕 [MLX-LM: Local Serving, Quantization & LoRA on Apple Silicon](https://github.com/ml-explore/mlx-lm) · **free** | Repo tutorial | Apple ML Research · GitHub repo, 2024–26 | intro | Parameter-efficient fine-tuning · Quantization · Local & on-device LLM apps | Follow the README tutorials for 4-bit quantization, local OpenAI-compatible serving and LoRA. |
| 🆕 [Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact) · **free** | Repo tutorial | Matthew Johnson (mattjj) · GitHub repo, 2017–20 | intermediate | Linear algebra, calculus & optimization · Backprop & autograd | Read the README, then fill in the stubbed core (tracer, VJPs for a dozen primitives) and check against finite differences; stop once grad(grad(tanh)) works. |
| 🆕 [ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) · **free** | Repo tutorial | Erik Linder-Norén · GitHub repo, 2017–23 (33k stars) | intermediate | Linear & generalized linear models · Trees, ensembles & tabular ML · Clustering, mixture models & EM | Use as reference solutions: re-implement supervised_learning/{regression, logistic_regression, decision_tree, gradient_boosting} and unsupervised_learning/{k_means, gaussian_mixture_model, principal_component_analysis} yourself first, then diff. |
| 🆕 [Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) · **free** | Repo tutorial | Shangtong Zhang et al. · GitHub repo, 2016–24 (15k stars) | intermediate | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization | Read a chapter of 'suttonbarto', reproduce its figure yourself, then compare with chapter02, 04, 05, 06, 07, 13 scripts; stop after chapter 13. |
| 🆕 [CleanRL: single-file deep RL implementations](https://github.com/vwxyzjn/cleanrl) · **free** | Repo tutorial | Shengyi Huang et al. · GitHub repo + JMLR 2022, maintained 2026 | advanced | Deep RL: DQN, PPO, actor-critic & AlphaZero | Rewrite cleanrl/dqn.py and cleanrl/ppo.py from a blank file on CartPole, compare learning curves with docs.cleanrl.dev, then ppo_atari.py; stop before multi-GPU and envpool variants. |
| 🆕 [micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd) · **free** | Repo tutorial | Andrej Karpathy · GitHub repo, 2020–26 (19k★) | intro | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual | Write engine.py yourself from the z2h lecture 1 before reading the repo; stop once your Value class trains the moons MLP and its grads match torch. |
| 🆕 [Autodiff Puzzles](https://github.com/srush/Autodiff-Puzzles) · **free** | Repo tutorial | Sasha Rush · Notebook puzzles, 2022–24 | intermediate | Backprop & autograd | Do all puzzles after Tensor Puzzles; stop when each derivative passes the built-in checker. |
| 🆕 [tiny-diffusion: DDPM on 2D point clouds](https://github.com/tanelp/tiny-diffusion) · **free** | Repo tutorial | Tanel Pärnamaa · GitHub repo, 2023–24 | intro | Deep generative models: VAE, GAN, flows & diffusion | Re-implement ddpm.py (schedule, q_sample, MLP noise model, sampler) from the DDPM paper; stop once your dino samples look right, then run its ablations. |
| 🆕 [Simple implementation of OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP) · **free** | Repo tutorial | Moein Shariatnia · GitHub tutorial, 2021–25 | intermediate | Self-supervised & contrastive learning · Vision-language & omni models | Write the projection heads and contrastive loss yourself; stop after text-to-image retrieval works on Flickr8k. |
| 🆕 [build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt) · **free** | Repo tutorial | Andrej Karpathy · GitHub repos, 2022–24 (nanoGPT 65k★, now deprecated in favour of nanochat) | intermediate | The Transformer · Distributed training & precision · A pretraining run, end to end | Follow the commits through the first training run and HellaSwag eval; nanoGPT's train.py is the reference, and nanochat is the next step. |
| 🆕 [makeMoE: sparse mixture-of-experts LM from scratch](https://github.com/AviSoori1x/makeMoE) · **free** | Repo tutorial | Avinash Sooriyarachchi · GitHub + Hugging Face blog, 2024 | intermediate | Mixture of experts | Read the HF blog walkthrough and both parts (routing, capacity); stop once your MoE Shakespeare model trains; nanoMoE adds load balancing at GPT-2 scale. |
| 🆕 [mamba-minimal: Mamba in one PyTorch file](https://github.com/johnma2006/mamba-minimal) · **free** | Repo tutorial | John Ma · GitHub repo, 2023–24 | advanced | Hybrid & sub-quadratic architectures | Re-implement selective_scan and MambaBlock, then load mamba-370m and match outputs; read Sasha Rush's 'Mamba: The Hard Way' only if heading to kernels. |
| 🆕 [nanoVLM: the simplest VLM training repo](https://github.com/huggingface/nanoVLM) · **free** | Repo tutorial | Hugging Face (Wiedmann, Roberts et al.) · GitHub repo + blog, 2025 | advanced | Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language & omni models | Read the HF blog tutorial (huggingface.co/blog/nanovlm), re-implement the ViT and projector, train on one GPU; stop before multi-node and image splitting. |
| 🆕 [nanoAhaMoment: single-file RL for LLMs](https://github.com/McGill-NLP/nano-aha-moment) · **free** | Repo tutorial | Kazemnejad, Aghajohari, Sordoni, Courville, Reddy (Mila / McGill) · GitHub repo + lecture videos, 2025 | advanced | RL with verifiable rewards & reasoning · Training agents (agentic RL) | Watch the lecture, then rewrite nano_r1_script.py's reward, advantage and loss pieces; stop when Countdown reward climbs on one GPU (TinyZero and simple_GRPO are alternatives). |
| 🆕 [flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal) · **free** | Repo tutorial | Peter Kim · GitHub repo, 2024 | intermediate | The Transformer · Kernels & FlashAttention | Read flash.cu once, then rewrite it from memory and match outputs. Stop before the backward pass, which the repo leaves out. |
| 🆕 [LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles) · **free** | Repo tutorial | Sasha Rush · GitHub repo / Colab, 2023 | intermediate | Distributed training & precision | Open puzzles.ipynb in Colab and do Puzzles 0–7 in order. The memory and time charts are the point, so read them after every puzzle. |
| 🆕 [Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial) · **free** | Repo tutorial | Hugging Face (Ferdinand Mom et al.) · GitHub repo + YouTube playlist, 2025 | advanced | Distributed training & precision · A pretraining run, end to end | Do step1–step8 alongside the playlist (https://www.youtube.com/playlist?list=PL-_armZiJvAnhcRr6yTJ0__f3Oi-LLi9S), checking loss against the single-GPU baseline after each step. Read picotron's main repo for context parallel and use the Ultra-Scale Playbook as the theory. |
| 🆕 [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) · **free** | Repo tutorial | PyTorch team (Horace He et al.) · GitHub repo + PyTorch blog, 2023–25 | intermediate | Distributed training & precision · Memory maths & the KV cache · Quantization · Decoding, sampling & speculation | Read the blog (https://pytorch.org/blog/accelerating-generative-ai-2/), then re-implement generate.py's KV cache, quantize.py's int8 weight-only path and tp.py, in that order. Skip the int4 GPTQ path unless you are on the quantization project. |
| 🆕 [Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang) · **free** | Repo tutorial | SGLang / LMSYS · GitHub repo + LMSYS blog, Dec 2025–26 | advanced | Memory maths & the KV cache · Serving: batching, paging, prefix caching | Do nano-vllm first. Then read mini-sglang's scheduler and radix cache, re-implement the radix prefix cache plus chunked prefill in your own engine, and benchmark the prefix hit rate. Stop before the multi-GPU parts. |
| 🆕 [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) · **free** | Repo tutorial | Geoffrey Huntley · GitHub repo + ghuntley.com/agent, 2025–26 (5.9k★) | intro | Structured output & function calling · Tool use & the agent loop · Coding-agent harnesses | Type along chat.go through edit_tool.go (the agent works by then); do code_search_tool.go, then port the loop to Python yourself. Read ghuntley.com/agent for the why. |
| 🆕 [mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent) · **free** | Repo tutorial | Princeton/Stanford SWE-agent team (Lieret, Jimenez, Yang, Press) · GitHub repo, 2025–26 (10k★) | intermediate | Agent sandboxes, code execution & permissions · Coding-agent harnesses · Evaluating coding agents | Write the 56-line agent on minimal-agent.com (query → parse bash block → subprocess.run → loop), then read agents/default.py and swap subprocess.run for docker exec. Stop before the YAML config/batch tooling unless you run SWE-bench. |
| 🆕 [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) · **free** | Repo tutorial | shareAI-lab · GitHub repo + learn.shareai.run, 2025–26 (81k★) | intermediate | Context engineering · Harness engineering · Spec-driven dev & agent skills · Coding-agent harnesses | Do s01–s08 in order (loop → compaction); that is a usable Claude-Code-like harness. Add s14 (MCP) and s17 (goal loop with independent evaluator); skip cron and teams on a first pass. |
| 🆕 [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) · **free** | Repo tutorial | Alexey Grigorev (DataTalks.Club) · GitHub + YouTube workshop, 2024–26 | intro | Embeddings & vector spaces · Search & retrieval · RAG pipelines | Do the whole notebook (about 2 h), then compare your TextSearch with minsearch's source (github.com/alexeygrigorev/minsearch) and add BM25 and RRF hybrid yourself. |

### Paper tutorials & annotated walkthroughs

Side-by-side annotated paper implementations, visual architecture comparisons and technical breakdowns of frontier papers.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Annotated Deep Learning Paper Implementations](https://nn.labml.ai/) · **free** | Paper tutorial | labml.ai · open web guide, 2020–26 | intermediate | Optimisation & training stability · Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA | Keep open beside any paper you read; start with Transformer, RoPE, LoRA and DDPM. |
| [The Annotated S4](https://srush.github.io/annotated-s4/) · **free** | Paper tutorial | Sasha Rush & Sidd Karamcheti · web walkthrough, 2022 | advanced | Neural LMs, seq2seq & attention · Hybrid & sub-quadratic architectures | Read Parts 1–2 to unlock every Mamba, DeltaNet and hybrid architecture paper. |
| [The Annotated Diffusion Model](https://huggingface.co/blog/annotated-diffusion) · **free** | Paper tutorial | Niels Rogge & Kashif Rasul (Hugging Face) · web walkthrough, 2022 | intermediate | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products | Read alongside the DDPM paper before moving to flow matching and DiT. |
| ★ 🆕 [The Big LLM Architecture Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison) · **free** | Paper tutorial | Sebastian Raschka · Ahead of AI, 2025–26 | intermediate | Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Mixture of experts · Hybrid & sub-quadratic architectures | Use as your visual cheat-sheet whenever a new open model report drops. |
| 🆕 [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) · **free** | Paper tutorial | Sebastian Raschka · Ahead of AI, 2025–26 | intro | RL with verifiable rewards & reasoning · Distillation & small models · Decoding, sampling & speculation | Read before diving into DeepSeek-R1, DAPO and GSPO. |
| 🆕 [Deep (Learning) Focus: Frontier Paper Walkthroughs](https://cameronrwolfe.substack.com/) · **free** | Paper tutorial | Cameron R. Wolfe · Substack monograph series, 2023–26 | intermediate | RL with verifiable rewards & reasoning · Training agents (agentic RL) · In-context learning & emergence · Context engineering | Read the monograph for the paper cluster you are studying. |
| 🆕 [Connectionism: Research Essays & Post-Training Tutorials](https://thinkingmachines.ai/blog/) · **free** | Paper tutorial | Thinking Machines Lab · technical blog, 2025–26 | advanced | RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning · Distillation & small models · GPU performance & the roofline | Read 'LoRA Without Regret', 'On-Policy Distillation' and 'Defeating Nondeterminism in LLM Inference'. |
| 🆕 [The 37 Implementation Details of Proximal Policy Optimization](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/) · **free** | Paper tutorial | Huang, Dossa, Raffin, Kanervisto & Wang · ICLR Blog Track, 2022 (+ video walk-throughs) | advanced | Deep RL: DQN, PPO, actor-critic & AlphaZero | Do the 13 core details + video on CartPole, then the 9 Atari details; read the continuous-action and LSTM sections only if you need them. |
| 🆕 [Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching) · **free** | Paper tutorial | Lipman, Havasi, Holderrieth, Shaul et al. (Meta FAIR) · arXiv 2412.06264 + GitHub library, 2024–26 | advanced | Deep generative models: VAE, GAN, flows & diffusion · Diffusion language models | Read guide §2–4 (arxiv.org/abs/2412.06264) and re-implement examples/standalone_flow_matching.ipynb; stop before the Riemannian and discrete examples unless needed. |
| 🆕 [microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/) · **free** | Tutorial | Andrej Karpathy · Blog post + gists, Feb 2026 | intro | Backprop & autograd · The Transformer | Step through the build-microgpt gist revisions and retype each one; stop when your file trains and samples names. |
| 🆕 [GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/) · **free** | Tutorial | Jay Mody · Blog post + repo, 2023 | intro | The Transformer · Decoding, sampling & speculation | Do the whole post; stop when your gpt2() reproduces the repo's sample output for the same prompt. |
| 🆕 [Transformers from scratch](https://peterbloem.nl/blog/transformers) · **free** | Tutorial | Peter Bloem (VU Amsterdam) · Blog post + former repo, 2019–24 | intro | The Transformer | Read once, then re-implement the block and the generator; stop after the enwik8 generator section. |
| 🆕 [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM) · **free** | Tutorial | Simon Boehm · Blog + GitHub repo (SGEMM_CUDA), 2022, repo updated 2025 | intermediate | GPU performance & the roofline · Kernels & FlashAttention | Code kernels 1–6 yourself (naive → coalescing → SMEM blocking → 1D and 2D blocktiling → vectorised loads) against the repo's runner. Read kernels 9–10 (autotuning, warptiling) as stretch. |
| 🆕 [Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html) · **free** | Tutorial | Maxime Labonne · Blog posts, 2023 | intro | Quantization | Implement both functions and the perplexity check from the first post, then read the GPTQ follow-up (https://mlabonne.github.io/blog/posts/4_bit_Quantization_with_GPTQ.html) for the algorithm. Stop before AutoGPTQ tooling. |
| 🆕 [Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/) · **free** | Tutorial | Bart de Goede · Blog + repo, 2021 (classic) | intro | Classical NLP, linguistics & lexical IR · Search & retrieval | Do the whole post. As your extension, replace TF-IDF with BM25 and add a field boost for titles (the author's suggested next steps). |

### Living playbooks & interactive tutorials

Continuously updated engineering guides, interactive documentation tutorials and hands-on open courses kept current with 2026 tooling.

| Title | Format | Authors · edition | Level | Covers | Where to start and stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [Hugging Face Smol Course: Hands-On Post-Training](https://github.com/huggingface/smol-course) · **free** | Tutorial | Hugging Face · GitHub tutorial course, 2025–26 | intro | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning · Quantization | Complete modules 1–4 end to end on a 1B–3B model. |
| 🆕 [Hugging Face MCP Course (with Anthropic)](https://huggingface.co/learn/mcp-course/unit0/introduction) · **free** | Tutorial | Hugging Face & Anthropic · interactive course, 2025–26 | intro | Structured output & function calling · Tool use & the agent loop · Protocols & skills: MCP, A2A | Units 1–3, building and deploying one real MCP server. |
| 🆕 [Hugging Face AI Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction) · **free** | Tutorial | Hugging Face · interactive course, 2025–26 | intro | Harness engineering · Tool use & the agent loop · Agent evaluation & reliability | Unit 1 (fundamentals), Unit 2 (frameworks) and the final GAIA evaluation unit. |
| [Hugging Face Diffusion Models Class](https://github.com/huggingface/diffusion-models-class) · **free** | Tutorial | Hugging Face · GitHub tutorial course, 2023–25 | intro | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products · Diffusion language models | Units 1–2 for from-scratch diffusion + guidance; Units 3–4 for Stable Diffusion. |
| 🆕 [Unsloth RL & GRPO Fine-Tuning Playbook](https://unsloth.ai/docs/get-started/reinforcement-learning-rl-guide) · **free** | Playbook | Unsloth AI · living docs & notebooks, 2025–26 | intro | RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning · Local & on-device LLM apps | Follow the reward-function design section and run one 1.5B–7B GRPO notebook. |
| ★ 🆕 [Modal GPU Glossary & Performance Guide](https://modal.com/gpu-glossary) · **free** | Guide | Modal · living reference guide, 2025–26 | intro | GPU performance & the roofline · Kernels & FlashAttention · Memory maths & the KV cache | Read the Device Hardware and Programming Model sections front to back; bookmark the rest. |
| [Triton Official Kernel Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) · **free** | Tutorial | OpenAI / Triton Team · official tutorials, 2024–26 | intermediate | GPU performance & the roofline · Kernels & FlashAttention | Run and modify tutorials 01–06; benchmark each against PyTorch eager and torch.compile. |
| 🆕 [DSPy Interactive Tutorials](https://dspy.ai/tutorials/) · **free** | Tutorial | Stanford NLP / DSPy Team · living tutorials, 2025–26 | intro | Prompt engineering · Context engineering · RAG pipelines · Evaluating coding agents | Work through the RAG, ReAct agent and MIPROv2/GEPA optimiser tutorials. |
| 🆕 [Agent Skills Specification & Authoring Guide](https://agentskills.io/home) · **free** | Guide | Agent Skills Open Standard · living spec & guide, 2025–26 | intro | Context engineering · Harness engineering · Protocols & skills: MCP, A2A | Read the specification and author one real reusable skill for your own repo. |
| ★ [ARENA 3.0: Transformers, RL & Interpretability Tutorials](https://www.arena.education/) · **free** | Tutorial | Callum McDougall & ARENA Team · interactive curriculum, 2024–26 | intermediate | Reinforcement learning fundamentals · The Transformer · Mechanistic interpretability · Guardrails & safety training | Chapter 1 (Transformers & Mechanistic Interpretability) is the gold-standard hands-on tutorial. |
| 🆕 [Chroma Context Rot Research & Long-Context Guide](https://www.trychroma.com/research/context-rot) · **free** | Guide | Chroma Research · interactive research guide, 2025–26 | intro | Position & long context · Context engineering · RAG pipelines | Read the interactive charts and apply the findings to your chunking and compaction budgets. |

## Build it yourself: exercises, projects & routes

The Build lens: learn each mechanism by implementing it. **Exercises** are one mechanism in one sitting; **projects** are a working system with a testable finish line; **routes** are ordered paths through the from-scratch resources above.

### Routes

**Classical ML & RL, rebuilt in NumPy** — Engineers who use scikit-learn/Gymnasium daily but have never written the algorithms · 10–14 weeks @ 8–10h/wk

1. **Math warm-up katas** · [Deep-ML problems](https://www.deep-ml.com/problems) — Solve linear-algebra problems 1–13 and 63 plus TensorTonic calculus-gradient-check; you now own matmul, eigen, SVD and gradient checking.
2. **Optimizers by hand** · [Machine Learning Refined (2nd ed.)](https://mlrefined.com/) — Implement gradient descent and Newton's method (ch. 2–4) and use them to fit linear and logistic regression (ch. 5–7).
3. **Linear models, graded** · [Stanford CS229](https://cs229.stanford.edu/) — Do Problem Set 1 (logistic regression, GDA, Poisson GLM) in NumPy.
4. **Trees and boosting** · [ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) — Write a CART tree, random forest and gradient boosting regressor; diff against decision_tree.py and gradient_boosting.py.
5. **Unsupervised + EM** · [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) — k-means from VMLS ch. 4, then a GMM with EM; check log-likelihood never decreases.
6. **Bayes and filtering** · [Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python) — Build a discrete Bayes filter and a 1-D then multivariate Kalman filter (notebooks 02–06).
7. **Tabular RL** · [Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) — Reproduce the 10-armed testbed, gridworld value iteration and cliff-walking SARSA vs Q-learning figures.
8. **Autograded RL** · [Berkeley CS188](https://inst.eecs.berkeley.edu/~cs188/) — Finish the Pacman MDP/RL project (value iteration, Q-learning, approximate Q-learning).
9. **Deep RL capstone** · [The 37 Implementation Details of Proximal Policy Optimization](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/) — Write PPO from a blank file using the 13 core details; match cleanrl ppo.py on CartPole-v1 (return ≥ 475).

**Interpretability, evals & alignment science by building** — ML engineers moving into safety, interpretability or evaluation research · 8–12 weeks @ 10–15h/wk

1. **Transformer from scratch** · [ARENA](https://github.com/callummcdougall/ARENA_3.0) — ARENA 1.1: write GPT-2 small yourself and load the real weights; logits must match.
2. **Probes and steering** · [ARENA 3.0 (Tutorials)](https://www.arena.education/) — ARENA 1.3.1–1.3.2: train linear probes and build function/steering vectors.
3. **Superposition → SAEs** · [ARENA 3.0 (Tutorials)](https://www.arena.education/) — ARENA 1.5.4 then 1.3.3: reproduce toy superposition, then train and interpret an SAE.
4. **Circuits** · [ARENA 3.0 (Tutorials)](https://www.arena.education/) — ARENA 1.4.1: find the IOI circuit with activation and path patching.
5. **Grokking replication** · [Neel Nanda's guides](https://www.neelnanda.io/mechanistic-interpretability/getting-started) — Train a 1-layer transformer on modular addition and recover the Fourier algorithm (ARENA 1.5.2).
6. **Evals as code** · [Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html) — Build a benchmark task, a custom scorer and an agent task in Inspect; report accuracy with clustered standard errors.
7. **Eval dataset generation** · [ARENA](https://github.com/callummcdougall/ARENA_3.0) — ARENA 3.1–3.3: design a threat-model eval, generate MCQ items with an LLM, quality-filter them, and run them in Inspect.
8. **Your own open problem** · [200 open problems (interp)](https://neelnanda.io/concrete-open-problems) — Pick one A/B-difficulty problem and write it up as a 2-page research note with code.

**The Karpathy route: from a scalar to a ChatGPT clone** — Programmers who learn best by typing along and want one coherent voice · 10–14 weeks @ 8–10h/wk

1. **Scalar autograd** · [micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd) — Write Value with +,*,tanh,backward and train a 2-layer MLP on moons.
2. **Char-level LMs** · [Zero to Hero](https://karpathy.ai/zero-to-hero.html) — makemore 1–5: bigram, MLP, BatchNorm, manual backprop ('backprop ninja'), WaveNet.
3. **Whole GPT, no libraries** · [microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/) — Retype microgpt.py revision by revision and train it on names.
4. **GPT in PyTorch** · [YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ) — 'Let's build GPT' to val loss ≈1.5 on tinyshakespeare, then the tokenizer lecture.
5. **Tokenizer** · [minbpe (Repo)](https://github.com/karpathy/minbpe) — Write the BPE trainer and GPT4Tokenizer and pass the tests against tiktoken.
6. **Reproduce GPT-2** · [build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt) — Follow the commits to a 124M pretraining run on FineWeb-Edu with HellaSwag eval.
7. **Full pipeline** · [nanochat / autoresearch](https://github.com/karpathy/nanochat) — Run and read nanochat end to end; swap in your own tokenizer or SFT data.
8. **Speedrun** · [modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt) — Reproduce a recent record and try one ablation.

**The Raschka route: from a book chapter to a reasoning model** — Learners who prefer a book with tested notebooks and one GPU or a laptop · 8–12 weeks @ 8h/wk

1. **Warm-up drills** · [Deep-ML problems](https://www.deep-ml.com/problems) — Softmax, cross-entropy, LayerNorm and self-attention problems (23, 134, 109, 53).
2. **Tokenise and attend** · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) — Chapters 2–3: data loader with BPE, then causal multi-head attention.
3. **GPT and pretraining** · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) — Chapters 4–5: GPT model, training loop, load GPT-2 weights; add the KV-cache bonus.
4. **Fine-tune** · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) — Chapters 6–7 plus appendix E (LoRA) and the DPO bonus notebook.
5. **Modern blocks** · [llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch) — Convert GPT to Llama: RoPE, RMSNorm, SwiGLU, GQA.
6. **MoE and MLA** · [Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch) — Implement MLA and MoE with shared experts.
7. **Reasoning** · [Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch) — Inference-time scaling, then GRPO/RLVR on math problems.

**The graded-assignments route: CS231n to CS336** — Self-learners who want unit tests and university-grade rigour · 16–20 weeks @ 10–12h/wk

1. **NumPy nets** · [Stanford CS231n](https://cs231n.github.io/) — A1–A2: softmax, 2-layer net, BatchNorm, dropout, conv layers with gradient checks.
2. **Your own framework** · [Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/) — Modules 0–2 and 4: autodiff, strided tensors, conv nets on MNIST.
3. **Generative models** · [Stanford CS231n](https://cs231n.github.io/) — A3: transformer captioning, DDPM, CLIP/DINO.
4. **Flow matching** · [MIT 6.S184](https://diffusion.csail.mit.edu/) — Labs 1–3: ODE/SDE simulation, flow and score matching, then a diffusion transformer with a VAE.
5. **Attention, graded** · [Stanford CS224n](https://web.stanford.edu/class/cs224n/) — Assignment 3: self-attention and Transformers.
6. **LM from scratch** · [Stanford CS336 Repos](https://github.com/stanford-cs336) — CS336 A1: BPE, transformer LM, AdamW, training loop, all tests green.
7. **Alignment and RL** · [Stanford CS336 Repos](https://github.com/stanford-cs336) — CS336 A5: SFT, then GRPO on math with verifiable rewards.

**From vector add to FlashAttention** — ML engineers who know PyTorch and some C and want to write fast GPU kernels · 10–14 weeks @ 8–10h/wk

1. **Think in tensors** · [Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles) — Solve all 21 puzzles. You get a feel for index maps without loops.
2. **Threads & shared memory** · [GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles) — Do the 14 puzzles through matmul, with every test passing.
3. **CUDA code-along** · [YouTube · freeCodeCamp · CUDA Programming Course (12 h)](https://github.com/Infatoshi/cuda-course) — Folders 01–05 plus the MNIST MLP in raw CUDA.
4. **Graded basics** · [LeetGPU](https://leetgpu.com/challenges) — Pass vector add, transpose, reduction, prefix sum and softmax, and profile each with ncu.
5. **Theory pass** · [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) — Read ch. 4–6 and 10–11 (memory, tiling, reduction, scan), then submit pmpp_v2 vectorsum/prefixsum on gpumode-reference-kernels.
6. **Optimise SGEMM** · [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM) — Kernels 1–6 from scratch. Plot GFLOPS per step against cuBLAS.
7. **Same ideas in Triton** · [Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) — Fused softmax and matmul tutorials, then Triton Puzzles through the flash-attention puzzle.
8. **FlashAttention by hand** · [flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal) — Rewrite the forward in CUDA, then in Triton following Umar Jamil's 'Flash Attention derived and coded from first principles with Triton' (https://www.youtube.com/watch?v=zy8ChVd_oTM).
9. **Graded capstone** · [Stanford CS336 Repos](https://github.com/stanford-cs336) — CS336 Assignment 2: Triton FlashAttention-2 forward plus backward, passing the unit tests.
10. **Open-ended optimisation** · [KernelBench](https://github.com/ScalingIntelligence/KernelBench) — Beat eager PyTorch on 10 Level-1 and 5 Level-2 problems, then post one kernel to Tensara or the GPU MODE leaderboard.

**Build your own inference engine** — Engineers who serve LLMs and want to understand vLLM/SGLang from the inside · 6–9 weeks @ 8–10h/wk

1. **KV cache by hand** · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) — Add a KV cache to a GPT (ch04/03_kv-cache bonus) and check the outputs are identical to the uncached version.
2. **Batching in notebooks** · [DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/) — Static batching to continuous batching, plus quantized and multi-LoRA serving.
3. **Make decode fast** · [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) — Static KV cache, torch.compile, int8 weight-only and speculative decoding, with a tokens/s table per step.
4. **Quantize weights** · [DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/) — Build the scale/zero-point quantizer and the int8 Linear replacer, then plug it into your gpt-fast clone.
5. **Paged KV + scheduler** · [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) — Re-implement block_manager.py and scheduler.py: block tables, free list, preemption, and prefix-hash reuse.
6. **Prefix cache & chunked prefill** · [Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang) — Add a radix-tree prefix cache and chunked prefill to your engine, and measure the prefix hit rate on a shared-system-prompt workload.
7. **Kernel for the hot path** · [LeetGPU](https://leetgpu.com/challenges) — Solve Medium #86 paged attention and Hard #141 flash-decoding attention, then swap your kernel into the engine.
8. **Explain the numbers** · [Scaling Book](https://jax-ml.github.io/scaling-book/) — Use the inference chapter to predict your engine's decode latency and KV memory from first principles, then compare with measurements.

**Build your own coding agent** — Engineers who use Claude Code/Codex daily and want to know what is inside the harness · 4–6 weeks @ 6–8h/wk

1. **300-line agent** · [Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent) — Type along: loop + read_file, list_files, edit_file in Go or port to Python.
2. **Six-tool agent** · [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) — Add bash and ripgrep code_search; make the agent fix a bug in its own repo.
3. **Bash-only agent** · [mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent) — Write the 56-line minimal-agent; compare tool-calling vs bash-block parsing on 5 tasks.
4. **Test-graded stages** · [CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview) — Pass the 6 base stages and the Skills extension in a second language.
5. **Harness mechanisms** · [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) — Add permissions, hooks, TodoWrite, subagents and compaction (s03–s08) to your own agent, not theirs.
6. **Sandbox + evals** · [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) — Move execution into Docker (lesson 3) and turn failing traces into a regression suite (lessons 7–8).
7. **Benchmark it** · [Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions) — Run your agent on 50 SWE-bench Verified tasks via the mini-swe-agent harness; read the K Prize write-up for a cheaper open-model approach.

**RAG from raw parts** — Engineers who have only used a vector DB or LangChain retriever and want to own retrieval quality · 5–7 weeks @ 6–8h/wk

1. **Inverted index** · [Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/) — Build the 150-line engine, then swap TF-IDF for BM25.
2. **Field search + vectors** · [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) — Multi-field boosting, then add dense vectors and RRF hybrid.
3. **ANN indexes** · [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) — Implement IVF, HNSW and IVF-PQ; plot recall@10 vs latency.
4. **RAG techniques** · [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) — Re-implement multi-query, RAG-Fusion and HyDE on your own index.
5. **Retrieval evals** · [Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/) — Generate 200 synthetic questions; report recall@k/MRR for BM25, dense and hybrid.
6. **Generation judge** · [AlignEval](https://eugeneyan.com/writing/aligneval/) — Label 100 answers for faithfulness; build a judge and reach κ≥0.6 on held-out data.
7. **Advanced stack** · [Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch) — Add re-ranking and query rewriting; keep only what moves your eval numbers.
8. **Capstone** · [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) — Ship the Zoomcamp capstone on a new corpus with UI, feedback and monitoring.

**From micrograd to your own coding agent (capstone across all 7 stages)** — Self-taught engineers who want one continuous from-scratch path through the whole Atlas spine · 9–12 months @ 8–10h/wk

1. **math · tensors in code** · [Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles) — Solve all 21 puzzles: linear algebra as broadcasting without loops.
2. **dl-gen · autograd** · [Zero to Hero](https://karpathy.ai/zero-to-hero.html) — Build micrograd and makemore parts 1–5; match PyTorch gradients to 1e-6.
3. **ml-rl · policy gradient** · [Spinning Up in Deep RL](https://spinningup.openai.com/) — Implement VPG from the Spinning Up derivation on CartPole; it is the ancestor of GRPO.
4. **llm-reason · tokenizer** · [minbpe (Repo)](https://github.com/karpathy/minbpe) — Write byte-level BPE with GPT-4 regex split; match tiktoken on 1k strings.
5. **llm-reason · GPT pretrain** · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) — Chapters 2–7: build, pretrain and instruction-tune a GPT; load GPT-2 weights to check.
6. **llm-reason · RLVR** · [GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero) — Re-implement GRPO on a countdown/arithmetic task; show reward rising.
7. **systems · kernels** · [Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles) — Solve the puzzles through fused softmax/flash-attention style tiles.
8. **systems · serving** · [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) — Read and re-implement the paged KV cache + continuous batching; serve your own model.
9. **aie-agents · retrieval** · [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) — Hand-built BM25 + dense + RRF search over your own docs.
10. **aie-agents · coding agent** · [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) — Build the s01–s08 harness and point it at your nano-vllm endpoint as the model.
11. **aie-agents · evals** · [Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/) — Error-analyse 100 traces; build a κ-validated judge and a regression suite.
12. **philosophy · interpret + reproduce** · [ARENA](https://github.com/callummcdougall/ARENA_3.0) — Run ARENA ch.1 interp tools on your own GPT; then write a one-claim reproduction in MLRC format.

### Projects

| Stage | Build | Level | Hours | Done when | Reference |
| --- | --- | --- | --- | --- | --- |
| Philosophy, Alignment & Science of the Field | **Reproduce grokking and reverse-engineer the modular-addition circuit** — Train a 1-layer transformer on (a+b) mod 113 with weight decay until it groks, then find the Fourier-feature algorithm and track progress measures through training. | advanced | 15–25 | Test accuracy jumps from <10% to >99% after train accuracy saturates, and keeping only the ≤6 key frequencies keeps test loss within 10% of the full model. | <https://arxiv.org/abs/2301.05217> · <https://learn.arena.education/chapter1_transformer_interp/32_grokking/> · [Neel Nanda's guides](https://www.neelnanda.io/mechanistic-interpretability/getting-started) |
| Philosophy, Alignment & Science of the Field | **Train a sparse autoencoder from scratch and interpret its features** — First a toy model of superposition, then an SAE (ReLU and TopK variants) on the residual stream of GPT-2 small or Pythia-70M, with dead-latent resampling and feature dashboards. | advanced | 15–30 | Your LM SAE reaches L0 ≤ 64 with ≥ 80% of cross-entropy loss recovered when spliced in, and ≥ 70% of 20 sampled latents get a coherent human label. | <https://learn.arena.education/chapter1_transformer_interp/34_superposition/> · <https://arxiv.org/abs/2209.10652> · <https://github.com/decoderesearch/SAELens> · [ARENA 3.0 (Tutorials)](https://www.arena.education/) |
| Philosophy, Alignment & Science of the Field | **Build an eval from scratch with honest error bars** — An Inspect task for a capability or propensity you define: a 200-item dataset, a model-graded or programmatic scorer, an agentic variant in a sandbox, and a statistics report. | intermediate | 10–20 | Scorer agrees with your hand grades on ≥ 90% of the 30 validation items, and the report gives 95% CIs computed as in 'Adding Error Bars to Evals'. | [Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html) · <https://learn.arena.education/chapter3_llm_evals/02_dataset_gen/> · <https://arxiv.org/abs/2411.00640> · <https://github.com/UKGovernmentBEIS/inspect_evals> |
| Philosophy, Alignment & Science of the Field | **Reproduce one claim from a recent paper (MLRC-style)** — Re-implement the core method of a 2025–26 paper, reproduce its headline number, and add one generalisation experiment (new dataset, model scale or seed sweep). | advanced | 40–80 | Report states reproduced vs reported numbers with ≥3 seeds and CIs, and clearly says whether the claim held; submitted to TMLR/MLRC or posted publicly. | [ML Reproducibility Challenge](https://reproml.org/) · [Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions) |
| Mathematical Foundations | **Build a mini numerical linear-algebra and autodiff toolkit** — NumPy-only routines for Householder QR, least squares, power iteration, SVD via eigen-decomposition, randomized SVD, plus a reverse-mode autodiff tape with gradient checking; use them for eigenfaces. | intermediate | 12–20 | ‖QᵀQ − I‖ < 1e-10, singular values match numpy.linalg.svd to 1e-8, and autodiff gradients match finite differences to 1e-6 relative error. | [fast.ai · Computational Linear Algebra for Coders](https://github.com/fastai/numerical-linear-algebra) · [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) · [Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact) · [Coursera · Imperial College London · Mathematics for Machine Learning](https://www.coursera.org/specializations/mathematics-machine-learning) |
| Mathematical Foundations | **Build Bayesian inference three ways: grid, Kalman, MCMC** — One problem (tracking a noisy 1-D object) solved by a grid posterior, a Kalman filter, and a Metropolis–Hastings sampler you write yourself. | intermediate | 10–16 | Posterior means from the three methods agree to within 2% on a linear-Gaussian case, and MH has R-hat < 1.01 over 4 chains. | [Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/) · [Kalman and Bayesian Filters in Python](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python) · <https://twiecki.io/blog/2015/11/10/mcmc-sampling/> |
| Classical ML & Reinforcement Learning | **Build scikit-learn-lite from scratch** — A NumPy package with fit/predict estimators: ridge & logistic regression (GD + Newton), CART tree, random forest, gradient boosting, k-means++, GMM-EM, PCA, and k-fold CV. | intermediate | 25–40 | On each dataset your test accuracy/R² is within 1 percentage point (0.01 R²) of the scikit-learn estimator with the same hyperparameters, and all unit tests pass. | [ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) · [Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch) · [Machine Learning Refined (2nd ed.)](https://mlrefined.com/) · <https://randomrealizations.com/posts/gradient-boosting-machine-from-scratch/> |
| Classical ML & Reinforcement Learning | **Reproduce Sutton & Barto's key figures from scratch** — Your own implementations of the 10-armed testbed (ε-greedy, UCB, gradient bandit), gridworld policy/value iteration, Monte Carlo blackjack, and SARSA vs Q-learning on cliff walking. | intermediate | 15–25 | Your bandit, gridworld, cliff-walking and n-step random-walk plots (chapters 2, 4, 6, 7) match the book qualitatively (same ordering of methods), and policy evaluation reproduces the Figure 4.1 gridworld values to 1e-4. | [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html) · [Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) · [YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL) |
| Classical ML & Reinforcement Learning | **Build PPO from a blank file and match CleanRL** — A single-file PyTorch PPO with vectorized envs, GAE, clipped surrogate and value loss, advantage normalization, learning-rate annealing and gradient clipping. | advanced | 15–30 | CartPole-v1 mean episodic return ≥ 475 within 500k steps across 3 seeds, and your learning curve stays within the min-max band of cleanrl ppo.py. | [The 37 Implementation Details of Proximal Policy Optimization](https://iclr-blog-track.github.io/2022/03/25/ppo-implementation-details/) · [CleanRL: single-file deep RL implementations](https://github.com/vwxyzjn/cleanrl) · [Spinning Up in Deep RL](https://spinningup.openai.com/) · <https://learn.arena.education/chapter2_rl/03_ppo/> |
| Deep Learning & Generative Models | **Build a scalar autograd engine and MLP from scratch** — A Value class with +, *, pow, tanh/relu, exp and a topological-sort backward, plus Neuron/Layer/MLP and an SGD loop. | intro | 4–8 | Grads on 100 random expressions match torch.autograd within 1e-6 and the MLP reaches 100% train accuracy on 100-point moons. | [micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd) · [Zero to Hero](https://karpathy.ai/zero-to-hero.html) · <https://www.deep-ml.com/problems/26> |
| Deep Learning & Generative Models | **Build a CNN in pure NumPy with im2col** — Modular layers (affine, ReLU, conv via im2col, max-pool, BatchNorm, dropout, softmax-CE) with forward/backward, an Adam solver and a training loop. | intermediate | 10–16 | Every layer passes a numeric gradient check (rel. error < 1e-7) and the convnet overfits 50 images to 100% and reaches ≥ 60% val accuracy on CIFAR-10. | [Stanford CS231n](https://cs231n.github.io/) · <https://cs231n.github.io/assignments2025/assignment2/> · [Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r) |
| Deep Learning & Generative Models | **Build your own mini-PyTorch (tensors, autodiff, conv)** — A tensor library with strides, broadcasting, reverse-mode autodiff, nn.Module, optimisers and conv2d, with a NumPy or Numba backend. | advanced | 30–50 | The minitorch (or needle) test suite passes and your CNN gets ≥ 98% on MNIST using only your library. | [Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/) · [CMU 10-714](https://dlsyscourse.org/) · [Autodiff Puzzles](https://github.com/srush/Autodiff-Puzzles) · [Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles) |
| Deep Learning & Generative Models | **Build DDPM and flow matching from scratch, toy to MNIST** — Noise schedule, q_sample, noise-prediction MLP/U-Net with time embedding, ancestral and DDIM samplers, then a rectified-flow/flow-matching variant with an Euler ODE sampler. | intermediate | 12–20 | A pretrained MNIST classifier labels ≥ 90% of your conditional samples as the requested digit, and flow matching matches DDPM quality with ≤ 50 sampling steps. | [tiny-diffusion: DDPM on 2D point clouds](https://github.com/tanelp/tiny-diffusion) · [The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion) · [Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching) · [MIT 6.S184](https://diffusion.csail.mit.edu/) · <https://github.com/cloneofsimo/minDiffusion> |
| Language Models, LLMs & Reasoning | **Build a character-level GPT from scratch** — Data loader, token+position embeddings, causal multi-head attention, MLP, pre-LN residual blocks, AdamW training and sampling. | intermediate | 8–12 | Validation loss < 1.5 on tinyshakespeare (character level) and samples look like plausible Shakespeare. | [YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ) · [build-nanogpt and nanoGPT: reproduce GPT-2 (124M)](https://github.com/karpathy/build-nanogpt) · [Transformers from scratch](https://peterbloem.nl/blog/transformers) · [microgpt: a GPT in 200 lines of pure Python](https://karpathy.github.io/2026/02/12/microgpt/) |
| Language Models, LLMs & Reasoning | **Build a byte-level BPE tokenizer that matches GPT-4's** — BPE training over UTF-8 bytes, regex pre-splitting, special tokens, encode/decode, and loading the cl100k merges. | intermediate | 6–10 | Your encoder gives token ids identical to tiktoken cl100k_base on 1 MB of mixed-language text, and decode(encode(x)) == x for every input. | [minbpe (Repo)](https://github.com/karpathy/minbpe) · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch02/05_bpe-from-scratch> · <https://www.deep-ml.com/problems/380> |
| Language Models, LLMs & Reasoning | **Load real GPT-2 weights into your own model and add a KV cache** — A GPT-2 module that loads the 124M checkpoint, then a KV-cached generate() with temperature, top-k and top-p sampling. | intermediate | 8–12 | Logits match HF GPT-2 within 1e-4, greedy output with and without the KV cache is token-identical, and cached decoding is ≥ 5× faster at 512 new tokens. | [GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/) · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04/03_kv-cache> · [ARENA 3.0 (Tutorials)](https://www.arena.education/) |
| Language Models, LLMs & Reasoning | **Build LoRA and DPO from scratch and post-train a small model** — A LoRA wrapper for nn.Linear, an SFT loop with loss masking, and a DPO loss with a frozen reference model on preference pairs. | advanced | 12–20 | Merged LoRA weights give the same logits as the unmerged model (1e-5), and after DPO the chosen-over-rejected reward margin is positive on ≥ 70% of held-out pairs. | [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch07/04_preference-tuning-with-dpo> · <https://github.com/rasbt/LLMs-from-scratch/blob/main/appendix-E/01_main-chapter-code/appendix-E.ipynb> · [MiniMind (Repo)](https://github.com/jingyaogong/minimind) |
| Language Models, LLMs & Reasoning | **Build GRPO from scratch and train a small reasoning model** — Rollout sampling of G answers per prompt, a rule-based verifier reward, group-normalised advantages, clipped policy-gradient loss with a KL term, on Countdown or GSM8K. | advanced | 15–25 | On 200 held-out Countdown (or GSM8K) problems, success rate at least doubles over the base model, and the reward curve rises steadily. | [nanoAhaMoment: single-file RL for LLMs](https://github.com/McGill-NLP/nano-aha-moment) · [GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero) · [Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch) · <https://github.com/open-thought/tiny-grpo> · [Stanford CS336 Repos](https://github.com/stanford-cs336) |
| Language Models, LLMs & Reasoning | **Build a mixture-of-experts GPT from scratch** — Replace the GPT feed-forward with N experts, a top-k router, auxiliary load-balancing loss, expert capacity and a shared expert. | advanced | 10–16 | At equal active parameters the MoE model reaches lower validation loss than the dense baseline, and no expert receives more than 2× its fair share of tokens. | [makeMoE: sparse mixture-of-experts LM from scratch](https://github.com/AviSoori1x/makeMoE) · <https://github.com/wolfecameron/nanoMoE> · [Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch) · [labml Annotated Papers](https://nn.labml.ai/) |
| Training & Inference Systems | **Build a CUDA SGEMM that reaches 80% of cuBLAS** — Write a sequence of FP32 matmul kernels (naive, coalesced, SMEM-tiled, 1D/2D register-blocked, vectorised) with a benchmark harness and a roofline plot. | intermediate | 15–25 | 4096×4096 SGEMM reaches ≥ 80% of cuBLAS GFLOPS on your GPU with max relative error < 1e-3. | [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM) · <https://github.com/siboehm/SGEMM_CUDA/tree/master/src/kernels> · [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) · [LeetGPU](https://leetgpu.com/challenges) |
| Training & Inference Systems | **Build FlashAttention-2 (forward + backward) in Triton** — A causal FlashAttention-2 Triton kernel with online softmax, logsumexp saving and a recomputation-based backward, wrapped in a torch.autograd.Function. | advanced | 20–30 | Forward and backward match torch.nn.functional.scaled_dot_product_attention within 1e-2 (bf16) for seq 128–8192, and peak memory grows linearly in sequence length. | [flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal) · [Stanford CS336 Repos](https://github.com/stanford-cs336) · <https://triton-lang.org/main/getting-started/tutorials/06-fused-attention.html> · <https://www.youtube.com/watch?v=zy8ChVd_oTM> |
| Training & Inference Systems | **Build a mini vLLM: paged KV cache + continuous batching** — An offline + HTTP inference engine for a small Llama/Qwen: block-based KV pool, per-sequence block tables, an iteration-level scheduler that mixes prefill and decode, preemption, and prefix-hash block reuse. | advanced | 25–40 | Greedy outputs are token-identical to HF transformers on 50 prompts, and throughput on 256 concurrent requests is ≥ 5× naive HF batching. | [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) · [Mini-SGLang: A Compact, Readable LLM Serving Engine](https://github.com/sgl-project/mini-sglang) · [DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/) · <https://arxiv.org/abs/2309.06180> · <https://huggingface.co/blog/continuous_batching> |
| Training & Inference Systems | **Build a fast decode loop: static KV cache, int8 weights, speculative decoding** — A gpt-fast-style generate(): pre-allocated KV cache, torch.compile'd decode step, int8 weight-only quantization, and draft-model speculative decoding with exact rejection sampling. | intermediate | 10–16 | Speculative decoding with temperature 0 produces token-identical output to the target model, and int8 decode is ≥ 1.5× faster than bf16 at batch 1. | [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) · <https://pytorch.org/blog/accelerating-generative-ai-2/> · [Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html) |
| Training & Inference Systems | **Build a weight quantizer: absmax → per-group int4 → GPTQ** — A quantization library: symmetric/asymmetric int8, per-channel and per-group int4 with bit packing, a QuantLinear module, and a minimal GPTQ (Hessian-based, column-wise error feedback). | intermediate | 8–14 | GPT-2 small W8 perplexity on WikiText-2 is within 1% of fp16, and your GPTQ W4g128 beats round-to-nearest W4g128 perplexity. | [DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/) · [Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html) · <https://github.com/IST-DASLab/gptq/blob/main/gptq.py> · [MIT 6.5940](https://hanlab.mit.edu/courses/2026-fall-65940) |
| Training & Inference Systems | **Build DP, ZeRO-1, TP and PP from torch.distributed primitives** — A small Llama trainer where you write DDP with gradient bucketing, ZeRO-1 optimizer-state sharding, Megatron-style column/row tensor parallel layers, and a 1F1B pipeline schedule, using only send/recv/all_reduce/all_gather/reduce_scatter. | advanced | 20–35 | Each parallel variant's loss curve over 200 steps matches the single-device run within 1e-3, and ZeRO-1 cuts optimizer memory per rank by ~1/N. | [Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial) · [LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles) · [Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) · <https://docs.pytorch.org/tutorials/intermediate/dist_tuto.html> · <https://arxiv.org/abs/1910.02054> |
| Training & Inference Systems | **Build a tiny tensor compiler: loop IR → schedule → generated kernel** — A miniature IR for elementwise + reduction + matmul loop nests with split/reorder/tile/fuse transformations and a code generator that emits Triton or C, plus a tiny grid-search autotuner. | advanced | 15–25 | Generated fused softmax and tiled matmul pass numerical tests vs NumPy, and the autotuned matmul is ≥ 3× faster than your unscheduled loop nest. | [MLC · Tianqi Chen · Machine Learning Compilation](https://mlc.ai/summer22/) · <https://github.com/mlc-ai/notebooks> · [CMU 10-714](https://dlsyscourse.org/) · <https://github.com/tinygrad/tinygrad> |
| AI Engineering, RAG & Agentic Systems | **Build a hybrid search engine from scratch (BM25 + dense + RRF)** — Inverted index with analysis pipeline, Okapi BM25 scorer, NumPy dense top-k over sentence embeddings, Reciprocal Rank Fusion, and an eval script with recall@k/MRR on synthetic queries. | intermediate | 8–14 | On ≥200 labelled queries, hybrid RRF beats both BM25 and dense alone on recall@10, and BM25 top-10 lists match rank_bm25 exactly on identical tokenisation. | [Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/) · [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) · <https://github.com/xhluca/bm25s> · <https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf> |
| AI Engineering, RAG & Agentic Systems | **Build a vector index from scratch: IVF, HNSW and PQ** — Flat exact search, k-means IVF with nprobe, HNSW (level sampling, greedy descent, ef-search, neighbour heuristic), product quantization with exact re-rank, plus a benchmark script. | advanced | 15–25 | HNSW reaches recall@10 ≥0.95 vs exact at ≥10× exact-search QPS on 1M vectors; IVF-PQ uses ≤10% of flat memory with recall@10 ≥0.9 after re-rank. | [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) · <https://arxiv.org/abs/1603.09320> · <https://www.pinecone.io/learn/series/faiss/hnsw/> · <https://www.pinecone.io/learn/series/faiss/product-quantization/> |
| AI Engineering, RAG & Agentic Systems | **Build a cited RAG system without a framework** — Recursive chunker, your hybrid search from the previous project, a prompt that forces bracketed chunk citations, citation verification, and a judge for faithfulness validated against your own labels. | intermediate | 12–20 | recall@5 ≥0.8 on 100+ synthetic questions; ≥95% of cited chunk ids exist and contain the quoted span; faithfulness judge κ ≥0.6 vs your labels on a held-out 30%. | [Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch) · [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) · [Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/) · [AlignEval](https://eugeneyan.com/writing/aligneval/) · [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) |
| AI Engineering, RAG & Agentic Systems | **Build a coding agent from scratch on a raw LLM API** — Tool-call loop over raw HTTP, read/list/edit(str_replace)/bash/search tools with JSON-schema validation, a Docker sandbox for bash, max-turn and cost guards, and a transcript logger. | intermediate | 10–16 | Given a toy repo with 5 seeded bugs and failing tests, the agent makes the full test suite pass on ≥4/5 runs with no human edits, and never executes outside the container. | [Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent) · [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) · [CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview) · [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) |
| AI Engineering, RAG & Agentic Systems | **Grow your agent into a Claude-Code-like harness** — On top of your coding agent: permission rules (allow/deny/ask), Pre/PostToolUse hooks, TodoWrite planning, subagents with isolated context, SKILL.md loading, and staged context compaction. | advanced | 20–30 | A scripted 150-turn multi-file refactor completes with context never exceeding the budget, a fact planted at turn 5 is still recalled at turn 150, and all permission tests (rm -rf denied, git push asks) pass. | [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) · [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) · [Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) · [Harness-engineering shelf](https://martinfowler.com/articles/harness-engineering.html) |
| AI Engineering, RAG & Agentic Systems | **Hand-write an MCP server and a tiny MCP agent** — A stdio JSON-RPC 2.0 MCP server without the SDK (initialize, tools/list, tools/call, one resource), then a tiny agent that spawns servers, merges their tools and runs the loop. | intermediate | 6–10 | MCP Inspector lists and successfully calls every tool on the hand-written server, and your agent completes a filesystem + custom-tool task in ≤10 turns. | [MCP build tutorials](https://modelcontextprotocol.io/docs/develop/build-server) · [Tiny Agents](https://huggingface.co/blog/tiny-agents) · [HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction) · <https://modelcontextprotocol.io/specification/2025-11-25> · <https://github.com/modelcontextprotocol/inspector> |
| AI Engineering, RAG & Agentic Systems | **Build an eval harness with a calibrated LLM judge and CI gate** — Trace logger, dataset of cases (from error analysis), runner with code assertions, a binary LLM judge calibrated on human labels (TPR/TNR, κ), and a CI job that fails on regression. | intermediate | 10–16 | Judge κ ≥0.6 and TPR, TNR ≥0.8 on held-out labels; CI fails on a deliberately regressed prompt and passes on the original. | [Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/) · [AlignEval](https://eugeneyan.com/writing/aligneval/) · [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) · [Eval CI & prompt versioning](https://www.promptfoo.dev/docs/integrations/ci-cd/) · [Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals) |
| AI Engineering, RAG & Agentic Systems | **Benchmark your coding agent on SWE-bench Verified** — Plug your agent (or the minimal-agent) into the SWE-bench docker harness, run a fixed 50-task subset, and compare against mini-swe-agent with the same model. | advanced | 8–15 | You report resolved-rate for both agents on the same 50 tasks/model with per-task logs, and your agent reaches ≥70% of the mini-swe-agent baseline. | [mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent) · <https://github.com/SWE-bench/SWE-bench> · <https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified> · [Kaggle · Competitions + winners' write-ups](https://www.kaggle.com/competitions) |
| AI Engineering, RAG & Agentic Systems | **Build a general agent that passes the HF Agents course GAIA final** — A tool-using agent (web search, file/audio/image readers, code exec) evaluated on the course's GAIA level-1 subset and submitted to the student leaderboard. | intermediate | 10–20 | Score ≥30% on the course GAIA subset (certificate threshold) with a public Space. | [HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction) · <https://huggingface.co/spaces/agents-course/Students_leaderboard> · [Tiny Agents](https://huggingface.co/blog/tiny-agents) |

### Exercises

| Stage | Build | Level | Minutes | Done when | Reference |
| --- | --- | --- | --- | --- | --- |
| Philosophy, Alignment & Science of the Field | **Implement a linear probe on residual-stream activations** — Cache activations at one layer, train a logistic-regression probe for a binary property, and sweep it across layers. | intermediate | 60–120 | Probe accuracy on a held-out split beats a shuffled-label control by ≥ 20 points at the best layer. | <https://learn.arena.education/chapter1_transformer_interp/11_probing/> · [ARENA 3.0 (Tutorials)](https://www.arena.education/) |
| Philosophy, Alignment & Science of the Field | **Reproduce toy superposition and fit a tiny SAE** — Train the ReLU(WᵀWx+b) toy model at several sparsity levels, then fit an L1 sparse autoencoder to its hidden layer. | intermediate | 60–120 | At high sparsity, 5 features are packed into 2 dims (pentagon), and the SAE recovers each true feature with cosine ≥ 0.9. | <https://learn.arena.education/chapter1_transformer_interp/34_superposition/> · <https://arxiv.org/abs/2209.10652> |
| Philosophy, Alignment & Science of the Field | **Write activation patching from hooks** — Patch clean activations into a corrupted run head by head on the IOI task and plot the logit-difference recovery. | advanced | 90–150 | Your patching heatmap identifies the same name-mover heads (9.6, 9.9, 10.0) as the IOI paper. | <https://learn.arena.education/chapter1_transformer_interp/21_ioi/> · [ARENA 3.0 (Tutorials)](https://www.arena.education/) |
| Philosophy, Alignment & Science of the Field | **Write an eval task with a custom scorer** — An Inspect @task with a dataset, a prompt template and a scorer that checks math-answer equivalence. | intro | 45–90 | Scorer marks '2x+3' and '3+2x' as equal and '2x+4' as wrong; inspect eval runs end to end and the log opens in inspect view. | [Inspect tutorial](https://inspect.aisi.org.uk/tutorial.html) · <https://inspect.aisi.org.uk/scorers.html> |
| Philosophy, Alignment & Science of the Field | **Add clustered error bars to an eval result** — Compute the CLT standard error, clustered SE for grouped questions, and a paired-difference CI between two models. | intermediate | 30–60 | On synthetic clustered data your clustered SE matches a 10k-resample cluster bootstrap within 5%. | <https://arxiv.org/abs/2411.00640> · <https://www.tensortonic.com/problems/bootstrap-mean> |
| Mathematical Foundations | **Implement SVD via power iteration and deflation** — Power iteration on AᵀA to get top singular vectors, deflate, repeat for k components. | intermediate | 45–90 | Top-5 singular values match numpy.linalg.svd to 1e-6 on a random 200×50 matrix. | <https://www.deep-ml.com/problems/12> · <https://www.deep-ml.com/problems/6> · [fast.ai · Computational Linear Algebra for Coders](https://github.com/fastai/numerical-linear-algebra) |
| Mathematical Foundations | **Implement QR factorization and solve least squares with it** — Classical and modified Gram–Schmidt (then Householder) QR, then solve min‖Ax−b‖ by back-substitution. | intermediate | 45–90 | Solution matches numpy.linalg.lstsq to 1e-8, and Householder keeps ‖QᵀQ−I‖ < 1e-12 on a Hilbert-like ill-conditioned matrix where classical G–S fails. | <https://github.com/fastai/numerical-linear-algebra/blob/master/nbs/8.%20Implementing%20QR%20Factorization.ipynb> · <https://www.deep-ml.com/problems/14> · [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) |
| Mathematical Foundations | **Build a reverse-mode autodiff tape** — Trace a NumPy function into a graph of primitives with VJPs, then backpropagate; support grad of grad. | intermediate | 60–120 | grad(tanh)(1.0) = 0.419974… and grad(grad(tanh)) matches finite differences to 1e-6. | [Autodidact: a pedagogical implementation of Autograd](https://github.com/mattjj/autodidact) · <https://www.deep-ml.com/problems/26> |
| Mathematical Foundations | **Implement KL divergence between Gaussians, closed form and Monte Carlo** — Closed-form KL for univariate and multivariate Gaussians, plus a Monte Carlo estimator. | intro | 30–45 | Closed form matches the 1e6-sample Monte Carlo estimate within 1%, and KL(p‖p)=0 to 1e-12. | <https://www.deep-ml.com/problems/56> · <https://www.deep-ml.com/problems/136> |
| Classical ML & Reinforcement Learning | **Train logistic regression with gradient descent** — Sigmoid, stable binary cross-entropy, batch gradient descent with L2. | intro | 30–60 | Weights match sklearn LogisticRegression(C=1/λ) to 1e-3 on a standardized toy dataset; passes Deep-ML tests. | <https://www.deep-ml.com/problems/106> · <https://www.deep-ml.com/problems/104> · [Data Science from Scratch (2nd ed.)](https://github.com/joelgrus/data-science-from-scratch) |
| Classical ML & Reinforcement Learning | **Implement a CART decision tree** — Best Gini split search over features and thresholds, recursive growth with max_depth and min_samples. | intermediate | 60–120 | Same test accuracy as sklearn DecisionTreeClassifier(max_depth=5) on Iris/breast-cancer within 1 point. | <https://www.deep-ml.com/problems/138> · <https://www.deep-ml.com/problems/20> · [ML-From-Scratch](https://github.com/eriklindernoren/ML-From-Scratch) |
| Classical ML & Reinforcement Learning | **Implement gradient boosting for regression** — Fit shallow trees to residuals (negative gradients of squared loss) with shrinkage. | intermediate | 60–90 | Test MSE within 5% of sklearn GradientBoostingRegressor with matching n_estimators, learning_rate and max_depth. | <https://randomrealizations.com/posts/gradient-boosting-machine-from-scratch/> · <https://github.com/eriklindernoren/ML-From-Scratch> |
| Classical ML & Reinforcement Learning | **Implement k-means++ and a Gaussian mixture with EM** — k-means++ initialization and Lloyd's algorithm; then EM with full covariances and log-likelihood tracking. | intermediate | 60–120 | EM log-likelihood never decreases between iterations, and adjusted Rand index ≥ 0.9 on well-separated synthetic blobs. | <https://www.deep-ml.com/problems/17> · <https://github.com/eriklindernoren/ML-From-Scratch/blob/master/mlfromscratch/unsupervised_learning/gaussian_mixture_model.py> · [Introduction to Applied Linear Algebra: Vectors, Matrices, and Least Squares](https://vmls-book.stanford.edu/) |
| Classical ML & Reinforcement Learning | **Implement PCA from the covariance matrix** — Standardize, form the covariance matrix, eigendecompose, and project onto the top k components. | intro | 30–45 | Explained-variance ratios match sklearn PCA to 1e-6 and components match up to sign. | <https://www.deep-ml.com/problems/19> · <https://www.deep-ml.com/problems/10> · [Coursera · Imperial College London · Mathematics for Machine Learning](https://www.coursera.org/specializations/mathematics-machine-learning) |
| Classical ML & Reinforcement Learning | **Implement a Metropolis–Hastings sampler** — Random-walk MH for the posterior mean of a normal model, with acceptance-rate tuning. | intermediate | 45–90 | Sample mean is within 2 posterior SDs of the analytic conjugate posterior mean, and acceptance rate is in 0.2–0.5. | <https://twiecki.io/blog/2015/11/10/mcmc-sampling/> · [Think Bayes (2nd ed.)](https://allendowney.github.io/ThinkBayes2/) |
| Classical ML & Reinforcement Learning | **Implement Gaussian-process regression** — RBF kernel, Cholesky-based posterior mean and variance, and the log marginal likelihood. | intermediate | 45–90 | Posterior mean and std match sklearn GaussianProcessRegressor (fixed kernel, optimizer=None) to 1e-6. | <https://peterroelants.github.io/posts/gaussian-process-tutorial/> · <https://www.deep-ml.com/problems/21> |
| Classical ML & Reinforcement Learning | **Implement policy evaluation and value iteration on a gridworld** — Synchronous Bellman expectation and optimality backups with a convergence threshold. | intro | 30–60 | On the 4×4 gridworld your values match Sutton & Barto Figure 4.1 to 1e-3; passes Deep-ML 142/157 tests. | <https://www.deep-ml.com/problems/142> · <https://www.deep-ml.com/problems/157> · <https://github.com/ShangtongZhang/reinforcement-learning-an-introduction> |
| Classical ML & Reinforcement Learning | **Implement SARSA and Q-learning on cliff walking** — ε-greedy tabular agents with TD updates; compare online returns. | intro | 45–60 | SARSA learns the safe path, Q-learning the cliff-edge path, and your reward-per-episode plot matches Example 6.6. | <https://www.deep-ml.com/problems/133> · [Python implementation of Reinforcement Learning: An Introduction](https://github.com/ShangtongZhang/reinforcement-learning-an-introduction) · [YSDA · Practical_RL · Practical Reinforcement Learning](https://github.com/yandexdataschool/Practical_RL) |
| Classical ML & Reinforcement Learning | **Implement ε-greedy, UCB1 and Thompson sampling on a k-armed bandit** — Incremental action-value estimates and three exploration rules on the 10-armed testbed. | intro | 30–60 | Over 2000 runs, UCB and Thompson sampling beat ε=0.1 greedy in average reward after 1000 steps. | <https://www.deep-ml.com/problems/158> · <https://github.com/ShangtongZhang/reinforcement-learning-an-introduction/blob/master/chapter02/ten_armed_testbed.py> |
| Classical ML & Reinforcement Learning | **Implement REINFORCE with a baseline** — Monte Carlo returns, log-prob policy gradient and a learned value baseline on CartPole. | intermediate | 60–90 | Reaches average return ≥ 450 on CartPole-v1 within 1000 episodes for 2 of 3 seeds. | <https://www.deep-ml.com/problems/122> · <https://karpathy.github.io/2016/05/31/rl/> · [Hugging Face Learn · Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/) |
| Deep Learning & Generative Models | **Implement scalar reverse-mode autodiff** — A Value node with +, *, tanh and a backward() that topologically sorts the graph. | intro | 45–90 | Gradients of 20 random expressions match torch.autograd within 1e-6. | [micrograd: a tiny scalar autograd engine](https://github.com/karpathy/micrograd) · <https://www.deep-ml.com/problems/26> · <https://www.deep-ml.com/problems/25> |
| Deep Learning & Generative Models | **Implement backprop for a 2-layer MLP by hand** — Forward and manual backward for affine–ReLU–affine–softmax in NumPy, no autograd. | intro | 60–90 | Relative error vs numeric gradient < 1e-7 for every parameter. | [Stanford CS231n](https://cs231n.github.io/) · <https://cs231n.github.io/assignments2025/assignment1/> · [Nielsen · NN & DL](http://neuralnetworksanddeeplearning.com/) |
| Deep Learning & Generative Models | **Implement stable softmax, log-softmax and cross-entropy with gradient** — Max-subtracted softmax/log-softmax, mean CE loss, and the closed-form gradient softmax − one_hot. | intro | 30–45 | No NaN/inf for logits up to 1e4, and loss and grad match F.cross_entropy within 1e-6. | <https://www.deep-ml.com/problems/23> · <https://www.deep-ml.com/problems/134> · <https://www.deep-ml.com/problems/220> |
| Deep Learning & Generative Models | **Implement conv2d forward and backward via im2col** — im2col/col2im with stride and padding, conv as one matmul, and its backward. | intermediate | 90–150 | Output and all grads match torch.nn.functional.conv2d within 1e-5 on random shapes. | <https://www.deep-ml.com/problems/41> · <https://cs231n.github.io/assignments2025/assignment2/> · [Cornell Tech · MiniTorch · Build your own mini-PyTorch](https://minitorch.github.io/) |
| Deep Learning & Generative Models | **Implement BatchNorm and LayerNorm forward and backward** — Train/eval BatchNorm with running stats and LayerNorm, each with an analytic backward. | intermediate | 60–90 | Grads match torch.autograd within 1e-6 and eval-mode BatchNorm uses running statistics. | <https://www.deep-ml.com/problems/109> · <https://www.deep-ml.com/problems/115> · [Zero to Hero](https://karpathy.ai/zero-to-hero.html) |
| Deep Learning & Generative Models | **Implement AdamW with warmup and cosine decay** — AdamW step with bias correction and decoupled weight decay, plus a warmup–cosine LR schedule. | intro | 30–45 | Parameter updates over 100 steps match torch.optim.AdamW within 1e-7. | <https://www.deep-ml.com/problems/169> · <https://www.deep-ml.com/problems/196> |
| Deep Learning & Generative Models | **Implement a vanilla RNN with backprop through time** — Tanh RNN forward over a sequence and BPTT with gradient clipping. | intermediate | 60–90 | Numeric gradient check passes and a char-RNN's loss drops on a small text. | <https://www.deep-ml.com/problems/62> · <https://gist.github.com/karpathy/d4dee566867f8291f086> |
| Deep Learning & Generative Models | **Implement the VAE reparameterisation trick and ELBO** — Encoder outputs μ, log σ²; sample z = μ + σ·ε; closed-form Gaussian KL plus reconstruction loss. | intermediate | 45–75 | Closed-form KL matches a Monte Carlo estimate within 1% and an MNIST VAE reaches −ELBO < 110 nats. | <https://www.deep-ml.com/problems/393> · [UvA DL1/DL2](https://uvadlc-notebooks.readthedocs.io/) · [Michigan EECS 498-007](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r) |
| Deep Learning & Generative Models | **Train a GAN on 1D Gaussian data** — Generator and discriminator MLPs with the non-saturating loss and alternating updates. | intermediate | 45–75 | Generated sample mean and std are within 0.1 of the target Gaussian. | <https://www.deep-ml.com/problems/174> · <https://docs.pytorch.org/tutorials/beginner/dcgan_faces_tutorial.html> |
| Deep Learning & Generative Models | **Implement the DDPM forward process and noise-prediction loss** — Linear β schedule, ᾱ_t, closed-form q(x_t\|x_0) sampling and the ε-MSE training loss. | intermediate | 45–60 | Empirical mean and variance of x_t over 10k samples match √ᾱ_t·x_0 and 1−ᾱ_t within 2%. | <https://www.deep-ml.com/problems/303> · <https://www.deep-ml.com/problems/395> · <https://www.deep-ml.com/problems/400> · [tiny-diffusion: DDPM on 2D point clouds](https://github.com/tanelp/tiny-diffusion) |
| Deep Learning & Generative Models | **Implement the DDPM reverse step and DDIM sampler** — Ancestral DDPM update from ε-prediction, then the deterministic DDIM update with fewer steps. | intermediate | 45–75 | With an oracle ε for a Gaussian dataset, samples recover the data mean and variance within 5%. | <https://www.deep-ml.com/problems/396> · <https://www.deep-ml.com/problems/398> · [The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion) |
| Deep Learning & Generative Models | **Implement the flow-matching loss and an Euler sampler** — Linear path x_t = (1−t)x_0 + t·x_1, velocity-regression loss, and Euler ODE integration. | intermediate | 45–75 | A 2D two-moons model trained with your loss produces samples whose MMD to the data beats a DDPM at equal steps. | [Flow Matching Guide and Code](https://github.com/facebookresearch/flow_matching) · [MIT 6.S184](https://diffusion.csail.mit.edu/) |
| Deep Learning & Generative Models | **Implement the CLIP/InfoNCE contrastive loss** — L2-normalised embeddings, temperature-scaled similarity matrix, symmetric cross-entropy. | intro | 30–45 | Matches a reference implementation within 1e-6 and loss → 0 when paired embeddings are identical. | <https://www.deep-ml.com/problems/384> · [Simple implementation of OpenAI CLIP](https://github.com/moein-shariatnia/OpenAI-CLIP) |
| Language Models, LLMs & Reasoning | **Implement BPE training and encoding** — Count byte-pair stats, merge the top pair repeatedly, then encode new text by applying merges in rank order. | intermediate | 60–90 | decode(encode(x)) == x on any UTF-8 string, and a toy merge table matches minbpe's BasicTokenizer. | [minbpe (Repo)](https://github.com/karpathy/minbpe) · <https://www.deep-ml.com/problems/380> |
| Language Models, LLMs & Reasoning | **Write multi-head attention with a causal mask** — Q/K/V projections, head split, scaled dot-product with −inf upper-triangular mask, softmax and output projection. | intro | 45–60 | Output matches torch scaled_dot_product_attention(is_causal=True) within 1e-5 and changing a future token leaves earlier outputs unchanged. | <https://www.deep-ml.com/problems/107> · <https://www.deep-ml.com/problems/94> · [Transformers from scratch](https://peterbloem.nl/blog/transformers) |
| Language Models, LLMs & Reasoning | **Implement rotary positional embeddings (RoPE)** — Precompute cos/sin tables and rotate query/key pairs per position. | intermediate | 45–60 | q·k after RoPE depends only on the relative offset (checked numerically) and matches the HF Llama implementation within 1e-5. | <https://www.deep-ml.com/problems/381> · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch05/07_gpt_to_llama> · [llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch) |
| Language Models, LLMs & Reasoning | **Build a modern block: RMSNorm, SwiGLU and grouped-query attention** — RMSNorm, a SwiGLU MLP, and GQA with K/V heads repeated across query groups. | intermediate | 60–90 | Each piece matches the HF Llama module within 1e-5 with the same weights. | <https://www.deep-ml.com/problems/372> · <https://www.deep-ml.com/problems/156> · <https://www.deep-ml.com/problems/391> |
| Language Models, LLMs & Reasoning | **Implement KV-cache decoding** — Prefill once, then append each new token's K/V to a cache and attend from one query. | intermediate | 45–75 | Greedy outputs with and without the cache are token-identical and per-token latency stays flat as length grows. | <https://www.deep-ml.com/problems/376> · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04/03_kv-cache> · [GPT in 60 Lines of NumPy (picoGPT)](https://jaykmody.com/blog/gpt-from-scratch/) |
| Language Models, LLMs & Reasoning | **Implement temperature, top-k and top-p sampling** — Logit scaling, top-k masking, nucleus cut-off over the sorted cumulative distribution, then multinomial sampling. | intro | 30–45 | Empirical token frequencies over 100k draws match the renormalised truncated distribution within 1%. | <https://www.deep-ml.com/problems/419> · <https://www.deep-ml.com/problems/383> |
| Language Models, LLMs & Reasoning | **Implement a top-k MoE router with load-balancing loss** — Softmax router, top-k selection, weighted combine of expert outputs, and the Switch-style auxiliary loss. | intermediate | 60–90 | Output equals a dense loop over chosen experts within 1e-6 and the aux loss is minimised (=1·coef) for uniform routing. | <https://www.deep-ml.com/problems/229> · <https://www.deep-ml.com/problems/389> · [makeMoE: sparse mixture-of-experts LM from scratch](https://github.com/AviSoori1x/makeMoE) |
| Language Models, LLMs & Reasoning | **Implement Mamba's selective scan** — Discretise (Δ, A, B) and run the input-dependent recurrent scan sequentially. | advanced | 90–120 | Matches mamba-minimal's selective_scan within 1e-5 on random inputs. | [mamba-minimal: Mamba in one PyTorch file](https://github.com/johnma2006/mamba-minimal) · <https://srush.github.io/annotated-mamba/hard.html> |
| Language Models, LLMs & Reasoning | **Implement a LoRA wrapper for nn.Linear** — Frozen W plus trainable B·A scaled by α/r, B zero-initialised, with merge(). | intro | 30–45 | At init outputs equal the base layer exactly, only A and B get grads, and merged weights reproduce outputs within 1e-5. | <https://www.deep-ml.com/problems/222> · <https://github.com/rasbt/LLMs-from-scratch/blob/main/appendix-E/01_main-chapter-code/appendix-E.ipynb> |
| Language Models, LLMs & Reasoning | **Implement the DPO loss** — Sum response log-probs under policy and reference, then −log σ(β·[(π_c−ref_c)−(π_r−ref_r)]) with prompt tokens masked. | intermediate | 45–60 | Loss = log 2 when policy equals reference, and it matches TRL's DPO loss within 1e-6 on a fixed batch. | <https://www.deep-ml.com/problems/382> · <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch07/04_preference-tuning-with-dpo> |
| Language Models, LLMs & Reasoning | **Implement GRPO group advantages, KL estimator and clipped loss** — Per-group reward normalisation, k3 KL estimator, and the token-level clipped surrogate objective. | intermediate | 45–75 | Advantages have zero mean per group, KL estimate is 0 when policy equals reference, and the loss matches Deep-ML's reference tests. | <https://www.deep-ml.com/problems/224> · <https://www.deep-ml.com/problems/225> · <https://www.deep-ml.com/problems/101> · [GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero) |
| Language Models, LLMs & Reasoning | **Implement SFT loss masking with a chat template** — Tokenise prompt and response with a chat template and set labels to −100 on prompt and padding tokens. | intro | 30–45 | Loss is computed only on response tokens (checked by perturbing prompt-token logits) and matches a manual sum. | [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · [Stanford CS336 Repos](https://github.com/stanford-cs336) |
| Training & Inference Systems | **Implement vector add in CUDA with a grid-stride loop** — A 1D kernel with bounds guard and grid-stride loop, launched with a block/grid size you justify. | intro | 20–40 | Passes LeetGPU #1 and reaches ≥ 70% of peak DRAM bandwidth for N = 2^26. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/easy/1_vector_add> · [LeetGPU](https://leetgpu.com/challenges) · [GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles) |
| Training & Inference Systems | **Implement a coalesced matrix transpose with shared-memory tiles** — Naive transpose, then a 32×33 padded SMEM-tiled transpose that avoids bank conflicts. | intro | 45–90 | Passes LeetGPU easy #3, and the tiled version is ≥ 3× the naive one on 8192×8192. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/easy/3_matrix_transpose> · [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) |
| Training & Inference Systems | **Implement a parallel sum reduction (tree → warp shuffle)** — A block-level tree reduction in shared memory, then a warp-shuffle (__shfl_down_sync) version with one atomicAdd per block. | intro | 60–120 | Matches torch.sum within 1e-3 relative on 2^24 floats and passes LeetGPU #4 and GPU MODE pmpp_v2 vectorsum. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/4_reduction> · <https://github.com/gpu-mode/reference-kernels/tree/main/problems/pmpp_v2> · [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) |
| Training & Inference Systems | **Implement an inclusive prefix scan (Kogge-Stone / Blelloch)** — Block-local scan plus a second pass that adds block offsets for arbitrary N. | intermediate | 60–120 | Matches torch.cumsum exactly on int32 for N up to 2^24 and passes LeetGPU #16. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/16_prefix_sum> · [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) · [GPU Puzzles (Repo)](https://github.com/srush/GPU-Puzzles) |
| Training & Inference Systems | **Implement a shared-memory tiled matmul in CUDA** — A TILE×TILE shared-memory blocked SGEMM with __syncthreads, plus its arithmetic intensity computed by hand. | intermediate | 60–120 | Matches torch.matmul within 1e-3 relative and is ≥ 5× faster than the naive kernel at 2048². | [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM) · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/easy/2_matrix_multiplication> · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/22_gemm> |
| Training & Inference Systems | **Implement online (single-pass) softmax** — A NumPy then CUDA/Triton softmax that keeps a running max m and a rescaled running sum d in one pass (Milakov & Gimelshein). | intro | 30–60 | Matches torch.softmax within 1e-6 (fp32) on rows with values up to ±1e4 with no overflow, and passes LeetGPU #5. | <https://arxiv.org/abs/1805.02867> · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/5_softmax> · <https://github.com/tensara/problems/tree/main/problems/softmax> |
| Training & Inference Systems | **Implement a fused row-wise softmax in Triton** — One Triton program per row: load, subtract max, exp, sum, divide and store, with BLOCK_SIZE = next_power_of_2(n_cols) and masking. | intro | 30–60 | Matches torch.softmax within 1e-6, and the benchmark shows ≥ 1.5× eager PyTorch at 4096 columns. | <https://triton-lang.org/main/getting-started/tutorials/02-fused-softmax.html> · [Triton Tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html) · [Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles) |
| Training & Inference Systems | **Implement a fused RMSNorm forward in Triton** — A row-wise kernel computing x·rsqrt(mean(x²)+eps)·w in one read of x. | intermediate | 45–90 | Matches a PyTorch RMSNorm within 1e-5 (fp32) and passes Tensara rms-norm. | <https://github.com/tensara/problems/tree/main/problems/rms-norm> · <https://github.com/tensara/problems/tree/main/problems/layer-norm> · [Tensara](https://tensara.org/problems) |
| Training & Inference Systems | **Implement tiled FlashAttention forward (NumPy first, then CUDA)** — Loop over K/V tiles with an online-softmax accumulator (m, l, O) so no N×N matrix is ever materialised. | intermediate | 90–180 | Output matches softmax(QKᵀ/√d)V within 1e-5 (fp32) for N = 1024, d = 64, and peak extra memory is O(N·d). | [flash-attention-minimal: FlashAttention in ~100 Lines of CUDA](https://github.com/tspeterkim/flash-attention-minimal) · <https://github.com/tspeterkim/flash-attention-minimal/blob/main/flash.cu> · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/6_softmax_attention> |
| Training & Inference Systems | **Compute the roofline for matmul, softmax and decode attention** — A small script that takes GPU peak FLOP/s and HBM bandwidth, computes the arithmetic intensity of each op, and labels it compute- or memory-bound. | intro | 30–60 | Predicts the ridge point within 5% of the spec-sheet ratio, and correctly classifies batch-1 decode GEMV as memory-bound and 4096² GEMM as compute-bound against measured ncu throughput. | [Scaling Book](https://jax-ml.github.io/scaling-book/) · [Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary) · [Brrrr · Kipply · EleutherAI](https://horace.io/brrr_intro.html) |
| Training & Inference Systems | **Implement int8 absmax and zero-point quantization** — quantize/dequantize functions for symmetric absmax and asymmetric zero-point int8, per-tensor and per-channel. | intro | 30–60 | Round-trip max abs error ≤ scale/2 on random weights, and GPT-2 perplexity rises by < 1% with per-channel int8. | [Introduction to Weight Quantization (+ 4-bit GPTQ)](https://mlabonne.github.io/blog/posts/Introduction_to_Weight_Quantization.html) · [DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/) · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/64_weight_dequantization> |
| Training & Inference Systems | **Implement int4 weight packing and a dequant-GEMV** — Pack two signed int4 values per uint8 with per-group (g = 128) scales, and write a Triton/CUDA GEMV that unpacks on the fly. | intermediate | 60–120 | Unpack(pack(w)) == w exactly; the GEMV matches dequantized-fp16 matmul within 1e-2 and passes LeetGPU #81 int4 matmul. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/81_int4_matmul> · [DeepLearning.AI × Hugging Face · Quantization in Depth](https://www.deeplearning.ai/short-courses/quantization-in-depth/) · [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) |
| Training & Inference Systems | **Add a KV cache to a toy GPT decoder** — A cache of past K/V per layer so each decode step runs attention for one new query against cached keys. | intro | 45–90 | Greedy tokens are identical with and without the cache for 200 steps, and per-token latency stays roughly flat instead of growing with length. | <https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04/03_kv-cache> · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · [DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/) |
| Training & Inference Systems | **Compute KV-cache memory and max batch for a real model** — A function bytes = 2·layers·kv_heads·head_dim·seq·batch·dtype_bytes, used to find max concurrent sequences on a given GPU after the weights are loaded. | intro | 20–40 | Your number for Llama-3-8B (GQA, bf16, 8k context) on an 80 GB GPU is within 5% of vLLM's reported KV-cache block capacity. | [Scaling Book](https://jax-ml.github.io/scaling-book/) · <https://huggingface.co/blog/continuous_batching> · [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) |
| Training & Inference Systems | **Implement a paged KV block manager with block tables** — A fixed-size block pool with a free list, per-sequence block tables, append-slot and free, plus a gather that rebuilds contiguous K/V from blocks. | intermediate | 60–120 | Attention through block tables matches contiguous-cache attention within 1e-6, and fragmentation is < 1 block per sequence. | <https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/block_manager.py> · <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/86_paged_attention> · <https://arxiv.org/abs/2309.06180> |
| Training & Inference Systems | **Implement an iteration-level continuous batching scheduler** — waiting/running queues, where each step admits new prefills while blocks remain, runs one decode for every running sequence, retires finished ones, and preempts (recomputes) when out of blocks. | intermediate | 60–120 | In a simulator with Poisson arrivals and random output lengths, throughput is ≥ 3× static batching at equal memory and no request starves. | <https://github.com/GeeeekExplorer/nano-vllm/blob/main/nanovllm/engine/scheduler.py> · <https://huggingface.co/blog/continuous_batching> · [DeepLearning.AI × Predibase · Efficiently Serving LLMs](https://www.deeplearning.ai/short-courses/efficiently-serving-llms/) |
| Training & Inference Systems | **Implement speculative-decoding verification (rejection sampling)** — Given draft tokens with draft probs q and target probs p, accept with prob min(1, p/q), otherwise resample from norm(max(0, p−q)), plus one bonus token. | intermediate | 45–90 | Over 100k samples the output token distribution matches the target distribution (χ² test p > 0.05), and greedy mode is token-identical to the target. | <https://github.com/AlphaGPU/leetgpu-challenges/tree/main/challenges/medium/87_speculative_decoding_verification> · [gpt-fast: Fast Transformer Inference in <1000 Lines of PyTorch](https://github.com/meta-pytorch/gpt-fast) |
| Training & Inference Systems | **Implement ring all-reduce from send/recv** — A reduce-scatter phase then an all-gather phase over N ranks using only point-to-point isend/irecv (gloo backend on CPU is fine). | intermediate | 45–90 | Matches dist.all_reduce exactly for 2–8 ranks, and each rank sends 2·(N−1)/N of the buffer. | <https://docs.pytorch.org/tutorials/intermediate/dist_tuto.html> · [LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles) |
| Training & Inference Systems | **Implement ZeRO-1 optimizer-state sharding** — Each rank owns 1/N of the Adam states: reduce-scatter grads, step your shard, then all-gather the updated params. | advanced | 90–180 | Parameters after 50 steps match single-process Adam within 1e-6, and optimizer-state memory per rank is about 1/N of the baseline. | <https://arxiv.org/abs/1910.02054> · [LLM Training Puzzles](https://github.com/srush/LLM-Training-Puzzles) · [Stanford CS336 Repos](https://github.com/stanford-cs336) · [Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) |
| Training & Inference Systems | **Implement a column→row tensor-parallel MLP** — Split W1 by columns and W2 by rows across ranks so the MLP needs one all-reduce in forward (and one in backward). | intermediate | 60–120 | Forward output and grads match the unsharded MLP within 1e-5 on 2 and 4 ranks. | <https://github.com/huggingface/picotron_tutorial/tree/master/step4_tensor_parallel> · <https://github.com/meta-pytorch/gpt-fast/blob/main/tp.py> · [Picotron Tutorial: Build 4D-Parallel Training Step by Step](https://github.com/huggingface/picotron_tutorial) |
| AI Engineering, RAG & Agentic Systems | **Implement Okapi BM25** — BM25 with k1=1.5, b=0.75 over an inverted index (IDF with +0.5 smoothing, doc-length normalisation). | intro | 45–90 | Top-10 rankings equal rank_bm25.BM25Okapi on the same tokenised 1k-doc corpus for 50 queries. | <https://en.wikipedia.org/wiki/Okapi_BM25> · <https://github.com/dorianbrown/rank_bm25> · [Building a full-text search engine in 150 lines of Python](https://bart.degoe.de/building-a-full-text-search-engine-150-lines-of-code/) |
| AI Engineering, RAG & Agentic Systems | **Implement cosine top-k vector search in NumPy** — L2-normalise embeddings, matmul query batch, argpartition top-k then sort. | intro | 30–45 | Results equal a full sort for 100 random queries; 100k×384 corpus answers a query in <50 ms on CPU. | [Build Your Own Search Engine (workshop) + minsearch](https://github.com/alexeygrigorev/build-your-own-search-engine) · <https://github.com/alexeygrigorev/minsearch> |
| AI Engineering, RAG & Agentic Systems | **Implement Reciprocal Rank Fusion** — score(d)=Σ 1/(k+rank_i(d)) over BM25 and dense lists, k=60, with ties broken deterministically. | intro | 20–40 | Unit test reproduces hand-computed fused order on a 3-list toy example; on a labelled set, fused recall@10 ≥ max(BM25, dense). | <https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf> · [RAG From Scratch](https://github.com/langchain-ai/rag-from-scratch) |
| AI Engineering, RAG & Agentic Systems | **Implement a recursive text chunker with overlap** — Split on ["\n\n","\n",". "," "] recursively until chunks ≤ max_tokens; add token overlap. | intro | 45–90 | Property tests: every chunk ≤ max_tokens, and de-overlapped concatenation reproduces the source exactly. | <https://research.trychroma.com/evaluating-chunking> · [Chroma research reports](https://research.trychroma.com/) |
| AI Engineering, RAG & Agentic Systems | **Build a synthetic recall@k eval for retrieval** — LLM writes one question per chunk; measure recall@{1,5,10} and MRR of each retriever against the source chunk. | intermediate | 60–120 | A table for BM25 vs dense vs RRF on ≥100 questions, reproducible from a fixed seed. | [Jason Liu · RAG series](https://jxnl.co/writing/2025/09/11/rag-series-index/) · [Chroma research reports](https://research.trychroma.com/) |
| AI Engineering, RAG & Agentic Systems | **Implement an IVF index** — k-means coarse quantiser (nlist), inverted lists, search nprobe nearest cells then exact scan. | intermediate | 60–120 | recall@10 ≥0.9 vs exact at nprobe=8 on 100k vectors while scanning <10% of them. | [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) |
| AI Engineering, RAG & Agentic Systems | **Implement HNSW insert and search** — Level sampling ⌊−ln(U)·mL⌋, greedy descent on upper layers, ef-bounded beam on layer 0, neighbour selection capped at M (2M on layer 0). | advanced | 120–240 | recall@10 ≥0.95 vs brute force at efSearch=64 on 50k 128-d vectors. | <https://arxiv.org/abs/1603.09320> · [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) · <https://www.pinecone.io/learn/series/faiss/hnsw/> |
| AI Engineering, RAG & Agentic Systems | **Implement product quantization with re-ranking** — Split vectors into m sub-spaces, k-means 256 centroids each, 1-byte codes, asymmetric distance tables, exact re-rank of top-R. | advanced | 90–150 | Codes use ≤1/16 of float32 memory and recall@10 after re-rank ≥0.9. | <https://www.pinecone.io/learn/series/faiss/product-quantization/> · [skyzh · Vector DB from Scratch · Vector Database from Scratch (Rust)](https://skyzh.github.io/vector-db-from-scratch/) |
| AI Engineering, RAG & Agentic Systems | **Write a tool-call loop on the raw HTTP API** — POST messages with two tool schemas; on tool_use, run the tool, append tool_result, repeat until end_turn or max_turns. | intro | 45–90 | The model chains read_file → calculator to answer a question correctly; a test confirms the loop stops at max_turns when the mock never ends. | [Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent) · [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) · <https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview> |
| AI Engineering, RAG & Agentic Systems | **Validate structured tool output against JSON Schema, with retry** — jsonschema validation of model output; on failure, feed validator errors back as a user message and retry up to N times, then raise. | intro | 30–60 | With a mock that returns invalid JSON twice, the call succeeds on attempt 3; with permanent failure it raises after N with all errors logged. | <https://json-schema.org/> · <https://python.useinstructor.com/> |
| AI Engineering, RAG & Agentic Systems | **Implement a safe str_replace edit tool** — edit_file(path, old, new): error if old not found or found >1 times; create the file when old is empty. | intro | 30–60 | Unit tests for 0, 1 and multiple matches pass, and the agent fixes a failing test in a toy repo with it. | [How to Build a Coding Agent (free workshop)](https://github.com/ghuntley/how-to-build-a-coding-agent) · [Ball · How to Build an Agent](https://ampcode.com/how-to-build-an-agent) · [CodeCrafters · Build your own Claude Code](https://app.codecrafters.io/courses/claude-code/overview) |
| AI Engineering, RAG & Agentic Systems | **Hand-write a minimal MCP server (no SDK)** — Newline-delimited JSON-RPC over stdio: initialize, notifications/initialized, tools/list, tools/call for one tool. | intermediate | 60–120 | MCP Inspector connects, lists the tool and gets a correct result; malformed args return isError:true, not a crash. | <https://modelcontextprotocol.io/specification/2025-11-25> · [MCP build tutorials](https://modelcontextprotocol.io/docs/develop/build-server) · <https://github.com/modelcontextprotocol/inspector> |
| AI Engineering, RAG & Agentic Systems | **Write a tiny MCP client agent** — Spawn 2 stdio servers, merge listTools() into one tool list, run the loop with task_complete/ask_question exit tools. | intermediate | 60–90 | Completes a filesystem task needing tools from both servers in ≤10 turns. | [Tiny Agents](https://huggingface.co/blog/tiny-agents) · <https://huggingface.co/blog/python-tiny-agents> |
| AI Engineering, RAG & Agentic Systems | **Build a binary LLM judge and measure agreement** — Label 100 outputs pass/fail; write a single-criterion judge prompt; split dev/test; report TPR, TNR, Cohen's κ. | intermediate | 90–180 | κ ≥0.6 and TPR, TNR ≥0.8 on the held-out test split, with the confusion matrix printed. | [Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/) · [AlignEval](https://eugeneyan.com/writing/aligneval/) · <https://hamel.dev/blog/posts/llm-judge/> |
| AI Engineering, RAG & Agentic Systems | **Implement staged context compaction** — When tokens > budget: replace old tool results with stubs, then summarise turns before the last N into one message; keep system and recent turns verbatim. | intermediate | 60–120 | A synthetic 200-turn session stays under budget at every step, and a fact planted at turn 5 is still answered correctly at turn 200. | [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) · <https://github.com/shareAI-lab/learn-claude-code/tree/main/s08_context_compact> · [Context-engineering shelf](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |
| AI Engineering, RAG & Agentic Systems | **Build a sandboxed code-execution tool** — Run model code via docker exec with --network none, CPU/mem/pids limits, a wall-clock timeout, a read-only root and a writable /work. | intermediate | 60–120 | Tests show outbound curl fails, an infinite loop and a fork bomb are killed within the timeout, and writes outside /work fail. | [Decoding AI · Building a Coding Agent From Scratch](https://github.com/itsdecodingai/building-a-coding-agent-from-scratch-course) · <https://www.decodingai.com/p/run-coding-agents-safely> · [Agent sandboxes shelf](https://e2b.dev/docs) · [mini-swe-agent + minimal-agent.com tutorial](https://github.com/SWE-agent/mini-swe-agent) |
| AI Engineering, RAG & Agentic Systems | **Add a permission gate and PreToolUse hook** — Rule list (allow/deny/ask with glob patterns) evaluated in a PreToolUse hook before any bash/edit call. | intro | 45–90 | Tests: `rm -rf /` denied, `ls` allowed silently, `git push` prompts; denied calls return an error tool_result, and the loop continues. | [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) |
| AI Engineering, RAG & Agentic Systems | **Implement a subagent tool with isolated context** — task(prompt) spawns a fresh message list with a restricted toolset and returns only the final text to the parent. | intermediate | 60–90 | A codebase search delegated to the subagent grows the parent context by <1k tokens vs >10k when done inline. | [Learn Claude Code: a nano agent harness built from 0 to 1 (17 sessions)](https://github.com/shareAI-lab/learn-claude-code) · <https://www.decodingai.com/p/subagents-are-context-engineering> |
| AI Engineering, RAG & Agentic Systems | **Turn failing agent traces into regression tests** — Script that takes a logged failing trace, extracts input and expected behaviour, and writes a pytest case with code and judge assertions. | intermediate | 60–120 | CI runs the generated suite; reverting the fix makes the new test fail. | <https://www.decodingai.com/p/transform-agent-traces-into-regression-cases> · [Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/) |

## Guides and feeds

Videos and visual guides, open courses, essays and practitioner shelves, blogs and trackers. ★ = start here.

### Videos & visual guides · Karpathy

Build it in code, in public, at a pace you can type along to.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [Karpathy · Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) | Andrej Karpathy · 2022–2024 | Probability, information & loss · Backprop & autograd · Optimisation & training stability · Statistical LMs & perplexity · Neural LMs, seq2seq & attention · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Tokenization · A pretraining run, end to end · Decoding, sampling & speculation | micrograd, makemore 1–2, Let's build GPT, the tokenizer. Type it. |
| ★ [Karpathy · Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | Andrej Karpathy · February 2025 | A pretraining run, end to end · Instruction tuning (SFT) | Watch it whole, once early and once late. |
| [Karpathy · nanochat and autoresearch](https://github.com/karpathy/nanochat) | Andrej Karpathy · 2025–2026 | A pretraining run, end to end · Serving: batching, paging, prefix caching · Loop engineering · Biology, chemistry & materials AI · Automated research & open-ended discovery | One nanochat run and one deliberate change; read autoresearch as a loop-engineering example. |
| [Karpathy · Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ) | Andrej Karpathy · June 2025 | Context engineering · Coding-agent harnesses | Watch once; it is 40 minutes. |

### Videos & visual guides · Visual & interactive explainers

The picture before the maths: diagrams, annotated code and models you can poke.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [Jay Alammar · The Illustrated series](https://jalammar.github.io/) | Jay Alammar · 2018–2025 | Embeddings & vector spaces · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · RL with verifiable rewards & reasoning | Before a build for the picture, after it for the vocabulary. |
| [Maarten Grootendorst · A Visual Guide to …](https://newsletter.maartengrootendorst.com/) | Maarten Grootendorst · 2024–2026 | Mixture of experts · Hybrid & sub-quadratic architectures · RL with verifiable rewards & reasoning · Quantization · Local & on-device LLM apps · Math, theorem proving & formal verification | The guide that matches the topic. |
| [Anthropic · Transformer Circuits Thread](https://transformer-circuits.pub/) | Anthropic interpretability team · 2021–2026 | Mechanistic interpretability · In-context learning & emergence | The 2021 framework and the induction-heads paper. |
| [Amidi & Amidi · Transformers & LLMs illustrated cheatsheet](https://github.com/afshinea/stanford-cme-295-transformers-large-language-models) | Afshine & Shervine Amidi · 2025 | Modern block: RMSNorm, SwiGLU, GQA, MLA | Keep it open while reading model cards. |
| [Harvard NLP · The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) | Sasha Rush and colleagues · 2018, rewritten 2022 | The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA | Read it next to the paper, after you have built attention once yourself. |
| ★ [Brendan Bycroft · LLM Visualization](https://bbycroft.net/llm) | Brendan Bycroft · 2023 | The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA | The nano-GPT walkthrough from start to finish. |
| [Polo Club (Georgia Tech) · Transformer Explainer](https://poloclub.github.io/transformer-explainer/) | Cho, Kim, Karpekov and colleagues · 2024 | The Transformer · Decoding, sampling & speculation | Ten minutes with the temperature and top-k sliders. |
| [Distill · interactive research articles](https://distill.pub/) | Olah, Carter, Goh and many others · 2016–2021 (archive) | Optimisation & training stability · Neural LMs, seq2seq & attention · Mechanistic interpretability | Why Momentum Really Works, and Zoom In. |
| [Christopher Olah · colah's blog](https://colah.github.io/) | Christopher Olah · 2014–2015 | Probability, information & loss · Backprop & autograd · Neural LMs, seq2seq & attention | The three posts cited here. |

### Videos & visual guides · Lecture channels

Teachers who publish outside a university timetable.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [3Blue1Brown · Neural Networks & Essence of Calculus](https://www.3blue1brown.com/topics/neural-networks) | Grant Sanderson · 2016–2025 | Linear algebra, calculus & optimization · Backprop & autograd · The Transformer | The neural-network series. |
| [StatQuest with Josh Starmer](https://statquest.org/video-index/) | Josh Starmer · 2016–2026 | Probability, information & loss · Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Backprop & autograd | The video for the method you are about to use. |
| [Welch Labs](https://www.youtube.com/@WelchLabs) | Stephen Welch · 2024–2026 | Model selection, calibration & evaluation · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · Mechanistic interpretability | The AlexNet and the double-descent videos. |
| [Umar Jamil · papers coded from scratch](https://www.youtube.com/@umarjamilai) | Umar Jamil · 2023–2025 | The Transformer · Position & long context · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning · Memory maths & the KV cache · Quantization · Vision-language & omni models | The LLaMA-from-scratch video. |
| [Yannic Kilcher · paper walkthroughs](https://www.youtube.com/@YannicKilcher) | Yannic Kilcher · 2019–2026 | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Vision-language & omni models | Search the channel for the paper you are reading. |

### Open courses & repos · Models & training

Free courses on how models are built and trained.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [Hugging Face · LLM Course · Agents Course · smol course · Deep RL Course](https://huggingface.co/learn) | Hugging Face · updated 2026 | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · Instruction tuning (SFT) · Tool use & the agent loop · Agent frameworks & SDKs · Protocols & skills: MCP, A2A | The Agents Course and the fine-tuning units. |
| [Labonne · LLM Course (GitHub)](https://github.com/mlabonne/llm-course) | Maxime Labonne · updated 2026 | Parameter-efficient fine-tuning | Use as a checklist against this map. |
| [fast.ai · Practical Deep Learning for Coders](https://course.fast.ai/) | Jeremy Howard · 2022 | Core architectures: MLP, CNN, RNN, residual | Part 1 if bottom-up is not working for you. |
| [GPU MODE lectures · Modal GPU Glossary](https://github.com/gpu-mode/lectures) | GPU MODE community · 2024–2026 | GPU performance & the roofline · Kernels & FlashAttention | The Triton and FlashAttention lectures. |
| [Andrew Ng · Machine Learning and Deep Learning Specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/) | Andrew Ng (DeepLearning.AI · Stanford Online) · 2021–2022 editions | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Backprop & autograd · Optimisation & training stability | The ML Specialization if you are new; skip if CS229 notes read easily. |
| [Lena Voita · NLP Course \| For You](https://lena-voita.github.io/nlp_course.html) | Lena Voita · 2020–2023 | Statistical LMs & perplexity · Embeddings & vector spaces · Neural LMs, seq2seq & attention · Pretrain-then-finetune: BERT, GPT, T5 | The seq2seq-and-attention chapter. |
| [OpenAI · Spinning Up in Deep RL](https://spinningup.openai.com/) | Joshua Achiam · 2018 | Reinforcement learning fundamentals | Parts 1–3 of the introduction and the PPO page. |
| 🆕 [Hugging Face · Audio Course](https://huggingface.co/learn/audio-course/) | Hugging Face · 2023 | Speech-to-text (ASR) · Text-to-speech & voice design | Units 5 and 6. |

### Open courses & repos · Building with LLMs

Free courses from the labs and platforms on prompts, retrieval, tools and agents.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [DeepLearning.AI · short courses](https://www.deeplearning.ai/courses/) | Andrew Ng with partner labs · 2023–2026 | Instruction tuning (SFT) · Prompt engineering · RAG pipelines · Tool use & the agent loop · Protocols & skills: MCP, A2A | The one course that matches this week's build; do not collect them. |
| [Anthropic · courses and Anthropic Academy](https://github.com/anthropics/courses) | Anthropic · 2024–2026 | Prompt engineering · Structured output & function calling · Protocols & skills: MCP, A2A · Error analysis & LLM judges | The interactive prompt-engineering tutorial. |
| [OpenAI · Cookbook and guides](https://cookbook.openai.com/) | OpenAI · 2022–2026 | Prompt engineering · Structured output & function calling · Tool use & the agent loop · Error analysis & LLM judges | The recipe for the feature you are wiring up. |
| 🆕 [Google × Kaggle · 5-Day Gen AI Intensive · 5-Day AI Agents Intensive](https://www.kaggle.com/learn-guide/5-day-genai) | Google and Kaggle · 2024–2025 | Search & retrieval · Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop · Agent memory · Protocols & skills: MCP, A2A · Agent evaluation & reliability | The agents intensive's days on tools and on quality. |
| [DataTalks.Club · LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) | Alexey Grigorev and DataTalks.Club · 2024–2026 | Search & retrieval · RAG pipelines · Evaluating RAG · Error analysis & LLM judges · Observability & tracing | The evaluation and monitoring modules. |
| [Microsoft · Generative AI for Beginners · AI Agents for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | Microsoft Cloud Advocates · 2023–2026 | Prompt engineering · RAG pipelines · Tool use & the agent loop · Agent frameworks & SDKs · Multi-agent systems | The agentic design-pattern lessons. |
| [Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) | Charles Frye, Sergey Karayev & Josh Tobin · Spring 2023 | Prompt engineering · RAG pipelines · Observability & tracing | LLMOps and the UX lecture. |
| ★ 🆕 [TanStack · @tanstack/ai, Code Mode & Sandboxed Claude Code](https://github.com/TanStack/ai) | Tanner Linsley & TanStack Team · 2025–2026 | AI-native dev stacks & Code Mode · Agent frameworks & SDKs · Agent sandboxes, code execution & permissions | Pair @tanstack/ai Code Mode with /plugin install tanstack-ai in Claude Code. |
| ★ 🆕 [Orca (Stably AI) · Open-Source ADE for Git Worktrees & Multi-Agent Coding](https://github.com/stablyai/orca) | Stably AI (MIT) · 2025–2026 | Graph engineering · Agentic workspaces & parallel worktrees · Coding-agent harnesses | Spin up one Orca worktree per feature or Linear/GitHub issue and use inline diff comments + Design Mode to steer agents cleanly. |
| ★ 🆕 [DeepLearning.AI · Agentic AI (Andrew Ng)](https://www.deeplearning.ai/courses/agentic-ai/) | Andrew Ng · 2025–2026 | Tool use & the agent loop · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Agent evaluation & reliability | Modules 2–4 (reflection, tool use, practical tips). |
| 🆕 [LangChain Academy · Introduction to LangGraph · Introduction to Deep Agents](https://academy.langchain.com/) | LangChain · 2024–2026 | Loop engineering · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop | Introduction to LangGraph, then Deep Agents. |
| 🆕 [Pipecat · open-source framework for voice and multimodal agents (Daily)](https://docs.pipecat.ai/) | Daily and the Pipecat community · 2024–2026 | Real-time voice agents | The Learn guide, then the quickstart; build one agent. |
| 🆕 [LiveKit · Agents framework and docs](https://docs.livekit.io/agents/) | LiveKit · 2024–2026 | Real-time voice agents | The turns page and the quickstart. |
| 🆕 [DeepLearning.AI · Building AI Voice Agents for Production · Voice for AI Agents and Applications](https://www.deeplearning.ai/courses/building-ai-voice-agents-for-production) | Russ d'Sa and colleagues · Ashwyn Sharma · May 2025 · Jun 2026 | Real-time voice agents · Speech-to-speech & full-duplex models | The LiveKit course; the second only for its evals lesson. |
| 🆕 [Kyutai · Moshi · Unmute · TTS 1.6B · Pocket TTS](https://kyutai.org/) | Kyutai · 2024–2026 | Text-to-speech & voice design · Speech-to-speech & full-duplex models | Run Pocket TTS locally; read the delayed-streams paper. |
| 🆕 [Hugging Face · speech-to-speech (local voice-agent toolkit)](https://github.com/huggingface/speech-to-speech) | Hugging Face · 2024–2026 | Local & on-device LLM apps · Real-time voice agents · Speech-to-speech & full-duplex models | Run it once offline to see each stage's latency. |
| 🆕 [pyannote · speaker diarisation toolkit and community-1 model](https://huggingface.co/pyannote/speaker-diarization-community-1) | Hervé Bredin and pyannoteAI · 2020–2026 | Speech-to-text (ASR) | Run community-1 on one multi-speaker call. |
| 🆕 [h9-tec · Arabic-Speech-Handbook (community README)](https://github.com/h9-tec/Arabic-Speech-Handbook) | h9-tec (community) · Aug 2026 | Speech-to-text (ASR) · Text-to-speech & voice design | The ASR, TTS and challenges sections. |
| ★ 🆕 [LangChain · RAG From Scratch (Lance Martin)](https://github.com/langchain-ai/rag-from-scratch) | Lance Martin · 2024 | Ingestion, chunking & vector databases · RAG pipelines · Query understanding & agentic RAG | Parts 5–9 (query translation) and 15–18 (CRAG, Self-RAG, Adaptive RAG). |
| 🆕 [Qdrant · Essentials course](https://qdrant.tech/course/essentials/) | Qdrant team · 2026 | Ingestion, chunking & vector databases · Search & retrieval | Days 2–4: HNSW, hybrid search, quantisation. |
| 🆕 [DeepLearning.AI · Retrieval Augmented Generation (Coursera)](https://www.deeplearning.ai/courses/retrieval-augmented-generation/) | Zain Hasan · updated Jul 2026 | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines | Modules 2–3 and the production module. |
| 🆕 [Nir Diamant · RAG_Techniques](https://github.com/NirDiamant/RAG_Techniques) | Nir Diamant and contributors · 2024–2026 | RAG pipelines · Query understanding & agentic RAG | The evaluation notebooks, then one technique at a time. |
| 🆕 [Unsloth · docs, fine-tuning guide, RL guide, Dynamic GGUFs](https://unsloth.ai/docs) | Unsloth · 2024–2026 | Parameter-efficient fine-tuning · Prompt, RAG or fine-tune? Adapting a model to your product · Local & on-device LLM apps | The fine-tuning guide, then one QLoRA run on your own data. |
| 🆕 [Hamel Husain, Dan Becker and 25+ practitioners · Mastering LLMs](https://parlance-labs.com/education/) | Hamel Husain, Dan Becker and guests · July 2024 | Parameter-efficient fine-tuning · Prompt, RAG or fine-tune? Adapting a model to your product · RAG pipelines · Error analysis & LLM judges | 'When and Why to Fine Tune an LLM', then the evals deep dive. |
| 🆕 [Hugging Face · Open-Source AI Cookbook](https://huggingface.co/learn/cookbook/index) | Hugging Face community · 2024–2026 | Parameter-efficient fine-tuning · Prompt, RAG or fine-tune? Adapting a model to your product · Vision-language apps: images, documents, video & screens | The notebook that matches what you are building. |
| 🆕 [ComfyUI · node-graph engine for image, video, 3D and audio](https://github.com/Comfy-Org/ComfyUI) | Comfy Org · 2023–2026 | Image & video generation in products · Music, audio & 3D/spatial generation | One text-to-image and one edit workflow, then call it over the API. |
| 🆕 [Vercel · AI SDK 7 docs](https://ai-sdk.dev/docs/introduction) | Vercel · 2023–2026 | AI-native dev stacks & Code Mode · Structured output & function calling · Image & video generation in products · AI product & UX: streaming, generative UI, trust · Prompt-to-app & full-stack vibe builders · Observability & tracing | The AI SDK UI chat quickstart, then the tool-approval page. |
| 🆕 [Anthropic · claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Anthropic · 2023–2026 | Vision-language apps: images, documents, video & screens · Cost, unit economics & model lifecycle | The multimodal and cost_optimization folders. |
| 🆕 [Google · google-gemini/cookbook](https://github.com/google-gemini/cookbook) | Google · 2024–2026 | Real-time voice agents · Vision-language apps: images, documents, video & screens · Image & video generation in products | Get Started, then the quickstart for your modality. |
| 🆕 [Shubham Saboo · awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | Shubham Saboo · 2024–2026 | Prompt, RAG or fine-tune? Adapting a model to your product · AI product & UX: streaming, generative UI, trust | Browse for an idea and starting code. |
| 🆕 [roadmap.sh · AI Engineer roadmap](https://roadmap.sh/ai-engineer) | roadmap.sh community · 2023–2026 | Choosing models: APIs, open weights & self-hosting | Tick off its nodes against this map; ignore tools you do not use. |
| 🆕 [Meta AudioCraft · Microsoft TRELLIS (3D)](https://github.com/microsoft/TRELLIS) | Meta FAIR; Microsoft Research · 2023–2026 | Music, audio & 3D/spatial generation · Playable neural worlds & AI-native games | Run one TRELLIS image-to-3D generation and inspect the mesh export. |
| 🆕 [KwaiVGI · LivePortrait](https://github.com/KwaiVGI/LivePortrait) | KwaiVGI · 2024–2026 | Digital humans, avatars & real-time video | Inspect the inference pipeline and retargeting controls. |
| 🆕 [StackBlitz community · bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | bolt.diy contributors · 2024–2026 | Prompt-to-app & full-stack vibe builders | Read the prompt + artifact-parsing + preview feedback loop. |
| 🆕 [Microsoft · AIOpsLab](https://github.com/microsoft/AIOpsLab) | Microsoft Research · 2025–2026 | Code review, testing & SRE/DevOps agents | Run one fault-injection scenario and read the agent trace. |
| ★ 🆕 [Browser-Use · Browserbase Stagehand](https://github.com/browser-use/browser-use) | Browser-Use; Browserbase · 2024–2026 | Browser & web-automation agents | Compare Stagehand's hybrid act/extract pattern against full autonomous loops. |
| 🆕 [Google Research · AndroidWorld](https://github.com/google-research/android_world) | Google Research · 2024–2026 | Personal, OS & ambient background agents | Review how tasks verify real OS state instead of screenshot guesses. |
| 🆕 [Google DeepMind · OpenSpiel](https://github.com/google-deepmind/open_spiel) | Google DeepMind · 2019–2026 | Multi-agent social, market & user simulations | Use the evaluation concepts when checking whether LLM simulations collapse. |
| ★ 🆕 [Sierra · τ-bench · CMU · TheAgentCompany](https://github.com/sierra-research/tau-bench) | Sierra Research; CMU · 2024–2026 | Customer support & service agents · Enterprise search, copilots & knowledge workspaces · Back-office, finance, sales & workflow automation | Read τ-bench's pass^k metric and policy failure examples. |
| 🆕 [Stanford HazyResearch · LegalBench](https://github.com/HazyResearch/legalbench) | Neel Guha & legal collaborators · 2023–2026 | Legal, contract & compliance AI | Browse the contract-review and rule-application task slices. |
| 🆕 [Stanford · Cybench](https://github.com/andyzorigin/cybench) | Andy K. Zhang et al. · 2024–2026 | Cybersecurity, SOC & vulnerability agents | Inspect the sandbox runner and subtask scoring. |
| 🆕 [OpenAI · MLE-bench](https://github.com/openai/mle-bench) | OpenAI Preparedness & Research · 2024–2026 | Data science, analytics & ML-engineering agents | Read the grading harness and anti-leakage rules. |
| 🆕 [DeepMind · AlphaFold 3 · FutureHouse · LAB-Bench](https://github.com/google-deepmind/alphafold3) | Google DeepMind; FutureHouse · 2024–2026 | Biology, chemistry & materials AI | Browse LAB-Bench's task categories (LitQA, FigQA, ProtocolQA). |
| 🆕 [Lean 4 · DeepSeek-Prover-V2](https://lean-lang.org/) | Lean FRO; DeepSeek · 2024–2026 | Math, theorem proving & formal verification | Walk through a small Lean 4 proof to see compiler-checked verification. |
| ★ 🆕 [Hugging Face · LeRobot · OpenVLA](https://github.com/huggingface/lerobot) | Hugging Face; Stanford/Berkeley · 2024–2026 | Embodied robotics & spatial/XR assistants | Read the LeRobot quickstart to see how teleop data becomes a policy. |
| 🆕 [Microsoft · Presidio · Stanford CRFM · Foundation Model Transparency Index](https://github.com/microsoft/presidio) | Microsoft; Stanford CRFM · 2023–2026 | Privacy, PII, confidential AI & unlearning | Run Presidio on sample user logs before sending them to an LLM API. |
| 🆕 [Test-Time Training · ttt-lm-pytorch](https://github.com/test-time-training/ttt-lm-pytorch) | Yu Sun et al. · 2024–2026 | Continual learning & test-time training | Read the TTT-Linear inner update loop alongside standard attention. |
| 🆕 [Tiny Agents: an MCP-powered agent in 50 lines (JS) + Python Tiny Agents](https://huggingface.co/blog/tiny-agents) | Julien Chaumond (Hugging Face) · HF blog, Apr–May 2025 | Tool use & the agent loop · Protocols & skills: MCP, A2A | Read the TS post, then write the Python version (huggingface.co/blog/python-tiny-agents) yourself against two MCP servers (filesystem plus one of your own). |
| 🆕 [Model Context Protocol · Build an MCP server / Build an MCP client](https://modelcontextprotocol.io/docs/develop/build-server) | MCP maintainers (Anthropic & community) · modelcontextprotocol.io docs, 2024–26 | Structured output & function calling · Protocols & skills: MCP, A2A | Build the server, test it in MCP Inspector, then do build-client (same docs). Afterwards rewrite the server without the SDK as raw JSON-RPC over stdio (see exercises). |

### Open courses & repos · Interpretability & safety

Hands-on programmes for looking inside models and making them safe.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [ARENA · Alignment Research Engineer Accelerator](https://github.com/callummcdougall/ARENA_3.0) | Callum McDougall and the ARENA team · version 3.0, 2024–2026 | Reinforcement learning fundamentals · The Transformer · Mechanistic interpretability · Guardrails & safety training | Chapter 1, sections 1.1 and 1.2. |
| [Neel Nanda · mechanistic interpretability guides](https://www.neelnanda.io/mechanistic-interpretability/getting-started) | Neel Nanda · 2022–2025 | Mechanistic interpretability | The getting-started guide, then the annotated paper list. |
| [BlueDot Impact · AI safety courses](https://bluedot.org/) | BlueDot Impact · 2022–2026 | Mechanistic interpretability · Guardrails & safety training | The technical AI safety syllabus, as a reading list. |
| 🆕 [Inspect: Tutorial (and the inspect_evals benchmark collection)](https://inspect.aisi.org.uk/tutorial.html) | UK AI Security Institute · Docs + GitHub, 2024–26 (actively maintained) | Benchmarks & contamination · Error analysis & LLM judges · Agent evaluation & reliability | Do Security Guide → HellaSwag → MATH-500 custom scorer → Capitals custom solver → InterCode CTF agent; stop once you can port one published benchmark into the style of github.com/UKGovernmentBEIS/inspect_evals. |
| 🆕 [200 Concrete Open Problems in Mechanistic Interpretability](https://neelnanda.io/concrete-open-problems) | Neel Nanda · Alignment Forum sequence, 2022–23 | Mechanistic interpretability · In-context learning & emergence | Read the intro post, then pick one 'A'-difficulty problem from the toy-language-model or algorithmic-problems posts and finish it in a weekend; pair with Nanda's newer getting-started guide (existing 'nanda') for which areas are still live. |

### Open courses & repos · Build katas, puzzles & competitions

Graded problem banks, kernel leaderboards and reproduction challenges: build one mechanism, get checked.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| 🆕 [Deep-ML: ML & linear-algebra coding problems](https://www.deep-ml.com/problems) | Deep-ML team + open-source contributors · Web platform + open problem repo, 2024–26 | Linear algebra, calculus & optimization · Probability, information & loss · Trees, ensembles & tabular ML · Reinforcement learning fundamentals · Backprop & autograd · Deep generative models: VAE, GAN, flows & diffusion · The Transformer · RL with verifiable rewards & reasoning | Start at problem 1 (matrix-vector product) and do the linear-algebra set (1–13, 27–28, 48, 57–58, 63); then ML (14–21, 38, 104–106, 138, 140, 173) and RL (122, 133, 142, 157, 158). Stop before the transformer problems—those belong to later stages. |
| 🆕 [TensorTonic: ML coding problems (NumPy, PyTorch, JAX)](https://www.tensortonic.com/problems) | TensorTonic · Web platform, 2025–26 (free tier + Pro) | Linear algebra, calculus & optimization · Probability, information & loss · Deep RL: DQN, PPO, actor-critic & AlphaZero | Filter to Linear Algebra, Calculus, Probability and Statistics, Classical ML and RL; do the Easy/Medium problems in each, skip GPU and Transformer tracks here (other stages). |
| 🆕 [TorchLeet: LeetCode for PyTorch](https://github.com/Exorust/TorchLeet) | Chandrahas Aroori · GitHub repo, 2025–26 | Core architectures: MLP, CNN, RNN, residual · The Transformer | Do the Basic and Easy sets, then the LLM set; skip the hints/AI tutor until you have tried each one. |
| 🆕 [LeetGPU · GPU Programming Challenges](https://leetgpu.com/challenges) | AlphaGPU · Web platform + GitHub repo, 2025–26 | Kernels & FlashAttention · Memory maths & the KV cache · Quantization · Decoding, sampling & speculation | Do Easy #1–3 (vector add, matmul, transpose), then Medium #4 reduction, #5 softmax, #16 prefix sum and #22 GEMM. Stop after Medium #86 paged attention and #96 int8 KV-cache attention, and leave Hard for later. |
| 🆕 [Tensara · Competitive GPU Kernel Problems](https://tensara.org/problems) | Tensara team · Web platform + open problem repo, 2025–26 | GPU performance & the roofline · Kernels & FlashAttention · Quantization | Use it after you pass a LeetGPU problem: submit softmax, rms-norm, layer-norm and matrix-multiplication, then try the MX/NV FP4/FP8 quantize problems. Stop when your GEMM reaches about 70% of the PyTorch baseline. |
| 🆕 [GPU MODE Reference Kernels & KernelBot Leaderboard](https://github.com/gpu-mode/reference-kernels) | GPU MODE · GitHub repo + gpumode.com leaderboard, 2025–26 | GPU performance & the roofline · Kernels & FlashAttention | Start with problems/pmpp_v2 (vectoradd, vectorsum, grayscale, histogram, prefixsum, sort, conv2d, matmul) alongside the PMPP book chapters. Stop there unless you are entering a live competition. |
| 🆕 [KernelBench: Torch → CUDA/Triton Kernel Benchmark](https://github.com/ScalingIntelligence/KernelBench) | Stanford Scaling Intelligence Lab · GitHub repo, ICML 2025, updated 2026 | GPU performance & the roofline · Kernels & FlashAttention | Hand-solve about 10 Level-1 operators (matmul, softmax, layernorm, conv), then about 5 Level-2 fusion problems such as Conv+Bias+ReLU. Level 3 (full models) is optional. |
| 🆕 [ML Reproducibility Challenge (MLRC 2026, NeurIPS track)](https://reproml.org/) | MLRC organisers (reports via TMLR) · Annual since 2018; MLRC 2026 is a NeurIPS 2026 track | Benchmarks & contamination · Automated research & open-ended discovery | Pick one paper with code and a single headline claim, reproduce that claim first, then add one generalisation experiment. Watch the site for the 2027 intent-to-submit deadline (2026's was in June). |
| 🆕 [build-your-own-x (incl. 'Build your own AI Model', Neural Network, Search Engine)](https://github.com/codecrafters-io/build-your-own-x) | CodeCrafters community · GitHub, 2018–26 (566k★) | Backprop & autograd · Search & retrieval · Error analysis & LLM judges | Use it as a menu, not a course: pick one entry per stage you are weak in, and skip pre-2018 TensorFlow/Keras entries. |

### Essays & practitioner shelves · Ladder writing (2025–26)

The essays that named each rung: prompt, context, harness, loop, graph.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [Anthropic prompt-engineering docs · Prompting Guide (DAIR) · The Prompt Report](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | Anthropic · DAIR.AI · Schulhoff et al. · 2023–2026 | Prompt engineering | The vendor guide for your model. |
| ★ [Anthropic · Effective context engineering · Manus · Context engineering lessons · LangChain · Breunig · Chroma](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Anthropic · Manus · LangChain · Breunig · Chroma · 2025 | Position & long context · Context engineering · Planning & reasoning in agents | Anthropic's essay, then Manus's lessons. |
| ★ [OpenAI · Harness engineering (Feb 2026) · Böckeler on martinfowler.com · Anthropic long-running harness posts · Addy Osmani](https://martinfowler.com/articles/harness-engineering.html) | OpenAI · Böckeler · Anthropic · Osmani · 2026 | Harness engineering · Agentic workspaces & parallel worktrees · Workflow patterns, durable execution & human-in-the-loop · Coding-agent harnesses | OpenAI's post and Anthropic's two harness posts. |
| [Addy Osmani · Loop engineering · LangChain · The art of loop engineering · Huntley · Ralph · DeepLearning.AI course](https://addyosmani.com/blog/loop-engineering/) | Osmani · LangChain · Huntley · 2025–2026 | Loop engineering | Osmani's post, then Ralph. |
| [LangChain · 3 years of graph engineering · Graph Engineering survey (2026) · Rastogi · five-layer overview](https://www.langchain.com/blog/3-years-of-graph-engineering-with-langgraph) | LangChain · Rastogi · 2026 | Graph engineering | LangChain's post and Rastogi's overview. |
| ★ 🆕 [Matt Pocock · mattpocock/skills (Claude Code, Codex & Cursor Skills)](https://github.com/mattpocock/skills) | Matt Pocock (AI Hero) · 2025–2026 | Context engineering · Loop engineering · Spec-driven dev & agent skills | Install via /plugin install mattpocock-skills or npx skills add mattpocock/skills; start with /grill-with-docs on your next feature. |
| ★ 🆕 [Jesse Vincent · Superpowers Agentic Skills Framework](https://github.com/obra/superpowers) | Jesse Vincent (obra) · 2025–2026 | Harness engineering · Spec-driven dev & agent skills | Adopt the brainstorming → plan → TDD → subagent review sequence. |
| 🆕 [Lee Boonstra · Prompt Engineering (Google / Kaggle whitepaper)](https://www.kaggle.com/whitepaper-prompt-engineering) | Lee Boonstra · Feb 2025 (v7) | Prompt engineering · Structured output & function calling | Output configuration and the best-practices list. |

### Essays & practitioner shelves · Practitioner shelf

What people who ship these systems wrote down.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [Anthropic · engineering essays & API docs](https://www.anthropic.com/engineering) | Anthropic · 2024–2026 | Graph engineering · Structured output & function calling · Routing, caching & the gateway · Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Query understanding & agentic RAG · Document AI & multimodal RAG · Tool use & the agent loop · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Agent memory · Protocols & skills: MCP, A2A · Multi-agent systems · Deep research & self-improving agents · Customer support & service agents · Agent evaluation & reliability · Cost, unit economics & model lifecycle | One essay per question. |
| ★ [Husain & Shankar · Evals FAQ, LLM-as-judge, AI Evals course](https://hamel.dev/blog/posts/evals-faq/) | Hamel Husain & Shreya Shankar · 2024–2026 | Evaluating RAG · Data flywheels, HITL & continuous improvement · Legal, contract & compliance AI · Error analysis & LLM judges | The FAQ and the judge post. |
| [Eugene Yan · Patterns for Building LLM-based Systems](https://eugeneyan.com/writing/llm-patterns/) | Eugene Yan · 2023 | Trees, ensembles & tabular ML · Structured output & function calling · Routing, caching & the gateway · Prompt, RAG or fine-tune? Adapting a model to your product · AI product & UX: streaming, generative UI, trust · Search, recommendations & conversational commerce · Guardrails & safety training | Read once; return to the pattern you need. |
| [Horace He · Making DL go brrrr · Kipply · inference arithmetic · EleutherAI · Transformer math](https://horace.io/brrr_intro.html) | Horace He · Kipply · EleutherAI · 2022–2023 | Scaling laws & compute budgets · GPU performance & the roofline · Memory maths & the KV cache | All three, in that order. |
| [Ahmad Osman · LLMs 101, GPU Memory Math, Memory Bandwidth, Step-by-Step LLM Projects](https://x.com/TheAhmadOsman/status/2057590224729911346) | Ahmad Osman · 2026 | Tokenization · Memory maths & the KV cache · Cost, unit economics & model lifecycle | GPU Memory Math. |
| [vLLM 0.32 · SGLang · TensorRT-LLM · Dynamo · llama.cpp](https://docs.vllm.ai) | vLLM, SGLang and NVIDIA projects · 2026 | Serving: batching, paging, prefix caching · Quantization · Local & on-device LLM apps | The architecture overview and the flags you set. |
| [12-Factor Agents · mini-swe-agent · MCP spec 2026-07-28 · A2A · Cognition · Chroma](https://github.com/humanlayer/12-factor-agents) | HumanLayer · SWE-agent team · MCP and A2A projects · 2025–2026 | Harness engineering · Graph engineering · Structured output & function calling · Tool use & the agent loop · Agent frameworks & SDKs · Protocols & skills: MCP, A2A · AI product & UX: streaming, generative UI, trust · Coding-agent harnesses · Evaluating coding agents · Multi-agent systems · Agentic commerce, wallets & autonomous orgs | mini-swe-agent after you write your own loop. |
| [OWASP Top 10 for LLM Apps 2026 · Simon Willison on prompt injection](https://genai.owasp.org/llm-top-10/) | OWASP · Simon Willison · 2026 | Agent sandboxes, code execution & permissions · Browser & web-automation agents · Cybersecurity, SOC & vulnerability agents · Prompt injection & agent security · Guardrails & safety training | The lethal-trifecta post. |
| [OpenTelemetry GenAI conventions · Langfuse docs](https://opentelemetry.io/docs/specs/semconv/gen-ai/) | OpenTelemetry · Langfuse · 2026 | Code review, testing & SRE/DevOps agents · Observability & tracing | Span attributes for a model call and a tool call. |
| [Hugging Face · FineWeb, MoE, VLM posts · TRL & PEFT docs · MTEB · TransformerLens/SAELens](https://huggingface.co/blog) | Hugging Face · 2024–2026 | Embeddings & vector spaces · Pretraining & synthetic data · Mixture of experts · Parameter-efficient fine-tuning · Mechanistic interpretability · Ingestion, chunking & vector databases · Document AI & multimodal RAG · Vision-language apps: images, documents, video & screens · Benchmarks & contamination · Vision-language & omni models | The post for the topic; the docs when you run it. |
| [Karpathy · A Recipe for Training Neural Networks (and other posts)](https://karpathy.github.io/2019/04/25/recipe/) | Andrej Karpathy · 2015–2019 | Optimisation & training stability · Neural LMs, seq2seq & attention · A pretraining run, end to end | Read the recipe before your first long training run. |
| ★ [Yan, Bischof, Frye, Husain, Liu & Shankar · What We Learned from a Year of Building with LLMs](https://applied-llms.org/) | Eugene Yan, Bryan Bischof, Charles Frye, Hamel Husain, Jason Liu & Shreya Shankar · June 2024 | Prompt engineering · Routing, caching & the gateway · Choosing models: APIs, open weights & self-hosting · Prompt, RAG or fine-tune? Adapting a model to your product · RAG pipelines · AI product & UX: streaming, generative UI, trust · Error analysis & LLM judges · Cost, unit economics & model lifecycle | The tactical part, with your own system in mind. |
| 🆕 [OpenAI · A practical guide to building agents (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) | OpenAI · April 2025 | Tool use & the agent loop · Agent frameworks & SDKs · Guardrails & safety training | 'When should you build an agent?' and 'Guardrails'. |
| ★ 🆕 [Thorsten Ball · How to Build an Agent (Amp)](https://ampcode.com/how-to-build-an-agent) | Thorsten Ball · April 2025 | Tool use & the agent loop · Agent frameworks & SDKs · Coding-agent harnesses | Build it in your own language in one evening. |
| 🆕 [Official docs · OpenAI Agents SDK · Claude Agent SDK · Google ADK · LangGraph & Deep Agents · Pydantic AI · Microsoft Agent Framework · Mastra · Vercel AI SDK](https://openai.github.io/openai-agents-python/) | The framework teams · 2025–2026 | Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Protocols & skills: MCP, A2A | One framework's overview and agent-loop pages. Do not collect them. |
| 🆕 [Osmani · Long-running Agents · Anthropic · Scaling Managed Agents · LangGraph interrupts · Pydantic AI durable execution · Temporal AI cookbook](https://addyosmani.com/blog/long-running-agents/) | Osmani · Anthropic · LangChain · Pydantic · Temporal · 2025–2026 | Loop engineering · Workflow patterns, durable execution & human-in-the-loop | Osmani's post, then Anthropic's Managed Agents post. |
| ★ 🆕 [Anthropic · Writing effective tools for agents · Advanced tool use · Code execution with MCP](https://www.anthropic.com/engineering/writing-tools-for-agents) | Anthropic Engineering · Sep–Nov 2025 | Tool use & the agent loop · Protocols & skills: MCP, A2A | Writing tools for agents, then Advanced tool use. |
| 🆕 [Mem0 · Letta · Graphiti / Zep · LangMem docs](https://docs.mem0.ai/) | The memory projects · 2025–2026 | Agent memory | Mem0 and the Graphiti README, then run both on your own conversations. |
| 🆕 [Agent Skills · A2A · AG-UI · Agentic AI Foundation](https://agentskills.io/) | Anthropic · Google / Linux Foundation · CopilotKit · 2025–2026 | Spec-driven dev & agent skills · Protocols & skills: MCP, A2A | The Agent Skills overview and the A2A task-state page. |
| ★ 🆕 [Kramer et al. · Voice AI & Voice Agents: An Illustrated Primer](https://voiceaiandvoiceagents.com/) | Kwindla Hultman Kramer and Pipecat contributors · Feb 2025, updated Jun 2026 | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | Ch. 4–5 and the evals chapter; skim telephony until you need it. |
| 🆕 [OpenAI · Realtime API guide · Voice agents guide](https://platform.openai.com/docs/guides/voice-agents) | OpenAI · 2024–2026 | Real-time voice agents · Speech-to-speech & full-duplex models | The speech-to-speech vs chained page. |
| 🆕 [Google · Gemini Live API and audio models](https://ai.google.dev/gemini-api/docs/live) | Google · 2025–2026 | Speech-to-speech & full-duplex models | The Live API overview. |
| 🆕 [Silero VAD · Pipecat Smart Turn · LiveKit turn detector](https://github.com/pipecat-ai/smart-turn) | Silero · Daily · LiveKit · 2021–2026 | Real-time voice agents | Silero plus Smart Turn; test on your own callers. |
| 🆕 [Sesame · Crossing the uncanny valley of conversational voice](https://www.sesame.com/research/crossing_the_uncanny_valley_of_voice) | Sesame · Feb 2025 | Text-to-speech & voice design · Speech-to-speech & full-duplex models | The architecture and evaluation sections. |
| 🆕 [European Commission · Transparency obligations under Article 50 AI Act (FAQ)](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) | European Commission · 2026 | Text-to-speech & voice design · Image & video generation in products | The deepfake and synthetic-content sections. |
| ★ 🆕 [Jason Liu · RAG Master Series (jxnl.co)](https://jxnl.co/writing/2025/09/11/rag-series-index/) | Jason Liu · 2024–2025 | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Query understanding & agentic RAG · Evaluating RAG · Enterprise search, copilots & knowledge workspaces | Systematically Improving Your RAG, The Only 6 RAG Evaluations You Need, then RAG Anti-Patterns. |
| ★ 🆕 [Hamel Husain & Ben Clavié · Stop Saying RAG Is Dead (7-part talk series)](https://hamel.dev/notes/llm/rag/not_dead.html) | Hamel Husain, Ben Clavié and guests · July 2025 | Ingestion, chunking & vector databases · Search & retrieval · Query understanding & agentic RAG · Evaluating RAG · GraphRAG & structured knowledge | Part 1, Part 2 (evals), Part 4 (late interaction). |
| ★ 🆕 [Chroma · Generative Benchmarking · Evaluating Chunking · Context Rot · Context-1](https://research.trychroma.com/) | Kelly Hong, Anton Troynikov, Jeff Huber and colleagues · 2025–2026 | Ingestion, chunking & vector databases · Query understanding & agentic RAG · Evaluating RAG | Generative Benchmarking, then Context Rot. |
| 🆕 [Pinecone · Learning Center](https://www.pinecone.io/learn/) | Pinecone · 2021–2026 | Ingestion, chunking & vector databases | Chunking Strategies and What is a Vector Database. |
| 🆕 [pgvector · Qdrant · Turbopuffer · LanceDB documentation](https://github.com/pgvector/pgvector) | Project maintainers · 2026 | Ingestion, chunking & vector databases | The pgvector README, then the doc for the store you will run. |
| ★ 🆕 [dbt · Semantic Layer vs Text-to-SQL (2026) · Pinterest · Text-to-SQL · Uber · QueryGPT](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026) | dbt Labs, Pinterest and Uber engineers · 2024–2026 | Text-to-SQL & structured data · Data science, analytics & ML-engineering agents | The dbt post, then Pinterest's. |
| 🆕 [ggml-org · llama.cpp · Ollama · r/LocalLLaMA picks](https://github.com/ggml-org/llama.cpp) | ggml-org; Ollama; community · 2023–2026 | Quantization · Local & on-device LLM apps · Privacy, PII, confidential AI & unlearning | llama.cpp quick start, then one model in Ollama and the same model in llama-server. |
| 🆕 [Hugging Face · Transformers.js v4 · MLC · WebLLM · Chrome built-in AI APIs](https://huggingface.co/blog/transformersjs-v4) | Hugging Face; MLC; Google Chrome · 2024–2026 | Local & on-device LLM apps | The Transformers.js v4 post, then the Chrome built-in AI table. |
| 🆕 [Apple · WWDC26 · Foundation Models framework and Core AI](https://developer.apple.com/wwdc26/guides/ios/) | Apple · June 2026 | Local & on-device LLM apps · AI product & UX: streaming, generative UI, trust · Personal, OS & ambient background agents | The Foundation Models section if you ship on iOS. |
| 🆕 [OpenAI · Model optimization · Together · Fireworks fine-tuning docs](https://developers.openai.com/api/docs/guides/model-optimization) | OpenAI; Together AI; Fireworks AI · 2026 | Parameter-efficient fine-tuning · Prompt, RAG or fine-tune? Adapting a model to your product | OpenAI's best-practices page (data quality, test split) and one host's overview. |
| 🆕 [Thinking Machines · LoRA Without Regret · Tinker docs and cookbook](https://thinkingmachines.ai/blog/lora/) | John Schulman and Thinking Machines Lab · Sep 2025 – 2026 | Parameter-efficient fine-tuning · Distillation & small models · Prompt, RAG or fine-tune? Adapting a model to your product | The LoRA post in full, then one cookbook recipe. |
| 🆕 [OmniDocBench · olmOCR · PaddleOCR-VL · DeepSeek-OCR](https://github.com/opendatalab/OmniDocBench) | OpenDataLab; Allen AI; Baidu; DeepSeek · 2024–2026 | Document AI & multimodal RAG · Vision-language apps: images, documents, video & screens | The OmniDocBench README, then run olmOCR on 20 of your own pages. |
| 🆕 [European Commission · Code of Practice on marking and labelling AI-generated content · C2PA specification](https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content) | European Commission; C2PA · 2026 | Image & video generation in products · Digital humans, avatars & real-time video · AI governance, regulation, IP & auditability | The Code's provider section and the C2PA overview. |
| ★ 🆕 [Google PAIR · People + AI Guidebook](https://pair.withgoogle.com/guidebook/) | Google People + AI Research · 2019, updated since | AI product & UX: streaming, generative UI, trust · Data flywheels, HITL & continuous improvement · Education, tutoring & adaptive learning | Explainability + Trust, then Errors + Graceful Failure. |
| 🆕 [Microsoft · HAX Toolkit · Guidelines for Human-AI Interaction](https://www.microsoft.com/en-us/haxtoolkit/ai-guidelines/) | Amershi et al. and Microsoft · 2019, maintained | AI product & UX: streaming, generative UI, trust | Walk one of your screens through the 'when wrong' guidelines. |
| 🆕 [AG-UI protocol · MCP Apps](https://github.com/ag-ui-protocol/ag-ui) | CopilotKit; MCP maintainers · 2025–2026 | Protocols & skills: MCP, A2A · AI product & UX: streaming, generative UI, trust · Continual-learning & ephemeral software | The MCP Apps overview, then the AG-UI event list. |
| 🆕 [Promptfoo · CI/CD integration · Langfuse · Prompt management](https://www.promptfoo.dev/docs/integrations/ci-cd/) | Promptfoo; Langfuse (ClickHouse) · 2026 | Error analysis & LLM judges · Observability & tracing | The Promptfoo CI page, then Langfuse prompt management. |
| ★ 🆕 [swyx · The Rise of the AI Engineer (Latent Space)](https://www.latent.space/p/ai-engineer) | swyx · June 2023 | Choosing models: APIs, open weights & self-hosting | The 'shift right' and 'why now' sections. |
| 🆕 [Latent Space · The 2025 AI Engineer Reading List](https://www.latent.space/p/2025-papers) | swyx and Latent Space · Dec 2024 | Prompt, RAG or fine-tune? Adapting a model to your product · Vision-language apps: images, documents, video & screens · Image & video generation in products | The vision, diffusion and fine-tuning sections. |
| ★ 🆕 [Chip Huyen · Building A Generative AI Platform](https://huyenchip.com/2024/07/25/genai-platform.html) | Chip Huyen · July 2024 | Routing, caching & the gateway · Choosing models: APIs, open weights & self-hosting · Back-office, finance, sales & workflow automation · Guardrails & safety training · Observability & tracing | Steps 1–4 and the observability section. |
| ★ 🆕 [E2B Docs · Modal Sandboxes](https://e2b.dev/docs) | E2B; Modal · 2024–2026 | AI-native dev stacks & Code Mode · Agent sandboxes, code execution & permissions | Read the sandbox lifecycle and egress isolation pages. |
| 🆕 [OpenAI · Introducing HealthBench](https://openai.com/index/healthbench/) | OpenAI Health AI team · May 2025 | Healthcare, clinical & medical AI | Read the rubric design and failure categories. |
| 🆕 [Google · LearnLM developer guide](https://ai.google.dev/gemini-api/docs/learnlm) | Google DeepMind & Google · 2024–2026 | Education, tutoring & adaptive learning | Read the five learning-science principles and system-prompt patterns. |
| 🆕 [Google DeepMind · Genie 2: A large-scale foundation world model](https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/) | Google DeepMind · Dec 2024 | Playable neural worlds & AI-native games | Read the capabilities and current memory-horizon limitations. |
| ★ 🆕 [NIST · AI Risk Management Framework · EU AI Act Explorer](https://www.nist.gov/itl/ai-risk-management-framework) | NIST; Future of Life Institute · 2023–2026 | Healthcare, clinical & medical AI · Agentic commerce, wallets & autonomous orgs · AI governance, regulation, IP & auditability | Map one of your apps through NIST's Map/Measure functions and check EU risk tiers. |
| 🆕 [AlignEval: Building an App to Make Evals Easy, Fun, and Automated](https://eugeneyan.com/writing/aligneval/) | Eugene Yan · eugeneyan.com, Oct 2024 | Data flywheels, HITL & continuous improvement · Error analysis & LLM judges | Read it, then rebuild the loop as a 150-line script on your own app's outputs (see the llm-judge exercise). Pair it with his 'Evaluating the Effectiveness of LLM-Evaluators' survey for metric choices. |

### Blogs, podcasts & trackers · Blogs & newsletters

How to stay current without reading everything.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [Lilian Weng · Lil'Log](https://lilianweng.github.io/) | Lilian Weng · 2017–2026 | Deep generative models: VAE, GAN, flows & diffusion · Planning & reasoning in agents · Agent memory | The survey for the topic in front of you. |
| [Raschka · Ahead of AI (LLM research lists, architecture comparisons)](https://magazine.sebastianraschka.com/) | Sebastian Raschka · weekly | Modern block: RMSNorm, SwiGLU, GQA, MLA · Hybrid & sub-quadratic architectures · Diffusion language models · Continual learning & test-time training | The yearly paper list. |
| [Lambert · Interconnects](https://www.interconnects.ai/) | Nathan Lambert · weekly | Preference alignment: RLHF, DPO | Posts on RLVR and open recipes. |
| ★ [swyx & Alessio · Latent Space](https://www.latent.space/) | swyx & Alessio Fanelli · weekly | Context engineering · Real-time voice agents | The weekly AINews summary. |
| ★ [Simon Willison's Weblog](https://simonwillison.net/) | Simon Willison · daily | Tool use & the agent loop · Coding-agent harnesses · Prompt injection & agent security | The prompt-injection series, then follow the feed. |
| [Chip Huyen · blog](https://huyenchip.com/blog/) | Chip Huyen · 2023–2025 | Decoding, sampling & speculation · Routing, caching & the gateway · Tool use & the agent loop · Planning & reasoning in agents | Building a Generative AI Platform. |
| [Jack Clark · Import AI](https://importai.substack.com/) | Jack Clark · weekly since 2016 | Benchmarks & contamination · Guardrails & safety training | Skim weekly; read the items in your area. |
| [DeepLearning.AI · The Batch](https://www.deeplearning.ai/the-batch/) | Andrew Ng and editors · weekly | Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop | Ng's four letters on agentic design patterns. |

### Blogs, podcasts & trackers · Podcasts & talks

Long conversations and conference talks.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [AI Engineer · conference talks](https://www.youtube.com/@aiDotEngineer) | AI Engineer World's Fair and Summit speakers · 2023–2026 | Context engineering · Harness engineering · Speech-to-text (ASR) · Coding-agent harnesses · Error analysis & LLM judges | Search for the talk on the thing you are building. |
| [Dwarkesh Patel · Dwarkesh Podcast](https://www.dwarkesh.com/) | Dwarkesh Patel · 2022–2026 | Scaling laws & compute budgets · Automated research & open-ended discovery | One interview with someone whose paper you have read. |
| 🆕 [Latent Space · Claude Code (Cherny & Wu) · RAG is dead, context engineering is king (Jeff Huber)](https://www.latent.space/p/claude-code) | swyx, Alessio and guests · 2025 | Query understanding & agentic RAG · Evaluating RAG | Huber for pipeline design, Cherny for the grep argument. |

### Blogs, podcasts & trackers · Trackers, leaderboards & annual reports

Where the numbers are kept.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| [Artificial Analysis · LMArena · BenchLM](https://artificialanalysis.ai/) | Artificial Analysis · LMArena · BenchLM · live | Choosing models: APIs, open weights & self-hosting · Image & video generation in products · Benchmarks & contamination · Cost, unit economics & model lifecycle | 20 minutes a month; shortlist, never decide. |
| [Hugging Face Papers · alphaXiv](https://huggingface.co/papers) | Hugging Face · alphaXiv · daily | Benchmarks & contamination | Five minutes a day; open the paper only if it touches your work. |
| [Epoch AI · data on AI](https://epoch.ai/) | Epoch AI · live | Scaling laws & compute budgets · Benchmarks & contamination · Cost, unit economics & model lifecycle | The trends page and the benchmarking hub. |
| [State of AI Report · Stanford AI Index](https://www.stateof.ai/) | Nathan Benaich and Air Street Capital · Stanford HAI · yearly | Benchmarks & contamination | The research section of one, the technical-performance chapter of the other. |
| 🆕 [Open ASR Leaderboard · Artificial Analysis speech-to-text and Speech Arena · TTS Arena](https://artificialanalysis.ai/text-to-speech/leaderboard) | Hugging Face · Artificial Analysis · live | Speech-to-text (ASR) · Text-to-speech & voice design | Pick three candidates, then test them on your own audio. |
| 🆕 [Hugging Face · MTEB / MMTEB leaderboard](https://huggingface.co/spaces/mteb/leaderboard) | MTEB community · live | Ingestion, chunking & vector databases | Filter by your language and task; test the top five yourself. |
| 🆕 [BIRD-SQL and Spider 2.0 leaderboards](https://bird-bench.github.io/) | BIRD team (HKU) and Spider 2.0 team · live | Text-to-SQL & structured data | The top five and their dates, then the audit. |
| 🆕 [OpenRouter · monthly data recaps · Mozilla · The State of Open Source AI](https://openrouter.ai/data/october-2026) | OpenRouter; Mozilla · monthly; Sep 2026 | Choosing models: APIs, open weights & self-hosting · Cost, unit economics & model lifecycle | The latest monthly recap, then the Mozilla report's token-vs-revenue section. |

