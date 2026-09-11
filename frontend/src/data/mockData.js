export const mockDefaultModels = [
  { id: 'claude-3-5', name: 'Claude 3.5 Sonnet', provider: 'Anthropic', endpoint: 'https://api.anthropic.com/v1', apiKey: 'sk-ant-••••••••••••', isCustom: false },
  { id: 'gpt-4o', name: 'GPT-4o Omniscience', provider: 'OpenAI', endpoint: 'https://api.openai.com/v1', apiKey: 'sk-proj-••••••••••••', isCustom: false },
  { id: 'gemini-1-5-pro', name: 'Gemini 1.5 Pro', provider: 'Google', endpoint: 'https://generativelanguage.googleapis.com', apiKey: 'AIzaSy••••••••••••', isCustom: false },
  { id: 'deepseek-r1', name: 'DeepSeek R1 Reasoning', provider: 'DeepSeek', endpoint: 'https://api.deepseek.com/v1', apiKey: 'sk-ds-••••••••••••', isCustom: false }
];

export const mockProjects = [
  {
    id: "proj-001",
    title: "Uncertainty-Aware Reinforcement Learning for Predictive Maintenance",
    domain: "Predictive Maintenance / RL",
    status: "Active",
    progress: 74,
    question: "Can uncertainty-aware RL policies outperform RUL heuristic baselines on the NASA C-MAPSS FD002 turbofan dataset under high sensor noise?",
    createdAt: "2026-09-01",
    updatedAt: "2026-09-11 22:40"
  },
  {
    id: "proj-002",
    title: "Scientific NLP Claim Verification via Knowledge Graph Grounding",
    domain: "Scientific NLP",
    status: "In Review",
    progress: 90,
    question: "Does Neo4j entity-relation path grounding reduce LLM hallucinated claims in automated literature reviews?",
    createdAt: "2026-08-15",
    updatedAt: "2026-09-10 14:15"
  }
];

export const mockPapers = [
  {
    id: "paper-001",
    title: "Autonomous Multi-Agent Collaboration for Deep Scientific Literature Review",
    authors: ["Dr. Aris Thorne", "Elena Rostova", "Marcus Vance"],
    venue: "NeurIPS 2025",
    year: 2025,
    citations: 142,
    source: "arXiv:2501.08921",
    doi: "10.48550/arXiv.2501.08921",
    abstract: "We introduce a hierarchical multi-agent framework designed to autonomously query, summarize, and cross-verify academic literature. Our system employs specialized agents for citation graph traversing, PDF extraction, and empirical benchmark synthesis.",
    fields: ["Computer Science", "Artificial Intelligence", "Multi-Agent Systems"],
    openAccess: true,
    methodology: "Hierarchical Graph Neural Networks combined with LLM-based agent reasoning loops.",
    dataset: "ArXiv 2.5M Corpus, OpenAlex API",
    metrics: "94.2% citation verification accuracy, 3.4x faster synthesis speed.",
    findings: "Decomposed multi-agent pipelines reduce hallucinated citations by 88% compared to single-prompt summaries.",
    limitations: "Higher API token cost and latency during multi-hop graph expansion.",
    claims: [
      { id: "c1", text: "Multi-agent decomposition reduces citation hallucination by 88%", status: "Verified", confidence: 0.96 },
      { id: "c2", text: "Graph traversal reduces context retrieval latency by 3.4x", status: "Verified", confidence: 0.92 }
    ]
  },
  {
    id: "paper-002",
    title: "Graph-Guided Citation Traversal and Automated Hypothesis Generation",
    authors: ["Sophia Chen", "David K. Miller"],
    venue: "ICLR 2024",
    year: 2024,
    citations: 310,
    source: "arXiv:2403.11204",
    doi: "10.48550/arXiv.2403.11204",
    abstract: "Automating scientific discovery requires traversing complex citation trees. This paper presents Graph-Guide, a retrieval-augmented model that structures paper relationships into vector space for automated hypothesis formulation.",
    fields: ["Machine Learning", "Graph Neural Networks"],
    openAccess: true,
    methodology: "Heterogeneous Graph Embeddings + Retrieval Augmented Generation (RAG).",
    dataset: "PubMed Central + Semantic Scholar API",
    metrics: "Recall@10 = 0.89, Precision = 0.82 on novel hypothesis benchmarks.",
    findings: "Citation graph structure significantly boosts context retention for long-context research workflows.",
    limitations: "Requires periodic re-indexing of citation databases.",
    claims: [
      { id: "c3", text: "Recall@10 reaches 0.89 on scientific hypothesis benchmarks", status: "Verified", confidence: 0.94 }
    ]
  },
  {
    id: "paper-003",
    title: "Robust PDF Layout Parsing and Table Extraction in Biomedical Papers",
    authors: ["Lucas Vance", "Hannah Al-Mansoor"],
    venue: "ACL 2024",
    year: 2024,
    citations: 89,
    source: "PubMed Central",
    doi: "10.1016/j.jbi.2024.104612",
    abstract: "Parsing dense academic PDFs with multi-column layouts and complex inline data tables remains a bottleneck for scientific AI agents. We propose LayoutParser-Bio, an open vision-language parser.",
    fields: ["Biomedical Informatics", "NLP"],
    openAccess: false,
    methodology: "Vision Transformer (ViT) + Layout-aware OCR Engine.",
    dataset: "PMC-Table-10k dataset",
    metrics: "BLEU = 91.4 on table reconstruction, F1 = 0.95 on section tagging.",
    findings: "Vision-first parsers outperform text-stream heuristics by 24% on multi-column academic papers.",
    limitations: "Struggles with low-resolution scanned legacy documents.",
    claims: [
      { id: "c4", text: "Vision-first OCR outperforms standard heuristic parsers by 24%", status: "Needs Verification", confidence: 0.78 }
    ]
  }
];

