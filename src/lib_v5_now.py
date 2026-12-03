"""v5.0 'now' notes and papers overlay (owned by the now/papers worker).

NOW     {topic_id: "one or two sentences on the 2025-26 state of this topic"} for topics whose
        `now` is empty. Same tone and length as existing now notes (see map_data / lib_apps EDITS).
PAPERS  new papers, same tuple format as lib_papers.V4_PAPERS:
        (key, topic_id, "core"|"more", title, authors, year, month, arxiv_id_or_url, why)
"""

NOW = {
    # ── ML foundations ──────────────────────────────────────────────────────
    "linalg": "Gradient matrices in LLM training turn out to be low-rank: GaLore projects them so a 7B model pretrains on a 24GB consumer GPU, and randomized SVD (Halko et al.) is what makes the factorisation cheap enough to use.",
    "mlmath": "Cross-entropy is still the default, but loss shaping decides small-data results: focal loss down-weights easy examples so a class imbalance stops dominating the sum.",
    "generalise": "Post-training can break calibration: the GPT-4 report shows the pre-trained model's confidence tracked its accuracy and RLHF reduced that, so re-measure calibration on the model you actually ship before using its confidence as a threshold.",
    "linmodels": "Tabular foundation models are now a baseline to beat: TabPFN (Nature, Jan 2025) predicts a small table in one forward pass and outperformed all previous methods, gradient-boosted trees included, on datasets of up to 10,000 samples; a regularised GLM is still the model you can explain.",
    "kernelmethods": "Kernel methods explain the architecture that replaced them: attention on a prompt performs kernel-based prediction (2025), so kernels are both the theory of in-context learning and a strong small-data baseline.",
    "features": "SHAP and permutation importance remain the defaults for tabular models; inside LLMs the unit of explanation moved to learned features, with sparse autoencoders recovering millions of interpretable features from a production model (Scaling Monosemanticity, 2024).",
    "clustering": "Clustering now runs on embeddings and serves data curation: SemDeDup (2023) k-means-clusters embeddings and drops near-duplicates in each cluster, removing 50% of a LAION subset with minimal loss in quality.",
    "dimred": "Dimensionality is now a storage knob: Matryoshka-trained embeddings keep most of their accuracy when truncated, and OpenAI's text-embedding-3 models (Jan 2024) expose this as a dimensions parameter; PCA and UMAP remain for inspection.",
    "bayesml": "Probabilistic programming (Stan, PyMC, NumPyro) is the practical route to Bayesian models; for deep models the live question is cheap uncertainty, and toolkits such as probly (2026) package uncertainty quantification for standard ML models.",
    "rlbasics": "GRPO is the default policy-gradient method for LLM reasoning: it drops the value network and uses group-relative advantages, which made RL with verifiable rewards cheap enough to scale (DeepSeekMath, 2024).",
    "bandits": "Bandit formulations now show up in LLM routing: routers are posed as constrained contextual bandits that learn which model to call online under a cost and quality budget (2026); A/B tests and Thompson sampling remain the product default.",
    "causal": "LLMs can propose plausible causal graphs from variable names (97% on a pairwise causal-direction benchmark, Kiciman et al. 2023), but they read names, not data; identification and estimation still come from the DAG and the data.",
    "autograd": "Reverse-mode autodiff is still the whole game: every framework builds a backward graph, and the 2015 survey remains the clearest statement of when forward mode is the cheaper choice.",
    # ── DL ──────────────────────────────────────────────────────────────────
    "dlarchs": "The residual connection is being rethought: Attention Residuals (2026) replaces fixed unit-weight accumulation with softmax attention over earlier layers, because uniform addition dilutes each layer's contribution as depth grows.",
    "gnn": "Message passing is still the core; the research frontier is graph foundation models that transfer across graphs, and adapting them to new, noisy graphs is still open (2026).",
    "genmodels": "Flow matching replaced diffusion as the default recipe, and one-step generation no longer needs distillation: MeanFlow reaches FID 3.43 at a single function evaluation, trained from scratch (2025).",
    "deeprl": "Deep RL's biggest use in 2025-26 is LLM post-training: DeepSeek-R1 (2025) showed that large-scale RL with rule-based rewards, without supervised reasoning traces, teaches long chain-of-thought reasoning.",
    # ── LM ──────────────────────────────────────────────────────────────────
    "nlpclassic": "BM25 is still the baseline to beat and half of most hybrid search stacks: lexical and vector results are fused by reciprocal rank fusion, and contextual retrieval adds BM25 over chunk-contextualised text.",
    "ngram": "N-gram statistics returned as an architecture component: DeepSeek's Engram (2026) modernises N-gram embedding into O(1) lookup memory alongside MoE, with a scaling law for splitting capacity between computation and memory.",
    "embed": "Embeddings went native-multimodal: Gemini Embedding 2 (2026) embeds video, audio, image and text into one space and reports state of the art on unimodal, cross-modal and multimodal retrieval.",
    "seqmodel": "Recurrence is back as a first-class layer: Mamba-3 (2026) targets the state-tracking and hardware-efficiency limits of earlier linear models, and hybrid models interleave such layers with a few attention layers.",
    "attention": "The Transformer block is unchanged in essentials; the work moved into the kernel. FlashAttention-4 (Mar 2026) co-designs the algorithm with Blackwell's asymmetric pipelines, where tensor-core throughput grows faster than shared memory and exponentials.",
    "pretrainft": "Encoder-only models still run retrieval and classification: ModernBERT (2024) is a Pareto improvement over BERT with a native 8k window, and fine-tuning an encoder is still cheaper than prompting a decoder for a fixed label set.",
    "nlptasks": "Extraction is mostly prompted now, with JSON-schema structured outputs replacing many trained pipelines; small encoders still win on cost at volume, e.g. GLiNER (2023) does zero-shot NER for any entity type and beat ChatGPT in its zero-shot evaluations.",
    # ── LLM ─────────────────────────────────────────────────────────────────
    "pdata": "Open data recipes are the reference: FineWeb (2024) documents every filtering and deduplication step behind a 15-trillion-token web corpus from 96 Common Crawl snapshots, and its educational subset shows that quality classifiers beat more tokens.",
    "blockparts": "The block itself is settled (RMSNorm, SwiGLU, GQA or MLA); the 2026 work is on what surrounds it, with mHC projecting hyper-connections onto a manifold to restore the identity mapping and Attention Residuals replacing fixed residual addition.",
    "scaling": "Scaling now has a test-time axis: Snell et al. (2024) show compute-optimal test-time search can beat a 14x larger model on prompts where the small model already has some success, so budgets split between parameters and inference.",
    "dist": "FP8 training is proven at frontier scale (DeepSeek-V3 trained with an FP8 mixed-precision framework, Dec 2024), and 4-bit NVFP4 is the live question: 2026 studies compare recipes on 8B dense and 30B-A3B models over up to 1T tokens.",
    "baserun": "Fully-open pretraining runs are the reference now: Olmo 3 (Dec 2025) ships every stage, checkpoint, data point and dependency, so a run can be studied end to end instead of inferred from a technical report.",
    "sft": "SFT data got smaller and better: LIMO shows under a thousand curated examples with reasoning traces beat models trained on 100 times more data, reaching 63.3% on AIME24 (2025).",
    "pref": "DPO and its variants are the default open preference step: Tulu 3 (2024) publishes a full open recipe of SFT, then DPO, then RL with verifiable rewards, with data, code and evaluation.",
    "peft": "LoRA is the unit of deployment as well as training: S-LoRA (2023) serves thousands of adapters on one GPU over a shared base model, and the same multi-LoRA serving is built into vLLM and SGLang.",
    "gpuperf": "The roofline still decides what is compute- or memory-bound; what is new is automating the loop, with FlashInfer-Bench (2026) benchmarking LLM-generated kernels against real serving traces before deployment.",
    "kvmem": "KV cache memory is what limits batch size and context: architecture changes cut it at the source, e.g. Multi-head Latent Attention in DeepSeek-V2 (2024) reduced the KV cache by 93.3% versus its dense predecessor.",
    "interp": "Circuit tracing moved from toy models to a production model: Anthropic's attribution graphs (Mar 2025) trace Claude 3.5 Haiku's computation with cross-layer transcoders and give mechanisms for planning, refusal and hallucination.",
    "icl": "Long context is the default way to teach a model at inference time; test-time training is the research alternative, with In-Place TTT (2026) updating a small set of fast weights during inference instead of adding more tokens.",
    # ── apps ────────────────────────────────────────────────────────────────
    "apilayer": "Structured output engines now target agents: XGrammar-2 (2026) adds tag-triggered grammar switching and cross-grammar cache reuse, because tool-calling schemas change within a single request.",
    "graphrag": "GraphRAG's second generation is about memory rather than summaries: HippoRAG 2 (2025) adds deeper passage integration to a knowledge graph and improves associative-memory tasks by 7% over the best embedding model.",
    "docai": "Document parsing is a small-VLM problem now: PaddleOCR-VL-1.6 (2026) is a 0.9B-class parser that finds its own weak regions and targets them with region-aware data and progressive post-training.",
    "deepresearch": "Deep research has its own benchmark: DeepResearch Bench (2025) sets 100 PhD-level research tasks across 22 fields and scores the reports with task-specific rubrics rather than exact match.",
    "judge": "LLM judges are standard and still need validating: EvalGen (2024) has humans align generated criteria and assertions with their own preferences, because a judge inherits the failures of the model it grades.",
    "guard": "Classifier guardrails beat prompt instructions: Constitutional Classifiers (2025) found no universal jailbreak in over 3,000 hours of red teaming, by training the safeguard on synthetic data from a written constitution.",
    "multimodal": "Omni models are the default frontier shape: Qwen3.5-Omni (2026) takes text, vision and audio in one model with a 256k context and reports state of the art across 215 audio and audio-visual tasks.",
}

