"""v5.2 review overlay (9 December 2026): applies the reviewer's critique in _reviews/ai-engineering-field-map.md.

TOPICS        five new topics (T1 mlops, T2 pydata, T3 fairness, T4 advml, T5 capacity)
PAPERS        new papers, same tuple shape as lib_apps_v7.PAPERS (arXiv ids checked against the arXiv API)
BOOKS/GUIDES  new sources (every page opened on 9 December 2026)
GUIDE_LENS    lens of each new guide
TRIAD         {topic: (stage, pillar, note)} placement in lib_triad.TOPICS_PHILOSOPHY
PRE_SET       prerequisites replaced outright (review T6, T2)
PRE_ADD       prerequisites added (review T1, T3, T4, T5 "feeds", T7)
TIER_SET      tier changes (review T13: vertical topics become electives)
MERGE         survivor edits for merged topics (review T9–T12); the absorbed topic ids live on in ALIASES
ALIASES       old topic id -> surviving topic id; old deep links (#map/topic/<old>) still open the survivor
SOURCE_ALIASES  old source id -> new source id (renamed ids keep their deep links)
DROP_RES      placements removed from a topic (stale or off-topic)
BACKGROUND    placements kept on a topic but shown as background reading and not counted toward its floor
APP_PATH      second start path, for application builders (review T8)
"""
from lib_books import B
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


