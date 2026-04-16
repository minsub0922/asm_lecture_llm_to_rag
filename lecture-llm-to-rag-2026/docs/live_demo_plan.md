# Live Demo Execution Plan

This document provides detailed timing, key moments, and fallback strategies for each live demo during the lecture. Use this as your checklist before and during the presentation.

---

## Pre-Demo Checklist (Run 24 hours before lecture)

### Environment Setup
- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] All dependencies installed: `pip install -r requirements.txt`
- [ ] Jupyter kernel running and responsive

### Model & Data Downloads
- [ ] Sentence-BERT model downloaded (first run will cache it; ~500MB)
- [ ] Sample datasets in `/data/` directory
- [ ] Chroma vector store initialized (or will auto-init on first run)
- [ ] LLM provider credentials set (if using OpenAI, set OPENAI_API_KEY)

### Notebook Preparation
- [ ] Run each notebook front-to-back; all cells execute successfully
- [ ] Clear all outputs (Cell → All Output → Clear)
- [ ] Restart kernel to ensure clean state
- [ ] Check for any hanging cells (timeout issues)

### Fallback Prep
- [ ] Save screenshots of expected outputs
- [ ] Save precomputed results (CSV, JSON) from successful runs
- [ ] Have "Expected Output" slides ready for each demo

### Hardware & Network
- [ ] Laptop plugged in (demos use CPU/GPU; battery drain is real)
- [ ] WiFi strong; test download speeds
- [ ] GPU available if needed (check `nvidia-smi`)
- [ ] Monitor resolution adequate for sharing (1920x1080 minimum)

### Presentation Tools
- [ ] Projector / screen mirroring tested
- [ ] Font sizes in Jupyter visible from back of room
- [ ] Clicker / advance-slide mechanism works
- [ ] Timer ready (phone alarm or presentation app)

---

## Demo 1: Early LLM Evolution

**Notebook:** `notebooks/01_llm_evolution.ipynb`  
**Part of Lecture:** Part 1 (Early LLMs to Frontier Models)  
**Timing:** 5 minutes (includes setup + execution)  
**Expected Duration:** 2–3 minutes of computation + 2 minutes of narration

### What You're Showing

1. **Few-shot learning:** Same model, prompt with examples vs. without
2. **Instruction sensitivity:** Vague prompt vs. detailed prompt, output quality comparison
3. **In-context learning in action:** Model learns from context, not training

### Pre-Demo Setup (30 seconds before)

1. Open Jupyter, navigate to `notebooks/01_llm_evolution.ipynb`
2. Restart kernel (Kernel → Restart & Clear Output)
3. Scroll to first code cell (model loading)

### Key Cells to Execute

**Cell 1:** Load model (GPT-2, Llama, or open-source LLM)
- **Narration:** "I'm loading a pretrained language model. This will take a few seconds."
- **Expected output:** Model loaded, memory info
- **Timing:** 5–10 seconds

**Cell 2:** Zero-shot generation
- **Narration:** "Here's the model responding to a simple prompt with no examples."
- **Prompt:** "Explain machine learning in one sentence."
- **Expected output:** 1–2 sentence explanation (may be vague)
- **Timing:** 2–3 seconds

**Cell 3:** Few-shot generation
- **Narration:** "Now I'll give the same model two examples of good explanations, then ask the same question."
- **Prompt:** [Example 1] [Example 2] "Explain machine learning in one sentence."
- **Expected output:** More structured, similar to examples
- **Timing:** 2–3 seconds

**Key moment to highlight:**
"Notice the difference? The model learned the style from the examples. That's in-context learning. The prompt is the teacher."

**Cell 4:** Instruction sensitivity (optional)
- **Narration:** "Let me show you how instruction clarity matters."
- **Vague:** "Summarize:"
- **Detailed:** "Summarize in 2-3 bullet points, using simple language:"
- **Expected output:** Vague gets messy; detailed gets structured
- **Timing:** 3–5 seconds total

### Fallback Plan

