"""v7: Complete LLM/AI Applications landscape (today + future) and whole-field gaps (26 November 2026).

Expands LLM Applications from 9 to 13 cleanly segmented pools organized into 4 visual bands:
  Band 1 · Core application stack       call · rag · agents (+sandboxes) · voice · media (+audiogen, avatars) · product (+recsysllm, flywheels)
  Band 2 · Autonomous agent apps        coding (+appbuilders, devopsagents) · computer (+browseragents, personalagents) · multi (+simulations)
  Band 3 · Enterprise & vertical apps   enterprise (supportagents, workplaceai, bizauto) · vertical (healthai, legalai, eduai, secopsai)
                                        science (datascienceai, bioscienceai, formalai)
  Band 4 · Future & emerging (2027+)    future (roboticsapps, genworlds, agentecon, evolvingapps)

Also closes whole-field gaps outside LLM Applications:
  Cross-cuts · Governance, privacy & compliance (gov): governance, privacy
  Research frontier: continual (Continual learning, test-time training & fast memory)

Every arXiv id and external URL is verified against arXiv / live HTTP.
"""
from lib_guides import G


def topic(**kw):
    kw.setdefault("now", "")
    kw.setdefault("wk", [])
    kw.setdefault("ch", [])
    kw.setdefault("stage", None)
    kw.setdefault("group", None)
    kw.setdefault("more", [])
    kw.setdefault("core", [])
    return kw


TOPICS = []
PAPERS = []   # (key, topic, "core"|"more", title, authors, year, month, arXiv id or URL, why)
SHORT = {}
GUIDES = []
ROUTE = {}
NEW_STEPS = []
EDITS = {}

# =============================================================================
# 1. Expanding existing pools: Agents, Media, Product, Coding, Computer, Multi
# =============================================================================
TOPICS += [
    # --- Agents pool (+1) ---
    topic(id="sandboxes", dom="app", group="agents", name="Agent sandboxes, code execution & permissions", tier="working",
          q="How do you let an agent run code, touch files and call APIs without wrecking the host or leaking secrets?",
          know="You can isolate agent execution in microVMs or containers, decide between CodeAct and JSON tool calls, and scope filesystem, network and credential permissions per run.",
          pre=["agents", "inject"], core=["codeact-2024", "appworld-2024"],
          more=["specbox-2026", "tidesand-2026", "camel-2025"],
          now="Code execution became the universal tool: writing Python/bash inside an ephemeral microVM (E2B, Modal, Daytona, gVisor/Firecracker) replaces brittle multi-tool JSON chains, while egress allowlists and secret-injecting proxies stop exfiltration.",
          res=[("sandbox-shelf", "E2B & Modal Sandboxes docs", "MicroVM isolation, snapshots and egress rules"),
               ("security", "Willison · The lethal trifecta", "Why sandbox boundaries matter once untrusted data enters")]),

    # --- Vision, audio & generative media pool (+2) ---
    topic(id="audiogen", dom="app", group="media", name="Music, audio & 3D/spatial generation", tier="deep",
          q="How do products generate music, sound effects and 3D assets you can actually ship in games, CAD or media?",
          know="You can compare audio-token vs flow-matching music/SFX models, explain structured 3D latents to meshes/Gaussian splats, and name the copyright and topology constraints.",
          pre=["genmedia", "genmodels"], core=["musicgen-2023", "trellis-2024"],
          more=["hunyuan3d2-2025"],
          now="Open 3D generators (TRELLIS, Hunyuan3D 2.0) produce textured meshes and Gaussian splats in seconds, while music/SFX models (Suno, Udio, AudioCraft) ship in creator tools under active music-licensing disputes.",
          res=[("audio3d-shelf", "AudioCraft & TRELLIS repos", "Open music/SFX and structured 3D asset generation"),
               ("comfyui", "3D and audio node workflows", "Running local pipelines behind an API")]),
    topic(id="avatars", dom="app", group="media", name="Digital humans, avatars & real-time video", tier="deep",
          q="How do apps drive photorealistic talking avatars, live video dubbing and interactive video characters in real time?",
          know="You can explain audio-driven portrait animation, stitching/retargeting vs diffusion vs Gaussian-splatting avatars, and the consent/watermarking duties.",
          pre=["genmedia", "tts"], core=["liveportrait-2024", "hallo-2024"],
          more=["egstalker-2025"],
          now="Real-time talking avatars combine streaming TTS with motion-field or Gaussian-splatting renderers (HeyGen, LivePortrait, EGSTalker) at sub-second latency; EU AI Act Article 50 mandates deepfake disclosure.",
          res=[("avatar-shelf", "LivePortrait repo", "Fast stitching and retargeting for portrait animation"),
               ("euprov", "EU Code of Practice · deepfake labelling", "Disclosure rules for synthetic video and avatars")]),

    # --- Product, UX & growth pool (+2) ---
    topic(id="recsysllm", dom="app", group="product", name="Search, recommendations & conversational commerce", tier="working",
          q="How do LLMs change discovery — from semantic IDs and generative recommenders to answer engines and shopping agents?",
          know="You can contrast two-tower retrieval + rankers with generative retrieval (semantic IDs) and explain how answer engines and conversational commerce measure conversion and trust.",
          pre=["retrieval", "aiux"], core=["tiger-2023", "onerec-2025"],
          more=["llmrecsurvey-2023", "webshop-2022", "onerecv2-2025"],
          now="Generative recommenders (OneRec, TIGER) are replacing multi-stage retrieve-and-rank stacks at billion-user scale, while answer engines and conversational shopping shift traffic from blue links to synthesized citations.",
          res=[("eugeneyan", "Patterns · search & recsys background", "Production ranking and latency budgets"),
               ("aipsearch", "Personalisation & signals chapters", "How user signals drive relevance")]),
    topic(id="flywheels", dom="app", group="product", name="Data flywheels, HITL & continuous improvement", tier="working",
          q="How do you turn real user edits, rejections and traces into steadily better evals, prompts and tuned models?",
          know="You can instrument implicit feedback (accept, edit, undo, escalate), sample hard failures into golden evals, and close the loop without training on model-collapsed slop.",
          pre=["judge", "obs", "adapt"], core=["validators-2024", "selectiveauto-2026"],
          more=["llmauditor-2024"],
          now="The strongest AI product moat is a clean feedback loop: trace sampling → error taxonomy → regression eval → selective autonomy routing or LoRA refresh, rather than hoarding raw chat logs.",
          res=[("hamel", "Error analysis & eval flywheels", "Turning production traces into living eval sets"),
               ("pair-guidebook", "Feedback + Control chapter", "Designing implicit and explicit user feedback")]),

    # --- Coding agents pool (+2) ---
    topic(id="appbuilders", dom="app", group="coding", name="Prompt-to-app & full-stack vibe builders", tier="working",
          q="How do natural-language app builders generate, preview, debug and deploy whole full-stack applications?",
          know="You can architect the generate → bundle → live-preview → console/DOM error-feedback loop, and diagnose the security, auth and maintainability debt of generated apps.",
          pre=["coding", "aiux"], core=["design2code-2024", "vibecoding-2025"],
          more=["genif-2025"],
          now="Prompt-to-app platforms (Lovable, Bolt, v0, Replit Agent) made prototyping minutes-long for non-engineers; the hard engineering moved to sandboxed live previews, DB/auth templates, diff-based edits and security scanning.",
          res=[("appbuilder-shelf", "bolt.diy open full-stack builder", "Inspect a full WebContainer + LLM preview loop"),
               ("aisdk", "Generative UI & artifact patterns", "Streaming structured UI and code blocks")]),
    topic(id="devopsagents", dom="app", group="coding", name="Code review, testing & SRE/DevOps agents", tier="working",
          q="How do agents review PRs, write tests, triage production incidents and heal cloud infrastructure?",
          know="You can wire an agent to git diffs, CI logs, metrics and traces with read-only triage vs gated remediation, and measure alert noise vs true-positive catch rate.",
          pre=["coding", "obs"], core=["aiopslab-2025", "autocloud-2024"],
          more=["terminalbench-2026"],
          now="AI PR reviewers, automated test/fuzzing agents and on-call SRE triage copilots are standard in engineering orgs; autonomous prod mutations remain human-gated behind rollbacks and SLO checks.",
          res=[("aiops-shelf", "Microsoft AIOpsLab", "Open evaluation environment for autonomous cloud and SRE agents"),
               ("obs", "OTel traces & logs for incident triage", "Structured telemetry an SRE agent can query")]),

    # --- Computer, browser & OS agents pool (+2) ---
    topic(id="browseragents", dom="app", group="computer", name="Browser & web-automation agents", tier="working",
          q="How does an agent navigate real websites reliably — DOM, accessibility tree, pixels, or hybrid?",
          know="You can choose between DOM/accessibility-tree selectors and vision grounding, manage authenticated sessions safely, and defend against indirect prompt injection hidden in web pages.",
          pre=["agents", "inject"], core=["webvoyager-2024", "seeact-2024"],
          more=["workarena-2024", "webarena-2023"],
          now="Hybrid browser harnesses (Stagehand, Browser-Use, Playwright + accessibility snapshots) pair deterministic selectors with LLM fallback, cutting cost and flakiness vs pure pixel loops while web-page prompt injection remains unsolved.",
          res=[("browser-shelf", "Browser-Use & Stagehand repos", "Hybrid DOM + vision web-agent frameworks"),
               ("security", "Prompt injection on untrusted web pages", "Why authenticated browser agents are high risk")]),
    topic(id="personalagents", dom="app", group="computer", name="Personal, OS & ambient background agents", tier="working",
          q="How do always-on assistants act across your inbox, calendar, phone and desktop proactively — without becoming a privacy nightmare?",
          know="You can design event-triggered proactive loops, prospective memory, local-first privacy boundaries and OS action-intent APIs with clear user confirmation policies.",
          pre=["agents", "memory", "privacy"], core=["androidworld-2024", "proactiveagents-2025"],
          more=["oscopilot-2024", "digirl-2024", "prospectivemem-2026"],
          now="Personal agents are shifting from reactive chat to scheduled/event-driven background workers across mobile and desktop (Apple App Intents, AndroidWorld-style device control, local-first personal daemons).",
          res=[("personal-shelf", "AndroidWorld benchmark", "Real OS & multi-app personal task evaluation"),
               ("apple-fm", "Apple on-device Foundation Models", "Local-first OS integration and privacy")]),

    # --- Multi-agent & research pool (+1) ---
    topic(id="simulations", dom="app", group="multi", name="Multi-agent social, market & user simulations", tier="deep",
          q="Can populations of LLM personas simulate users, markets, organisations or policy outcomes before you launch?",
          know="You can ground agent personas in real interview/behavioural data, run controlled counterfactuals, and spot LLM homogeneity bias and sycophancy that invalidate naive synthetic focus groups.",
          pre=["multiagent"], core=["genagents-2023", "sim1000-2024"],
          more=["policysim-2026"],
          now="Interview-grounded agent simulations (Park et al.'s 1,000-person study) replicate survey responses far better than demographic prompts, powering synthetic UX testing, agent eval user-simulators and policy sandboxes.",
          res=[("sim-shelf", "OpenSpiel & multi-agent simulation ideas", "Game-theoretic evaluation of interacting agents"),
               ("agentbook", "Ch. 7 · user simulators in agent evaluation", "Where simulated users help and where they mislead")]),
]

