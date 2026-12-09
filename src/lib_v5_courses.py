"""v5.0 courses overlay (owned by the courses worker).

COURSES       new courses: university ones with lib_courses.C, non-university ones with
              lib_courses_nonuni._P (needs cat=one of the 8 NON_UNI_TAXONOMY ids).
EXTRA_COVERS  extra topic placements for courses that ALREADY exist:
              {course_id: [(topic_id, "which lectures/units", "why"), ...]}

Every entry below was opened and checked on 3 December 2026: provider, instructor,
length/date as shown on the page, and the lesson names quoted in `covers`.
"""
from lib_courses import C, P  # noqa: F401
from lib_courses_nonuni import _P  # noqa: F401

COURSES = [
    # ── Gateway, model choice, text-to-SQL ───────────────────────────────────
    _P("dlai-semantic-cache", "p-coursera", "DeepLearning.AI × Redis", "Semantic Caching for AI Agents", "Tyler Hutcherson & Iliya Zhechev", "Jul 2026 · 1 h 24 m", "https://www.deeplearning.ai/short-courses/semantic-caching-for-ai-agents/",
       "Builds a semantic cache in front of an agent: reuse answers for questions that mean the same thing, then measure hit rate, precision and latency before trusting it.",
       "Track hit rate and precision, not just cost saved; a cache that returns near-misses is a correctness bug.",
       [("gateway", "Build Your First Semantic Cache · Measuring Cache Effectiveness", "Caching by meaning is the cheapest latency win a gateway can add")],
       level=2, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["Overview of semantic caching", "Build a semantic cache", "Measure cache effectiveness", "Cross-encoders and LLM validation", "Cache inside a running agent"]),
    _P("dlai-cloud-local", "p-coursera", "DeepLearning.AI × JetBrains", "AI Coding Workflows: From Cloud to Local", "Paul Everitt", "Sep 2026 · 1 h 32 m", "https://www.deeplearning.ai/short-courses/ai-coding-workflows-from-cloud-to-local/",
       "Rebuilds one Python app in Claude Code, then OpenCode via OpenRouter, then fully local models in LM Studio, measuring how each move changes cost, speed and what leaves the machine.",
       "Run the same spec through each setup before deciding what your team should run locally.",
       [("models", "Swapping Claude Code for OpenCode via OpenRouter, then LM Studio", "Choosing between a frontier API, a second provider and a local model on cost, speed and privacy"),
        ("gateway", "Connecting OpenCode through OpenRouter to a different cloud model", "A gateway as the place where provider choice and spend are decided")],
       level=2, video=True, pick=True, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["Claude Code baseline", "Subagents and smaller models", "OpenCode plus OpenRouter", "Local models with LM Studio", "Cost and usage comparison"]),
    _P("dlai-db-agent", "p-coursera", "DeepLearning.AI × Microsoft", "Building Your Own Database Agent", "Adrian Gonzalez Sanchez", "Oct 2025 · 1 h 8 m", "https://www.deeplearning.ai/short-courses/building-your-own-database-agent/",
       "Builds an Azure OpenAI + LangChain agent that answers questions over CSV files and a SQL database, using function calling and the Assistants API to run the query.",
       "The function-calling lesson is the important one: let the model call a checked query function, not write free-form SQL. The course uses the Assistants API, which OpenAI shut down on 26 August 2026 in favour of the Responses and Conversations APIs; the function-calling pattern carries over.",
       [("text2sql", "Connecting to a SQL Database · Azure OpenAI Function Calling Feature", "Natural language to SQL through a typed query tool rather than raw SQL text")],
       level=1, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["Your first AI agent", "Querying a CSV in natural language", "Connecting to SQL", "Function calling for SQL", "Assistants API for SQL"]),

    # ── Avatars and generative media ─────────────────────────────────────────
    _P("heygen-academy", "p-heygen", "HeyGen Academy", "HeyGen Academy: AI Avatars, Digital Twins & Video Translation", "HeyGen", "Living tutorials, 2026", "https://www.heygen.com/academy",
       "Vendor tutorials for talking-head video: choosing a public avatar, recording a digital twin, generating an avatar from a photo, and dubbing with video translation.",
       "Watch the digital-twin and photo-avatar lessons together; consent and likeness rules decide what you may ship.",
       [("genmedia", "Avatars · digital twin, avatar from photos, generated looks", "How a talking-head presenter is created and driven from a script")],
       level=1, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Vendor Academy", triad="production",
       units=["Avatar overview", "Create a digital twin", "Avatar from photos", "Generate looks", "Video translation"]),
    _P("hf-ml-3d", "p-hf", "Hugging Face · ML for 3D", "Machine Learning for 3D: Multi-view Diffusion, Splats & Meshes", "Dylan Ebert", "5 units + capstone, 2026", "https://huggingface.co/learn/ml-for-3d-course",
       "Open course on generating 3D assets: multi-view diffusion for novel views, Gaussian splatting, and converting predictions into meshes you can ship.",
       "Do the meshes unit before the capstone; a splat that cannot become a mesh is a demo, not an asset.",
       [("audiogen", "Units 2–4 · multi-view diffusion, Gaussian splatting, meshes", "How text- and image-to-3D assets are generated and exported")],
       level=2, video=False, pick=False, new=True, free=True, cat="websites", fmt="Open Course", triad="systems",
       units=["What is 3D", "Multi-view diffusion", "Gaussian splatting", "Meshes", "Capstone"]),
    _P("dlai-media-agents", "p-coursera", "DeepLearning.AI × Google", "AI Agents for Image and Video Generation", "Katie Nguyen & Wafae Bakkali", "Aug 2026 · 1 h 34 m", "https://www.deeplearning.ai/short-courses/ai-agents-for-image-and-video-generation/",
       "Builds image and video agents that generate, auto-evaluate and retry: brand-guideline mockups, a multi-scene explainer whose reference frames are animated with synchronized audio, and three evaluation techniques for open-ended media.",
       "Take the evaluation lessons seriously: image-text similarity alone passes ugly output.",
       [("audiogen", "Generative media landscape · architectures behind image, video and audio generation", "Where audio generation sits next to image and video pipelines"),
        ("visionapps", "Multi-scene video agent with animated frames and synchronized audio", "Temporal consistency checks across generated video scenes")],
       level=2, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["Generative media landscape", "Prompting for image and video", "SigLIP, judges and rubrics", "UI mockup agent", "Multi-scene video agent"]),

    # ── Agents at work: review, personal, support, back office ───────────────
    _P("dlai-ai-code-review", "p-coursera", "DeepLearning.AI × Qodo", "AI Code Review: Context Engines and Review Agents", "Nnenna Ndukwe", "Nov 2026 · 1 h 4 m", "https://www.deeplearning.ai/short-courses/ai-code-review/",
       "Shows why AI review fails on a bare diff, then builds a context engine over the repo and an ensemble of specialised reviewers that triage findings by risk.",
       "Run review before opening the PR and give the reviewer the task, not only the diff.",
       [("devopsagents", "Building a Context Engine · Building Specialized Code Review Agents", "A review agent wired to repository context with risk-based triage")],
       level=2, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["What makes AI review work", "Context beats diff", "Context engine with embeddings", "Specialised reviewer ensemble", "Reusable review standards"]),
    _P("dlai-on-device-memory", "p-coursera", "DeepLearning.AI × Qdrant", "Building AI Assistants with On-Device Memory", "Dylan Couzon", "Nov 2026 · 1 h 4 m", "https://www.deeplearning.ai/short-courses/building-ai-assistants-with-on-device-memory/",
       "Builds a local vector memory for a personal assistant: store, retrieve, filter and delete notes, voice and photos on the device, with no server round-trip.",
       "The forgetting lesson matters most; a personal agent that cannot delete a memory is a liability.",
       [("personalagents", "Build a local memory system that stores, retrieves, filters and forgets", "On-device memory and deletion for an always-on personal assistant")],
       level=2, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["On-device memory flow", "Store, recall, forget", "Voice and image memories", "Recognition from a few examples"]),
    _P("coursera-support-spec", "p-coursera", "Coursera · AI-Powered Customer Success", "AI-Powered Customer Success Specialization", "Hector Sandoval et al.", "8-course specialization", "https://www.coursera.org/specializations/ai-powered-customer-success",
       "Eight courses on applying AI across support and success: voice-of-customer analysis, retention, chatbots for customer experience, and a Flowise support chatbot build.",
       "Take GenAI for Customer Support and the Flowise chatbot course; skip the acquisition courses.",
       [("supportagents", "GenAI for Customer Support · Designing a Customer Support Chatbot Using Flowise", "Support automation scoped as a product, from VoC analysis to a working chatbot")],
       level=1, video=True, pick=False, new=True, free=True, cat="coursera", fmt="MOOC Specialization", triad="production"),
    _P("dlai-doc-workflows", "p-coursera", "DeepLearning.AI × LlamaIndex", "Event-Driven Agentic Document Workflows", "Laurie Voss", "Jul 2026 · 1 h 19 m", "https://www.deeplearning.ai/short-courses/event-driven-agentic-document-workflows/",
       "Builds an event-driven workflow that parses a PDF form, retrieves answers from a source document with RAG, returns structured field values, and takes human corrections by text or voice.",
       "The branching and human-in-the-loop lessons are the production part; the RAG step is the easy one.",
       [("bizauto", "Filling a PDF form from a source document with RAG and human-in-the-loop", "Back-office form processing with structured outputs and a review step"),
        ("docai", "Parsing a PDF form and answering its fields from a source document", "Form understanding plus grounded field extraction")],
       level=1, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["Agentic document workflows", "Event-driven branching", "RAG over the source document", "Human-in-the-loop corrections"]),

    # ── Verticals: law, education, security, data, commerce ──────────────────
    _P("coursera-ai-law", "p-coursera", "Coursera · AI in Law", "AI in Law: Research, Risk, and Legal Drafting", "Paweł Mielniczek et al.", "9-course specialization", "https://www.coursera.org/specializations/ai-in-law-research-risk-and-legal-drafting",
       "Nine short courses on generative AI for legal practice: research, document automation, contract drafting, document review and legal risk management.",
       "Use it for the workflow map; it is not a benchmark of citation accuracy.",
       [("legalai", "Courses on legal research, document automation and contract drafting", "Where legal work is automated and where review stays mandatory")],
       level=1, video=True, pick=False, new=True, free=True, cat="coursera", fmt="MOOC Specialization", triad="production"),
    _P("grow-ai-educators", "p-websites", "Google for Education", "Generative AI for Educators with Gemini", "Google for Education", "Self-paced, no cost", "https://grow.google/ai-for-educators/",
       "Free self-paced course for teachers on using Gemini to save administrative time, personalise instruction and scaffold lessons for different learning needs.",
       "It teaches classroom use, not tutor engineering; pair it with the learning-science papers.",
       [("eduai", "Personalizing and scaffolding instruction with Gemini", "How teachers adapt tasks to learner level with a general model")],
       level=1, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Open MOOC", triad="production"),
    _P("pluralsight-ai-soc", "p-pluralsight", "Pluralsight", "AI for SOC Analysts", "Ryan Smith", "53 m course", "https://www.pluralsight.com/courses/ai-soc-analysts",
       "Security-operations course on applying agentic AI to triage and incident response, building LLM workflows, and setting agent policies and governance.",
       "Watch it for the workflow and policy layer; the detection-engineering depth is elsewhere.",
       [("secopsai", "Applying AI to incident response and building LLM workflows", "Agent policies and governance for SOC automation")],
       level=2, video=True, pick=False, new=True, free=False, cat="websites", fmt="Video Course", triad="production"),
    _P("dlai-data-agents", "p-coursera", "DeepLearning.AI × Snowflake", "Building and Evaluating Data Agents", "Anupam Datta & Josh Reini", "Aug 2026 · 1 h 59 m", "https://www.deeplearning.ai/short-courses/building-and-evaluating-data-agents/",
       "Builds a planner plus specialised sub-agents over databases, files and web search, then evaluates the answer and whether the agent's goal, plan and actions stayed aligned.",
       "Copy the goal-plan-action evaluation: final-answer grading hides planning failures.",
       [("datascienceai", "Planner and sub-agents · goal, plan and action (GPA) evaluation", "A data agent that plans across sources and is scored on the plan, not just the answer")],
       level=2, video=True, pick=False, new=True, free=True, cat="vendor_academies", fmt="Short Course", triad="production",
       units=["What data agents are", "Planner and sub-agents", "Cortex sub-agent", "Tracing", "GPA evaluation"]),
    _P("coursera-agentic-commerce", "p-coursera", "Coursera · Digital Payments", "Digital Payment Systems and Agentic Commerce", "TSV Learning", "4 modules", "https://www.coursera.org/learn/digital-payment-systems-agentic-commerce",
       "Payment-infrastructure course whose last modules cover agentic commerce: agents that discover, negotiate and execute transactions under delegated payment authority, with multi-agent orchestration and security.",
       "Start at the Agentic Commerce module unless you need the payments background.",
       [("simulations", "Building the Agentic Commerce Ecosystem · Multi-Agent Payment Orchestration", "Agents that negotiate and transact under delegated payment authority")],
       level=2, video=True, pick=False, new=True, free=True, cat="coursera", fmt="MOOC", triad="production"),
]

EXTRA_COVERS = {}