**If model download times out (>30 seconds):**
- Stop execution
- Show the "Pre-computed Results" slide (slide in deck with expected outputs)
- Narration: "The model took a moment to load, but here's what you'd see..."
- Continue to next demo

**If VRAM is insufficient:**
- Use CPU instead (slower but works)
- Or use a smaller model variant (e.g., distilBERT instead of full BERT)

**If API key is missing (OpenAI):**
- Skip the OpenAI model cells
- Use local open-source model instead
- Note: "We're demonstrating with an open-source model; results are similar with GPT-4."

### Transition Out

"Great. You see how in-context learning works. Now the question becomes: where does all that context come from? As models get better, the bottleneck shifts to having the right information to feed in. That's where retrieval comes in. Let's move to the next section."

---

## Demo 2: Embeddings & Vector Search

**Notebook:** `notebooks/02_embeddings_vectors.ipynb`  
**Part of Lecture:** Part 3 (Why Retrieval Exists)  
**Timing:** 7 minutes (includes setup + execution + visualization)  
**Expected Duration:** 2–3 minutes of computation + 4 minutes of narration + visualization

### What You're Showing

1. **Embedding a document:** Raw text → vector (list of numbers)
2. **Semantic similarity:** Query and documents in vector space
3. **Top-K retrieval:** Find nearest documents
4. **2D visualization:** See clustering by topic
5. **Embedding model comparison:** Swap models, see different results

### Pre-Demo Setup (30 seconds)

1. Open Jupyter, navigate to `notebooks/02_embeddings_vectors.ipynb`
2. Restart kernel
3. Scroll to data loading cell

### Key Cells to Execute

**Cell 1:** Load documents
- **Narration:** "I have a small corpus of 20 documents on various AI topics."
- **Expected:** List of documents (machine learning, deep learning, NLP, etc.)
- **Timing:** 1 second

**Cell 2:** Load embedding model (Sentence-BERT)
- **Narration:** "I'm loading Sentence-BERT, an open-source embedding model."
- **Expected:** Model loaded, metadata
- **Timing:** 5–10 seconds (first time; cached after)

**Cell 3:** Embed all documents
- **Narration:** "Converting each document to a 384-dimensional vector."
- **Expected:** Progress bar, final shape (20, 384)
- **Timing:** 2–3 seconds

**Cell 4:** Embed query
- **Query:** "best machine learning paper"
- **Narration:** "Embedding the user query using the same model."
- **Expected:** Query vector shape (1, 384)
- **Timing:** 1 second

**Cell 5:** Calculate similarity & retrieve
- **Narration:** "Finding the top-5 documents most similar to this query."
- **Expected:** List of top-5 docs with similarity scores (0.0–1.0)
- **Key moment:** "These are the documents closest to the query in vector space. Notice the similarity scores."
- **Timing:** 1 second

**Cell 6:** Visualization (2D projection)
- **Narration:** "I'm projecting the 384D vectors into 2D so we can see them."
- **Method:** t-SNE or UMAP
- **Expected:** Scatter plot with clusters
- **Key moment:** "You can see documents cluster by topic. The query vector is highlighted. The closest points are the top results."
- **Timing:** 10–15 seconds (t-SNE can be slow; use precomputed if needed)

**Cell 7:** Swap embedding model (optional)
- **Narration:** "Let me show you how sensitive retrieval is to the embedding model."
- **Swap to:** OpenAI text-embedding-3 or another model
- **Expected:** Different similarity scores, possibly different top-5
- **Key moment:** "Same documents, same query, different embedding model → different results. This is why choosing your embedding model matters."
- **Timing:** 5–10 seconds (if API available) or skip

### Visualization Tips

- **If t-SNE is slow (>10 seconds):** Use precomputed plot or switch to simpler PCA projection
- **If visualization doesn't render:** Screenshot the expected output and display as slide
- **Color code clusters:** If using matplotlib, color points by document category to show topic clustering

### Fallback Plan