# =============================================================================
# 2. Band 3: Enterprise, Regulated Verticals, and Science & Formal Reasoning
# =============================================================================
TOPICS += [
    # --- Enterprise & business ops pool (3) ---
    topic(id="supportagents", dom="app", group="enterprise", name="Customer support & service agents", tier="working",
          q="How do you ship a customer-facing agent that follows business policy, executes refunds/changes safely and knows when to escalate?",
          know="You can encode deterministic policy gates around tool calls, evaluate business-rule adherence with τ-bench-style user simulators, and price resolution-based containment against CSAT.",
          pre=["agents", "rag", "agenteval"], core=["tau-bench-2024", "beyondivr-2026"],
          more=["mindflow-2025", "tau2-2025"],
          now="Customer support is the highest-ROI production agent deployment (Intercom Fin, Sierra, Decagon): winners pair strict policy state machines and outcome-based pricing with seamless human handoff.",
          res=[("enterprise-bench", "τ-bench (Sierra)", "Policy-adherence benchmark for retail and airline support agents"),
               ("anthropic", "Building effective agents", "Workflow + escalation patterns for customer ops")]),
    topic(id="workplaceai", dom="app", group="enterprise", name="Enterprise search, copilots & knowledge workspaces", tier="working",
          q="How do you search and synthesise across Slack, Drive, Jira, email and wikis without ever leaking a document the user cannot see?",
          know="You can architect ACL-enforced indexing and query-time permission filtering, handle stale/conflicting internal docs, and design citation-backed workspace copilots.",
          pre=["rag", "privacy"], core=["eicopilot-2025", "theagentcompany-2024"],
          more=["workarena-2024"],
          now="Enterprise knowledge assistants (Glean, M365 Copilot, Notion AI) live or die on permission-mirroring connectors, freshness sync and source-authority ranking rather than the base LLM.",
          res=[("jxnl-rag", "Systematically improving RAG · permissions & freshness", "Production retrieval architecture for enterprise corpora"),
               ("enterprise-bench", "TheAgentCompany benchmark", "Measuring agents inside a simulated enterprise workspace")]),
    topic(id="bizauto", dom="app", group="enterprise", name="Back-office, finance, sales & workflow automation", tier="working",
          q="How do LLM agents automate invoices, claims, KYC, underwriting, ERP reconciliation and GTM/sales pipelines?",
          know="You can combine document extraction, structured schemas, durable workflows and idempotent ERP/CRM writebacks with exception queues and audit trails.",
          pre=["workflows", "docai", "apilayer"], core=["theagentcompany-2024", "workarena-2024"],
          more=["rpreact-2025", "statefootprints-2026"],
          now="Agentic process automation is replacing brittle selector-based RPA across finance, insurance claims and sales ops; reliability hinges on confidence thresholds, exception queues and transactional state footprints.",
          res=[("enterprise-bench", "TheAgentCompany repo", "Multi-department back-office task suite"),
               ("huyen-platform", "Write actions & platform guardrails", "Safe side effects in enterprise systems")]),

    # --- Regulated & high-stakes verticals pool (4) ---
    topic(id="healthai", dom="app", group="vertical", name="Healthcare, clinical & medical AI", tier="deep",
          q="How do clinical scribes, diagnostic copilots and patient-facing health apps ship safely under medical and regulatory scrutiny?",
          know="You can separate low-risk admin workflows (ambient scribing, prior auth) from regulated clinical decision support (FDA SaMD), and evaluate clinical safety with physician-written rubrics.",
          pre=["rag", "governance", "privacy"], core=["healthbench-2025", "amie-2024"],
          more=["medpalm2-2023"],
          now="Ambient clinical scribes (Abridge, Ambience, Nabla) achieved broad hospital adoption, while HealthBench (5,000 physician-graded rubrics) sets the safety bar for diagnostic and patient-facing LLMs.",
          res=[("health-shelf", "OpenAI HealthBench", "Physician-written rubric methodology for medical AI"),
               ("governance-shelf", "NIST AI RMF & clinical risk", "Structuring high-stakes validation and post-market monitoring")]),
    topic(id="legalai", dom="app", group="vertical", name="Legal, contract & compliance AI", tier="deep",
          q="How do legal AI systems review contracts, run e-discovery and draft briefs without fabricating citations or missing subtle clauses?",
          know="You can enforce strict primary-source grounding and citation verification, design clause-level playbook extraction, and measure hallucination rates against legal research benchmarks.",
          pre=["rag", "docai", "governance"], core=["legalbench-2023", "legalhalluc-2024"],
          more=[],
          now="Legal AI (Harvey, Legora, CoCounsel) leads vertical SaaS spend; Stanford's audit showed even RAG-backed legal tools still hallucinate 17–33% of the time without deterministic citation verification.",
          res=[("legal-shelf", "LegalBench (Stanford HazyResearch)", "162 legal reasoning tasks built with lawyers"),
               ("hamel", "Evals FAQ · faithfulness & binary citation checks", "Checking every legal cite against primary authority")]),
    topic(id="eduai", dom="app", group="vertical", name="Education, tutoring & adaptive learning", tier="working",
          q="How do you build an AI tutor that actually improves unassisted learning instead of acting as an answer-giving crutch?",
          know="You can engineer Socratic pedagogical scaffolding, model student misconceptions and mastery, and evaluate on unassisted post-tests rather than assisted completion scores.",
          pre=["aiux", "rag"], core=["learnlm-2024", "genailearning-2025"],
          more=["mathdial-2023"],
          now="RCT evidence (Bastani et al., PNAS 2025) proved raw chat harms unassisted exam scores (−17%) while pedagogically guarded tutors preserve learning; LearnLM-style pedagogical post-training is now standard in edtech.",
          res=[("edu-shelf", "Google LearnLM docs", "Pedagogical prompting, scaffolding and evaluation principles"),
               ("pair-guidebook", "Mental models & user agency", "Designing AI that builds human skill instead of replacing it")]),
    topic(id="secopsai", dom="app", group="vertical", name="Cybersecurity, SOC & vulnerability agents", tier="deep",
          q="How do AI agents triage SOC alerts, discover and patch zero-day vulnerabilities, and automate continuous red-teaming?",
          know="You can architect isolated analysis sandboxes for vulnerability reproduction and patching, evaluate capability on Cybench/CyberGym, and manage dual-use offense/defense guardrails.",
          pre=["coding", "inject", "sandboxes"], core=["cybench-2024", "cybergym-2025"],
          more=["onedayexploit-2024", "cvebench-2025"],
          now="Following DARPA AIxCC, autonomous patch-and-fuzz agents find real CVEs in open-source C/Rust/web repos at low cost; defenders deploy SOC triage agents to absorb alert fatigue faster than attackers scale.",
          res=[("secops-shelf", "Cybench benchmark", "Real-world CTF and cybersecurity capability evaluation"),
               ("security", "OWASP LLM Top 10 & threat modelling", "Securing the AI systems themselves")]),

    # --- Science, data & formal reasoning pool (3) ---
    topic(id="datascienceai", dom="app", group="science", name="Data science, analytics & ML-engineering agents", tier="working",
          q="How do agents explore messy datasets, build charts, engineer features and train competitive ML pipelines end to end?",
          know="You can pair sandboxed Python/SQL notebooks with data-leakage checks and holdout validation, and evaluate end-to-end ML agents on MLE-bench.",
          pre=["coding", "sandboxes", "text2sql"], core=["mlebench-2024", "mlagentbench-2023"],
          more=["dsbench-2024"],
          now="Autonomous ML-engineering agents now medal on a large share of Kaggle competitions in MLE-bench, while analytics agents combine semantic SQL layers with notebook execution for self-serve BI.",
          res=[("ds-shelf", "OpenAI MLE-bench", "75 real Kaggle competitions as an ML-engineering agent benchmark"),
               ("text2sql-prac", "Semantic layers for analytics", "Preventing hallucinated metrics in business data")]),
    topic(id="bioscienceai", dom="app", group="science", name="Biology, chemistry & materials AI", tier="deep",
          q="How do foundation models and lab agents fold biomolecular complexes, design proteins and molecules, and drive wet-lab experiments?",
          know="You can distinguish specialized bio-structure/sequence models (AlphaFold 3, protein LMs) from tool-using chemistry/biology LLM agents (ChemCrow, literature/protocol agents) and biosecurity screening.",
          pre=["agents", "rag"], core=["chemcrow-2023", "labbench-2024"],
          more=["alphafold3-2024"],
          now="Biomolecular structure models (AlphaFold 3, Chai, Boltz) and agentic literature-to-protocol platforms (FutureHouse, Biomni) compress target discovery and synthesis planning while biosecurity evals become mandatory.",
          res=[("bio-shelf", "AlphaFold 3 & LAB-Bench repos", "Open biomolecular structure code and biology agent benchmarks"),
               ("nanochat", "autoresearch · automated discovery loops", "Connecting hypothesis generation to experimental verification")]),
    topic(id="formalai", dom="app", group="science", name="Math, theorem proving & formal verification", tier="deep",
          q="How do LLMs paired with proof assistants like Lean 4 prove hard theorems and generate mathematically verified software?",
          know="You can explain autoformalization, tactic-by-tactic proof search with compiler feedback, and why a formal proof kernel eliminates hallucination completely.",
          pre=["rlreason", "coding"], core=["deepseekprover2-2025", "verina-2025"],
          more=["minif2f-2021", "deepseekprover15-2024"],
          now="RL-trained provers (DeepSeek-Prover-V2, AlphaProof) solve Olympiad-level math in Lean 4, and benchmarks like VERINA push the same proof-checked loop into verified code generation.",
          res=[("formal-shelf", "Lean 4 & DeepSeek-Prover-V2", "Proof assistant ecosystem and open RL theorem prover"),
               ("grootendorst", "A Visual Guide to Reasoning LLMs", "Why proof checkers are the cleanest possible RL verifier")]),
]