TOPICS = [
    # T2 · Python, NumPy & data tooling (the starting point the atlas used to assume silently)
    topic(id="pydata", dom="ml", stage="math", name="Python, NumPy & data tooling", tier="core",
          q="Can you load, clean and reshape a dataset in Python before any model sees it?",
          know="You can write vectorised NumPy instead of loops, explain broadcasting, load CSV and Parquet into pandas, join and group a table, and plot a distribution to spot bad rows.",
          pre=[], core=["numpy-2020", "sklearn-2012"], more=["sklearn-api-2013", "pytorch-2019"],
          now="The stack moved under everyone's code: NumPy 2.0 (16 June 2024) was its first major release since 2006, and pandas 3.0 (21 January 2026) made Copy-on-Write the only behaviour and a dedicated string type the default, so old notebooks need a migration pass.",
          res=[("cs231n", "Python Numpy Tutorial (with Jupyter and Colab)", "A short, course-grade start on Python, NumPy arrays and broadcasting", "https://cs231n.github.io/python-numpy-tutorial/"),
               ("made-with-ml", "Toolkit · Python, NumPy and Pandas lessons", "The same tools taught inside an end-to-end ML project")]),
    # T1 · MLOps
    topic(id="mlops", dom="x", group="ops", name="MLOps: tracking, registry & CI/CD", tier="working",
          q="How does a trained model become a versioned, tested, redeployable artifact instead of a notebook?",
          know="You can log runs and parameters, register a model version with its data version, automate retraining and deployment in a pipeline, and say what MLOps level 0, 1 and 2 mean for a team.",
          pre=["generalise"], core=["hidden-debt-2015", "mlops-def-2022", "mlops-interview-2022"], more=["mldeploy-challenges-2020"],
          now="One tool now spans classic models and LLM apps: MLflow 3 (9 June 2025) added generative-AI tracing, evaluation and a prompt registry next to experiment tracking and the model registry.",
          res=[("cmu-mlip", "The whole course · from a model to a product in production", "The production-engineering course behind the Kästner book"),
               ("made-with-ml", "Model · Tracking; Reproducibility · Versioning; Production · CI/CD workflows", "Experiment tracking, versioning and CI/CD built into one project"),
               ("coursera-mlops-spec", "The whole specialization", "The DeepLearning.AI course on machine learning in production"),
               ("huyen-dmls", "Ch. 10 · Infrastructure and Tooling for MLOps", "What the platform under a model team has to provide"),
               ("kaestner", "Ch. 11 Automating the Pipeline · Ch. 24 Versioning, Provenance, and Reproducibility", "Pipelines and versioning from a software-engineering view", "https://mlip-cmu.github.io/book/"),
               ("chen-reliableml", "The whole book", "Reliability practice for models in production, from Google SRE and ML authors"),
               ("mlops-zoomcamp", "Modules 2–4 · experiment tracking, model registry, orchestration and deployment", "Free, project-based, with the tools wired together"),
               ("rules-of-ml", "ML Phase I · Your First Pipeline", "Get the pipeline and its tests right before you tune the model")]),
    # T3 · Bias, fairness & responsible AI
    topic(id="fairness", dom="x", group="gov", name="Bias, fairness & responsible AI", tier="working",
          q="Does the model treat groups of people differently, and how would you find out?",
          know="You can name the main sources of bias in data, compute demographic parity and equality of opportunity on a held-out set, pick a mitigation, and write a model card that states the gaps.",
          pre=["generalise"], core=["eqopp-2016", "modelcards-2018", "llmbias-2023"], more=["datasheets-2018", "fairsurvey-2019", "tokenizer-fairness-2023"],
          now="Bias checks are becoming a legal duty: Article 10 of the EU AI Act requires providers of high-risk systems to examine training, validation and test data for possible biases and to take measures to detect, prevent and mitigate them.",
          res=[("princeton-cos-534", "The whole course", "A graduate course on fairness in machine learning"),
               ("kaestner", "Ch. 26 · Fairness", "Fairness as an engineering requirement on a product", "https://mlip-cmu.github.io/book/"),
               ("google-mlcc", "Fairness module · types of bias, demographic parity, equality of opportunity, counterfactual fairness", "A 110-minute module with a programming exercise", "https://developers.google.com/machine-learning/crash-course/fairness")]),

    # T4 · Adversarial ML
    topic(id="advml", dom="x", group="safe", name="Adversarial ML: poison, evade, steal", tier="working",
          q="How can an attacker change a model's training data, inputs or weights to make it fail, leak or be copied?",
          know="You can tell evasion, poisoning, privacy and extraction attacks apart, craft an FGSM example, explain why adversarial training helps, and map a threat to a MITRE ATLAS technique.",
          pre=["dlarchs"], core=["intriguing-2013", "fgsm-2014", "steal-api-2016"], more=["madry-2017", "membership-2016", "badnets-2017", "webpoison-2023", "steal-prodlm-2024", "carlini-extract-2021"],
          now="Attacks now target production models and web-scale data: Carlini et al. (2024) recovered the embedding projection layer of OpenAI's Ada and Babbage models through the public API for under $20, and NIST AI 100-2 E2025 (March 2025) gives the shared taxonomy of poisoning, evasion, privacy and misuse attacks.",
          res=[("tum-robustml", "Attacks on neural networks · defenses · certification · robustness of LLMs", "A course on adversarial perturbations and how to defend against them"),
               ("kaestner", "Ch. 28 · Security and Privacy", "Threat-modelling an ML product", "https://mlip-cmu.github.io/book/"),
               ("mitre-atlas", "The whole knowledge base · adversary tactics and techniques against AI systems", "Name the attack in a shared vocabulary before you defend against it")]),
    # T5 · Capacity for inference
    topic(id="capacity", dom="llm", stage="inf", name="GPU capacity, autoscaling & cold starts", tier="working",
          q="How many GPUs do you need, how fast can you add more, and what happens to the first request after scale-up?",
          know="You can size replicas from load and per-replica throughput, cut cold-start time (weights cached near the GPU, snapshots), choose scale-to-zero or warm pools, and plan capacity across clouds and preemptible GPUs.",
          pre=["serve"], core=["serverlessllm-2024", "llumnix-2024"], more=["spotserve-2023", "alpaserve-2023", "distserve-2024"],
          now="Cold starts are a design input now: ServerlessLLM (2024) keeps checkpoints in multi-tier storage on the GPU server and live-migrates inference to cut startup latency, and Kubernetes-native stacks such as llm-d run vLLM and SGLang across a cluster with autoscaling.",
          res=[("cmu-15-442", "LLM training and serving case studies", "Serving systems as they run in practice"),
               ("inferenceeng", "Ch. 7 · Production: autoscaling, cold starts, scale to zero, multi-cloud capacity, GPU procurement", "The one book chapter on running inference capacity", "https://www.baseten.co/inference-engineering/"),
               ("kaestner", "Ch. 12 · Scaling the System", "Distributed-systems basics for ML services", "https://mlip-cmu.github.io/book/"),
               ("serving", "NVIDIA Dynamo and vLLM docs", "The engines you autoscale")]),
]