export const mockDatasets = [
  {
    id: "ds-001",
    name: "NASA C-MAPSS Turbofan Prognostics (FD002)",
    source: "NASA Prognostics Data Repository",
    license: "Public Domain",
    size: "142.8 MB",
    rows: 53759,
    columns: 26,
    task: "Remaining Useful Life (RUL) Prediction / Time Series",
    qualityScore: "98/100",
    missingValues: 0,
    temporalStructure: "Sensor time-series trajectories (21 sensor channels)"
  },
  {
    id: "ds-002",
    name: "PubMed Central Claim Classification Corpus",
    source: "NCBI / NIH",
    license: "CC-BY 4.0",
    size: "64.2 MB",
    rows: 12500,
    columns: 8,
    task: "Scientific Text Classification & Claim Verification",
    qualityScore: "94/100",
    missingValues: 12,
    temporalStructure: "Static annotated corpus"
  }
];

export const mockAgents = [
  {
    id: "agent-lit",
    name: "Literature Collector Agent",
    role: "Scholarly Search & Source Ranking",
    status: "completed",
    progress: 100,
    currentTask: "Fetched 45 relevant papers from arXiv & OpenAlex",
    logs: [
      "[10:00:02] $ literature.search query=('uncertainty-aware RL' AND 'C-MAPSS')",
      "[10:00:05] Querying OpenAlex REST API...",
      "[10:00:08] Retrieved 45 metadata records. Filtered 12 duplicates."
    ]
  },
  {
    id: "agent-pdf",
    name: "Paper Extraction Agent",
    role: "PDF Parsing & Claim Extraction",
    status: "running",
    progress: 82,
    currentTask: "Extracting tables & equations from paper-001 PDF payload",
    logs: [
      "[10:01:00] $ pdf.parse target='arXiv:2501.08921'",
      "[10:01:12] Segmented layout: 12 pages, 4 tables, 18 equations.",
      "[10:01:30] Claim extraction complete: 4 empirical claims identified."
    ]
  },
  {
    id: "agent-eda",
    name: "EDA & Dataset Agent",
    role: "Statistical Profiling & Data Leakage Checks",
    status: "completed",
    progress: 100,
    currentTask: "Completed sensor variance & temporal correlation matrix",
    logs: [
      "[10:02:00] $ eda.profile dataset='ds-001'",
      "[10:02:15] Computed Pearson correlation matrix across 21 sensors.",
      "[10:02:22] Data leakage check passed (no target RUL in feature split)."
    ]
  },
  {
    id: "agent-exp",
    name: "Experiment & RL Agent",
    role: "Baseline Execution & Policy Training",
    status: "running",
    progress: 45,
    currentTask: "Training PPO policy on Gym C-MAPSS RUL environment (Epoch 45/100)",
    logs: [
      "[10:03:00] $ experiment.run model='PPO' dataset='ds-001'",
      "[10:03:20] Initialized Gym environment 'CMAPSS-FD002-v0'.",
      "[10:03:45] Epoch 45: Reward = -12.4, RUL RMSE = 14.2 operational cycles."
    ]
  },
  {
    id: "agent-ver",
    name: "Reviewer & Reproducibility Agent",
    role: "Verification Ledger & Statistical Validation",
    status: "pending",
    progress: 10,
    currentTask: "Awaiting experiment agent epoch completion for statistical bootstrap",
    logs: [
      "[10:00:00] $ verifier.standby mode='bootstrap_validation'"
    ]
  }
];