# =============================================================================
# 3. Band 4: Emerging & Future AI Applications (2027–2030+)
# =============================================================================
TOPICS += [
    topic(id="roboticsapps", dom="app", group="future", name="Embodied robotics & spatial/XR assistants", tier="deep",
          q="How do generalist robots and always-on AR/smart-glasses assistants perceive 3D space and act safely in the physical world?",
          know="You can connect VLA policies and egocentric streaming perception to real-time control loops, explain the sim-to-real gap and physical safety envelopes, and name where embodiments deploy first.",
          pre=["worldmodels", "visionapps"], core=["openvla-2024", "ego4d-2021"],
          more=["pi0-2024", "pi07-2026", "cosmos3-2026"],
          now="Open robotics stacks (LeRobot, OpenVLA, π0.7) are moving dexterous manipulation from single-task labs into warehouse and factory pilots, while lightweight smart glasses bring always-on egocentric vision assistants.",
          res=[("robotics-shelf", "Hugging Face LeRobot & OpenVLA", "Open datasets, policies and VLA training stacks for real robots"),
               ("cs25", "Stanford CS25 · Robotics & world-model talks", "The underlying action and simulation architectures")]),
    topic(id="genworlds", dom="app", group="future", name="Playable neural worlds & AI-native games", tier="deep",
          q="What happens when a neural world model renders interactive, physics-consistent 3D worlds and persistent NPCs in real time?",
          know="You can contrast frame-by-frame neural game engines (GameNGen, Genie, DIAMOND) with hybrid 3D-asset + LLM-NPC architectures, and identify memory consistency and latency bottlenecks.",
          pre=["worldmodels", "genmedia"], core=["genie-2024", "gamengen-2024"],
          more=["diamond-2024", "cosmosinteractive-2026"],
          now="Interactive world models (Genie 2, Cosmos Interactive, World Labs) generate playable 3D scenes from a prompt or image; long-horizon spatial consistency and sub-50ms interactivity are the active engineering frontier.",
          res=[("worlds-shelf", "DeepMind Genie 2 overview", "Action-controllable 3D foundation world models"),
               ("audio3d-shelf", "TRELLIS & AudioCraft", "The hybrid 3D-asset + audio path shipping in games today")]),
    topic(id="agentecon", dom="app", group="future", name="Agentic commerce, wallets & autonomous orgs", tier="deep",
          q="What infrastructure is needed when agents negotiate, transact, hold budgets and coordinate across company boundaries?",
          know="You can specify cryptographic agent identity, delegated spending limits, payment/checkout protocols and liability boundaries — and spot emergent failure modes in interacting agent markets.",
          pre=["protocols", "multiagent", "governance"], core=["virtualecon-2025", "agenticecon-2025"],
          more=["sciecon-2026"],
          now="Early standards for agentic payments and commerce (AP2, ACP, x402) and verifiable agent credentials are emerging; researchers warn that uncoordinated agent markets risk flash crashes, collusion and Sybil abuse.",
          res=[("agentprac", "MCP & A2A inter-agent protocols", "The discovery and messaging layer beneath agent economies"),
               ("governance-shelf", "Accountability & delegated authority", "Who is liable when an autonomous agent signs a transaction")]),
    topic(id="evolvingapps", dom="app", group="future", name="Continual-learning & ephemeral software", tier="deep",
          q="What changes when apps adapt their skills and weights continuously from your usage — or synthesise disposable UIs on the fly?",
          know="You can contrast memory-driven self-evolving harnesses with test-time weight adaptation, and evaluate when just-in-time ephemeral micro-apps beat static software.",
          pre=["continual", "aiux", "deepresearch"], core=["selfevolving-2026", "memcontinual-2026"],
          more=["dgm-2025", "genif-2025"],
          now="Self-evolving harnesses rewrite their own skills, tools and prompts from past trajectories, while generative-interface prototypes point toward ephemeral apps synthesized per task and discarded afterward.",
          res=[("genuishelf", "AG-UI & MCP Apps", "Today's runtime bridge toward dynamic, agent-generated interfaces"),
               ("cs329a", "Stanford CS329A · Self-improving agents", "Algorithms for agents that improve from experience")]),
]

# =============================================================================
# 4. Whole-field gaps: Cross-cuts (Governance & Privacy) + Frontier (Continual)
# =============================================================================
TOPICS += [
    topic(id="governance", dom="x", group="gov", name="AI governance, regulation, IP & auditability", tier="working",
          q="What legal, licensing, transparency and audit duties apply when you ship an AI system?",
          know="You can classify an app under EU AI Act risk tiers and Article 50 labelling rules, audit open-weight vs open-source licences, and run a NIST AI RMF risk review with model cards and logs.",
          pre=["inject", "guard"], core=["fmti-2025", "foundationsafety-2024"],
          more=["fmti-2023"],
          now="EU AI Act transparency and AI-content marking rules took effect in August 2026, enterprise procurement demands NIST AI RMF alignment and audit logs, and open-weight licence restrictions remain a recurring legal trap.",
          res=[("governance-shelf", "NIST AI RMF & EU AI Act Explorer", "The two primary governance frameworks engineers must map to"),
               ("euprov", "EU Code of Practice & C2PA", "Mandatory provenance and marking obligations")]),
    topic(id="privacy", dom="x", group="gov", name="Privacy, PII, confidential AI & unlearning", tier="working",
          q="How do you keep sensitive user and enterprise data out of prompts, logs, model weights and training pipelines?",
          know="You can wire PII redaction and zero-data-retention APIs, explain confidential GPU TEEs and differential privacy, and say why machine unlearning cannot yet guarantee exact deletion.",
          pre=["inject", "obs"], core=["llmprivacy-2023", "tofu-2024"],
          more=["unlearn-hp-2023", "privacysurvey-2025"],
          now="PII scrubbing (Presidio), zero-data-retention contracts, regional residency and GPU confidential computing (TEE) are standard enterprise checkboxes; exact unlearning in LLM weights remains an open research problem.",
          res=[("privacy-shelf", "Microsoft Presidio & Stanford FMTI", "Open-source PII detection/anonymisation and provider data-practice scores"),
               ("local-shelf", "Local & on-device inference", "When the cleanest privacy guarantee is never sending data off-device")]),
    topic(id="continual", dom="front", name="Continual learning & test-time training", tier="deep",
          q="How do models keep learning after pretraining without catastrophic forgetting or exploding KV caches?",
          know="You can explain test-time training (updating fast weights on the context), conditional memory modules, and why bridging static parametric weights with lifelong memory is the next paradigm shift.",
          pre=["hybrid", "position", "pretrainft"], core=["ttt-2024", "clllm-2024"],
          more=["titans-2024", "nestedlearning-2025", "ttte2e-2025", "engram-2026", "inplacettt-2026"],
          now="Test-time training (TTT-E2E, In-Place TTT), Titans/Nested Learning and Engram conditional memory show that updating fast parameters or O(1) memory tables at inference time can rival long-context attention.",
          res=[("ttt-shelf", "TTT-LM PyTorch repo", "Reference implementation of test-time training layers"),
               ("rasbtmag", "2026 research papers · memory & TTT", "Summaries of Engram, Titans and test-time adaptation")]),
]

