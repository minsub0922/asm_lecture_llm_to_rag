# From LLMs to RAG and Beyond — 3-Hour Lecture (2026 Edition)

## Overview

This repository contains a comprehensive 3-hour lecture on the evolution of language models and retrieval-augmented generation (RAG) systems. Rather than simply celebrating larger models, this lecture centers on a single core insight:

**AI evolved not only through bigger models, but through better ways of connecting the right context.**

We trace this journey from early transformer-based LLMs through frontier models, multimodal systems, vector search, RAG architectures, structured context approaches like GraphRAG, and emerging patterns like Corrective RAG (CAG) and LLM Wiki. Each stage reveals how progress hinges on solving the context-connection problem in more sophisticated ways.

## Target Audience

- Machine learning practitioners and engineers interested in production LLM systems
- Data engineers building search and retrieval infrastructure
- Product teams evaluating LLM-based features
- Researchers exploring RAG and knowledge integration techniques
- Students with Python experience who want to understand modern AI architecture

**Prerequisites:** Basic familiarity with Python, machine learning concepts, and transformer models. No prior RAG experience required.

## Repository Structure

```
lecture-llm-to-rag-2026/
├── README.md                          # This file
├── slides/
│   ├── lecture_outline.md             # Detailed slide deck outline with timing
│   ├── speaker_notes.md               # Presenter notes and talking points
│   └── references.md                  # Academic papers, blogs, and key sources
├── notebooks/
│   ├── 01_llm_evolution.ipynb         # Early LLMs → Frontier models
│   ├── 02_embeddings_vectors.ipynb    # Embeddings and vector search fundamentals
│   ├── 03_naive_rag.ipynb             # Basic RAG implementation
│   ├── 04_better_rag.ipynb            # Advanced RAG patterns and failure modes
│   ├── 05_graphrag_example.ipynb      # Structured context and graph-based retrieval
│   └── 06_rag_comparison.ipynb        # CAG, LLM Wiki, and emerging patterns
├── docs/
│   ├── live_demo_plan.md              # Demo execution checklist and timing
│   ├── troubleshooting.md             # Common issues and fixes
│   └── freshness_guardrails.md        # Fact-checking and staying current
├── data/                              # Sample datasets for notebooks
├── assets/                            # Images and visualizations
├── outputs/                           # Generated results from demos
└── src/                               # Utility code shared across notebooks
```

## Prerequisites & Setup

### System Requirements
- Python 3.8 or higher
- pip or conda package manager
- 4GB RAM minimum (8GB recommended)
- GPU optional but helpful for demos

### Installation

