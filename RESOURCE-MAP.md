# AI Atlas

**A map, not a plan.** Large language models sit inside language models, inside deep learning, inside machine learning. LLM applications are built on top: the five-rung engineering ladder (prompt → context → harness → loop → graph) and thirteen segmented application pools across four horizons — the core stack (model call, RAG, agents, voice, vision/audio/3D/avatars, product/UX), autonomous agent apps (coding/app builders/SRE, computer/browser/personal OS, research & multi-agent simulations), real-world verticals (enterprise ops, healthcare/legal/education/cybersecurity, data science/bio/formal verification), and emerging 2027+ applications (robotics & XR, playable neural worlds, agentic economies, continual/ephemeral software). Evaluation, safety, governance/privacy and operations cut across everything. Each topic lists its load-bearing papers, its state in November 2026, and the exact lecture, chapter or post that teaches it. The visual version — nested map, source lens, paper timeline with lineages, course catalogue by university, the library by shelf, coverage matrix — is [index.html](index.html).

> Version v4.5.0 · Checked 26 November 2026: 131 topics, 717 papers, 367 courses across 36 universities & leading AI platforms, 135 books, playbooks, guides, repo & paper tutorials (82 free to read online) and 153 videos, open courses, essays and feeds. Every arXiv id was verified against its title, and every link was fetched (a few publisher pages refuse automated checks). Regenerate with `python3 src/build_map.py`.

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
  - **[Stanford CS205L](https://web.stanford.edu/class/cs205l/)** · Linear systems, least squares and SVD units — Numerics view of the linear algebra ML uses
  - **[MIT 18.S096](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/)** · Jacobians, vectorisation and Kronecker-product lectures — The matrix calculus papers assume you know
  - **[Berkeley EECS 127/227A](https://eecs127.github.io/)** · Linear-algebra review, SVD and low-rank approximation lectures — The matrix tools every ML method uses
  - **[Princeton COS 302](https://www.cs.princeton.edu/courses/archive/fall26/cos302/)** · Linear-algebra weeks · vector spaces, eigenvectors, SVD — Short recorded videos, MML-aligned
  - **[UT Austin CS 391L](https://utcs-ml-course.github.io/)** · Linear algebra review, least squares and matrix completion — Linear algebra from a numerical-methods researcher
  - **[EPFL CS-439](https://github.com/epfml/OptML_course)** · Primal–dual certificates, duality and quasi-Newton methods — Rigorous mathematical framing of training
  - **[TUM IN2228](https://cvg.cit.tum.de/teaching/online/mvg)** · Lie groups, SVD and projective geometry — Applied geometry and linear algebra in 3D
  - **[Imperial COMP70015](https://www.imperial.ac.uk/computing/current-students/courses/70015/)** · Multivariate calculus, eigendecomposition, PCA and SVD — Direct home of the Mathematics for Machine Learning book
- *Books*
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 2–5 · linear algebra, analytic geometry, decompositions, vector calculus — Exactly the linear algebra and calculus ML uses
  - **[Strang · Linear Algebra](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html)** · Ch. 1–7 · vectors to eigenvalues and the SVD — The standard first course, by its best-known teacher
  - **[Linear Algebra Done Right](https://linear.axler.net/)** · Ch. 1–3, 5–7 · vector spaces, linear maps, eigenvalues, inner products, SVD — The proofs behind what Strang shows by example
  - **[Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/)** · Ch. 2 · mathematical preliminaries — Linear algebra and gradients in 30 pages
  - **[Goodfellow · Deep Learning](https://www.deeplearningbook.org/)** · Ch. 2 · linear algebra — A 20-page review aimed at deep learning
  - **[Why Machines Learn](https://anilananthaswamy.com/why-machines-learn)** · Vectors and matrices chapters — Linear algebra with a reason to care
  - **[Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles)** · 21 broadcasting and indexing puzzles — Fluency with tensor shapes, strides and vectorised maths
- *Videos & visual guides*
  - **[3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks)** · [Essence of Linear Algebra · Essence of Calculus](https://www.3blue1brown.com/topics/linear-algebra) — The pictures, before any symbol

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
  - **[Stanford EE278](https://web.stanford.edu/class/ee278/)** · Hypothesis testing, ERM, MMSE estimation — Probability and inference prerequisite for ML
  - **[Princeton COS 302](https://www.cs.princeton.edu/courses/archive/fall26/cos302/)** · Probability weeks · distributions, Gaussians, Monte Carlo, information theory — Probability chosen for ML
  - **[Caltech CS/CNS/EE/IDS 165](https://www.cms.caltech.edu/academics/courses/cscnseeids-165)** · Detection, estimation, Cramér-Rao and Rao-Blackwell lectures — Statistical inference for ML researchers
  - **[ETH 261-5110](https://odi.inf.ethz.ch/teaching/optimization-for-data-science/)** · Convex-optimisation theory lectures — The math behind SGD analysis
  - **[Imperial COMP70015](https://www.imperial.ac.uk/computing/current-students/courses/70015/)** · Probability, MLE/MAP, Monte Carlo and concentration bounds — Statistical prerequisites before ML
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
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · makemore part 1 — Negative log-likelihood on a bigram model
  - **[colah's blog](https://colah.github.io/)** · [Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/) — Entropy, cross-entropy and KL as pictures
  - **[StatQuest](https://statquest.org/video-index/)** · Statistics fundamentals playlist · likelihood, p-values, distributions — The slowest, clearest statistics on video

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
  - **[Stanford CS229M/STATS214](https://web.stanford.edu/class/stats214/)** · Uniform convergence and generalisation bounds — Rigorous learning theory with open lecture notes
  - **[MIT 6.7910](https://poggio-lab.mit.edu/9-520)** · Statistical learning theory, overparameterisation and implicit regularisation — Why big models generalise, from the theory side
  - **[CMU 10-715](https://www.cs.cmu.edu/~nihars/teaching/10715Fa25.html)** · Learning theory lectures (Shalev-Shwartz & Ben-David) — PAC learning with full proofs
  - **[Berkeley CS C281A/Stat C241A](https://people.eecs.berkeley.edu/~brecht/cs281a/)** · Decision theory and perceptron lectures (PPA chapters 2–3) — Learning theory tied to decisions
  - **[Princeton COS 511](https://www.cs.princeton.edu/courses/archive/spring26/cos511/)** · Statistical learning theory and generalisation — PAC learning and VC theory
  - **[Harvard Stat 195](https://qrd.college.harvard.edu/directory/stat-195)** · No-free-lunch, curse of dimensionality, benign overfitting — Theory a practitioner can use
  - **[Michigan EECS 598 (W24)](https://ece.engin.umich.edu/wp-content/uploads/2023/10/EECS_598_ML_Theory.pdf)** · Generalisation theory: Rademacher, VC, margins, covering numbers — Learning theory with full proofs
  - **[ETH 252-0535](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2024W&ansicht=ALLE&lerneinheitId=181977&lang=en)** · Computational learning theory lectures — Generalisation framed rigorously
  - **[ETH GML](http://sml.inf.ethz.ch/gml25/syllabus.html)** · Concentration, Rademacher and VC lectures — Modern statistical learning theory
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
  - **[Stanford CS329D](https://thashim.github.io/cs329D/)** · Covariate and label shift; domain adaptation — The theory behind out-of-distribution failure
  - **[Stanford STATS315A](https://web.stanford.edu/class/stats315a/)** · Cross-validation, calibration and conformal prediction — Rigorous evaluation of predictors
  - **[MIT 6.7900](https://gradml.mit.edu/)** · Generalisation and model-selection lectures — Rigorous treatment of overfitting and validation
  - **[Berkeley Data C102](https://data102.org/fa26/)** · Overparameterisation and double-descent lectures — Modern generalisation in a stats course
  - **[Berkeley CS C281A/Stat C241A](https://people.eecs.berkeley.edu/~brecht/cs281a/)** · Generalisation, train-test splits and benchmark lectures — A sceptical take on how ML results are validated
  - **[Harvard Stat 195](https://qrd.college.harvard.edu/directory/stat-195)** · Cross-validation, shrinkage, implicit regularisation and interpolation — Statistical view of why models generalise
  - **[Caltech CS/CNS/EE 155](https://sites.google.com/view/cs155machinelearningdatam/home)** · Overfitting, regularisation and model-selection lectures — Foundations stated for practitioners
  - **[UW CSE 446/546](https://courses.cs.washington.edu/courses/cse446/26au/)** · Bias-variance, cross-validation and bootstrap lectures — Model selection treated with care
  - **[Toronto CSC311](https://www.cs.toronto.edu/~rahulgk/courses/csc311_f22/index.html)** · Decision trees and bias-variance lecture — Bias-variance met early
  - **[ETH GML](http://sml.inf.ethz.ch/gml25/syllabus.html)** · Double-descent and kernel-regression lectures — Theory meets overparameterisation
  - **[Cambridge R252](https://www.cl.cam.ac.uk/teaching/2526/R252/)** · PAC-Bayes and information-theoretic bounds — Generalisation for SGD
  - **[Oxford ML](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ml/)** · Regularisation and cross-validation lectures — Generalisation taught early
  - **[Columbia COMS 4771](https://www.cs.columbia.edu/~djhsu/coms4771-f25/)** · Prediction theory, calibration and bias lectures — Evaluation from a learning theorist
  - **[Georgia Tech CS 4641/7641](https://mahdi-roozbahani.github.io/CS46417641-fall2026/)** · Cross-validation, regularisation and evaluation — Practical discipline for comparing models
  - **[EPFL CS-433](https://github.com/epfml/ML_course)** · Cross-validation and bias–variance trade-off — Foundational ML methodology
  - **[Imperial COMP70050](https://www.imperial.ac.uk/computing/current-students/courses/70050/)** · Cross-validation, confidence intervals and significance testing — Rigorous model comparison
  - **[Tsinghua ML](https://github.com/THUDM/Tsinghua-ML-Course)** · Model selection, regularisation and evaluation — Core ML theory and homework
  - **[NUS CS3244](https://knmnyn.github.io/cs3244-2210/)** · PAC intuition, bias–variance and regularisation — Strong emphasis on generalisation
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
  - **[Berkeley Data 100](https://ds100.org/fa26/)** · Linear and logistic regression lectures — Regression from the data-science side
  - **[Berkeley EECS 127/227A](https://eecs127.github.io/)** · Least squares, ridge, Lasso and SVM lectures — Linear models seen as optimisation problems
  - **[Princeton COS 324](https://princeton-cos324.github.io/)** · Linear regression and classification lectures — Clean math-first start
  - **[NYU CSCI-GA 2565](https://nyu-cs2565.github.io/2024-fall)** · GD/SGD, loss functions, lasso and regularisation lectures — Risk minimisation made explicit
  - **[UT Austin CS 391L](https://utcs-ml-course.github.io/)** · Regression and classification (perceptron, SVM) lectures — Linear models with optimisation
  - **[UW CSE 446/546](https://courses.cs.washington.edu/courses/cse446/26au/)** · Linear regression, lasso and logistic regression lectures — Each model derived from maximum likelihood
  - **[Toronto CSC311](https://www.cs.toronto.edu/~rahulgk/courses/csc311_f22/index.html)** · Linear models I–III lectures — Three lectures on one model family, done carefully
  - **[ETH 252-0220](https://las.inf.ethz.ch/teaching/introml-s26)** · Regression and classification lectures — Rigorous but accessible
  - **[Oxford ML](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ml/)** · Linear regression and classification lectures — MLE, MAP and Bayesian views side by side
  - **[Columbia COMS 4771](https://www.cs.columbia.edu/~djhsu/coms4771-f25/)** · Linear and logistic regression, linear classification lectures — Linear models from first principles
  - **[EPFL CS-433](https://github.com/epfml/ML_course)** · Linear, Ridge and logistic regression with from-scratch labs — Clear derivations paired with NumPy implementations
- *Books*
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Ch. 3–4 & 6 · Linear, logistic & shrinkage — Clear applied treatment
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 10–12 · Logistic, linear & GLMs — Probabilistic view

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
  - **[MIT 6.7910](https://poggio-lab.mit.edu/9-520)** · Random features, NTK and RKHS lectures — Kernels as the lens on infinite-width nets
  - **[CMU 10-715](https://www.cs.cmu.edu/~nihars/teaching/10715Fa25.html)** · SVM and kernel-method lectures — Kernels at PhD depth
  - **[NYU CSCI-GA 2565](https://nyu-cs2565.github.io/2024-fall)** · SVM, subgradient, duality and kernel lectures — SVMs derived properly
  - **[UW CSE 446/546](https://courses.cs.washington.edu/courses/cse446/26au/)** · Kernel methods lecture — Kernels after linear models, as a natural step
  - **[Toronto STA414/2104](https://duvenaud.github.io/sta414/)** · Kernel methods and Gaussian processes lecture — GPs in a probabilistic course
  - **[ETH 252-0220](https://las.inf.ethz.ch/teaching/introml-s26)** · Kernel-trick lectures — Kernels as feature maps
  - **[UCL COMP0083](https://www.gatsby.ucl.ac.uk/~gretton/coursefiles/rkhscourse.html)** · Lectures 1–5 · RKHS, kernel algorithms, MMD — From the author of MMD and HSIC
  - **[Cambridge MLBI](https://www.cl.cam.ac.uk/teaching/2526/MLBayInfer/)** · SVM and kernel-trick lectures — With the dual derived
  - **[Oxford ML](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ml/)** · SVM and kernel lectures — The classical margin story
  - **[Columbia COMS 4771](https://www.cs.columbia.edu/~djhsu/coms4771-f25/)** · Features and kernels lecture — Kernels as feature maps
  - **[UIUC CS 446/ECE 449](https://courses.grainger.illinois.edu/cs446/sp2026/index.html)** · SVM and kernel lectures — Classical core before deep learning
  - **[EPFL CS-433](https://github.com/epfml/ML_course)** · SVMs and kernel methods lectures — Classical theory before deep nets
  - **[TUM IN2064](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2026-27/machine-learning/)** · SVMs and kernel methods — Clean derivation of margin-based classifiers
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
  - **[Stanford STATS315A](https://web.stanford.edu/class/stats315a/)** · Linear models, trees and forests — The supervised learning core
  - **[MIT 6.034](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/)** · Learning lectures · nearest neighbours, ID trees, SVMs, boosting — Classical learners explained memorably
  - **[MIT 6.7900](https://gradml.mit.edu/)** · Core lectures · supervised models from a probabilistic view — The graduate-level grounding under every later course
  - **[Harvard CS 1810](https://harvard-ml-courses.github.io/cs181-web/)** · Supervised learning, boosting, SVM and kernel lectures — A complete classical-ML core
  - **[NYU CSCI-GA 2565](https://nyu-cs2565.github.io/2024-fall)** · Trees, bagging, random forests and boosting lectures — Ensembles as function fitting
  - **[Caltech CS/CNS/EE 155](https://sites.google.com/view/cs155machinelearningdatam/home)** · Decision trees, boosting and ensemble lectures — Practical model choice
  - **[ETH 252-0535](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2024W&ansicht=ALLE&lerneinheitId=181977&lang=en)** · Bagging, boosting and max-margin lectures — Classical methods in depth
  - **[UCL COMP0088](https://www.ucl.ac.uk/module-catalogue/modules/introduction-to-machine-learning-COMP0088)** · Supervised-learning and neural-network weeks — Theory and practice for MSc students
  - **[Columbia COMS 4771](https://www.cs.columbia.edu/~djhsu/coms4771-f25/)** · Decision trees and boosting lectures — Trees and boosting as statistical methods
  - **[Georgia Tech CS 4641/7641](https://mahdi-roozbahani.github.io/CS46417641-fall2026/)** · Decision trees, ensembles, SVMs and supervised pipelines — Broad algorithmic survey with real-world project rubric
  - **[Imperial COMP70050](https://www.imperial.ac.uk/computing/current-students/courses/70050/)** · kNN, decision trees, supervised pipelines and clustering — Clean MSc ML foundation
  - **[Tsinghua ML](https://github.com/THUDM/Tsinghua-ML-Course)** · Supervised learning, ensembles and lab exercises — Tsinghua's foundational ML materials
  - **[NUS CS3244](https://knmnyn.github.io/cs3244-2210/)** · Decision trees, linear models, SVMs and ensembles — Structured Asian flagship undergrad ML syllabus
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
- *Videos & visual guides*
  - **[StatQuest](https://statquest.org/video-index/)** · Regression, trees, random forests, gradient boosting and XGBoost videos — Each algorithm worked by hand
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · ML Specialization · courses 1–2 — Regression, classification and trees for beginners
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
  - **[Stanford CS281](https://stanfordaiethics.github.io/)** · Explainability · LIME, SHAP, saliency maps — Hands-on explanation methods
  - **[Berkeley Data 100](https://ds100.org/fa26/)** · Feature engineering and data-cleaning lectures — Where most real ML work happens
  - **[Caltech EE/CS 181](https://www.cms.caltech.edu/academics/courses/eecmscnscsids-181)** · Data sourcing, annotation and curation lectures — Datasets treated as part of the model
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

- *University courses*
  - **[Stanford CS246](https://web.stanford.edu/class/cs246/)** · Clustering and dimensionality reduction lectures — At-scale versions of the classics
  - **[NYU CSCI-GA 2565](https://nyu-cs2565.github.io/2024-fall)** · k-means, GMMs, EM/ELBO and VAE lecture — EM leading into VAEs
  - **[UT Austin CS 391L](https://utcs-ml-course.github.io/)** · Clustering and graph-analysis lectures — Spectral and graph clustering
  - **[Toronto CSC311](https://www.cs.toronto.edu/~rahulgk/courses/csc311_f22/index.html)** · k-means and EM lecture — Clustering as latent-variable inference
  - **[ETH 252-0535](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2024W&ansicht=ALLE&lerneinheitId=181977&lang=en)** · Clustering and mixture-model lectures — Buhmann's home turf
  - **[UCL COMP0086/0085](http://www.gatsby.ucl.ac.uk/teaching/courses/ml1/)** · Latent-variable models and EM lectures — Mixtures and chains from first principles
  - **[Cambridge 4F13](https://mlg.eng.cam.ac.uk/teaching/4f13/2526/)** · Mixture models, EM and LDA lectures — Document models as worked examples
  - **[Georgia Tech CS 4641/7641](https://mahdi-roozbahani.github.io/CS46417641-fall2026/)** · k-means, GMMs, EM and dimensionality reduction — Unsupervised foundations alongside PCA
  - **[TUM IN2064](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2026-27/machine-learning/)** · Gaussian mixtures and EM algorithm — Latent-variable clustering foundations
- *Books*
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 9 · Mixture models and EM — The clearest derivation of EM
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 21 · Clustering — K-means, hierarchical, GMMs
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Ch. 14 · Unsupervised learning — Statistical perspective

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
  - **[Berkeley Data 100](https://ds100.org/fa26/)** · PCA and clustering lectures — Unsupervised tools with hands-on notebooks
  - **[Princeton COS 324](https://princeton-cos324.github.io/)** · Clustering and PCA lectures — Unsupervised learning basics
  - **[Caltech CS/CNS/EE 155](https://sites.google.com/view/cs155machinelearningdatam/home)** · Matrix factorisation and latent-factor lectures — Recommender-style latent factors
  - **[UW CSE 446/546](https://courses.cs.washington.edu/courses/cse446/26au/)** · PCA, SVD and autoencoder lectures — Unsupervised learning in linear-algebra terms
  - **[Toronto CSC311](https://www.cs.toronto.edu/~rahulgk/courses/csc311_f22/index.html)** · PCA and matrix completion lecture — PCA tied to recommender systems
  - **[UCL COMP0088](https://www.ucl.ac.uk/module-catalogue/modules/introduction-to-machine-learning-COMP0088)** · k-means, PCA and embeddings weeks — Unsupervised learning to representations
- *Books*
  - **[Maths for ML](https://mml-book.github.io/)** · Ch. 10 · Dimensionality reduction with PCA — Clean geometric derivation
  - **[Murphy · PML 1](https://probml.github.io/pml-book/book1.html)** · Ch. 20 · Dimensionality reduction — PCA, factor analysis, t-SNE, UMAP
  - **[ISLR / ISLP](https://www.statlearning.com/)** · Ch. 12 · Unsupervised learning & PCA — Applied intuition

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

- *University courses*
  - **[Stanford CS238/AA228](https://aa228.stanford.edu/)** · Bayesian networks and influence diagrams — Probabilistic reasoning for decisions
  - **[Stanford CS228](https://ermongroup.github.io/cs228/)** · Full course · representation, inference, learning — Standard PGM course with widely used open notes
  - **[MIT 6.4110](https://airr.mit.edu/spring26)** · Probabilistic graphical models and inference — Structured probabilistic reasoning
  - **[MIT 6.7900](https://gradml.mit.edu/)** · Probabilistic modelling and inference lectures — MIT's grad ML is taught through probability
  - **[CMU 10-708](https://andrejristeski.github.io/10708S26/)** · Directed/undirected models, variational inference and MCMC lectures — The standard graduate treatment of probabilistic inference
  - **[Berkeley Data C102](https://data102.org/fa26/)** · Bayesian modelling, sampling and predictive-check lectures — Bayesian workflow at undergraduate level
  - **[Harvard CS 1810](https://harvard-ml-courses.github.io/cs181-web/)** · Maximum likelihood, graphical models and HMMs — Probabilistic modelling taught alongside the models
  - **[Caltech CS/CNS/EE/IDS 165](https://www.cms.caltech.edu/academics/courses/cscnseeids-165)** · Probabilistic models and variational inference lectures — VI with the statistics behind it
  - **[Toronto STA414/2104](https://duvenaud.github.io/sta414/)** · Graphical models, message passing, MCMC and VI lectures — Inference taught as one toolkit
  - **[ETH 252-0220](https://las.inf.ethz.ch/teaching/introml-s26)** · Probabilistic modelling and GMM lectures — The bridge to PAI
  - **[ETH 263-5210](https://las.inf.ethz.ch/teaching/pai-f25)** · Bayesian regression, GP and variational-inference lectures — Uncertainty done carefully
  - **[UCL COMP0086/0085](http://www.gatsby.ucl.ac.uk/teaching/courses/ml1/)** · Graphical models, variational inference and EP lectures — Sahani's inference lectures are the reference
  - **[Cambridge MLBI](https://www.cl.cam.ac.uk/teaching/2526/MLBayInfer/)** · Bayesian inference, GP and Bayesian-network lectures — A compact Bayesian core
  - **[Cambridge 4F13](https://mlg.eng.cam.ac.uk/teaching/4f13/2526/)** · Gaussian-process and Bayesian regression lectures — GPs from the group that champions them
  - **[Oxford UDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/UDL/)** · Bayesian modelling and variational inference lectures — Epistemic vs aleatoric uncertainty, done properly
  - **[TUM IN2064](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2026-27/machine-learning/)** · Probabilistic inference, Bayesian regression and graphical models — Mathematical core of TUM's ML track
  - **[Imperial COMP70015](https://www.imperial.ac.uk/computing/current-students/courses/70015/)** · Multivariate Gaussians and Bayesian linear regression — Bayesian inference built from first principles
  - **[Edinburgh PML](https://opencourse.inf.ed.ac.uk/PML)** · Graphical models, exact inference, MCMC and variational inference — First-principles probabilistic modelling
  - **[KAIST CS576/AI602](https://github.com/sjhwang82/AdvancedML)** · Bayesian neural nets, uncertainty, MCMC and neural processes — Strong uncertainty block rarely found in DL courses
  - **[KAIST CS475](https://github.com/uilab-kaist/cs475-mlnlp-fall-2023)** · Bayesian inference and nonparametric models on language — Topic modelling and Bayesian text analysis
- *Books*
  - **[Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/)** · Ch. 8 & 10–11 · Graphical models, VI & sampling — Bishop's gold standard
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Part II · Inference (VI, MCMC, HMC) — Modern probabilistic inference
  - **[MacKay · ITILA](http://www.inference.org.uk/mackay/itila/)** · Part IV · Monte Carlo & variational methods — Deep intuition
  - **[Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/)** · Ch. 3 · Bayesian networks and probabilistic graphical reasoning — Where Pearl's graphical models came from and what they represent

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
  - **[Stanford CS238/AA228](https://aa228.stanford.edu/)** · MDPs, dynamic programming and reinforcement learning — Planning-first view of RL
  - **[MIT 6.7920](https://web.mit.edu/6.7920/www/schedule.html)** · Part 1 · dynamic programming, MDPs, value and policy iteration — The math foundation under every RL method
  - **[Princeton COS 324](https://princeton-cos324.github.io/)** · MDPs, planning and reinforcement learning — RL inside a first ML course
  - **[Princeton COS 435](https://www.cs.princeton.edu/courses/archive/spring26/cos435/)** · Fundamentals · MDPs, value functions, TD learning — Core RL for undergraduates
  - **[Princeton ECE 524](https://sites.google.com/view/cjin/teaching/ece524)** · Tabular MDPs, planning and value iteration — Theory-first RL foundations
  - **[Harvard CS 1810](https://harvard-ml-courses.github.io/cs181-web/)** · Reinforcement learning unit — MDPs as the last block of a first ML course
  - **[Harvard CS 1840](https://harvard-cs-1840.github.io/2026/)** · Tabular planning · MDPs, Bellman equations, value and policy iteration — Clean undergraduate foundations
  - **[Cornell CS 4789/5789](https://wensun.github.io/CS4789_spring_2025.html)** · MDP, policy evaluation, value and policy iteration lectures — Fundamentals stated cleanly
  - **[Cornell CS 6789](https://wensun.github.io/CS6789_fall_2024.html)** · MDP, generative-model and linear-function lectures — Sample complexity made precise
  - **[UT Austin CS 394R](https://www.cs.utexas.edu/~pstone/Courses/394Rspring24/)** · Sutton & Barto chapters 1–13 with weekly exercises — The textbook taught in order
  - **[Caltech CS/CDS/IDS 185](https://www.cms.caltech.edu/academics/courses/cscdsids-185)** · Reinforcement-learning foundations block — RL theory tied to LLM training and robotics
  - **[ETH 263-5210](https://las.inf.ethz.ch/teaching/pai-f25)** · MDP lectures — From planning to learning
  - **[Cambridge L171](https://www.cl.cam.ac.uk/teaching/2526/L171/)** · Sessions 1–2 · MDPs, TD, Q-learning — Compact foundations
  - **[UIUC CS 542](https://nanjiang.cs.illinois.edu/cs542/)** · MDP, Bellman, value/policy iteration and LP lectures — Fundamentals with sample-complexity proofs
  - **[EPFL EE-568](https://edu.epfl.ch/coursebook/en/reinforcement-learning-EE-568)** · MDPs, dynamic programming and linear programming — Optimisation-first view of RL
  - **[Imperial COMP70028](https://www.imperial.ac.uk/computing/current-students/courses/70028/)** · MDPs, dynamic programming and temporal-difference learning — Grounded tabular roots
  - **[NUS CS4246](https://nusmods.com/courses/CS4246)** · MDPs, POMDPs, value/policy iteration and planning — Strong planning-under-uncertainty foundation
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
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · Deep RL Course — Hands-on RL
  - **[Spinning Up in Deep RL](https://spinningup.openai.com/)** · Introduction to RL parts 1–3 · the PPO page — Policy gradients derived in three pages, then PPO as code
  - **[ARENA](https://github.com/callummcdougall/ARENA_3.0)** · Chapter 2 · DQN and PPO — RL implemented, not just read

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
  - **[Stanford CS361/AA222](https://aa222.stanford.edu/)** · Surrogate models and probabilistic surrogate optimisation — Gaussian-process Bayesian optimisation
  - **[MIT 6.7920](https://web.mit.edu/6.7920/www/schedule.html)** · Bandits and stochastic approximation — Exploration from first principles
  - **[CMU 10-715](https://www.cs.cmu.edu/~nihars/teaching/10715Fa25.html)** · Multi-armed bandits and RL lectures — Bandits from a theory angle
  - **[Berkeley Data C102](https://data102.org/fa26/)** · Online decision-making lectures: bandits, regret, MCTS, Bayesian optimisation — Bandits taught as a decision problem
  - **[Berkeley CS C281A/Stat C241A](https://people.eecs.berkeley.edu/~brecht/cs281a/)** · Online learning, bandits and RL lectures — From A/B tests to bandits to RL in one line
  - **[Princeton COS 435](https://www.cs.princeton.edu/courses/archive/spring26/cos435/)** · Exploration lectures — Bandit-style exploration
  - **[Harvard CS 1840](https://harvard-cs-1840.github.io/2026/)** · Exploration · bandits, UCB, contextual bandits — Exploration before deep RL
  - **[Harvard CS 2824](https://harvard-cs2824-s26.github.io/2026/)** · Bandits, linear bandits and tabular exploration — Provably efficient exploration
  - **[Cornell CS 6789](https://wensun.github.io/CS6789_fall_2024.html)** · Bandits, UCBVI and contextual/linear bandit lectures — Exploration with proofs
  - **[Michigan EECS 598 (W24)](https://ece.engin.umich.edu/wp-content/uploads/2023/10/EECS_598_ML_Theory.pdf)** · Online learning and bandits block — Regret bounds to close
  - **[Caltech CS/CDS/IDS 185](https://www.cms.caltech.edu/academics/courses/cscdsids-185)** · Multi-armed bandits block — Exploration with proofs and code
  - **[UIUC CS 542](https://nanjiang.cs.illinois.edu/cs542/)** · Rmax, Bellman rank, OLIVE and UCB-LSVI lectures — Exploration theory in depth
- *Books*
  - **[Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html)** · Ch. 2 · Multi-armed bandits — Essential starting point
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 34 · Bandits & Bayesian optimization — Unified modern view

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
  - **[MIT 6.7930](https://mlhcmit.github.io/)** · Causal inference I–III · potential outcomes, IPW, treatment policies — Causality taught on real clinical questions
  - **[CMU 10-708](https://andrejristeski.github.io/10708S26/)** · Causality lectures — Causal inference inside a PGM course
  - **[Princeton COS 534](https://www.cs.princeton.edu/courses/archive/spring26/cos534/)** · Causal inference and fairness — Why fairness needs causal models
  - **[Harvard Stat 195](https://qrd.college.harvard.edu/directory/stat-195)** · Causal inference using machine learning — Where prediction meets causal questions
  - **[UCL COMP0083](https://www.gatsby.ucl.ac.uk/~gretton/coursefiles/rkhscourse.html)** · Lecture 10 · treatment effects and IV regression with kernels — Kernel methods for causal questions
  - **[Edinburgh MCI](https://opencourse.inf.ed.ac.uk/MCI)** · Potential Outcomes and Structural Causal Models in one course — Practical causal estimation beyond correlation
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
  - **[Stanford EE278](https://web.stanford.edu/class/ee278/)** · Random processes, Kalman and Wiener filtering — State-space estimation foundations
  - **[TUM IN2323](https://www.cs.cit.tum.de/en/daml/lehre/sommersemester-2026/machine-learning-for-graphs-and-sequential-data/)** · Sequential data and temporal point processes — Continuous-time sequence modelling alongside graphs
- *Books*
  - **[Murphy · PML 2](https://probml.github.io/pml-book/book2.html)** · Ch. 8–9 · State-space models & HMMs/Kalman — Probabilistic temporal models
  - **[Géron · Hands-On ML](https://github.com/ageron/handson-mlp)** · Time-series forecasting chapters — Practical backtesting
  - **[Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/)** · Time-ordered validation notes — Avoiding temporal leakage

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
  - **[MIT 18.S096](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/)** · Forward- and reverse-mode differentiation lectures — What backprop is, stated as linear algebra
  - **[UT Austin CS 394D](https://ut.philkr.net/deeplearning/)** · Gradients, computational graphs and SGD lectures with PyTorch — Every idea paired with code
  - **[UW CSE 493G1/599G1](https://courses.cs.washington.edu/courses/cse493g1/26sp/)** · Neural nets and backprop lectures with assignments — Backprop built by hand first
  - **[Imperial COMP70050](https://www.imperial.ac.uk/computing/current-students/courses/70050/)** · MLPs, backprop, SGD and regularisation — Introductory neural network core
  - **[Edinburgh MLP](https://opencourse.inf.ed.ac.uk/MLP)** · From-scratch NumPy backprop and layer implementation — Forces real understanding before PyTorch
  - **[Tsinghua Deep Learning](https://openpsi-project.github.io/DeepLearning2025/)** · From-scratch backpropagation coding project — Hands-on fundamentals from Tsinghua IIIS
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
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Ep. 1 · micrograd — Autograd built from a scalar up
  - **[3Blue1Brown](https://www.3blue1brown.com/topics/neural-networks)** · Neural networks ch. 3–4 — The picture of backprop
  - **[colah's blog](https://colah.github.io/)** · [Calculus on Computational Graphs: Backpropagation](https://colah.github.io/posts/2015-08-Backprop/) — Why reverse mode is the cheap direction
  - **[StatQuest](https://statquest.org/video-index/)** · Neural networks series · backpropagation step by step — Backprop with real numbers
- *Open courses & repos*
  - **[Ng specializations](https://www.deeplearning.ai/courses/machine-learning-specialization/)** · Deep Learning Specialization · course 1 — A network and its gradients in NumPy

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
  - **[Stanford CS205L](https://web.stanford.edu/class/cs205l/)** · Descent and momentum methods; computing derivatives — Optimisation from a scientific-computing angle
  - **[Stanford CS361/AA222](https://aa222.stanford.edu/)** · Local descent, first- and second-order methods — Algorithmic tour of optimisation from the course textbook
  - **[Berkeley EECS 127/227A](https://eecs127.github.io/)** · Convexity, descent methods, SGD and duality lectures — Optimisation theory with ML examples
  - **[Princeton COS 302](https://www.cs.princeton.edu/courses/archive/fall26/cos302/)** · Optimisation weeks · gradients, SGD, autodiff, convexity — From derivatives to SGD
  - **[Princeton COS 511](https://www.cs.princeton.edu/courses/archive/spring26/cos511/)** · Online learning and convex/non-convex optimisation — From the author of the online-convex-optimisation text
  - **[Princeton ECE 539](https://sites.google.com/view/cjin/teaching/ece539cos512)** · Whole course · GD, acceleration, SGD, adaptive methods — Convergence proofs for the optimisers you use
  - **[Harvard CS 2281R](https://shamulent.github.io/CS_2281_2024.html)** · Optimisation lecture (Kakade, Morwani, Vyas) — Optimisers taught by the SOAP authors
  - **[Cornell CS 6787](https://www.cs.cornell.edu/courses/cs6787/2026sp/)** · SGD, momentum, step size and adaptive-method lectures — Optimisation from the systems side
  - **[Caltech EE/CS 181](https://www.cms.caltech.edu/academics/courses/eecmscnscsids-181)** · SGD and Adam lectures — Optimisers in practice
  - **[Toronto CSC2541 (W21)](https://www.cs.toronto.edu/~rgrosse/courses/csc2541_2021/)** · Second-order, adaptive-gradient and normalisation lectures — Why Adam and normalisation help
  - **[ETH 261-5110](https://odi.inf.ethz.ch/teaching/optimization-for-data-science/)** · First-order and non-convex optimisation lectures — Proof-based, with rates
  - **[ETH 263-3210](https://www.vorlesungen.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2023W&ansicht=KATALOGDATEN&lerneinheitId=172437&lang=en)** · Training lectures — Gradient-based learning in depth
  - **[Cambridge DNN](https://www.cl.cam.ac.uk/teaching/2526/DNN/)** · Week 2 · SGD and Adam — Optimisation as a core topic
  - **[EPFL CS-439](https://github.com/epfml/OptML_course)** · Gradient, SGD, proximal, acceleration and non-convex methods — The optimisation machinery behind large-scale ML
  - **[Edinburgh MLP](https://opencourse.inf.ed.ac.uk/MLP)** · Experimental design, regularisation and deep training — Focuses on rigorous ML experimentation
  - **[NUS CS5242](https://nusmods.com/courses/CS5242)** · Backprop, optimisation and regularisation — Training deep networks reliably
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
  - **[Stanford CS229M/STATS214](https://web.stanford.edu/class/stats214/)** · Non-convex optimisation, NTK, implicit regularisation — Deep learning theory block
  - **[MIT 6.7910](https://poggio-lab.mit.edu/9-520)** · Deep-learning approximation theory and compositional sparsity — Poggio's account of why depth helps
  - **[Princeton COS 511](https://www.cs.princeton.edu/courses/archive/spring26/cos511/)** · Introduction to the theory of deep learning — Where classical theory meets deep nets
  - **[Princeton ECE 539](https://sites.google.com/view/cjin/teaching/ece539cos512)** · Non-convex optimisation and escaping saddle points — Why gradient methods work on deep nets
  - **[Michigan EECS 598 (W24)](https://ece.engin.umich.edu/wp-content/uploads/2023/10/EECS_598_ML_Theory.pdf)** · Deep-learning theory papers — Taught by a deep-learning theorist
  - **[Caltech CS/CNS/EE/IDS 165](https://www.cms.caltech.edu/academics/courses/cscnseeids-165)** · Non-convex optimisation, representation and generalisation lectures — Asks how relevant theory is in deep learning
  - **[Toronto CSC2541 (W21)](https://www.cs.toronto.edu/~rgrosse/courses/csc2541_2021/)** · Infinite limits and overparameterisation lecture — NTK-era theory explained by an optimiser researcher
  - **[ETH 263-3210](https://www.vorlesungen.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2023W&ansicht=KATALOGDATEN&lerneinheitId=172437&lang=en)** · Mathematical-foundations lectures — Why the methods work, not just how
  - **[UCL COMP0090](https://github.com/YipengHu/COMP0090)** · Generalisation vs memorisation activity — Random labels and capacity, run yourself
  - **[Cambridge DNN](https://www.cl.cam.ac.uk/teaching/2526/DNN/)** · Week 1 · generalisation and approximation — Theory framing from Huszár
  - **[Cambridge R252](https://www.cl.cam.ac.uk/teaching/2526/R252/)** · Double descent, implicit bias and NTK sessions — Modern DL theory via papers
  - **[Columbia COMS 6998-7 (S25)](https://www.cs.columbia.edu/~djhsu/coms6998-s25/)** · Expressivity, associative memory and learning-theory sessions — What Transformers can and cannot represent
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
  - **[Cornell CS 4782/5782](https://www.cs.cornell.edu/courses/cs4782)** · MLP, CNN and RNN notes — Architectures with clear written notes
  - **[UT Austin CS 394D](https://ut.philkr.net/deeplearning/)** · Residuals, normalisation and ConvNet modules — Why deep nets train
  - **[Caltech EE/CS 181](https://www.cms.caltech.edu/academics/courses/eecmscnscsids-181)** · Perceptron, deep network, CNN and Transformer lectures — Architectures built in NumPy then PyTorch
  - **[Oxford DLH](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/dlhealthcare/)** · CNN, UNet and transformer lectures — Architectures chosen for medical tasks
  - **[Georgia Tech CS 4476](https://jhoffman.github.io/cs4476-fa25/)** · CNNs and visual representation learning — Bridges classical features to learned vision
  - **[EPFL EE-559](https://edu.epfl.ch/coursebook/en/deep-learning-EE-559)** · Loss functions, gradients, initialisation and Transformers — Full Master's DL syllabus
  - **[NUS CS5242](https://nusmods.com/courses/CS5242)** · MLPs, CNNs, RNNs and attention architectures — Core graduate deep learning syllabus at NUS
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
- *Videos & visual guides*
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · The moment we stopped understanding AI (AlexNet) — What a convolutional network learns, layer by layer
- *Open courses & repos*
  - **[fast.ai](https://course.fast.ai/)** · Part 1 — Top-down, train first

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
  - **[Stanford CS131](https://stanford-cs131.github.io/spring2026/)** · Low-level vision, geometry and recognition blocks — Classical foundations under modern vision models
  - **[Stanford CS231A](https://web.stanford.edu/class/cs231a/)** · Stereo, SfM, NeRF and Gaussian splatting lectures — The 3D counterpart to CS231n
  - **[MIT 6.4210](https://manipulation.csail.mit.edu/)** · Object detection, segmentation and deep perception chapters — Vision models in a closed control loop
  - **[MIT 6.8300](https://www.scenerepresentations.org/courses/2026/spring/advances-in-cv/)** · Module on representation learning and vision models — Modern vision tied back to image formation
  - **[CMU 16-385](http://16385.courses.cs.cmu.edu/)** · Image classification, neural network and CNN lectures — Recognition taught after the classical pipeline
  - **[CMU 16-824](https://visual-learning.cs.cmu.edu/)** · CNN, ViT, segmentation and detection lectures — From AlexNet to SAM 2 in one reading list
  - **[Berkeley CS C280](https://cs280-berkeley.github.io/)** · Recognition, detection/segmentation and ViT lectures — Vision architectures taught by people who shaped them
  - **[Princeton COS 429](https://www.cs.princeton.edu/courses/archive/fall26/cos429/)** · Recognition and deep-learning-for-vision lectures — Taught by an ImageNet co-author
  - **[Michigan EECS 442/504](https://www.eecs.umich.edu/courses/eecs442/fa24/)** · CNN, Transformer and object-detection lectures — Deep vision grounded in image formation
  - **[Michigan ROB 430/599](https://deeprob.org/w26/)** · Detection, pose estimation, ViT, NeRF and 3DGS lectures — Vision models chosen for manipulation
  - **[UW CSE 493G1/599G1](https://courses.cs.washington.edu/courses/cse493g1/26sp/)** · CNN, modern-architecture and detection/segmentation lectures — Vision architectures from CNNs to ViTs
  - **[ETH 263-3710](https://ait.ethz.ch/teaching/courses/2025-ss-machine-perception)** · CNN and RNN lectures — Perception-focused
  - **[Oxford Vision](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/vision/)** · CNN, ViT, detection and segmentation lectures — Classic vision and the deep stack in one course
  - **[Columbia COMS 4731](https://fpcv.cs.columbia.edu/)** · Image formation, stereo and 3D-reconstruction lectures — The geometry that deep vision models learn implicitly
  - **[UIUC CS 444/ECE 494](https://slazebni.cs.illinois.edu/spring25/)** · CNN architectures, dense prediction, detection and ViT lectures — Vision architectures from a leading vision researcher
  - **[Georgia Tech CS 4476](https://jhoffman.github.io/cs4476-fa25/)** · Image formation, filters, geometry, CNNs and recognition — Follows Szeliski and Torralba–Isola–Freeman
  - **[Georgia Tech CS 6476](https://dellaert.github.io/20F-6476/)** · Geometry, stereo, SfM and scene understanding — Taught by a leading SLAM and factor-graph researcher
  - **[TUM IN2390](https://niessner.github.io/ADL4CV/)** · 3D deep learning, neural rendering and 3D Gaussian splatting — Taught by a pioneer of 3D reconstruction and visual computing
  - **[TUM IN2375](https://cvg.cit.tum.de/teaching/ws2025/cv3)** · Object detection, segmentation and multi-object tracking — Practical dense-prediction vision from TUM's CVG
  - **[TUM IN2228](https://cvg.cit.tum.de/teaching/online/mvg)** · 3D geometry, epipolar reconstruction and bundle adjustment — Classic geometric backbone beneath NeRF and 3DGS
- *Books*
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Detection, segmentation & 3D chapters — Modern MIT vision textbook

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
  - **[Stanford CS224W](https://web.stanford.edu/class/cs224w/)** · GNN, GNN theory and graph transformer lectures — The standard university course on graph learning; 2021 lectures are on YouTube
  - **[Cambridge L65](https://www.cl.cam.ac.uk/teaching/2526/L65/)** · GNN flavours, rewiring and WL-expressivity lectures — Taught by a GAT author
  - **[TUM IN2323](https://www.cs.cit.tum.de/en/daml/lehre/sommersemester-2026/machine-learning-for-graphs-and-sequential-data/)** · Spectral graph theory, message passing, GNNs and graph generation — One of Europe's strongest graph-learning groups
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
  - **[Stanford CS330](https://cs330.stanford.edu/)** · Unsupervised pre-training for few-shot (contrastive, generative) — Pre-training framed as few-shot transfer
  - **[CMU 16-824](https://visual-learning.cs.cmu.edu/)** · Self-supervised learning lectures — Contrastive and masked pretraining for vision
  - **[Berkeley CS C280](https://cs280-berkeley.github.io/)** · Data, representation learning and self-supervised learning lectures — Efros on why data matters more than models
  - **[NYU DS-GA 3001 / CSCI-GA 3033](https://elvcourse.org/)** · Self-supervised representation-learning sessions — Representation learning for embodied agents
  - **[Michigan EECS 442/504](https://www.eecs.umich.edu/courses/eecs442/fa24/)** · Representation learning and language lecture — Self-supervised and multimodal learning
  - **[UW CSE 493G1/599G1](https://courses.cs.washington.edu/courses/cse493g1/26sp/)** · Self-supervised learning lecture — Pretext tasks to contrastive learning
  - **[UCL COMP0090](https://github.com/YipengHu/COMP0090)** · Self-supervised and pretraining activities — Contrastive learning and transfer
  - **[Oxford Vision](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/vision/)** · Representation-learning lecture — Pretext tasks, contrastive and distillation
  - **[UIUC CS 446/ECE 449](https://courses.grainger.illinois.edu/cs446/sp2026/index.html)** · Self-supervised and contrastive learning lecture — SSL inside an intro course
  - **[KAIST CS576/AI602](https://github.com/sjhwang82/AdvancedML)** · Vision Transformers and self-supervised learning weeks — Curated paper-driven graduate syllabus
- *Books*
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Self-supervised representation chapter — Textbook treatment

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
  - **[Stanford CS228](https://ermongroup.github.io/cs228/)** · Exponential families and variational inference — The bridge to VAEs and CS236
  - **[Stanford STATS315A](https://web.stanford.edu/class/stats315a/)** · VAEs, diffusion and language models — Builds simplified generators
  - **[MIT 6.8300](https://www.scenerepresentations.org/courses/2026/spring/advances-in-cv/)** · Image and video generation, diffusion guidance — Generative vision from a scene-representation group
  - **[CMU 10-708](https://andrejristeski.github.io/10708S26/)** · Deep generative models unit (RBMs, VAEs, GANs, diffusion) — Generative models framed as latent-variable inference
  - **[Berkeley CS180/280A](https://cal-cs180.github.io/fa26/)** · Flow-model and diffusion-model projects — You build diffusion sampling and guidance by hand
  - **[Berkeley CS C280](https://cs280-berkeley.github.io/)** · Flow-matching lectures — Generative models from a vision angle
  - **[Cornell CS 4782/5782](https://www.cs.cornell.edu/courses/cs4782)** · GANs, VAEs and diffusion notes — Generative models side by side
  - **[Michigan EECS 442/504](https://www.eecs.umich.edu/courses/eecs442/fa24/)** · GAN and diffusion-model lectures — Generative models from a vision lab
  - **[Caltech EE/CS 182](https://www.cms.caltech.edu/academics/courses/eecnscsids-182)** · GAN and diffusion lectures — Generative models for images
  - **[Toronto STA414/2104](https://duvenaud.github.io/sta414/)** · Amortized inference and VAE lecture — VAEs from the inference side
  - **[Toronto CSC2541 (F24)](https://www.cs.toronto.edu/~bonner/courses/2024f/csc2541/)** · VAE, autoregressive, diffusion and score-matching sessions — The generative-image lineage in order
  - **[ETH 263-3710](https://ait.ethz.ch/teaching/courses/2025-ss-machine-perception)** · Generative Models I–V · VAEs to diffusion — A full generative-model sequence
  - **[UCL COMP0090](https://github.com/YipengHu/COMP0090)** · Diffusion from noise to data activity — Exact scores on a toy problem
  - **[UCL COMP0086/0085](http://www.gatsby.ucl.ac.uk/teaching/courses/ml1/)** · Parametric variational and recognition models — Where VAEs come from
  - **[Oxford UDL](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/UDL/)** · Reparametrisation and stochastic VI lectures — The tools behind VAEs
  - **[UIUC CS 444/ECE 494](https://slazebni.cs.illinois.edu/spring25/)** · Diffusion models and image-editing lectures — Diffusion as used for editing
  - **[EPFL EE-559](https://edu.epfl.ch/coursebook/en/deep-learning-EE-559)** · VAEs, GANs and diffusion models — Unified view of generative architectures
  - **[EPFL CS-461](https://edu.epfl.ch/coursebook/en/foundation-models-and-generative-ai-CS-461)** · Autoregressive, variational, diffusion and flow models — Core generative paradigms side by side
  - **[EPFL CS-503](https://github.com/EPFL-VILAB/CS-503-FM-Homework)** · MaskGIT masked generative image model notebook — Discrete visual token generation in code
  - **[TUM IN2390](https://niessner.github.io/ADL4CV/)** · GANs, generative 3D and diffusion lectures — Generative modelling for visual and 3D content
  - **[TUM CIT4230001](https://www.cs.cit.tum.de/en/daml/lehre/sommersemester-2026/advanced-machine-learning-deep-generative-models/)** · Flows, VAEs, GANs, energy-based and diffusion models — Complete mathematical tour of deep generative families
  - **[Imperial COMP70010](https://www.imperial.ac.uk/computing/current-students/courses/70010/)** · VAEs, GANs, diffusion, flow matching and rectified flow — Brings modern flow matching into a core DL module
  - **[Edinburgh PML](https://opencourse.inf.ed.ac.uk/PML)** · Unsupervised probabilistic models and latent variables — Theoretical spine under deep generative models
  - **[KAIST CS576/AI602](https://github.com/sjhwang82/AdvancedML)** · Advanced GANs, diffusion and multimodal generation — Modern generative papers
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
- *Videos & visual guides*
  - **[Welch Labs](https://www.youtube.com/@WelchLabs)** · Diffusion-model video (with 3Blue1Brown) — How image and video generators work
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
  - **[Stanford CS123](https://cs123-stanford.readthedocs.io/en/latest/)** · RL for locomotion lab — Train a walking policy in sim, run it on hardware
  - **[Stanford CS237B/AA274B](https://web.stanford.edu/class/cs237b/)** · Model-based and model-free RL for robot control — RL applied to physical systems
  - **[MIT 6.4210](https://manipulation.csail.mit.edu/)** · Reinforcement-learning chapter — RL as it is actually used on robots
  - **[MIT 6.7920](https://web.mit.edu/6.7920/www/schedule.html)** · Part 2 · Q-learning, actor-critic, TRPO, PPO — Derives the algorithms LLM post-training borrows
  - **[MIT 6.7980](https://www.mit.edu/~gfarina/6S890)** · Deep RL for large games · deep CFR, public belief states — How superhuman poker and Diplomacy agents work
  - **[MIT 6.8200](https://pulkitag.github.io/6.8200/)** · Policy-gradient, deep Q-learning and offline-RL lectures — Deep RL taught for robots, not Atari
  - **[CMU 16-831](https://16-831.github.io/fall24/)** · Q-learning, policy gradient, PPO/SAC lectures — A compact deep-RL core
  - **[CMU 10-703](https://cmudeeprl.github.io/703website_f26/)** · Policy gradient, actor-critic, value-based and PPO lectures — Slides for every modern deep-RL family
  - **[Berkeley CS294-277](https://robots-that-learn.github.io/)** · Reinforcement learning and behaviour-cloning lectures — RL and imitation for motor skills
  - **[Princeton COS 435](https://www.cs.princeton.edu/courses/archive/spring26/cos435/)** · Key algorithms · Q-learning and policy gradients — From tabular to deep RL
  - **[Princeton ECE 524](https://sites.google.com/view/cjin/teaching/ece524)** · Policy optimisation and function approximation — Why RL algorithms work at scale
  - **[Harvard CS 1840](https://harvard-cs-1840.github.io/2026/)** · Policy optimisation · REINFORCE, NPG, PPO — The path straight to LLM post-training
  - **[Harvard CS 2824](https://harvard-cs2824-s26.github.io/2026/)** · Policy gradient, NPG, TRPO and their global convergence — Why the PPO family works, proved
  - **[NYU CSCI-GA 3033](https://nyu-robot-learning.github.io/deep-decision-making-2024/)** · Reinforcement-learning lectures and assignments — RL with practical homework
  - **[Cornell CS 4756/5756](https://www.cs.cornell.edu/courses/cs4756/2026sp/)** · Q-learning, policy-gradient and actor-critic lectures — Deep RL with robots in mind
  - **[Cornell CS 4782/5782](https://www.cs.cornell.edu/courses/cs4782)** · RL setup, DQN, policy gradient and RLHF notes — Deep RL as part of DL
  - **[Cornell CS 4789/5789](https://wensun.github.io/CS4789_spring_2025.html)** · DQN, REINFORCE, NPG and PPO-with-GAE lectures — From REINFORCE to PPO in one line
  - **[Cornell CS 6789](https://wensun.github.io/CS6789_fall_2024.html)** · Policy gradient, NPG and offline RL lectures — Why policy gradients converge
  - **[UT Austin CS 394R](https://www.cs.utexas.edu/~pstone/Courses/394Rspring24/)** · Recent readings on practical deep RL — From the authors of RL applications in robotics
  - **[UW CSE 579](https://courses.cs.washington.edu/courses/cse579/26sp)** · Policy-gradient, off-policy and model-based RL blocks — Deep RL taught for robotics
  - **[Toronto CSC2626](https://csc2626.github.io/2026F_website/)** · Imitation with RL and planning, adversarial imitation lectures — Where imitation meets RL
  - **[ETH 263-5210](https://las.inf.ethz.ch/teaching/pai-f25)** · RL and model-based deep RL lectures — Uncertainty-aware exploration
  - **[ETH 263-5911](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2026S&ansicht=KATALOGDATEN&lerneinheitId=201901&lang=en)** · Policy-optimisation and imitation-learning lectures — RL applied to real robots
  - **[Cambridge L171](https://www.cl.cam.ac.uk/teaching/2526/L171/)** · Sessions 3–6 · PPO, exploration, model-based RL — Robotics-flavoured deep RL
  - **[UIUC CS 446/ECE 449](https://courses.grainger.illinois.edu/cs446/sp2026/index.html)** · MDP, policy gradient, Q-learning and RL-for-LLMs lectures — RL ending at LLM post-training
  - **[UIUC CS 542](https://nanjiang.cs.illinois.edu/cs542/)** · Fitted-Q, off-policy evaluation and policy-gradient lectures — The theory behind deep RL methods
  - **[Georgia Tech CS 8803](https://sites.google.com/view/gt-cs-8803-dlm)** · Reinforcement learning and imitation learning for control — Sensorimotor policies from raw data
  - **[EPFL EE-568](https://edu.epfl.ch/coursebook/en/reinforcement-learning-EE-568)** · Policy gradients, TRPO, PPO, offline and imitation RL — Modern deep RL algorithms with theory
  - **[Imperial COMP70028](https://www.imperial.ac.uk/computing/current-students/courses/70028/)** · DQN/Rainbow, policy gradients, actor-critic, Dreamer and MuZero — Complete modern deep RL family tree
  - **[NUS CS4246](https://nusmods.com/courses/CS4246)** · Model-free RL, DQN and policy-gradient methods — Bridges classical AI planning with deep RL
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · Deep RL Course — Hands-on PPO & DQN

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
  - **[Stanford CS124](https://web.stanford.edu/class/cs124/)** · Tokenisation, edit distance and text classification — Jurafsky teaching from his own textbook
  - **[CMU 11-411/611](https://www.cs.cmu.edu/~ehn/11-611/)** · N-gram, text-classification, sequence-labelling and parsing units — Classical NLP mapped to Jurafsky & Martin chapters
  - **[Cambridge L101](https://www.cl.cam.ac.uk/teaching/2526/L101/)** · Classification and structured-prediction sessions — Classical NLP-ML foundations
  - **[UIUC CS 447](https://courses.grainger.illinois.edu/CS447/sp2023/)** · Morphology, POS tagging, parsing and semantics lectures — Linguistic structure taught properly
  - **[Georgia Tech CS 4650](https://cocoxu.github.io/CS4650_spring2022/)** · Linear text classifiers and CRF sequence labelling — Clean lecture notes pairing Eisenstein with J&M
  - **[Edinburgh FNLP](https://opencourse.inf.ed.ac.uk/FNLP)** · Linguistic ambiguity, statistical models and classification — Taught by Europe's largest academic NLP department
  - **[Edinburgh ANLP](https://opencourse.inf.ed.ac.uk/ANLP)** · Statistical properties, structure and ambiguity of language — Why NLP is not just generic sequence ML
  - **[KAIST CS475](https://github.com/uilab-kaist/cs475-mlnlp-fall-2023)** · Statistical ML, graphical models and Bayesian methods for text — Bridges probabilistic ML with modern NLP
  - **[NUS CS4248](https://knmnyn.github.io/cs4248-2020/)** · Tokenisation, tagging, parsing and lexical semantics — Solid computational-linguistics grounding
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Ch. 2, 8 & 14 · Text normalization, sequence labeling & IR — Jurafsky & Martin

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
  - **[Stanford CS124](https://web.stanford.edu/class/cs124/)** · N-gram language modelling — Perplexity and smoothing basics
  - **[UW CSE 447](https://msclar-uw.github.io/cse447-au25)** · Language-modelling lecture — Classic LMs before the neural ones
  - **[Toronto CSC401/2511](https://www.cs.toronto.edu/~kenshi/csc401/)** · Corpora, smoothing and entropy lectures — Statistical LMs with information theory
  - **[UIUC CS 447](https://courses.grainger.illinois.edu/CS447/sp2023/)** · N-gram language-model lecture — Classic LMs with probability review
  - **[NUS CS4248](https://knmnyn.github.io/cs4248-2020/)** · N-gram language models and smoothing — Statistical LM fundamentals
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
  - **[Stanford CS124](https://web.stanford.edu/class/cs124/)** · Embeddings lecture — Static word vectors before Transformers
  - **[CMU 11-411/611](https://www.cs.cmu.edu/~ehn/11-611/)** · Embeddings unit — Word vectors before Transformers
  - **[NYU DS-GA 1011](https://eunsol.github.io/nyu-ds-ga-1011/)** · Representation-learning lectures — Representations as the through-line
  - **[UW CSE 447](https://msclar-uw.github.io/cse447-au25)** · Distributional-semantics lecture — Word vectors from co-occurrence to neural
  - **[Cambridge L101](https://www.cl.cam.ac.uk/teaching/2526/L101/)** · Language modelling and embeddings sessions — Self-supervised objectives
  - **[Imperial COMP70016](https://www.imperial.ac.uk/computing/current-students/courses/70016/)** · Word meaning, representations and text classification — Foundational language representations
- *Books*
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Embeddings chapter — Sparse vs dense, cosine, bias
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Tokens & embeddings chapters — Practical, visual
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
  - **[NYU CSCI-GA 2590](https://nyu-cs2590.github.io/spring2025/)** · RNN, attention and encoder-decoder lectures — Sequence models before the LLM turn
  - **[Oxford Deep NLP](https://github.com/oxford-cs-deepnlp-2017/lectures)** · Lectures 3–4 · language modelling with RNNs — Blunsom's clear RNN-LM treatment
  - **[Georgia Tech CS 4650](https://cocoxu.github.io/CS4650_spring2022/)** · Word embeddings, RNNs and attention lectures — Step-by-step transition to neural NLP
  - **[Edinburgh FNLP](https://opencourse.inf.ed.ac.uk/FNLP)** · Word representations, RNNs and Transformers — Clean bridge from classical to neural NLP
  - **[Tsinghua Deep Learning](https://openpsi-project.github.io/DeepLearning2025/)** · Sequence modelling lectures and coding assignments — Clean path into modern LMs
  - **[NUS CS4248](https://knmnyn.github.io/cs4248-2020/)** · Word embeddings, RNNs and Transformers — Transition into neural NLP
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
  - **[Cornell CS 4782/5782](https://www.cs.cornell.edu/courses/cs4782)** · Attention, Transformers and LLM notes — Transformers inside a general DL course
  - **[Cornell CS 5740](https://lm-class.org/)** · Neural LMs, Transformers and decoding lectures — The decoder built up from n-grams
  - **[Michigan EECS 498/598-016](https://scifm.ai/courses/)** · Transformer architecture lectures — Transformers with a theory lens
  - **[UT Austin CS 394D](https://ut.philkr.net/deeplearning/)** · Transformer module: attention, multi-head, positional embeddings — Transformer built in PyTorch
  - **[Cambridge DNN](https://www.cl.cam.ac.uk/teaching/2526/DNN/)** · Week 5 · attention, transformers and LLMs — Up to modern LMs
  - **[Cambridge L65](https://www.cl.cam.ac.uk/teaching/2526/L65/)** · Transformers as attentional GNNs — Attention seen as message passing
  - **[Oxford Deep NLP](https://github.com/oxford-cs-deepnlp-2017/lectures)** · Lectures 7–8 · conditional LMs and attention — Chris Dyer on pre-Transformer attention
  - **[Columbia COMS 4705](https://www.cs.columbia.edu/~johnhew/coms4705/)** · GPUs, parallelisable architectures and Transformer lectures — Why the Transformer fits the GPU
  - **[Georgia Tech CS 4650](https://cocoxu.github.io/CS4650_spring2022/)** · Transformers and pretrained language models — Modern NLP core with PyTorch Colab labs
  - **[EPFL CS-503](https://github.com/EPFL-VILAB/CS-503-FM-Homework)** · Autoregressive Transformer from scratch — Clean PyTorch foundation before multimodal fusion
  - **[Edinburgh ANLP](https://opencourse.inf.ed.ac.uk/ANLP)** · Deep learning architectures and Transformers for language — Accelerated MSc-level NLP core
  - **[Tsinghua AML-LLM](https://github.com/dujh22/AML-LLM)** · Transformer fundamentals and architecture chapters — From the faculty behind Tsinghua's GLM models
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
  - **[Harvard CS 2281R](https://shamulent.github.io/CS_2281_2024.html)** · Pre/mid/post-training and reasoning lecture — How the training phases fit together
  - **[NYU CSCI-GA 2590](https://nyu-cs2590.github.io/spring2025/)** · Tokenization, architectures and objectives lecture — Pretraining design choices compared
  - **[NYU DS-GA 1011](https://eunsol.github.io/nyu-ds-ga-1011/)** · Pretrain-then-finetune block — BERT/GPT-era methods in depth
  - **[Cornell CS 5740](https://lm-class.org/)** · Scaling to LLMs and encoder / encoder-decoder lectures — GPT, BERT and T5 in one arc
  - **[UW CSE 447](https://msclar-uw.github.io/cse447-au25)** · Transformers, pre-training and decoding lectures — The LLM pipeline at undergraduate pace
  - **[UIUC CS 446/ECE 449](https://courses.grainger.illinois.edu/cs446/sp2026/index.html)** · Two LLM lectures: architecture, pre-training, fine-tuning, alignment — LLMs placed in the ML canon
  - **[EPFL CS-461](https://edu.epfl.ch/coursebook/en/foundation-models-and-generative-ai-CS-461)** · Tokenisation, pretraining, prompting and adaptation — How foundation models transfer across tasks
  - **[Imperial COMP70016](https://www.imperial.ac.uk/computing/current-students/courses/70016/)** · N-gram to Transformer/GPT and LLM fine-tuning — Clear arc into modern LLMs
  - **[Edinburgh ATNLP](https://opencourse.inf.ed.ac.uk/ATNLP)** · Modern LLM pretraining, adaptation and prompting — Follow-on to FNLP/ANLP centred on LLMs
  - **[NTU GenAI](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php)** · Three-stage LLM training: pretraining, SFT and RLHF — Crystal-clear mental model of how LLMs are built
  - **[NTU DLHLP](https://speech.ee.ntu.edu.tw/~hylee/dlhlp/2020-spring.php)** · BERT family and autoregressive vs non-autoregressive generation — Clear breakdown of pretrained LM families
  - **[Tsinghua Deep Learning](https://openpsi-project.github.io/DeepLearning2025/)** · Modern language models and beyond-supervised-learning units — Up-to-date 2025 LLM coverage
  - **[Tsinghua AML-LLM](https://github.com/dujh22/AML-LLM)** · In-context learning and large-scale pretraining — Systematic LLM engineering treatment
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
  - **[Toronto CSC401/2511](https://www.cs.toronto.edu/~kenshi/csc401/)** · Machine translation and summarisation lectures — Classic tasks across eras
  - **[UIUC CS 447](https://courses.grainger.illinois.edu/CS447/sp2023/)** · Machine translation, coreference, QA and dialogue lectures — The classic NLP task list
  - **[KAIST CS475](https://github.com/uilab-kaist/cs475-mlnlp-fall-2023)** · Neural NLP and research-paper replication projects — Hands-on research training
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
  - **[Cornell CS 5740](https://lm-class.org/)** · N-gram LMs and tokenization lecture, with a BPE walkthrough — BPE worked step by step
  - **[Columbia COMS 4705](https://www.cs.columbia.edu/~johnhew/coms4705/)** · Tokenization lecture and notes — Tokenisation treated as a design choice
  - **[Columbia COMS E6998 (F26)](https://edoliberty.com/algorithms-in-large-language-models/)** · Tokenization-as-optimisation lecture — BPE seen as an algorithm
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
  - **[Berkeley CS294-288](https://www.sewonmin.com/courses/cs294_288/)** · Pretraining data curation, synthetic pretraining and model-collapse sessions — The data side of LLMs as a whole course
  - **[UW CSE 599H](https://rulinshao.github.io/cse599/)** · Pretraining-data guest lecture (Dolma, DCLM, FineWeb) — How open pretraining corpora are built
  - **[UW CSE 599J (W24)](https://koh.pw/cse599j/)** · Pretraining data: construction, filtering and composition — The data side of LLMs as a syllabus
  - **[EPFL EE-628](https://edu.epfl.ch/coursebook/en/training-large-language-models-EE-628)** · Dataset construction and synthetic data generation — Treats data as the primary lever of LLM quality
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
  - **[CMU 15-442/642](https://mlsyscourse.org/)** · Mixture-of-experts lecture — MoE as a systems problem
  - **[Columbia COMS E6998 (F26)](https://edoliberty.com/algorithms-in-large-language-models/)** · Mixture-of-experts lectures — MoE routing from first principles
- *Books*
  - **[Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch)** · DeepSeekMoE routing and load-balancing chapters — Fine-grained shared-plus-routed MoE built from scratch
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · MiniMind-MoE implementation — Minimal runnable Mixture-of-Experts routing in PyTorch
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · DeepSeekMoE vs Qwen3 MoE vs Llama 4 routing diagrams — How active/total parameter budgets differ in real models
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
  - **[Caltech EE/CS 182](https://www.cms.caltech.edu/academics/courses/eecnscsids-182)** · State-space model lectures — SSMs beside Transformers
- *Books*
  - **[The Annotated S4](https://srush.github.io/annotated-s4/)** · Parts 1–3 · SSMs, HiPPO & diagonal-plus-low-rank convolution — The single clearest walkthrough of how SSMs actually compute
  - **[Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison)** · Hybrid linear-attention and Gated DeltaNet sections — Seeing where sub-quadratic layers sit inside modern backbones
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
  - **[Stanford CS321M](https://web.stanford.edu/class/cs321m/)** · Scaling laws lecture — Predicting effects of data and compute choices
  - **[Berkeley CS294-288](https://www.sewonmin.com/courses/cs294_288/)** · Scaling-law and infinite-compute sessions — Scaling laws when data runs out
  - **[UW CSE 599J (W24)](https://koh.pw/cse599j/)** · Scaling-laws readings — Chinchilla and data-constrained scaling
  - **[EPFL EE-628](https://edu.epfl.ch/coursebook/en/training-large-language-models-EE-628)** · Scaling laws and pretraining optimisation — Bridges optimisation theory with frontier LLM runs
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
  - **[CMU 10-405/605/805](https://10605.github.io/)** · Map-reduce, Spark and parallel optimisation lectures — Distributed training before deep learning, then with it
  - **[CMU 15-442/642](https://mlsyscourse.org/)** · Data, ZeRO, model and pipeline parallelism lectures — Parallel training from the authors of TVM and FlexFlow
  - **[Berkeley CS294-162](https://ucbsky.github.io/aisys-fa2024/)** · Training systems, model parallelism and kernel sessions — Parallel training as a systems topic
  - **[Princeton COS 568](https://www.cs.princeton.edu/courses/archive/spring26/cos568/)** · Parallel and distributed training — Seminar on how frontier training runs work
  - **[Harvard CS 2281R](https://shamulent.github.io/CS_2281_2024.html)** · Parallelisation lecture · FSDP/ZeRO-3, pipeline, tensor, sequence parallelism — Training at scale from first principles
  - **[Harvard CS 2650](http://daslab.seas.harvard.edu/classes/cs265/)** · AI training systems and memory hierarchy — Data movement as the core cost
  - **[Cornell CS 6787](https://www.cs.cornell.edu/courses/cs6787/2026sp/)** · Parallelism and distributed-learning lectures — All-reduce to pipeline parallelism
  - **[Michigan EECS 598 (W24)](https://github.com/mosharaf/eecs598/tree/w24-genai)** · Pre-training sessions: Pathways, Megatron-LM, Alpa — Parallel training systems
  - **[UT Austin CS 395T](https://ut.philkr.net/advances_in_deeplearning/)** · Mixed precision, distributed and zero-redundancy training lectures — Training-systems ideas in short lectures
  - **[Toronto CSC2541 (W25)](https://www.cs.toronto.edu/~cmaddis/courses/csc2541_w25/)** · Pre-training parallelism session — 4D parallelism as Meta did it
  - **[Cambridge L46](https://www.cl.cam.ac.uk/teaching/2526/L46/)** · Distributed learning sessions — Systems view of training
  - **[UIUC CS 598 (S26)](https://github.com/fanlai0990/CS598)** · Hybrid parallelism, MoE training and fault-tolerance sessions — Training at datacentre scale
  - **[Edinburgh MLS](https://opencourse.inf.ed.ac.uk/MLS)** · Large-scale distributed ML training infrastructure — Systems view of scaling model training
- *Books*
  - **[Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook)** · The whole playbook — Worked parallelism
  - **[ML Engineering (Bekman)](https://github.com/stas00/ml-engineering)** · Training & debugging chapters — What breaks at scale
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Sharding and parallelism chapters — Data, tensor and pipeline parallelism costed out
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · Multi-node training chapters — Networking and parallelism in practice
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · Composable FSDP2 + TP + PP + CP + EP recipes — How modern PyTorch pretrains trillion-parameter models cleanly
  - **[Stanford CS336 Repos](https://github.com/stanford-cs336)** · Assignment 2 · DDP & ZeRO-style sharded optimiser — Distributed training primitives built from scratch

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
  - **[Toronto CSC2541 (W25)](https://www.cs.toronto.edu/~cmaddis/courses/csc2541_w25/)** · Weekly sessions following the Llama 3 report — A real pretraining run as the syllabus
- *Books*
  - **[Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)** · The whole playbook — A 2025 run with every decision explained
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 5 · pretraining on unlabelled data — A training loop, loss curves and loading GPT-2 weights
  - **[modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt)** · train_gpt.py · complete single-file speedrun loop — Modern pretraining distilled into one readable script
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · Pretraining script and clean PyTorch model file — Run a full pretrain-to-chat pipeline in an afternoon
  - **[llm.c (Repo)](https://github.com/karpathy/llm.c)** · train_gpt2.c · complete training loop in ~1,000 lines of C — Proves there is zero magic inside a training framework
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · End-to-end Llama 3 / DeepSeek-V3 pretraining configs — Production distributed training without legacy boilerplate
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
  - **[UW CSE 599H](https://rulinshao.github.io/cse599/)** · Pre-training and post-training lectures, Tülu 3 guest lecture — Post-training from the people who open-sourced it
  - **[Toronto CSC2541 (W25)](https://www.cs.toronto.edu/~cmaddis/courses/csc2541_w25/)** · Post-training sessions on alignment and capabilities — Post-training at frontier scale
  - **[Tsinghua AML-LLM](https://github.com/dujh22/AML-LLM)** · Supervised fine-tuning and post-training — Bridges theory with open-weights practice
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
  - **[Stanford CS329X](https://web.stanford.edu/class/cs329x/)** · Learning from human preferences — Preference data from a human-centred angle
  - **[MIT 6.8610](https://mit-6861.github.io/)** · Alignment lectures · SLiC, DPO, KTO — Preference optimisation taught as one family
  - **[Harvard CS 2824](https://harvard-cs2824-s26.github.io/2026/)** · RLHF lecture · Bradley-Terry, DPO, REBEL — Preference learning from the theory side
  - **[NYU CSCI-GA 2590](https://nyu-cs2590.github.io/spring2025/)** · Instruction tuning, RL basics and RLHF lectures — Post-training as one block
  - **[Cornell CS 4789/5789](https://wensun.github.io/CS4789_spring_2025.html)** · Reward modelling, DPO and REBEL lectures — RLHF taught by an RL theorist
  - **[Cornell CS 5740](https://lm-class.org/)** · Post-training and prompting lectures (RLHF, PPO, DPO) — With a compact RL primer
  - **[Michigan EECS 498/598-016](https://scifm.ai/courses/)** · Alignment and safety lectures — Alignment as part of the core
  - **[UW CSE 447](https://msclar-uw.github.io/cse447-au25)** · Post-training and LLM safety lectures — Alignment and its limits
  - **[UW CSE 599J1](https://courses.cs.washington.edu/courses/cse599j1/25au/)** · RLHF and personalised RLHF lectures — RLHF from one of its early researchers
  - **[Cambridge L171](https://www.cl.cam.ac.uk/teaching/2526/L171/)** · Session 7 · RL from human feedback — Links RL to LLM post-training
  - **[Columbia COMS 6998-7 (S25)](https://www.cs.columbia.edu/~djhsu/coms6998-s25/)** · Preference learning session — Ranking models behind RLHF
  - **[UIUC CS 598 (S26)](https://github.com/fanlai0990/CS598)** · RLHF-systems sessions — RLHF as a systems problem
  - **[EPFL EE-628](https://edu.epfl.ch/coursebook/en/training-large-language-models-EE-628)** · Post-training refinements and alignment — End-to-end lifecycle from raw data to aligned model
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
  - **[MIT 6.8610](https://mit-6861.github.io/)** · Reasoning models and policy-gradient RL (REINFORCE, GRPO, PPO) — Current RL post-training in a university course
  - **[CMU 11-664/763](https://www.phontron.com/class/lminference-fall2025/)** · Meta-decoding, reasoning and self-refinement lectures — Test-time compute treated as an algorithm design space
  - **[Harvard CS 1840](https://harvard-cs-1840.github.io/2026/)** · Learning from human feedback and verifiable rewards — RLHF and RLVR as the final unit
  - **[UW CSE 599H](https://rulinshao.github.io/cse599/)** · Reasoning models and test-time scaling lectures — Reasoning as a research agenda
  - **[UW CSE 599J1](https://courses.cs.washington.edu/courses/cse599j1/25au/)** · RL post-training and RLVR lectures — Verifiable-reward RL in context
  - **[Columbia COMS 4705](https://www.cs.columbia.edu/~johnhew/coms4705/)** · Instruction following, RLHF and RLVR lectures — Post-training through reasoning models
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
- *Videos & visual guides*
  - **[Illustrated (Alammar)](https://jalammar.github.io/)** · The Illustrated DeepSeek-R1 — The recipe, pictured
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Reasoning LLMs — Test-time compute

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
  - **[UT Austin CS 395T](https://ut.philkr.net/advances_in_deeplearning/)** · LoRA, quantisation and QLoRA lectures — Fine-tuning on limited hardware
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
  - **[Harvard CS 2420](https://www.eecs.harvard.edu/htk/courses/)** · Distillation and low-rank fine-tuning — Making smaller models useful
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
  - **[Stanford CS229S](https://cs229s.stanford.edu/fall2024/)** · Hardware-aware algorithm design; analysing Transformer performance — Roofline-style reasoning about Transformers
  - **[MIT 6.5930](https://csg.csail.mit.edu/6.5930/index.html)** · DNNs on programmable hardware and GPU computation lectures — Where time and energy go in a forward pass
  - **[Cornell CS 6787](https://www.cs.cornell.edu/courses/cs6787/2026sp/)** · Hardware-for-ML lecture — What the hardware rewards
  - **[Columbia COMS 6998 (F26)](https://wan-research-group.github.io/coms6998-f26/index.html)** · Accelerators and SoCs week — Hardware for AI workloads
  - **[Imperial COMP70114](https://www.imperial.ac.uk/computing/current-students/courses/70114/)** · DNN workload breakdown, roofline model and GPU hardware — Memory-bound vs compute-bound reasoning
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
- *Open courses & repos*
  - **[GPU MODE](https://github.com/gpu-mode/lectures)** · [Modal GPU Glossary · GPU MODE](https://modal.com/gpu-glossary) — Community deep dives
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
  - **[Stanford CS229S](https://cs229s.stanford.edu/fall2024/)** · CUDA and GPU programming; efficient attention — FlashAttention-era kernel thinking
  - **[MIT 6.5930](https://csg.csail.mit.edu/6.5930/index.html)** · Accelerator dataflows and mapping lectures — The memory-hierarchy thinking behind fast kernels
  - **[CMU 15-442/642](https://mlsyscourse.org/)** · GPU architecture, CUDA, GEMM and mega-kernel lectures — Kernel-level performance on H100/Blackwell
  - **[Michigan EECS 598 (W24)](https://github.com/mosharaf/eecs598/tree/w24-genai)** · FlashAttention session — Attention as an IO problem
  - **[Columbia COMS 6998 (F26)](https://wan-research-group.github.io/coms6998-f26/index.html)** · Compilers and GPU kernels week — Kernels and the compilers that make them
  - **[Imperial COMP70114](https://www.imperial.ac.uk/computing/current-students/courses/70114/)** · ML compilers, graph optimisation and operator fusion — How compilers generate fast ML kernels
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
- *Open courses & repos*
  - **[GPU MODE](https://github.com/gpu-mode/lectures)** · GPU MODE lectures — Triton and CUDA, from the community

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
  - **[CMU 10-405/605/805](https://10605.github.io/)** · KV caching and model-compression lectures — LLM inference costs in an ML-at-scale course
  - **[Harvard CS 2680](https://cs2680.com/)** · KV-cache and prefix-caching lectures — Caching from a cache-eviction researcher
- *Books*
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Memory and caching chapters — Where the VRAM goes at serving time
  - **[Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference)** · KV-cache quantization chapters — Shrinking serving VRAM at long context
  - **[nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm)** · block_manager.py · paged KV-cache allocation & hashing — KV-cache paging and prefix sharing in ~150 lines
  - **[Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary)** · HBM bandwidth and arithmetic-intensity guides — Why decode stalls on KV-cache memory reads
- *Videos & visual guides*
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · LLaMA explained · KV cache — Why the cache exists and what it stores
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
  - **[Stanford CS229S](https://cs229s.stanford.edu/fall2024/)** · LLM serving efficiency; KV caching and speculative decoding project — Inference systems built hands-on
  - **[CMU 11-664/763](https://www.phontron.com/class/lminference-fall2025/)** · Efficiency unit: batching, KV caching, speculative decoding — You build the inference server yourself
  - **[CMU 15-442/642](https://mlsyscourse.org/)** · LLM serving lectures (continuous batching, PagedAttention, RadixAttention, speculative decoding) — Serving systems explained by systems researchers
  - **[Berkeley CS294-162](https://ucbsky.github.io/aisys-fa2024/)** · Inference-system memory and scheduling sessions (vLLM, SGLang, Orca, Sarathi) — Serving papers read with their authors' group
  - **[Princeton COS 568](https://www.cs.princeton.edu/courses/archive/spring26/cos568/)** · Inference at scale and serving-stack optimisation — Systems view of LLM serving
  - **[Harvard CS 2281R](https://shamulent.github.io/CS_2281_2024.html)** · Inference and serving lecture (Jacob Austin, Google DeepMind) — Serving from the author of the scaling book
  - **[Harvard CS 2650](http://daslab.seas.harvard.edu/classes/cs265/)** · Design spaces for AI inference · KV cache, batching — Systems design reasoning applied to LLMs
  - **[Harvard CS 2680](https://cs2680.com/)** · Serving basics · batching, paging, parallelism — The serving stack under agents
  - **[Michigan EECS 598 (W24)](https://github.com/mosharaf/eecs598/tree/w24-genai)** · Inference sessions: Orca, PagedAttention, AlpaServe, SARATHI — Serving papers in sequence
  - **[UT Austin CS 395T](https://ut.philkr.net/advances_in_deeplearning/)** · Paged attention, speculative decoding and efficient-LLM lectures — Inference tricks in one module
  - **[Cambridge L46](https://www.cl.cam.ac.uk/teaching/2526/L46/)** · Scalable inference-serving sessions — From compilers to serving
  - **[Columbia COMS 6998 (F26)](https://wan-research-group.github.io/coms6998-f26/index.html)** · LLM inference basics and LLM/agent serving weeks — Serving viewed from computer architecture
  - **[UIUC CS 598 (S26)](https://github.com/fanlai0990/CS598)** · Inference runtime, throughput, latency and caching sessions — Serving optimisations one at a time
  - **[Edinburgh MLS](https://opencourse.inf.ed.ac.uk/MLS)** · Model deployment and large-scale data retrieval systems — Combines data systems with ML serving
- *Books*
  - **[Scaling Book](https://jax-ml.github.io/scaling-book/)** · Inference chapters — Latency against throughput, and what the KV cache costs
  - **[ML Engineering (Bekman)](https://github.com/stas00/ml-engineering)** · Inference chapter — A field guide to serving options and their metrics
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Engines, batching and scaling chapters — The serving stack named part by part
  - **[AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering)** · Inference optimisation chapters — Serving tuned for throughput
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 9 · inference optimisation — Model-level and service-level speedups
  - **[LLMs in Production](https://www.manning.com/books/llms-in-production)** · Serving and deployment chapters — Putting an open model behind an API
  - **[nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm)** · Full ~1,200-line engine · scheduler, prefix caching, TP, CUDA graphs — The fastest way to see how vLLM actually works inside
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
  - **[MIT 6.5930](https://csg.csail.mit.edu/6.5930/index.html)** · Sparsity, precision and model-hardware co-design — Why reduced precision and sparsity pay off
  - **[Berkeley CS294-162](https://ucbsky.github.io/aisys-fa2024/)** · Quantization and distillation sessions — Compression papers in one place
  - **[Princeton COS 568](https://www.cs.princeton.edu/courses/archive/spring26/cos568/)** · Compression, quantisation and distillation — Efficiency methods side by side
  - **[Harvard CS 2420](https://www.eecs.harvard.edu/htk/courses/)** · Low-bitwidth arithmetic, pruning and quantisation — Efficiency taught by the inventor of systolic arrays
  - **[Cornell CS 6787](https://www.cs.cornell.edu/courses/cs6787/2026sp/)** · Low-precision arithmetic and compression lectures — From a leading low-precision researcher
  - **[Michigan EECS 598 (W24)](https://github.com/mosharaf/eecs598/tree/w24-genai)** · GPTQ, LLM.int8() and FlexGen sessions — Memory and precision trade-offs
  - **[Cambridge L46](https://www.cl.cam.ac.uk/teaching/2526/L46/)** · Model-compression sessions — Pruning and quantisation
  - **[Columbia COMS E6998 (F26)](https://edoliberty.com/algorithms-in-large-language-models/)** · Vector/matrix and quantisation-aware optimisation lectures — Quantisation as an algorithms problem
  - **[Imperial COMP70114](https://www.imperial.ac.uk/computing/current-students/courses/70114/)** · Efficiency, compression and algorithm–hardware co-design — Hardware-aware model optimisation
- *Books*
  - **[Super Study Guide](https://superstudy.guide/transformers-large-language-models/)** · Efficiency sections — Quantization and distillation in pictures
  - **[Inference Engineering](https://www.baseten.co/inference-engineering/)** · Model optimisation chapters — Which quantization to use, and what it costs
  - **[Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference)** · PTQ, QAT, outlier handling and FP4/NF4 chapters — Practical quantization trade-offs measured end to end
  - **[ML Systems (Reddi)](https://mlsysbook.ai)** · Model optimisations chapter — Pruning, quantization and distillation as engineering trade-offs
  - **[TorchTitan (Repo)](https://github.com/pytorch/torchtitan)** · Float8 & MXFP8 low-precision training recipes — Sub-16-bit pretraining enabled with torchao
  - **[MLX-LM (Repo)](https://github.com/ml-explore/mlx-lm)** · 4-bit / 8-bit affine quantization tools — Quantize and benchmark open weights locally
  - **[HF Smol Course (Tutorial)](https://github.com/huggingface/smol-course)** · Module 4–5 · evaluation & quantization/export — Measure, quantize and deploy the tuned model
- *Videos & visual guides*
  - **[Visual guides (Grootendorst)](https://newsletter.maartengrootendorst.com/)** · A Visual Guide to Quantization — Pictured
  - **[Umar Jamil](https://www.youtube.com/@umarjamilai)** · Quantization explained — Post-training quantization and QAT with code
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
  - **[CMU 11-664/763](https://www.phontron.com/class/lminference-fall2025/)** · Decoding methods: sampling, beam search and constrained generation — A whole course on what decoding choices do
  - **[Harvard CS 2420](https://www.eecs.harvard.edu/htk/courses/)** · Speculative decoding and test-time compute — Inference-time speedups and reasoning budgets
- *Books*
  - **[Foundations of LLMs](https://arxiv.org/abs/2501.09223)** · Ch. 5 · inference — Decoding, caching and efficient generation
  - **[Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch)** · Ch. 5.3 · decoding strategies — Temperature and top-k implemented
  - **[Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch)** · Inference-time scaling chapters — Self-consistency and search over samples, implemented
  - **[Designing LLM Applications](https://www.oreilly.com/library/view/designing-large-language/9781098150495/)** · Decoding and inference chapters — What sampling settings change in an application
  - **[Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms)** · Test-time compute and budget-forcing section — How decoding-time search trades latency for accuracy
- *Videos & visual guides*
  - **[Zero to Hero](https://karpathy.ai/zero-to-hero.html)** · Let's build GPT (generate) — Sampling your own model
  - **[Transformer Explainer](https://poloclub.github.io/transformer-explainer/)** · Temperature, top-k and top-p sliders — Change sampling and watch the distribution move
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
  - **[Stanford CS224U](https://web.stanford.edu/class/cs224u/)** · Analysis methods unit · probing and related methods — How to look inside trained NLU models
  - **[Berkeley CS194/294-267](https://rdi.berkeley.edu/understanding_llms/s24)** · Interpretability, model-editing and representation-engineering lectures — Leading researchers presenting their own methods
  - **[Cambridge L193](https://www.cl.cam.ac.uk/teaching/2526/L193/)** · Concept-based and mechanistic-interpretability sessions — Classic XAI through to LLM internals
  - **[Columbia COMS 4705](https://www.cs.columbia.edu/~johnhew/coms4705/)** · Interpretability and analysis lecture — From a researcher on probing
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
  - **[Stanford CS330](https://cs330.stanford.edu/)** · Black-box meta-learning and in-context learning — Treats ICL as meta-learning
  - **[Michigan EECS 498/598-016](https://scifm.ai/courses/)** · Theory of LLM capabilities — From a researcher on in-context learning theory
  - **[Columbia COMS 6998-7 (S25)](https://www.cs.columbia.edu/~djhsu/coms6998-s25/)** · Chain-of-thought and reasoning sessions — Reasoning analysed formally
- *Books*
  - **[Deep (Learning) Focus](https://cameronrwolfe.substack.com/)** · In-context learning & test-time adaptation walkthroughs — Connecting ICL theory to 2025–26 test-time training papers
- *Videos & visual guides*
  - **[Transformer Circuits](https://transformer-circuits.pub/)** · In-context learning and induction heads — The mechanism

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
  - **[MIT 6.8610](https://mit-6861.github.io/)** · LM programming and prompt-optimisation lecture — Prompts as programs to optimise, not strings to guess
  - **[MIT 6.S978](https://www.eecs.mit.edu/academics/subject-updates/subject-updates-fall-2026/)** · Prompt optimisation and LM programming models — Prompts as optimisable programs
  - **[NTU GenAI](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php)** · Prompting strategies and multi-step decomposition — Intuitive visual explanations with English slides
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
  - **[Harvard CS 2680](https://cs2680.com/)** · Using agents and self-evolving harnesses — Coding-agent harnesses from the inside
- *Books*
  - **[Context Engineering (García)](https://www.manning.com/books/context-engineering)** · Harness engineering chapters — Enforcing contracts and budgets around the model
  - **[AI Agents: Definitive Guide](https://github.com/Nicolepcx/ai-agents-the-definitive-guide)** · Execution governance, isolation and guardrails chapters — Hard boundaries around autonomous tool use
  - **[HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction)** · Sandboxed code execution and tool-error handling units — Practical harness hygiene for tool-using agents
  - **[Agent Skills Guide](https://agentskills.io/home)** · Skill boundaries, scripts and verification patterns — Packaging domain workflows cleanly inside a harness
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
- *Open courses & repos*
  - **[Anthropic courses](https://github.com/anthropics/courses)** · API fundamentals · tool use — Messages, parameters, streaming and tool calls
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Structured outputs and function-calling recipes — Schemas and tool calls that validate
  - **[Vercel AI SDK](https://ai-sdk.dev/docs/introduction)** · Structured output · tool calls — Provider-neutral typed output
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

- *University courses*
  - **[Stanford CS224G](https://web.stanford.edu/class/cs224g/)** · Modern LLM stack; context engineering and RAG — Practitioner view of choosing prompt, RAG or agents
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
  - **[Stanford CS246](https://web.stanford.edu/class/cs246/)** · Locality-sensitive hashing lectures — The theory behind approximate nearest-neighbour search
  - **[CMU 10-405/605/805](https://10605.github.io/)** · Locality-sensitive hashing and contrastive retrieval lectures — Approximate nearest neighbour search from first principles
  - **[NYU CSCI-GA 2590](https://nyu-cs2590.github.io/spring2025/)** · Retrieval-based LM at scale guest lecture — Retrieval inside the LM
  - **[Columbia COMS E6998 (F26)](https://edoliberty.com/algorithms-in-large-language-models/)** · Sketching and nearest-neighbour search for RAG lectures — Vector search from its algorithm researchers
- *Books*
  - **[IR book](https://nlp.stanford.edu/IR-book/)** · Ch. 6, 8, 11 · scoring, evaluation, probabilistic IR — The theory
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Semantic search & RAG chapter — Practical
  - **[AI-Powered Search](https://www.manning.com/books/ai-powered-search)** · Hybrid search and learning to rank — The search engineer's view
  - **[SLP3](https://web.stanford.edu/~jurafsky/slp3/)** · Information retrieval and RAG chapter — Classical IR meeting dense retrieval
  - **[Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch)** · Dense/sparse search and scaling beyond FAISS chapters — Production search indexes built step by step
- *Open courses & repos*
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Gen AI day 2 · embeddings and vector stores — Embeddings and ANN search as a white paper with labs
  - **[LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)** · Vector-search module — Hybrid search with evaluation
  - **[Qdrant Essentials](https://qdrant.tech/course/essentials/)** · Day 3 · hybrid search · Day 5 · multivectors — Sparse + dense with reranking
  - **[DeepLearning.AI · RAG course](https://www.deeplearning.ai/courses/retrieval-augmented-generation/)** · Module 2 · keyword, semantic and hybrid search — Search basics in the right order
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
  - **[Stanford CS224U](https://web.stanford.edu/class/cs224u/)** · Retrieval-augmented in-context learning unit — Builds DSP-style retrieve-then-generate pipelines from first principles
  - **[MIT 6.8610](https://mit-6861.github.io/)** · Neural retrieval and retrieval-augmented generation lectures — Taught by the author of ColBERT and DSPy
  - **[CMU 11-411/611](https://www.cs.cmu.edu/~ehn/11-611/)** · Information retrieval and RAG unit — RAG inside an introductory NLP course
  - **[NYU DS-GA 1011](https://eunsol.github.io/nyu-ds-ga-1011/)** · LLM block, from a retrieval-augmentation researcher — Current LLM methods with papers
  - **[Toronto CSC401/2511](https://www.cs.toronto.edu/~kenshi/csc401/)** · Information retrieval and RAG lectures — IR before RAG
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

- *University courses*
  - **[Stanford CS520](https://web.stanford.edu/class/cs520/)** · Data models, KG construction and inference weeks — Industry and research speakers on building KGs
  - **[Stanford CS224W](https://web.stanford.edu/class/cs224w/)** · Knowledge graphs and the GraphRAG guest lecture — KG embeddings and reasoning, then GraphRAG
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
  - **[MIT 6.S978](https://www.eecs.mit.edu/academics/subject-updates/subject-updates-fall-2026/)** · Tool use and agent harnesses — Agent engineering taught by the creator of DSPy
  - **[Harvard CS 2680](https://cs2680.com/)** · Agent design I–IV · context, tools, multi-agent, memory, evaluation — Agent engineering taught as systems design
  - **[UW CSE 599H](https://rulinshao.github.io/cse599/)** · Tool use, coding, computer-use and deep-research sessions — A tour of the 2025 agent literature
  - **[UIUC CS 598 (S25)](https://github.com/ulab-uiuc/CS598-Topics-in-LLM-Agents)** · Tool use, reasoning and planning sessions — The agent literature by component
  - **[UIUC CS 598 (S26)](https://github.com/fanlai0990/CS598)** · RAG, agent coordination and agent-failure sessions — Agents from the systems side
  - **[NTU GenAI](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php)** · LLM tool use, agents and multi-agent simulations — Accessible introduction to agentic workflows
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
- *Open courses & repos*
  - **[Hugging Face courses](https://huggingface.co/learn)** · [Agents Course](https://huggingface.co/learn/agents-course) — Hands-on
  - **[DeepLearning.AI short courses](https://www.deeplearning.ai/courses/)** · Agentic AI and agent-framework courses — Reflection, tool use, planning and multi-agent patterns
  - **[OpenAI Cookbook](https://cookbook.openai.com/)** · Agents guides and Agents SDK examples — Handoffs, guardrails and tracing in practice
  - **[Google × Kaggle intensives](https://www.kaggle.com/learn-guide/5-day-genai)** · Agents day 1 · introduction to agents — Agent architectures in one white paper
  - **[Microsoft for Beginners](https://github.com/microsoft/generative-ai-for-beginners)** · AI Agents lessons 1–5 · design patterns, tool use — Patterns before frameworks
  - **[Ng · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai/)** · Modules 1–3 · workflows, reflection, tool use — The patterns built by hand before any framework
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
  - **[Stanford CS224G](https://web.stanford.edu/class/cs224g/)** · Agentic workflows and design patterns; orchestration with PydanticAI — Pattern-level agent design with guest builders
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
  - **[MIT 6.034](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/)** · Search lectures · A*, games, minimax, alpha-beta — The search ideas behind planning
  - **[MIT 6.4110](https://airr.mit.edu/spring26)** · Planning lectures · MDPs, POMDPs, Monte Carlo tree search — Search and planning that LLM agents are rediscovering
  - **[Harvard CS 2880](https://cs288.hsites.harvard.edu/)** · MDPs and POMDPs for resource allocation — Planning under uncertainty in the field
  - **[Oxford AI](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ai/)** · Search and STRIPS planning lectures — The symbolic roots of agent planning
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
  - **[Stanford CS222](https://joonspk-research.github.io/cs222-fall24/)** · Architecting generative agents; memory assignment — Agents that store, reflect on and retrieve memories
  - **[UIUC CS 598 (S25)](https://github.com/ulab-uiuc/CS598-Topics-in-LLM-Agents)** · Memory session — Agent memory as its own topic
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
  - **[Stanford CS329T](https://web.stanford.edu/class/cs329t/)** · Model Context Protocol and tool descriptions — Writing tools and evals for MCP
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
  - **[Stanford CS224S](https://web.stanford.edu/class/cs224s/)** · Dialog systems and LLM-based spoken dialog — Task-oriented dialog, then current voice-assistant designs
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
  - **[Stanford CS224S](https://web.stanford.edu/class/cs224s/)** · ASR lectures · HMM-DNN, CTC, Conformer, Whisper — Full arc from noisy channel to fine-tuning Whisper
  - **[Toronto CSC401/2511](https://www.cs.toronto.edu/~kenshi/csc401/)** · Acoustics, speech features, DP for ASR and HMM lectures — Speech recognition from its foundations
  - **[Oxford Deep NLP](https://github.com/oxford-cs-deepnlp-2017/lectures)** · Lectures 9–10 · speech recognition and TTS — Andrew Senior on neural speech
  - **[Edinburgh ASR](https://opencourse.inf.ed.ac.uk/ASR)** · Full acoustic-to-end-to-end ASR pipeline with weekly labs — One of the world's premier speech-research groups
  - **[NTU DLHLP](https://speech.ee.ntu.edu.tw/~hylee/dlhlp/2020-spring.php)** · End-to-end speech recognition and HMM/LM lectures — Rare open course covering both speech and NLP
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
  - **[Stanford CS224S](https://web.stanford.edu/class/cs224s/)** · TTS foundations and neural TTS lectures — Signal processing basics before neural synthesis
  - **[NTU DLHLP](https://speech.ee.ntu.edu.tw/~hylee/dlhlp/2020-spring.php)** · Speech synthesis, voice conversion and separation — Hands-on audio generation foundations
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
  - **[CMU 16-385](http://16385.courses.cs.cmu.edu/)** · Homography, camera-model, two-view geometry and stereo lectures — The geometry behind AR and 3D reconstruction
  - **[Berkeley CS180/280A](https://cal-cs180.github.io/fa26/)** · Homography, stitching, RANSAC and NeRF projects — Classical and neural 3D in hands-on projects
  - **[Princeton COS 429](https://www.cs.princeton.edu/courses/archive/fall26/cos429/)** · Segmentation, tracking and 3D reconstruction — The classic vision tasks behind applications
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
  - **[Toronto CSC2541 (F24)](https://www.cs.toronto.edu/~bonner/courses/2024f/csc2541/)** · Guided and latent diffusion sessions — How image generators are steered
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
  - **[Stanford CS329X](https://web.stanford.edu/class/cs329x/)** · Human-AI interaction; building full-stack HAI systems — Designing and evaluating LLM interaction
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

- *University courses*
  - **[Stanford CS246](https://web.stanford.edu/class/cs246/)** · Recommender systems lectures — Collaborative filtering and latent factors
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
  - **[Stanford CS224G](https://web.stanford.edu/class/cs224g/)** · Iteration, evals, deployment, observability and data flywheels — Product loop for shipping LLM features
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Error analysis & eval flywheels — Turning production traces into living eval sets
  - **[People + AI Guidebook](https://pair.withgoogle.com/guidebook/)** · Feedback + Control chapter — Designing implicit and explicit user feedback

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
  - **[Stanford CS329M](https://sites.google.com/view/gottschlich/mp-stanford-cs-329m)** · Tour of the state of MP; nine-week MP project — Students build their own machine-programming system
- *Books*
  - **[AI Agents in Depth](https://github.com/bojieli/ai-agent-book)** · Ch. 5 · coding agents — The production view
  - **[Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/)** · Coding-agent system prompt teardowns — Real prompts from Claude Code, Codex and Cursor
  - **[Context Engineering with DSPy](https://www.oreilly.com/library/view/context-engineering-with/0642572261603/)** · Ch. 11 · optimising coding agents with DSPy — Automated prompt/context tuning for code agents
  - **[Beyond Vibe Coding](https://beyond.addy.ie/)** · The whole book · specs, review, testing with agents — The working practice around a coding agent
  - **[Vibe Coding (Kim & Yegge)](https://itrevolution.com/product/vibe-coding-book/)** · Inner, middle and outer loop chapters — Failure modes of coding agents and the habits that prevent them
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
- *Books*
  - **[DSPy Tutorials](https://dspy.ai/tutorials/)** · Optimising code-generation pipelines against unit-test metrics — Using execution checks as an automatic optimiser signal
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
  - **[MIT 6.7980](https://www.mit.edu/~gfarina/6S890)** · Normal-form and extensive-form games, equilibria — The game theory under multi-agent systems
  - **[Princeton ECE 524](https://sites.google.com/view/cjin/teaching/ece524)** · Game theory and multi-agent RL, Markov games — Multi-agent learning theory
  - **[Harvard CS 2880](https://cs288.hsites.harvard.edu/)** · Game theory and multiagent methods for social problems — Security games from the group that deployed them
  - **[UW CSE 599J1](https://courses.cs.washington.edu/courses/cse599j1/25au/)** · Multi-agent RL and human-AI coordination lectures — Multi-agent learning, not just orchestration
  - **[UIUC CS 598 (S25)](https://github.com/ulab-uiuc/CS598-Topics-in-LLM-Agents)** · Multi-agent, social and gaming agent sessions — Agents that interact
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

- *University courses*
  - **[Stanford CS222](https://joonspk-research.github.io/cs222-fall24/)** · Generative agent-based models; simulating societies — Taught by the author of Generative Agents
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

- *University courses*
  - **[MIT 6.7930](https://mlhcmit.github.io/)** · Whole course · clinical data, risk models, clinical LLMs — The standard graduate course on healthcare ML
  - **[Harvard CS 2880](https://cs288.hsites.harvard.edu/)** · AI and public-health project lectures — Deployed health interventions
  - **[Oxford DLH](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/dlhealthcare/)** · Clinical imaging and clinical-NLP modules — Deep learning on real medical data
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
  - **[Stanford CS123](https://cs123-stanford.readthedocs.io/en/latest/)** · Labs 1–6 on the Pupper robot — Taught by Google DeepMind robotics researchers
  - **[Stanford CS237A/AA274A](https://stanfordasl.github.io/PoRA-I/aa274a_aut2627/)** · Planning, perception, SLAM and localisation — Classical autonomy stack with ROS
  - **[Stanford CS237B/AA274B](https://web.stanford.edu/class/cs237b/)** · Learning-based manipulation and imitation learning — Robot learning taught by three leading labs
  - **[Stanford CS238V/AA228V](https://aa228v.stanford.edu/)** · Reachability and formal methods — Safety cases for robots and vehicles
  - **[MIT 6.4210](https://manipulation.csail.mit.edu/)** · Whole course · perception, planning and control for manipulation — The reference open text for robot manipulation
  - **[MIT 6.8200](https://pulkitag.github.io/6.8200/)** · Learning from demonstration and sim-to-real lectures — How robot policies actually get trained
  - **[CMU 16-831](https://16-831.github.io/fall24/)** · Imitation learning, sim-to-real and robot foundation-model lectures — RL methods tied to real robots
  - **[CMU 10-703](https://cmudeeprl.github.io/703website_f26/)** · Imitation learning, diffusion policies and sim-to-real lectures — Robot-learning applications of RL
  - **[CMU 11-777](https://cmu-multicomp-lab.github.io/mmml-course/fall2026/)** · Visual-language-action lecture — Where multimodal models meet robot control
  - **[Berkeley CS294-277](https://robots-that-learn.github.io/)** · Locomotion, navigation and dexterous-manipulation case studies — How learned robot skills are actually built
  - **[Cornell CS 4756/5756](https://www.cs.cornell.edu/courses/cs4756/2026sp/)** · Control, MPC and state-estimation lectures — The robotics around the learning
  - **[Michigan ROB 430/599](https://deeprob.org/w26/)** · Multi-sensor fusion lecture and final project — Perception for real robots
  - **[UW CSE 478](https://courses.cs.washington.edu/courses/cse478/26sp/)** · State estimation, planning and control blocks — The robotics stack beneath robot learning
  - **[ETH 263-5911](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2026S&ansicht=KATALOGDATEN&lerneinheitId=201901&lang=en)** · VLA and robot foundation-model lectures — Robotics in the foundation-model era
  - **[Georgia Tech CS 6476](https://dellaert.github.io/20F-6476/)** · Camera calibration, depth recovery and visual tracking — Vision foundations for mobile robots
  - **[Georgia Tech CS 8803](https://sites.google.com/view/gt-cs-8803-dlm)** · Perception, grasping, manipulation and TAMP — Full deep-learning-for-robotics syllabus
  - **[Edinburgh ARO](https://opencourse.inf.ed.ac.uk/ARO)** · Kinematics, control, motion planning and robot learning — Step-by-step path from equations to simulated manipulation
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

- *University courses*
  - **[ETH 263-3710](https://ait.ethz.ch/teaching/courses/2025-ss-machine-perception)** · Implicit surfaces and NeRF lecture — Neural 3D representations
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
  - **[Stanford CS224U](https://web.stanford.edu/class/cs224u/)** · Advanced behavioural evaluation unit — How to stress-test NLU systems beyond leaderboard numbers
  - **[Stanford CS321M](https://web.stanford.edu/class/cs321m/)** · Probabilistic models I–III; sample-efficient measurement — IRT and psychometrics applied to benchmarks
  - **[Berkeley CS194/294-267](https://rdi.berkeley.edu/understanding_llms/s24)** · Benchmarks, evals and machine-ethics lecture — How safety and capability are measured
  - **[Imperial COMP70016](https://www.imperial.ac.uk/computing/current-students/courses/70016/)** · LLM benchmarking and output evaluation — Comparative evaluation built into core NLP
  - **[Edinburgh ATNLP](https://opencourse.inf.ed.ac.uk/ATNLP)** · LLM evaluation, multilinguality and failure modes — Research-grade NLP perspective
- *Books*
  - **[Patterns, Predictions, and Actions](https://mlstory.org/)** · Datasets chapter — The holdout method, benchmark culture and why test sets wear out
  - **[Huyen · AI Engineering](https://github.com/chiphuyen/aie-book)** · Ch. 3 · evaluation methodology — Perplexity to AI judges, and what each can tell you
  - **[AI Snake Oil](https://press.princeton.edu/books/hardcover/9780691249131/ai-snake-oil)** · Predictive-AI and benchmark chapters — A trained scepticism about reported numbers
  - **[Mitchell · AI Guide](https://melaniemitchell.me/aibook/)** · Parts IV–V · evaluating understanding, analogy and common sense — A critical lens on claims of human-level benchmark performance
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
  - **[Stanford CS321M](https://web.stanford.edu/class/cs321m/)** · Reliability I–IV and measurement validity — When an eval number can be trusted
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
- *Essays & practitioner shelves*
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · Evals FAQ · LLM-as-judge · AI Evals course — The method
  - **[Hamel & Shankar evals](https://hamel.dev/blog/posts/evals-faq/)** · AI Evals course · CI/CD for agents, retrieval evals — The paid course's lessons on eval gates
  - **[Applied LLMs](https://applied-llms.org/)** · Tactical · evaluation and monitoring — Assertions first, a judge second
  - **[Eval CI & prompt versioning](https://www.promptfoo.dev/docs/integrations/ci-cd/)** · Promptfoo · CI/CD integration — An eval gate that blocks a regression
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
  - **[Stanford CS329T](https://web.stanford.edu/class/cs329t/)** · Systematic agent evaluation with LLM judges — Evaluation for each agent architecture is the course spine
  - **[Stanford CS238V/AA228V](https://aa228v.stanford.edu/)** · Falsification and failure probability estimation — Systematic search for failures in autonomous systems
  - **[MIT 6.S978](https://www.eecs.mit.edu/academics/subject-updates/subject-updates-fall-2026/)** · Evaluation, robustness and security of agentic applications — Treats agents as stochastic software to test
  - **[UIUC CS 598 (S25)](https://github.com/ulab-uiuc/CS598-Topics-in-LLM-Agents)** · Agent evaluation session — How agents are measured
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
  - **[Stanford CS329T](https://web.stanford.edu/class/cs329t/)** · Agent security · attacks and guardrails — Guest lecture with Fredrikson and Zou
  - **[TUM CIT4230002](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2025-26/robust-machine-learning/)** · Robustness and attacks on large language models — Connects classical adversarial ML to LLM jailbreaks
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
  - **[Stanford CS329D](https://thashim.github.io/cs329D/)** · Adversarial examples and data poisoning — Robustness threats seen as distribution shift
  - **[Stanford CS329X](https://web.stanford.edu/class/cs329x/)** · Safety and privacy in LLM use; overreliance and sycophancy — User-facing failure modes
  - **[Berkeley CS194/294-267](https://rdi.berkeley.edu/understanding_llms/s24)** · Adversarial robustness, trojans and unlearning lectures — LLM safety from the attack side
  - **[TUM CIT4230002](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2025-26/robust-machine-learning/)** · Adversarial attacks, defences and formal robustness certification — Rigorous verification-based view of model safety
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

- *University courses*
  - **[Stanford CS283](https://cs-ai-governance.github.io/cs-283-website/)** · EU and US law and policy; geopolitics — Taught jointly by law, political science and CS faculty
  - **[Stanford CS281](https://stanfordaiethics.github.io/)** · Fairness criteria and socio-technical analyses — Fairness as an engineering requirement
  - **[Princeton COS 534](https://www.cs.princeton.edu/courses/archive/spring26/cos534/)** · Fairness criteria, accountability and transparency — The measurement side of responsible AI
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
  - **[Stanford CS283](https://cs-ai-governance.github.io/cs-283-website/)** · Copyright, creativity and privacy lecture — IP and data rights as they affect builders
  - **[Stanford CS281](https://stanfordaiethics.github.io/)** · Differential privacy and federated learning — Privacy-preserving learning basics
  - **[MIT 6.7930](https://mlhcmit.github.io/)** · Privacy lecture · differential privacy, federated learning, synthetic data — Privacy where it is legally required
  - **[Berkeley CS294-288](https://www.sewonmin.com/courses/cs294_288/)** · Membership inference and training-data extraction sessions — What models memorise and how it leaks
  - **[UW CSE 599J (W24)](https://koh.pw/cse599j/)** · Memorisation, copyright and data-security readings — What models keep from their data
  - **[Oxford DLH](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/dlhealthcare/)** · Federated learning and differential-privacy lecture — Privacy-preserving training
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
  - **[CMU 11-777](https://cmu-multicomp-lab.github.io/mmml-course/fall2026/)** · Multimodal representation, fusion and alignment lectures — The taxonomy the field uses, from its authors
  - **[CMU 16-824](https://visual-learning.cs.cmu.edu/)** · Vision-language model lectures — CLIP-style models and visual prompting
  - **[UT Austin CS 395T](https://ut.philkr.net/advances_in_deeplearning/)** · Vision-language model lectures — From captioning to current VLMs
  - **[UT Austin CS 395T](https://www.cs.utexas.edu/~mooney/gnlp/)** · Vision-and-language paper sessions — Grounding from one of NLP's founders
  - **[Caltech EE/CS 182](https://www.cms.caltech.edu/academics/courses/eecnscsids-182)** · Language-and-vision model lectures — VLMs from a leading vision researcher
  - **[UW CSE 493G1/599G1](https://courses.cs.washington.edu/courses/cse493g1/26sp/)** · Multimodal foundation-model lecture — Taught by a vision-language researcher
  - **[Oxford Vision](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/vision/)** · Vision-and-language lecture — Captioning, VQA and large vision models
  - **[UIUC CS 444/ECE 494](https://slazebni.cs.illinois.edu/spring25/)** · Large vision-language models lecture — Where vision meets LLMs
  - **[EPFL EE-559](https://edu.epfl.ch/coursebook/en/deep-learning-EE-559)** · Multimodal models across vision, language and audio — Bridges modalities in one course
  - **[EPFL CS-461](https://edu.epfl.ch/coursebook/en/foundation-models-and-generative-ai-CS-461)** · Multimodal learning and scientific domains — Beyond text-only foundation models
  - **[EPFL CS-503](https://github.com/EPFL-VILAB/CS-503-FM-Homework)** · 4M-style multimodal foundation model notebook — Rare open implementation of an any-to-any multimodal model
  - **[Imperial COMP70010](https://www.imperial.ac.uk/computing/current-students/courses/70010/)** · Multimodal image and 3D generation — Cross-modal generative synthesis
- *Books*
  - **[Hands-On LLMs](https://www.llm-book.com/)** · Multimodal LLMs chapter — Practical
  - **[Foundations of Computer Vision](https://visionbook.mit.edu/)** · Representation learning and vision-and-language chapters — How a picture becomes something a language model can read
  - **[Hands-On Generative AI](https://github.com/genaibook/genaibook)** · CLIP and audio chapters — Text–image and speech models in practice
  - **[Vision Language Models](https://www.oreilly.com/library/view/vision-language-models/9798341624030/)** · The whole book · architectures, fine-tuning, deployment — The first practitioner book on VLMs
  - **[MiniMind (Repo)](https://github.com/jingyaogong/minimind)** · MiniMind-V extension — Attaching a vision encoder to your own small LM
  - **[LeRobot (Repo)](https://github.com/huggingface/lerobot)** · Vision-action conditioning pipelines — Connecting camera streams and language goals to control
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
  - **[Stanford CS237A/AA274A](https://stanfordasl.github.io/PoRA-I/aa274a_aut2627/)** · Advanced topics · imitation learning, VLAs, world models — Where learned robot policies enter
  - **[MIT 6.8300](https://www.scenerepresentations.org/courses/2026/spring/advances-in-cv/)** · Neural scene representations and vision for embodied agents — 3D-aware perception for planning and control
  - **[CMU 16-831](https://16-831.github.io/fall24/)** · Optimal control and deep model-based RL (Dreamer, TD-MPC) lectures — Planning with learned models for control
  - **[CMU 10-703](https://cmudeeprl.github.io/703website_f26/)** · Model-based RL, MCTS and video world-model lectures — World models taught as part of RL
  - **[Berkeley CS C280](https://cs280-berkeley.github.io/)** · 4D vision and world-model lectures — From 3D reconstruction to world models
  - **[Berkeley CS294-277](https://robots-that-learn.github.io/)** · Video world-model lecture — Prediction for control
  - **[NYU CSCI-GA 3033](https://nyu-robot-learning.github.io/deep-decision-making-2024/)** · Imitation learning and behaviour-cloning lectures — Behaviour cloning from a leading robot-learning lab
  - **[NYU DS-GA 3001 / CSCI-GA 3033](https://elvcourse.org/)** · 3D perception and foundation-model agent sessions — Embodied agents from the vision side
  - **[Cornell CS 4756/5756](https://www.cs.cornell.edu/courses/cs4756/2026sp/)** · Imitation learning, dynamics learning and visuomotor-policy lectures — Robot learning end to end
  - **[UT Austin CS 395T](https://www.cs.utexas.edu/~mooney/gnlp/)** · Robot instruction-following and navigation readings — Language for embodied agents
  - **[UW CSE 478](https://courses.cs.washington.edu/courses/cse478/26sp/)** · Perception and learning-from-demonstration block — Where learning enters a robot
  - **[UW CSE 579](https://courses.cs.washington.edu/courses/cse579/26sp)** · Imitation, inverse and offline RL blocks — The learning-from-data side of robot RL
  - **[Toronto CSC2626](https://csc2626.github.io/2026F_website/)** · Behaviour cloning, diffusion-policy and learning-from-video lectures — Imitation learning as robots now use it
  - **[Georgia Tech CS 8803](https://sites.google.com/view/gt-cs-8803-dlm)** · Large-scale representation learning for robotics — Where foundation models enter physical control
  - **[Imperial COMP70010](https://www.imperial.ac.uk/computing/current-students/courses/70010/)** · Embodied AI and Vision-Language-Action (VLA) models — Connects deep learning directly to embodied agents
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

- *University courses*
  - **[Stanford CS330](https://cs330.stanford.edu/)** · Lifelong learning; domain adaptation and generalisation — Continual learning from a meta-learning view
  - **[NYU DS-GA 3001 / CSCI-GA 3033](https://elvcourse.org/)** · Continual-learning sessions — One of few courses that treats it as a topic
  - **[KAIST CS576/AI602](https://github.com/sjhwang82/AdvancedML)** · Meta-learning and continual learning weeks — Frontier topics from Hwang's lab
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

367 courses across 36 universities and leading AI platforms. ★ = start here · 🆕 = new or newly public in 2025–26 · ▶ = lecture videos are public (sometimes from an earlier term than the one listed).

### What each school focuses on

Share of each school's topic coverage by part of the map (ML · DL · LM · LLM · Ladder · Apps · Cross-cuts · Frontier), with what it is known for. Schools are listed by number of courses.

| School | Courses | Known for | Focus | Where its courses sit |
| --- | --- | --- | --- | --- |
| Stanford ([course list](https://bulletin.stanford.edu/programs/CS-MS)) | 55 | LLMs from scratch, NLP, Agents, Vision, RL & robotics, Generative models | Stanford teaches the full stack from math (CS109, EE364A) through ML (CS229) to research-grade deep learning in NLP, vision, RL and generative models. Recent courses train LLMs from scratch (CS336) and build, evaluate and improve agents (CS329Z, CS329A, CS224V), with dedicated courses on human preferences, interpretability, measurement and safety. | LLM 24% · Apps 20% · ML 17% · DL 14% · Cross 12% · LM 6% |
| MIT ([course list](https://www.eecs.mit.edu/academics/undergraduate-programs/curriculum/6-4-artificial-intelligence-and-decision-making/)) | 24 | Math foundations, Deep learning & generative models, Efficient AI & hardware, Robotics & RL, NLP & LLM systems | MIT pairs famous open math courses (Strang's 18.06, 18.S096 matrix calculus) with a deep graduate core in ML, deep learning, RL and vision, and an unusually strong efficiency and robotics bench (Song Han, Sze & Emer, Tedrake). Recent subjects add LLM post-training, agent engineering and inference systems. | DL 30% · ML 28% · LLM 13% · Apps 13% · Frontier 5% |
| Carnegie Mellon ([course list](https://ml.cmu.edu/academics/machine-learning-masters-curriculum)) | 21 | ML systems, LLMs & NLP, Agents, ML theory & PGMs, Vision & robot learning, AI engineering in production | CMU has the broadest AI catalogue of any school here: a full ML core and theory track from the Machine Learning Department (10-301/601, 10-715, 10-708), the deepest ML-systems teaching (10-714, 15-442, 11-868, 10-605), LTI courses on LLMs, inference and agents (11-711, 11-667, 11-664, 11-768), and vision and robot learning from the Robotics Institute. | LLM 28% · DL 19% · Apps 15% · ML 13% · LM 12% · Cross 6% · Frontier 6% |
| UC Berkeley ([course list](https://www2.eecs.berkeley.edu/Courses/CS/)) | 17 | Deep RL & robotics, Agents & AI safety, Generative models & vision, NLP & data-centric LLMs, ML systems, Optimisation & theory | Berkeley's AI courses come straight out of its research labs: BAIR for deep RL, generative models, vision and robot learning (CS285, CS294-158, CS C280, Robots That Learn), the Sky/RISE lab for ML systems, and RDI for the agent and LLM-safety MOOCs. The core sequence CS188 → CS189 → CS182 is mathematically heavy, with optimisation (EECS 127) and learning theory (CS C281A) behind it. | ML 32% · DL 21% · LLM 15% · Apps 11% · Frontier 9% · Cross 8% |
| Harvard ([course list](https://seas.harvard.edu/computer-science/courses)) | 13 | RL theory, ML systems & efficiency, Agent systems, AI safety, Probability & statistics | Harvard's AI teaching runs from the gentle CS50 AI and Stat 110 through a theory-strong core (CS 1810, CS 2824 RL theory, Kakade's foundation-model training course) to systems: Kung's efficient-AI course, MLSysBook and the new agent-systems course CS 2680. AI safety (CS 2881R) is taught as a full graduate course. | LLM 32% · ML 29% · Apps 15% · Cross 10% · DL 7% |
| Princeton ([course list](https://www.cs.princeton.edu/courses/schedule)) | 12 | LLMs & NLP, ML & optimisation theory, RL theory, ML systems, Vision | Princeton is best known for LLM teaching: the COS 597G and 597R reading-list seminars and an NLP course co-taught by Tri Dao. Around them sit a math-first ML sequence (COS 302, 324, 511) and strong optimisation and RL theory from ECE (Chi Jin), plus systems-for-ML with Kai Li. | ML 30% · DL 24% · LM 18% · LLM 18% · Apps 6% |
| University of Cambridge ([course list](https://www.cst.cam.ac.uk/teaching/part-iii)) | 10 | Probabilistic & Bayesian ML, Information theory, Geometric DL, ML systems, DL theory | Cambridge's AI teaching blends David MacKay's information-theoretic and Bayesian heritage (4F13, MLBI) with Part III research modules spanning geometric deep learning (L65), ML systems (L46), RL (L171), explainability (L193) and deep learning theory (R252). | ML 33% · DL 24% · LLM 24% · LM 19% |
| ETH Zurich ([course list](https://www.vvz.ethz.ch/)) | 9 | Formal LLMs, Probabilistic AI, ML theory & guarantees, Optimisation, Robot learning | ETH Zurich is Europe's mathematical powerhouse: rigorous core ML, optimisation and probabilistic AI (Krause, Hofmann), formal-language-model LLMs with a free textbook (Cotterell, Sachan & Tramèr), guarantees/robustness, machine perception and robot foundation models. | ML 44% · DL 28% · Apps 12% · LM 8% |
| University of Edinburgh ([course list](https://opencourse.inf.ed.ac.uk/)) | 9 | NLP & LLMs, Speech recognition (ASR), Probabilistic ML, Causal inference, ML systems & practicals | Edinburgh's School of Informatics publishes one of Europe's richest OpenCourseWare AI catalogues: world-leading NLP and speech (FNLP, ANLP, ATNLP, ASR from CSTR), probabilistic ML (PML), causal inference (MCI), hands-on deep learning (MLP), ML systems (MLS) and robotics (ARO). | LM 33% · DL 20% · ML 13% · LLM 13% · Apps 13% · Cross 7% |
| University of Washington ([course list](https://www.cs.washington.edu/academics/courses/)) | 9 | LLM serving systems, Data-centric ML, NLP & reasoning agents, RL & robotics | University of Washington stands out for practical, frontier-aligned courses across the full stack: strong core ML/DL/NLP (CSE 446, 493G1, 447), Baris Kasikci's LLM serving seminar (CSE 599K), Ludwig Schmidt's data-centric ML, reasoning/agents (CSE 599H) and robotics. | LLM 36% · ML 14% · DL 14% · LM 11% · Apps 11% · Frontier 11% |
| Cornell ([course list](https://www.cs.cornell.edu/courseinfo/listofcscourses)) | 8 | ML foundations, RL theory, ML systems, NLP, Robot learning | Cornell combines some of the clearest ML/DL foundations anywhere (Weinberger's CS4780, Kuleshov's executable-notebook CS 5785, CS 4782) with unusually strong RL theory (CS 4789, CS 6789), modern NLP (lm-class), robot learning, and De Sa's advanced ML systems. | ML 28% · DL 28% · LLM 24% · LM 12% |
| EPFL ([course list](https://edu.epfl.ch/studyplan/en/master/computer-science/)) | 8 | Optimisation for ML, Modern NLP & LLMs, Multimodal foundation models, RL theory | EPFL excels at scalable ML, optimisation and modern language/multimodal models: Martin Jaggi's open CS-433 and OptML repos, Antoine Bosselut's Modern NLP (CS-552), Volkan Cevher's optimisation-lens RL and PhD LLM training (EE-568, EE-628), and VILAB's hands-on 4M multimodal labs. | DL 29% · ML 24% · LM 19% · LLM 14% · Frontier 14% |
| TU Munich ([course list](https://www.cs.cit.tum.de/en/daml/teaching/)) | 8 | 3D vision & Gaussian splatting, Deep learning, Graph ML, Deep generative models, Certified robustness | TU Munich is a European leader in 3D vision, geometric perception and graph/robust ML: Matthias Nießner and Angela Dai's I2DL and ADL4CV (3D deep learning & Gaussian splatting), Daniel Cremers' multiple-view geometry and dense vision, and Stephan Günnemann's GNNs, generative models and certified robustness. | DL 53% · ML 33% · Cross 13% |
| University of Toronto ([course list](https://www.cs.toronto.edu/)) | 8 | Deep learning fundamentals, Training dynamics, Generative AI, Statistical ML | Hinton's home department pairs Roger Grosse and Jimmy Ba's deep-learning lineage (CSC311 → CSC413/2516 → STA414) with graduate seminars on neural-network training dynamics, generative AI, large models and reinforcement learning. | DL 30% · ML 26% · LM 13% · LLM 13% · Apps 13% |
| University of Oxford ([course list](https://www.cs.ox.ac.uk/teaching/courses/)) | 7 | Geometric deep learning, Bayesian uncertainty, Deep NLP, Computer vision, Healthcare AI | Oxford's Department of Computer Science pairs Michael Bronstein's flagship Geometric Deep Learning (GeoDL) and Yarin Gal's Uncertainty in Deep Learning (UDL) with Deep NLP, modern computer vision and clinical AI. | DL 32% · ML 21% · Apps 21% · LM 16% · Cross 5% · Frontier 5% |
| Caltech ([course list](https://www.cms.caltech.edu/academics/courses)) | 6 | Learning theory, Statistical inference, Decision-making & bandits, LLMs | Caltech's AI teaching is small, rigorous and theory-first: Abu-Mostafa's classic Learning from Data (CS156) leads into statistical learning foundations (CS 165), algorithmic decision-making (CS 185), deep learning and LLMs. | ML 65% · DL 24% · LLM 6% · Frontier 6% |
| Columbia University ([course list](https://www.cs.columbia.edu/education/courses/)) | 6 | LLM theory & algorithms, NLP, Computer vision, AI-native systems | Columbia pairs Shree Nayar's physics-first First Principles of Computer Vision and John Hewitt's LLM-era NLP notes (COMS 4705) with unusually crisp theory and algorithms seminars on LLMs (Hsu, Andoni & Liberty) and AI-native hardware/serving systems. | LLM 58% · ML 21% · DL 11% · LM 5% · Apps 5% |
| Imperial College London ([course list](https://www.imperial.ac.uk/computing/current-students/courses/)) | 6 | Math for ML, Deep learning & flow matching, Reinforcement learning, ML systems & compilers, NLP | Imperial College London — home of the Mathematics for Machine Learning book — offers a tightly structured MSc sequence from MML (COMP70015) and ML (COMP70050) to flow-matching/VLA Deep Learning (COMP70010), roots-to-MuZero RL (COMP70028), LLM-era NLP (COMP70016) and ML compilers/hardware (COMP70114). | ML 35% · DL 18% · LLM 18% · LM 12% · Frontier 12% · Cross 6% |
| NYU ([course list](https://cs.nyu.edu/dynamic/courses/catalog/)) | 6 | Energy-based & self-supervised DL, NLP, Deep RL, Embodied vision | NYU anchors its teaching in Yann LeCun's energy-based and self-supervised deep learning view (DS-GA 1008), flanked by a clean graduate ML core, strong NLP from the Center for Data Science and Courant, and deep RL and embodied vision. | DL 25% · ML 20% · LM 20% · Frontier 20% · Apps 10% · LLM 5% |
| UCL × Google DeepMind | 6 | Reinforcement learning, Probabilistic & unsupervised ML, Kernel methods, Deep learning | UCL combines the Gatsby Computational Neuroscience Unit's rigorous probabilistic and kernel ML teaching (COMP0086, COMP0083) with its landmark DeepMind collaboration — both David Silver's classic RL course and DeepMind's modern 2021 RL series. | ML 67% · DL 33% |
| UT Austin ([course list](https://www.cs.utexas.edu/)) | 6 | NLP & grounded language, Deep learning, Reinforcement learning, ML foundations | UT Austin offers a compact, high-clarity graduate sequence: Greg Durrett's modular NLP course (CS388), Philipp Krähenbühl's deep learning classes (CS 394D, CS 395T), Peter Stone's RL, and Raymond Mooney's grounded NLP. | ML 24% · LM 24% · DL 18% · LLM 18% · Frontier 18% |
| University of Illinois Urbana-Champaign ([course list](https://siebelschool.illinois.edu/academics/courses)) | 6 | Computer vision, RL theory, LLM agents, GenAI systems, NLP | UIUC brings together Svetlana Lazebnik's deep computer vision (CS 444), Huan Zhang's broad ML-to-LLMs course (CS 446), Julia Hockenmaier's linguistically grounded NLP (CS 447), Nan Jiang's statistical RL theory (CS 542), and fresh graduate seminars on LLM agents and GenAI systems. | DL 24% · LM 19% · Apps 19% · ML 14% · LLM 14% |
| University of Michigan | 6 | Computer vision, Deep learning, LLM foundations, GenAI systems, Robot perception | Michigan is famous for Justin Johnson's EECS 498-007 (the direct successor to CS231n), backed by computer vision (EECS 442), robot perception (DeepRob), and recent graduate seminars on LLM foundations, learning theory, and GenAI serving systems. | DL 45% · LLM 30% · ML 10% · LM 10% · Apps 5% |
| Georgia Tech ([course list](https://mahdi-roozbahani.github.io/CS46417641-fall2026/)) | 5 | Applied ML, Computer vision, Robotics learning, NLP | Georgia Tech combines massive, engineering-oriented ML and vision teaching (CS 4641/7641, CS 4476/6476 with Judy Hoffman and Frank Dellaert) with solid NLP (CS 4650) and deep learning for robotics (CS 8803). | DL 31% · ML 23% · LM 23% · Apps 15% · Frontier 8% |
| National University of Singapore ([course list](https://www.comp.nus.edu.sg/~cs3244/)) | 4 | ML foundations, NLP, Deep learning, AI planning & RL | National University of Singapore's School of Computing provides a balanced Asian flagship curriculum from undergraduate ML (CS3244) and NLP (CS4248) through graduate deep learning (CS5242) and sequential planning/RL (CS4246). | ML 33% · DL 33% · LM 33% |
| University of Tübingen | 4 | Probabilistic ML, Math for ML, Deep learning, AI safety | Tübingen publishes some of the best open graduate AI lectures on YouTube: Ulrike von Luxburg's ML math, Philipp Hennig's Probabilistic ML, Andreas Geiger's Deep Learning, plus a dedicated open course on LLM and agent AI safety. | ML 38% · DL 38% · Cross 25% |
| National Taiwan University ([course list](https://speech.ee.ntu.edu.tw/~hylee/index.php)) | 3 | Generative AI & LLMs, AI agents, Speech & language processing, Visual explanations | National Taiwan University's Hung-yi Lee runs the most widely watched open AI/ML lecture series in Asia, rebuilt every year around Transformers, generative AI, RLHF, AI agents and speech/language processing, with full YouTube videos and public English slides. | Apps 50% · LM 40% · Ladder 10% |
| Tsinghua University ([course list](https://openpsi-project.github.io/DeepLearning2025/)) | 3 | Large language models, Deep learning, Open-weights LLM engineering | Tsinghua University (IIIS and the THUDM/GLM group) offers open English-slide deep learning (Yi Wu), a full graduate LLM course and open book (Jie Tang & Jinhua Du), and classical ML course materials. | LM 50% · ML 25% · DL 12% · LLM 12% |
| KAIST ([course list](https://gsai.kaist.ac.kr/academics/curriculum/)) | 2 | Frontier deep learning, Bayesian DL & continual learning, Probabilistic NLP | KAIST's Graduate School of AI and CS department emphasise research-frontier deep learning and probabilistic NLP: Sung Ju Hwang's paper-driven Advanced Deep Learning (covering Bayesian DL, diffusion, LLMs and continual learning) and Alice Oh's ML for NLP. | ML 29% · DL 29% · LM 29% · Frontier 14% |
| Johns Hopkins ([course list](https://www.cs.jhu.edu/)) | 1 | Self-supervised NLP, Language models, Speech & language | Johns Hopkins' CLSP is a historic centre for speech and NLP; Daniel Khashabi's 601.471/671 teaches language models from first principles as self-supervised learners with public slides and videos. | LM 67% · LLM 33% |
| Mila · Université de Montréal ([course list](https://mila.quebec/en)) | 1 | Representation learning, Generative models, Self-supervised learning | Mila and Université de Montréal — Bengio's institute — teach deep representation learning at research depth through Aaron Courville's IFT6135 covering optimisation, architectures, generative models and SSL. | DL 100% |
| UMass Amherst ([course list](https://www.cics.umass.edu/academics/courses)) | 1 | NLP & LLMs, Interpretability, Fine-tuning & prompting | UMass Amherst has deep NLP roots, represented here by Mohit Iyyer's widely watched CS685 recorded course covering LLM fine-tuning, PEFT, prompting, evaluation and interpretability. | LLM 67% · LM 33% |
| University of Amsterdam ([course list](https://uvadlc.github.io/)) | 1 | PyTorch & JAX tutorials, Deep generative models, Transformers & GNNs | University of Amsterdam's UvA Deep Learning notebooks (DL1/DL2) are one of the cleanest open PyTorch and JAX tutorial suites on the web, covering optimisation, CNNs, Transformers, GNNs and deep generative models. | DL 75% · LM 25% |
| University of Geneva ([course list](https://fleuret.org/dlc/)) | 1 | Deep learning fundamentals, PyTorch from scratch, Visual intuition | University of Geneva is represented by François Fleuret's self-contained Deep Learning Course (formerly EPFL EE-559): crisp visual intuition, PyTorch practicals, and the companion Little Book of Deep Learning. | DL 75% · LM 25% |
| University of Pennsylvania ([course list](https://www.cis.upenn.edu/)) | 1 | LLMs, RAG & agents, Adaptation | Penn's CIS 7000 packages the modern LLM stack — architecture, pretraining, adaptation, RAG and agents — into a clean graduate syllabus with public slides and homework. | LM 50% · LLM 25% · Apps 25% |
| University of Waterloo ([course list](https://cs.uwaterloo.ca/current-graduate-students/courses)) | 1 | Foundation models, Multimodal LLMs, Diffusion | Waterloo's CS886 seminar surveys modern foundation models across language, vision-language and diffusion with open recordings. | DL 33% · LM 33% · Frontier 33% |

### Stanford

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Stanford CS336 · Language Modeling from Scratch](https://cs336.stanford.edu/) ▶ | Tatsunori Hashimoto & Percy Liang · Spring 2026 | advanced | Tokenizers → Resource accounting & architectures → MoE & attention alternatives → GPUs, TPUs & Triton kernels → Parallelism → Scaling laws & inference → Data filtering & mixing → SFT, RLHF & RLVR | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning · The Transformer · Tokenization · Pretraining & synthetic data · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Mixture of experts · Scaling laws & compute budgets · Distributed training & precision · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · GPU performance & the roofline · Kernels & FlashAttention · Memory maths & the KV cache · Serving: batching, paging, prefix caching · Decoding, sampling & speculation · Benchmarks & contamination | A1 and A2 plus their lectures; A3–A5 are a next project. |
| ★ [Stanford CME295 · Transformers & Large Language Models](https://cme295.stanford.edu/syllabus/) ▶ | Afshine & Shervine Amidi · Autumn 2026 | intermediate | Transformers → Large language models → LLM training → RL with LLMs → LLM systems → AI agents → LLM evaluation → Diffusion LLMs | Reinforcement learning fundamentals · The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Position & long context · Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning · Distillation & small models · Decoding, sampling & speculation · In-context learning & emergence · Context engineering · Tool use & the agent loop · Benchmarks & contamination · Error analysis & LLM judges · Agent evaluation & reliability · Diffusion language models | L3, L6 and L7 earn their time; the rest is the map you consult. |
| 🆕 [Stanford CS329Z · Engineering AI Agents](https://cs329z.stanford.edu/) ▶ | Diyi Yang, Michael Ryan & John Yang · Fall 2026 | intermediate | LLMs from a builder's view → RAG → Tools & function calling → Frameworks & design patterns → Agent memory & multi-agent → Data for agents → Evaluation & LLM judges → Safety, coding & personal agents | Search & retrieval · RAG pipelines · Coding-agent harnesses · Agent evaluation & reliability · Prompt injection & agent security | The lectures that match what you are building. |
| 🆕 [Stanford CS329A · Self-Improving AI Agents](https://cs329a.stanford.edu/) ▶ | Aakanksha Chowdhery & Azalia Mirhoseini · Autumn 2025 | advanced | Test-time compute scaling → Verification & tool feedback → Multi-step reasoning & planning → RL at scale → Open-ended self-improvement → Deep research agents → Memory-augmented agents → Long-horizon agent evaluation | Training agents (agentic RL) · Loop engineering · Deep research & self-improving agents · Continual-learning & ephemeral software · Automated research & open-ended discovery | The loop and self-improvement lectures, after you have built one agent. |
| [Stanford CS224n · Natural Language Processing with Deep Learning](https://web.stanford.edu/class/cs224n/) ▶ | Diyi Yang & Yejin Choi (2026); Christopher Manning (2024 recordings) · Winter 2026 | intermediate | Word vectors → Backprop & neural nets → Language models & RNNs → Transformers → Pretraining → Post-training: SFT, RLHF, DPO → Agents, tools & RAG → Reasoning & evaluation | Classical NLP, linguistics & lexical IR · Embeddings & vector spaces · Neural LMs, seq2seq & attention · Pretrain-then-finetune: BERT, GPT, T5 | Word vectors, RNN/seq2seq and the Transformer lectures. |
| [Stanford CS231n · Deep Learning for Computer Vision](https://cs231n.github.io/) ▶ | Fei-Fei Li, Ehsan Adeli & Justin Johnson · Spring 2026 | intermediate | Image classification & linear classifiers → Optimisation & backprop → Neural networks → CNNs & architectures → Training neural networks → RNNs & Transformers → Detection & segmentation → Generative & self-supervised models | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language & omni models | The optimisation and backprop notes. |
| [Stanford CS229 · Machine Learning](https://cs229.stanford.edu/) ▶ | Chris Ré & Tengyu Ma (2026); Andrew Ng (2018 recordings) · Spring 2026 | intermediate | Linear & logistic regression → GLMs → Generative learning algorithms → Kernels & SVMs → Neural networks → Bias-variance & regularisation → Clustering, EM & PCA → Reinforcement learning | Linear algebra, calculus & optimization · Probability, information & loss · Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML · Causal inference, DAGs & counterfactuals | Use the notes for the piece you need. |
| [Stanford CS230 · Deep Learning](https://cs230.stanford.edu/) ▶ | Andrew Ng & Kian Katanforoosh · Autumn 2025 | intro | Neural network basics → Improving deep networks → Structuring ML projects → Convolutional networks → Sequence models → Project strategy & guest talks | Core architectures: MLP, CNN, RNN, residual | The project-strategy lectures; overlaps CS229 + CS231n. |
| [Stanford CS25 · Transformers United](https://web.stanford.edu/class/cs25/) ▶ | Seminar: guest speakers · Spring 2026 (V6) | intermediate | Transformer overview → JEPA & world modelling → SSMs vs. Transformers → Scaling training → Future of pretraining → Generalisation & in-context learning → Multimodal models → Production inference | Hybrid & sub-quadratic architectures · Mechanistic interpretability · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | One talk when a frontier topic matters. |
| [Stanford CS234 · Reinforcement Learning](https://web.stanford.edu/class/cs234/) ▶ | Emma Brunskill · Winter 2026 | intermediate | MDPs & planning → Policy evaluation → Q-learning & function approximation → Policy search → Offline RL & imitation → RLHF → Bandits & exploration → MCTS & alignment | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization | Only if RL becomes your edge; CME295 L4 substitutes. |
| [Stanford CS224R · Deep Reinforcement Learning](https://cs224r.stanford.edu/) ▶ | Chelsea Finn · Spring 2026 | advanced | Imitation learning → Policy gradients & actor-critic → Q-learning & offline RL → Reward learning → RL for LLMs → Model-based RL → Multi-task & meta-RL → RL for robots & VLAs | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | The imitation and policy-gradient lectures. |
| [Stanford CS236 · Deep Generative Models](https://deepgenerativemodels.github.io/) ▶ | Stefano Ermon · Autumn 2023 | advanced | Autoregressive models → Variational autoencoders → Normalizing flows → GANs → Energy-based models → Score-based & diffusion models → Evaluation of generative models | Deep generative models: VAE, GAN, flows & diffusion | After the core stack, if generation is your direction. |
| 🆕 [Stanford CME296 · Diffusion & Large Vision Models](https://cme296.stanford.edu/) ▶ | Afshine & Shervine Amidi · Spring 2026 | intermediate | Diffusion & DDPM → Score matching → Flow matching → Latent diffusion & guidance → U-Net & DiT architectures → Training & alignment → Evaluation → Video & trending topics | Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The diffusion lectures, as the fast route into image generation. |
| [Stanford CS149 · Parallel Computing](https://gfxcourses.stanford.edu/cs149/) ▶ | Kayvon Fatahalian & Kunle Olukotun · Fall 2025 | intermediate | Multi-core & SIMD → Scheduling & locality → GPUs & CUDA → Data-parallel thinking → DNNs on GPUs → Accelerators & DSLs → Datacenter AI serving → Coherence & synchronisation | GPU performance & the roofline | The GPU lectures, if kernels stop making sense. |
| [Stanford CS276 · Information Retrieval and Web Search](https://web.stanford.edu/class/cs276/) | Christopher Manning & Pandu Nayak · Spring 2019 | intermediate | Inverted indexes → Index compression → Vector space scoring → BM25 & probabilistic IR → Evaluation & NDCG → Learning to rank → Link analysis & crawling → Question answering | Search & retrieval | The scoring and evaluation lectures. |
| [Stanford CS221 · Artificial Intelligence: Principles and Techniques](https://cs221.stanford.edu/) ▶ | Percy Liang and colleagues · Autumn 2026 | intro | Machine learning → Search → Reinforcement learning → Games → Bayesian networks → Logic → AI & society | Trees, ensembles & tabular ML · Reinforcement learning fundamentals | The MDP and learning modules. |
| [Stanford CS109 · Probability for Computer Scientists](https://web.stanford.edu/class/cs109/) ▶ | Chris Gregg (2026); Chris Piech (2022 recordings) · Autumn 2026 | intro | Counting & conditional probability → Random variables → Continuous & Gaussian RVs → Probabilistic models & inference → Central limit theorem → Information theory → MLE & logistic regression → Deep learning & diffusion | Probability, information & loss | The whole course if probability is your gap. |
| [Stanford EE364A · Convex Optimization I](https://ee364a.stanford.edu/) ▶ | Stephen Boyd (2023 recordings); Logan Bell & Nikhil Devanathan (Summer 2026) · Summer 2026 | advanced | Convex sets → Convex functions → Convex optimisation problems → Duality → Approximation & fitting → Statistical estimation → Unconstrained minimisation → Interior-point methods | Optimisation & training stability | The first six lectures, with ch. 2–5 of the book. |
| [Stanford CS324 · Large Language Models](https://stanford-cs324.github.io/winter2022/) | Percy Liang, Tatsunori Hashimoto & Christopher Ré · Winter 2022 | intermediate | Capabilities → Harms → Data → Security & legality → Modeling & training → Parallelism & scaling laws → Selective architectures → Adaptation | Pretraining & synthetic data · Parameter-efficient fine-tuning | The data and adaptation notes. |
| [Stanford CS329S · Machine Learning Systems Design](https://stanford-cs329s.github.io/) | Chip Huyen · Winter 2022 | intermediate | ML systems overview → Training data → Feature engineering → Model development → Offline evaluation → Deployment → Monitoring & distribution shift → ML infrastructure | Model selection, calibration & evaluation · Observability & tracing | The lecture notes on data shift and monitoring. |
| [Stanford CS329H · Machine Learning from Human Preferences](https://web.stanford.edu/class/cs329h/) ▶ | Sanmi Koyejo · Autumn 2026 | advanced | Choice models & Bradley-Terry → Reward models → Learning from preferences → Efficient elicitation → RLHF, DPO & RLAIF → Assistance games & bandits → Bounded rationality → Social choice & fairness | Preference alignment: RLHF, DPO | The RLHF and DPO lectures. |
| [Stanford CS120 · Introduction to AI Safety](https://stanford-cs120.github.io/fall2026/) | Zachary Robertson (2026); Max Lamparth earlier · Fall 2026 | intro | Defining safe AI → Assurance claims → Proxies & Goodhart → Robustness off-distribution → Reward hacking → Goal misgeneralisation → Human feedback & pluralism → Evaluation validity & red teaming | Mechanistic interpretability · Guardrails & safety training | The interpretability and robustness lectures. |
| 🆕 [Stanford CS146S · The Modern Software Developer](https://themodernsoftware.dev/) | Mihail Eric · Fall 2026 | intro | Coding LLM fundamentals → MCP & agent context → Agent skills → Spec-driven development → Loop engineering → The software factory | Context engineering · Protocols & skills: MCP, A2A · Coding-agent harnesses | The assignments; they are public. |
| 🆕 [Stanford CS221M · Mechanistic Interpretability](https://cs221m.github.io/) | Thomas Icard, Atticus Geiger, Amir Zur & Jing Huang · Spring 2026 | advanced | Language model review → Behaviour & input attribution → Probing → Causal interventions & steering → Causal abstraction → Causal mediation → Automated interpretability | Mechanistic interpretability | The slides and notebooks on interventions. |
| 🆕 [Stanford CS224V · Agentic AI: conversational agents grounded in knowledge](https://web.stanford.edu/class/cs224v/) | Monica Lam · Autumn 2026 | advanced | Knowledge curation → Accountable AI with SMT → Constraint-satisfaction retrievers → RAG without hallucination → ReAct over knowledge graphs → Hybrid data querying → Deep research agents → Agent context management | RAG pipelines · Query understanding & agentic RAG | The retrieval and hallucination lectures. |
| [Stanford CS123 · A Hands-On Introduction to Building AI-Enabled Robots](https://cs123-stanford.readthedocs.io/en/latest/) | Jie Tan, Stuart Bowers & Karen Liu · Fall 2026 | intro | ROS & PD control → Forward kinematics → Inverse kinematics & walking → RL for locomotion → Onboard computer vision → Robot foundation models & HRI | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants | The RL-for-locomotion and foundation-model labs. |
| [Stanford CS124 · From Languages to Information](https://web.stanford.edu/class/cs124/) | Dan Jurafsky · Winter 2026 | intro | Tokenisation & edit distance → N-gram language models → Text classification → Information retrieval → Embeddings → Neural nets & LLMs → Speech & ASR → Recommenders & PageRank | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Embeddings & vector spaces | The n-gram, embeddings and IR lectures; pairs with the free SLP3 textbook. |
| [Stanford CS131 · Computer Vision: Foundations and Applications](https://stanford-cs131.github.io/spring2026/) | Juan Carlos Niebles, Adrien Gaidon & Silvio Savarese · Spring 2026 | intro | Image formation → Filters & edges → Local features & fitting → Camera models & calibration → Multi-view geometry → ML for vision → Motion & optical flow | Computer vision & 3D: ViT, detection, SAM & 3DGS | Filters, features and multi-view geometry before CS231n. |
| [Stanford CS283 · Governing Artificial Intelligence: Law, Policy, and Institutions](https://cs-ai-governance.github.io/cs-283-website/) | Nate Persily, Rob Reich, Anka Reuel & Sanmi Koyejo · Autumn 2026 | intro | Technical foundations → Agents & evaluations → Fairness & bias → Copyright & privacy → Harms & existential risk → EU & US policy → China & geopolitics → Labour & antitrust | AI governance, regulation, IP & auditability · Privacy, PII, confidential AI & unlearning | The AI evaluations, copyright/privacy and EU and US law lectures. |
| [Stanford CS205L · Continuous Mathematical Methods with an Emphasis on Machine Learning](https://web.stanford.edu/class/cs205l/) | Ron Fedkiw · Winter 2026 | intermediate | Linear systems → Understanding matrices → Least squares & SVD → Regularisation → Nonlinear systems → Computing derivatives → Descent & momentum methods | Linear algebra, calculus & optimization · Optimisation & training stability | Least squares, regularisation and the derivatives/descent units. |
| [Stanford CS222 · AI Agents and Simulations](https://joonspk-research.github.io/cs222-fall24/) | Joon Sung Park · Fall 2024 | intermediate | History of simulations → Cognitive architectures → Architecting generative agents → Interactive worlds → Believability vs. accuracy → Models of individuals → Generative agent-based models → Ethics & limitations | Agent memory · Multi-agent social, market & user simulations | Architecting generative agents and the memory assignment. |
| [Stanford CS224G · Building and Scaling LLM Applications](https://web.stanford.edu/class/cs224g/) | John Whaley & Jan Jannink · Winter 2026 | intermediate | Modern LLM stack → Reasoning models → Context engineering & RAG → Agentic workflows → Code generation → Agent memory & data → Realtime voice AI → Safety & guardrails | Prompt, RAG or fine-tune? Adapting a model to your product · Workflow patterns, durable execution & human-in-the-loop · Data flywheels, HITL & continuous improvement | The context engineering, agentic workflow and evaluation slide decks. |
| [Stanford CS224S · Spoken Language Processing](https://web.stanford.edu/class/cs224s/) | Andrew Maas & Tolúlọpẹ́ Ògúnrẹ̀mí · Spring 2025 | intermediate | Phonetics & acoustics → Text-to-speech → Neural speech synthesis → Dialog systems → ASR: HMMs to CTC → Modern ASR & Whisper → Speech foundation models → LLM spoken dialog | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | The ASR, neural TTS and LLM spoken-dialog lectures. |
| [Stanford CS237A/AA274A · Principles of Robot Autonomy I](https://stanfordasl.github.io/PoRA-I/aa274a_aut2627/) | Somil Bansal · Fall 2026 | intermediate | Robot geometry & frames → Motion planning: A*, RRT → Trajectory optimisation & tracking → Sensors & camera models → Learned perception → SLAM & pose graphs → Kalman & particle filters → VLAs & world models | Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | Planning, SLAM and filtering lectures; the last lecture surveys VLAs and world models. |
| [Stanford CS238/AA228 · Decision Making under Uncertainty](https://aa228.stanford.edu/) | Mykel Kochenderfer · Fall 2026 | intermediate | Probabilistic reasoning → Bayesian networks → Decision theory & influence diagrams → MDPs & dynamic programming → Online planning & policy search → Reinforcement learning → POMDPs | Bayesian inference, graphical models & MCMC · Reinforcement learning fundamentals | The MDP, RL and POMDP chapters of the free textbook. |
| [Stanford CS246 · Mining Massive Data Sets](https://web.stanford.edu/class/cs246/) ▶ | Jure Leskovec · Winter 2026 | intermediate | MapReduce & Spark → Frequent itemsets → Locality-sensitive hashing → Clustering & dimensionality reduction → Recommender systems → PageRank & graphs → Data streams → Bandits & advertising | Clustering, mixture models & EM · Search & retrieval · Search, recommendations & conversational commerce | LSH, recommenders and dimensionality reduction; public videos are the MMDS MOOC. |
| [Stanford CS281 · Ethics of Artificial Intelligence](https://stanfordaiethics.github.io/) | Carlos Guestrin · Spring 2026 | intermediate | Fairness criteria → Fair learning via constraints → Bias in NLP → Explainability: LIME & SHAP → Concept & counterfactual explanations → Differential privacy → Federated learning → LLMs & AI ethics | Feature engineering, data & explainability · AI governance, regulation, IP & auditability · Privacy, PII, confidential AI & unlearning | The explainability and differential-privacy lectures. |
| [Stanford CS329T · Trustworthy Machine Learning](https://web.stanford.edu/class/cs329t/) | Anupam Datta & John Mitchell · Fall 2025 | intermediate | Foundation model basics → Prompting & RAG → AI agent foundations → Agent evaluation & LLM judges → MCP & tool design → Data curation & RL → Agent security → Multimodal agents | Protocols & skills: MCP, A2A · Agent evaluation & reliability · Prompt injection & agent security | The agent evaluation, MCP tool-description and agent security lectures. |
| [Stanford CS361/AA222 · Engineering Design Optimization](https://aa222.stanford.edu/) | Mykel Kochenderfer · Spring 2026 | intermediate | Derivatives & gradients → Local descent → First- & second-order methods → Stochastic & population methods → Constrained optimisation → Surrogate models → Probabilistic surrogate optimisation | Bandits, exploration & Bayesian optimization · Optimisation & training stability | The surrogate models and probabilistic surrogate optimisation chapters (Bayesian optimisation). |
| [Stanford CS520 · Knowledge Graphs](https://web.stanford.edu/class/cs520/) ▶ | Vinay Chaudhri, Naren Chittar & Michael Genesereth · Spring 2021 | intermediate | What is a knowledge graph → Data models & query languages → Schema design → KGs from structured data → KGs from text → Inference & GNNs → Use cases at scale | GraphRAG & structured knowledge | The data-model, construction and inference weeks; recordings are on YouTube. |
| [Stanford EE278 · Probability and Statistical Inference](https://web.stanford.edu/class/ee278/) | Ayfer Özgür & Tsachy Weissman · Fall 2026 | intermediate | Hypothesis testing & classification → ERM & generalisation → MMSE & linear estimation → Gaussian models & PCA → Kalman filtering → Random processes & Wiener filtering | Probability, information & loss · Time series, state spaces & forecasting | Testing, ERM and estimation lectures; skip the signal-processing tail. |
| [Stanford CS224U · Natural Language Understanding](https://web.stanford.edu/class/cs224u/) ▶ | Christopher Potts · Spring 2023 | advanced | Contextual word representations → Sentiment & domain adaptation → Information retrieval → Retrieval-augmented in-context learning → Behavioural evaluation → Analysis & interpretability methods → Metrics & experiment design | Mechanistic interpretability · RAG pipelines · Benchmarks & contamination | The retrieval-augmented in-context learning and analysis-methods units. |
| [Stanford CS224W · Machine Learning with Graphs](https://web.stanford.edu/class/cs224w/) ▶ | Jure Leskovec · Fall 2026 | advanced | Node embeddings → Graph neural networks → GNN theory & expressiveness → Graph transformers → Knowledge graphs → Relational deep learning → Generative graph models | Graph neural networks & geometric deep learning · GraphRAG & structured knowledge | The GNN lectures through graph transformers; add the knowledge-graph lectures if you build GraphRAG. |
| [Stanford CS228 · Probabilistic Graphical Models](https://ermongroup.github.io/cs228/) | Stefano Ermon · Winter 2024 | advanced | Bayesian networks → Undirected models → Exact inference & message passing → Sampling methods → MAP inference → Parameter & structure learning → Variational inference | Bayesian inference, graphical models & MCMC · Deep generative models: VAE, GAN, flows & diffusion | The free course notes; read inference and variational inference before deep generative models. |
| [Stanford CS229M/STATS214 · Machine Learning Theory](https://web.stanford.edu/class/stats214/) | Tengyu Ma · Autumn 2021 | advanced | Uniform convergence → Generalisation bounds → Non-convex optimisation → Neural tangent kernel → Implicit regularisation → Unsupervised learning theory → Domain adaptation | Statistical learning theory & double descent · Deep learning theory: NTK, μP & feature learning | Read the scribe notes for uniform convergence, NTK and implicit regularisation. |
| [Stanford CS229S · Systems for Machine Learning](https://cs229s.stanford.edu/fall2024/) | Azalia Mirhoseini · Fall 2024 | advanced | Transformer architecture → Hardware-aware algorithms → CUDA & GPU programming → Efficient attention → Quantisation, sparsity & pruning → PEFT → SSMs & linear attention → Serving, MoE & parallelism | GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching | Hardware-aware design, efficient attention, quantisation and serving lectures; slides are public. |
| [Stanford CS231A · Computer Vision, From 3D Perception to 3D Reconstruction and Beyond](https://web.stanford.edu/class/cs231a/) | Silvio Savarese & Jeannette Bohg · Spring 2025 | advanced | Camera models & calibration → Single-view metrology → Epipolar geometry & stereo → Structure from motion → Representation learning → Depth & optical flow → Optimal estimation → NeRF & Gaussian splatting | Computer vision & 3D: ViT, detection, SAM & 3DGS | Epipolar geometry and SfM lectures, then NeRF and Gaussian splatting. |
| [Stanford CS237B/AA274B · Principles of Robot Autonomy II](https://web.stanford.edu/class/cs237b/) | Jeannette Bohg, Marco Pavone & Dorsa Sadigh · Winter 2025 | advanced | ML for robotics → MDPs & intro RL → RL for robot control → Learning-based perception → Grasping & manipulation → Imitation learning → Learning from human feedback → Shared autonomy | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants | The imitation learning and learning-from-human-feedback lectures. |
| [Stanford CS238V/AA228V · Validation of Safety Critical Systems](https://aa228v.stanford.edu/) | Sydney Katz · Winter 2027 | advanced | Property specification → Temporal logic → Optimisation-based falsification → Failure probability estimation → Importance sampling & MCMC → Reachability analysis → Explainability | Embodied robotics & spatial/XR assistants · Agent evaluation & reliability | Falsification and failure-probability estimation sections. |
| 🆕 [Stanford CS321M · AI Measurement Science](https://web.stanford.edu/class/cs321m/) ▶ | Sanmi Koyejo · Spring 2026 | advanced | Measurement foundations → IRT & Bradley-Terry models → Sample-efficient evaluation → Scaling laws → Reliability & noise → Measurement validity → Evaluation ecosystem → Measurement for governance | Scaling laws & compute budgets · Benchmarks & contamination · Error analysis & LLM judges | The probabilistic models, reliability and validity lectures. |
| [Stanford CS329D · Machine Learning Under Distributional Shifts](https://thashim.github.io/cs329D/) | Tatsunori Hashimoto · Spring 2023 | advanced | Taxonomy of shifts → Covariate & label shift → Domain adaptation theory → Neural domain adaptation → Causality & robustness → Minimax & DRO → Adversarial examples & poisoning | Model selection, calibration & evaluation · Guardrails & safety training | Taxonomy, covariate/label shift and domain adaptation readings. |
| [Stanford CS329M · Machine Programming](https://sites.google.com/view/gottschlich/mp-stanford-cs-329m) | Justin Gottschlich · Autumn 2026 | advanced | Fundamentals of machine programming → State of MP tools → First principles of ML/MP → Software systems & data → Checkpoint project demos → Future of programming | Coding-agent harnesses | The fundamentals and state-of-MP lectures, then build the project. |
| [Stanford CS329X · Human-Centered LLMs](https://web.stanford.edu/class/cs329x/) | Diyi Yang · Fall 2026 | advanced | LLM crash course → Learning from human preferences → Data for LLMs → Human-AI interaction → Evaluating human-AI interaction → Human-agent collaboration → AI companions → Sycophancy & overreliance | Preference alignment: RLHF, DPO · AI product & UX: streaming, generative UI, trust · Guardrails & safety training | The human-AI interaction evaluation and overreliance/sycophancy lectures. |
| [Stanford CS330 · Deep Multi-Task and Meta Learning](https://cs330.stanford.edu/) ▶ | Chelsea Finn · Fall 2023 | advanced | Multi-task learning → Transfer learning & fine-tuning → Black-box meta-learning & ICL → Optimisation-based meta-learning → Few-shot pre-training → Bayesian meta-learning → Lifelong learning → Domain generalisation | Self-supervised & contrastive learning · In-context learning & emergence · Continual learning & test-time training | Multi-task, transfer and black-box meta-learning lectures; the 2022 recordings are public. |
| [Stanford STATS315A · Modern Statistical Learning](https://web.stanford.edu/class/stats315a/) | Brian Trippe · Winter 2026 | advanced | Linear models → Trees & forests → Deep neural networks → Cross-validation & calibration → Conformal prediction → Stochastic optimisation → VAEs & diffusion → Language models | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Deep generative models: VAE, GAN, flows & diffusion | The model evaluation block (cross-validation, calibration, conformal). |

### MIT

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [MIT 18.06 · Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/) ▶ | Gilbert Strang · OCW (18.06SC) | intro | Elimination & LU → Vector spaces & subspaces → Orthogonality & least squares → Determinants → Eigenvalues & diagonalisation → Positive definite matrices → Singular value decomposition | Linear algebra, calculus & optimization | Lectures 1–21 and 29 (SVD). |
| [MIT 18.065 · Matrix Methods in Data Analysis, Signal Processing, and Machine Learning](https://ocw.mit.edu/courses/18-065-matrix-methods-in-data-analysis-signal-processing-and-machine-learning-spring-2018/) ▶ | Gilbert Strang · OCW Spring 2018 | intermediate | Column space & factorisations → Eigenvalues & SVD → Low-rank approximation & PCA → Norms & least squares → Randomised linear algebra → Gradient descent & SGD → Neural nets & backprop | Linear algebra, calculus & optimization · Optimisation & training stability | The SVD, low-rank and gradient-descent lectures. |
| [MIT 6.041 · Probabilistic Systems Analysis and Applied Probability](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/) ▶ | John Tsitsiklis · OCW (6.041SC) | intro | Probability models & conditioning → Discrete random variables → Continuous random variables → Limit theorems → Bayesian inference → Classical statistics → Markov chains | Probability, information & loss | Units 1–2 and the inference unit. |
| [MIT 6.390 · Introduction to Machine Learning](https://introml.mit.edu/) | Shen Shen · Fall 2026 | intro | Regression → Gradient descent → Classification → Features → Neural networks → CNNs → Transformers → Reinforcement learning | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Backprop & autograd · The Transformer | The notes; they are short and current. |
| [MIT 6.7960 · Deep Learning](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/) ▶ | Phillip Isola & Kaiming He (2026); Sara Beery & Omar Khattab earlier · Fall 2026; Fall 2024 recordings | advanced | Training neural nets → Approximation & generalisation theory → Architectures: CNNs, GNNs, Transformers → Representation learning → Generative models → Transfer & OOD generalisation → Scaling laws & language models → Inference methods | Model selection, calibration & evaluation · Optimisation & training stability · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | The generalisation and generative-model lectures. |
| ★ 🆕 [MIT 6.S184 · Introduction to Flow Matching and Diffusion Models](https://diffusion.csail.mit.edu/) ▶ | Peter Holderrieth & Ezra Erives · January 2026 | intermediate | Flow & diffusion via ODEs/SDEs → Probability paths → Flow matching training → Score matching & diffusion → Conditional generation & guidance → Architectures for image generation | Deep generative models: VAE, GAN, flows & diffusion · Diffusion language models | All of it: six lectures and three labs. |
| 🆕 [MIT MAS.S60 · How to AI (Almost) Anything](https://mit-mi.github.io/mmai-course/spring2026/) ▶ | Paul Liang, Dimitris Bertsimas, Jinhua Zhao & Sang-Gook Kim · Spring 2026 (taught as Modeling: MultiModal AI) | intermediate | Multimodal representation & fusion → Cross-modal alignment → Multimodal reasoning → Multimodal generation → Transfer across modalities → Quantification & safety | Vision-language & omni models | The fusion and large-multimodal-model lectures. |
| [MIT 6.5940 · TinyML and Efficient AI Computing](https://hanlab.mit.edu/courses/2026-fall-65940) ▶ | Song Han & Shang Yang · Fall 2026 | advanced | Pruning & sparsity → Quantization → Neural architecture search → Knowledge distillation → TinyML on microcontrollers → LLM quantization & deployment → Long context & diffusion efficiency → Distributed training | Parameter-efficient fine-tuning · Distillation & small models · Quantization | The quantization and LLM-efficiency lectures. |
| [MIT 6.S191 · Introduction to Deep Learning](https://introtodeeplearning.com/) ▶ | Alexander Amini & Ava Amini · 2026 edition (March–May) | intro | Deep learning foundations → Sequence models & Transformers → Convolutional networks → Deep generative models → Reinforcement learning → New frontiers & LLMs | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Use as a one-week refresher. |
| [MIT 6.S978 · Deep Generative Models](https://mit-6s978.github.io/) | Kaiming He · Fall 2024 | advanced | Variational autoencoders → Autoregressive models → GANs → Energy-based & score models → Diffusion & flow matching → Consistency models → Applications: video, 3D, science | Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion | The slides, if generative models are your direction. |
| [MIT 6.034 · Artificial Intelligence](https://ocw.mit.edu/courses/6-034-artificial-intelligence-fall-2010/) ▶ | Patrick Winston · OCW (Fall 2010) | intro | Reasoning & rule systems → Search & games → Constraints → Nearest neighbours & ID trees → Neural nets → SVMs & boosting → Probabilistic inference | Trees, ensembles & tabular ML · Planning & reasoning in agents | Lectures 4–6 (search) and 12A–17 (learning) as a historical grounding; the course is now 6.4100. |
| [MIT 18.S096 · Matrix Calculus for Machine Learning and Beyond](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/) ▶ | Alan Edelman & Steven G. Johnson · OCW (January IAP 2023) | intermediate | Derivatives as linearisation → Jacobians of matrix functions → Vectorisation & Kronecker products → Forward & reverse-mode AD → Adjoint methods → Derivatives of factorisations | Linear algebra, calculus & optimization · Backprop & autograd | Lectures on reverse mode and adjoints; the full notes are the take-home. |
| [MIT 6.4110 · Representation, Inference, and Reasoning in AI](https://airr.mit.edu/spring26) | Leslie Kaelbling & Tomás Lozano-Pérez · Spring 2026 | intermediate | Constraint satisfaction → Logic & logical inference → Monte Carlo tree search → Graphical models & inference → Deterministic planning → MDPs & POMDPs | Bayesian inference, graphical models & MCMC · Planning & reasoning in agents | The MCTS, graphical-model and POMDP-planning parts are the ones agent builders reuse. |
| [MIT 6.4210 · Robotic Manipulation](https://manipulation.csail.mit.edu/) ▶ | Russ Tedrake, Leslie Kaelbling & Tomás Lozano-Pérez · Fall 2026; Fall 2023 recordings | advanced | Pick and place basics → Geometric pose estimation → Bin picking & grasping → Motion planning → Manipulator control → Deep perception → Reinforcement learning → Tactile & soft robots | Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants | The deep-perception and RL chapters, plus the Fall 2023 YouTube lectures, for robot-learning context. |
| [MIT 6.5930 · Hardware Architecture for Deep Learning](https://csg.csail.mit.edu/6.5930/index.html) | Vivienne Sze & Joel Emer · Spring 2026 | advanced | DNN overview & workloads → DNNs on CPUs & GPUs → Accelerator dataflows → Mapping & design-space search → Sparsity → Reduced precision → Model-hardware co-design | GPU performance & the roofline · Kernels & FlashAttention · Quantization | The GPU-computation and dataflow lectures; public slides follow the Sze et al. book. |
| [MIT 6.7900 · Machine Learning](https://gradml.mit.edu/) | Tamara Broderick & Guy Bresler · Fall 2026 | advanced | Probabilistic foundations → Model representation → Learning algorithms → Generalisation → Model selection | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Bayesian inference, graphical models & MCMC | Take it for the probabilistic view of ML; notes sit on Piazza, so it suits enrolled students more than self-study. |
| [MIT 6.7910 · Statistical Learning Theory and Applications](https://poggio-lab.mit.edu/9-520) | Tomaso Poggio, Lorenzo Rosasco & Pierfrancesco Beneventano · Fall 2026 | advanced | Statistical learning theory → Least squares & overparameterisation → SGD & implicit regularisation → Kernels, NTK & RKHS → Deep approximation theory → Optimisation from first principles → LLM pre- & post-training → Agentic systems | Statistical learning theory & double descent · Kernel methods, SVMs & Gaussian processes · Deep learning theory: NTK, μP & feature learning | The overparameterisation, NTK and deep-approximation lectures; slides are public. |
| [MIT 6.7920 · Reinforcement Learning: Foundations and Methods](https://web.mit.edu/6.7920/www/schedule.html) | Munther Dahleh (Fall 2026); with Cathy Wu earlier · Fall 2026 | advanced | Dynamic programming & MDPs → Value & policy iteration → Monte Carlo & TD learning → Q-learning & function approximation → Policy gradients & actor-critic → TRPO & PPO → Benchmarking & statistical rigour | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero | Part 2 (RL methods) and the PPO/TRPO lectures; Part 1 if Bellman equations are still fuzzy. |
| [MIT 6.7930 · Machine Learning for Healthcare](https://mlhcmit.github.io/) | Peter Szolovits & David Sontag · Spring 2025 | advanced | Clinical data & care → Risk stratification → LLMs for clinical text → Survival analysis → Causal inference & policy learning → Dataset shift & fairness → Interpretability & regulation → Privacy & disease progression | Causal inference, DAGs & counterfactuals · Healthcare, clinical & medical AI · Privacy, PII, confidential AI & unlearning | The causal-inference block and the two LLM lectures; slides are public. |
| [MIT 6.7980 · Topics in Multiagent Learning](https://www.mit.edu/~gfarina/6S890) | Gabriele Farina & Constantinos Daskalakis · Fall 2026 (was 6.S890); Fall 2024 on OCW | advanced | Normal-form games & equilibria → Regret minimisation → Extensive-form games & CFR → Deep RL for large games → Stochastic games → Complexity of Nash | Deep RL: DQN, PPO, actor-critic & AlphaZero · Multi-agent systems | The regret-minimisation and deep-RL-for-games lectures; notes are open (CC BY-SA). |
| [MIT 6.8200 · Computational Sensorimotor Learning](https://pulkitag.github.io/6.8200/) | Pulkit Agrawal · Spring 2024 | advanced | Bandits & simple decisions → Policy gradients → Reward design & shaping → Learning from demonstration → Sim-to-real transfer → Model learning → Deep Q-learning & offline RL → Multi-task & exploration | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants | The imitation-learning, sim-to-real and offline-RL lectures; slides are public. |
| [MIT 6.8300 · Advances in Computer Vision](https://www.scenerepresentations.org/courses/2026/spring/advances-in-cv/) | Vincent Sitzmann · Spring 2026; Spring 2025 on OCW | advanced | Image formation & linear filtering → Fourier & representation theory → Multi-view geometry → Differentiable rendering & neural fields → Correspondence, flow & tracking → Generative models & diffusion → Vision for embodied agents | Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion · World models & embodied agents (VLA) | The neural-scene-representation and generative-modelling modules; the Spring 2025 run is on OCW. |
| [MIT 6.8610 · Quantitative Methods for Natural Language Processing](https://mit-6861.github.io/) | Jacob Andreas, Chris Tanner & Omar Khattab · Spring 2026 | advanced | Classical NLP & word vectors → Seq2seq, attention, Transformers → Pretraining & scaling laws → Post-training: DPO & GRPO → Retrieval & RAG → Agents & LM programming → MoE, efficiency, text diffusion → Safety & interpretability | Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Prompt engineering · RAG pipelines | The post-training, RAG and LM-programming lectures earn the time; skip the classical refresher. |
| 🆕 [MIT 6.S978 · Engineering AI Systems and Agents](https://www.eecs.mit.edu/academics/subject-updates/subject-updates-fall-2026/) | Omar Khattab · Fall 2026 | advanced | LM programming models → Structured generation & constrained decoding → Evaluation & security of agents → Retrieval & RAG → Tools & agent harnesses → Prompt optimisation, SFT & RL → Serving LM applications | Prompt engineering · Tool use & the agent loop · Agent evaluation & reliability | Follow it if materials go public; the DSPy author teaching agent engineering as a discipline. |

### Carnegie Mellon

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [CMU 10-202 · Introduction to Modern AI](https://modernaicourse.org/) ▶ | Zico Kolter · Spring 2026 | intro | Linear models & optimisation → Neural networks → Self-attention & Transformers → KV caching & tokenization → LLM training → SFT & instruction tuning → RLHF & reasoning models → AI safety & security | Backprop & autograd · The Transformer | The whole course, as an alternative first pass to Karpathy's series. |
| [CMU 10-301/601 · Introduction to Machine Learning](https://www.mlcourse.org/10601) | Matt Gormley & Bryan Wilder · Fall 2026 | intro | Decision trees & kNN → Perceptron & linear regression → Logistic regression & SGD → Neural nets & backprop → PAC learning & MLE/MAP → CNNs, RNNs & Transformers → Reinforcement learning → Ensembles, clustering & PCA | Probability, information & loss · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The slides for the piece you need. |
| [CMU 11-785 · Introduction to Deep Learning](https://deeplearning.cs.cmu.edu/) ▶ | Bhiksha Raj & Rita Singh · Fall 2026 | intermediate | MLPs as universal approximators → Training & backpropagation → Optimisers & regularisation → CNNs → RNNs & LSTMs → Seq2seq, CTC & attention → Transformers & LLMs → VAEs, GANs & diffusion | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Neural LMs, seq2seq & attention | The backprop and optimisation lectures, and HW1. |
| ★ [CMU 10-714 · Deep Learning Systems: Algorithms and Implementation](https://dlsyscourse.org/) ▶ | Tianqi Chen & Tim Dettmers (2026); Zico Kolter in the 2022 recordings · Fall 2026 | advanced | ML refresher & backprop → Automatic differentiation → NN library abstractions → Hardware acceleration & GPUs → CNNs & RNNs implemented → Transformers implemented → Training large models → Generative models & deployment | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · GPU performance & the roofline | HW1–HW3. Building autodiff and the array backend is the point. |
| [CMU 11-667 · Large Language Models: Methods and Applications](https://2025.cmu-llms.org/) | Jaromir Savelka & Yubin Kim · Fall 2025 | intermediate | Transformers & pretraining objectives → Pretraining data & tokenization → Architecture advances → Evaluating LLMs → ICL, fine-tuning & PEFT → Tool use & RAG → Scaling laws & parallel training → Safety, serving & long context | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · RAG pipelines · Benchmarks & contamination | The slides for the topic in front of you. |
| [CMU 10-423/623 · Generative AI](https://www.mlcourse.org/10423) | Matt Gormley & Aran Nayebi · Fall 2026 | intermediate | Transformer LMs & decoding → Pretraining & fine-tuning → Vision Transformers & GANs → Diffusion models & VAEs → PEFT, ICL & DPO → Vision-language models → MoE, scaling & distributed training → Reasoning, agents & world models | Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | The slides on PEFT and diffusion. |
| [CMU 17-645 · Machine Learning in Production / AI Engineering](https://mlip-cmu.github.io/) ▶ | Christian Kästner & Bogdan Vasilescu · Fall 2026 | intermediate | Requirements & planning for mistakes → Model quality & testing → Deployment & ML pipelines → Data quality → Scaling & operations → Security, safety & agents → Versioning & explainability → Fairness & accountability | Model selection, calibration & evaluation · Guardrails & safety training · Observability & tracing | The model-quality and monitoring lectures. |
| [CMU 11-711 · Advanced NLP](https://cmu-anlp.org/) ▶ | Fernando Diaz & Daphne Ippolito (Fall 2026); Sean Welleck (Spring 2026); Graham Neubig (2024 recordings) · Fall 2026 | advanced | Representations & language modelling → RNNs, attention & Transformers → Decoding algorithms → Tokenization, pretraining & scaling → Fine-tuning & distillation → Retrieval & RAG → Reasoning, evaluation & RL → Multimodal, MoE & efficiency | Pretrain-then-finetune: BERT, GPT, T5 · Core NLP tasks: extraction, QA & translation · RL with verifiable rewards & reasoning · Prompt engineering | The prompting, retrieval and agents lectures. |
| [CMU 11-868 · Large Language Model Systems](https://llmsystem.github.io/llmsystem2026fall/) | Lei Li · Fall 2026 | advanced | GPU programming & CUDA → Autodiff & frameworks → Tokenization & decoding → Accelerating Transformers → Distributed & MoE training → Quantization & LoRA → FlashAttention → LLM serving (vLLM, SGLang) | Distributed training & precision · GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching · Quantization | A second view of CS336 A2 and the inference stack. |
| 🆕 [CMU 11-768 · AI Agents](https://cmu-agents.com/) ▶ | Graham Neubig & Daniel Fried · Fall 2026 | advanced | What is an agent → Tool use & context management → Skills, memory & planning → Coding & computer-use agents → SFT & RL for agents → Frameworks & orchestration → Safety & observability → Multi-agent & search | Tool use & the agent loop · Coding-agent harnesses · GUI & OS computer-use agents · Agent evaluation & reliability | The slides on coding and web agents. |
| [CMU 11-411/611 · Natural Language Processing](https://www.cs.cmu.edu/~ehn/11-611/) | Eric Nyberg · Fall 2026 | intro | Words, tokens & n-grams → Text classification → Embeddings & neural nets → Transformers & LLMs → Post-training → Retrieval, RAG & QA → Parsing & semantics | Classical NLP, linguistics & lexical IR · Embeddings & vector spaces · RAG pipelines | Use it as a textbook-paced reading guide; skip to the LLM and RAG units if you know the basics. |
| [CMU 10-405/605/805 · Machine Learning with Large Datasets](https://10605.github.io/) | William W. Cohen · Fall 2026 | intermediate | Map-reduce & Spark → Learning as optimisation → Sketches & hashing → LSH & vector search → Autodiff & GPUs → Transformers & compression → KV caching & RAG | Distributed training & precision · Memory maths & the KV cache · Search & retrieval | The randomized-algorithms, GPU and KV-caching lectures. |
| [CMU 16-385 · Computer Vision](http://16385.courses.cs.cmu.edu/) | Matthew O'Toole · Fall 2026 | intermediate | Filtering & frequency → Features & detectors → Homographies → Camera models & stereo → Classification & CNNs → Optical flow & tracking → Radiometry & photography | Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language apps: images, documents, video & screens | The geometry block (homographies to stereo) if you work on 3D or AR; the rest is classical. |
| [CMU 16-831 · Introduction to Robot Learning](https://16-831.github.io/fall24/) | Guanya Shi · Fall 2024 | intermediate | ML/DL refresher → Imitation learning → Value & policy-gradient RL → Optimal control & planning → Model-based RL → Inverse & offline RL → Sim-to-real & safe RL | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The imitation-learning, model-based RL and sim-to-real lectures. |
| [CMU 10-703 · Deep Reinforcement Learning & Control](https://cmudeeprl.github.io/703website_f26/) | Katerina Fragkiadaki & Max Simchowitz (Fall 2026); with Aviral Kumar in Fall 2025 · Fall 2026 | advanced | Policy gradients & actor-critic → Value-based methods → PPO & max-entropy RL → Imitation & offline RL → Planning, MCTS & AlphaZero → World models → Exploration & sim-to-real | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | Policy-gradient, PPO and offline-RL lectures; the world-model lectures if you work on robotics. |
| [CMU 10-708 · Probabilistic Graphical Models](https://andrejristeski.github.io/10708S26/) | Andrej Risteski · Spring 2026 | advanced | Bayesian networks → Markov random fields → Variational inference → MCMC sampling → Deep generative models → GNNs & causality | Bayesian inference, graphical models & MCMC · Causal inference, DAGs & counterfactuals · Deep generative models: VAE, GAN, flows & diffusion | The variational-inference and deep-generative-model lectures; the rest only if you do probabilistic research. |
| [CMU 10-715 · Advanced Introduction to Machine Learning](https://www.cs.cmu.edu/~nihars/teaching/10715Fa25.html) | Nihar Shah, with guest lectures by Zico Kolter and Barnabás Póczos · Fall 2025 | advanced | Perceptron, SVMs & kernels → Learning theory → Neural networks & model selection → Bandits & RL → Graphical models & causality → Transformers → Diffusion models & GANs | Statistical learning theory & double descent · Kernel methods, SVMs & Gaussian processes · Bandits, exploration & Bayesian optimization | The learning-theory block; the rest is covered more gently elsewhere. |
| [CMU 11-664/763 · Inference Algorithms for Language Modeling](https://www.phontron.com/class/lminference-fall2025/) | Graham Neubig · Fall 2025 | advanced | Decoding & sampling → Beam search & variants → Reward-guided decoding → Reasoning & self-refinement → Tool-augmented generation → Batching & KV caching → Speculative decoding | RL with verifiable rewards & reasoning · Serving: batching, paging, prefix caching · Decoding, sampling & speculation | The decoding and meta-generation lectures; HW3 if you build inference servers. |
| [CMU 11-777 · Multimodal Machine Learning](https://cmu-multicomp-lab.github.io/mmml-course/fall2026/) ▶ | Louis-Philippe Morency · Fall 2026 | advanced | Unimodal representations → Multimodal fusion → Alignment & grounding → Transference → Vision-language models → Multimodal reasoning → Multimodal generation & VLAs | Embodied robotics & spatial/XR assistants · Vision-language & omni models | The representation/fusion lectures and the 2026 VLM and VLA lectures. |
| [CMU 15-442/642 · Machine Learning Systems](https://mlsyscourse.org/) | Tianqi Chen & Zhihao Jia · Spring 2026 | advanced | Autodiff & programming abstractions → GPU & CUDA programming → Distributed training & ZeRO → Memory optimisation → ML compilers & GEMM → LLM serving & decoding → MoE & mega-kernels | Mixture of experts · Distributed training & precision · Kernels & FlashAttention · Serving: batching, paging, prefix caching | The GPU, parallelism and LLM-serving lectures; slides are public. |
| [CMU 16-824 · Visual Learning and Recognition](https://visual-learning.cs.cmu.edu/) | Jun-Yan Zhu · Fall 2026 | advanced | CNNs & visualisation → Vision Transformers → Segmentation & detection → Generative models → Self-supervised learning → Vision-language models → Video understanding | Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Vision-language & omni models | The ViT, detection/segmentation and vision-language lectures. |

### UC Berkeley

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Berkeley LLM Agents MOOCs · LLM Agents (F24) · Advanced LLM Agents (Sp25) · Agentic AI (F25)](https://agenticai-learning.org/f25) ▶ | Dawn Song & Xinyun Chen, with guest lecturers · Fall 2025 | intermediate | LLM agents overview → Agent system design → Post-training verifiable agents → Agent evaluation → Multi-agent AI → Agents for science → Deploying real-world agents → Agent safety & security | Training agents (agentic RL) · Tool use & the agent loop · Evaluating coding agents · GUI & OS computer-use agents · Prompt injection & agent security · World models & embodied agents (VLA) | Pick lectures by topic; recordings are public. |
| [Berkeley CS182/282A · Deep Neural Networks](https://berkeley-cs182.github.io/fa26/) | Gireeja Ranade (2026); with Anant Sahai to 2025 · Fall 2026 | intermediate | Optimisation & generalisation → μP & normalisation → CNNs → Graph neural networks → RNNs & state-space models → Self-supervision → Attention & Transformers → Soft prompting & LoRA | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · The Transformer · In-context learning & emergence | The optimisation and Transformer lectures. |
| [Berkeley CS285 · Deep Reinforcement Learning](https://rail.eecs.berkeley.edu/deeprlcourse/) ▶ | Sergey Levine · Spring 2026 | advanced | Behaviour cloning → Policy gradients → Actor-critic & value-based RL → Advanced policy gradients → Control as inference → RL for LLMs → Model-based & offline RL → Exploration & RL theory | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | Lectures on policy gradients and actor-critic, with HW2. |
| [Berkeley CS294-158 · Deep Unsupervised Learning](https://sites.google.com/view/berkeley-cs294-158-sp24/home) ▶ | Pieter Abbeel and colleagues · Spring 2024 | advanced | Autoregressive models → Flow models → Latent variable models → GANs & implicit models → Diffusion models → Self-supervised learning → LLMs & video generation → Compression & multimodal models | Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The autoregressive and diffusion lectures. |
| [Berkeley CS189/289A · Introduction to Machine Learning](https://eecs189.org/) | Joseph Gonzalez and colleagues · Fall 2026 | intermediate | kNN, k-means & PCA → Density estimation & GMMs → Linear & logistic regression → Bias–variance & regularisation → Gradient descent → Neural networks & CNNs → Transformers, pre- & post-training → RL, test-time compute & diffusion | Probability, information & loss · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notes and discussion sheets. |
| [Berkeley CS188 · Introduction to Artificial Intelligence](https://inst.eecs.berkeley.edu/~cs188/) ▶ | Emma Pierson & Peyrin Kao (Fall 2026) · Fall 2026 | intro | Search & A* → Constraint satisfaction → Game trees → MDPs → Reinforcement learning → Bayes nets → HMMs & particle filtering → Naive Bayes & ML basics | Probability, information & loss · Reinforcement learning fundamentals | The MDP and RL lectures and project 3. |
| [Berkeley CS288 · Advanced Natural Language Processing](https://cal-cs288.github.io/sp26/) | Sewon Min & Alane Suhr · Spring 2026 | advanced | N-grams & word representations → Sequence & seq2seq models → Transformers → Pretraining, fine-tuning & prompting → Post-training & generation → Evaluation & RAG → Test-time compute & reasoning → Agents & embodied perception | The Transformer · Search & retrieval | The slides on retrieval and reasoning. |
| [Berkeley Data 100 · Principles and Techniques of Data Science](https://ds100.org/fa26/) ▶ | Jeremy Sanchez & Ramesh Sridharan · Fall 2026 | intro | Pandas & data wrangling → SQL & visualisation → Sampling & probability → Linear regression → Feature engineering & regularisation → Logistic regression → PCA → Clustering | Linear & generalized linear models · Feature engineering, data & explainability · Dimensionality reduction & manifold learning | The modelling, feature-engineering, PCA and clustering lectures. |
| [Berkeley CS180/280A · Intro to Computer Vision and Computational Photography](https://cal-cs180.github.io/fa26/) | Alyosha Efros & Ren Ng · Fall 2026 | intermediate | Image formation & filtering → Frequencies & blending → Warping & homographies → Features & RANSAC → Neural radiance fields → Flow matching → Diffusion & guidance | Deep generative models: VAE, GAN, flows & diffusion · Vision-language apps: images, documents, video & screens | The flow-matching and diffusion projects; the mosaic project if you need homographies. |
| [Berkeley Data C102 · Data, Inference, and Decisions](https://data102.org/fa26/) | Alexander Strang · Fall 2026 | intermediate | Hypothesis testing → Multiple testing → Decision theory → Parametric & Bayesian models → GLMs & uncertainty → Deep models & double descent → Bandits & MCTS → Bayesian optimisation | Model selection, calibration & evaluation · Bayesian inference, graphical models & MCMC · Bandits, exploration & Bayesian optimization | The Bayesian-modelling and online-decision (bandits, Bayesian optimisation) lectures. |
| [Berkeley EECS 127/227A · Optimization Models in Engineering](https://eecs127.github.io/) ▶ | Gireeja Ranade · Spring 2026 | intermediate | Least squares & norms → SVD & low-rank approximation → Vector calculus → Convexity → Gradient & stochastic descent → Duality & KKT → LP, QP & SOCP → Lasso & SVMs | Linear algebra, calculus & optimization · Linear & generalized linear models · Optimisation & training stability | The SVD, convexity, descent-method and duality lectures; recordings are public. |
| [Berkeley CS C280 · Computer Vision](https://cs280-berkeley.github.io/) | Alyosha Efros & Angjoo Kanazawa · Spring 2026 | advanced | Image formation & calibration → Multi-view geometry → Recognition & grouping → Attention & ViTs → Flow matching → Self-supervised learning → Learned 3D & 4D → World models | Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · World models & embodied agents (VLA) | The ViT, flow-matching, self-supervision and learned-3D lectures. |
| [Berkeley CS C281A/Stat C241A · Statistical Learning Theory (Patterns, Predictions, and Actions)](https://people.eecs.berkeley.edu/~brecht/cs281a/) | Ben Recht · Fall 2025 | advanced | Prediction & decision theory → Fairness & error trade-offs → Perceptron & features → Kernels & neural nets → SGD analysis → Generalisation & benchmarks → Uncertainty & conformal prediction → Online learning & RL | Statistical learning theory & double descent · Model selection, calibration & evaluation · Bandits, exploration & Bayesian optimization | The generalisation and benchmarking lectures, with the argmin.net live blog. |
| [Berkeley CS194/294-267 · Understanding Large Language Models: Foundations and Safety](https://rdi.berkeley.edu/understanding_llms/s24) ▶ | Dawn Song & Dan Hendrycks · Spring 2024 | advanced | LLM foundations → AI safety primer → Interpretability & model editing → World representations → Evals & benchmarks → Memorisation & privacy → Robustness & trojans → Alignment & governance | Mechanistic interpretability · Benchmarks & contamination · Guardrails & safety training | The interpretability and safety-primer lectures on YouTube. |
| [Berkeley CS294-162 · Machine Learning Systems](https://ucbsky.github.io/aisys-fa2024/) | Joseph E. Gonzalez, Ion Stoica & Matei Zaharia · Fall 2024 | advanced | Making of LLMs → Serving: memory & scheduling → Speculative decoding → Retrieval & agents → Quantization & compilers → Training kernels & parallelism → Alignment & PEFT → MoE & new architectures | Distributed training & precision · Serving: batching, paging, prefix caching · Quantization | Its reading list; the serving and speculative-decoding papers first. |
| [Berkeley CS294-277 · Robots That Learn](https://robots-that-learn.github.io/) | Jitendra Malik · Spring 2026 | advanced | Biological motor control → Kinematics & dynamics → Diffusion for robotics → Control & motion planning → Video world models → RL & behaviour cloning → Locomotion & navigation → Dexterous manipulation | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The behaviour-cloning, RL and case-study lectures (locomotion, manipulation). |
| 🆕 [Berkeley CS294-288 · Data-Centric Large Language Models](https://www.sewonmin.com/courses/cs294_288/) | Sewon Min · Fall 2026 | advanced | Pretraining data curation → Scaling laws & data limits → Provenance & copyright → Synthetic data → Model collapse → Data attribution → Memorisation & extraction | Pretraining & synthetic data · Scaling laws & compute budgets · Privacy, PII, confidential AI & unlearning | The curation, data-constrained scaling and synthetic-data readings. |

### Harvard

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Harvard CS50 AI · Introduction to Artificial Intelligence with Python](https://cs50.harvard.edu/ai/) ▶ | Brian Yu & David Malan · self-paced; 2023 recordings | intro | Search → Knowledge & logic → Uncertainty → Optimisation → Learning → Neural networks → Language | Probability, information & loss · Trees, ensembles & tabular ML · The Transformer | The learning, neural-network and language weeks. |
| [Harvard Stat 110 · Probability](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo) ▶ | Joe Blitzstein · taught every fall; 2011 recordings | intro | Counting & probability → Conditional probability & Bayes → Random variables & distributions → Expectation & variance → Joint distributions → Limit theorems → Markov chains | Probability, information & loss | Lectures 1–20. |
| 🆕 [Harvard CS 2881R · AI Safety](https://boazbk.github.io/mltheoryseminar/) ▶ | Boaz Barak · Fall 2026 | advanced | Modern LLM training & inference → Capabilities & self-improvement → Reward hacking & alignment → Model policies & specs → Interpretability & model welfare → Biosecurity & threat models → AI regulation & policy | Mechanistic interpretability · Prompt injection & agent security · Guardrails & safety training | The lectures on adversarial robustness and on evaluations. |
| ★ 🆕 [Harvard CS249r · Machine Learning Systems & Agentic AI Systems (MLSysBook)](https://mlsysbook.ai/) | Vijay Janapa Reddi · 2025–2026 | intermediate | ML systems foundations → DNN architectures & frameworks → Training & data engineering → Hardware acceleration & efficiency → Deployment & on-device ML → Distributed scaling → Agentic AI systems → Physical AI | Serving: batching, paging, prefix caching · Agent sandboxes, code execution & permissions · Embodied robotics & spatial/XR assistants · Observability & tracing · Cost, unit economics & model lifecycle | Volume III (Agentic AI Systems) for sandboxes, scheduling, RLVR and tokenomics. |
| [Harvard CS 1810 · Machine Learning](https://harvard-ml-courses.github.io/cs181-web/) | David Alvarez-Melis & Yilun Du · Spring 2026 | intermediate | Regression & classification → Ensembles & boosting → Neural networks → SVMs & kernels → Clustering & mixtures → Graphical models & HMMs → Reinforcement learning | Trees, ensembles & tabular ML · Bayesian inference, graphical models & MCMC · Reinforcement learning fundamentals | The neural-network, graphical-model and RL weeks; the open textbook repo is the reusable part. |
| [Harvard CS 1840 · Introduction to Reinforcement Learning](https://harvard-cs-1840.github.io/2026/) | Kianté Brantley · Fall 2026 | intermediate | MDPs & dynamic programming → Bandits & exploration → TD & Q-learning → Function approximation & DQN → Imitation learning → Policy gradients & PPO → RLHF & verifiable rewards | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero · RL with verifiable rewards & reasoning | The policy-optimisation block (REINFORCE to PPO, RLHF, RLVR) plus the free rlbook.adzc.ai text. |
| [Harvard Stat 195 · Introduction to Supervised Learning](https://qrd.college.harvard.edu/directory/stat-195) | Pragya Sur · Spring 2026 | intermediate | Nearest neighbours & no free lunch → Subset selection & shrinkage → Cross-validation & ensembling → Implicit regularisation & interpolation → Transfer learning & fairness → Conformal inference & robustness → Causal ML | Statistical learning theory & double descent · Model selection, calibration & evaluation · Causal inference, DAGs & counterfactuals | The interpolation, conformal-inference and causal-ML parts; read ESL alongside. |
| [Harvard CS 2281R · Mathematical & Engineering Principles for Training Foundation Models](https://shamulent.github.io/CS_2281_2024.html) | Sham Kakade · Fall 2024 | advanced | Autodiff & compute primitives → Optimisation → Sharding & JAX → Pre-, mid- & post-training → Evaluation & annotation → 3D/4D parallelism → Generative AI → Inference & serving | Optimisation & training stability · Pretrain-then-finetune: BERT, GPT, T5 · Distributed training & precision · Serving: batching, paging, prefix caching | The parallelism, optimisation and serving lectures; slides and readings are public. |
| [Harvard CS 2420 · Computing at Scale](https://www.eecs.harvard.edu/htk/courses/) | H. T. Kung · Fall 2026 | advanced | Parallel computation for CNNs & Transformers → Systolic arrays & low-bit arithmetic → Pruning, quantisation & distillation → Low-rank fine-tuning → Expert selection & speculative decoding → Memory scheduling → Test-time compute for reasoning | Distillation & small models · Quantization · Decoding, sampling & speculation | Worth it for the quantisation, speculative-decoding and co-design topics; no public slides. |
| [Harvard CS 2650 · Big Data & AI Systems](http://daslab.seas.harvard.edu/classes/cs265/) | Stratos Idreos · Spring 2026 | advanced | Data-systems design principles → Memory hierarchy & data movement → Self-designing AI systems → AI inference design spaces → AI training systems → Research project | Distributed training & precision · Serving: batching, paging, prefix caching | The self-designing AI systems lectures; renamed AI Training and Inference Systems for Spring 2027. |
| 🆕 [Harvard CS 2680 · Modern AI Systems: Agents and System Optimizations](https://cs2680.com/) | Juncheng Yang · Fall 2026 | advanced | How coding agents work → Context & tool design → Multi-agent architecture → Memory, reliability & evaluation → Cost & agent safety → GPUs, batching & paging → Speculative decoding & KV cache → Agent scheduling & routing | Memory maths & the KV cache · Serving: batching, paging, prefix caching · Harness engineering · Tool use & the agent loop | All of it if you build agents; slides are posted per lecture. |
| [Harvard CS 2824 · Foundations of Reinforcement Learning](https://harvard-cs2824-s26.github.io/2026/) | Kianté Brantley & Sham Kakade · Spring 2026 | advanced | MDPs & planning → Generative-model sample complexity → Linear function approximation → Bandits & exploration → Linear MDPs & Bellman rank → Policy gradient & NPG → RLHF & DPO | Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero · Preference alignment: RLHF, DPO | The policy-optimisation and RLHF lectures; theory-only, no coding. |
| [Harvard CS 2880 · AI for Social Impact](https://cs288.hsites.harvard.edu/) | Milind Tambe · Fall 2026; Spring 2024 site | advanced | AI4SI project lifecycle → Public health applications → Conservation & security games → MDPs/POMDPs & restless bandits → Social influence maximisation → Field evaluation & ethics | Planning & reasoning in agents · Multi-agent systems · Healthcare, clinical & medical AI | The lectures page reading list; the AI4SI book is free. |

### Princeton

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Princeton COS 597R · Deep Dive into Large Language Models](https://princeton-cos597r.github.io/) | Danqi Chen & Sanjeev Arora · Fall 2024 | advanced | Pretraining & scaling laws → Emergence & data curation → Instruction tuning → Preference learning & alignment → Long context & small models → LLM reasoning → Retrieval-augmented LMs → Agents & hardware-aware algorithms | Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO | Use the reading list as a second opinion on this map's papers. |
| [Princeton COS 484 · Natural Language Processing](https://princeton-nlp.github.io/cos484/) | Tri Dao & Karthik Narasimhan · Spring 2026 | intermediate | Language models & classification → Word embeddings → RNNs & sequence models → Seq2seq & attention → Transformers & pretraining → LLM post-training → Language agents → Systems for training & inference | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Embeddings & vector spaces · The Transformer | The language-model and attention lectures. |
| [Princeton COS 597G · Understanding Large Language Models](https://www.cs.princeton.edu/courses/archive/fall22/cos597G/) | Danqi Chen · Fall 2022 | advanced | BERT & encoder pretraining → T5 & encoder-decoders → GPT-3 & in-context learning → Prompting → Scaling & emergence → Retrieval-augmented LMs → Risks & alignment | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · In-context learning & emergence | The reading list, for the 2018–2022 canon. |
| [Princeton COS 302 · Mathematics for Numerical Computing and Machine Learning](https://www.cs.princeton.edu/courses/archive/fall26/cos302/) ▶ | Ryan Adams · Fall 2026 | intro | Vectors, matrices & linear systems → Vector spaces & linear maps → Eigenvalues & SVD → Probability & Gaussians → Monte Carlo & information theory → Differentiation & autodiff → SGD & convex optimisation | Linear algebra, calculus & optimization · Probability, information & loss · Optimisation & training stability | Use the short recorded lecture videos as a fast refresher for any gap. |
| [Princeton COS 324 · Introduction to Machine Learning](https://princeton-cos324.github.io/) | Adji Bousso Dieng & Vikram Ramaswamy · Fall 2026 | intro | Linear models → Support vector machines → Neural networks → Clustering → Principal components analysis → MDPs & planning → Reinforcement learning | Linear & generalized linear models · Dimensionality reduction & manifold learning · Reinforcement learning fundamentals | The free course notes (princeton-introml.github.io) are the reusable part; slides need a login. |
| [Princeton COS 429 · Computer Vision](https://www.cs.princeton.edu/courses/archive/fall26/cos429/) | Olga Russakovsky · Fall 2026 | intermediate | Filtering & edge detection → Segmentation & clustering → Optical flow & tracking → Stereo & shape reconstruction → Object recognition → Human vision & perception | Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language apps: images, documents, video & screens | The recognition and deep-vision lectures if you already know image processing. |
| [Princeton COS 435 · Introduction to Reinforcement Learning](https://www.cs.princeton.edu/courses/archive/spring26/cos435/) | Peter Henderson (2026); Ben Eysenbach & Ryan Adams earlier · Spring 2026 | intermediate | MDPs & value functions → Dynamic programming → TD & Q-learning → Policy gradients → Exploration & bandits → Generalisation → Applications | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero | The algorithm lectures; earlier materials are on ben-eysenbach.github.io/intro-rl. |
| [Princeton COS 511 · Theoretical Machine Learning](https://www.cs.princeton.edu/courses/archive/spring26/cos511/) | Elad Hazan · Spring 2026 | advanced | Statistical learning & generalisation → Online learning → Convex optimisation for learning → Non-convex optimisation → Boosting → RL & control → Deep-learning theory | Statistical learning theory & double descent · Optimisation & training stability · Deep learning theory: NTK, μP & feature learning | The online-learning and optimisation parts; Hazan's free OCO book covers them. |
| [Princeton COS 534 · Fairness in Machine Learning](https://www.cs.princeton.edu/courses/archive/spring26/cos534/) | Lydia Liu · Spring 2026 | advanced | Sources of bias → Measuring bias → Fairness criteria compared → Mitigation methods → Causality & fairness → Privacy, accountability & power | Causal inference, DAGs & counterfactuals · AI governance, regulation, IP & auditability | The fairness-criteria and causality sessions. |
| [Princeton COS 568 · Systems and Machine Learning](https://www.cs.princeton.edu/courses/archive/spring26/cos568/) | Kai Li · Spring 2026 | advanced | DL pipelines for vision & LLMs → Compression, quantisation & distillation → Data selection & MoE → RAG systems → Distributed training & inference → GPUs & TPUs → Serving stack optimisation → Learned systems | Distributed training & precision · Serving: batching, paging, prefix caching · Quantization | The distributed-training and serving sessions plus the two programming assignments. |
| [Princeton ECE 524 · Foundations of Reinforcement Learning](https://sites.google.com/view/cjin/teaching/ece524) ▶ | Chi Jin · Fall 2025; 2024 recordings | advanced | MDPs & planning → Concentration & generative models → Online RL & optimism → Offline RL & pessimism → Policy optimisation → Function approximation → Markov games & POMDPs | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · Multi-agent systems | The online/offline RL and policy-optimisation lectures; the 2024 run is on YouTube. |
| [Princeton ECE 539 · Optimization for Machine Learning](https://sites.google.com/view/cjin/teaching/ece539cos512) | Chi Jin · Fall 2024 | advanced | Oracle complexity & convexity → Gradient descent & acceleration → Mirror descent → SGD & variance reduction → Non-convex & saddle points → Minimax optimisation → Adaptive & distributed methods | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning | The SGD, saddle-point and adaptive-method lectures; notes are public. |

### University of Washington

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| 🆕 [UW CSE 599K · LLM Serving Systems](https://courses.cs.washington.edu/courses/cse599k/25sp/) | Baris Kasikci · Spring 2025 | advanced | LLM inference fundamentals → Continuous batching & scheduling → KV-cache memory & PagedAttention → Speculative decoding → Quantisation & kernels → Disaggregated prefill & decode → Long-context & multi-LoRA serving | Serving: batching, paging, prefix caching · Decoding, sampling & speculation | The reading list, as a path through the serving papers. |
| [UW CSE 446/546 · Machine Learning](https://courses.cs.washington.edu/courses/cse446/26au/) | Matt Golub & Pang Wei Koh · Fall 2026 | intermediate | Maximum likelihood estimation → Linear regression & cross-validation → Bias-variance & regularisation → Convexity & (stochastic) gradient descent → Logistic regression & classification → Kernels, neural nets & trees → PCA, k-means & GMMs → Foundation models & data attribution | Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Dimensionality reduction & manifold learning | The regression, bias-variance and regularisation weeks, then PCA; skip what you know from CS229. |
| [UW CSE 447 · Natural Language Processing](https://msclar-uw.github.io/cse447-au25) | Yulia Tsvetkov · Fall 2025 | intermediate | Text classification → Language modelling → Distributional semantics → Neural networks for NLP → Transformers & pre-training → Post-training & prompting → Reasoning & evaluation → LLM safety & ethics | Statistical LMs & perplexity · Embeddings & vector spaces · Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO | The Transformer, pretraining and post-training lectures. |
| [UW CSE 478 · Autonomous Robotics](https://courses.cs.washington.edu/courses/cse478/26sp/) | Siddhartha Srinivasa · Spring 2026 | intermediate | Bayes filtering → Motion & sensor models → Search-based planning → Control & trajectory following → Perception → Learning from demonstration | Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The state-estimation and planning blocks if you are coming from ML. |
| [UW CSE 493G1/599G1 · Deep Learning](https://courses.cs.washington.edu/courses/cse493g1/26sp/) | Ranjay Krishna · Spring 2026 | intermediate | Linear classifiers & optimisation → Backprop & neural nets → CNNs & normalisation → RNNs, attention & Transformers → Detection & segmentation → Self-supervised & foundation models → Generative models & diffusion → RL, RLHF & interpretability | Backprop & autograd · Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Vision-language & omni models | The attention, self-supervised and multimodal foundation-model lectures. |
| [UW CSE 579 · Reinforcement Learning](https://courses.cs.washington.edu/courses/cse579/26sp) | Abhishek Gupta · Spring 2026 | advanced | Policy gradients → Off-policy RL → Model-based RL → Imitation & inverse RL → Offline RL → Multi-task learning | Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | The offline-RL and imitation-learning blocks. |
| [UW CSE 599H · Advances and Challenges in Language Models, Reasoning, and AI Agents](https://rulinshao.github.io/cse599/) | Hannaneh Hajishirzi · Spring 2025 | advanced | Pre-training & post-training basics → Pretraining data → Scaling laws → Reasoning & test-time scaling → Tool-use & coding agents → Computer use & deep research → Alternative architectures & efficiency → Multimodality & interpretability | Pretraining & synthetic data · Instruction tuning (SFT) · RL with verifiable rewards & reasoning · Tool use & the agent loop | The post-training (Tülu 3) and pretraining-data guest lectures, then the agent weeks. |
| [UW CSE 599J (W24) · Data-centric Machine Learning](https://koh.pw/cse599j/) | Pang Wei Koh · Winter 2024 | advanced | Pretraining dataset construction → Filtering, composition & scaling → Alignment & evaluation data → Distribution shift & adaptation → Data attribution & retrieval models → Memorisation, copyright & security | Pretraining & synthetic data · Scaling laws & compute budgets · Privacy, PII, confidential AI & unlearning | The pretraining-data and data-attribution reading weeks. |
| [UW CSE 599J1 · Social Reinforcement Learning](https://courses.cs.washington.edu/courses/cse599j1/25au/) ▶ | Natasha Jaques · Fall 2025 | advanced | Deep RL & RL post-training → RLHF & personalised RLHF → RLVR & instruction following → Inverse RL & learning from humans → Multi-agent RL → Human-AI coordination → Emergent complexity & social learning → Multi-agent RL for LLMs | Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Multi-agent systems | The RLHF, personalised RLHF and multi-agent RL for LLMs lectures. |

### Cornell

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Cornell CS4780 · Machine Learning for Intelligent Systems](https://www.cs.cornell.edu/courses/cs4780/2018fa/) ▶ | Kilian Weinberger · recordings from 2018 | intermediate | kNN & curse of dimensionality → Perceptron & linear classifiers → Naive Bayes & logistic regression → SVMs & kernel trick → Bias–variance decomposition → Decision trees, bagging & boosting → Neural nets & deep learning → Gaussian processes & Bayesian ML | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notes on bias–variance, kernels and boosting. |
| [Cornell CS 5785 · Applied Machine Learning](https://github.com/kuleshov/cornell-cs5785-2025-applied-ml) ▶ | Volodymyr Kuleshov · Fall 2025 | intro | Supervised learning & regression → Classification & logistic models → Regularisation & model selection → Kernel methods & SVMs → Trees, random forests & boosting → Unsupervised learning & PCA → Neural networks & deep learning → Evaluation & production ML | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The notebooks for the algorithm you are using. |
| [Cornell CS 4756/5756 · Robot Learning](https://www.cs.cornell.edu/courses/cs4756/2026sp/) | Kuan Fang (Spring); Sanjiban Choudhury (Fall) · Spring 2026 | intermediate | Robot control & MDPs → Imitation learning → Q-learning & policy gradients → MPC & dynamics learning → Reward learning & simulation → Visual representations → Visuomotor policies → Multi-task & generative policies | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The imitation-learning, MPC and visuomotor-policy lectures. |
| [Cornell CS 4782/5782 · Introduction to Deep Learning](https://www.cs.cornell.edu/courses/cs4782) | Kilian Weinberger & Wei-Chiu Ma · Spring 2026 | intermediate | MLPs, SGD & regularisation → CNNs & modern ConvNets → Embeddings, RNNs & Transformers → LLMs → Vision pre-training & VLMs → GANs, VAEs & diffusion → Deep RL & RLHF → Robustness, safety & interpretability | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · Deep RL: DQN, PPO, actor-critic & AlphaZero · The Transformer | The student-written notes on attention, LLMs and diffusion. |
| [Cornell CS 4789/5789 · Introduction to Reinforcement Learning](https://wensun.github.io/CS4789_spring_2025.html) | Wen Sun · Spring 2025 | intermediate | MDPs & dynamic programming → TD learning & Q-learning → Model-based tabular RL → DQN → Policy gradients, NPG & PPO → Offline RL → RL for LLMs: RLHF & DPO → Imitation & inverse RL | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · Preference alignment: RLHF, DPO | The policy-optimisation lectures and the RL-for-LLMs block. |
| [Cornell CS 5740 · Natural Language Processing (lm-class)](https://lm-class.org/) | Yoav Artzi · Spring 2025 | intermediate | Text classification & perceptrons → Word embeddings → N-gram LMs & tokenization → Transformers & decoding → Scaling to LLMs → Encoders & encoder-decoders → Core NLP tasks → Post-training & prompting | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Tokenization · Preference alignment: RLHF, DPO | The Transformer, scaling and post-training decks; do the assignments if you have time. |
| [Cornell CS 6787 · Advanced Machine Learning Systems](https://www.cs.cornell.edu/courses/cs6787/2026sp/) | Christopher De Sa · Spring 2026 | advanced | SGD & convex theory → Backprop & ML frameworks → Step size, batch size & momentum → Adaptive methods & hyperparameters → Parallel & distributed learning → Low precision & compression → ML hardware → Generative AI at scale | Optimisation & training stability · Distributed training & precision · GPU performance & the roofline · Quantization | The distributed-learning, low-precision and hardware lectures. |
| [Cornell CS 6789 · Foundations of Reinforcement Learning](https://wensun.github.io/CS6789_fall_2024.html) | Wen Sun · Fall 2024 | advanced | MDPs & planning → Generative-model sample complexity → Bandits & exploration → Function approximation & Bellman rank → Policy-gradient theory → Offline & hybrid RL → RLHF & DPO theory | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero | The exploration lectures and the policy-gradient optimality lectures. |

### University of Toronto

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Toronto CSC413/2516 · Neural Networks and Deep Learning](https://github.com/craffel/csc413-2516-deep-learning-fall-2026) | Colin Raffel (2026); Roger Grosse & Jimmy Ba earlier · Fall 2026 | intermediate | Linear models & MLPs → Backpropagation & autodiff → Optimisation & normalisation → Convolutional networks → RNNs & sequence models → Attention & Transformers → Generative models: VAEs & diffusion → Scaling & modern LLMs | Backprop & autograd · Optimisation & training stability · The Transformer | The notes on backprop and optimisation. |
| [Toronto CSC311 · Introduction to Machine Learning](https://www.cs.toronto.edu/~rahulgk/courses/csc311_f22/index.html) | Rahul G. Krishnan & Alice Gao · Fall 2022 | intro | Nearest neighbours → Decision trees & bias-variance → Linear models & optimisation → Neural networks → Probabilistic models & GDA → PCA & matrix completion → k-means & EM → Reinforcement learning basics | Model selection, calibration & evaluation · Linear & generalized linear models · Clustering, mixture models & EM · Dimensionality reduction & manifold learning | The linear-models trilogy and the probabilistic-models lectures. |
| [Toronto CSC401/2511 · Natural Language Computing](https://www.cs.toronto.edu/~kenshi/csc401/) | Ken Shi & Gerald Penn · Winter 2026 | intermediate | Corpora & smoothing → Features & classification → Entropy & information theory → Neural LMs → Machine translation & Transformers → Speech: acoustics, features & ASR → Information retrieval & RAG → Summarisation & ethics | Statistical LMs & perplexity · Core NLP tasks: extraction, QA & translation · RAG pipelines · Speech-to-text (ASR) | The information-theory, Transformer and speech-recognition units. |
| [Toronto STA414/2104 · Statistical Methods for Machine Learning II](https://duvenaud.github.io/sta414/) | David Duvenaud & Michal Malyska · Winter 2022 | intermediate | Graphical models & decision theory → Exact inference & message passing → Monte Carlo & MCMC → Variational inference & ELBO → Language models & attention → Amortized inference & VAEs → Gaussian processes → Neural nets & transformers | Kernel methods, SVMs & Gaussian processes · Bayesian inference, graphical models & MCMC · Deep generative models: VAE, GAN, flows & diffusion | The MCMC, variational inference and VAE weeks. |
| [Toronto CSC2541 (F24) · Topics in Machine Learning: Generative AI](https://www.cs.toronto.edu/~bonner/courses/2024f/csc2541/) | Anthony Bonner · Fall 2024 | advanced | VAEs → Flows, GANs & foundations → Autoregressive image models → Generative Transformers → Diffusion & score matching → Guidance & latent diffusion → Diffusion Transformers → Neural ODEs & SDEs | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products | The diffusion and score-matching weeks. |
| [Toronto CSC2541 (W21) · Topics in Machine Learning: Neural Net Training Dynamics](https://www.cs.toronto.edu/~rgrosse/courses/csc2541_2021/) | Roger Grosse · Winter 2021 | advanced | Linear regression as toy model → Taylor approximations & metrics → Natural gradient & second-order → Adaptive methods & normalisation → Infinite limits → Stochastic optimisation & scaling → Implicit regularisation → Games & bilevel optimisation | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning | The slides on natural gradient, infinite limits and implicit regularisation. |
| [Toronto CSC2541 (W25) · Topics in Machine Learning: Large Models](https://www.cs.toronto.edu/~cmaddis/courses/csc2541_w25/) | Chris Maddison · Winter 2025 | advanced | The Bitter Lesson → Building a tiny large model → Pre-training & scaling → Parallelism → Post-training & alignment → Evaluation & safety → Deployment → Multimodal & biology models | Distributed training & precision · A pretraining run, end to end · Instruction tuning (SFT) | Read the Llama 3 report alongside the weekly slides and notebooks. |
| [Toronto CSC2626 · Imitation Learning for Robotics](https://csc2626.github.io/2026F_website/) | Florian Shkurti · Fall 2026 | advanced | Behaviour cloning & teleoperation → Diffusion policies → Imitation with RL & planning → Imitation as program induction → Adversarial imitation → Learning from videos → Representations for imitation | Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | The week-1 notes on behaviour cloning and diffusion policies, then imitation from videos. |

### NYU

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [NYU DS-GA 1008 · Deep Learning](https://atcold.github.io/NYU-DLSP21/) ▶ | Yann LeCun & Alfredo Canziani · Spring 2021 recordings | intermediate | Gradient descent & backprop → CNNs & ResNets → RNNs & attention → Energy-based models → Autoencoders & VAEs → GANs & latent variables → Self-supervised learning → Joint-embedding world models | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · World models & embodied agents (VLA) | The energy-based model lectures; nobody else teaches them. |
| [NYU CSCI-GA 2565 · Machine Learning](https://nyu-cs2565.github.io/2024-fall) | Mengye Ren · Fall 2024 | intermediate | Gradient descent & loss functions → Regularisation & lasso → SVMs & duality → Kernels → MLE & Bayesian methods → Trees, bagging & boosting → Neural networks → k-means, GMMs, EM & VAEs | Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML · Clustering, mixture models & EM | The SVM-duality, kernels and boosting lectures, with the posted scribbles. |
| [NYU CSCI-GA 2590 · Natural Language Processing](https://nyu-cs2590.github.io/spring2025/) | He He · Spring 2025 | intermediate | Text classification → Embeddings & neural nets → RNNs, attention & Transformers → Pretraining & tokenization → Scaling & efficient training → Instruction tuning & RLHF → Evaluation → Retrieval, data & agents | Neural LMs, seq2seq & attention · Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO · Search & retrieval | The pretraining, post-training and guest lectures on scaling and retrieval-based LMs. |
| [NYU DS-GA 1011 · Fundamentals of Natural Language Processing](https://eunsol.github.io/nyu-ds-ga-1011/) | Eunsol Choi · Fall 2025 | intermediate | Supervised text classification → Word & sentence representations → Neural sequence models → Pretrain-then-finetune → Large language models → Research papers & projects | Embeddings & vector spaces · Pretrain-then-finetune: BERT, GPT, T5 · RAG pipelines | The pretrain-then-finetune and LLM blocks. |
| [NYU CSCI-GA 3033 · Deep Decision Making and Reinforcement Learning](https://nyu-robot-learning.github.io/deep-decision-making-2024/) | Lerrel Pinto · Spring 2024 | advanced | Decision-making formalisms → Imitation learning → Behaviour cloning in depth → Reinforcement learning → Applications in games & robotics → Final project | Deep RL: DQN, PPO, actor-critic & AlphaZero · World models & embodied agents (VLA) | The behaviour-cloning lectures; they reflect how modern robot policies are trained. |
| [NYU DS-GA 3001 / CSCI-GA 3033 · Advanced Topics in Embodied Learning and Vision](https://elvcourse.org/) | Mengye Ren · Spring 2026 | advanced | Deep learning & vision recap → 3D perception → Unsupervised 3D learning → Self-supervised representations → Continual learning → Foundation-model agents | Self-supervised & contrastive learning · World models & embodied agents (VLA) · Continual learning & test-time training | The self-supervised and continual-learning sessions. |

### University of Michigan

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Michigan EECS 498-007 · Deep Learning for Computer Vision](https://www.youtube.com/playlist?list=PL5-TkQAfAZFbzxjBHtzdVCWE0Zbhomg7r) ▶ | Justin Johnson · recordings from Fall 2019 | intermediate | Linear classifiers & loss → Optimisation & backprop → Neural networks & training → Convolutional architectures → Detection & segmentation → RNNs & attention → Transformers → VAEs, GANs & generative models | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | The backpropagation, CNN-architecture and attention lectures. |
| [Michigan EECS 442/504 · Computer Vision](https://www.eecs.umich.edu/courses/eecs442/fa24/) | Andrew Owens & Liyue Shen · Fall 2024 | intermediate | Filtering, pyramids & frequency → ML basics & linear classifiers → Neural nets, optimisation & CNNs → GANs & diffusion → Multi-view geometry & SfM → Motion estimation → Transformers & detection → Light, sound & touch | Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion | The multi-view geometry and diffusion lectures; they are the parts deep-learning courses skip. |
| [Michigan ROB 430/599 · DeepRob: Deep Learning for Robot Perception](https://deeprob.org/w26/) | Xiaoxiao Du & Yulun Tian · Winter 2026 | intermediate | Image classification & linear models → Neural nets & backprop → CNN architectures & training → Object detection & pose → Attention & Vision Transformers → 3D vision, NeRF & 3DGS → Multi-sensor fusion → Paper reproduction project | Computer vision & 3D: ViT, detection, SAM & 3DGS · Embodied robotics & spatial/XR assistants | The pose-estimation, 3D vision and NeRF/3DGS lectures. |
| [Michigan EECS 498/598-016 · Foundations of Large Language Models](https://scifm.ai/courses/) | Samet Oymak · Fall 2025 | advanced | Transformer architecture → Pretraining & scaling → Systems for LLMs → Theory of Transformers & ICL → Alignment with human values → AI safety | The Transformer · Preference alignment: RLHF, DPO · In-context learning & emergence | The Transformer-theory and alignment parts. |
| [Michigan EECS 598 (W24) · Machine Learning Theory](https://ece.engin.umich.edu/wp-content/uploads/2023/10/EECS_598_ML_Theory.pdf) | Wei Hu · Winter 2024 | advanced | The learning framework → Concentration inequalities → Uniform convergence & Rademacher → VC dimension & margins → Optimisation & convergence → Deep-learning theory → Online learning & bandits | Statistical learning theory & double descent · Bandits, exploration & Bayesian optimization · Deep learning theory: NTK, μP & feature learning | The generalisation-theory block, then the deep-learning theory papers. |
| [Michigan EECS 598 (W24) · Systems for Generative AI](https://github.com/mosharaf/eecs598/tree/w24-genai) | Mosharaf Chowdhury · Winter 2024 | advanced | GenAI basics: Transformers, diffusion, MoE → Pre-training systems → Fine-tuning & alignment systems → Inference serving → Grounding & vector search → Kernel & memory optimisation → Energy, safety & security | Distributed training & precision · Kernels & FlashAttention · Serving: batching, paging, prefix caching · Quantization | The inference-serving and systems-optimisation weeks; the reading list is the value. |

### UT Austin

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [UT Austin CS388 · Natural Language Processing](https://www.cs.utexas.edu/~gdurrett/courses/online-course/materials.html) ▶ | Greg Durrett · online edition | intermediate | Classification & linear models → Neural nets & word embeddings → Sequence modelling & RNNs → Attention & Transformers → Pretraining & BERT/GPT → Decoding & text generation → Prompting, alignment & QA | Neural LMs, seq2seq & attention · The Transformer · Pretrain-then-finetune: BERT, GPT, T5 | The Transformer and pretraining units. |
| [UT Austin CS 391L · Machine Learning](https://utcs-ml-course.github.io/) | Inderjit Dhillon · Spring 2025 | intermediate | Least squares regression → Linear algebra & probability review → Matrix completion → Perceptron & SVMs → GD, SGD & coordinate descent → Clustering & graph analysis → Kernel methods → MLPs, RNNs & Transformers | Linear algebra, calculus & optimization · Linear & generalized linear models · Clustering, mixture models & EM | The least-squares, matrix-completion and optimisation lectures. |
| [UT Austin CS 394D · Deep Learning](https://ut.philkr.net/deeplearning/) | Philipp Krähenbühl · online, 2019 onward | intermediate | Tensors, statistics & gradients → Regression, classification & losses → Deep networks & SGD → Residuals & normalisation → Convolutional networks → Transformers → Making it work: data & training | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · The Transformer | The residuals-and-normalisation and 'Making It Work' modules. |
| [UT Austin CS 394R · Reinforcement Learning: Theory and Practice](https://www.cs.utexas.edu/~pstone/Courses/394Rspring24/) | Amy Zhang & Peter Stone · Spring 2024 | advanced | Bandits & MDPs → Dynamic programming → Monte Carlo & TD learning → n-step & planning methods → Function approximation → Policy gradients → Applications & case studies → Recent papers & project | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | The Sutton & Barto reading schedule; it is the best structured path through the book. |
| [UT Austin CS 395T · Advances in Deep Learning](https://ut.philkr.net/advances_in_deeplearning/) | Philipp Krähenbühl · online, 2025 onward | advanced | Network structure & GPU architecture → Large-scale training: precision, ZeRO, FlashAttention → LoRA & quantisation → Generative models: VAEs, GANs, flows, diffusion → LLMs: architecture, RLHF & DPO → Efficient LLM inference → Tool use, RAG & long context → Vision & vision-language models | Distributed training & precision · Parameter-efficient fine-tuning · Serving: batching, paging, prefix caching · Vision-language & omni models | The advanced-training and efficient-LLM modules. |
| [UT Austin CS 395T · Grounded Natural Language Processing](https://www.cs.utexas.edu/~mooney/gnlp/) | Raymond J. Mooney · Spring 2026 | advanced | Grounded language learning → Vision & language → Language for robots → Navigation instructions → LLM & VLM challenges → Research project | Vision-language & omni models · World models & embodied agents (VLA) | The reading list and Mooney's survey slides on grounded language and VLM limits. |

### Caltech

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Caltech CS156 · Learning from Data](https://work.caltech.edu/telecourse) ▶ | Yaser Abu-Mostafa · telecourse | intermediate | The learning problem → Is learning feasible? → Linear models & error → VC dimension & generalisation → Bias–variance trade-off → Overfitting & regularisation → Validation & model selection → SVMs, kernels & neural nets | Statistical learning theory & double descent · Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Lectures 2 and 5–8. |
| [Caltech CS/CNS/EE 155 · Machine Learning & Data Mining](https://sites.google.com/view/cs155machinelearningdatam/home) | Yisong Yue · Winter 2025 | intermediate | Linear models & SGD → Overfitting & regularisation → SVMs & kernels → Trees, boosting & ensembles → Deep learning → Unsupervised & latent-factor models → Probabilistic & sequence models → Recent research topics | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning | The ensemble, latent-factor and probabilistic-model lectures. |
| [Caltech EE/CS 181 · Deep Learning](https://www.cms.caltech.edu/academics/courses/eecmscnscsids-181) | Pietro Perona & Georgia Gkioxari · 2025–26 (as EE/CS 148a) | intermediate | Perceptrons & deep networks → CNNs → Transformers → SGD & Adam → Datasets: sourcing, annotation, curation → Evaluation & benchmarking → Vision, sound & language applications | Feature engineering, data & explainability · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | The dataset-curation and evaluation parts; few courses teach them. |
| [Caltech CS/CDS/IDS 185 · Foundations of Algorithmic Decision-Making](https://www.cms.caltech.edu/academics/courses/cscdsids-185) | Eric Mazumdar · 2025–26 | advanced | Multi-armed bandits → Online learning → MDPs & reinforcement learning → RL at scale for AI models → RL for robotics | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization | The bandit and RL foundations. |
| [Caltech CS/CNS/EE/IDS 165 · Foundations of Machine Learning and Statistical Inference](https://www.cms.caltech.edu/academics/courses/cscnseeids-165) | Anima Anandkumar · 2025–26 | advanced | Detection & estimation → Sufficient statistics & Cramér-Rao → Variational inference & multiple testing → Spectral & tensor methods → Non-convex optimisation → Neural nets & representation theory → Generalisation | Probability, information & loss · Bayesian inference, graphical models & MCMC · Deep learning theory: NTK, μP & feature learning | The spectral/tensor-methods and non-convex optimisation parts. |
| [Caltech EE/CS 182 · Large Language Models](https://www.cms.caltech.edu/academics/courses/eecnscsids-182) | Georgia Gkioxari & Pietro Perona · 2025–26 (as EE/CS 148b) | advanced | Deep nets & Transformers → Large language models → Vision-language models → GANs → Diffusion models → State-space models → Text-to-image applications | Deep generative models: VAE, GAN, flows & diffusion · Hybrid & sub-quadratic architectures · Vision-language & omni models | The vision-language and diffusion parts. |

### Columbia University

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Columbia COMS 4731 · First Principles of Computer Vision](https://fpcv.cs.columbia.edu/) ▶ | Shree Nayar · online video series | intro | Image formation & sensing → Image processing → Edges, SIFT & stitching → Radiometry & shape from shading → Calibration & stereo → Optical flow & structure from motion → Tracking, segmentation & neural nets | Computer vision & 3D: ViT, detection, SAM & 3DGS | The image-formation, camera and 3D-reconstruction lectures before deep-learning vision. |
| [Columbia COMS 4705 · Natural Language Processing](https://www.cs.columbia.edu/~johnhew/coms4705/) | John Hewitt · Fall 2026 | intermediate | Language modelling & tokenisation → Representation learning → Tasks, evaluation & translation → GPUs & Transformers → Instruction following & RLHF → RLVR & agent alignment → Retrieval, tools & safety → Diffusion & interpretability | The Transformer · Tokenization · RL with verifiable rewards & reasoning · Mechanistic interpretability | The HTML notes on tokenisation, Transformers and RLHF/RLVR. |
| [Columbia COMS 4771 · Machine Learning](https://www.cs.columbia.edu/~djhsu/coms4771-f25/) | Daniel Hsu · Fall 2025 | intermediate | Nearest neighbours & generative classifiers → Prediction theory → Decision trees → Linear & logistic regression → Features, kernels & regularisation → SVD & optimisation → Neural nets & autodiff → Calibration, boosting & language models | Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Trees, ensembles & tabular ML | The prediction-theory, regularisation and calibration lectures. |
| 🆕 [Columbia COMS 6998 (F26) · AI-Native Computing](https://wan-research-group.github.io/coms6998-f26/index.html) | Zishen Wan · Fall 2026 | advanced | AI systems & LLM inference basics → LLM & agent serving → Accelerators & SoCs → Physical AI & HW-SW co-design → Neuro-symbolic acceleration → Compilers & GPU kernels → AI for architecture & chip design | GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching | The LLM/agent serving and compilers-and-GPU-kernels weeks. |
| [Columbia COMS 6998-7 (S25) · Theoretical Foundations of Large Language Models](https://www.cs.columbia.edu/~djhsu/coms6998-s25/) | Daniel Hsu · Spring 2025 | advanced | Information theory basics → Max-ent models → Embeddings & neural LMs → Expressivity & associative memory → Generalisation & sample complexity → Preference learning → Chain-of-thought, calibration & reasoning | Deep learning theory: NTK, μP & feature learning · Preference alignment: RLHF, DPO · In-context learning & emergence | The expressivity and chain-of-thought sessions. |
| 🆕 [Columbia COMS E6998 (F26) · Algorithms in Large Language Models](https://edoliberty.com/algorithms-in-large-language-models/) | Alex Andoni & Edo Liberty · Fall 2026 | advanced | Language models & Transformers → Tokenisation as optimisation → Deduplication & near-duplicates → Nearest-neighbour search for RAG → Algorithmic attention & randomised linear algebra → Quantisation → Mixture of experts → Expressivity, safety & alignment | Tokenization · Mixture of experts · Quantization · Search & retrieval | The nearest-neighbour search and quantisation lectures. |

### University of Illinois Urbana-Champaign

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [UIUC CS 444/ECE 494 · Deep Learning for Computer Vision](https://slazebni.cs.illinois.edu/spring25/) | Svetlana Lazebnik · Spring 2025 | intermediate | Linear classifiers → Backprop & multilayer nets → CNN architectures & training → Dense prediction & detection → RNNs & attention → Transformers & ViTs → Diffusion & image editing → Vision-language models | Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The dense-prediction, detection and diffusion-editing lectures. |
| [UIUC CS 446/ECE 449 · Machine Learning](https://courses.grainger.illinois.edu/cs446/sp2026/index.html) | Huan Zhang · Spring 2026 | intermediate | kNN, Naive Bayes & optimisation → Linear & logistic regression → SVMs, kernels & ensembles → k-means & PCA → MLPs, CNNs & RNNs → VAEs, SSL & Transformers → LLMs & diffusion → Learning theory & RL | Kernel methods, SVMs & Gaussian processes · Self-supervised & contrastive learning · Deep RL: DQN, PPO, actor-critic & AlphaZero · Pretrain-then-finetune: BERT, GPT, T5 | The second half: self-supervised learning, LLMs, diffusion and RL for LLMs. |
| [UIUC CS 447 · Natural Language Processing](https://courses.grainger.illinois.edu/CS447/sp2023/) | Julia Hockenmaier · Spring 2023 | intermediate | Tokenization & morphology → N-gram LMs & classification → Lexical & vector semantics → POS tagging & sequence labelling → RNNs, attention & Transformers → Machine translation → Parsing & compositional semantics → Coreference, QA, dialogue & LLMs | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Core NLP tasks: extraction, QA & translation | The parsing and semantics lectures; LLM courses rarely cover them. |
| [UIUC CS 542 · Statistical Reinforcement Learning](https://nanjiang.cs.illinois.edu/cs542/) | Nan Jiang · Fall 2026 | advanced | MDPs & Bellman equations → Value & policy iteration, LP → Concentration & tabular analysis → State abstractions → Fitted-Q & error propagation → Importance sampling & policy gradient → Exploration: Rmax, Bellman rank, OLIVE → Linear RL: UCB-LSVI | Reinforcement learning fundamentals · Bandits, exploration & Bayesian optimization · Deep RL: DQN, PPO, actor-critic & AlphaZero | The fitted-Q and error-propagation lectures, with Jiang's notes. |
| 🆕 [UIUC CS 598 (S25) · Topics in LLM Agents](https://github.com/ulab-uiuc/CS598-Topics-in-LLM-Agents) | Jiaxuan You · Spring 2025 | advanced | AI agent overview → Reasoning, memory & planning → Multimodal understanding → Evaluation & tool use → RAG & auto-research → Multi-agent & coding agents → Social & gaming agents → Data, safety & alignment | Tool use & the agent loop · Agent memory · Multi-agent systems · Agent evaluation & reliability | The memory, planning and agent-evaluation sessions. |
| [UIUC CS 598 (S26) · Systems for Generative AI](https://github.com/fanlai0990/CS598) | Fan Lai · Spring 2026 | advanced | LLM & Transformer fundamentals → Diffusion models → Pre-training: parallelism, MoE, fault tolerance → Fine-tuning, sparsity & RLHF systems → Inference throughput & latency → Caching, MLLM & diffusion serving → RAG & agentic systems | Distributed training & precision · Preference alignment: RLHF, DPO · Serving: batching, paging, prefix caching · Tool use & the agent loop | The inference block and the RLHF-systems sessions. |

### Georgia Tech

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Georgia Tech CS 4641/7641 · Machine Learning](https://mahdi-roozbahani.github.io/CS46417641-fall2026/) | Mahdi Roozbahani, Nimisha Roy & Rodrigo Borela · Fall 2026 | intermediate | Unsupervised learning & clustering → Dimensionality reduction & PCA → Supervised learning & regression → SVMs & kernel methods → Decision trees & ensembles → Neural networks → Reinforcement learning → ML ethics & security | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Clustering, mixture models & EM | The supervised/unsupervised algorithm blocks and the practical evaluation guidelines. |
| [Georgia Tech CS 4476 · Introduction to Computer Vision](https://jhoffman.github.io/cs4476-fa25/) | Judy Hoffman · Fall 2025 | intro | Image formation & colour → Linear filters & edges → Local features & matching → Cameras & multi-view geometry → Stereo & motion → CNNs for classification → Detection & segmentation | Core architectures: MLP, CNN, RNN, residual · Computer vision & 3D: ViT, detection, SAM & 3DGS | The filters/geometry units paired with the CNN recognition and detection lectures. |
| [Georgia Tech CS 6476 · Computer Vision](https://dellaert.github.io/20F-6476/) | Frank Dellaert · Fall 2020 | intermediate | Image formation & filtering → Feature detection & matching → Camera calibration & geometry → Stereo & depth recovery → Structure from motion → Motion estimation & tracking → Classification & scene understanding | Computer vision & 3D: ViT, detection, SAM & 3DGS · Embodied robotics & spatial/XR assistants | The camera geometry, calibration and structure-from-motion modules. |
| [Georgia Tech CS 4650 · Natural Language Processing](https://cocoxu.github.io/CS4650_spring2022/) | Wei Xu · Spring 2022 | intermediate | Text classification & linear models → Neural networks for NLP → Word embeddings → Sequence models & CRFs → RNNs & language models → Attention & Transformers → Pretraining & generation | Classical NLP, linguistics & lexical IR · Neural LMs, seq2seq & attention · The Transformer | The sequence-modelling, CRF and Transformer lecture notes. |
| [Georgia Tech CS 8803 · Deep Learning for Robotics](https://sites.google.com/view/gt-cs-8803-dlm) | Danfei Xu · Spring 2024 | advanced | 2D & 3D robot perception → Tactile sensing & 6D pose → Grasping & manipulation → Imitation learning → Reinforcement learning for robots → Task & motion planning → Foundation models for robotics | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The imitation-learning, grasping and large-scale representation learning weeks. |

### University of Cambridge

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Cambridge · Information Theory, Pattern Recognition and Neural Networks](https://www.inference.org.uk/itprnn_lectures/) ▶ | David MacKay · 2012 recordings | intermediate | Information theory & entropy → Symbol codes & compression → Noisy-channel coding → Bayesian inference & probability → Monte Carlo & MCMC sampling → Variational methods → Neural networks & Hopfield nets | Probability, information & loss | Lectures 1–8 with the first six chapters of the book. |
| [Cambridge DNN · Deep Neural Networks](https://www.cl.cam.ac.uk/teaching/2526/DNN/) | Ferenc Huszár & Rika Antonova · Lent 2026 | intermediate | Generalisation & approximation → SGD & Adam → CNNs & hardware acceleration → Residual & recurrent nets → Attention, transformers & LLMs → Special topics: SSL, RL, GNNs | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning · The Transformer | Weeks 1–5, through transformers and LLMs. |
| [Cambridge MLBI · Machine Learning and Bayesian Inference](https://www.cl.cam.ac.uk/teaching/2526/MLBayInfer/) | Sean Holden · Lent 2026 | intermediate | Bayesian decision theory → Linear classifiers → Gaussian processes → Support vector machines → k-means & EM → Bayesian networks & MCMC | Kernel methods, SVMs & Gaussian processes · Bayesian inference, graphical models & MCMC | The decision-theory, GP and Bayesian-network lectures. |
| [Cambridge 4F13 · Probabilistic Machine Learning](https://mlg.eng.cam.ac.uk/teaching/4f13/2526/) | Hong Ge, George Cantwell & Ayush Tewari · Michaelmas 2025 | advanced | Bayesian linear regression → Gaussian processes → Gibbs sampling & factor graphs → TrueSkill & message passing → Mixture models & EM → Latent Dirichlet Allocation | Clustering, mixture models & EM · Bayesian inference, graphical models & MCMC | The Gaussian-process and TrueSkill blocks. |
| [Cambridge L101 · Machine Learning for Language Processing](https://www.cl.cam.ac.uk/teaching/2526/L101/) | Andreas Vlachos · Michaelmas 2025 | advanced | Text classification → Generative vs discriminative models → Structured prediction → Sequence tagging & generation → Language modelling & embeddings | Classical NLP, linguistics & lexical IR · Embeddings & vector spaces | The structured-prediction and language-modelling sessions. |
| [Cambridge L171 · Reinforcement Learning](https://www.cl.cam.ac.uk/teaching/2526/L171/) | Rika Antonova · Michaelmas 2025 | advanced | MDPs & TD learning → Q-learning, DQN & MCTS → Policy gradients & PPO → Exploration & sim-to-real → POMDPs & sequence models → Model-based RL & MPC → RLHF & safe RL | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero · Preference alignment: RLHF, DPO | Sessions 1–3 and the RLHF session. |
| [Cambridge L193 · Explainable Artificial Intelligence](https://www.cl.cam.ac.uk/teaching/2526/L193/) | Mateja Jamnik, Mateo Espinosa Zarlenga & Zohreh Shams · Lent 2026 | advanced | XAI taxonomy → Feature importance & saliency → Data attribution → Interpretable-by-design models → Concept-based explanations → Neurosymbolic approaches → Mechanistic interpretability & LLMs | Mechanistic interpretability | The concept-based and mechanistic-interpretability sessions. |
| [Cambridge L46 · Principles of Machine Learning Systems](https://www.cl.cam.ac.uk/teaching/2526/L46/) | Nic Lane & Titouan Parcollet · Lent 2026 | advanced | System performance trade-offs → Distributed learning → Model compression → DL compilers & runtimes → Inference serving → AutoML & federated learning | Distributed training & precision · Serving: batching, paging, prefix caching · Quantization | The distributed-training, compression and serving sessions. |
| [Cambridge L65 · Geometric Deep Learning](https://www.cl.cam.ac.uk/teaching/2526/L65/) | Pietro Liò & Petar Veličković · Lent 2026 | advanced | Symmetry & group theory → Graph data & node embeddings → Sets, grids & point clouds → Convolutional, attentional & MPNN GNNs → Graph rewiring → WL expressivity → E(n)-equivariant GNNs | Graph neural networks & geometric deep learning · The Transformer | The spatial-GNN and expressivity lectures. Not offered in 2026–27. |
| [Cambridge R252 · Theory of Deep Learning](https://www.cl.cam.ac.uk/teaching/2526/R252/) | Challenger Mishra & Mateja Jamnik · Lent 2026 | advanced | Empirical deep-learning phenomena → Interpolation & double descent → Implicit regularisation → Approximation theory → Infinite-width limits → PAC-Bayes bounds for SGD | Model selection, calibration & evaluation · Deep learning theory: NTK, μP & feature learning | The double-descent and infinite-width sessions. |

### ETH Zurich

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [ETH 263-5354 · Large Language Models](https://rycolab.io/classes/llm-s26/) | Mrinmaya Sachan, Ryan Cotterell & Florian Tramèr · Spring 2026 | advanced | Formal definition of language models → Tokenisation & probability distributions → Transformer as a formal model → Pretraining & scaling → Decoding & sampling algorithms → Post-training & alignment → LLM security, privacy & attacks | Statistical LMs & perplexity · The Transformer · Decoding, sampling & speculation · RAG pipelines · Prompt injection & agent security | The lecture notes (Formal Aspects of Language Modeling), part 1. |
| [ETH 252-0220 · Introduction to Machine Learning](https://las.inf.ethz.ch/teaching/introml-s26) | Andreas Krause & Fanny Yang · Spring 2026 | intermediate | Linear & nonlinear regression → Generalisation & regularisation → Classification → Kernel methods → Neural networks & CNNs → Clustering & dimensionality reduction → Probabilistic modelling & GMMs → Large language models | Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes · Bayesian inference, graphical models & MCMC | The generalisation, kernel and probabilistic-modelling lectures. |
| [ETH 252-0535 · Advanced Machine Learning](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2024W&ansicht=ALLE&lerneinheitId=181977&lang=en) | Joachim M. Buhmann & Carlos Cotrini · Autumn 2024 | advanced | What is data → Bayesian learning → Computational learning theory → Bagging & boosting → Max-margin methods → Neural networks → Dimensionality reduction & clustering → Mixture & density models | Statistical learning theory & double descent · Trees, ensembles & tabular ML · Clustering, mixture models & EM | The learning-theory, ensembles and mixture-model lectures. |
| [ETH 261-5110 · Optimization for Data Science](https://odi.inf.ethz.ch/teaching/optimization-for-data-science/) | Niao He & Bernd Gärtner · Fall 2025 | advanced | From learning to optimisation → Convex optimisation theory → First-order methods → Non-smooth & subgradient methods → Second-order methods → Non-convex optimisation → Min-max optimisation | Probability, information & loss · Optimisation & training stability | The first-order and non-convex blocks. |
| [ETH 263-3210 · Deep Learning](https://www.vorlesungen.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2023W&ansicht=KATALOGDATEN&lerneinheitId=172437&lang=en) | Thomas Hofmann · Autumn 2023 (yearly) | advanced | Multi-level representations → Mathematical foundations → Model design → Training → Validation & generalisation → Practical project | Optimisation & training stability · Deep learning theory: NTK, μP & feature learning | The theory lectures; this is not a framework tutorial. |
| [ETH 263-3710 · Machine Perception](https://ait.ethz.ch/teaching/courses/2025-ss-machine-perception) | Otmar Hilliges et al. · Spring 2025 | advanced | Training neural networks → CNNs & RNNs → VAEs & autoregressive models → GANs & normalising flows → Diffusion & foundation models → Human body models → Egocentric vision → Implicit surfaces & NeRFs | Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion · Playable neural worlds & AI-native games | The generative-model series (lectures 5–9). |
| [ETH 263-5210 · Probabilistic Artificial Intelligence](https://las.inf.ethz.ch/teaching/pai-f25) | Andreas Krause · Fall 2025 | advanced | Bayesian linear regression → Gaussian processes → Variational inference → Bayesian deep learning → Active learning & Bayesian optimisation → Diffusion generative models → MDPs & reinforcement learning → Model-based deep RL | Bayesian inference, graphical models & MCMC · Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | The GP, Bayesian deep learning and model-based RL lectures; the free course book covers the rest. |
| 🆕 [ETH 263-5911 · Robot Learning: From Fundamentals to Foundation Models](https://www.vvz.ethz.ch/Vorlesungsverzeichnis/lerneinheit.view?semkez=2026S&ansicht=KATALOGDATEN&lerneinheitId=201901&lang=en) | Oier Mees · Spring 2026 | advanced | Classical robot learning → Imitation learning → Reinforcement learning → Policy optimisation → Vision-language-action models → Robot foundation models | Deep RL: DQN, PPO, actor-critic & AlphaZero · Embodied robotics & spatial/XR assistants | The VLA and robot-foundation-model lectures. |
| [ETH GML · Guarantees for Machine Learning](http://sml.inf.ethz.ch/gml25/syllabus.html) | Fanny Yang · Fall 2025 | advanced | Concentration bounds → Uniform laws & Rademacher complexity → VC & margin bounds → Metric entropy & chaining → Kernel ridge regression → Minimax lower bounds → Double descent | Statistical learning theory & double descent · Model selection, calibration & evaluation | The uniform-convergence and kernel-regression blocks. |

### University of Edinburgh

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Edinburgh FNLP · Foundations of Natural Language Processing](https://opencourse.inf.ed.ac.uk/FNLP) | Edinburgh Informatics · 2026 | intro | Language ambiguity & structure → Text classification → Statistical language models → Word representations → RNNs & sequence models → Attention & Transformers → Evaluation & applications | Classical NLP, linguistics & lexical IR · Neural LMs, seq2seq & attention | The statistical ambiguity and sequence-to-Transformer progression. |
| [Edinburgh ANLP · Accelerated Natural Language Processing](https://opencourse.inf.ed.ac.uk/ANLP) | Sharon Goldwater, Emily Allaway & Alessandro Suglia · Autumn 2026 | intermediate | Statistical properties of language → Text classification & n-grams → Neural language models → Sequence labelling & structure → Attention & Transformers → Pretrained LMs & generation → Multilingual & real-world NLP | Classical NLP, linguistics & lexical IR · The Transformer | The OpenCourseWare weekly materials and linguistics-meets-deep-learning framing. |
| 🆕 [Edinburgh ATNLP · Advanced Topics in Natural Language Processing](https://opencourse.inf.ed.ac.uk/ATNLP) | Edinburgh Informatics · 2025–26 | advanced | Modern LLM foundations → Pretraining & scaling → Adaptation & fine-tuning → Prompting & reasoning → Retrieval & grounding → Evaluation & robustness → Research frontiers in NLP | Pretrain-then-finetune: BERT, GPT, T5 · Benchmarks & contamination | The LLM-era weekly lecture modules on OpenCourseWare. |
| [Edinburgh MLP · Machine Learning Practical](https://opencourse.inf.ed.ac.uk/MLP) | Edinburgh Informatics · 2025–26 | intermediate | NumPy backprop from scratch → Optimisers & learning schedules → Regularisation & normalisation → CNNs & architectures → PyTorch experimental workflow → Systematic ablation & evaluation | Backprop & autograd · Optimisation & training stability | Do the NumPy-to-PyTorch coursework labs in the public GitHub repo. |
| [Edinburgh MLS · Machine Learning Systems](https://opencourse.inf.ed.ac.uk/MLS) | Luo Mai & Yang Cao · 2025–26 | advanced | ML system architectures → Large-scale data & query systems → Distributed training pipelines → Parallelism & scheduling → Model deployment & serving → Performance analysis & debugging | Distributed training & precision · Serving: batching, paging, prefix caching | The distributed training and large-scale serving infrastructure units. |
| [Edinburgh PML · Probabilistic Machine Learning](https://opencourse.inf.ed.ac.uk/PML) | Michael Gutmann · 2025–26 | advanced | Representing probabilistic models → Directed & undirected graphs → Exact inference → Actions & decision making → Parameter learning & EM → Approximate inference & MCMC → Variational inference | Bayesian inference, graphical models & MCMC · Deep generative models: VAE, GAN, flows & diffusion | The exact-vs-approximate inference and decision-making modules. |
| [Edinburgh ASR · Automatic Speech Recognition](https://opencourse.inf.ed.ac.uk/ASR) | Edinburgh CSTR · 2026 | advanced | Speech signals & acoustic features → HMMs & Gaussian mixtures → Hybrid DNN-HMM systems → WFST decoding & language models → End-to-end CTC & transducers → Attention-based ASR → Self-supervised speech models | Speech-to-text (ASR) | The decoding, CTC/transducer and modern self-supervised speech units. |
| [Edinburgh MCI · Methods for Causal Inference](https://opencourse.inf.ed.ac.uk/MCI) | Edinburgh Informatics · 2025–26 | advanced | Causal vs associational estimation → Randomised trials vs observational data → Rubin's Potential Outcomes → Pearl's structural causal models → Confounding & identification → Unobserved variables & sensitivity | Causal inference, DAGs & counterfactuals | Compare the Potential Outcomes and Pearl DAG frameworks side by side. |
| [Edinburgh ARO · Advanced Robotics](https://opencourse.inf.ed.ac.uk/ARO) | Edinburgh Informatics · 2025–26 | advanced | Robot kinematics & dynamics → Robot control theory → Motion planning → Trajectory optimisation → Manipulation in simulation → Robot learning | Embodied robotics & spatial/XR assistants | The motion-planning, optimisation and simulation-practical units. |

### EPFL

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [EPFL CS-552 · Modern Natural Language Processing](https://nlp.epfl.ch/cs-552-modern-nlp/) ▶ | Antoine Bosselut · Spring 2026 | intermediate | Language modelling & tokenization → Transformers & self-attention → Pretraining & transfer learning → Fine-tuning & adaptation → Prompting & reasoning → Retrieval & grounding → Evaluation & societal impact | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 | The pretraining and generation lectures. |
| [EPFL CS-433 · Machine Learning](https://github.com/epfml/ML_course) ▶ | Martin Jaggi & Nicolas Flammarion · Fall 2026 | intermediate | Regression & optimisation → Cross-validation & bias–variance → Classification, SVMs & kernels → Neural nets & backprop → CNNs & Transformers → Clustering, GMMs & EM → PCA & matrix factorisation → Self-supervised learning & LLMs | Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes | The open GitHub lecture notes and clean from-scratch optimisation/regression labs. |
| [EPFL CS-439 · Optimization for Machine Learning](https://github.com/epfml/OptML_course) | Martin Jaggi & Nicolas Flammarion · Spring 2026 | advanced | Convexity & gradient descent → Proximal & subgradient methods → Stochastic & online optimisation → Coordinate descent & Frank–Wolfe → Accelerated methods → Primal–dual & Fenchel duality → Second-order & quasi-Newton → Non-convex & saddle points | Linear algebra, calculus & optimization · Optimisation & training stability | The SGD, acceleration and non-convex optimisation notes in the GitHub repo. |
| [EPFL EE-559 · Deep Learning](https://edu.epfl.ch/coursebook/en/deep-learning-EE-559) | Andrea Cavallaro · Spring 2026 | intermediate | Loss functions & data provenance → Gradients & initialisation → Generalisation & regularisation → Transformers → Graph neural networks → VAEs & GANs → Diffusion & multimodal models → Interpretability & fairness | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models | The Transformers, generative models and multimodal/interpretability blocks. |
| [EPFL EE-568 · Reinforcement Learning](https://edu.epfl.ch/coursebook/en/reinforcement-learning-EE-568) | Volkan Cevher · Fall 2026 | advanced | MDPs & dynamic programming → Linear programming for MDPs → Q-learning & SARSA → Policy gradients, TRPO & PPO → Imitation & inverse RL → Offline reinforcement learning → Markov games & equilibria → Robust RL | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | The optimisation-lens policy-gradient and robust/Markov-game units. |
| 🆕 [EPFL CS-461 · Foundation Models and Generative AI](https://edu.epfl.ch/coursebook/en/foundation-models-and-generative-ai-CS-461) | EPFL IC Faculty · 2025–26 | advanced | Generative model families → Autoregressive & flow models → Diffusion & variational inference → Tokenisation & scaling → Multimodal foundation models → Prompting & adaptation → Reasoning & scientific domains | Deep generative models: VAE, GAN, flows & diffusion · Pretrain-then-finetune: BERT, GPT, T5 · Vision-language & omni models | The generative-families unification and multimodal adaptation blocks. |
| 🆕 [EPFL EE-628 · Training Large Language Models](https://edu.epfl.ch/coursebook/en/training-large-language-models-EE-628) | Volkan Cevher & Caglar Gulcehre · Spring 2026 | advanced | Dataset construction & curation → Pretraining optimisation → Scaling laws → Distributed pretraining strategies → Synthetic data generation → Post-training & alignment | Pretraining & synthetic data · Scaling laws & compute budgets · Preference alignment: RLHF, DPO | The data-construction, scaling-laws and pretraining-optimisation units. |
| 🆕 [EPFL CS-503 · Visual Intelligence · Foundation Model Labs](https://github.com/EPFL-VILAB/CS-503-FM-Homework) | EPFL VILAB · 2025–26 | advanced | Autoregressive Transformer (GPT) → Visual tokenisation → Masked image generation (MaskGIT) → Multimodal 4M architecture → Cross-modal training & sampling | Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Vision-language & omni models | Work through all three PyTorch notebooks — especially Part 3 (4M multimodal model). |

### TU Munich

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [TUM IN2346 · Introduction to Deep Learning](https://www.3dunderstanding.org/i2dl-w26/) ▶ | Angela Dai (2026/27); Matthias Nießner earlier · Winter 2026/27 | intro | ML basics & loss functions → Neural networks & backprop → Optimisation & regularisation → CNNs & training tricks → RNNs & sequence modelling → Attention & Transformers → Autoencoders & generative models | Backprop & autograd · Optimisation & training stability | The backprop and optimisation lectures. |
| [TUM IN2390 · Advanced Deep Learning for Computer Vision](https://niessner.github.io/ADL4CV/) ▶ | Matthias Nießner · Winter 2026/27 | advanced | 3D deep learning → Neural fields & implicit surfaces → 3D Gaussian splatting → Generative adversarial networks → Diffusion & 3D generation → Representation & similarity learning → Vision-and-language models | Computer vision & 3D: ViT, detection, SAM & 3DGS · Deep generative models: VAE, GAN, flows & diffusion | The 3D deep learning, 3D Gaussian splatting and generative vision slides. |
| [TUM IN2064 · Machine Learning](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2026-27/machine-learning/) | Stephan Günnemann · Winter 2026/27 | intermediate | Probabilistic modelling → Linear & Bayesian regression → Classification & logistic models → SVMs & kernels → Mixture models & EM → Dimensionality reduction → Graphical models → Intro deep learning | Kernel methods, SVMs & Gaussian processes · Clustering, mixture models & EM · Bayesian inference, graphical models & MCMC | The probabilistic inference, kernels and mixture-model blocks. |
| [TUM IN2323 · Machine Learning for Graphs and Sequential Data](https://www.cs.cit.tum.de/en/daml/lehre/sommersemester-2026/machine-learning-for-graphs-and-sequential-data/) | Stephan Günnemann · Summer 2026 | advanced | Graph representations & random walks → Spectral graph theory → Graph neural networks → GNN expressivity & scaling → Graph generative models → Sequential data & RNNs → Temporal point processes | Time series, state spaces & forecasting · Graph neural networks & geometric deep learning | The GNN architecture, expressivity and temporal-sequence units. |
| 🆕 [TUM CIT4230001 · Advanced Machine Learning: Deep Generative Models](https://www.cs.cit.tum.de/en/daml/lehre/sommersemester-2026/advanced-machine-learning-deep-generative-models/) | Stephan Günnemann · Summer 2026 | advanced | Normalising flows → Variational inference & VAEs → Generative adversarial networks → Autoregressive models → Energy-based models → Score matching & diffusion → Flow matching & evaluation | Deep generative models: VAE, GAN, flows & diffusion | The normalising flows, variational inference and score/diffusion lectures. |
| 🆕 [TUM CIT4230002 · Robust Machine Learning](https://www.cs.cit.tum.de/en/daml/lehre/wintersemester-2025-26/robust-machine-learning/) | Stephan Günnemann · Winter 2025/26 | advanced | Aspects of ML robustness → Adversarial attacks on neural nets → Adversarial training & defences → Formal robustness certification → Distribution shift & uncertainty → Robustness of LLMs | Prompt injection & agent security · Guardrails & safety training | The robustness-certification and LLM-robustness units. |
| [TUM IN2375 · Computer Vision III: Detection, Segmentation and Tracking](https://cvg.cit.tum.de/teaching/ws2025/cv3) | Daniel Cremers & Laura Leal-Taixé · Winter 2025/26 | advanced | Dense prediction foundations → Object detection architectures → Semantic segmentation → Instance & panoptic segmentation → Multi-object tracking → Video & foundation vision models | Computer vision & 3D: ViT, detection, SAM & 3DGS | The detection, segmentation and multi-object tracking modules. |
| [TUM IN2228 · Computer Vision II: Multiple View Geometry](https://cvg.cit.tum.de/teaching/online/mvg) ▶ | Daniel Cremers · online lectures | advanced | Rigid-body motion & Lie groups → Camera projection models → Epipolar geometry → Two-view 3D reconstruction → Bundle adjustment → Direct methods & visual SLAM | Linear algebra, calculus & optimization · Computer vision & 3D: ViT, detection, SAM & 3DGS | The Lie-group motion, epipolar geometry and bundle-adjustment lectures. |

### University of Oxford

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| 🆕 [Oxford GeoDL · Geometric Deep Learning](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/geodl/) | Michael Bronstein · Hilary Term 2026 | advanced | Symmetry, groups & invariance → Geometric DL blueprint → Grids & CNNs → Graphs & message-passing GNNs → Sets & Transformers → Manifolds & meshes → Equivariant 3D molecular networks | Core architectures: MLP, CNN, RNN, residual · Graph neural networks & geometric deep learning · The Transformer · Biology, chemistry & materials AI | The symmetry blueprint and equivariant/graph-Transformer lectures. |
| [Oxford AI · Artificial Intelligence](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ai/) | Sara Bernardini · Hilary 2026 | intro | Uninformed search → Informed search & A* → Local search → Classical planning → Constraint satisfaction → Adversarial search | Planning & reasoning in agents | The search and planning lectures. |
| [Oxford DLH · Deep Learning in Healthcare](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/dlhealthcare/) | Ana Namburete · Hilary 2026 | intermediate | Healthcare data & governance → Neural-network training basics → CNNs & UNet segmentation → Transformers for clinical text → Limited-data strategies → Generative models → Robustness, bias & privacy | Core architectures: MLP, CNN, RNN, residual · Healthcare, clinical & medical AI · Privacy, PII, confidential AI & unlearning | Module 2 (architectures) and the robustness/privacy lectures. |
| [Oxford Deep NLP · Deep Learning for Natural Language Processing](https://github.com/oxford-cs-deepnlp-2017/lectures) ▶ | Phil Blunsom with DeepMind researchers · Hilary 2017 | intermediate | Word-level semantics → RNN language models → Text classification → Conditional LMs & attention → Speech recognition & TTS → Question answering & memory | Neural LMs, seq2seq & attention · The Transformer · Speech-to-text (ASR) | The language-modelling and attention lectures (3–8). |
| [Oxford ML · Machine Learning](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/ml/) | Seth Flaxman · Michaelmas 2025 | intermediate | Linear regression → MLE, MAP & Bayesian estimation → Regularisation & generalisation → Linear classifiers → SVMs & kernels → Neural networks & backprop → Clustering & PCA | Model selection, calibration & evaluation · Linear & generalized linear models · Kernel methods, SVMs & Gaussian processes | The estimation, regularisation and kernel lectures. |
| [Oxford UDL · Uncertainty in Deep Learning](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/UDL/) | Yarin Gal · Michaelmas 2025 | advanced | Bayesian probability & modelling → Aleatoric vs epistemic uncertainty → Variational inference & KL → Reparametrisation & Monte Carlo → Bayesian neural networks → Dropout as approximate inference → Active learning applications | Bayesian inference, graphical models & MCMC · Deep generative models: VAE, GAN, flows & diffusion | The variational-inference and BNN lectures. |
| [Oxford Vision · Computer Vision](https://www.cs.ox.ac.uk/teaching/courses/2025-2026/vision/) | Christian Rupprecht · Michaelmas 2025 | advanced | Filtering & Fourier transforms → Matching & retrieval → CNNs & vision Transformers → Detection & segmentation → Video & tracking → Generative models → 3D geometry & reconstruction → Vision and language | Computer vision & 3D: ViT, detection, SAM & 3DGS · Self-supervised & contrastive learning · Vision-language & omni models | The CNN, Transformer, detection and representation-learning lectures. |

### UCL × Google DeepMind

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [UCL · Reinforcement Learning Lecture Series](https://www.youtube.com/playlist?list=PLqYmG7hTraZDVH599EItlEWsUOsJbAodm) ▶ | Hado van Hasselt, Diana Borsa & Matteo Hessel · 2021 | intermediate | RL problem & MDPs → Exploration & bandits → Dynamic programming → Model-free prediction & TD → Model-free control & Q-learning → Function approximation & DQN → Policy gradients & actor-critic → Planning, Dyna & AlphaZero | Reinforcement learning fundamentals | Lectures 1–9. |
| [UCL · Reinforcement Learning (David Silver)](https://davidstarsilver.wordpress.com/teaching/) ▶ | David Silver · 2015 | intermediate | Introduction to RL → Markov decision processes → Planning by dynamic programming → Model-free prediction → Model-free control → Value function approximation → Policy gradient methods → Integrating learning & planning | Reinforcement learning fundamentals | Lectures 1–7. |
| [UCL COMP0088 · Introduction to Machine Learning](https://www.ucl.ac.uk/module-catalogue/modules/introduction-to-machine-learning-COMP0088) | Matthew Caldwell · 2026/27 | intermediate | Neural nets for regression & classification → Convolutional networks → Recurrent networks → k-means & PCA → Embeddings & representation learning → Autoencoders & GANs | Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning | The unsupervised and representation-learning weeks. |
| [UCL COMP0090 · Introduction to Deep Learning](https://github.com/YipengHu/COMP0090) | Yipeng Hu · Term 1, 2026/27 | intermediate | Training deep networks → Generalisation vs memorisation → Inductive bias & equivariance → Self-supervised representations → Pretraining & transfer → Diffusion models | Deep learning theory: NTK, μP & feature learning · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion | The generalisation-vs-memorisation and diffusion activities. |
| [UCL COMP0083 · Advanced Topics in ML · Kernel Methods](https://www.gatsby.ucl.ac.uk/~gretton/coursefiles/rkhscourse.html) | Arthur Gretton · Fall 2026 | advanced | Kernels & feature spaces → RKHS & smoothness → Kernel ridge & kernel PCA → MMD & two-sample tests → HSIC & independence → Kernel Stein discrepancy → SVMs & representer theorem → Causal effects with kernels | Kernel methods, SVMs & Gaussian processes · Causal inference, DAGs & counterfactuals | Lectures 1–5 up to MMD. |
| [UCL COMP0086/0085 · Probabilistic & Unsupervised Learning · Approximate Inference](http://www.gatsby.ucl.ac.uk/teaching/courses/ml1/) | Peter Orbanz & Maneesh Sahani · Fall 2026 | advanced | Probabilistic learning basics → Latent-variable models & EM → Markov chains & MCMC → Graphical models & junction tree → Gaussian processes → Variational methods & EP → Belief propagation → Recognition models | Clustering, mixture models & EM · Bayesian inference, graphical models & MCMC · Deep generative models: VAE, GAN, flows & diffusion | The EM, variational and EP lectures. |

### Imperial College London

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Imperial COMP70015 · Mathematics for Machine Learning](https://www.imperial.ac.uk/computing/current-students/courses/70015/) | Imperial Computing · 2025–26 | intro | Multivariate calculus & Einstein notation → Multivariate probability & Bayes → MLE & Monte Carlo estimation → Validation & concentration bounds → Gradient descent convergence → PCA, eigendecomposition & SVD → Bayesian & MAP inference → Bayesian linear regression | Linear algebra, calculus & optimization · Probability, information & loss · Bayesian inference, graphical models & MCMC | Pair this syllabus with the free Deisenroth–Faisal–Ong MML book. |
| [Imperial COMP70050 · Introduction to Machine Learning](https://www.imperial.ac.uk/computing/current-students/courses/70050/) | Imperial Computing · 2025–26 | intermediate | ML taxonomies & bias–variance → kNN & decision trees → Evaluation & statistical significance → MLPs & backpropagation → Regularisation & tuning → Unsupervised clustering → Evolutionary & quality-diversity search | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Backprop & autograd | The model-evaluation significance block and the quality-diversity optimisation unit. |
| [Imperial COMP70010 · Deep Learning](https://www.imperial.ac.uk/computing/current-students/courses/70010/) | Imperial Computing · 2025–26 | advanced | CNNs & RNNs → Attention & Transformers → VAEs & GANs → Diffusion models → Flow matching & rectified flow → Multimodal image & 3D generation → Embodied AI & VLA models → Scalability & compute constraints | Deep generative models: VAE, GAN, flows & diffusion · Vision-language & omni models · World models & embodied agents (VLA) | The flow-matching, multimodal 3D generation and VLA units — unusually current. |
| [Imperial COMP70028 · Reinforcement Learning](https://www.imperial.ac.uk/computing/current-students/courses/70028/) | Imperial Computing · 2025–26 | advanced | MDPs & dynamic programming → TD learning & tabular Q-learning → DQN, Double DQN & Rainbow → Policy gradients & REINFORCE → Actor-critic, PPO & SAC → Model-based RL: Dyna-Q to PETS → Dreamer & MuZero | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | Follow the tabular-to-deep progression and the model-based Dreamer/MuZero block. |
| [Imperial COMP70016 · Natural Language Processing](https://www.imperial.ac.uk/computing/current-students/courses/70016/) | Imperial Computing · 2025–26 | intermediate | Intro NLP & preprocessing → Word meaning & representations → Text classification → N-gram & RNN language models → Attention, Transformers & GPT → LLM training & fine-tuning → Benchmarking & evaluation | Embeddings & vector spaces · Pretrain-then-finetune: BERT, GPT, T5 · Benchmarks & contamination | The LLM training, fine-tuning and benchmarking/evaluation units. |
| 🆕 [Imperial COMP70114 · Machine Learning Systems and Hardware](https://www.imperial.ac.uk/computing/current-students/courses/70114/) | Imperial Computing · 2025–26 | advanced | DNN workload analysis → Roofline: memory vs compute bound → ML compilers & graph IR → Kernel & operator fusion → GPU & accelerator hardware → Quantisation & pruning → Hardware–algorithm co-design | GPU performance & the roofline · Kernels & FlashAttention · Quantization | The roofline workload analysis and ML compiler kernel-fusion units. |

### University of Tübingen

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Tübingen · Mathematics for Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij1a6KdEy8PVE9zoCv6SlHRS) ▶ | Ulrike von Luxburg · Winter 2020/21 recordings | intro | Linear algebra & vector spaces → Matrix decompositions & SVD → Multivariable calculus & gradients → Convex & numerical optimisation → Probability & distributions → Statistical estimation & testing | Linear algebra, calculus & optimization · Probability, information & loss | The linear algebra and probability blocks. |
| [Tübingen · Probabilistic Machine Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij0hPfU7Yuz8J9WXjlb3MFjm) ▶ | Philipp Hennig · Summer 2025 recordings | advanced | Probabilistic reasoning & Bayes → Gaussian distributions & inference → Linear regression & kernels → Gaussian processes → Graphical models → Sampling & MCMC → Variational inference → Probabilistic numerics | Probability, information & loss | The opening lectures, up to Gaussian inference. |
| [Tübingen · Deep Learning](https://www.youtube.com/playlist?list=PL05umP7R6ij3NTWIdtMbfvX7Z-4WEXRqD) ▶ | Andreas Geiger · Winter 2020/21 recordings | intermediate | Machine learning foundations → Computation graphs & backprop → Optimisation & regularisation → Convolutional neural networks → Recurrent & attention models → Generative models: VAEs & GANs → Self-supervised & 3D deep learning | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | The computation-graph and optimisation lectures. |
| 🆕 [Tübingen · AI Safety](https://github.com/aisa-group/tue-ai-safety-course) ▶ | Maksym Andriushchenko, Jonas Geiping & Sahar Abdelnabi · Summer 2026 | intermediate | AI safety threat models → Alignment & preference training → Adversarial attacks & jailbreaks → Prompt injection & agent security → Interpretability & monitoring → Red-teaming & safety evaluations → Governance & frontier risk | Prompt injection & agent security · Guardrails & safety training | The agent-safety lectures. |

### National University of Singapore

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [NUS CS3244 · Machine Learning](https://knmnyn.github.io/cs3244-2210/) | Min-Yen Kan · NUS SoC | intro | Concept learning & decision trees → Linear & logistic regression → Bias–variance & regularisation → SVMs & kernels → Neural networks → Ensemble methods → Clustering & PCA | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The supervised foundations and model-selection schedule. |
| [NUS CS4248 · Natural Language Processing](https://knmnyn.github.io/cs4248-2020/) | Min-Yen Kan · NUS SoC | intermediate | Text processing & tokenisation → N-gram language models → Text classification → Sequence tagging & HMMs → Parsing & semantics → Word embeddings → RNNs & Transformers | Classical NLP, linguistics & lexical IR · Statistical LMs & perplexity · Neural LMs, seq2seq & attention | The n-gram, sequence-tagging and Transformer progression. |
| [NUS CS5242 · Neural Networks and Deep Learning](https://nusmods.com/courses/CS5242) | NUS School of Computing · 2025–26 | intermediate | Feedforward nets & backprop → Optimisation & regularisation → Convolutional neural networks → Recurrent & sequence models → Attention & Transformers → Generative models → Vision & NLP applications | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | The CNN, sequence/attention and deep-optimisation blocks. |
| [NUS CS4246 · AI Planning and Decision Making](https://nusmods.com/courses/CS4246) | NUS School of Computing · 2025–26 | intermediate | Classical & heuristic planning → Markov decision processes → Value & policy iteration → POMDPs & belief states → Model-free RL & Q-learning → Deep RL: DQN & PPO → Multi-agent decision making | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | The MDP/POMDP planning and deep RL units. |

### National Taiwan University

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [NTU · Machine Learning / Generative AI](https://speech.ee.ntu.edu.tw/~hylee/ml/2026-spring.php) ▶ | Hung-yi Lee · Spring 2026 | intro | Generative AI & LLM overview → Inside Transformer & LLM internals → Pretraining & instruction tuning → Alignment & reasoning models → AI agents & tool use → Multimodal & speech models → Evaluation, editing & safety | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Tool use & the agent loop · Speech-to-speech & full-duplex models | The 2026 lectures on how LLMs are trained and on agents. |
| [NTU GenAI · Introduction to Generative AI](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php) ▶ | Hung-yi Lee · Spring 2024 | intro | What is generative AI → Prompting & reasoning → LLM pretraining → Instruction tuning (SFT) → RLHF & alignment → Tool use & AI agents → Evaluating generative AI → Safety & ethics | Pretrain-then-finetune: BERT, GPT, T5 · Prompt engineering · Tool use & the agent loop | The three-stage LLM training arc and the AI-agent and tool-use lectures. |
| [NTU DLHLP · Deep Learning for Human Language Processing](https://speech.ee.ntu.edu.tw/~hylee/dlhlp/2020-spring.php) ▶ | Hung-yi Lee · Spring 2020 | intermediate | Speech recognition (ASR) → Voice conversion → Speech separation → Speech synthesis (TTS) → Speaker verification → BERT & pretrained LMs → Non-autoregressive generation → Text style transfer | Pretrain-then-finetune: BERT, GPT, T5 · Speech-to-text (ASR) · Text-to-speech & voice design | The speech recognition/synthesis half and the BERT/non-autoregressive generation lectures. |

### Tsinghua University

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Tsinghua Deep Learning · Deep Learning](https://openpsi-project.github.io/DeepLearning2025/) ▶ | Yi Wu · Spring 2025 | intermediate | Deep learning overview → Backpropagation from scratch → Supervised learning & CNNs → Sequence modelling → Modern language models → Structures in deep learning → Beyond supervised learning | Backprop & autograd · Neural LMs, seq2seq & attention · Pretrain-then-finetune: BERT, GPT, T5 | The sequence-modelling and modern-language-models lectures with public slides. |
| 🆕 [Tsinghua AML-LLM · Advanced Machine Learning: Large Language Models](https://github.com/dujh22/AML-LLM) | Jie Tang & Jinhua Du · 2025 | advanced | Deep learning fundamentals → Transformer architectures → In-context learning → LLM pretraining → Supervised fine-tuning → Alignment & post-training → Inference & applications | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Instruction tuning (SFT) | The Transformer, pretraining and post-training chapters in the open repo. |
| [Tsinghua ML · Machine Learning Course](https://github.com/THUDM/Tsinghua-ML-Course) | THUDM · Tsinghua · open repo | intermediate | Linear models & classification → Decision trees & ensembles → SVMs & kernels → Clustering & dimensionality reduction → Probabilistic models → Neural networks | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Use the problem sets and lab notebooks for classical ML practice. |

### Other North American universities

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [UMass CS685 · Advanced Natural Language Processing](https://people.cs.umass.edu/~miyyer/cs685/) ▶ | Mohit Iyyer (recorded lectures) · recordings to 2024 | intermediate | Language modelling fundamentals → Transformers & decoding → Pretraining & scaling → Fine-tuning & PEFT → Prompting & in-context learning → Retrieval-augmented generation → Evaluation & hallucination → Interpretability & alignment | Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · In-context learning & emergence | The lectures on prompting and on evaluation. |
| [JHU 601.471/671 · NLP: Self-Supervised Models](https://self-supervised.cs.jhu.edu/fa2026/) ▶ | Daniel Khashabi · Fall 2026 | intermediate | N-grams & neural language models → Self-supervised representations → Transformers & pretraining → In-context learning & prompting → Fine-tuning & instruction tuning → Retrieval & tool use → Evaluation & reliability | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · In-context learning & emergence | The Transformer and prompting lectures. |
| [Penn CIS 7000 · Large Language Models](https://llm-class.github.io/) | Mayur Naik · Fall 2024 | intermediate | Transformer architecture → Pretraining & scaling → Tokenization & data → Fine-tuning & PEFT → Preference alignment → Retrieval-augmented generation → LLM agents & tool use → Evaluation & safety | The Transformer · Pretrain-then-finetune: BERT, GPT, T5 · Parameter-efficient fine-tuning · RAG pipelines | The homework. |
| [Waterloo CS886 · Recent Advances on Foundation Models](https://cs.uwaterloo.ca/~wenhuche/teaching/cs886/) ▶ | Wenhu Chen · Winter 2024 | advanced | Transformer foundations → Large language models → Pretraining & scaling → Instruction tuning & alignment → Vision-language models → Diffusion & image generation → Multimodal reasoning & agents | Deep generative models: VAE, GAN, flows & diffusion · Pretrain-then-finetune: BERT, GPT, T5 · Vision-language & omni models | The vision-language and diffusion sessions. |
| [Mila IFT6135 · Representation Learning](https://sites.google.com/view/ift6135b-h2026/course-description) ▶ | Aaron Courville · Winter 2026 | advanced | Deep learning & backprop → Optimisation & regularisation → CNNs & vision architectures → Sequence models & Transformers → VAEs & normalising flows → GANs & diffusion models → Self-supervised representation learning | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | The generative-model lectures. |

### Other European universities

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [Geneva · Deep Learning Course](https://fleuret.org/dlc/) ▶ | François Fleuret · recordings and slides | intermediate | Tensors & PyTorch fundamentals → Autograd & backpropagation → Initialisation & optimisation → CNNs & residual networks → Attention & Transformers → Autoencoders & generative models → Practical debugging & training | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · The Transformer | Lectures 3–5 and the attention lecture. |
| [UvA DL1/DL2 · Deep Learning notebooks](https://uvadlc-notebooks.readthedocs.io/) ▶ | Phillip Lippe · 2025–26 | intermediate | PyTorch & JAX fundamentals → Activation functions & init → Optimisation & normalisation → Inception, ResNet & DenseNet → Transformers & multi-head attention → Graph neural networks → Energy models, VAEs & flows → Autoregressive & diffusion models | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion · The Transformer | Tutorials 3–6. |

### Asia

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| [KAIST CS576/AI602 · Advanced Deep Learning](https://github.com/sjhwang82/AdvancedML) | Sung Ju Hwang · Fall | advanced | Vision Transformers → Self-supervised learning → Bayesian deep learning & MCMC → Advanced GANs & diffusion → Large language models → Multimodal generative models → Deep & offline RL → Meta- & continual learning | Bayesian inference, graphical models & MCMC · Self-supervised & contrastive learning · Deep generative models: VAE, GAN, flows & diffusion · Continual learning & test-time training | The Bayesian deep learning, diffusion, LLM and continual-learning reading blocks. |
| [KAIST CS475 · Machine Learning for NLP](https://github.com/uilab-kaist/cs475-mlnlp-fall-2023) | Alice Oh · Fall 2023 | advanced | Statistical ML for text → Graphical models in NLP → Bayesian & nonparametric models → Word & sentence representations → Deep learning for NLP → Multilingual NLP → Paper replication projects | Bayesian inference, graphical models & MCMC · Classical NLP, linguistics & lexical IR · Core NLP tasks: extraction, QA & translation | The probabilistic text-modelling and paper-replication blocks. |

### DeepLearning.AI & Coursera

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Coursera · DeepLearning.AI · Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) ▶ | Andrew Ng (Stanford × DeepLearning.AI) · Updated 2025 | intro | The classic 3-course introductory ML sequence rebuilt in Python/scikit-learn/TensorFlow: supervised learning, trees, neural nets, recommenders and RL. | Model selection, calibration & evaluation · Trees, ensembles & tabular ML · Reinforcement learning fundamentals | Course 1 & 2 if you want the cleanest zero-to-one classical ML ramp. |
| ★ [Coursera · DeepLearning.AI · Deep Learning Specialization](https://www.coursera.org/specializations/deep-learning) ▶ | Andrew Ng · 5-course specialization | intro | The five-course deep-learning standard: neural nets from NumPy, hyperparameter tuning, ML project strategy, CNNs, and sequence models / attention. | Backprop & autograd · Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual · Neural LMs, seq2seq & attention | Courses 1, 3 (Structuring ML Projects) and 5 (Sequence Models). |
| [Coursera · DeepLearning.AI × AWS · Generative AI with Large Language Models](https://www.coursera.org/learn/generative-ai-with-llms) ▶ | AWS & DeepLearning.AI · 3-week full course | intermediate | Compact end-to-end LLM engineering lifecycle: Transformer architecture, scaling laws, LoRA/PEFT, RLHF alignment, and deployment trade-offs. | Pretrain-then-finetune: BERT, GPT, T5 · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | Weeks 2–3 on PEFT, RLHF and deployment. |
| ★ 🆕 [DeepLearning.AI · Coursera · Agentic AI](https://www.deeplearning.ai/courses/agentic-ai) ▶ | Andrew Ng · Oct 2025 (5 modules, ~10 h) | intermediate | Andrew Ng's flagship full course on building agentic workflows in pure Python before frameworks: Reflection, Tool Use, Planning, Multi-Agent patterns, and systematic error analysis. | Tool use & the agent loop · Workflow patterns, durable execution & human-in-the-loop · Planning & reasoning in agents · Agent evaluation & reliability | All 5 modules — especially the error-analysis and component-eval lessons. |
| ★ 🆕 [DeepLearning.AI · Coursera · Retrieval Augmented Generation (RAG)](https://www.deeplearning.ai/courses/retrieval-augmented-generation) ▶ | Zain Hasan · July 2025 (5 modules, ~26 h) | intermediate | End-to-end production RAG full course: BM25 + dense hybrid search, chunking, vector databases, query parsing, and production evaluation/monitoring with Phoenix. | Ingestion, chunking & vector databases · Search & retrieval · RAG pipelines · Evaluating RAG | Modules 2, 3 and 5 for hybrid retrieval and production RAG evals. |
| ★ 🆕 [DeepLearning.AI × Chroma · Context Engineering](https://www.deeplearning.ai/courses/context-engineering) ▶ | Jeff Huber & Drew Breunig · 2026 full course | intermediate | Dedicated 2026 full course tackling Context Rot by building agent harnesses from scratch in Python: agentic search, pruning, compaction, scratchpads, and cross-session memory. | Context engineering · Harness engineering · Query understanding & agentic RAG · Agent memory | The compaction, agentic-search and memory modules. |
| 🆕 [DeepLearning.AI × Arize AI · Evaluating and Improving Agentic Applications](https://www.deeplearning.ai/courses/evaluating-and-improving-agentic-applications) ▶ | DeepLearning.AI & Arize AI · 2026 (~15 h, 10 labs) | intermediate | Full 2026 course on agent reliability: reading production traces, error taxonomy, turning failures into golden test suites, code graders, and validated LLM judges. | Error analysis & LLM judges · Agent evaluation & reliability · Observability & tracing | The trace-reading and LLM-judge validation labs. |
| 🆕 [DeepLearning.AI × AMD · Fine-tuning & RL for LLMs: Intro to Post-training](https://www.deeplearning.ai/courses/fine-tuning-and-reinforcement-learning-for-llms-intro-to-post-training) ▶ | Sharon Zhou · 2025–2026 (5 modules, ~13 h) | intermediate | Full post-training curriculum covering SFT, LoRA, RLHF, reward modeling, PPO/GRPO, detecting reward hacking, synthetic data curation, and cost-aware production pipelines. | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning · Parameter-efficient fine-tuning | Modules 2–4 for SFT + RLHF/GRPO + synthetic data quality. |
| 🆕 [DeepLearning.AI × Predibase · Reinforcement Fine-Tuning LLMs with GRPO](https://www.deeplearning.ai/courses/reinforcement-fine-tuning-llms-grpo) ▶ | Travis Addair & Arnav Garg · May 2025 (~2 h) | advanced | Focused technical deep dive into Group Relative Policy Optimization (GRPO) for multi-step math/code reasoning with programmable reward functions and anti-hacking penalties. | RL with verifiable rewards & reasoning · Training agents (agentic RL) | The reward-design and GRPO training notebook. |
| ★ 🆕 [DeepLearning.AI × Anthropic · Claude Code: A Highly Agentic Coding Assistant](https://www.deeplearning.ai/short-courses/claude-code-a-highly-agentic-coding-assistant/) ▶ | Elie Schoppik (Anthropic) · 2025–2026 (~2 h) | intro | Official hands-on short course on mastering Claude Code across real codebases: CLAUDE.md memory, planning & thinking modes, MCP servers, GitHub integration, and parallel git worktree sessions. | Harness engineering · Agentic workspaces & parallel worktrees · Coding-agent harnesses | The CLAUDE.md, MCP tool wiring, and parallel worktree workflow lessons. |
| ★ 🆕 [DeepLearning.AI × Anthropic · MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/) ▶ | Elie Schoppik (Anthropic) · 2025 (~2 h) | intermediate | Build and deploy Model Context Protocol (MCP) servers and clients from scratch, connecting tools, resources, and prompt templates across Claude and custom apps. | Structured output & function calling · Protocols & skills: MCP, A2A | Build both a local stdio server and a remote deployable MCP server. |
| ★ 🆕 [DeepLearning.AI × Anthropic · Agent Skills with Anthropic](https://www.deeplearning.ai/short-courses/agent-skills-with-anthropic/) ▶ | Anthropic Engineering · 2026 (~2 h) | intermediate | Design reusable, progressively-disclosed SKILL.md agent skills and combine them with MCP servers and subagents to build modular, low-context-bloat workflows. | Context engineering · Spec-driven dev & agent skills · Protocols & skills: MCP, A2A | The SKILL.md progressive disclosure and subagent composition lessons. |
| 🆕 [DeepLearning.AI × Google Cloud & IBM · A2A: The Agent2Agent Protocol](https://www.deeplearning.ai/short-courses/a2a-the-agent2agent-protocol/) ▶ | Google Cloud & IBM Research · 2025–2026 (~2 h) | intermediate | Standardize communication across multi-framework agents using Agent Cards, A2A servers/clients, and hierarchical or sequential cross-agent orchestration. | Protocols & skills: MCP, A2A · Multi-agent systems | Wrapping heterogenous agents behind A2A Agent Cards. |
| ★ [DeepLearning.AI × LangChain · AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) ▶ | Harrison Chase & Rotem Weiss · 2024–2025 (~2 h) | intermediate | Build an agent loop from scratch in Python first, then rebuild it as a persistent, checkpointed, human-in-the-loop stateful graph in LangGraph. | Graph engineering · Agent frameworks & SDKs · Workflow patterns, durable execution & human-in-the-loop | Lessons 1–4 (from-scratch loop → graph state → persistence & HITL). |
| 🆕 [DeepLearning.AI × LangChain · Long-Term Agentic Memory With LangGraph](https://www.deeplearning.ai/short-courses/long-term-agentic-memory-with-langgraph/) ▶ | Harrison Chase & Will Fu-Hinthorn · 2025 (~2 h) | intermediate | Implement semantic, episodic, and procedural long-term memory for agents using LangGraph and LangMem so agents learn user preferences and rules across sessions. | Context engineering · Agent memory | The semantic vs episodic vs procedural memory distinction and implementation. |
| [DeepLearning.AI × crewAI · Multi AI Agent Systems with crewAI](https://www.deeplearning.ai/short-courses/multi-ai-agent-systems-with-crewai/) ▶ | João Moura · 2024–2025 (~3 h) | intro | Design role-playing multi-agent crews with explicit goals, guardrails, delegation, memory, and tool assignments for automated research and business workflows. | Agent frameworks & SDKs · Multi-agent systems | The task decomposition, role design, and delegation patterns. |
| ★ 🆕 [DeepLearning.AI × Databricks · DSPy: Build and Optimize Agentic Apps](https://www.deeplearning.ai/short-courses/dspy-build-and-optimize-agentic-apps/) ▶ | Omar Khattab & Chen Qian · 2025 (~2 h) | intermediate | Replace brittle hand-tuned prompts with typed DSPy signatures, modules, MLflow tracing, and automated prompt/program optimizers (MIPROv2 / GEPA). | Prompt engineering · Error analysis & LLM judges | The automated prompt compilation & MLflow evaluation loop. |
| 🆕 [DeepLearning.AI × LiveKit · Building AI Voice Agents for Production](https://www.deeplearning.ai/short-courses/building-ai-voice-agents-for-production/) ▶ | Russ d'Sa & LiveKit Team · 2025 (~2 h) | intermediate | Build low-latency WebRTC voice agents with VAD, turn detection, barge-in handling, STT→LLM→TTS pipelines, and real latency measurement. | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | The VAD, turn-taking, and end-to-end latency profiling labs. |
| 🆕 [DeepLearning.AI × E2B · Building Coding Agents with Tool Execution](https://www.deeplearning.ai/short-courses/building-coding-agents-with-tool-execution/) ▶ | E2B Engineering · 2025–2026 (~2 h) | intermediate | Build autonomous coding agents that write, run, inspect, and debug real code inside isolated cloud microVM sandboxes with safe filesystem and package execution. | AI-native dev stacks & Code Mode · Agent sandboxes, code execution & permissions · Coding-agent harnesses | The microVM sandbox lifecycle and iterative code-error recovery loop. |
| 🆕 [DeepLearning.AI × AGI Inc · Building AI Browser Agents](https://www.deeplearning.ai/short-courses/building-ai-browser-agents/) ▶ | Div Garg & AGI Inc · 2025 (~2 h) | intermediate | Build multimodal web-browsing agents that combine screenshots and DOM/accessibility trees to navigate live websites, fill forms, and verify multi-step actions. | GUI & OS computer-use agents · Browser & web-automation agents | Grounding vision + DOM state for reliable browser actions. |
| 🆕 [DeepLearning.AI × Anthropic · Building toward Computer Use with Anthropic](https://www.deeplearning.ai/short-courses/building-toward-computer-use-with-anthropic/) ▶ | Colt McAnlis (Anthropic) · 2024–2025 (~2 h) | intermediate | Understand how multimodal Claude sees desktop screens, issues mouse/keyboard actions, executes bash commands, and handles prompt-injection safety in GUI loops. | GUI & OS computer-use agents · Prompt injection & agent security | The computer-use action loop and safety boundary lessons. |
| ★ 🆕 [DeepLearning.AI × JetBrains · Spec-Driven Development with Coding Agents](https://www.deeplearning.ai/short-courses/spec-driven-development-with-coding-agents/) ▶ | JetBrains Engineering · 2026 (~2 h) | intro | Move past fragile vibe coding by writing crisp behavioral specifications, non-goals, and verifiable acceptance tests that keep coding agents aligned across large repos. | Context engineering · Spec-driven dev & agent skills · Coding-agent harnesses | The spec-to-plan-to-verification workflow. |
| 🆕 [DeepLearning.AI × Replit · Vibe Coding 101 with Replit](https://www.deeplearning.ai/short-courses/vibe-coding-101-with-replit/) ▶ | Michele Catasta & Matt Palmer · 2025 (~2 h) | intro | Go from natural-language product idea to deployed full-stack web app with an integrated AI coding agent — focusing on iterative scoping, debugging, and live deployment. | AI-native dev stacks & Code Mode · Prompt-to-app & full-stack vibe builders | Scoping prompts, reading agent diffs, and deploying cleanly. |
| 🆕 [DeepLearning.AI × Guardrails AI · Safe and Reliable AI via Guardrails](https://www.deeplearning.ai/short-courses/safe-and-reliable-ai-via-guardrails/) ▶ | Shreya Rajpal · 2025 (~2 h) | intermediate | Add deterministic and model-based input/output guardrails for PII redaction, hallucination checks, schema enforcement, and jailbreak protection in production. | Guardrails & safety training · Privacy, PII, confidential AI & unlearning | Composing fast deterministic validators with classifier guards. |
| [DeepLearning.AI × LlamaIndex · Building Agentic RAG with LlamaIndex](https://www.deeplearning.ai/short-courses/building-agentic-rag-with-llamaindex/) ▶ | Jerry Liu · 2024–2025 (~1.5 h) | intermediate | Upgrade static RAG pipelines into multi-document router and reasoning agents that dynamically pick tools, decompose queries, and synthesize across complex corpora. | RAG pipelines · Query understanding & agentic RAG | Router query engines and multi-document agentic retrieval. |
| 🆕 [DeepLearning.AI × Oracle · Agent Memory: Building Memory-Aware Agents](https://www.deeplearning.ai/short-courses/agent-memory-building-memory-aware-agents/) ▶ | Oracle & DeepLearning.AI · 2025–2026 (~2 h) | intermediate | Architect short-term working memory, persistent vector/graph long-term memory, and memory consolidation pipelines so agents retain knowledge across sessions. | Ingestion, chunking & vector databases · Agent memory | Designing memory schemas and consolidation triggers. |
| ★ 🆕 [DeepLearning.AI × LangChain · Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/courses/loop-engineering-with-langchain-deep-agents) ▶ | LangChain Engineering · 2026 (~2 h) | intermediate | Engineer long-running autonomous agent loops with explicit goals, external verification checkers, cross-beat memory, budget ceilings, and clean stop conditions. | Loop engineering · Workflow patterns, durable execution & human-in-the-loop | Building verifiable stop conditions and cross-beat state. |
| 🆕 [DeepLearning.AI × UW & NexusFlow · Post-training of LLMs](https://www.deeplearning.ai/short-courses/post-training-of-llms/) ▶ | Banghua Zhu (UW / NexusFlow) · 2025 (~2 h) | intermediate | Concise technical walkthrough of SFT, Direct Preference Optimization (DPO), and online RL post-training with hands-on Hugging Face TRL notebooks. | Instruction tuning (SFT) · Preference alignment: RLHF, DPO · RL with verifiable rewards & reasoning | The SFT → DPO → online RL comparison notebooks. |
| [DeepLearning.AI × Meta · Introducing Multimodal Llama 3.2](https://www.deeplearning.ai/short-courses/introducing-multimodal-llama-3-2/) ▶ | Amit Sangani (Meta) · 2024–2025 (~1.5 h) | intro | Build vision-language apps with open-weight multimodal models covering OCR, visual document QA, chart reasoning, tool calling, and lightweight on-device variants. | Local & on-device LLM apps · Vision-language apps: images, documents, video & screens | Visual document QA and edge-model trade-offs. |

### Hugging Face Learn

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [Hugging Face Learn · The LLM Course (Transformers, Fine-Tuning & Alignment)](https://huggingface.co/learn/llm-course/) ▶ | Hugging Face · Updated 2025–2026 (free + cert) | intro | Hugging Face's flagship open course covering Transformers internals, tokenizers, Datasets, fine-tuning, PEFT/LoRA, DPO/GRPO alignment, and open-model evaluation. | Pretrain-then-finetune: BERT, GPT, T5 · Tokenization · Instruction tuning (SFT) | Chapters 2–3 (internals & fine-tuning) and the Post-Training chapters. |
| ★ 🆕 [Hugging Face Learn · AI Agents Course (smolagents, LangGraph, LlamaIndex & GAIA)](https://huggingface.co/learn/agents-course/) ▶ | Hugging Face · 2025–2026 (free + cert) | intermediate | Free, open-source hands-on course from agent fundamentals (Thought–Action–Observation, chat templates) through smolagents, LangGraph, LlamaIndex, and a graded GAIA benchmark final project. | Query understanding & agentic RAG · Tool use & the agent loop · Agent frameworks & SDKs · Agent evaluation & reliability | Unit 1 (fundamentals), Unit 2 (frameworks) and the Unit 4 GAIA project. |
| ★ 🆕 [Hugging Face × Anthropic · Model Context Protocol (MCP) Course](https://huggingface.co/learn/mcp-course/) ▶ | Hugging Face & Anthropic · 2025–2026 (free + cert) | intermediate | Official open course co-created with Anthropic teaching MCP architecture, building Python/TypeScript MCP servers and clients, Gradio MCP tools, and Tiny Agents. | Structured output & function calling · Protocols & skills: MCP, A2A | Units 1–3 for MCP architecture and end-to-end server/client builds. |
| ★ 🆕 [Hugging Face Learn · A Smol Course (Practical Post-Training & Alignment)](https://huggingface.co/learn/smol-course/) | Hugging Face (Ben Burtenshaw et al.) · 2025–2026 (free) | intermediate | Focused, notebook-driven course on post-training small open models: SFT, DPO, ORPO, GRPO, synthetic data generation, VLM fine-tuning, and evaluation on consumer GPUs. | Pretraining & synthetic data · Instruction tuning (SFT) · Preference alignment: RLHF, DPO · Parameter-efficient fine-tuning | Chapters 1–4 (SFT, preference alignment, synthetic data, evaluation). |
| ★ [Hugging Face Learn · Deep Reinforcement Learning Course](https://huggingface.co/learn/deep-rl-course/) ▶ | Thomas Simonini (Hugging Face) · Free + cert (8 units) | intro | Hands-on open course taking you from Q-Learning and DQN to Policy Gradients, Advantage Actor-Critic (A2C), PPO, and Multi-Agent RL with live Hub leaderboards. | Reinforcement learning fundamentals · Deep RL: DQN, PPO, actor-critic & AlphaZero | Units 1–4 (Q-learning, DQN, Policy Gradients) and Unit 8 (PPO). |
| [Hugging Face Learn · Diffusion Models Course](https://huggingface.co/learn/diffusion-course/) ▶ | Jonathan Whitaker & Hugging Face · Free (4 units) | intermediate | Interactive open course teaching diffusion noise schedules, UNets, classifier-free guidance, fine-tuning Stable Diffusion / DreamBooth, and custom diffusers pipelines. | Deep generative models: VAE, GAN, flows & diffusion · Image & video generation in products | Units 1–3 for building a diffusion model from scratch and fine-tuning. |
| [Hugging Face Learn · Audio Course (Transformers for Speech, ASR & TTS)](https://huggingface.co/learn/audio-course/) | Hugging Face Audio Team · Free + cert (7 units) | intro | Complete open course on audio signal basics, Whisper speech recognition fine-tuning, audio classification, text-to-speech, and building a cascaded speech-to-speech assistant. | Real-time voice agents · Speech-to-text (ASR) · Text-to-speech & voice design | Units 1, 5 (Whisper ASR fine-tuning), and 6–7 (TTS & voice assistant). |
| [Hugging Face Learn · Community Computer Vision Course](https://huggingface.co/learn/computer-vision-course/) | Hugging Face Community · Free (10 units) | intermediate | Open hands-on computer vision curriculum spanning CNNs, Vision Transformers (ViT), object detection, segmentation, multimodal vision-language models, and 3D vision. | Computer vision & 3D: ViT, detection, SAM & 3DGS · Vision-language & omni models | The ViT, object detection, and multimodal VLM units. |
| 🆕 [Hugging Face Learn · Robotics Course (LeRobot & Embodied AI)](https://huggingface.co/learn/robotics-course/) ▶ | Hugging Face LeRobot Team · 2025–2026 (free) | intermediate | Transition from classical robotics to learning-based policies using LeRobot: teleoperation datasets, ACT, Diffusion Policy, and Vision-Language-Action (VLA) models. | Embodied robotics & spatial/XR assistants · World models & embodied agents (VLA) | The imitation learning, Diffusion Policy, and VLA units. |

### Kaggle Learn & Google Intensives

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [Google × Kaggle · 5-Day AI Agents Intensive Course](https://www.kaggle.com/learn-guide/5-day-agents) ▶ | Google & Kaggle ML Engineers · 2025–2026 (free) | intermediate | Five-day intensive with whitepapers, codelabs and livestreams from Google engineers covering agent architectures, MCP/tools, context & memory, agent evaluation, and production A2A deployment. | Tool use & the agent loop · Agent memory · Protocols & skills: MCP, A2A · Agent evaluation & reliability | All 5 whitepapers and companion Kaggle notebooks. |
| ★ 🆕 [Google × Kaggle · 5-Day Gen AI Intensive Course](https://www.kaggle.com/learn-guide/5-day-genai) ▶ | Google & Kaggle ML Engineers · 2025 (free) | intro | Five-day foundation track with Google whitepapers and notebooks: Prompt Engineering, Embeddings & Vector Stores, Generative Agents, Domain-Specific LLMs, and MLOps for GenAI. | Prompt engineering · Ingestion, chunking & vector databases · Observability & tracing | Day 1 (prompting), Day 2 (embeddings/RAG), and Day 5 (GenAI MLOps). |
| 🆕 [Kaggle Learn · AI Agents: Vibe Coding Guide](https://www.kaggle.com/learn) | Kaggle Team · 2025–2026 (free) | intro | Self-paced practical Kaggle guide walking through agent-assisted prototyping, iterative prompt-to-code workflows, and testing generated software safely. | AI-native dev stacks & Code Mode · Prompt-to-app & full-stack vibe builders | Use as a quick hands-on intro before Spec-Driven Development. |
| ★ [Kaggle Learn · Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning) | Dan Becker (Kaggle) · Free (~3 h, interactive) | intro | The fastest zero-friction interactive ML micro-course: build decision trees and Random Forests in scikit-learn with instant browser-graded exercises. | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | Complete all 7 interactive notebooks in one afternoon. |
| ★ [Kaggle Learn · Intermediate Machine Learning (XGBoost & Pipelines)](https://www.kaggle.com/learn/intermediate-machine-learning) | Alexis Cook (Kaggle) · Free (~4 h, interactive) | intro | Practical tabular ML craft: missing values, categorical encoding, scikit-learn pipelines, cross-validation, XGBoost gradient boosting, and catching target leakage. | Model selection, calibration & evaluation · Trees, ensembles & tabular ML | The Pipelines, XGBoost, and Data Leakage lessons. |
| [Kaggle Learn · Feature Engineering](https://www.kaggle.com/learn/feature-engineering) | Ryan Holbrook (Kaggle) · Free (~5 h, interactive) | intermediate | Mutual information, interaction features, clustering with k-means, PCA, and out-of-fold target encoding — the craft that wins tabular ML. | Feature engineering, data & explainability · Dimensionality reduction & manifold learning | Mutual information, PCA, and target encoding exercises. |
| [Kaggle Learn · Machine Learning Explainability (SHAP & Permutation)](https://www.kaggle.com/learn/machine-learning-explainability) | Dan Becker (Kaggle) · Free (~4 h, interactive) | intermediate | Inspect black-box models directly with permutation importance, partial dependence plots, and individual + global SHAP value attributions. | Feature engineering, data & explainability | Permutation importance and SHAP notebooks. |
| [Kaggle Learn · Intro to Deep Learning](https://www.kaggle.com/learn/intro-to-deep-learning) | Ryan Holbrook (Kaggle) · Free (~4 h, interactive) | intro | Fast interactive deep-learning foundations: dense layers, ReLU, SGD/Adam, learning curves, dropout, and batch normalization in Keras. | Optimisation & training stability · Core architectures: MLP, CNN, RNN, residual | Stochastic gradient descent, overfitting curves, and dropout/batchnorm. |
| [Kaggle Learn · Computer Vision (CNNs)](https://www.kaggle.com/learn/computer-vision) | Ryan Holbrook (Kaggle) · Free (~4 h, interactive) | intro | Interactive notebooks building visual intuition for convolution kernels, ReLU, max pooling, transfer learning, and data augmentation. | Computer vision & 3D: ViT, detection, SAM & 3DGS | The convolution/pooling visualization and transfer-learning notebooks. |
| [Kaggle Learn · Time Series Forecasting](https://www.kaggle.com/learn/time-series) | Ryan Holbrook (Kaggle) · Free (~5 h, interactive) | intermediate | Trend, seasonality, lag features, hybrid linear + tree forecasting, and multi-step forecasting strategies on real Kaggle competition datasets. | Time series, state spaces & forecasting | Lag features and hybrid trend + XGBoost forecasting. |
| [Kaggle Learn · Intro to Game AI and Reinforcement Learning](https://www.kaggle.com/learn/intro-to-game-ai-and-reinforcement-learning) | Alexis Cook (Kaggle) · Free (~4 h, interactive) | intro | Build ConnectX game-playing agents progressing from heuristics and minimax search to deep reinforcement learning. | Reinforcement learning fundamentals | Minimax search and the deep RL agent notebook. |

### Famous YouTube Courses

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ [YouTube · Andrej Karpathy · Neural Networks: Zero to Hero (Full Lecture Course)](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ) ▶ | Andrej Karpathy · 10 lectures (~20 h, free) | intermediate | The single most celebrated AI coding course on YouTube: build micrograd (autograd), makemore (MLP/WaveNet/BatchNorm), a GPT Transformer from scratch, a BPE tokenizer, and reproduce GPT-2 (124M). | Backprop & autograd · Optimisation & training stability · The Transformer · Tokenization · A pretraining run, end to end | Watch & code micrograd, Let's Build GPT, BPE Tokenizer, and Let's Reproduce GPT-2. |
| ★ 🆕 [YouTube · Andrej Karpathy · Deep Dive into LLMs like ChatGPT & How I Use LLMs](https://www.youtube.com/watch?v=7xTGNNLPyMI) ▶ | Andrej Karpathy · 2025 (~5.5 h total, free) | intro | Code-free, crystal-clear visual course walking through the entire modern LLM lifecycle: web pretraining, tokenization, SFT, hallucinations, RLHF, RLVR/DeepSeek-R1 reasoning, and practical LLM workflows. | Pretraining & synthetic data · Instruction tuning (SFT) · RL with verifiable rewards & reasoning · Prompt engineering | Watch the 3.5-hour Deep Dive in full — the highest-signal mental model of modern LLMs. |
| ★ [YouTube · 3Blue1Brown · Deep Learning, Transformers & Essence of Linear Algebra](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) ▶ | Grant Sanderson · Free animated series | intro | World-class geometric animations making matrices, eigenvectors, gradient descent, backpropagation, attention Q/K/V projections, and MLP factual storage visually unforgettable. | Linear algebra, calculus & optimization · Backprop & autograd · The Transformer | Watch Essence of Linear Algebra Ch. 1–10 and the Deep Learning / Transformers chapters. |
| ★ [YouTube · StatQuest · Machine Learning, Statistics & Neural Networks](https://www.youtube.com/@statquest) ▶ | Josh Starmer · Free full playlists | intro | Step-by-step visual lectures demystifying statistics, linear/logistic regression, ROC/AUC, decision trees, Random Forests, XGBoost, SVMs, PCA, and Transformers with zero hand-waving. | Probability, information & loss · Trees, ensembles & tabular ML · Dimensionality reduction & manifold learning | Use the XGBoost, Statistics Fundamentals, and Transformer playlists whenever a concept feels fuzzy. |
| ★ [YouTube · Umar Jamil · Coding Transformers, LLaMA, LoRA, Diffusion & VLMs from Scratch](https://www.youtube.com/@umarjamilai) ▶ | Umar Jamil · Free long-form tutorials | intermediate | Deep 2-to-6-hour YouTube tutorials that first derive every paper equation on a whiteboard, then code the full model cleanly from an empty file in PyTorch (Transformer, LLaMA 2, PaliGemma VLM, LoRA, Stable Diffusion, DeepSeek/RLHF). | Deep generative models: VAE, GAN, flows & diffusion · The Transformer · Modern block: RMSNorm, SwiGLU, GQA, MLA · Parameter-efficient fine-tuning · Vision-language & omni models | Pick the exact architecture you want to internalize (LLaMA, PaliGemma VLM, or Stable Diffusion). |
| ★ 🆕 [YouTube · GPU MODE · CUDA, Triton & High-Performance GPU Kernel Lectures](https://www.youtube.com/@GPUMODE) ▶ | Mark Saroufim, Jeremy Howard & Guest Kernel Engineers · 60+ free lectures (2024–2026) | advanced | The premier open YouTube lecture series on GPU systems engineering: CUDA memory coalescing, Triton kernels, FlashAttention, torch.compile, FP8 quantization, and Blackwell optimization by engineers from PyTorch, NVIDIA, and frontier labs. | GPU performance & the roofline · Kernels & FlashAttention · Quantization | Lectures 1–4 (profiling & CUDA basics), Triton lectures, and FlashAttention deep dives. |
| 🆕 [YouTube · Welch Labs · Visual Deep Learning, Double Descent, Scaling & SAEs](https://www.youtube.com/@WelchLabsVideo) ▶ | Stephen Welch · Free cinematic essays | intro | Extraordinarily clear animated visual documentaries dissecting AlexNet, double descent, scaling laws, sparse autoencoders, and mechanistic interpretability. | Statistical learning theory & double descent · Scaling laws & compute budgets · Mechanistic interpretability | Watch the Double Descent, Grokking, and Mechanistic Interpretability episodes. |
| [YouTube · Sebastian Raschka · Build an LLM from Scratch & STAT 453 Deep Learning](https://www.youtube.com/@SebastianRaschka) ▶ | Sebastian Raschka · Full free university & book lectures | intermediate | Full UW–Madison STAT 453 Deep Learning lecture course plus walkthrough videos for Build a Large Language Model (From Scratch) and modern open-weight LLM architectures. | Core architectures: MLP, CNN, RNN, residual · Modern block: RMSNorm, SwiGLU, GQA, MLA | STAT 453 for structured DL foundations; LLM-from-scratch walkthroughs for GPT & Qwen/DeepSeek architecture diffs. |
| [YouTube · freeCodeCamp × Daniel Bourke · PyTorch for Deep Learning & Machine Learning (25-Hour Full Course)](https://www.youtube.com/watch?v=V_xro1bcAuA) ▶ | Daniel Bourke · 25 h single-video free course | intro | The most popular free PyTorch course on YouTube: 25+ hours of code-first workflows covering tensors, workflows, classification, CNNs, custom datasets, transfer learning, and paper replication. | Backprop & autograd · Computer vision & 3D: ViT, detection, SAM & 3DGS | Modules 0–3 for PyTorch workflow fluency. |
| [YouTube · Aladdin Persson · PyTorch Tutorials & Paper Implementations from Scratch](https://www.youtube.com/@AladdinPersson) ▶ | Aladdin Persson · Free full playlists | intermediate | Concise, no-fluff PyTorch implementations of ResNet, U-Net, YOLOv3, GANs, WGAN, Pix2Pix, Transformers, and ViT — ideal for turning paper diagrams into clean code. | Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Pick any architecture playlist to practice reading papers into PyTorch. |
| [YouTube · Yannic Kilcher · Frontier AI Paper Explained Archive](https://www.youtube.com/@YannicKilcher) ▶ | Yannic Kilcher · 200+ free paper deep dives | advanced | Critical, equation-level paper walkthroughs covering nearly every landmark paper on this Atlas — Transformers, GPT-3, ViT, CLIP, Chinchilla, FlashAttention, Mamba, and frontier reasoning releases. | The Transformer · Scaling laws & compute budgets | Search his archive whenever you want an animated researcher arguing through a hard paper. |
| [YouTube · Aleksa Gordić · The AI Epiphany (Transformers, GNNs, Diffusion & Systems)](https://www.youtube.com/@TheAIEpiphany) ▶ | Aleksa Gordić · Free deep-dive playlists | intermediate | Former DeepMind engineer walking through Graph Neural Networks (GAT/GCN), Transformers, AlphaFold 2, DeepSeek architectures, and systems engineering with clean code repos. | Graph neural networks & geometric deep learning · Modern block: RMSNorm, SwiGLU, GQA, MLA | The GNN/GAT and Transformer code-walkthrough playlists. |

### Lab Academies

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [Anthropic Academy · Claude Developer, Claude Code, Subagents & MCP Courses](https://anthropic.skilljar.com/) ▶ | Anthropic · 2025–2026 (20+ free courses) | intro | Anthropic's official free developer academy with certificates: Building with the Claude API, Claude Code in Action, Introduction to Subagents, Agent Skills, and MCP (intro & advanced). | Prompt engineering · Harness engineering · Spec-driven dev & agent skills · Protocols & skills: MCP, A2A · Coding-agent harnesses | Building with the Claude API, Claude Code in Action, and MCP. |
| 🆕 [OpenAI Academy · Build with AI, Codex & Agentic Workflows](https://academy.openai.com/) ▶ | OpenAI · 2025–2026 (free pathways) | intro | OpenAI's official free learning hub with self-paced pathways and developer tracks covering the Responses API, Codex engineering workflows, reasoning models, and agent reliability. | Harness engineering · Structured output & function calling · Coding-agent harnesses · Enterprise search, copilots & knowledge workspaces | The Build with AI developer pathway for Codex and API agents. |
| [NVIDIA DLI · Deep Learning Institute (CUDA, TensorRT-LLM & Accelerated AI)](https://www.nvidia.com/en-us/training/self-paced-courses/) ▶ | NVIDIA · Self-paced catalog | intermediate | Hands-on cloud-GPU lab courses directly from NVIDIA on CUDA C++/Python, multi-GPU distributed training, TensorRT-LLM serving optimization, and agentic NIM microservices. | GPU performance & the roofline · Kernels & FlashAttention · Serving: batching, paging, prefix caching | Fundamentals of Accelerated Computing with CUDA and LLM inference optimization labs. |

### Cohorts & Independent

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [Maven Cohort · AI Evals For Engineers & PMs](https://maven.com/parlance-labs/evals) ▶ | Hamel Husain & Shreya Shankar · 2025–2026 live cohort | intermediate | The industry-standard practitioner cohort on AI evaluation: axial coding of real error traces, code assertions, calibrated LLM-as-a-judge pipelines, RAG/agent evals, and CI feedback loops. | Evaluating RAG · Data flywheels, HITL & continuous improvement · Error analysis & LLM judges · Agent evaluation & reliability | Even if you only study the syllabus + open FAQ, adopt the error-analysis loop first. |
| ★ 🆕 [Maven Cohort · Systematically Improving RAG Applications](https://maven.com/applied-llms/rag-playbook) ▶ | Jason Liu · 2025–2026 live cohort | intermediate | Applied engineering cohort focused on moving RAG from fragile demo to measurable product: synthetic evaluation datasets, fine-tuned embeddings, query routing, multimodal parsing, and user feedback flywheels. | RAG pipelines · Query understanding & agentic RAG · Evaluating RAG · Document AI & multimodal RAG | The synthetic-eval, query-routing and feedback-loop modules. |
| ★ 🆕 [AI Hero · AI Engineering with TypeScript, Agent Skills & Eval Loops](https://www.aihero.dev/) ▶ | Matt Pocock · 2025–2026 (free tutorials + cohort) | intermediate | Matt Pocock's practical TypeScript AI engineering platform teaching Vercel AI SDK, Evalite evals, structured outputs, agent loops, and his open-source Claude Code Skills workflow (mattpocock/skills). | Spec-driven dev & agent skills · AI-native dev stacks & Code Mode · Structured output & function calling | Work through the free AI Hero guides alongside mattpocock/skills on a real repository. |
| ★ [fast.ai · Practical Deep Learning for Coders (Parts 1 & 2)](https://course.fast.ai/) ▶ | Jeremy Howard · Free online (2 parts) | intro | The celebrated top-down deep-learning course: build working models in lesson 1, then in Part 2 re-implement PyTorch internals, backprop, and Stable Diffusion from scratch. | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual · Deep generative models: VAE, GAN, flows & diffusion | Part 1 lessons 1–4 for fast practical intuition; Part 2 for diffusion from scratch. |
| [Full Stack Deep Learning · LLM Bootcamp](https://fullstackdeeplearning.com/llm-bootcamp/) ▶ | Josh Tobin, Pieter Abbeel & Sergey Karayev · Free online recordings | intermediate | Production-focused engineering bootcamp covering prompt engineering, LLMOps, UX for AI products, augmented language models, and launching reliable LLM software. | Prompt engineering · AI product & UX: streaming, generative UI, trust · Observability & tracing | The LLMOps, UX and production-architecture lectures. |

### Udemy (Top Practical Courses)

| Course | Taught by · term | Level | What it teaches | Covers | Where to stop |
| --- | --- | --- | --- | --- | --- |
| ★ 🆕 [Udemy · AI Engineer Core Track: LLM Engineering, RAG, QLoRA, Agents](https://www.udemy.com/course/llm-engineering-master-ai-and-large-language-models/) ▶ | Ed Donner · 2025–2026 (8-week project track) | intermediate | Project-driven Udemy bestseller: build and deploy 8 real LLM apps across 20+ frontier and open models covering RAG, QLoRA fine-tuning, Ollama, Gradio, and multi-agent workflows. Public code repo at github.com/ed-donner/llm_engineering. | Parameter-efficient fine-tuning · Structured output & function calling · RAG pipelines · Tool use & the agent loop | Build weeks 5–8 (RAG, QLoRA fine-tuning, and multi-agent system). |
| 🆕 [Udemy · AI Engineer Agentic Track: Complete Agent & MCP Course](https://www.udemy.com/course/the-complete-agentic-ai-engineering-course/) ▶ | Ed Donner · 2025–2026 (6-week project track) | intermediate | Hands-on 6-week agent engineering track covering agent design patterns, OpenAI Agents SDK, LangGraph, CrewAI, AutoGen, and Model Context Protocol (MCP) servers. Companion repo at github.com/ed-donner/agents. | Tool use & the agent loop · Agent frameworks & SDKs · Protocols & skills: MCP, A2A · Multi-agent systems | The MCP and LangGraph/SDK comparison projects. |
| [Udemy · LangChain & LangGraph — Develop LLM Powered Applications](https://www.udemy.com/course/langchain/) ▶ | Eden Marco · Updated 2025–2026 | intermediate | Widely taken practical Udemy course focused on Python LLM application engineering with LangChain, LangGraph stateful graphs, Agentic RAG, MCP, and LangSmith tracing. | Graph engineering · Query understanding & agentic RAG · Agent frameworks & SDKs | The LangGraph stateful-agent and Agentic RAG sections. |
| [Udemy · Zero To Mastery · PyTorch for Deep Learning Bootcamp](https://www.udemy.com/course/pytorch-for-deep-learning/) ▶ | Daniel Bourke · 25+ h hands-on bootcamp | intro | Code-first PyTorch bootcamp from tensors and training loops to CNNs, transfer learning, Vision Transformers (ViT) from scratch, and model deployment. | Backprop & autograd · Core architectures: MLP, CNN, RNN, residual | The custom training loop and ViT-from-scratch modules. |

## The library: books, playbooks, guides & tutorials

135 books, living playbooks, guides, repo tutorials and paper walkthroughs on 14 shelves; 82 are free online, legally, at the link (marked **free**). ★ = start here · 🆕 = published or newly revised in 2025–26.

**If you read six:** The maths: [Mathematics for Machine Learning](https://mml-book.github.io/) → Learning from data: [An Introduction to Statistical Learning](https://www.statlearning.com/) → Deep learning: [Understanding Deep Learning](https://udlbook.github.io/udlbook/) → Build the model: [Build a Large Language Model (From Scratch)](https://github.com/rasbt/LLMs-from-scratch) → Build with the model: [AI Engineering: Building Applications with Foundation Models](https://github.com/chiphuyen/aie-book) → Build agents: [AI Agents in Depth](https://github.com/bojieli/ai-agent-book).

**If you build six from scratch:** Tensors & shapes: [Tensor Puzzles: 21 PyTorch Broadcasting Exercises](https://github.com/srush/Tensor-Puzzles) → Modern LLM blocks: [llama3-from-scratch: Matrix-by-Matrix Walkthrough](https://github.com/naklecha/llama3-from-scratch) → GPU kernels: [Triton Puzzles: Interactive GPU Kernel Exercises](https://github.com/gpu-mode/Triton-Puzzles) → Training speedrun: [modded-nanogpt: GPT-2 Training Speedrun](https://github.com/KellerJordan/modded-nanogpt) → RLVR reasoning: [GRPO-Zero: DeepSeek-R1 RLVR from Scratch](https://github.com/policy-gradient/GRPO-Zero) → Serving engine: [nano-vllm: Lightweight vLLM from Scratch](https://github.com/GeeeekExplorer/nano-vllm).

### Philosophy of the Field & Reading Lenses (Intuition · Rigor · Applications)

*Start with why machines learn, then climb the seven layers of AI engineering through three complementary lenses: Intuition, Rigor, and Applications.*

> Mastery comes from seeing every layer three ways: why it feels true (Intuition), why it holds up under proof (Rigor), and how it runs in code (Applications).

| Stage | Driving question | Intuition | Rigor | Applications |
| --- | --- | --- | --- | --- |
| 1. **Philosophy & Science of the Field** *(Start Here)* | What does it mean for a machine to learn, reason, and align with human intent — and where are the limits? | [Why Machines Learn](https://anilananthaswamy.com/why-machines-learn) · [Mitchell · AI Guide](https://melaniemitchell.me/aibook/) · [The Alignment Problem](https://brianchristian.org/the-alignment-problem/) · [AI Snake Oil](https://press.princeton.edu/books/hardcover/9780691249131/ai-snake-oil) · [Pearl · The Book of Why](https://bayes.cs.ucla.edu/WHY/) · [Russell · Human Compatible](https://people.eecs.berkeley.edu/~russell/hc.html) | [Hendrycks · AI Safety](https://www.aisafetybook.com/) · [AI Safety Atlas](https://ai-safety-atlas.com/) · [Patterns, Predictions, and Actions](https://mlstory.org/) | [Molnar · Interpretable ML](https://christophm.github.io/interpretable-ml-book/) · [ARENA 3.0 (Tutorials)](https://www.arena.education/) |
| 2. **Mathematical Foundations** *(The Math View)* | How do linear spaces, probability distributions, information, and gradients turn data into learnable functions? | [Strang · Linear Algebra](https://math.mit.edu/~gs/linearalgebra/ila6/indexila6.html) · [Blitzstein · Probability](https://probabilitybook.net) | [Maths for ML](https://mml-book.github.io/) · [Linear Algebra Done Right](https://linear.axler.net/) · [MacKay · ITILA](http://www.inference.org.uk/mackay/itila/) · [Boyd · Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) | [Alice in a Differentiable Wonderland](https://www.sscardapane.it/alice-book/) · [Tensor Puzzles (Repo)](https://github.com/srush/Tensor-Puzzles) |
| 3. **Classical ML & Reinforcement Learning** *(Learning & Agency)* | How do algorithms generalize from finite samples — and how do agents learn to act from sparse rewards? | [ISLR / ISLP](https://www.statlearning.com/) · [100-Page ML Book](https://themlbook.com/) · [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html) · [Russell & Norvig · AIMA](https://aima.cs.berkeley.edu/) | [Elements of Statistical Learning](https://hastie.su.domains/ElemStatLearn/) · [Bishop · PRML](https://www.microsoft.com/en-us/research/publication/pattern-recognition-machine-learning/) · [Murphy · PML 1](https://probml.github.io/pml-book/book1.html) · [Murphy · PML 2](https://probml.github.io/pml-book/book2.html) · [Understanding ML](https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/) · [Zhao · Math of RL](https://github.com/MathFoundationRL/Book-Mathematical-Foundation-of-Reinforcement-Learning) · [Murphy · RL Overview](https://arxiv.org/abs/2412.05265) | [Géron · Hands-On ML](https://github.com/ageron/handson-mlp) · [Raschka · ML with PyTorch](https://github.com/rasbt/machine-learning-book) · [LeRobot (Repo)](https://github.com/huggingface/lerobot) |
| 4. **Deep Learning & Generative Models** *(Representations)* | How do stacked differentiable layers learn features from raw data — and sample new worlds from noise? | [Nielsen · NN & DL](http://neuralnetworksanddeeplearning.com/) · [Little Book of DL](https://fleuret.org/public/lbdl.pdf) · [Understanding DL](https://udlbook.github.io/udlbook/) · [Foster · Generative DL](https://github.com/davidADSP/Generative_Deep_Learning_2nd_Edition) | [Goodfellow · Deep Learning](https://www.deeplearningbook.org/) · [Bishop & Bishop](https://www.bishopbook.com/) · [Principles of DL Theory](https://arxiv.org/abs/2106.10165) · [Principles of Diffusion Models](https://the-principles-of-diffusion-models.github.io/) · [Flow Matching & Diffusion notes](https://arxiv.org/abs/2506.02070) · [Foundations of Computer Vision](https://visionbook.mit.edu/) | [fastai book](https://github.com/fastai/fastbook) · [Chollet · DL with Python](https://deeplearningwithpython.io/) · [Dive into DL 2e](https://d2l.ai/) · [labml Annotated Papers](https://nn.labml.ai/) · [The Annotated Diffusion](https://huggingface.co/blog/annotated-diffusion) · [Hands-On Generative AI](https://github.com/genaibook/genaibook) · [HF Diffusion Class (Tutorial)](https://github.com/huggingface/diffusion-models-class) |
| 5. **Language Models, LLMs & Reasoning** *(Language & Scale)* | How does next-token prediction scale into general instruction-following and verifiable multi-step reasoning? | [Super Study Guide](https://superstudy.guide/transformers-large-language-models/) · [100-Page LM Book](https://www.thelmbook.com/) · [Understanding Reasoning LLMs](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms) · [Deep (Learning) Focus](https://cameronrwolfe.substack.com/) | [SLP3](https://web.stanford.edu/~jurafsky/slp3/) · [Foundations of LLMs](https://arxiv.org/abs/2501.09223) · [RLHF book](https://rlhfbook.com) · [Big LLM Arch Comparison](https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison) · [IR book](https://nlp.stanford.edu/IR-book/) | [Hands-On LLMs](https://www.llm-book.com/) · [Raschka · Build an LLM](https://github.com/rasbt/LLMs-from-scratch) · [llama3-from-scratch (Repo)](https://github.com/naklecha/llama3-from-scratch) · [Raschka · Build a Reasoning Model](https://github.com/rasbt/reasoning-from-scratch) · [GRPO-Zero (Repo)](https://github.com/policy-gradient/GRPO-Zero) · [MiniMind (Repo)](https://github.com/jingyaogong/minimind) · [Build a DeepSeek Model](https://www.manning.com/books/build-a-deepseek-model-from-scratch) · [minbpe (Repo)](https://github.com/karpathy/minbpe) |
| 6. **Training & Inference Systems** *(Hardware Physics)* | Where do memory bandwidth, GPU kernels, parallelism, and KV caches determine speed, scale, and unit cost? | [Scaling Book](https://jax-ml.github.io/scaling-book/) · [Modal GPU Glossary (Guide)](https://modal.com/gpu-glossary) · [Inference Engineering](https://www.baseten.co/inference-engineering/) | [PMPP (CUDA textbook)](https://shop.elsevier.com/books/programming-massively-parallel-processors/hwu/978-0-443-43900-1) · [ML Systems (Reddi)](https://mlsysbook.ai) · [Quantization & Fast Inference](https://www.manning.com/books/quantization-and-fast-inference) · [AI Systems Performance Eng.](https://github.com/cfregly/ai-performance-engineering) | [Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) · [Smol Training Playbook](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook) · [Triton Puzzles (Repo)](https://github.com/gpu-mode/Triton-Puzzles) · [llm.c (Repo)](https://github.com/karpathy/llm.c) · [modded-nanogpt (Repo)](https://github.com/KellerJordan/modded-nanogpt) · [nano-vllm (Repo)](https://github.com/GeeeekExplorer/nano-vllm) · [Stanford CS336 Repos](https://github.com/stanford-cs336) |
| 7. **AI Engineering & Agentic Systems** *(Production & Agents)* | How do you engineer prompts, context, harnesses, evals, and tool-using agents into trustworthy production software? | [Huyen · AI Engineering](https://github.com/chiphuyen/aie-book) · [Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) · [Principles of Building AI Agents](https://mastra.ai/book) · [An Illustrated Guide to AI Agents](https://www.oreilly.com/library/view/-/9798341662681) · [Beyond Vibe Coding](https://beyond.addy.ie/) | [Huyen · Designing ML Systems](https://github.com/chiphuyen/dmls-book) · [ML in Production](https://mlip-cmu.github.io/book/) · [Evals for AI Engineers](https://www.oreilly.com/library/view/evals-for-ai/9798341660717/) · [LLM Security Playbook](https://www.oreilly.com/library/view/the-developers-playbook/9781098162191/) · [Context Engineering (García)](https://www.manning.com/books/context-engineering) | [Context Engineering Handbook](https://www.oreilly.com/library/view/the-context-engineering/0642572260705/) · [DSPy Tutorials](https://dspy.ai/tutorials/) · [Build an AI Agent (Scratch)](https://www.manning.com/books/build-an-ai-agent-from-scratch) · [Building AI Agent Platforms](https://buildingaiagentplatforms.com/) · [AI Agents in Depth](https://github.com/bojieli/ai-agent-book) · [LLM Engineer's Handbook](https://github.com/PacktPublishing/LLM-Engineers-Handbook) · [HF Agents Course (Tutorial)](https://huggingface.co/learn/agents-course/unit0/introduction) · [HF MCP Course (Tutorial)](https://huggingface.co/learn/mcp-course/unit0/introduction) · [Build an Advanced RAG App](https://www.manning.com/books/build-an-advanced-rag-application-from-scratch) |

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

### Open courses & repos · Interpretability & safety

Hands-on programmes for looking inside models and making them safe.

| Source | By · when | Covers | Where to stop |
| --- | --- | --- | --- |
| ★ [ARENA · Alignment Research Engineer Accelerator](https://github.com/callummcdougall/ARENA_3.0) | Callum McDougall and the ARENA team · version 3.0, 2024–2026 | Reinforcement learning fundamentals · The Transformer · Mechanistic interpretability · Guardrails & safety training | Chapter 1, sections 1.1 and 1.2. |
| [Neel Nanda · mechanistic interpretability guides](https://www.neelnanda.io/mechanistic-interpretability/getting-started) | Neel Nanda · 2022–2025 | Mechanistic interpretability | The getting-started guide, then the annotated paper list. |
| [BlueDot Impact · AI safety courses](https://bluedot.org/) | BlueDot Impact · 2022–2026 | Mechanistic interpretability · Guardrails & safety training | The technical AI safety syllabus, as a reading list. |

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