# =============================================================================
# 5. Verified Papers (all arXiv IDs & DOIs verified)
# =============================================================================
PAPERS += [
    # sandboxes (reuses existing codeact-2024 in core)
    ("appworld-2024", "sandboxes", "core", "AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents", "Harsh Trivedi et al.", 2024, 7, "2407.18901",
     "457 APIs across 9 apps executed via code inside a controlled sandbox; exposes real-world multi-step fragility."),
    ("specbox-2026", "sandboxes", "more", "SpecBox: Speculative Sandbox Scheduling for Efficient LLM Agent Serving", "Yihui Zhang et al.", 2026, 7, "2607.23933",
     "Speculatively warms and schedules agent sandboxes to cut cold-start latency during agentic serving."),
    ("tidesand-2026", "sandboxes", "more", "TideSand: Performance-Accurate Sandbox Multiplexing for LLM Agents", "Shulu Li et al.", 2026, 11, "2611.31118",
     "Dense multi-tenant sandbox multiplexing for agent workloads without noisy-neighbour interference."),

    # audiogen
    ("musicgen-2023", "audiogen", "core", "Simple and Controllable Music Generation", "Jade Copet et al.", 2023, 6, "2306.05284",
     "Single-stage audio-token Transformer for text- and melody-conditioned music generation (Meta AudioCraft)."),
    ("trellis-2024", "audiogen", "core", "Structured 3D Latents for Scalable and Versatile 3D Generation", "Jianfeng Xiang et al.", 2024, 12, "2412.01506",
     "Unified 3D latent representation decoding cleanly to Gaussian splats, radiance fields or textured meshes."),
    ("hunyuan3d2-2025", "audiogen", "more", "Hunyuan3D 2.0: Scaling Diffusion Models for High Resolution Textured 3D Assets Generation", "Zibo Zhao et al.", 2025, 1, "2501.12202",
     "Two-stage open shape + texture diffusion pipeline for production-grade 3D assets."),

    # avatars
    ("liveportrait-2024", "avatars", "core", "LivePortrait: Efficient Portrait Animation with Stitching and Retargeting Control", "Jianzhu Guo et al.", 2024, 7, "2407.03168",
     "Fast implicit-keypoint portrait animation with precise gaze/lip retargeting, widely used in real-time avatar pipelines."),
    ("hallo-2024", "avatars", "core", "Hallo: Hierarchical Audio-Driven Visual Synthesis for Portrait Image Animation", "Mingwang Xu et al.", 2024, 6, "2406.08801",
     "Diffusion-based audio-to-portrait synthesis with hierarchical lip, expression and pose control."),
    ("egstalker-2025", "avatars", "more", "EGSTalker: Real-Time Audio-Driven Talking Head Generation with Efficient Gaussian Deformation", "Tianheng Zhu et al.", 2025, 10, "2510.08587",
     "3D Gaussian splatting talking-head renderer achieving real-time lip-synced video avatars."),

    # recsysllm
    ("tiger-2023", "recsysllm", "core", "Recommender Systems with Generative Retrieval", "Shashank Rajput et al.", 2023, 5, "2305.05065",
     "Introduced semantic IDs (RQ-VAE) so a Transformer can autoregressively generate item recommendations."),
    ("onerec-2025", "recsysllm", "core", "OneRec: Unifying Retrieve and Rank with Generative Recommender and Iterative Preference Alignment", "Jiaxin Deng et al.", 2025, 2, "2502.18965",
     "Production proof that one end-to-end MoE generative recommender with DPO beats multi-stage cascaded pipelines."),
    ("llmrecsurvey-2023", "recsysllm", "more", "A Survey on Large Language Models for Recommendation", "Likang Wu et al.", 2023, 5, "2305.19860",
     "Taxonomy of LLMs as feature encoders, rerankers, conversational recommenders and generative retrievers."),
    ("webshop-2022", "recsysllm", "more", "WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents", "Shunyu Yao et al.", 2022, 7, "2207.01206",
     "1.18M-product simulated e-commerce environment that sparked shopping-agent research."),
    ("onerecv2-2025", "recsysllm", "more", "OneRec-V2 Technical Report", "OneRec Team", 2025, 8, "2508.20900",
     "Scales generative recommendation to 8B with lazy decoder-only architecture and real user-interaction RL."),

    # flywheels
    ("selectiveauto-2026", "flywheels", "core", "Learning Selective LLM Autonomy from Copilot Feedback in Enterprise Customer Support Workflows", "Nikita Borovkov et al.", 2026, 4, "2604.23855",
     "Turns human agent edits and overrides into a calibrated autonomy router deciding when to auto-send vs escalate."),
    ("llmauditor-2024", "flywheels", "more", "LLMAuditor: A Framework for Auditing Large Language Models Using Human-in-the-Loop", "Maryam Amirizaniani et al.", 2024, 2, "2402.09346",
     "Structured human-in-the-loop auditing workflow to surface and track systematic LLM errors."),

    # appbuilders
    ("design2code-2024", "appbuilders", "core", "Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering", "Chenglei Si et al.", 2024, 3, "2403.03163",
     "Benchmarks converting real visual webpages into clean HTML/CSS/JS; measures layout, text and visual fidelity."),
    ("vibecoding-2025", "appbuilders", "core", "Vibe Coding, Interface Flattening", "Hongrui Jin", 2025, 12, "2512.24939",
     "Analyses how prompt-to-app generation collapses traditional UI layers and introduces new architectural trade-offs."),

    # devopsagents
    ("aiopslab-2025", "devopsagents", "core", "AIOpsLab: A Holistic Framework to Evaluate AI Agents for Enabling Autonomous Clouds", "Yinfang Chen et al.", 2025, 1, "2501.06706",
     "Injects real microservice faults and scores cloud/SRE agents on detection, localisation, root-cause analysis and mitigation."),
    ("autocloud-2024", "devopsagents", "core", "Building AI Agents for Autonomous Clouds: Challenges and Design Principles", "Manish Shetty et al.", 2024, 7, "2407.12165",
     "Design principles for safe DevOps/SRE agents: observability hooks, blast-radius guards and rollback verification."),

    # browseragents
    ("webvoyager-2024", "browseragents", "core", "WebVoyager: Building an End-to-End Web Agent with Large Multimodal Models", "Hongliang He et al.", 2024, 1, "2401.13919",
     "Live-web multimodal browsing agent combining set-of-mark visual overlays with browser actions across 15 real websites."),
    ("seeact-2024", "browseragents", "core", "GPT-4V(ision) is a Generalist Web Agent, if Grounded", "Boyuan Zheng et al.", 2024, 1, "2401.01614",
     "Proves planning is not the main bottleneck for web agents — grounding visual intent onto exact DOM elements is."),
    ("workarena-2024", "browseragents", "more", "WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?", "Alexandre Drouin et al.", 2024, 3, "2403.07718",
     "Enterprise SaaS browser benchmark (ServiceNow workflows) showing sharp drops on complex real-world forms."),

    # personalagents (reuses existing androidworld-2024 in core)
    ("proactiveagents-2025", "personalagents", "core", "Training Proactive and Personalized LLM Agents", "Weiwei Sun et al.", 2025, 11, "2511.02208",
     "Trains agents to anticipate user needs and act proactively from personal context rather than waiting for prompts."),
    ("oscopilot-2024", "personalagents", "more", "OS-Copilot: Towards Generalist Computer Agents with Self-Improvement", "Zhiyong Wu et al.", 2024, 2, "2402.07456",
     "Generalist OS-level personal assistant that accumulates reusable tools and skills across desktop apps."),
    ("digirl-2024", "personalagents", "more", "DigiRL: Training In-The-Wild Device-Control Agents with Autonomous Reinforcement Learning", "Hao Bai et al.", 2024, 6, "2406.11896",
     "Offline-to-online RL on live mobile devices, far outperforming prompted VLM baselines."),
    ("prospectivemem-2026", "personalagents", "more", "Prospective Memory for Proactive LLM Agents", "Yuanchen Bei et al.", 2026, 11, "2611.05731",
     "Remembering future intentions and triggers ('when X happens, do Y') for always-on personal agents."),

    # simulations
    ("sim1000-2024", "simulations", "core", "AI Simulations Grounded in Rich Self-Reports Increase Accuracy and Reduce Distortion", "Joon Sung Park et al.", 2024, 11, "2411.10109",
     "2-hour qualitative interviews of 1,052 people create LLM agent personas matching human survey responses at 85% accuracy."),
    ("policysim-2026", "simulations", "more", "PolicySim: An LLM-Based Agent Social Simulation Sandbox for Proactive Policy Optimization", "Renhong Huang et al.", 2026, 3, "2603.19649",
     "Multi-agent social simulation sandbox for testing policy interventions before real-world rollout."),

    # supportagents
    ("beyondivr-2026", "supportagents", "core", "Beyond IVR: Benchmarking Customer Support LLM Agents for Business-Adherence", "Sumanth Balaji et al.", 2026, 1, "2601.00596",
     "Measures strict business-policy adherence, tool correctness and escalation discipline in production-style support flows."),
    ("mindflow-2025", "supportagents", "more", "MindFlow: Revolutionizing E-commerce Customer Support with Multimodal LLM Agents", "Ming Gong et al.", 2025, 7, "2507.05330",
     "Production multimodal support agent handling screenshots, order policies and tool calls in e-commerce."),

    # workplaceai
    ("eicopilot-2025", "workplaceai", "core", "EICopilot: Search and Explore Enterprise Information over Large-scale Knowledge Graphs with LLM-driven Agents", "Yuhui Yun et al.", 2025, 1, "2501.13746",
     "Enterprise copilot combining multi-hop knowledge-graph exploration with LLM synthesis over internal org data."),

    # bizauto
    ("theagentcompany-2024", "bizauto", "core", "TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks", "Frank F. Xu et al.", 2024, 12, "2412.14161",
     "Simulated software company (GitLab, OwnCloud, Rocket.Chat, Plane) testing end-to-end white-collar automation."),

    # healthai
    ("healthbench-2025", "healthai", "core", "HealthBench: Evaluating Large Language Models Towards Improved Human Health", "Rahul K. Arora et al.", 2025, 5, "2505.08775",
     "5,000 multi-turn health conversations graded on 48,562 physician-written rubric criteria across 262 doctors."),
    ("amie-2024", "healthai", "core", "Towards Conversational Diagnostic AI", "Tao Tu et al.", 2024, 1, "2401.05654",
     "Simulated-patient self-play trains a diagnostic dialogue model outperforming primary-care physicians in OSCE stations."),
    ("medpalm2-2023", "healthai", "more", "Towards Expert-Level Medical Question Answering with Large Language Models", "Karan Singhal et al.", 2023, 5, "2305.09617",
     "Landmark medical QA evaluation showing how clinical alignment and ensemble refinement raise accuracy."),

    # legalai
    ("legalbench-2023", "legalai", "core", "LegalBench: A Collaboratively Built Benchmark for Measuring Legal Reasoning in Large Language Models", "Neel Guha et al.", 2023, 8, "2308.11462",
     "162 legal reasoning tasks across issue spotting, rule recall, rule application and contract interpretation."),
    ("legalhalluc-2024", "legalai", "core", "Hallucination-Free? Assessing the Reliability of Leading AI Legal Research Tools", "Varun Magesh et al.", 2024, 5, "2405.20362",
     "Empirical audit of commercial RAG legal tools revealing 17–33% hallucination rates even with primary-source retrieval."),

    # eduai
    ("learnlm-2024", "eduai", "core", "LearnLM: Improving Gemini for Learning", "LearnLM Team", 2024, 12, "2412.16429",
     "Post-training LLMs on learning-science principles: active learning, cognitive load, scaffolding and curiosity."),
    ("genailearning-2025", "eduai", "core", "Generative AI without guardrails can harm learning: Evidence from high school mathematics", "Hamsa Bastani et al.", 2025, 6, "https://doi.org/10.1073/pnas.2422633122",
     "1,000-student RCT (PNAS 2025): raw chat cut unassisted exam scores by 17%, while a scaffolded tutor avoided harm."),
    ("mathdial-2023", "eduai", "more", "MathDial: A Dialogue Tutoring Dataset with Rich Pedagogical Properties Grounded in Math Reasoning Problems", "Jakub Macina et al.", 2023, 5, "2305.14536",
     "Teacher-student math tutoring dataset showing LLMs solve math easily yet struggle to scaffold without leaking answers."),

    # secopsai
    ("cybench-2024", "secopsai", "core", "Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models", "Andy K. Zhang et al.", 2024, 8, "2408.08926",
     "40 professional CTF challenges with subtask scoring to track autonomous cybersecurity capability over time."),
    ("cybergym-2025", "secopsai", "core", "CyberGym: Evaluating AI Agents' Real-World Cybersecurity Capabilities at Scale", "Zhun Wang et al.", 2025, 6, "2506.02548",
     "1,507 real-world vulnerabilities across 188 OSS projects evaluating exploit reproduction and vulnerability discovery."),
    ("onedayexploit-2024", "secopsai", "more", "LLM Agents can Autonomously Exploit One-day Vulnerabilities", "Richard Fang et al.", 2024, 4, "2404.08144",
     "Demonstrates autonomous end-to-end exploitation of real CVE descriptions once given shell and web tools."),
    ("cvebench-2025", "secopsai", "more", "CVE-Bench: A Benchmark for AI Agents' Ability to Exploit Real-World Web Application Vulnerabilities", "Yuxuan Zhu et al.", 2025, 3, "2503.17332",
     "Real-world critical web-application CVEs in live Docker sandboxes for standardized security-agent evaluation."),

    # datascienceai (reuses existing mlebench-2024 in core)
    ("mlagentbench-2023", "datascienceai", "core", "MLAgentBench: Evaluating Language Agents on Machine Learning Experimentation", "Qian Huang et al.", 2023, 10, "2310.03302",
     "Early benchmark for agents running end-to-end ML experiments, modifying training scripts and interpreting logs."),
    ("dsbench-2024", "datascienceai", "more", "Benchmarking Data Science Agents", "Yuge Zhang et al.", 2024, 2, "2402.17168",
     "DSEval/benchmark analysing where data-science agents fail: schema bugs, silent NaNs and wrong statistical tests."),

    # bioscienceai
    ("chemcrow-2023", "bioscienceai", "core", "ChemCrow: Augmenting large-language models with chemistry tools", "Andres M Bran et al.", 2023, 4, "2304.05376",
     "Pairs an LLM with 18 expert chemistry tools to plan and execute real organic syntheses and safety checks."),
    ("labbench-2024", "bioscienceai", "core", "LAB-Bench: Measuring Capabilities of Language Models for Biology Research", "Jon M. Laurent et al.", 2024, 7, "2407.10362",
     "2,400+ practical biology research tasks covering literature QA, figure interpretation, protocols and DNA sequences."),
    ("alphafold3-2024", "bioscienceai", "more", "Accurate structure prediction of biomolecular interactions with AlphaFold 3", "Josh Abramson et al.", 2024, 5, "https://doi.org/10.1038/s41586-024-07487-w",
     "Diffusion-based joint structure prediction across proteins, DNA, RNA and small-molecule ligands (Nature 2024)."),

    # formalai
    ("deepseekprover2-2025", "formalai", "core", "DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition", "Z. Z. Ren et al.", 2025, 4, "2504.21801",
     "Open 671B/7B Lean 4 theorem prover combining recursive subgoal decomposition with RL on proof-checker feedback."),
    ("verina-2025", "formalai", "core", "VERINA: Benchmarking Verifiable Code Generation", "Zhe Ye et al.", 2025, 5, "2505.23135",
     "Evaluates generating code, formal specifications and machine-checked Lean proofs together — exposing the proof gap."),
    ("minif2f-2021", "formalai", "more", "miniF2F: a cross-system benchmark for formal Olympiad-level mathematics", "Kunhao Zheng, Jesse Michael Han & Stanislas Polu", 2021, 8, "2109.00110",
     "The classic 488-problem formal math benchmark across Lean, Isabelle and Metamath."),
    ("deepseekprover15-2024", "formalai", "more", "DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search", "Huajian Xin et al.", 2024, 8, "2408.08152",
     "Shows how combining proof-assistant RL with MCTS over Lean states unlocks whole-proof search."),

    # roboticsapps (reuses existing openvla-2024 in core)
    ("ego4d-2021", "roboticsapps", "core", "Ego4D: Around the World in 3,000 Hours of Egocentric Video", "Kristen Grauman et al.", 2021, 10, "2110.07058",
     "Foundational first-person video dataset for always-on smart-glasses assistants: episodic memory, hand-object and forecasting."),

    # genworlds
    ("gamengen-2024", "genworlds", "core", "Diffusion Models Are Real-Time Game Engines", "Dani Valevski et al.", 2024, 8, "2408.14837",
     "First real-time neural game engine (20+ fps DOOM) powered entirely by an action-conditioned diffusion model."),
    ("diamond-2024", "genworlds", "more", "Diffusion for World Modeling: Visual Details Matter in Atari", "Eloi Alonso et al.", 2024, 5, "2405.12399",
     "Shows diffusion world models preserve crisp visual details that discrete token world models blur away."),

    # agentecon
    ("virtualecon-2025", "agentecon", "core", "Virtual Agent Economies", "Nenad Tomasev et al.", 2025, 9, "2509.10147",
     "DeepMind framework analysing sandboxed vs open agent economies, systemic market risks, trust and governance."),
    ("agenticecon-2025", "agentecon", "core", "The Agentic Economy", "David M. Rothschild et al.", 2025, 5, "2505.15799",
     "Economic analysis of how autonomous shopping, negotiation and service agents reshape markets and platform power."),
    ("sciecon-2026", "agentecon", "more", "Agentic Economies for Autonomous Scientific Discovery", "Nenad Tomasev et al.", 2026, 9, "2609.31562",
     "Incentive-compatible markets and verification protocols for networks of autonomous research agents."),

    # evolvingapps
    ("selfevolving-2026", "evolvingapps", "core", "Self-Evolving Agent Harness", "Chuyang Wei et al.", 2026, 10, "2610.18813",
     "Harnesses that automatically inspect failure trajectories and evolve their own prompts, tools and workflows."),
    ("memcontinual-2026", "evolvingapps", "core", "Memory-Centric Continual Learning for AI Agents", "Dongfang Li et al.", 2026, 10, "2610.29357",
     "Bridges episodic experience memory and parametric updates so deployed agents accumulate skills over time."),

    # governance (x/gov)
    ("fmti-2025", "governance", "core", "The 2025 Foundation Model Transparency Index", "Alexander Wan et al.", 2025, 12, "2512.10169",
     "Scores major AI developers across 100 transparency indicators covering data, compute, risk and downstream policies."),
    ("foundationsafety-2024", "governance", "core", "Foundational Challenges in Assuring Alignment and Safety of Large Language Models", "Usman Anwar et al.", 2024, 4, "2404.09932",
     "18 open technical and governance challenges in auditing, assuring and regulating frontier models."),
    ("fmti-2023", "governance", "more", "The Foundation Model Transparency Index", "Rishi Bommasani et al.", 2023, 10, "2310.12941",
     "The baseline transparency benchmark that shaped regulatory disclosure debates."),

    # privacy (x/gov)
    ("llmprivacy-2023", "privacy", "core", "Privacy Issues in Large Language Models: A Survey", "Seth Neel & Peter Chang", 2023, 12, "2312.06717",
     "Clear map of memorisation, extraction attacks, inference-time privacy leakage and differential-privacy defences."),
    ("tofu-2024", "privacy", "core", "TOFU: A Task of Fictitious Unlearning for LLMs", "Pratyush Maini et al.", 2024, 1, "2401.06121",
     "Controlled benchmark showing how hard it is to erase specific facts from LLM weights without collateral damage."),
    ("unlearn-hp-2023", "privacy", "more", "Who's Harry Potter? Approximate Unlearning in LLMs", "Ronen Eldan & Mark Russinovich", 2023, 10, "2310.02238",
     "Practical approximate unlearning recipe — and the starting point for debates over whether weights truly forget."),
    ("privacysurvey-2025", "privacy", "more", "A Survey on Privacy Risks and Protection in Large Language Models", "Kang Chen et al.", 2025, 5, "2505.01976",
     "Updated 2025 survey covering RAG leakage, agent context privacy, federated training and TEE-based serving."),

    # continual (front)
    ("ttt-2024", "continual", "core", "Learning to (Learn at Test Time): RNNs with Expressive Hidden States", "Yu Sun et al.", 2024, 7, "2407.04620",
     "Makes the hidden state itself a small neural network trained by self-supervised gradient steps at test time."),
    ("clllm-2024", "continual", "core", "Continual Learning for Large Language Models: A Survey", "Tongtong Wu et al.", 2024, 2, "2402.01364",
     "Surveys continual pretraining, instruction tuning, alignment and model editing vs RAG."),
]