1. **Clone and navigate:**
   ```bash
   cd lecture-llm-to-rag-2026
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Key Dependencies

- `langchain` — LLM orchestration and RAG pipelines
- `openai` — GPT-4 access (for demos; fallback implementations included)
- `sentence-transformers` — Embedding models (offline, no API key needed)
- `faiss-cpu` or `faiss-gpu` — Vector similarity search
- `chromadb` — Vector database (simple, lightweight)
- `pandas`, `numpy` — Data manipulation
- `jupyter`, `ipython` — Interactive notebooks
- `matplotlib`, `seaborn` — Visualization

All demos are designed to work without proprietary API keys by default. Optional: Set `OPENAI_API_KEY` for live GPT-4 demos.

## Quick Start

### Running a Single Notebook

```bash
jupyter notebook notebooks/03_naive_rag.ipynb
```

### Running All Demos in Sequence

1. Start Jupyter server:
   ```bash
   jupyter notebook
   ```

2. Open notebooks in order: `01_llm_evolution.ipynb` → `06_rag_comparison.ipynb`

3. Each notebook takes 5–15 minutes to run completely.

### Using Google Colab

Each notebook includes a "Open in Colab" badge at the top. Click to run in the cloud without local setup.

## Lecture Flow & Timing

The 3-hour lecture follows this structure (180 minutes total):

| Part | Topic | Duration | Format |
|------|-------|----------|--------|
| 0 | Opening: Context vs. Model Size | 10 min | Slides + discussion |
| 1 | Early LLMs → Frontier Models | 25 min | Slides + mini-demo (01_llm_evolution.ipynb) |
| 2 | Multimodal AI & Productization | 15 min | Slides + examples |
| 3 | Why Retrieval Exists | 20 min | Slides + demo (02_embeddings_vectors.ipynb) |
| 4 | RAG: From Naive to Better | 30 min | Slides + 2 demos (03, 04_rag.ipynb) |
| 5 | Structured Context (Graphs) | 20 min | Slides + demo (05_graphrag_example.ipynb) |
| 6 | Emerging Patterns & Trends | 20 min | Slides + comparison (06_rag_comparison.ipynb) |
| 7 | Closing: Judgment & Takeaways | 10 min | Slides + Q&A |

**Note on timing:** Actual lecture pacing depends on audience engagement. Build in 5-minute buffers between demos for technical setup.

## How to Run the Demos

### Before the Lecture (Preparation)

1. Run each notebook front-to-back the day before to catch issues.
2. Check `docs/live_demo_plan.md` for pre-demo checklist.
3. Ensure internet connection for model downloads on first run.

### During the Lecture

1. Open Jupyter or use a presentation clicker to advance cells.
2. Follow the **speaker notes** (`slides/speaker_notes.md`) for each demo transition.
3. If a demo hangs or fails, refer to `docs/troubleshooting.md` and use the **fallback plan** in `docs/live_demo_plan.md`.

### Key Demo Moments

- **Embedding visualization** (02_embeddings_vectors): Show how semantic similarity works visually.
- **RAG failure case** (04_better_rag): Highlight why naive RAG breaks on ambiguous queries.
- **Graph-based retrieval** (05_graphrag_example): Demonstrate structured vs. flat context.
- **System comparison** (06_rag_comparison): Side-by-side output quality comparison.

## Key Dependencies Overview

| Package | Purpose | Offline? |
|---------|---------|----------|
| `langchain` | RAG framework & LLM chains | ✓ (with local models) |
| `sentence-transformers` | Open embeddings | ✓ |
| `faiss-cpu` | Vector search | ✓ |
| `chromadb` | Lightweight vector DB | ✓ |
| `openai` | GPT-4 API (optional) | ✗ |
| `transformers` | Hugging Face models | ✓ |
| `jupyter` | Notebook environment | ✓ |

For offline mode: Use `sentence-transformers` for embeddings and `faiss` for search. Demos fall back to local LLMs automatically if no API key is present.

## Learning Outcomes

After this lecture, attendees should be able to:

1. **Explain** the core problem RAG solves and why it matters in production.
2. **Distinguish** between naive RAG, better RAG, GraphRAG, and CAG—and know when each applies.
3. **Implement** a working RAG pipeline from scratch using LangChain and open-source models.
4. **Debug** common RAG failure modes (ambiguous queries, irrelevant retrieval, hallucination).
5. **Evaluate** RAG systems using metrics and qualitative analysis.
6. **Architect** retrieval-augmented systems for real-world use cases.

## Additional Resources

- **Lecture outline:** See `slides/lecture_outline.md`
- **Speaker notes:** See `slides/speaker_notes.md`
- **References & papers:** See `slides/references.md`
- **Demo checklist:** See `docs/live_demo_plan.md`
- **Troubleshooting:** See `docs/troubleshooting.md`
- **Keeping content fresh:** See `docs/freshness_guardrails.md`

## License

This lecture and all accompanying materials are provided for educational use only. Code examples are released under the MIT License. Use freely in educational settings; credit the author when sharing.

## Contributing & Updates

To report errors, suggest improvements, or contribute to future editions:

1. Open an issue describing the problem or enhancement.
2. For content updates, reference `docs/freshness_guardrails.md` to ensure accuracy.
3. Submit a pull request with changes.

---

**Edition:** 2026 (Q1)  
**Last updated:** 2026-04-13  
**Instructor contact:** [Your name/email here]