**If embedding model download fails:**
- Use precomputed embeddings (save to disk in advance)
- Load: `embeddings = np.load('data/precomputed_embeddings.npy')`
- Skip the embedding step, jump to retrieval

**If similarity calculation is slow:**
- Use subset of documents (first 10 instead of 20)
- Or show precomputed results

**If visualization fails:**
- Show the expected output as an image slide
- Narration: "Here's what the 2D projection looks like. Notice the clusters..."

### Transition Out

"So we can retrieve semantically relevant documents. But there's still a catch: what if the retrieval is wrong? Or what if one retrieval isn't enough? That's where RAG architecture comes in—we augment the LLM with retrieved documents and let it generate answers. Let's build that."

---

## Demo 3: Naive RAG

**Notebook:** `notebooks/03_naive_rag.ipynb`  
**Part of Lecture:** Part 4 (RAG: From Naive to Better)  
**Timing:** 6 minutes  
**Expected Duration:** 3–4 minutes of computation + 2 minutes of narration

### What You're Showing

1. **Load documents:** Create a simple knowledge base
2. **Initialize vector DB:** Store embeddings with Chroma
3. **User query:** Ask a question
4. **Retrieve:** Get top-K documents
5. **Generate:** Feed to LLM, generate answer
6. **Failure moment:** Show where naive RAG breaks

### Pre-Demo Setup (30 seconds)

1. Open Jupyter, `notebooks/03_naive_rag.ipynb`
2. Restart kernel
3. Ensure Chroma DB is fresh (delete old DB if needed)

### Key Cells to Execute

**Cell 1:** Load documents
- **Narration:** "Loading a corpus of news articles and Wikipedia excerpts on AI topics."
- **Expected:** List of 15–20 documents, brief preview
- **Timing:** 1 second

**Cell 2:** Initialize Chroma and add documents
- **Narration:** "Creating a vector database using Chroma. I'm embedding and storing each document."
- **Expected:** Progress bar, final count "Documents stored: 20"
- **Timing:** 5–10 seconds

**Cell 3:** Define query and retrieve
- **Query:** "What is the latest on AI safety?"
- **Narration:** "User asks: 'What is the latest on AI safety?' Let's see what documents the system retrieves."
- **Execute:** `retriever.get_relevant_documents(query)`
- **Expected:** Top-3 documents with titles and text snippets
- **Timing:** 1–2 seconds

**Key moment to pause:**
"Look at these 3 retrieved documents. Are they actually about the latest AI safety news? Or did the system retrieve something unrelated? Let's see what happens when we feed them to an LLM."

**Cell 4:** Generate answer with LLM
- **Narration:** "Now I'll feed these retrieved documents to a language model and ask it to answer based on them."
- **LLM:** Local model or API call
- **Expected:** Generated answer citing the retrieved documents
- **Timing:** 3–5 seconds

**Cell 5:** Show the answer (and failure moment)
- **Generated answer:** [Answer based on retrieved docs]
- **Key moment:** "The answer is grounded in documents. But here's the problem: [point out a failure]. The 4th document actually had better information, but it wasn't in the top-3. Or the query was ambiguous. Or the model ignored the docs. This is why naive RAG breaks. Let's see how to fix it in the next demo."
- **Timing:** 1 second

### Failure Moments to Highlight

Pick one realistic failure for your setup:

1. **Missed retrieval:** "The query asks about AI safety regulations. Top-3 docs are about general AI progress. The system missed the actual regulation docs."
2. **Rank bias:** "The best doc is #4, outside our top-3 window."
3. **Hallucination:** "The LLM added information not in the retrieved docs."

**Don't manufacture failure:** Use real outputs. If naive RAG actually works well for your sample, acknowledge it. Say: "This one worked, but here's a case where it breaks: [show alternative query]."

### Fallback Plan

**If Chroma initialization hangs:**
- Restart Python kernel
- Use in-memory vector store instead: `from langchain_community.vectorstores import FAISS`
- Or show precomputed results

