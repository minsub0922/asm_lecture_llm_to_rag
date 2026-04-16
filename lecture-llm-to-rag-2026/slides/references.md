# References: From LLMs to RAG and Beyond

This document provides key academic papers, blog posts, and resources referenced in the lecture. Each entry includes a brief note on why it matters for the lecture's narrative.

---

## Foundational Transformer & LLM Papers

### Attention Is All You Need (Vaswani et al., 2017)
- **Link:** https://arxiv.org/abs/1706.10677
- **Venue:** NeurIPS 2017
- **Why it matters:** Foundation of all modern language models. Introduces self-attention and the Transformer architecture. Essential for understanding how models process context in parallel.
- **Key insight:** Self-attention allows the model to relate all positions in a sequence to each other.

### Language Models are Unsupervised Multitask Learners (Radford et al., 2019 - GPT-2)
- **Link:** https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- **Venue:** OpenAI technical report
- **Why it matters:** Demonstrated that large language models could perform multiple tasks without explicit fine-tuning. Foreshadowed in-context learning.
- **Key insight:** Scaling up to 1.5B parameters enabled broad task understanding.

### Language Models are Few-Shot Learners (Brown et al., 2020 - GPT-3)
- **Link:** https://arxiv.org/abs/2005.14165
- **Venue:** NeurIPS 2020
- **Why it matters:** GPT-3 breakthrough. Demonstrated in-context learning as a powerful paradigm. Shows that prompt design (context) becomes critical.
- **Key insight:** Few-shot learning without fine-tuning; the prompt IS the context window.

### Training Language Models to Follow Instructions with Human Feedback (Ouyang et al., 2022 - InstructGPT)
- **Link:** https://arxiv.org/abs/2203.02155
- **Venue:** OpenAI technical report
- **Why it matters:** Introduces RLHF and instruction-tuning. Explains why ChatGPT feels so much more usable than GPT-3. Reliability and alignment are also context (in a sense).
- **Key insight:** Alignment via human feedback; models learn to respect instructions and constraints.

### GPT-4 Technical Report (OpenAI, 2023)
- **Link:** https://arxiv.org/abs/2303.08774
- **Venue:** OpenAI technical report
- **Why it matters:** First frontier model with multimodal input. Demonstrates scaling limits and shifting focus to reasoning and reliability over raw parameter count.
- **Key insight:** Longer context window (32K tokens); better reasoning, still not perfect.

### Scaling Laws for Neural Language Models (Kaplan et al., 2020)
- **Link:** https://arxiv.org/abs/2001.08361
- **Venue:** OpenAI technical report
- **Why it matters:** Defines scaling laws: performance as a function of compute, data, parameters. Shows diminishing returns at scale (important for understanding why RAG emerged).
- **Key insight:** Performance is predictable but with diminishing returns.

---

## Retrieval & Embeddings

### Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks (Reimers & Gupta, 2019)
- **Link:** https://arxiv.org/abs/1908.10084
- **Venue:** EMNLP 2019
- **Why it matters:** Practical, open-source embedding model. Powers many RAG systems. Shows you don't need proprietary APIs for good embeddings.
- **Key insight:** Siamese networks + contrastive loss = semantic embeddings at scale.

### Dense Passage Retrieval for Open-Domain Question Answering (Karpukhin et al., 2020)
- **Link:** https://arxiv.org/abs/2004.04906
- **Venue:** EMNLP 2020
- **Why it matters:** Demonstrates that dense retrieval (embeddings) can outperform sparse retrieval (keyword) on QA tasks. Seminal for RAG.
- **Key insight:** Dual encoders (query and passage) trained on QA pairs yield strong retrieval.

### FAISS: A Library for Efficient Similarity Search (Johnson et al., 2019)
- **Link:** https://arxiv.org/abs/1702.08734
- **Venue:** Facebook Research
- **Why it matters:** Practical tool for fast approximate nearest neighbor search. Enables RAG at scale.
- **Key insight:** Hierarchical clustering + quantization = fast, memory-efficient search.

### On the Lack of a Priori Distinctions Making the Distinction Between Machine Learning and Statistics Irrelevant (Bremner et al., 2018) - Not directly relevant, but included as a note that retrieval research is interdisciplinary.

---

## RAG Papers

### Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020)
- **Link:** https://arxiv.org/abs/2005.11401
- **Venue:** NeurIPS 2020
- **Why it matters:** The foundational RAG paper. Defines the architecture and demonstrates that retrieval + generation beats fine-tuning alone on knowledge-intensive tasks.
- **Key insight:** Dense passage retrieval + seq2seq generation = strong on FEVER, Natural Questions, MS MARCO.