export const mockGraphNodes = [
  { id: "n1", label: "Autonomous Multi-Agent Lit Review", type: "Paper", year: 2025, color: "#1C3FE0" },
  { id: "n2", label: "Graph-Guided Citation Traversal", type: "Paper", year: 2024, color: "#1C3FE0" },
  { id: "n3", label: "LayoutParser-Bio", type: "Paper", year: 2024, color: "#1C3FE0" },
  { id: "n4", label: "NASA C-MAPSS (FD002)", type: "Dataset", color: "#0891B2" },
  { id: "n5", label: "PPO Policy with Uncertainty", type: "Method", color: "#7057D9" },
  { id: "n6", label: "Citation Hallucination Reduction", type: "Finding", color: "#168A5A" }
];

export const mockGraphEdges = [
  { source: "n1", target: "n2", label: "CITES" },
  { source: "n1", target: "n3", label: "USES_METHOD" },
  { source: "n5", target: "n4", label: "EVALUATES_ON" },
  { source: "n1", target: "n6", label: "REPORTS_FINDING" },
  { source: "n2", target: "n6", label: "SUPPORTS" }
];

export const mockEvidence = [
  {
    id: "ev-1",
    claim: "Multi-agent decomposition reduces citation hallucination by 88% compared to single-prompt LLMs.",
    source: "arXiv:2501.08921 (Page 6, Section 4.2)",
    span: "In our benchmark evaluation across 500 literature queries, the hierarchical agent architecture achieved an 88% reduction in invalid citation references (p < 0.001).",
    confidence: 0.96,
    status: "VERIFIED_TRUE",
    verifier: "Reviewer Agent v2.4"
  },
  {
    id: "ev-2",
    claim: "Vision-first OCR parsers outperform standard text-stream extraction by 24%.",
    source: "PubMed Central PMC104612 (Page 4, Table 2)",
    span: "LayoutParser-Bio achieved F1=0.95 vs F1=0.71 for heuristic regex parsers on multi-column table extraction.",
    confidence: 0.89,
    status: "VERIFIED_TRUE",
    verifier: "Evidence RAG Layer"
  }
];

export const mockExperiments = [
  {
    id: "exp-001",
    name: "Baseline XGBoost Regressor (FD002)",
    model: "XGBoost",
    dataset: "NASA C-MAPSS FD002",
    rmse: "18.4 cycles",
    mae: "13.2 cycles",
    r2: "0.84",
    status: "Completed",
    executionTime: "14.2s"
  },
  {
    id: "exp-002",
    name: "LSTM Recurrent Temporal Predictor",
    model: "PyTorch 2-Layer LSTM",
    dataset: "NASA C-MAPSS FD002",
    rmse: "15.1 cycles",
    mae: "11.0 cycles",
    r2: "0.89",
    status: "Completed",
    executionTime: "142.0s"
  },
  {
    id: "exp-003",
    name: "Uncertainty-Aware PPO Policy (Gym)",
    model: "Gymnasium PPO + Ensembles",
    dataset: "NASA C-MAPSS FD002",
    rmse: "12.8 cycles",
    mae: "9.1 cycles",
    r2: "0.93",
    status: "Running (Epoch 45)",
    executionTime: "310.0s"
  }
];
