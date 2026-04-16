# Lecture Outline: From LLMs to RAG and Beyond

## Complete Slide Deck Structure (180 minutes)

---

## **PART 0: OPENING (10 minutes)**

### Slide 1: Title Slide
- Title: "From LLMs to RAG and Beyond"
- Subtitle: "How AI Evolved Through Better Context, Not Just Bigger Models"
- Date, speaker name, institution

### Slide 2: The Core Question
- "What changed between GPT-3 and today's best systems?"
- Three options:
  - (A) Just bigger parameters
  - (B) Better training algorithms
  - **(C) Smarter ways to feed models the right context**
- **Answer: Mostly (C)**

### Slide 3: The Evolution Roadmap
- Timeline visual:
  - 2017: Attention Is All You Need
  - 2018–2020: GPT / GPT-2 / GPT-3
  - 2022: InstructGPT, ChatGPT
  - 2023: GPT-4, Gemini, Claude 2, multimodal boom
  - 2024–2025: Frontier models, agents, retrieval-as-commodity
  - 2026: Context engineering, structured retrieval, hybrid systems

### Slide 4: Lecture Roadmap
- 7 acts, 3 hours
- Emphasize: "Each stage solves the context problem differently"
- Visual flowchart showing progression

---

## **PART 1: EARLY LLMs TO FRONTIER MODELS (25 minutes)**

### Slide 5: Transformers & Attention (3 min)
- Brief recap of "Attention Is All You Need"
- Key insight: Self-attention allows parallel processing and long-range dependencies
- Visual: Attention head computation, multi-head diagram
- Why it mattered: Foundation for everything that followed

### Slide 6: GPT-3: In-Context Learning (4 min)
- Released March 2020; 175B parameters
- Breakthrough: Few-shot learning without fine-tuning
- In-context learning as a new paradigm
- The prompt = the context window
- Chart: Scaling laws (Kaplan et al., 2020)

### Slide 7: InstructGPT & RLHF (4 min)
- Instruction-tuning + Reinforcement Learning from Human Feedback
- Why: GPT-3 could hallucinate, ignore instructions, produce biased outputs
- RLHF process: supervised learning → reward model → policy training
- Result: ChatGPT (Nov 2022) became accessible and reliable
- Key insight: **Alignment is context too**—the model learns what to prioritize

### Slide 8: GPT-4 & Frontier Capabilities (4 min)
- Released March 2023
- Multimodal (text + images)
- Reasoning: Long-chain-of-thought, complex tasks
- Reliability: Fewer hallucinations on constrained tasks
- Still has limits: No internet access, knowledge cutoff, context window finite (32K)

### Slide 9: The Frontier Model Landscape (3 min)
- GPT-5.4/Pro (OpenAI, early 2026)
- Gemini 3.1 Pro (Google, late 2025)
- Claude Opus 4.6 (Anthropic, 2026)
- Llama 3.3 (Meta, open-source)
- Key trend: Open-source models catching up in quality
- Chart: Model capability matrix (reasoning, multimodality, speed, cost)

### Slide 10: The Scaling Plateau & Context Window Expansion
- Raw parameter scaling shows diminishing returns
- Frontier models instead focus on:
  - Longer context windows (100K+ tokens)
  - Better instruction-following
  - Multimodal reasoning
  - Tool use and agentic behavior
- **Implication for RAG: Context window growth makes some RAG unnecessary—but not all**

### Demo 1: Early LLM Evolution (5 min) [NOTEBOOK: 01_llm_evolution.ipynb]
- Code: Load pretrained models and run text generation
- Show: Few-shot learning vs. zero-shot
- Compare outputs: Basic prompt vs. detailed instruction
- Key moment: Demonstrate instruction sensitivity
- Fallback: Pre-computed outputs if model download times out

---

## **PART 2: MULTIMODAL & PRODUCTIZATION (15 minutes)**