PAPERS = [
    # pydata
    ("numpy-2020", "pydata", "core", "Array Programming with NumPy", "Charles R. Harris et al.", 2020, 6, "2006.10256",
     "The array model that every ML library inherits: strided views, broadcasting and vectorised operations."),
    ("sklearn-2012", "pydata", "core", "Scikit-learn: Machine Learning in Python", "Fabian Pedregosa et al.", 2012, 1, "1201.0490",
     "The fit/predict interface that classic ML in Python still uses."),
    ("sklearn-api-2013", "pydata", "more", "API design for machine learning software: experiences from the scikit-learn project", "Lars Buitinck et al.", 2013, 9, "1309.0238",
     "Why estimators, transformers and pipelines are shaped the way they are."),
    ("pytorch-2019", "pydata", "more", "PyTorch: An Imperative Style, High-Performance Deep Learning Library", "Adam Paszke et al.", 2019, 12, "1912.01703",
     "Eager tensors that feel like NumPy: the design that made PyTorch the default."),
    # mlops
    ("mlops-def-2022", "mlops", "core", "Machine Learning Operations (MLOps): Overview, Definition, and Architecture", "Dominik Kreuzberger et al.", 2022, 5, "2205.02302",
     "A literature review, tool review and expert interviews boiled down to MLOps principles, components, roles and one architecture."),
    ("mlops-interview-2022", "mlops", "core", "Operationalizing Machine Learning: An Interview Study", "Shreya Shankar et al.", 2022, 9, "2209.09125",
     "Interviews with 18 ML engineers: velocity, validation and versioning decide whether a deployment succeeds."),
    ("mldeploy-challenges-2020", "mlops", "more", "Challenges in Deploying Machine Learning: a Survey of Case Studies", "Andrei Paleyes et al.", 2020, 11, "2011.09926",
     "Where deployments fail, stage by stage, from published case studies."),
    # fairness
    ("eqopp-2016", "fairness", "core", "Equality of Opportunity in Supervised Learning", "Moritz Hardt et al.", 2016, 10, "1610.02413",
     "A fairness criterion you can check and enforce after training by adjusting thresholds per group."),
    ("modelcards-2018", "fairness", "core", "Model Cards for Model Reporting", "Margaret Mitchell et al.", 2018, 10, "1810.03993",
     "The short document that reports a model's performance across groups and its intended use."),
    ("datasheets-2018", "fairness", "more", "Datasheets for Datasets", "Timnit Gebru et al.", 2018, 3, "1803.09010",
     "Questions every dataset should answer about how it was collected and what it should not be used for."),
    ("fairsurvey-2019", "fairness", "more", "A Survey on Bias and Fairness in Machine Learning", "Ninareh Mehrabi et al.", 2019, 8, "1908.09635",
     "A catalogue of bias types and fairness definitions in one place."),
    ("llmbias-2023", "fairness", "core", "Bias and Fairness in Large Language Models: A Survey", "Isabel O. Gallegos et al.", 2023, 9, "2309.00770",
     "Taxonomies of bias metrics, datasets and mitigations for language models."),
    # adversarial ML
    ("intriguing-2013", "advml", "core", "Intriguing properties of neural networks", "Christian Szegedy et al.", 2013, 12, "1312.6199",
     "The paper that found adversarial examples: tiny input changes that flip a network's answer."),
    ("fgsm-2014", "advml", "core", "Explaining and Harnessing Adversarial Examples", "Ian J. Goodfellow et al.", 2014, 12, "1412.6572",
     "FGSM, the one-step attack, and the linearity argument for why adversarial examples exist."),
    ("madry-2017", "advml", "more", "Towards Deep Learning Models Resistant to Adversarial Attacks", "Aleksander Madry et al.", 2017, 6, "1706.06083",
     "Adversarial training with PGD as a min-max problem: the baseline defence."),
    ("steal-api-2016", "advml", "core", "Stealing Machine Learning Models via Prediction APIs", "Florian Tramèr et al.", 2016, 9, "1609.02943",
     "Model extraction through a public prediction API."),
    ("membership-2016", "advml", "more", "Membership Inference Attacks against Machine Learning Models", "Reza Shokri et al.", 2016, 10, "1610.05820",
     "Telling whether a record was in the training set from the model's outputs."),
    ("badnets-2017", "advml", "more", "BadNets: Identifying Vulnerabilities in the Machine Learning Model Supply Chain", "Tianyu Gu et al.", 2017, 8, "1708.06733",
     "Backdoors planted through training data or an outsourced model."),
    ("webpoison-2023", "advml", "more", "Poisoning Web-Scale Training Datasets is Practical", "Nicholas Carlini et al.", 2023, 2, "2302.10149",
     "Split-view and frontrunning poisoning: 0.01% of LAION-400M or COYO-700M could have been poisoned for $60."),
    ("steal-prodlm-2024", "advml", "more", "Stealing Part of a Production Language Model", "Nicholas Carlini et al.", 2024, 3, "2403.06634",
     "Recovers the embedding projection layer of black-box production LLMs through ordinary API access."),
    # capacity
    ("serverlessllm-2024", "capacity", "core", "ServerlessLLM: Low-Latency Serverless Inference for Large Language Models", "Yao Fu et al.", 2024, 1, "2401.14351",
     "Fast multi-tier checkpoint loading, live migration and startup-aware scheduling against LLM cold starts."),
    ("llumnix-2024", "capacity", "core", "Llumnix: Dynamic Scheduling for Large Language Model Serving", "Biao Sun et al.", 2024, 6, "2406.03243",
     "Rescheduling requests across model instances at runtime to cut queuing delay and tail latency."),
    ("spotserve-2023", "capacity", "more", "SpotServe: Serving Generative Large Language Models on Preemptible Instances", "Xupeng Miao et al.", 2023, 11, "2311.15566",
     "Serving on cheap preemptible GPUs by adapting parallelism as instances come and go."),
    ("alpaserve-2023", "capacity", "more", "AlpaServe: Statistical Multiplexing with Model Parallelism for Deep Learning Serving", "Zhuohan Li et al.", 2023, 2, "2302.11665",
     "Placing many models across a cluster so bursty load shares the same GPUs."),
]