**If LLM generation is slow (>10 seconds):**
- Use a smaller/faster model (distilGPT-2 instead of GPT-3.5)
- Or show precomputed answer

**If API key missing:**
- Use local open-source LLM (Llama, Falcon)
- Or show precomputed output from GPT-4

### Transition Out

"That's naive RAG. It's simple but has failure modes. Now let's see how we can improve it with better retrieval, reranking, and query rewriting."

---

## Demo 4: Better RAG

**Notebook:** `notebooks/04_better_rag.ipynb`  
**Part of Lecture:** Part 4 (RAG: From Naive to Better)  
**Timing:** 6 minutes  
**Expected Duration:** 3–4 minutes of computation + 2 minutes of narration

### What You're Showing

1. **Query rewriting:** LLM clarifies ambiguous query
2. **Dual retrieval:** BM25 (keyword) + semantic search
3. **Fusion:** Combine results
4. **Reranking:** Cross-encoder ranks the fused results
5. **Generation:** Generate answer from reranked docs
6. **Comparison:** Side-by-side with naive RAG

### Pre-Demo Setup (30 seconds)

1. Open Jupyter, `notebooks/04_better_rag.ipynb`
2. Restart kernel
3. Ensure Chroma DB from demo 3 is still available (or reload)

### Key Cells to Execute

**Cell 1:** Load same documents (or reuse from demo 3)
- **Timing:** 1–2 seconds

**Cell 2:** Set up BM25 retriever (keyword search)
- **Narration:** "BM25 is a classic ranking algorithm for keyword search. I'm setting it up alongside semantic search."
- **Expected:** BM25 index initialized
- **Timing:** 2 seconds

**Cell 3:** Query rewriting
- **Query:** "What is the latest on AI safety?" (same as demo 3)
- **Narration:** "First, I'll ask the LLM to rewrite this query for clarity."
- **Expected:** Rewritten query (e.g., "What are the latest developments and safety concerns in artificial intelligence?")
- **Timing:** 2–3 seconds

**Cell 4:** Dual retrieval (BM25 + semantic)
- **Narration:** "I'm now retrieving with both BM25 and semantic search. Let's see the results."
- **Expected:** 
  - Top-5 from BM25 (keyword-based)
  - Top-5 from semantic search
  - Possibly overlapping
- **Key moment:** "Notice: BM25 catches exact keyword matches (like 'AI safety policy'). Semantic search catches meaning matches (like 'artificial intelligence dangers'). Together, they're more robust."
- **Timing:** 2 seconds

**Cell 5:** Fusion (RRF or harmonic mean)
- **Narration:** "I'm combining the two rankings using a technique called Reciprocal Rank Fusion."
- **Expected:** Fused top-10 list (better ranked than either alone)
- **Timing:** 1 second

**Cell 6:** Reranking with cross-encoder
- **Narration:** "Now I'm re-ranking with a better model (cross-encoder) that understands context."
- **Expected:** Reranked top-5 (should be more relevant than top-5 from fusion)
- **Timing:** 3–5 seconds

**Cell 7:** Generate answer
- **Narration:** "Finally, generate answer from the reranked documents."
- **Expected:** Generated answer (should be higher quality than demo 3)
- **Timing:** 3–5 seconds

**Cell 8:** Side-by-side comparison
- **Narration:** "Here's the comparison: [Show naive RAG answer] vs. [Better RAG answer]. Notice the improvement."
- **Expected:** Visual or table comparing:
  - Answer quality
  - Retrieval precision
  - Latency (trade-off)
- **Key moment:** "Better RAG takes longer but is more accurate. This is the trade-off you make."
- **Timing:** 1 second

### Trade-off to Highlight

"Better RAG added steps: query rewriting, dual retrieval, reranking, fusion. It's more complex. But the quality improved. In production, you decide: is this extra complexity worth it for your use case?"

### Fallback Plan

**If reranking model is slow:**
- Skip reranking cell; show precomputed reranked results
- Narration: "Reranking typically adds 2-3 seconds. For this demo, I've precomputed it."