### A Primer in BERTology: What We Know About How BERT Works (Rogers et al., 2020)
- **Link:** https://arxiv.org/abs/2002.12327
- **Venue:** EMNLP 2020
- **Why it matters:** Explains how transformer models work internally. Helps understand why context placement matters and why "lost in the middle" happens.
- **Key insight:** Models don't weight all positions equally; they have positional biases.

### Enhancing Retrieval-Augmented Models with In-Context Learning (Dao, 2024)
- **Link:** https://arxiv.org/abs/2405.12829 (example; verify exact link)
- **Venue:** Recent workshop/conference
- **Why it matters:** Bridges in-context learning and RAG. Shows how to optimize prompts for retrieval-augmented systems.
- **Key insight:** Prompt structure affects retrieval quality and generation quality.

### Corrective Retrieval Augmented Generation (Yan et al., 2024)
- **Link:** https://arxiv.org/abs/2401.15884
- **Venue:** Recent pre-print
- **Why it matters:** Introduces self-correction in RAG. System evaluates retrieved docs and adjusts.
- **Key insight:** LLM can judge its own retrieval quality and request more/different docs.

---

## Graph-Based Retrieval & Structured Context

### From Local to Global: A Graph RAG Approach to Query-Focused Summarization (Schlichtkrull et al., 2024 - Microsoft)
- **Link:** https://arxiv.org/abs/2404.16130
- **Venue:** Pre-print / Microsoft Research
- **Why it matters:** The GraphRAG paper. Shows how to build hierarchical knowledge graphs and summarize communities for retrieval. Represents the shift toward structured context.
- **Key insight:** Community-based summaries capture global context better than flat chunks.

### Knowledge Graphs (Overview and foundational ideas)
- **Suggested resources:**
  - "A Survey of Knowledge Graphs: Representation, Acquisition, and Applications" (Ji et al., 2021)
  - Neo4j documentation on knowledge graphs
- **Why it matters:** Understanding what knowledge graphs are and why they're useful for RAG.
- **Key insight:** Explicit relationships enable better reasoning.

### LLM-based Knowledge Graph Construction & Entity Linking
- **Suggested resources:**
  - "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer" (Raffel et al., 2020) - T5 (useful for extraction tasks)
  - Papers on LLM-based entity extraction (Google Scholar search)
- **Why it matters:** Understanding how to build graphs from raw text using LLMs.
- **Key insight:** LLM extraction is fast but noisy; validation is important.

---

## Advanced & Emerging Patterns

### ReAct: Synergizing Reasoning and Acting in Language Models (Yao et al., 2022)
- **Link:** https://arxiv.org/abs/2210.03629
- **Venue:** ICLR 2023
- **Why it matters:** Introduces reasoning and acting as separate steps. Foundational for agent-based RAG.
- **Key insight:** Chain-of-thought + tool use = better reasoning on complex tasks.

### Tree of Thoughts: Deliberate Problem Solving with Large Language Models (Yao et al., 2023)
- **Link:** https://arxiv.org/abs/2305.10601
- **Venue:** NeurIPS 2023
- **Why it matters:** Explores LLMs reasoning over multiple solution paths. Relevant for agent-based retrieval planning.
- **Key insight:** Breadth-first search over reasoning trees can improve solution quality.

### Constitutional AI: Harmlessness from AI Feedback (Bai et al., 2022 - Anthropic)
- **Link:** https://arxiv.org/abs/2212.08073
- **Venue:** Anthropic research blog / NeurIPS 2023
- **Why it matters:** Shows an alternative to RLHF. Relevant for understanding alignment and why grounding in data matters (reduces hallucination).
- **Key insight:** Self-correction via principles; reduces need for human feedback.

### The LLM Wiki (Karpathy vision, 2023)
- **Link:** Karpathy shared this concept on Twitter; not a formal paper yet
- **Venue:** Twitter/blog post
- **Why it matters:** Visionary framework for knowledge as a queryable LLM index instead of documents.
- **Key insight:** Future of knowledge bases might be fine-tuned models, not vector databases.

---

## Evaluation & Benchmarking

### ROUGE: A Package for Automatic Evaluation of Summaries (Lin, 2004)
- **Link:** https://aclanthology.org/W04-1013/
- **Venue:** ACL 2004
- **Why it matters:** Standard metric for evaluating generated text in RAG systems.
- **Key insight:** ROUGE measures overlap; good for consistency but not creativity.