BOOKS = [
    B("mckinney-pyda", "ml", "ml", "Python for Data Analysis, 3rd edition", "Wes McKinney", "O'Reilly, 2022 (open-access online edition)",
      "https://wesmckinney.com/book/",
      "The pandas author's book: NumPy basics, pandas, loading and storing data in many file formats, cleaning, joining, grouping and time series.",
      "Ch. 4–8 and 10 cover most daily work; Ch. 6 is the one on file formats.",
      [("pydata", "Ch. 4 NumPy Basics · Ch. 5 Getting Started with pandas · Ch. 6 Data Loading, Storage, and File Formats · Ch. 7 Data Cleaning", "The data work that comes before any model")],
      level=1, free=True, new=True, name="McKinney · Python for Data Analysis"),
    B("vanderplas-pdsh", "ml", "ml", "Python Data Science Handbook", "Jake VanderPlas", "O'Reilly, 2016 (full text free online)",
      "https://jakevdp.github.io/PythonDataScienceHandbook/",
      "IPython, NumPy, pandas, Matplotlib and scikit-learn, each taught as runnable notebooks.",
      "Ch. 2 (NumPy) and Ch. 3 (pandas) first.",
      [("pydata", "Ch. 2 Introduction to NumPy · Ch. 3 Data Manipulation with Pandas", "Broadcasting, fancy indexing and DataFrames with worked notebooks")],
      level=1, free=True, new=True, name="VanderPlas · Python Data Science Handbook"),
    B("fairmlbook", "safety", "x", "Fairness and Machine Learning: Limitations and Opportunities", "Solon Barocas, Moritz Hardt & Arvind Narayanan", "MIT Press, 2023 (free PDF)",
      "https://fairmlbook.org/",
      "The standard textbook on fairness in ML: when automated decisions are legitimate, the statistical fairness criteria, causality, and how bias enters data.",
      "Ch. 3 (Classification) for the fairness criteria, then Ch. 5 (Causality) and Ch. 9 (Datasets).",
      [("fairness", "Ch. 2 legitimacy · Ch. 3 classification criteria · Ch. 5 causality · Ch. 7 testing discrimination · Ch. 9 datasets", "The reference the other fairness material cites")],
      level=2, free=True, new=True, name="Barocas, Hardt & Narayanan · Fair ML"),
    B("varshney-tml", "safety", "x", "Trustworthy Machine Learning", "Kush R. Varshney", "Independently published, 2022 (free online)",
      "http://www.trustworthymachinelearning.com/",
      "A practitioner's book on reliability and trust: distribution shift, fairness, adversarial robustness, interpretability and transparency, with fictionalised industry cases.",
      "Read Part 4 (Reliability) and Part 5 (Interaction) for the engineering material.",
      [("fairness", "Ch. 10 · Fairness", "Fairness metrics and mitigations next to the rest of trustworthiness"),
       ("advml", "Ch. 11 · Adversarial Robustness", "Evasion and poisoning in the same frame as distribution shift")],
      level=2, free=True, new=True, name="Varshney · Trustworthy ML"),
    B("joseph-advml", "safety", "x", "Adversarial Machine Learning", "Anthony D. Joseph, Blaine Nelson, Benjamin I. P. Rubinstein & J. D. Tygar", "Cambridge University Press, 2019",
      "https://doi.org/10.1017/9781107338548",
      "A textbook on machine learning under attack: poisoning that manipulates statistical inference, near-optimal evasion of classifiers, privacy-preserving mechanisms, and case studies on spam and network security.",
      "Read the poisoning and evasion chapters; they give the vocabulary the newer attack papers reuse.",
      [("advml", "The whole book · poisoning, evasion and privacy attacks on learners", "The academic foundation under today's attack taxonomies")],
      level=3, new=True, name="Joseph et al. · Adversarial ML"),
]