### Slide 11: Beyond Text (3 min)
- Vision-language models (CLIP, GPT-4V, Gemini, Claude 3.5)
- Audio: Whisper, multimodal systems handling speech
- Video: Emerging models (Gemini 2.0, etc.)
- Implication: Retrieval now works across modalities

### Slide 12: Productization Challenges (4 min)
- Hallucinations & factual errors
- Latency: Users expect <1s responses
- Cost: Each token costs money; budget matters
- Consistency: Same question, slightly different answer each time
- Safety & bias: Models can amplify training data issues
- **The case for RAG: Reduce hallucination risk by grounding in real data**

### Slide 13: LLMs in Production Systems (3 min)
- Not a standalone oracle
- Needs: guardrails, fact-checking, user feedback loops
- Patterns: Classification → LLM → validation
- Example: Customer support chatbot (query → intent → retrieve docs → generate response)
- **Key insight: LLM is 1 component in a larger system**

### Slide 14: The Product Question
- Should we use LLM for this? (Yes/No decision tree)
  - YES if: Creative writing, reasoning, flexible I/O
  - NO if: Deterministic task, perfect accuracy required, latency critical (<100ms)
  - MAYBE if: Hybrid approach with retrieval

### Slide 15: Staying Abreast of New Models (2 min)
- New models every 3–6 months
- Deprecation cycles: API versions sunset, models retire
- Strategy: Build abstractions (LangChain, LiteLLM) not tightly coupled to one model
- When to upgrade: New capabilities (longer context, better reasoning) vs. cost savings

---

## **PART 3: WHY RETRIEVAL EXISTS (20 minutes)**

### Slide 16: The Private Data Problem (3 min)
- LLMs trained on public internet data (cutoff: typically 2023 or earlier)
- Your company's docs, emails, databases: never in training data
- User asks: "What's in our Q3 2025 earnings report?"
- Model can't answer without context
- **The solution: Retrieve relevant documents, feed to LLM**

### Slide 17: Knowledge Cutoff (2 min)
- GPT-4: April 2024
- Claude Opus 4.6: December 2025
- Gemini 3.1: October 2025
- But knowledge decays; newer info is always more useful
- Use case: Real-time search (news, stock prices, product inventory)
- **RAG solves this: Retrieval brings live data into the prompt**

### Slide 18: Embeddings: Semantic Search (4 min)
- Traditional search: Keyword matching (bag-of-words)
- Problem: Query "car" doesn't match "vehicle"
- Solution: Embed queries and documents into vector space
- Embedding models: Sentence-BERT, OpenAI text-embedding-3, Nomic Embed
- Key idea: Close in vector space = semantically similar
- Visual: 2D/3D embedding projection showing clusters

### Slide 19: Vector Search & Similarity Metrics (4 min)
- Cosine similarity: Most common for embeddings (dot product)
- Euclidean distance: L2 norm (for some models)
- Why cosine? Invariant to norm; works well with high-dimensional vectors
- Search process: Embed query → find K nearest neighbors → return docs
- Complexity: Naive search is O(n); FAISS/Annoy use approximate nearest neighbor (ANN) for O(log n)

### Slide 20: FAISS and Vector Databases (3 min)
- FAISS (Facebook): CPU/GPU optimized ANN
- Chroma, Weaviate, Pinecone, Milvus: Full vector DB systems
- Tradeoff: FAISS is fast & simple, VectorDBs add metadata filtering & persistence
- For lectures: Chroma (easiest), for production: Consider Pinecone/Weaviate
- Demo note: Show Chroma for simplicity

### Slide 21: Embedding Quality Matters (2 min)
- Good embeddings ≈ good retrieval
- Embedding model choice is critical
- Sentence-BERT: Open, decent quality, 384-dim
- OpenAI text-embedding-3-large: Proprietary, highest quality, cost
- Domain-specific models: Needed for specialized queries
- **Key lesson: Garbage in (bad embedding), garbage out (bad retrieval)**