**If BM25 index fails:**
- Skip BM25; use semantic search only
- Narration: "BM25 can be finicky; I'll skip it for time. But the idea is to combine both."

**If cross-encoder unavailable:**
- Use simpler ranking (e.g., LLM judgment)
- Or show precomputed results

### Transition Out

"Great. Better RAG significantly improves over naive RAG. But there's still a limitation: we're treating documents as flat chunks. What if there are relationships between documents? That's where graphs come in."

---

## Demo 5: Graph-Based Retrieval

**Notebook:** `notebooks/05_graphrag_example.ipynb`  
**Part of Lecture:** Part 5 (Structured Context)  
**Timing:** 7 minutes  
**Expected Duration:** 3–4 minutes of computation + 3 minutes of narration + visualization

### What You're Showing

1. **Extract entities & relationships:** LLM pulls facts from documents
2. **Build knowledge graph:** Create nodes and edges
3. **Visualize graph:** Show structure
4. **Query the graph:** Find connected entities
5. **Compare to vector search:** Different answer via graph

### Pre-Demo Setup (30 seconds)

1. Open Jupyter, `notebooks/05_graphrag_example.ipynb`
2. Restart kernel
3. GraphRAG is heavy; ensure this is the only demo running

### Key Cells to Execute

**Cell 1:** Load documents
- **Narration:** "I have documents about companies and their founders/investors."
- **Expected:** List of documents (e.g., "Company A was founded by Person X in 2015. Person Y is the CEO.")
- **Timing:** 1 second

**Cell 2:** Extract entities & relationships
- **Narration:** "Using an LLM, I'll extract all entities (companies, people) and relationships (founded, invested_in, works_at)."
- **Method:** LLM-based extraction or rule-based (depends on notebook)
- **Expected:** List of triples: (Company A, founded_by, Person X), (Person Y, works_at, Company A)
- **Timing:** 5–10 seconds

**Key moment to pause:**
"Notice: the extraction captures relationships explicitly. That's the power of graphs."

**Cell 3:** Build knowledge graph using NetworkX
- **Narration:** "Creating a graph data structure from these triples."
- **Expected:** Graph object with nodes and edges
- **Timing:** 1 second

**Cell 4:** Visualize graph
- **Narration:** "Let me visualize this graph. You'll see nodes as circles, edges as lines."
- **Visualization:** Layout (e.g., spring layout) showing clusters
- **Expected:** Visual graph image with 10–20 nodes, edges connecting them
- **Key moment:** "You can see clusters of related companies and people. The structure is now explicit."
- **Timing:** 5–10 seconds

**Cell 5:** Query the graph
- **Query:** "How are Company A and Company B connected?"
- **Narration:** "Let's ask: How are these two companies related? The graph can find the path."
- **Expected:** Path (e.g., Company A → Person X → Company B via investment)
- **Timing:** 1 second

**Cell 6:** Compare with vector search
- **Narration:** "Now, what would vector search find for the same query?"
- **Vector search:** Find similar documents (might not find connection)
- **Graph query:** Find explicit path
- **Expected:** Different answers
- **Key moment:** "Vector search might miss the connection. Graphs find it explicitly."
- **Timing:** 2 seconds

**Cell 7:** Community detection (optional)
- **Narration:** "Graphs can also identify communities—clusters of tightly connected entities."
- **Method:** Louvain algorithm or similar
- **Expected:** Communities identified, visualized with colors
- **Timing:** 5 seconds

### Visualization Tips

- **Use NetworkX `spring_layout`:** Good default, shows clusters naturally
- **Color by community:** Use community detection to color-code nodes
- **Label nodes:** Show company/person names on visualization
- **Save image:** Save the graph visualization to disk for fallback

### Fallback Plan

**If LLM extraction is slow or fails:**
- Use precomputed triples (hardcoded or from file)
- Narration: "Extraction typically takes 10-20 seconds per document. I've precomputed it for time."
- Load and continue: `triples = json.load(open('precomputed_triples.json'))`