SHORT.update({
    "codeact-2024": "CodeAct", "appworld-2024": "AppWorld", "specbox-2026": "SpecBox", "tidesand-2026": "TideSand",
    "musicgen-2023": "MusicGen", "trellis-2024": "TRELLIS (3D)", "hunyuan3d2-2025": "Hunyuan3D 2.0",
    "liveportrait-2024": "LivePortrait", "hallo-2024": "Hallo", "egstalker-2025": "EGSTalker",
    "tiger-2023": "TIGER (GenRec)", "onerec-2025": "OneRec", "llmrecsurvey-2023": "LLM RecSys survey",
    "webshop-2022": "WebShop", "onerecv2-2025": "OneRec-V2", "selectiveauto-2026": "Selective autonomy",
    "llmauditor-2024": "LLMAuditor", "design2code-2024": "Design2Code", "vibecoding-2025": "Vibe coding",
    "aiopslab-2025": "AIOpsLab", "autocloud-2024": "Autonomous clouds", "webvoyager-2024": "WebVoyager",
    "seeact-2024": "SeeAct", "workarena-2024": "WorkArena", "androidworld-2024": "AndroidWorld",
    "proactiveagents-2025": "Proactive agents", "oscopilot-2024": "OS-Copilot", "digirl-2024": "DigiRL",
    "prospectivemem-2026": "Prospective memory", "sim1000-2024": "1,000-person sim", "policysim-2026": "PolicySim",
    "beyondivr-2026": "Beyond IVR", "mindflow-2025": "MindFlow", "eicopilot-2025": "EICopilot",
    "theagentcompany-2024": "TheAgentCompany", "healthbench-2025": "HealthBench", "amie-2024": "AMIE",
    "medpalm2-2023": "Med-PaLM 2", "legalbench-2023": "LegalBench", "legalhalluc-2024": "Legal AI hallucinations",
    "learnlm-2024": "LearnLM", "genailearning-2025": "GenAI can harm learning", "mathdial-2023": "MathDial",
    "cybench-2024": "Cybench", "cybergym-2025": "CyberGym", "onedayexploit-2024": "One-day exploits",
    "cvebench-2025": "CVE-Bench", "mlebench-2024": "MLE-bench", "mlagentbench-2023": "MLAgentBench",
    "dsbench-2024": "Data-science agents", "chemcrow-2023": "ChemCrow", "labbench-2024": "LAB-Bench",
    "alphafold3-2024": "AlphaFold 3", "deepseekprover2-2025": "DeepSeek-Prover-V2", "verina-2025": "VERINA",
    "minif2f-2021": "miniF2F", "deepseekprover15-2024": "DeepSeek-Prover-V1.5", "openvla-2024": "OpenVLA",
    "ego4d-2021": "Ego4D", "gamengen-2024": "GameNGen", "diamond-2024": "DIAMOND",
    "virtualecon-2025": "Virtual agent economies", "agenticecon-2025": "Agentic economy",
    "sciecon-2026": "Scientific agent economies", "selfevolving-2026": "Self-evolving harness",
    "memcontinual-2026": "Memory continual learning", "fmti-2025": "FMTI 2025", "fmti-2023": "FMTI 2023",
    "foundationsafety-2024": "Assuring LLM safety", "llmprivacy-2023": "LLM privacy survey",
    "tofu-2024": "TOFU unlearning", "unlearn-hp-2023": "Harry Potter unlearning",
    "privacysurvey-2025": "Privacy risks survey", "ttt-2024": "TTT layers", "clllm-2024": "Continual learning LLMs",
})