PAPERS = [
    # ── thin topics: the canonical misses ────────────────────────────────────
    ("randsvd-2009", "linalg", "core", "Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions",
     "Halko, Martinsson & Tropp", 2009, 9, "0909.4061",
     "Randomized SVD: the practical way to factor a matrix too big to hold, with the error bound that makes it safe."),
    ("galore-2024", "linalg", "more", "GaLore: Memory-Efficient LLM Training by Gradient Low-Rank Projection",
     "Zhao et al.", 2024, 3, "2403.03507",
     "Gradients during pretraining are low-rank in practice, so projecting them cuts optimiser memory enough to pretrain a 7B model on one consumer GPU."),
    ("focal-2017", "mlmath", "more", "Focal Loss for Dense Object Detection",
     "Lin et al.", 2017, 8, "1708.02002",
     "Reshaping cross-entropy so easy examples stop dominating the sum: the clearest worked example of designing a loss for an imbalance."),
    ("autograd-survey-2015", "autograd", "core", "Automatic differentiation in machine learning: a survey",
     "Baydin, Pearlmutter, Radul & Siskind", 2015, 2, "1502.05767",
     "Forward vs reverse mode, the Jacobian-vector products behind them, and why backprop is reverse-mode autodiff on a graph."),
    ("chengoodman-1999", "ngram", "core", "An Empirical Study of Smoothing Techniques for Language Modeling",
     "Chen & Goodman", 1999, 10, "https://doi.org/10.1006/csla.1999.0128",
     "Holds every smoothing method to the same perplexity test; Kneser-Ney wins, and the comparison is still the reference."),
    ("kneserney-1995", "ngram", "more", "Improved backing-off for M-gram language modeling",
     "Kneser & Ney", 1995, 5, "https://doi.org/10.1109/ICASSP.1995.479394",
     "Absolute discounting plus a continuation count for the back-off distribution: the n-gram estimator everyone else is measured against."),
    ("efficienttransformers-2020", "attention", "more", "Efficient Transformers: A Survey",
     "Tay et al.", 2020, 9, "2009.06732",
     "A taxonomy of the attention variants that tried to beat quadratic cost, and which of them survived into production."),
    ("promptcache-2023", "gateway", "more", "Prompt Cache: Modular Attention Reuse for Low-Latency Inference",
     "Gim et al.", 2023, 11, "2311.04934",
     "Reuses the KV state of a shared prompt prefix across requests; the mechanism behind the prompt-cache discounts gateways now bill."),
    ("cuad-2021", "legalai", "more", "CUAD: An Expert-Annotated NLP Dataset for Legal Contract Review",
     "Hendrycks et al.", 2021, 3, "2103.06268",
     "510 contracts with 13,000 expert clause annotations: the contract-review benchmark that legal AI products still quote."),
]