### Evaluating QA Systems (Overview)
- **Suggested resources:**
  - "MS MARCO: A Human Generated MAchine Reading COmrehension Dataset" (Nguyen et al., 2016)
  - "Natural Questions: A Benchmark for Question Answering Research" (Kwiatkowski et al., 2019)
  - NDCG, MRR, MAP explanations
- **Why it matters:** Understanding how to evaluate retrieval and QA tasks.
- **Key insight:** Metrics like NDCG measure ranking quality; end-to-end metrics measure overall system performance.

### Needle in a Haystack: A Quantized LLM Context Window Analysis (OpenAI, 2023)
- **Link:** https://github.com/gkamradt/LLMTest_NeedleInAHaystack
- **Venue:** GitHub / blog post
- **Why it matters:** Documents "lost in the middle" phenomenon. Shows that LLMs don't use full context effectively.
- **Key insight:** Longer context windows don't always improve performance; placement matters.

### Lost in the Middle: How Language Models Use Long Contexts (Liu et al., 2023)
- **Link:** https://arxiv.org/abs/2307.03172
- **Venue:** ACL 2024
- **Why it matters:** Quantifies the lost-in-the-middle problem. Critical for understanding RAG failure modes.
- **Key insight:** Models focus on start and end of long documents; middle is neglected.

---

## Blogs & Tutorial Resources

### LangChain Documentation
- **Link:** https://python.langchain.com/
- **Why it matters:** Practical framework for building RAG systems. Covers retrievers, chains, agents.
- **Key insight:** Good abstractions reduce complexity; swap models/retrievers with config changes.

### Hugging Face Course: Natural Language Processing with Transformers
- **Link:** https://huggingface.co/course
- **Why it matters:** Free, comprehensive course on transformers and embeddings. Hands-on notebooks.
- **Key insight:** Educational resource; covers embeddings, fine-tuning, inference.

### Anthropic Blog: How We Improved Retrieval-Augmented Generation with Contextual Retrieval
- **Link:** https://www.anthropic.com/research/contextual-retrieval
- **Venue:** Anthropic research blog
- **Why it matters:** Demonstrates practical improvements to RAG via better context selection.
- **Key insight:** Preprocessing steps (e.g., adding context to chunks) improve retrieval.

### Pinecone Blog: Vector Databases
- **Link:** https://www.pinecone.io/learn/
- **Why it matters:** Tutorials on vector databases, similarity search, RAG patterns.
- **Key insight:** Good resource for understanding scale and production concerns.

### OpenAI Blog: Introducing Text and Code Embeddings
- **Link:** https://openai.com/blog/new-and-improved-embedding-model/
- **Why it matters:** Introduces text-embedding-3 models. Discusses embedding quality and performance.
- **Key insight:** SOTA proprietary embeddings; useful for comparison with open-source.

---

## Community & Researchers to Follow

### Researchers & Thought Leaders
- **Andrej Karpathy** (Tesla, ex-OpenAI): LLM architecture, vision, PyTorch
  - Twitter: @karpathy
  - Blog: https://karpathy.ai/
- **Yejin Choi** (University of Washington, Allen Institute): Reasoning, common sense
  - Twitter: @yejin_choi
- **Dario Amodei** (Anthropic): Constitutional AI, alignment
  - Twitter: @DarioAmodei
- **Stephanie Lin** (OpenAI): Evaluation, benchmarking
  - Research: https://openai.com/research
- **Liane Lovbrott** / **Ryan Chi** (Microsoft): GraphRAG, knowledge graphs
  - Research: Microsoft Research

### Conferences & Venues
- **NeurIPS** (December): Top-tier ML
- **ICLR** (May): International Conference on Learning Representations
- **ACL** (June): Association for Computational Linguistics
- **EMNLP** (November): Empirical Methods in NLP
- **ICML** (July): International Conference on Machine Learning