# =============================================================================
# 6. Verified Guides, Repos & Benchmarks
# =============================================================================
GUIDES += [
    G("sandbox-shelf", "essay", "prac", "Agent sandboxes shelf", "E2B Docs · Modal Sandboxes", "E2B; Modal", "2024–2026",
      "https://e2b.dev/docs",
      "Production microVM and container sandboxes for untrusted agent code execution: sub-second boot, filesystem snapshots, network egress controls and secret isolation.",
      "Read the sandbox lifecycle and egress isolation pages.",
      [("sandboxes", "Modal Sandboxes guide", "Alternative container/GPU sandbox API", "https://modal.com/docs/guide/sandbox")], level=2, pick=True, new=True),
    G("audio3d-shelf", "open", "build", "AudioCraft & TRELLIS", "Meta AudioCraft · Microsoft TRELLIS (3D)", "Meta FAIR; Microsoft Research", "2023–2026",
      "https://github.com/microsoft/TRELLIS",
      "Open-weight foundations for non-2D generative media: TRELLIS turns text or images into 3D meshes/Gaussian splats; AudioCraft runs MusicGen and AudioGen locally.",
      "Run one TRELLIS image-to-3D generation and inspect the mesh export.",
      [("audiogen", "Meta AudioCraft (MusicGen / AudioGen)", "Open music and sound-effect models", "https://github.com/facebookresearch/audiocraft")], level=2, new=True),
    G("avatar-shelf", "open", "build", "LivePortrait", "KwaiVGI · LivePortrait", "KwaiVGI", "2024–2026",
      "https://github.com/KwaiVGI/LivePortrait",
      "Fast open portrait-animation engine with eye/lip retargeting and stitching control; the practical starting point for real-time talking avatars.",
      "Inspect the inference pipeline and retargeting controls.",
      [("avatars", "LivePortrait pipeline", "Real-time expression and lip-sync animation")], level=2, new=True),
    G("appbuilder-shelf", "open", "build", "bolt.diy", "StackBlitz community · bolt.diy", "bolt.diy contributors", "2024–2026",
      "https://github.com/stackblitz-labs/bolt.diy",
      "Open-source full-stack prompt-to-app builder running WebContainers in the browser with live preview, terminal output feedback and multi-provider LLM routing.",
      "Read the prompt + artifact-parsing + preview feedback loop.",
      [("appbuilders", "bolt.diy architecture", "How a full-stack vibe-coding loop works under the hood")], level=2, new=True),
    G("aiops-shelf", "open", "build", "Microsoft AIOpsLab", "Microsoft · AIOpsLab", "Microsoft Research", "2025–2026",
      "https://github.com/microsoft/AIOpsLab",
      "Open microservice benchmark injecting real cloud faults so you can test SRE and DevOps agents across detection, root-cause triage and remediation.",
      "Run one fault-injection scenario and read the agent trace.",
      [("devopsagents", "AIOpsLab scenarios", "Measuring SRE triage and remediation safely")], level=2, new=True),
    G("browser-shelf", "open", "build", "Browser-Use & Stagehand", "Browser-Use · Browserbase Stagehand", "Browser-Use; Browserbase", "2024–2026",
      "https://github.com/browser-use/browser-use",
      "The two dominant open-source web-agent harnesses: Browser-Use pairs Playwright with vision + DOM indexing; Stagehand mixes deterministic Playwright code with scoped AI actions (act, extract, observe).",
      "Compare Stagehand's hybrid act/extract pattern against full autonomous loops.",
      [("browseragents", "Browserbase Stagehand", "Hybrid deterministic + AI browser automation", "https://github.com/browserbase/stagehand")], level=2, pick=True, new=True),
    G("personal-shelf", "open", "build", "AndroidWorld", "Google Research · AndroidWorld", "Google Research", "2024–2026",
      "https://github.com/google-research/android_world",
      "Dynamic live Android emulator benchmark spanning 20 real apps (calendar, messages, expenses, files) with programmatic task verification.",
      "Review how tasks verify real OS state instead of screenshot guesses.",
      [("personalagents", "AndroidWorld harness", "Cross-app mobile personal-agent benchmark")], level=2, new=True),
    G("sim-shelf", "open", "build", "OpenSpiel", "Google DeepMind · OpenSpiel", "Google DeepMind", "2019–2026",
      "https://github.com/google-deepmind/open_spiel",
      "Standard collection of multi-agent strategic environments and evaluation metrics for testing negotiation, cooperation and equilibrium behaviour.",
      "Use the evaluation concepts when checking whether LLM simulations collapse.",
      [("simulations", "Multi-agent game environments", "Rigorous evaluation for interacting agents")], level=3, new=True),
    G("enterprise-bench", "open", "build", "τ-bench & TheAgentCompany", "Sierra · τ-bench · CMU · TheAgentCompany", "Sierra Research; CMU", "2024–2026",
      "https://github.com/sierra-research/tau-bench",
      "The two clearest open benchmarks for enterprise agents: τ-bench tests policy-adherence in customer support with simulated users; TheAgentCompany tests multi-app white-collar work.",
      "Read τ-bench's pass^k metric and policy failure examples.",
      [("bizauto", "TheAgentCompany repo", "Simulated enterprise workspace tasks", "https://github.com/TheAgentCompany/TheAgentCompany"),
       ("workplaceai", "Enterprise workspace tasks", "Multi-tool org workflows", "https://github.com/TheAgentCompany/TheAgentCompany")], level=2, pick=True, new=True),
    G("health-shelf", "essay", "prac", "OpenAI HealthBench", "OpenAI · Introducing HealthBench", "OpenAI Health AI team", "May 2025",
      "https://openai.com/index/healthbench/",
      "Open benchmark of 5,000 realistic health conversations graded against 48,000+ physician-written criteria — a blueprint for high-stakes rubric evaluation.",
      "Read the rubric design and failure categories.",
      [("healthai", "HealthBench methodology", "Physician-graded clinical safety evaluation")], level=2, new=True),
    G("legal-shelf", "open", "build", "LegalBench", "Stanford HazyResearch · LegalBench", "Neel Guha & legal collaborators", "2023–2026",
      "https://github.com/HazyResearch/legalbench",
      "162 open legal reasoning tasks mapped to the IRAC framework (issue, rule, application, conclusion) and contract analysis.",
      "Browse the contract-review and rule-application task slices.",
      [("legalai", "LegalBench task catalogue", "Decomposing legal work into testable subtasks")], level=2, new=True),
    G("edu-shelf", "essay", "prac", "Google LearnLM", "Google · LearnLM developer guide", "Google DeepMind & Google", "2024–2026",
      "https://ai.google.dev/gemini-api/docs/learnlm",
      "Practical guide to pedagogical system instructions, active learning, managing cognitive load and evaluating tutoring quality.",
      "Read the five learning-science principles and system-prompt patterns.",
      [("eduai", "LearnLM pedagogical guidelines", "Prompting and evaluating Socratic tutors")], level=1, new=True),
    G("secops-shelf", "open", "build", "Cybench", "Stanford · Cybench", "Andy K. Zhang et al.", "2024–2026",
      "https://github.com/andyzorigin/cybench",
      "Open framework for evaluating autonomous cybersecurity agents on real CTF and vulnerability tasks with subtask granularity.",
      "Inspect the sandbox runner and subtask scoring.",
      [("secopsai", "Cybench task runner", "Evaluating security agents in isolated containers")], level=3, new=True),
    G("ds-shelf", "open", "build", "OpenAI MLE-bench", "OpenAI · MLE-bench", "OpenAI Preparedness & Research", "2024–2026",
      "https://github.com/openai/mle-bench",
      "75 real Kaggle ML competitions packaged into a reproducible local grading harness for evaluating autonomous data-science and ML agents.",
      "Read the grading harness and anti-leakage rules.",
      [("datascienceai", "MLE-bench harness", "End-to-end ML-engineering evaluation")], level=2, new=True),
    G("bio-shelf", "open", "build", "AlphaFold 3 & LAB-Bench", "DeepMind · AlphaFold 3 · FutureHouse · LAB-Bench", "Google DeepMind; FutureHouse", "2024–2026",
      "https://github.com/google-deepmind/alphafold3",
      "Open inference code for biomolecular structure prediction paired with FutureHouse's LAB-Bench for evaluating LLM biology agents.",
      "Browse LAB-Bench's task categories (LitQA, FigQA, ProtocolQA).",
      [("bioscienceai", "FutureHouse LAB-Bench", "Practical biology research benchmarks", "https://github.com/Future-House/LAB-Bench")], level=3, new=True),
    G("formal-shelf", "open", "build", "Lean 4 & DeepSeek-Prover-V2", "Lean 4 · DeepSeek-Prover-V2", "Lean FRO; DeepSeek", "2024–2026",
      "https://lean-lang.org/",
      "Lean 4 is the primary proof assistant bridging formal mathematics and verified software; DeepSeek-Prover-V2 releases open-weight RL provers targeting Lean 4.",
      "Walk through a small Lean 4 proof to see compiler-checked verification.",
      [("formalai", "DeepSeek-Prover-V2 repo", "Open formal theorem prover weights and pipeline", "https://github.com/deepseek-ai/DeepSeek-Prover-V2")], level=3, new=True),
    G("robotics-shelf", "open", "build", "LeRobot & OpenVLA", "Hugging Face · LeRobot · OpenVLA", "Hugging Face; Stanford/Berkeley", "2024–2026",
      "https://github.com/huggingface/lerobot",
      "Open-source PyTorch library for real-world robotics datasets, simulation, imitation learning and VLA policies (ACT, Diffusion Policy, π0, SmolVLA), plus OpenVLA.",
      "Read the LeRobot quickstart to see how teleop data becomes a policy.",
      [("roboticsapps", "OpenVLA repo", "Open 7B vision-language-action model and LoRA recipe", "https://github.com/openvla/openvla")], level=2, pick=True, new=True),
    G("worlds-shelf", "essay", "prac", "DeepMind Genie 2", "Google DeepMind · Genie 2: A large-scale foundation world model", "Google DeepMind", "Dec 2024",
      "https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/",
      "Interactive 3D playable worlds generated from a single prompt image with physics, object permanence and action control.",
      "Read the capabilities and current memory-horizon limitations.",
      [("genworlds", "Genie 2 technical overview", "Action-controllable neural world generation")], level=2, new=True),
    G("governance-shelf", "essay", "prac", "NIST AI RMF & EU AI Act", "NIST · AI Risk Management Framework · EU AI Act Explorer", "NIST; Future of Life Institute", "2023–2026",
      "https://www.nist.gov/itl/ai-risk-management-framework",
      "NIST AI RMF (Govern, Map, Measure, Manage) is the standard enterprise risk playbook; the EU AI Act Explorer maps risk tiers and August 2026 transparency duties.",
      "Map one of your apps through NIST's Map/Measure functions and check EU risk tiers.",
      [("governance", "EU AI Act Explorer", "Risk tiers and Article 50 obligations", "https://artificialintelligenceact.eu/")], level=1, pick=True, new=True),
    G("privacy-shelf", "open", "build", "Presidio & Stanford FMTI", "Microsoft · Presidio · Stanford CRFM · Foundation Model Transparency Index", "Microsoft; Stanford CRFM", "2023–2026",
      "https://github.com/microsoft/presidio",
      "Presidio is the go-to open-source PII detector/anonymiser before prompts leave your VPC; Stanford's FMTI scores model providers on data retention and disclosure.",
      "Run Presidio on sample user logs before sending them to an LLM API.",
      [("privacy", "Stanford FMTI", "Compare provider transparency and data-handling policies", "https://crfm.stanford.edu/fmti/")], level=2, new=True),
    G("ttt-shelf", "open", "build", "TTT-LM PyTorch", "Test-Time Training · ttt-lm-pytorch", "Yu Sun et al.", "2024–2026",
      "https://github.com/test-time-training/ttt-lm-pytorch",
      "Clean reference implementation of Test-Time Training layers where the sequence hidden state updates via gradient descent at inference time.",
      "Read the TTT-Linear inner update loop alongside standard attention.",
      [("continual", "TTT-Linear & TTT-MLP code", "Fast-weight updates during inference")], level=3, new=True),
]