GUIDES = [
    # pydata
    G("numpy-beginners", "open", "fund", "NumPy: the absolute basics", "NumPy docs · NumPy: the absolute basics for beginners", "NumPy developers", "living docs",
      "https://numpy.org/doc/stable/user/absolute_beginners.html",
      "The official first page on arrays: creating, indexing, reshaping, broadcasting and basic maths.",
      "Work through it once with a notebook open.",
      [("pydata", "The whole page · arrays, indexing, broadcasting", "The array vocabulary every ML library uses")], level=1, new=True),
    G("pandas-10min", "open", "fund", "10 minutes to pandas", "pandas docs · 10 minutes to pandas", "pandas developers", "living docs",
      "https://pandas.pydata.org/docs/user_guide/10min.html",
      "A fast tour of Series and DataFrame: selection, missing data, grouping, merging, reshaping and file input and output.",
      "Type every cell; then read the Copy-on-Write page in the same user guide.",
      [("pydata", "The whole page · selection, missing data, merge, group by, I/O", "Daily DataFrame work in one sitting")], level=1, new=True),
    G("rougier-py2np", "open", "fund", "From Python to Numpy", "Nicolas P. Rougier · From Python to Numpy", "Nicolas P. Rougier", "May 2017",
      "https://www.labri.fr/perso/nrougier/from-python-to-numpy/",
      "An open book on vectorisation: how to turn Python loops into array code, with worked problems from simulations and games.",
      "The chapters on code vectorisation and problem vectorisation.",
      [("pydata", "Code vectorization · problem vectorization", "Thinking in arrays instead of loops")], level=2, new=True),
    G("sci-py-lectures", "open", "fund", "Scientific Python Lectures", "Scientific Python Lectures", "Scientific Python community", "living docs",
      "https://lectures.scientific-python.org/",
      "Community lecture notes on the scientific Python stack: the language, NumPy, Matplotlib, SciPy, then scikit-learn and scikit-image.",
      "Part 1 (getting started) is enough before ML; the rest is reference.",
      [("pydata", "Getting started · The Python language · NumPy · Matplotlib", "One document for the whole numerical stack")], level=1, new=True),
    # mlops
    G("google-mlops-cd", "essay", "prac", "MLOps: CD and automation pipelines", "Google Cloud · MLOps: Continuous delivery and automation pipelines in machine learning", "Google Cloud Architecture Center", "living doc",
      "https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning",
      "Three MLOps maturity levels: level 0 is a manual process, then an automated training pipeline, then automated ML and CI/CD pipelines.",
      "The three level diagrams; place your own team on one.",
      [("mlops", "MLOps level 0, 1 and 2", "A shared scale for how automated a team's ML delivery is")], level=2, new=True),
    G("mlflow-docs", "open", "build", "MLflow docs", "MLflow documentation", "MLflow maintainers", "living docs",
      "https://mlflow.org/docs/latest/",
      "Open-source docs for experiment tracking, model packaging, the model registry and deployment, plus tracing and evaluation for LLM apps.",
      "The tracking quickstart, then the model registry page.",
      [("mlops", "Experiment tracking · Model Registry & deployment", "The most common open tool for runs and model versions")], level=2, new=True),
    G("dvc-docs", "open", "build", "DVC docs", "DVC · Data Version Control documentation", "Iterative / DVC team", "living docs",
      "https://dvc.org/doc",
      "Git-style versioning for datasets and models, plus data pipelines and experiment tracking.",
      "The get-started guide on data versioning, then pipelines.",
      [("mlops", "Data versioning · pipelines", "Versioning the data that a model version depends on")], level=2, new=True),
    # fairness
    G("fairlearn", "open", "safety", "Fairlearn", "Fairlearn · open-source fairness toolkit", "Fairlearn community", "living docs",
      "https://fairlearn.org/",
      "A Python toolkit and guides to assess and mitigate fairness problems in ML models.",
      "The user guide on assessment first, then one mitigation algorithm.",
      [("fairness", "User guide · assessment and mitigation", "Fairness metrics you can run on your own model")], level=2, new=True),
    G("aif360", "open", "safety", "AI Fairness 360", "IBM / Trusted-AI · AI Fairness 360 (AIF360)", "Trusted-AI (LF AI & Data)", "living repo",
      "https://github.com/Trusted-AI/AIF360",
      "Fairness metrics for datasets and models, explanations of the metrics, and algorithms to reduce bias in data and models.",
      "The tutorials folder; compare one pre-processing and one post-processing method.",
      [("fairness", "Metrics and bias-mitigation algorithms", "A second toolkit with many mitigation methods")], level=2, new=True),
    # adversarial ML
    G("nist-aml-2025", "essay", "prac", "NIST AI 100-2 E2025", "NIST AI 100-2 E2025 · Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations", "NIST", "March 2025",
      "https://csrc.nist.gov/pubs/ai/100/2/e2025/final",
      "NIST's taxonomy and terminology of attacks on machine learning and their mitigations, covering data poisoning, evasion, privacy breaches and abuse of large language models.",
      "The taxonomy figures and the terminology section.",
      [("advml", "The whole report · attack taxonomy and mitigations", "The shared vocabulary for security reviews of ML systems"),
       ("inject", "The sections on attacks against LLMs and chatbots", "Where prompt injection sits among other AI attacks")], level=2, new=True),
    G("advml-tutorial", "open", "safety", "Adversarial Robustness: Theory and Practice", "Zico Kolter & Aleksander Madry · Adversarial Robustness - Theory and Practice", "Zico Kolter and Aleksander Madry", "NeurIPS 2018 tutorial",
      "https://adversarial-ml-tutorial.org/",
      "Draft notes with code that accompany the NeurIPS 2018 tutorial by Kolter and Madry on adversarial examples and robust training.",
      "Chapters 1–5 in order.",
      [("advml", "Chapters 1–5 · adversarial examples and robust training", "Build the attacks yourself in code")], level=3, new=True),
    G("ibm-art", "open", "safety", "Adversarial Robustness Toolbox", "Trusted-AI · Adversarial Robustness Toolbox (ART)", "Trusted-AI (LF AI & Data)", "living repo",
      "https://github.com/Trusted-AI/adversarial-robustness-toolbox",
      "A Python library of attacks and defences for evasion, poisoning, extraction and inference threats.",
      "Run one evasion attack and one defence from the examples folder.",
      [("advml", "Attacks and defences for evasion, poisoning, extraction and inference", "Test your own model against known attacks")], level=2, new=True),
    # capacity
    G("modal-coldstart", "essay", "prac", "Modal · Cold start performance", "Modal docs · Cold start performance", "Modal", "living docs",
      "https://modal.com/docs/guide/cold-start",
      "What a cold start is on a serverless GPU platform and the techniques that shorten it, such as keeping containers warm and memory snapshots.",
      "The whole page, then the memory snapshots page it links to.",
      [("capacity", "What is a cold start · techniques to reduce it", "Concrete levers against first-request latency")], level=2, new=True),
    G("llm-d", "open", "build", "llm-d", "llm-d · Kubernetes-native distributed LLM inference", "llm-d project", "living docs",
      "https://llm-d.ai/",
      "An open-source, Kubernetes-native stack that runs vLLM, SGLang and other engines across a cluster, with guides for autoscaling an inference pool.",
      "The getting-started path, then the autoscaling guide.",
      [("capacity", "Well-lit paths · autoscale your inference pool", "Cluster-level serving with autoscaling, open source")], level=3, new=True),
    G("vllm-prodstack", "open", "build", "vLLM production stack", "vLLM · production-stack", "vLLM project", "living repo",
      "https://github.com/vllm-project/production-stack",
      "vLLM's reference system for cluster-wide deployment on Kubernetes.",
      "The deployment tutorials in order.",
      [("capacity", "Kubernetes deployment tutorials", "A reference cluster setup for vLLM")], level=3, new=True),
]