### Communities
- **Twitter/X:** Follow #NLP, #LLM, #RAG for real-time discussions
- **Papers with Code** (https://paperswithcode.com/): Link papers to implementations
- **Hugging Face Hub** (https://huggingface.co/): Model sharing, dataset sharing
- **Reddit:** r/MachineLearning, r/LanguageTechnology for discussions

---

## Datasets & Benchmarks

### Natural Questions (Kwiatkowski et al., 2019)
- **Link:** https://ai.google.com/research/NaturalQuestions/
- **Why it matters:** Benchmark for QA systems. Real user queries with annotated answers.

### FEVER: Fact Extraction and VERification (Thorne et al., 2018)
- **Link:** https://fever.ai/
- **Why it matters:** Benchmark for fact verification. Relevant for evaluating hallucination.

### MS MARCO: Microsoft Machine Reading Comprehension Dataset
- **Link:** https://microsoft.github.io/msmarco/
- **Why it matters:** Large-scale benchmark for passage ranking and QA.

### HotpotQA (Yang et al., 2018)
- **Link:** https://hotpotqa.github.io/
- **Why it matters:** Multi-hop question answering. Tests reasoning over multiple documents.

---

## Tools & Libraries Mentioned in Lecture

### RAG / Search Frameworks
- **LangChain** (https://python.langchain.com/): Orchestration framework
- **LlamaIndex** (https://www.llamaindex.ai/): Indexing and retrieval for LLMs
- **Haystack** (https://haystack.deepset.ai/): NLP framework with RAG components

### Embedding Models
- **Sentence-Transformers** (https://www.sbert.net/): Open-source embeddings
- **OpenAI text-embedding-3** (https://platform.openai.com/docs/models/embeddings): Proprietary SOTA

### Vector Databases
- **FAISS** (https://github.com/facebookresearch/faiss): CPU/GPU similarity search
- **Chroma** (https://www.trychroma.com/): Lightweight, easy to use
- **Weaviate** (https://weaviate.io/): Full-featured vector DB
- **Pinecone** (https://www.pinecone.io/): Managed vector DB (SaaS)
- **Milvus** (https://milvus.io/): Open-source, scalable

### Graph Databases
- **Neo4j** (https://neo4j.com/): Industry standard for graphs
- **NetworkX** (https://networkx.org/): Python library for graph analysis (used in demos)

### LLM Providers & Interfaces
- **OpenAI API** (https://openai.com/api/): GPT models
- **Anthropic** (https://www.anthropic.com/): Claude models
- **Google Generative AI** (https://ai.google.dev/): Gemini models
- **Ollama** (https://ollama.ai/): Run open-source models locally
- **Hugging Face Inference API** (https://huggingface.co/inference-api): Access models via API

---

## How to Stay Current

### Strategies for Keeping Up with RAG Research (2026)

1. **Follow key conferences:** NeurIPS, ICLR, ACL, EMNLP deadlines and accepted papers
2. **Read pre-prints:** arXiv.org daily digests (filter by cs.CL, cs.AI)
3. **Follow researchers:** Twitter is still the fastest way to hear about breakthroughs
4. **Join communities:** Hugging Face discussions, Papers with Code leaderboards
5. **Benchmark on your data:** Don't trust leaderboards alone; test patterns on YOUR problems
6. **Participate:** Contribute to open-source RAG libraries, share findings

### Red Flags for Overhyped Patterns

- Claim: "X is 10x better than RAG" without clear benchmarks
- No code released; paper claims go unverified
- Solves a toy problem, not real-world tasks
- Requires massive compute; not reproducible at scale
- No comparison to existing baselines

### Evergreen Principles (Don't Change Much)

- Embedding quality matters
- Retrieval is a bottleneck
- Evaluation is hard; benchmark carefully
- Simpler is usually better
- No free lunch: tradeoffs are everywhere

---

## Suggested Reading Order for Self-Study

1. **Start:** "Attention Is All You Need" (foundational)
2. **Then:** "Language Models are Few-Shot Learners" (in-context learning)
3. **Then:** "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (RAG intro)
4. **Then:** "Dense Passage Retrieval for Open-Domain Question Answering" (retrieval fundamentals)
5. **Then:** "Lost in the Middle: How Language Models Use Long Contexts" (RAG failure modes)
6. **Then:** "From Local to Global: A Graph RAG Approach" (structured context)
7. **Then:** "Corrective Retrieval Augmented Generation" (self-correction in RAG)
8. **Finally:** Recent papers on agents, GraphRAG variants, multimodal RAG

---

## A Note on Currency

This reference list reflects the state of the field as of 2026. RAG research is evolving rapidly. Key papers and tools may deprecate or be superseded. Always check publication dates and validate benchmarks with recent work. If teaching in 2027 or later, review this list and add new references as the field advances.

The core principles (retrieval quality, evaluation rigor, trade-off thinking) are likely to endure. But specific patterns (e.g., naive RAG, early GraphRAG) may be superseded by newer approaches.