### Slide 22: When is Retrieval Necessary? (2 min)
- Decision tree:
  - Knowledge is static & well-known? Memorization often fine
  - Knowledge is dynamic / proprietary? Retrieval required
  - Context window is small? Retrieval helps summarize
  - Need current facts? Retrieval essential
  - Privacy is paramount (can't put in training)? Retrieval only option

### Demo 2: Embeddings & Vector Search (7 min) [NOTEBOOK: 02_embeddings_vectors.ipynb]
- Embed sample docs with Sentence-BERT
- Search for query: "best machine learning paper"
- Visualize embedding space (2D projection)
- Show top-5 results: correct ranking?
- Experiment: Swap embedding model, show difference
- Key moment: "Same query, different embedding model → different results"
- Fallback: Pre-computed embeddings & visualizations

---

## **PART 4: RAG (30 minutes)**

### Slide 23: What is RAG? (3 min)
- Retrieval-Augmented Generation
- Pipeline: Query → Retrieve → Augment → Generate
- Diagram: Simple 3-box flow
- Why: Ground LLM output in actual documents
- Expected benefit: Fewer hallucinations, more factual accuracy

### Slide 24: Naive RAG Architecture (3 min)
- Step 1: Embed user query
- Step 2: Retrieve top-K docs from vector DB
- Step 3: Insert top-K docs into LLM prompt
- Step 4: LLM generates answer
- Code pseudocode:
  ```
  query_vec = embed(query)
  docs = retrieve_topk(query_vec, k=5)
  answer = llm(prompt=f"Answer based on: {docs}\nQuestion: {query}")
  ```
- Looks simple, right? Problems ahead...

### Slide 25: Naive RAG Failure Modes (4 min)
- **Missed retrieval:** Query = "latest CEO statement" but docs are from 2024 → empty result
- **Rank bias:** Relevant doc is at position 7; only ask for top-5 → missed
- **Ambiguous query:** "It" in query context not clear → retrieve wrong "it"
- **Hallucination:** LLM ignores retrieved docs, makes up answer anyway
- **Redundancy:** Retrieve 5 docs that all say the same thing → waste tokens
- Visual: 5 failure mode examples with before/after

### Slide 26: Better RAG: Query Rewriting (2 min)
- Problem: Naive query embedding might not capture intent
- Solution: Rewrite query for clarity
- Example: User says "when?" → Rewrite to "What is the date of the latest X?"
- Technique: LLM refines query before embedding
- Benefit: Improves retrieval precision
- Tradeoff: One extra LLM call

### Slide 27: Better RAG: Fusion & Ranking (3 min)
- Problem: Top-1 embedding match might not be best answer
- Solution 1: Retrieve top-K, re-rank with cross-encoder
- Solution 2: Fuse results from multiple retrievers (BM25 + semantic)
- Solution 3: Reciprocal Rank Fusion (RRF): Combine rankings mathematically
- Example: BM25 says Doc A is best, semantic says Doc C → RRF compromises
- Benefit: Robustness; no single failure point

### Slide 28: Better RAG: Lost in the Middle (3 min)
- Discovery: LLMs attention doesn't equally weight all positions
- Middle of long context = less attention (Liu et al., 2023)
- Implication: Crucial docs can be ignored if context is too long
- Solutions:
  - Shorten context: Include only essential snippets
  - Reorder: Put important docs at start/end
  - Chunking: Break docs into meaningful pieces (not arbitrary token boundaries)
- Demo: Show lost-in-middle effect

### Slide 29: Better RAG: Iterative Refinement (3 min)
- One-shot retrieval often insufficient
- Recursive approach: Answer ← Retrieve ← Query ← Check if correct ← Ask follow-up
- Tools: Chain-of-Thought for reasoning, Self-correction loops
- Example: "Find papers on diffusion models" → retrieve → ask "Are these papers from before 2024?" → refine
- Benefit: Handles multi-step questions
- Cost: More LLM calls, higher latency

### Slide 30: Better RAG: Hybrid Retrieval (2 min)
- Don't choose: use both semantic + keyword search
- Semantic: Captures meaning (closest in intent space)
- Keyword: Catches exact matches, proper nouns (Claude, GPT-4, IEEE)
- Combine: Harmonic mean of both rankers
- Real-world impact: Many production systems use hybrid

### Slide 31: Evaluating RAG Systems (3 min)
- Retrieval metrics: NDCG, MRR, MAP (how good are ranked results?)
- Generation metrics: ROUGE, METEOR (how good is answer text?)
- End-to-end metric: Human evaluation (most reliable)
- Practical approach: Sample queries, manually judge answer quality
- What NOT to do: Just check if model's answer matches reference (answer hallucinated anyway)

### Demo 3: Naive RAG (6 min) [NOTEBOOK: 03_naive_rag.ipynb]
- Implement basic RAG from scratch
- Load documents (news articles, Wikipedia excerpts)
- Embed & store in Chroma
- Run query: "What is the latest on AI safety?"
- Show top-3 retrieved docs
- Generate answer from retrieval
- Key moment: Show where it fails (missing doc, wrong rank)
- Fallback: Pre-computed results

### Demo 4: Better RAG (6 min) [NOTEBOOK: 04_better_rag.ipynb]
- Upgrade: Query rewriting
- Upgrade: Retrieval fusion (BM25 + semantic)
- Re-rank results
- Show: Same query, better answers
- Comparison slide: Naive vs. Better output side-by-side
- Key moment: "See how better RAG fixes the failures from Demo 3"
- Fallback: Pre-computed results

---

## **PART 5: STRUCTURED CONTEXT (20 minutes)**

### Slide 32: The Flat Retrieval Problem (2 min)
- Naive RAG treats documents as independent chunks
- Missing: Relationships between docs
- Example: "Who is CEO of the company mentioned in that SEC filing?" 
  - Naive: Retrieve filing, maybe mention CEO, maybe not
  - Better: Know "Company X filing references CEO Y" as a fact
- Solution: Use structured data (graphs, knowledge bases)

### Slide 33: Knowledge Graphs Basics (3 min)
- Nodes: Entities (person, company, concept)
- Edges: Relations (works_at, founded_by, is_about)
- Visual: Simple graph showing relationships
- Example: Elon Musk → works_at → Tesla, Elon Musk → founded_by → PayPal
- Why graphs matter: Explicit relationships, not hidden in text

### Slide 34: Graph Databases & Query (2 min)
- Traditional databases: Tables with rows/columns
- Graph databases: Cypher (Neo4j), Gremlin (Apache)
- Query example: MATCH (c:CEO) -[works_at]-> (company) RETURN c.name
- Advantage: Natural for relationship queries
- Downside: Requires structured data (not free from raw text)

### Slide 35: Constructing Graphs from Text (3 min)
- Manual: Subject-matter experts define schema, annotate docs
- Semi-automatic: LLM extracts triples, human validates
- Full LLM: Use LLM to generate nodes & edges from documents
- Example: "Alice founded TechCorp in 2015"
  - Triple: (Alice, founded, TechCorp), with year=2015
- Tradeoff: LLM extraction is fast but prone to errors; manual is slow but reliable

### Slide 36: GraphRAG (Microsoft, 2024) (5 min)
- Paper: "From Local to Global: A Graph RAG Approach to Query-Focused Summarization"
- Key idea: Organize documents into hierarchical communities
- Process:
  1. Extract entities & relationships from all docs
  2. Build knowledge graph
  3. Identify communities (clusters of related entities)
  4. Summarize each community (global context)
  5. At query time: Find relevant communities → summarize → feed to LLM
- Benefit: Better for high-level questions ("What are major themes?") vs. specific facts
- Tradeoff: Complex setup; index building takes time

### Slide 37: GraphRAG vs. Naive RAG (2 min)
- Naive RAG: Fast retrieval, chunk-level relevance, good for specific facts
- GraphRAG: Slower retrieval, community-level insight, good for holistic questions
- Use naive RAG if: Queries are specific, documents independent
- Use GraphRAG if: Questions require cross-document synthesis
- Hybrid: Use both, route based on query type

### Slide 38: Beyond Graphs: Other Structured Approaches (2 min)
- Hierarchical retrieval: Organize docs into folder structure, retrieve folder → then docs
- Table-based: For structured data (spreadsheets, databases)
- Hybrid graph+vector: Combine semantic search with explicit relationships
- Emerging: LLM-based agents that reason over structured data

### Slide 39: When to Use Structured Retrieval (1 min)
- Decision: Is query about facts or relationships?
- Facts: "When was X founded?" → Vector search is fine
- Relationships: "How do X and Y connect?" → Graph is better
- Synthesis: "What are implications of X on Y?" → Graph + reasoning

### Demo 5: Graph-Based Retrieval (7 min) [NOTEBOOK: 05_graphrag_example.ipynb]
- Build simple knowledge graph from documents
- Use NetworkX + visualization
- Query: "How are these companies related?"
- Show: Graph visualization
- Contrast with vector search: "Different answer via graph"
- Fallback: Pre-built graph visualization, pre-computed answers

---

## **PART 6: EMERGING PATTERNS (20 minutes)**

### Slide 40: Corrective RAG (CAG) (4 min)
- Problem: Retrieved docs might not be correct, relevant, or sufficient
- Solution: Let LLM evaluate & correct retrieval
- Process:
  1. Retrieve docs
  2. LLM assesses: Is this sufficient to answer?
  3. If no: Web search, or retrieve more, or ask clarifying question
  4. If yes: Generate answer as normal
- Implementation: Use LLM's own scoring (confidence)
- Benefit: Reduces garbage-in, garbage-out
- Paper: "Corrective Retrieval Augmented Generation" (Yan et al., 2024)

### Slide 41: Self-Adaptive RAG (4 min)
- Beyond hardcoded thresholds; system learns what works
- Ideas:
  - Adjust retrieval K based on query complexity
  - Learn which retrieval method (semantic/keyword/graph) works best for query type
  - Track success rate; adjust on-the-fly
- Example: Simple query → retrieve K=3; complex query → K=10
- Benefit: Efficiency + quality
- Status: Research stage, some commercial adoption

### Slide 42: Agent-Based RAG (4 min)
- Idea: RAG system that can reason, plan, and decide what to retrieve
- Flow: Query → Reason about subquestions → Plan retrieval → Execute → Synthesize
- Example: "Summarize recent news on AI safety, emphasizing regulatory changes"
  - Subquestions: What recent AI safety news? What regulatory changes?
  - Plan: Search for news articles, then regulations, then synthesize
  - Execute: Retrieve both types, then generate summary
- Tools: ReAct (Reasoning + Acting), Tree-of-Thoughts, LangChain agents
- Benefit: Handles multi-step, complex queries naturally

### Slide 43: LLM Wiki (Karpathy, 2023) (4 min)
- Vision: Knowledge as LLM-searchable index, not just documents
- Instead of: "Retrieve documents → generate answer"
- Use: "Query LLM index directly for information"
- Implementation: Fine-tune or in-context-learn LLM on knowledge base
- Advantage: Can capture cross-document relationships, reasoning
- Disadvantage: Requires training/fine-tuning; answers still can hallucinate
- Status: Experimental; shows promise for certain domains

### Slide 44: Comparison Table: Which Pattern When? (2 min)
- Visual comparison:
  - Naive RAG: Simple, fast, good for facts
  - Better RAG: Enhanced retrieval, better accuracy, moderate complexity
  - GraphRAG: Best for relationships, synthesis; complex setup
  - CAG: Adds self-correction; moderate overhead
  - Agent RAG: Complex reasoning; multiple retrievals; higher latency
  - LLM Wiki: Requires training; good for domain-specific knowledge

### Slide 45: Multimodal RAG (1 min)
- RAG but with images, tables, charts
- Retrieve visual docs, feed to vision-language model
- Challenge: Embeddings for images/text alignment
- Emerging solutions: Clip, vision transformers for cross-modal search
- Future: Video + multimodal retrieval

### Slide 46: Staying Current with RAG Research (1 min)
- New papers every month
- Key venues: EMNLP, NeurIPS, ICLR, ACL
- Twitter/Reddit: Follow researchers like Karpathy, Thawani, Riesbeck
- Practical: Test new approaches on your own data before adopting

### Demo 6: RAG System Comparison (7 min) [NOTEBOOK: 06_rag_comparison.ipynb]
- Load same question set
- Run through 3 systems:
  - Naive RAG
  - Better RAG (with reranking)
  - Agent-based retrieval
- Compare answers: Which is best?
- Show: Latency, cost, quality tradeoffs
- Key moment: "No single winner; choose based on your constraints"
- Fallback: Pre-computed comparison results

---

## **PART 7: CLOSING (10 minutes)**

### Slide 47: Key Takeaways (4 min)
1. **Context is king:** Bigger models help, but smarter context > dumb scale
2. **No silver bullet:** Choose RAG pattern based on your problem
3. **Evaluation matters:** Measure, don't assume; test on your data
4. **Hybrid is the default:** Combine multiple techniques (semantic + keyword, graph + vector, reranking)
5. **Keep it simple first:** Start with naive RAG; optimize based on failures

### Slide 48: Architecture Decision Framework (3 min)
- Ask yourself:
  1. Do I need current/private data? If yes, use retrieval.
  2. Are queries simple facts or complex relationships? → Vector or Graph
  3. Is retrieval sometimes wrong? → Add reranking or CAG
  4. Do I need reasoning over multiple sources? → Agent
  5. Am I concerned about hallucination? → Evaluate rigorously
- Visual: Decision tree flowing through these questions

### Slide 49: Staying Ahead (1 min)
- Read: Follow research, but stay skeptical of hype
- Test: Benchmark on your own data
- Iterate: No RAG system is "done"; always improve
- Keep dependencies updated, but avoid chasing every new paper
- Remember: The best system is the one that solves YOUR problem

### Slide 50: Q&A & Discussion (2 min)
- Open floor for questions
- Offer office hours / follow-up contact
- Distribute reference list (slides/references.md)

---

## Demo Slots Summary

| Demo # | Notebook | Topic | Duration | Key Moment |
|--------|----------|-------|----------|-----------|
| 1 | 01_llm_evolution.ipynb | LLM instruction sensitivity | 5 min | Few-shot vs. zero-shot output quality |
| 2 | 02_embeddings_vectors.ipynb | Vector search & semantics | 7 min | Embedding space visualization |
| 3 | 03_naive_rag.ipynb | Basic RAG pipeline | 6 min | Showing retrieval failure |
| 4 | 04_better_rag.ipynb | Enhanced RAG techniques | 6 min | Same query, better answer |
| 5 | 05_graphrag_example.ipynb | Graph-based retrieval | 7 min | Graph visualization & entity relationships |
| 6 | 06_rag_comparison.ipynb | System comparison | 7 min | Side-by-side quality/latency tradeoffs |

**Total demo time: ~38 minutes** (within 180 min lecture budget)

---

## Notes for Presentation

- **Timing flexibility:** If running behind, compress slides 32–39 (structured context); GraphRAG can be overview instead of deep dive
- **Engagement:** Pause after each demo to ask "What surprised you?" or "Why might this fail?"
- **Transitions:** Use speaker notes (slides/speaker_notes.md) for smooth handoffs between slides and demos
- **Backup:** If a demo fails, skip to pre-computed results slide without losing flow