GUIDE_LENS = {
    "numpy-beginners": "foundations", "pandas-10min": "foundations", "rougier-py2np": "build", "sci-py-lectures": "foundations",
    "google-mlops-cd": "production", "mlflow-docs": "production", "dvc-docs": "production",
    "fairlearn": "production", "aif360": "production",
    "nist-aml-2025": "production", "advml-tutorial": "build", "ibm-art": "production",
    "modal-coldstart": "production", "llm-d": "production", "vllm-prodstack": "production",
}

TRIAD = {
    "pydata": ("math", "production", "NumPy arrays, pandas tables and file formats: the tools every later notebook assumes."),
    "mlops": ("philosophy", "production", "Experiment tracking, model registry, data versioning and CI/CD for models."),
    "fairness": ("philosophy", "systems", "Group fairness criteria, bias measurement and model cards before a model ships."),
    "advml": ("philosophy", "systems", "Evasion, poisoning, membership inference and model extraction, with the defences that hold."),
    "capacity": ("systems", "production", "Replica sizing, autoscaling, cold starts and GPU capacity across clouds."),
}

# Review T6 (order problems 1–6) and T2 (pydata as a start for classic ML)
PRE_SET = {
    "r-prompt": [],
    "asr": ["attention", "seqmodel"],
    "tts": ["attention", "genmodels"],
    "cost": ["models", "gateway"],
    "bandits": ["mlmath"],
    "inject": ["r-prompt", "apilayer"],
}
# Review T7 (judge before the first pipeline) and the "feeds" edges of T1–T5
PRE_ADD = {
    "rag": ["judge"], "agents": ["judge"],
    "linmodels": ["pydata"], "mlmodels": ["pydata"],
    "flywheels": ["mlops"],
    "governance": ["fairness"],
    "guard": ["advml"],
}
# Adapted, not applied: obs <- mlops, inject <- advml and cost <- capacity. Each would put the classical-ML,
# deep-learning or serving chain back in front of an app-builder topic, undoing review order fixes 4 and 6.