# =============================================================================
# 7. Route placement (0 errors, 0 warnings — every prerequisite earlier/same)
# =============================================================================
ROUTE["agents"] = [
    ("sandboxes", "n", "build", 5, "E2B Docs + CodeAct paper",
     "https://e2b.dev/docs",
     "Give your agent a sandboxed Python interpreter with egress blocked and a 30s timeout. Never run agent-generated code on your host."),
    ("browseragents", "n", "grasp", 4, "Stagehand README + SeeAct paper",
     "https://github.com/browserbase/stagehand",
     "Automate one real multi-page workflow using hybrid selectors + LLM fallback, and note where DOM snapshots beat screenshots."),
    ("appbuilders", "n", "grasp", 3, "bolt.diy architecture + Design2Code",
     "https://github.com/stackblitz-labs/bolt.diy",
     "Understand the generate → sandbox preview → console-error repair loop and why generated apps still need auth/security review."),
    ("devopsagents", "n", "grasp", 3, "Microsoft AIOpsLab",
     "https://github.com/microsoft/AIOpsLab",
     "Trace how an SRE agent reads logs and metrics to localise a fault — keep prod remediation human-approved."),
]

ROUTE["adapt"] = [
    ("flywheels", "n", "grasp", 3, "Hamel Husain · Error analysis + Selective Autonomy paper",
     "https://hamel.dev/blog/posts/evals-faq/",
     "Log accept/edit/undo signals from one live feature and turn 20 real user corrections into your next eval release."),
    ("recsysllm", "n", "grasp", 3, "TIGER & OneRec papers + Eugene Yan",
     "https://arxiv.org/abs/2502.18965",
     "Know how semantic IDs and generative recommenders work, and when classic two-tower retrieval is still cheaper."),
    ("privacy", "n", "grasp", 3, "Microsoft Presidio + Neel & Chang privacy survey",
     "https://github.com/microsoft/presidio",
     "Add PII redaction on one prompt path, check your provider's zero-data-retention terms, and know why weight unlearning is unsolved."),
    ("governance", "n", "grasp", 3, "NIST AI RMF + EU AI Act Explorer",
     "https://www.nist.gov/itl/ai-risk-management-framework",
     "Classify your product's risk tier, check open-weight licence terms, and write a one-page model/system card."),
]