**If graph visualization is slow:**
- Use precomputed image
- Narration: "Let me show you the graph visualization. [Display image]."

**If community detection fails:**
- Skip it; show the basic graph
- Narration: "Community detection algorithms can be finicky. The core idea is clustering related entities."

### Transition Out

"Graph-based retrieval is powerful for relationship queries. But it requires building the graph first, which takes work. In real systems, you might use a hybrid: vector search for fast lookups, graphs for complex reasoning. Now let's look at newer patterns that are emerging."

---

## Demo 6: RAG System Comparison

**Notebook:** `notebooks/06_rag_comparison.ipynb`  
**Part of Lecture:** Part 6 (Emerging Patterns)  
**Timing:** 7 minutes  
**Expected Duration:** 5–6 minutes of computation + 1 minute of narration

### What You're Showing

1. **Load 5–10 test queries**
2. **Run through 3 RAG systems:**
   - Naive RAG
   - Better RAG
   - Agent-based RAG (or GraphRAG)
3. **Collect metrics:** Quality (manual score), Latency, Cost (tokens)
4. **Visualize comparison:** Table, charts, side-by-side answers
5. **Takeaway:** Each has tradeoffs; choose based on your constraints

### Pre-Demo Setup (1 minute)

1. Open Jupyter, `notebooks/06_rag_comparison.ipynb`
2. Restart kernel
3. **Important:** This demo runs all 3 systems. Expect 5–10 minutes of computation.
4. **Option:** Precompute results, load results instead of running live
   - If time is tight, use precomputed mode (faster, recommended)
   - If you want live, ensure 10+ minutes buffer

### Key Cells to Execute

**Cell 1:** Load test queries
- **Narration:** "I have 5 test queries that cover different complexities."
- **Example queries:**
  - Simple fact: "When was GPT-3 released?"
  - Ambiguous: "What's the latest on X?"
  - Multi-step: "How do X and Y compare?"
  - Synthetic: "Find papers comparing methods A and B"
- **Expected:** List of queries
- **Timing:** 1 second

**Cell 2:** Run Naive RAG on all queries
- **Narration:** "First, I'm running all queries through naive RAG."
- **Expected:** Answers for each query, with latency and token counts
- **Timing:** 15–30 seconds

**Cell 3:** Run Better RAG on all queries
- **Narration:** "Now, better RAG with reranking and query rewriting."
- **Expected:** Answers for each query, with latency and token counts
- **Timing:** 30–60 seconds (slower due to extra steps)

**Cell 4:** Run Agent-based RAG on all queries
- **Narration:** "Finally, agent-based RAG that can plan and refine retrieval."
- **Expected:** Answers for each query, with planning steps visible, latency and token counts
- **Timing:** 45–90 seconds (slowest, but most flexible)

**Cell 5:** Compare outputs for a single query
- **Query:** "How do diffusion models and transformers relate?"
- **Narration:** "Let's look at one query in detail. Here's what each system generated."
- **Expected:** 3 answers side-by-side (or one after another)
- **Visual:** Highlight differences (naive misses connection, better gets partial, agent synthesizes across papers)
- **Timing:** 2 seconds to display

**Cell 6:** Metrics comparison
- **Narration:** "Now let's look at the overall metrics: quality, latency, cost."
- **Table:**
  | System | Avg Quality (1-5) | Avg Latency (s) | Avg Cost (tokens) |
  |--------|------------------|-----------------|------------------|
  | Naive | 3.2 | 2.1 | 150 |
  | Better | 4.1 | 4.5 | 250 |
  | Agent | 4.6 | 8.2 | 400 |
- **Expected:** Table showing clear tradeoffs
- **Key moment:** "No winner. Quality improves, but so do latency and cost. You choose based on your constraints."
- **Timing:** 1 second

**Cell 7:** Visualization (optional)
- **Chart 1:** Quality vs. Latency (scatter or line)
- **Chart 2:** Cost vs. Quality (scatter)
- **Expected:** Visual showing tradeoff curve
- **Timing:** 5 seconds to render