# Review T13: the thin vertical topics become electives (pick by industry)
TIER_SET = {t: "elective" for t in ("bizauto", "legalai", "eduai", "healthai", "workplaceai", "supportagents", "recsysllm")}

# Review T9–T12: merged topics. The absorbed topic definitions were removed from lib_apps_v7.py and every
# reference in src/ now points to the survivor; ALIASES keeps the old ids resolving.
ALIASES = {"avatars": "genmedia", "genworlds": "worldmodels", "agentecon": "simulations", "evolvingapps": "continual"}
MERGE = {
    "genmedia": dict(
        name="Image, video & avatar generation",
        know="You can compare models by blind-vote Elo and price per 1k images or per minute of video, run an open model in ComfyUI, add provenance (C2PA plus a watermark) to meet the EU rule, and explain how audio-driven portrait animation drives a talking avatar.",
        now_add="Real-time talking avatars combine streaming TTS with motion-field or Gaussian-splatting renderers (HeyGen, LivePortrait, EGSTalker) at sub-second latency; EU AI Act Article 50 mandates deepfake disclosure.",
        res_add=[("avatar-shelf", "LivePortrait repo", "Fast stitching and retargeting for portrait animation")]),
    "worldmodels": dict(
        name="World models, VLAs & playable worlds",
        q="How do models predict the physical world, act in it, and render worlds you can play?",
        know="You can contrast a VLA (tokens are actions) with a predictive world model used for planning, and contrast frame-by-frame neural game engines (GameNGen, Genie) with hybrid 3D-asset pipelines.",
        now_add="Interactive world models (Genie 2, Cosmos Interactive, World Labs) generate playable 3D scenes from a prompt or image; long-horizon spatial consistency and sub-50ms interactivity are the open engineering problems.",
        res_add=[("worlds-shelf", "DeepMind Genie 2 overview", "Action-controllable 3D foundation world models"),
                 ("audio3d-shelf", "TRELLIS & AudioCraft", "The hybrid 3D-asset + audio path shipping in games today")]),
    "simulations": dict(
        name="Multi-agent economies & simulations",
        q="Can populations of LLM agents simulate users and markets, and what must exist before agents transact for real?",
        know="You can ground agent personas in real interview data, run controlled counterfactuals, spot homogeneity bias and sycophancy in synthetic focus groups, and specify agent identity, delegated spending limits and payment protocols.",
        pre_add=["protocols", "governance"],
        now_add="Early standards for agentic payments and commerce (AP2, ACP, x402) and verifiable agent credentials are emerging; researchers warn that uncoordinated agent markets risk flash crashes, collusion and Sybil abuse.",
        res_add=[("agentprac", "MCP & A2A inter-agent protocols", "The discovery and messaging layer beneath agent economies"),
                 ("governance-shelf", "Accountability & delegated authority", "Who is liable when an autonomous agent signs a transaction")]),
    "continual": dict(
        name="Continual learning & self-evolving apps",
        q="How do models and the apps built on them keep learning after deployment without catastrophic forgetting?",
        know="You can explain test-time training, conditional memory modules and memory-driven self-evolving harnesses, and say when updating weights beats updating skills and prompts.",
        more_add=["dgm-2025", "genif-2025"],
        now_add="Self-evolving harnesses rewrite their own skills, tools and prompts from past trajectories, while generative-interface prototypes point toward apps synthesised per task and discarded afterward.",
        res_add=[("genuishelf", "AG-UI & MCP Apps", "Today's runtime bridge toward dynamic, agent-generated interfaces"),
                 ("cs329a", "Stanford CS329A · Self-improving agents", "Algorithms for agents that improve from experience")]),
}