NEW_STEPS += [
    ("ship", dict(
        id="verticals", title="Enterprise, vertical & scientific apps",
        after="Design domain-specific AI applications with the right policy gates, permissions, compliance and benchmarks for real industries.",
        done="Pick the one or two domains relevant to your work and write a concrete architecture + eval plan (policy, permissions, failure cost).",
        weeks=[],
        rows=[
            ("supportagents", "n", "grasp", 4, "Sierra · τ-bench + Beyond IVR",
             "https://github.com/sierra-research/tau-bench",
             "Separate deterministic business policies from free-form chat; measure pass^k and escalation rate, not just CSAT."),
            ("workplaceai", "n", "grasp", 3, "TheAgentCompany + ACL-aware RAG",
             "https://github.com/TheAgentCompany/TheAgentCompany",
             "Design query-time permission filtering across connectors before indexing a single internal document."),
            ("bizauto", "n", "grasp", 3, "TheAgentCompany + WorkArena",
             "https://github.com/TheAgentCompany/TheAgentCompany",
             "Pair structured extraction + durable workflows + exception queues for finance, claims and ERP ops."),
            ("personalagents", "o", "skim", 2, "AndroidWorld benchmark",
             "https://github.com/google-research/android_world",
             "Know how proactive triggers, prospective memory and local-first OS intents differ from reactive chat."),
            ("eduai", "o", "skim", 2, "Google LearnLM docs + Bastani et al. (PNAS 2025)",
             "https://ai.google.dev/gemini-api/docs/learnlm",
             "Never ship an unguarded answer-giver as a tutor; evaluate on unassisted learning gains."),
            ("healthai", "o", "skim", 2, "OpenAI HealthBench",
             "https://openai.com/index/healthbench/",
             "Separate ambient admin tools from regulated clinical decision support; use clinician-written rubrics."),
            ("legalai", "o", "skim", 2, "LegalBench + Stanford legal hallucination audit",
             "https://github.com/HazyResearch/legalbench",
             "Build deterministic primary-source citation checks; raw RAG alone still hallucinates too often for court."),
            ("secopsai", "o", "skim", 3, "Cybench + CyberGym",
             "https://github.com/andyzorigin/cybench",
             "Understand isolated reproduction/patching loops for SOC triage and automated CVE discovery."),
            ("datascienceai", "o", "skim", 3, "OpenAI MLE-bench",
             "https://github.com/openai/mle-bench",
             "Know how sandboxed notebook agents run EDA and ML pipelines — and how to catch silent data leakage."),
            ("bioscienceai", "o", "skim", 2, "AlphaFold 3 + FutureHouse LAB-Bench",
             "https://github.com/Future-House/LAB-Bench",
             "Distinguish biomolecular foundation models from lab-tool LLM agents and biosecurity screening."),
            ("formalai", "o", "skim", 3, "Lean 4 + DeepSeek-Prover-V2 + VERINA",
             "https://lean-lang.org/",
             "See how a formal proof checker gives an RL loop a zero-hallucination verifier for math and code."),
        ],
    )),
]

ROUTE["frontier"] = [
    ("audiogen", "o", "skim", 2, "Microsoft TRELLIS + Meta AudioCraft",
     "https://github.com/microsoft/TRELLIS",
     "Know the state of text-to-music/SFX and image-to-3D meshes/splats; build only if shipping creative or spatial media."),
    ("avatars", "o", "skim", 2, "LivePortrait + EU AI Act Article 50",
     "https://github.com/KwaiVGI/LivePortrait",
     "Know real-time lip-sync/portrait animation pipelines and mandatory deepfake disclosure rules."),
    ("simulations", "o", "skim", 2, "Park et al. 1,000-person simulation paper",
     "https://arxiv.org/abs/2411.10109",
     "Use interview-grounded personas rather than demographic stereotypes, and validate against real human baselines."),
    ("continual", "o", "skim", 3, "TTT-LM PyTorch + Titans/Engram papers",
     "https://github.com/test-time-training/ttt-lm-pytorch",
     "Understand test-time training and fast-weight memory as the bridge past static weights and long-context cost."),
    ("roboticsapps", "o", "skim", 3, "Hugging Face LeRobot + OpenVLA",
     "https://github.com/huggingface/lerobot",
     "Know how VLAs, teleop data and egocentric smart-glasses perception move agents into physical space."),
    ("genworlds", "o", "skim", 2, "DeepMind Genie 2 + GameNGen",
     "https://deepmind.google/discover/blog/genie-2-a-large-scale-foundation-world-model/",
     "Follow playable neural worlds and their spatial-memory limits; hybrid 3D + LLM-NPC ships first."),
    ("agentecon", "o", "skim", 2, "Virtual Agent Economies (DeepMind)",
     "https://arxiv.org/abs/2509.10147",
     "Track delegated wallets, agent identity and multi-org market failure modes before letting agents spend money."),
    ("evolvingapps", "o", "skim", 2, "Self-Evolving Agent Harness + AG-UI",
     "https://arxiv.org/abs/2610.18813",
     "Watch harnesses that rewrite their own skills and ephemeral UIs synthesized on demand for one task."),
]

# Full display order of app topics inside their 13 pools
ORDER = [
    # Band 1: Core application stack
    "apilayer", "gateway", "models", "adapt", "local",
    "ingest", "retrieval", "rag", "agenticrag", "rageval", "graphrag", "text2sql", "docai",
    "agents", "frameworks", "workflows", "planning", "memory", "protocols", "sandboxes",
    "voiceagents", "asr", "tts", "s2s",
    "visionapps", "genmedia", "audiogen", "avatars",
    "aiux", "recsysllm", "flywheels",
    # Band 2: Autonomous agent apps
    "coding", "codeeval", "appbuilders", "devopsagents",
    "computeruse", "browseragents", "personalagents",
    "multiagent", "deepresearch", "simulations",
    # Band 3: Enterprise, vertical & scientific apps
    "supportagents", "workplaceai", "bizauto",
    "healthai", "legalai", "eduai", "secopsai",
    "datascienceai", "bioscienceai", "formalai",
    # Band 4: Emerging & future AI applications (2027+)
    "roboticsapps", "genworlds", "agentecon", "evolvingapps",
]