### Key Insight to Emphasize

"There's no 'best' system. There's a tradeoff frontier. If you're serving millions of users, naive RAG might be right (fast, cheap). If you need the best answer for a few queries, agent RAG is worth the cost. Better RAG is the sweet spot for many production systems."

### Fallback Plan

**If live execution times out (>10 minutes total):**
- Stop and say: "This comparison is taking longer than expected. Let me show you precomputed results."
- Load precomputed results: `results = json.load(open('precomputed_comparison_results.json'))`
- Jump to metrics comparison and visualization
- Narration: "Here's what the comparison shows when run fully..."

**If individual systems hang:**
- Skip that system, focus on the other two
- Narration: "Agent RAG is complex and can be slow. For time, I'm focusing on naive and better RAG."

**If metrics table doesn't render:**
- Show as text or CSV
- Or display as screenshot

### Transition Out

"That wraps up the demos. You've seen how RAG evolved from naive to better to specialized patterns. The key is: **choose the right tool for your problem.** There's no one-size-fits-all. In the closing, we'll talk about how to make that choice."

---

## Post-Demo Notes

### If a Demo Fails Catastrophically

1. **Stay calm.** Say: "Let me show you the precomputed output for this one. [Display slide with expected results]."
2. **Acknowledge:** "In production, you'd debug this. [Briefly explain what went wrong]."
3. **Move on:** Don't spend >1 minute debugging. Time is precious.
4. **Learn:** After the lecture, reproduce the failure and fix it for next time.

### Time Management

- **Budget 7 minutes per demo** (execution + narration + fallback handling)
- **If running behind:** Skip optional demos (e.g., embedding model swap in Demo 2)
- **If way ahead:** Do extra queries or comparisons in comparison demo

### Q&A During Demos

- **Short answers only.** Save deep questions for the closing Q&A.
- **If asked "Why does this happen?"** briefly explain, but offer to discuss further after.
- **If asked "Can we modify the query?"** Yes, if it takes <30 seconds. Otherwise defer.

### Audience Engagement

- **Pause for reactions:** "Does anyone find this surprising?"
- **Invite predictions:** Before showing a failure mode, ask "What might go wrong here?"
- **Call out key moments:** "This is important: [key insight]"

### Recording & Sharing

- **If recording the lecture:** Let the audience know in advance
- **Screen recording:** Use OBS or QuickTime to capture Jupyter + audio
- **Privacy:** Ensure no API keys or private data in notebooks

---

## Contingency Contact

**If you encounter a technical issue:**

1. **Check README.md** for common setup issues
2. **See troubleshooting.md** for specific problems (GPU, CUDA, API keys, etc.)
3. **Use precomputed results** as immediate fallback
4. **Ask the audience:** "Anyone familiar with [tool]?" (crowdsource help)
5. **Move forward:** Don't get stuck; time is limited

---

## Summary: Demo Timing by Section

| Demo | Part | Notebook | Duration | Key Metric |
|------|------|----------|----------|-----------|
| 1 | Part 1 | 01_llm_evolution.ipynb | 5 min | Model instruction sensitivity |
| 2 | Part 3 | 02_embeddings_vectors.ipynb | 7 min | Embedding clustering visualization |
| 3 | Part 4 | 03_naive_rag.ipynb | 6 min | Failed retrieval example |
| 4 | Part 4 | 04_better_rag.ipynb | 6 min | Quality improvement vs. latency |
| 5 | Part 5 | 05_graphrag_example.ipynb | 7 min | Graph visualization & path finding |
| 6 | Part 6 | 06_rag_comparison.ipynb | 7 min | Tradeoff comparison table |

**Total demo time:** 38 minutes (fits in 180-minute lecture with buffer)

---

**End of Live Demo Plan**

Good luck with your lecture! Remember: the demos are illustrative, not perfect. Even if something breaks, you'll still make your point and engage your audience.