SOURCE_ALIASES = {"cohort-mlzoomcamp": "cohort-llmzoomcamp"}

# Review "weak or outdated resources"
DROP_RES = {
    "r-prompt": ["fsdl"],          # Spring 2023 bootcamp; dair-promptguide covers prompting
    "rag": ["fsdl"],               # course-dlai-rag covers RAG
}
BACKGROUND = {
    "roboticsapps": ["thrun-probrob", "lynch-park", "gatech-cs6476"],
    "simulations": ["nisan-agt"],  # game-theory textbook was floor padding for agentic commerce
    "bizauto": ["prediction-machines", "agrawal-power"],
    "healthai": ["topol-deep-medicine"],
    "legalai": ["ashley-legal", "susskind-lawyers"],
    "asr": ["yu-deng-asr", "oxford-deepnlp", "ntu-dlhlp"],
    "tts": ["ntu-dlhlp"],
}

# Review T8: a start path for people who build applications on top of models
APP_PATH = [
    ("How AI apps work", "huyen-aie"), ("Prompting", "dair-promptguide"), ("Retrieval", "course-dlai-rag"),
    ("Evaluation", "evalsbook"), ("Agents", "agentbook"),
]

# Book dependency edges for the new books: (read first, read next, why)
BOOK_DEPS = [
    ("vanderplas-pdsh", "mckinney-pyda", "Notebook-first NumPy and pandas before the pandas author's fuller reference"),
    ("mckinney-pyda", "islr", "Load and clean data in Python before the statistics book's labs"),
    ("islr", "fairmlbook", "Classifiers and error rates before fairness criteria defined on them"),
    ("fairmlbook", "varshney-tml", "Fairness in depth before the wider trustworthiness view"),
    ("islr", "joseph-advml", "Classifiers before attacks on them"),
]

# Extra placements of existing sources on existing topics
RES_ADD = {
    "roboticsapps": [("lerobot-repo", "README · models, datasets and tools for real-world robotics in PyTorch", "The open stack for training a policy on a real robot")],
}
