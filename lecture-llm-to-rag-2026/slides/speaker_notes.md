# Speaker Notes: From LLMs to RAG and Beyond

## How to Use These Notes

These notes provide talking points, transitions, demo cues, and common audience questions for each section. Read them as a script (loosely), not word-for-word. The goal is to keep you on track, emphasize key insights, and handle transitions smoothly.

**Pacing tip:** Glance at notes between slides; don't read them on screen.

---

## PART 0: OPENING (10 minutes)

### Slide 1: Title Slide (30 seconds)

**Opening line (hook):**
"In the next 3 hours, I'm going to tell you a story about AI that isn't about making models bigger. It's about making them smarter by connecting them to the right information."

**Pause. Let it sink in.**

**Then:** Introduce yourself, the institution, and the broad goal. Keep it brief.

---

### Slide 2: The Core Question (1 min)

**Pose it dramatically:**
"Think about this: What changed between GPT-3 in 2020 and the AI systems you use today?"

**Let them think for a moment. Then offer options:**
- "Option A: We just stacked more GPU cores and threw more parameters at the problem."
- "Option B: We invented completely new training algorithms."
- "Option C: We got better at feeding models the information they actually need."

**Pause.**

**Reveal:** "The honest answer? Mostly C. And that's what this lecture is about."

**Why this matters:** Reframe expectations. Students often think "more parameters = better AI," but the real story is about context engineering. This opens their minds to the lecture's thesis.

---

### Slide 3: The Evolution Roadmap (1 min)

**Point to the timeline visually:**
"Look at this progression. Each era is marked not just by model size, but by new problems being solved."

**Walk through it:**
- 2017–2020: "Can we build general-purpose language models?" ✓
- 2022–2023: "Can we make them trustworthy, aligned, and usable?" ✓
- 2024–2026: "Can we make them aware of context and reason with it?" ← We are here

**Key line:**
"The frontier isn't about model size anymore. It's about what goes into the prompt."

---

### Slide 4: Lecture Roadmap (1 min)

**Narrative arc:**
"We're going to walk through 7 acts. Each one solves the same problem—context—in a new way. By the end, you'll understand why people are betting on Retrieval-Augmented Generation and why the next phase of AI isn't about bigger models."

**Visual:** Glance at the flowchart. Let them see the progression: LLMs → Retrieval → RAG → Graph → Agents → Systems.

**Expectation-setting:** "We'll have live demos. Bring your questions. And remember: there's no 'best' pattern—only the best one for your problem."

---

## PART 1: EARLY LLMs TO FRONTIER MODELS (25 minutes)

### Slide 5: Transformers & Attention (2 min)

**Start with a concrete question:**
"How does a language model read a sentence? Does it read left-to-right like you and me?"

**Pause for response (or rhetorically): "Nope. It uses something called self-attention. All at once."**

**Explain (simply):**
"Self-attention lets the model ask itself: 'For every word, which other words are most relevant?' It does this in parallel, for all words, all at the same time. That's the breakthrough of the Transformer."

**Why you're mentioning this:**
"This matters for understanding RAG later. When we feed a model 10 retrieved documents, self-attention is what lets it focus on the important parts."

**Visual callout:**
"Notice this in the attention diagram: The model doesn't read linearly. It can attend to any position, any time."

**Key insight:**
"Parallel processing + long-range dependency. That's the recipe."

---

### Slide 6: GPT-3: In-Context Learning (2 min)

**Frame the breakthrough:**
"In 2020, OpenAI released GPT-3. People were shocked, not because it was big—175 billion parameters, huge—but because of something called in-context learning."

**What's in-context learning?**
"You show the model a few examples in the prompt, and it learns from them. No retraining. No fine-tuning. Just: 'Here's an example. Here's another. Now do it.'"

**Demo with words:**
"Imagine I say: 'French word for dog is chien. French word for cat is chat. French word for car is?' GPT-3 would say 'voiture.' It learned the pattern from the context."

**Implication:**
"The prompt became the teacher. That's why context matters so much. For GPT-3, the context window was 2,000 tokens. For modern models, it's 100,000+."

**Segue:**
"As context grew, the question became: 'What should we put in there?' That's RAG."

---

### Slide 7: InstructGPT & RLHF (2 min)

**The problem:**
"GPT-3 was powerful, but it had issues. It would hallucinate facts. It would ignore your instructions. It had subtle biases."

**The solution:**
"InstructGPT introduced something called RLHF—Reinforcement Learning from Human Feedback. Here's how it works in plain English:"

**Walk through the 3 steps:**
1. "First, you fine-tune the model on instruction examples."
2. "Then, you train a 'reward model'—a neural net that learns what humans prefer."
3. "Finally, you use reinforcement learning to push the model toward high-reward outputs."

**Why it matters for RAG:**
"RLHF taught models to follow instructions precisely. When we say 'Answer only based on the following documents,' an RLHF-trained model is more likely to listen."

**Historical note:**
"ChatGPT (November 2022) was essentially GPT-3.5 + RLHF. That's why it felt so much more usable."

---

### Slide 8: GPT-4 & Frontier Capabilities (2 min)

**What changed in GPT-4?**
"Released March 2023. Multimodal—takes text and images. Longer reasoning chains. Fewer hallucinations when constrained."

**Show a capability:**
"GPT-4 can read a document, analyze an image in it, and reason across both. That's hard."

**But the caveat:**
"It still has a knowledge cutoff. It doesn't have real-time access to the internet. It doesn't know about your private documents. And here's the key insight for this lecture: even with a 32K token context window, that's not infinite."

**Transition:**
"As models got better, the problem shifted. It wasn't 'Can the model understand?' but 'Does it have the right information to answer?'"

---

### Slide 9: The Frontier Model Landscape (2 min)

**Current state (2026):**
"We're in an interesting moment. Multiple frontier models exist, and they're all good. GPT-5.4 from OpenAI, Gemini 3.1 from Google, Claude Opus 4.6 from Anthropic, and open-source models like Llama 3.3 are competitive."

**The plot twist:**
"Open-source models are catching up fast. You don't always need to pay for GPT-4 anymore."

**What this means for you:**
"The bottleneck isn't the model. It's the context. How do you get the right information into the model?"

**Chart callout:**
"Notice on this matrix: Raw capability differences are shrinking. But retrieval quality differences are huge."

---

### Slide 10: The Scaling Plateau & Context Window Expansion (2 min)

**The observation:**
"There's a law in AI called scaling laws: Bigger model, better performance. But it's not a straight line. The gains diminish. We're hitting limits."

**So what's the frontier now?**
"Instead of more parameters, frontier models focus on: longer context windows (100K tokens instead of 4K), better reasoning with chain-of-thought, multimodality, tool use, agentic planning."

**The implication for RAG:**
"Longer context means we can stuff more documents into the prompt. But that's not always good—there's 'lost in the middle' where the model ignores text in the center. Quality over quantity."

---

### Demo 1: Early LLM Evolution (5 min) [Notebook: 01_llm_evolution.ipynb]

**Transition line:**
"Let me show you this concretely. I'm going to load a model and show you in-context learning in action."

**What you're doing:**
1. Load a pretrained LLM (e.g., Llama or GPT-2 if offline; or GPT-4 if API available)
2. Show: Same query with no examples vs. with examples
3. Show: Instruction sensitivity (detailed prompt vs. vague prompt)

**Key moment to highlight:**
"See how the same model gives completely different answers based on what's in the prompt? This is in-context learning. The prompt is the teacher."

**If demo fails:**
"Let me show you the precomputed output instead. [Display slide with expected outputs]. This is what you'd see—notice the difference in output quality and length."

**Segue out:**
"Great. So models are good at learning from context. The question becomes: What context should we give them? That's where retrieval comes in. Let's move to the next section."

---

## PART 2: MULTIMODAL & PRODUCTIZATION (15 minutes)

### Slide 11: Beyond Text (1.5 min)

**The shift:**
"For years, LLMs meant language models—just text. But starting in 2023, models started taking images, audio, even video."

**Examples (keep them grounded):**
"GPT-4V can read a table in an image, understand its structure, and answer questions about it. Gemini can watch a video clip and summarize it."

**Implication for RAG:**
"Retrieval now has to span modalities. If your knowledge base has documents, images, and tables, how do you retrieve all of them together?"

**Don't oversell:**
"This is emerging. For most production RAG systems today, we're still text-focused. But it's coming."

---

### Slide 12: Productization Challenges (2 min)

**Real talk:**
"Frontier models are amazing in the lab. But in production, they're messy."

**Challenges (count them off):**
1. "Hallucinations: They make up facts."
2. "Cost: Every token costs money. A long query + retrieval could be expensive."
3. "Latency: Users want answers in 500ms. A frontier model might take 2 seconds."
4. "Consistency: Same question twice, slightly different answer."
5. "Safety & bias: Training data artifacts show up."

**Key line:**
"This is why RAG exists. By grounding the model in actual data, we reduce hallucination risk."

---

### Slide 13: LLMs in Production Systems (1.5 min)

**Important framing:**
"LLM is not a standalone oracle. It's one component."

**Typical flow:**
"User input → Intent detection → Retrieve relevant docs → LLM generates response → Validate → Return."

**Real example:**
"A customer support chatbot: Question comes in, system identifies: 'This is about billing.' Retrieves billing docs. Feeds to LLM. LLM drafts response. Gets validated by guardrails. Returns to customer."

**Key insight:**
"The LLM is the reasoning engine. Retrieval, validation, and orchestration are just as important."

---

### Slide 14: The Product Question (1 min)

**Framework to share:**
"Should we use an LLM for this task? Ask yourself:"
- "Is the output semi-creative or fuzzy?" → LLM is good
- "Is it deterministic or binary?" → LLM might be overkill
- "Is accuracy paramount?" → Use LLM but with guardrails"

**Segue:**
"With that context, let's talk about where RAG fits in product strategy."

---

### Slide 15: Staying Abreast of New Models (1 min)

**Honesty:**
"New frontier models drop every 3–6 months. It's exhausting to keep up."

**Strategy:**
"Build abstractions. Use LangChain or LiteLLM so you can swap models without rewriting code. That way, when GPT-6 comes out, you upgrade with a config change."

**Practical:**
"When should you upgrade? When the model's capability jump matters for your use case. Otherwise, cost savings might drive it."

---

## PART 3: WHY RETRIEVAL EXISTS (20 minutes)

### Slide 16: The Private Data Problem (1.5 min)

**Concrete example:**
"I ask ChatGPT: 'What's in our company's Q3 2025 earnings report?'"

**What happens:**
"ChatGPT says: 'I don't have access to that.' Why? Because that document was never in its training data. It's private."

**The general problem:**
"Every company has documents—internal memos, contracts, databases, emails—that the model has never seen. Without retrieval, the model is blind to your data."

**The solution:**
"RAG: Retrieve your documents, feed them to the model, let it reason over them."

---

### Slide 17: Knowledge Cutoff (1 min)

**Concrete:**
"GPT-4's knowledge stops in April 2024. But it's April 2026 now. A lot has happened."

**Use case:**
"User asks: 'What's the latest on AI regulation in the EU?' Model can't answer from memory. But if we retrieve recent news articles, it can synthesize an answer."

**Key insight:**
"RAG bypasses the knowledge cutoff problem. Retrieval brings real-time data in."

---

### Slide 18: Embeddings: Semantic Search (3 min)

**Start with the problem:**
"Traditional search uses keywords. You search 'car,' it finds documents with the word 'car.' But it misses 'vehicle.'"

**The breakthrough:**
"What if we represented each document and query as a vector—a list of numbers—such that similar meanings are close in space?"

**How embeddings work (intuitive):**
"An embedding model reads a sentence and outputs a vector. Two semantically similar sentences get close vectors. This lets us do similarity search in vector space."

**Example (concrete):**
"'Best machine learning paper' and 'Top ML research' are different words but similar meaning. Their embeddings would be close. Traditional search would miss the connection. Embedding-based search wouldn't."

**Visual moment:**
"Look at this embedding space [point to visualization]. Documents cluster by topic. Close clusters = similar meaning."

**Tradeoff:**
"Downside: Embeddings can be expensive to compute, and quality depends on the embedding model. But the results are better."

---

### Slide 19: Vector Search & Similarity Metrics (2 min)

**The mechanics:**
"Once you have embeddings, how do you find similar documents?"

**Cosine similarity:**
"Most common. It measures the angle between vectors. Values from -1 to 1. Closer to 1 = more similar."

**Why cosine?**
"It's invariant to magnitude. A long document and short document can have the same high similarity if the direction is the same. That's what we want."

**The search process:**
1. "Embed the query"
2. "Find K nearest neighbors in the database"
3. "Return the top-K documents"

**Efficiency:**
"Naive search is O(n)—check every document. But FAISS uses approximate nearest neighbor, so it's O(log n). Fast."

**Don't go too deep:** Just mention FAISS, ANN, complexity. You'll cover implementations later.

---

### Slide 20: FAISS and Vector Databases (1.5 min)

**FAISS (Facebook AI Similarity Search):**
"A library for fast similarity search on GPU or CPU. Super optimized."

**Vector databases:**
"Chroma, Weaviate, Pinecone, Milvus—full systems that store embeddings, handle metadata, persistence."

**Tradeoff:**
"FAISS is simpler, fast, great for prototyping. Vector DBs add features like filtering, scaling, real-time updates. Pick based on your needs."

**For this lecture:**
"We'll use Chroma because it's easy to set up and works great for demos."

---

### Slide 21: Embedding Quality Matters (1 min)

**Critical point:**
"Garbage embeddings → garbage retrieval. The embedding model is crucial."

**Options:**
- "Sentence-BERT: Free, open-source, okay quality"
- "OpenAI text-embedding-3-large: Expensive, highest quality"
- "Domain-specific models: Needed if your docs are specialized (legal, medical)"

**Real impact:**
"Swapping embedding models can double or halve your retrieval quality. It's not an afterthought."

---

### Slide 22: When is Retrieval Necessary? (1 min)

**Decision tree (rapid-fire):**
- "Is your knowledge base huge and dynamic?" → Retrieval needed
- "Is knowledge proprietary/private?" → Retrieval only option
- "Is accuracy critical?" → Retrieval reduces hallucination
- "Is the context window small?" → Retrieval helps prioritize
- "Is the knowledge in the model's training data?" → Might not need retrieval

**Honesty:** "Retrieval isn't free. It adds latency and complexity. Use it when the benefit justifies the cost."

---

### Demo 2: Embeddings & Vector Search (7 min) [Notebook: 02_embeddings_vectors.ipynb]

**Transition:**
"Alright, let's see embeddings in action."

**What you're doing:**
1. Load Sentence-BERT
2. Embed sample documents ("machine learning", "deep learning", "neural networks", etc.)
3. Embed a query: "best machine learning paper"
4. Find nearest neighbors
5. Visualize in 2D (t-SNE or UMAP)

**Running it:**
"Watch this. I'm embedding documents... [run cell]. See the similarity scores? The top results are what you'd expect."

**Key moment:**
"Now let me swap the embedding model to something else [swap to different model]. Same documents, same query, different results. That's how sensitive retrieval is to the embedding model."

**Visualization:**
"In this 2D projection, you can see the documents cluster by topic. Papers on 'machine learning' are together. Papers on 'computer vision' are in a different cluster. The model learned the relationships from text alone."

**If demo fails:**
"Let me show you the precomputed results. [Show slide with embedding visualization and retrieval results]. Notice how the results change if you use a different embedding model."

**Segue:**
"Great. So we can retrieve relevant documents based on semantics. The next question: How do we use those documents to generate answers? That's RAG."

---

## PART 4: RAG (30 minutes)

### Slide 23: What is RAG? (1.5 min)

**Simple definition:**
"Retrieval-Augmented Generation. You retrieve relevant documents, then augment the LLM prompt with them, then let it generate an answer."

**Why it's important:**
"It grounds the model in real data, reducing hallucinations and improving factual accuracy."

**Expectation:**
"RAG isn't a magic bullet. It has failure modes. But done well, it's powerful."

---

### Slide 24: Naive RAG Architecture (1.5 min)

**Walk through the steps:**
1. "Embed the user query"
2. "Retrieve top-K documents from vector DB"
3. "Stuff them into the LLM prompt"
4. "LLM generates answer based on the documents"

**Code-like pseudocode:**
```
docs = retrieve(query, k=5)
answer = llm(f"Answer using: {docs}\nQ: {query}")
```

**First impression:**
"Looks simple, right? Elegant. Ship it!"

**But wait...**
"It's not quite that simple. Let me show you where it breaks."

---

### Slide 25: Naive RAG Failure Modes (2.5 min)

**Go through each failure mode with examples:**

1. **Missed retrieval:**
   - "User asks: 'What's the latest news on AI safety?'"
   - "System searches for 'safety' and finds old docs about industrial safety. Misses AI news."
   - "Why: Query was ambiguous; embeddings didn't catch the intent."

2. **Rank bias:**
   - "Relevant doc is at position #7; system only asks for top-5."
   - "Answer is garbage because key info was just outside the window."

3. **Ambiguous query:**
   - "User: 'When was it invented?' What's 'it'? System doesn't know; retrieves wrong thing."

4. **Hallucination despite retrieval:**
   - "Retrieved docs say X, but LLM says Y. Model just makes stuff up anyway."
   - "Why: Model didn't pay attention to docs, or docs were contradictory."

5. **Redundancy:**
   - "Top-5 results are all saying the same thing. Wasted tokens."

**Visual:**
"Each failure mode has a corresponding fix. We'll talk about those next."

**Key insight:**
"Naive RAG is a starting point. Real systems need safeguards."

---

### Slide 26: Better RAG: Query Rewriting (1.5 min)

**Problem reminder:**
"Query embedding might not capture intent well."

**Solution:**
"Use the LLM itself to rewrite the query for clarity before embedding."

**Example flow:**
- User: "When?"
- Rewrite step: LLM infers context, outputs: "What is the date of the latest AI safety breakthrough?"
- Embed and retrieve the rewritten query
- Much better results

**Benefit:**
"Improves retrieval recall without changing the retrieval algorithm."

**Cost:**
"One extra LLM call. Usually worth it."

---

### Slide 27: Better RAG: Fusion & Ranking (2 min)

**Problem:**
"Single embedding might miss the mark."

**Solution 1: Multi-retriever fusion**
"Use BM25 (keyword search) AND semantic search. Fuse the rankings."

**Solution 2: Reranking**
"Retrieve top-20 with fast method, then rerank with slower, better ranker (cross-encoder)."

**Solution 3: RRF (Reciprocal Rank Fusion)**
"Combine rankings mathematically. If BM25 says Doc A is #1 and semantic says Doc C is #1, RRF compromises."

**Result:**
"More robust. Handles edge cases better."

---

### Slide 28: Better RAG: Lost in the Middle (1.5 min)

**The finding (Liu et al., 2023):**
"LLMs don't weight all positions equally. Documents in the middle of a long context get less attention."

**Why:**
"Attention mechanism; models focus more on start and end of sequences."

**Implications:**
"If you stuff 10 documents in a prompt, the crucial info in the 5th document might get ignored."

**Solutions:**
1. "Shorter context: Include fewer documents, but make them count."
2. "Reorder: Put important docs first and last."
3. "Better chunking: Break documents into meaningful pieces, not arbitrary token boundaries."

**Real impact:**
"This matters. It's not theoretical; it happens in production."

---

### Slide 29: Better RAG: Iterative Refinement (1.5 min)

**Problem:**
"One round of retrieval might not be enough."

**Solution:**
"Use chain-of-thought. Let LLM reason, ask follow-up questions, refine retrieval."

**Example:**
"Q: 'How do diffusion models and transformers relate?' 
- Retrieve papers on diffusion
- Retrieve papers on transformers
- Ask: 'Are there papers comparing both?'
- Retrieve comparison papers
- Synthesize answer"

**Benefit:**
"Handles multi-step, complex questions naturally."

**Cost:**
"Multiple LLM calls, higher latency."

---

### Slide 30: Better RAG: Hybrid Retrieval (1 min)

**Don't choose, combine:**
"Semantic search is great for capturing meaning. Keyword search is great for exact matches and proper nouns."

**Example:**
"Query: 'Claude 3 vs. GPT-4'
- Semantic search finds papers on 'AI comparison'
- Keyword search finds docs with exact strings 'Claude' and 'GPT-4'
- Combine both sets
- Better results"

**Implementation:**
"Harmonic mean of the two rankers."

---

### Slide 31: Evaluating RAG Systems (2 min)

**Metrics:**
- "NDCG, MRR, MAP: How good are retrieved results ranked?"
- "ROUGE, METEOR: How good is generated text?"
- "Human eval: Most important. Show results to people; do they say 'good answer'?"

**Practical approach:**
"Sample 20–50 queries. Judge each answer manually. Track success rate. Use that to drive improvements."

**What NOT to do:**
"Don't just check if the model's answer matches a reference. Answers can be right for the wrong reasons (or hallucinated)."

---

### Demo 3: Naive RAG (6 min) [Notebook: 03_naive_rag.ipynb]

**Setup:**
"I'm going to build a basic RAG system from scratch."

**Steps:**
1. Load sample documents (news articles, Wikipedia excerpts)
2. Embed them with Sentence-BERT, store in Chroma
3. User query: "What is the latest on AI safety?"
4. Retrieve top-3 docs
5. Generate answer with an LLM (local or API)

**During execution:**
"Watch the retrieval step. It's finding documents... [pause for results]. These are the top-3. Now the LLM reads them and generates an answer."

**Key moment to highlight:**
"See how the answer is grounded in the documents? That's RAG. But notice something: [point out a failure or limitation]. The 4th document actually had better info, but it wasn't in the top-3. This is where better RAG comes in."

**If the demo fails:**
"Let me show you the precomputed output. [Show slide]. The LLM used these documents and generated this answer. Notice the quality."

---

### Demo 4: Better RAG (6 min) [Notebook: 04_better_rag.ipynb]

**Transition:**
"Now let's upgrade. Same query, better techniques."

**What you're adding:**
1. Query rewriting
2. Retrieval fusion (BM25 + semantic)
3. Reranking with a cross-encoder

**During execution:**
"First, the query is rewritten for clarity. Then we retrieve with two methods. Then we rerank. Finally, generate."

**Key moment:**
"Compare the answers. [Show naive vs. better side-by-side]. Better RAG gives a more complete answer. The retrieved documents are more relevant. This is what you get by being thoughtful about the pipeline."

**Note:**
"The latency went up slightly because we have more steps. But the quality improvement is worth it."

---

## PART 5: STRUCTURED CONTEXT (20 minutes)

### Slide 32: The Flat Retrieval Problem (1.5 min)

**Limitation of naive/better RAG:**
"Documents are treated as independent chunks. Relationships between them are invisible."

**Example:**
"Query: 'Who is the CEO of the company mentioned in the SEC filing?'"
- Naive RAG: Retrieves the filing, maybe mentions the CEO by name, maybe doesn't.
- Better: Knows "Company X filing" references "CEO Y" as a fact, directly accessible.

**The solution:**
"Use structured data—graphs, knowledge bases—to make relationships explicit."

---

### Slide 33: Knowledge Graphs Basics (2 min)

**Simple explanation:**
"A graph has nodes (things) and edges (relationships)."

**Example:**
"Nodes: Elon Musk (person), Tesla (company), PayPal (company)
Edges: Elon Musk —works_at→ Tesla, Elon Musk —founded→ PayPal"

**Why graphs:**
"Relationships are explicit. You can query directly: 'Who works at Tesla?' Answer: Elon Musk."

**Contrast with documents:**
"In a document, it's hidden in text. The model has to infer it. With a graph, it's explicit."

---

### Slide 34: Graph Databases & Query (1.5 min)

**Tools:**
"Neo4j uses Cypher. Apache uses Gremlin. Both are query languages for graphs."

**Example query (Cypher):**
```
MATCH (c:CEO) -[works_at]-> (company)
RETURN c.name, company.name
```

**What it does:**
"Find all CEOs and the companies they work at."

**Why it matters:**
"Graph queries are much more natural for relationship questions than keyword search."

**Downside:**
"You have to build the graph first. That requires structured data or LLM extraction."

---

### Slide 35: Constructing Graphs from Text (2 min)

**Three approaches:**

1. **Manual:**
   - Experts define schema, annotate docs
   - Slow but accurate

2. **Semi-automatic:**
   - LLM extracts candidate triples
   - Humans validate
   - Middle ground

3. **Full LLM:**
   - "Given this text, extract all entities and relationships"
   - Fast but error-prone

**Example:**
"Text: 'Alice founded TechCorp in 2015.'
Extracted triple: (Alice, founded, TechCorp) with attribute year=2015"

**Reality:**
"LLM extraction makes mistakes. You need validation. Or you accept lower accuracy."

---

### Slide 36: GraphRAG (5 min)

**The paper:**
"Microsoft, 2024: 'From Local to Global: A Graph RAG Approach to Query-Focused Summarization'"

**The idea:**
"Instead of flat vector search, organize documents into a hierarchical knowledge graph with community summaries."

**Process (simplified):**
1. Extract all entities & relationships from docs
2. Build knowledge graph
3. Identify communities (clusters of related entities) using graph algorithms
4. Summarize each community
5. At query time: Find relevant communities → fetch summaries → feed to LLM

**Result:**
"Better answers for high-level, synthesis questions. Worse for specific fact queries."

**Visual:**
"Show a graph with communities highlighted. The LLM sees both the fine-grained entities and the high-level themes."

**Trade-off:**
- "Naive RAG: Fast, good for facts, bad for synthesis."
- "GraphRAG: Slower setup, good for synthesis, bad for speed."

---

### Slide 37: GraphRAG vs. Naive RAG (1.5 min)

**Comparison table:**
| | Naive RAG | GraphRAG |
|---|---|---|
| Speed | Fast | Slower (index building) |
| Good for | Specific facts | Cross-document themes |
| Setup | Easy | Complex |
| Retrieval quality | Chunk-level | Community-level |

**When to use each:**
- "Use naive RAG if: Queries are specific facts and your docs are independent"
- "Use GraphRAG if: Queries require synthesis across documents"

---

### Slide 38: Beyond Graphs (1.5 min)

**Other structured approaches:**
1. "Hierarchical retrieval: Folders → docs → chunks"
2. "Table-based: For structured data (CSVs, databases)"
3. "Hybrid: Graph + vector search together"
4. "Agent-based: Let LLM reason over structured data"

**Emerging:**
"LLM-based agents that can query structured data, execute code, call APIs. That's the frontier."

---

### Slide 39: When to Use Structured Retrieval (1 min)

**Decision:**
"Are you retrieving facts or relationships?"
- "Facts: 'When was X founded?' → Vector search is fine"
- "Relationships: 'How are X and Y connected?' → Graph is better"
- "Synthesis: 'What are the implications of X on Y?' → Graph + reasoning"

---

### Demo 5: Graph-Based Retrieval (7 min) [Notebook: 05_graphrag_example.ipynb]

**Setup:**
"Let me build a simple knowledge graph from documents."

**Steps:**
1. Load documents (e.g., about companies and founders)
2. Extract entities & relationships (using LLM or hand-coded)
3. Build graph with NetworkX
4. Query the graph

**Visualization:**
"Here's the graph. [Show graph image]. Nodes are companies and people. Edges are relationships. You can see clusters."

**Query example:**
"Q: 'How are Company A and Company B related?'
- Naive RAG: Searches vector space, might not find connection
- Graph: Traverses edges, finds shared founders, investors, etc."

**Key moment:**
"Different answer. Graph-based is more accurate for this type of question."

**If demo fails:**
"Let me show you the precomputed graph. [Show visualization]. And the query results. [Show side-by-side comparison]."

---

## PART 6: EMERGING PATTERNS (20 minutes)

### Slide 40: Corrective RAG (CAG) (2.5 min)

**The problem:**
"Retrieved documents might not actually be relevant or correct."

**The solution:**
"Use the LLM to evaluate and correct."

**Flow:**
1. Retrieve docs
2. LLM assesses: "Is this sufficient to answer?"
3. If no: Do web search, retrieve more, ask clarifying question
4. If yes: Generate answer

**Example:**
"Query: 'Who won the 2026 World Cup?'
- Retrieve docs
- LLM says: 'These docs are from 2024. I need more current info.'
- System does web search
- Retrieve 2026 results
- Generate answer"

**Implementation:**
"Use the LLM's confidence signal or a separate classifier."

**Paper:** "Corrective Retrieval Augmented Generation" (Yan et al., 2024)

---

### Slide 41: Self-Adaptive RAG (2 min)

**Idea:**
"RAG system learns what works and adapts."

**Examples:**
- "Simple query → retrieve K=3 docs; complex query → retrieve K=10"
- "Detect query type, route to specialized retriever"
- "Track success rate; adjust parameters"

**Status:**
"Research-ish, some commercial adoption. Not yet mature."

**Appeal:**
"Efficiency + quality without manual tuning."

---

### Slide 42: Agent-Based RAG (2.5 min)

**Concept:**
"Instead of a fixed RAG pipeline, let an LLM agent plan and execute retrieval."

**Example flow:**
- Q: "Summarize recent AI safety news, emphasizing regulatory changes."
- Agent thinks: "I need to find AI safety news AND regulatory updates."
- Plans: Search news articles, then regulations, then synthesize
- Executes: Retrieves both types
- Generates: Synthesis

**Tools:**
"ReAct (Reasoning + Acting), Tree-of-Thoughts, LangChain agents."

**Benefit:**
"Handles complex, multi-step queries naturally."

**Cost:**
"More LLM calls, higher latency, more complex to debug."

---

### Slide 43: LLM Wiki (2 min)

**Vision (Karpathy, 2023):**
"Instead of 'retrieve → generate,' use 'query LLM index directly.'"

**Idea:**
"Fine-tune or in-context-learn an LLM on your knowledge base. It becomes the index."

**Advantage:**
"Can capture cross-document relationships, reasoning. More flexible."

**Disadvantage:**
"Requires training. Hallucination is still a risk."

**Status:**
"Experimental. Shows promise but not yet dominant."

**When relevant:**
"When you have a stable, well-defined knowledge base and can afford training."

---

### Slide 44: Comparison Table (2 min)

**Visual: Big comparison matrix**

| Pattern | Best For | Setup | Speed | Accuracy |
|---------|----------|-------|-------|----------|
| Naive RAG | Simple facts | Easy | Fast | Moderate |
| Better RAG | Accurate facts | Moderate | Moderate | Good |
| GraphRAG | Synthesis, relationships | Hard | Slow | Excellent |
| CAG | Uncertain contexts | Moderate | Moderate | Good |
| Agent RAG | Complex reasoning | Hard | Slow | Very Good |
| LLM Wiki | Domain-specific QA | Hard | Fast | Good |

**Takeaway:**
"No silver bullet. Choose based on your problem."

---

### Slide 45: Multimodal RAG (1 min)

**Emerging trend:**
"RAG, but with images, tables, charts, videos."

**Challenge:**
"Embedding images and text together."

**Emerging tools:**
"CLIP, vision transformers for cross-modal search."

**Reality:**
"Still developing. For most production systems, text-only RAG is the norm."

---

### Slide 46: Staying Current (1 min)

**How to keep up:**
"New papers every month. It's exhausting."

**Strategy:**
- "Follow researchers on Twitter (Karpathy, Thawani, etc.)"
- "Watch for papers in EMNLP, NeurIPS, ICLR"
- "Read benchmarking studies; they often compare approaches"
- "Test new ideas on your own data before adopting"

**Honesty:**
"Most new patterns don't stick. Be skeptical of hype. Evaluate rigorously."

---

### Demo 6: RAG System Comparison (7 min) [Notebook: 06_rag_comparison.ipynb]

**Setup:**
"I'm going to run the same questions through 3 RAG systems and compare."

**Systems:**
1. Naive RAG (quick retrieval)
2. Better RAG (reranking + fusion)
3. Agent-based (planning + multi-step retrieval)

**Metrics:**
"For each system, I'm measuring: quality of answer, latency, cost (tokens)."

**Key moment:**
"Look at the tradeoffs. Naive RAG is fastest but sometimes wrong. Agent RAG is slowest but usually right. Better RAG is a good middle ground."

**Conclusion:**
"You have to balance quality, speed, and cost based on your use case."

**If demo fails:**
"Let me show you the precomputed comparison. [Show table with results]. Notice the tradeoffs."

---

## PART 7: CLOSING (10 minutes)

### Slide 47: Key Takeaways (2.5 min)

**Recap the thesis:**
"Remember the opening question: What changed in AI? Not bigger models. Better context."

**Five takeaways:**
1. **"Context is king."** Feeding the right information matters more than raw model capacity.
2. **"No silver bullet."** Each RAG pattern solves different problems. Choose based on constraints.
3. **"Evaluate rigorously."** Don't assume. Benchmark on your data.
4. **"Hybrid is standard."** Real systems combine semantic + keyword, graph + vector, etc.
5. **"Keep it simple first."** Start with naive RAG, add complexity only when needed.

**Emphasis:**
"The industry is still figuring out RAG. There's room for innovation. Your insights matter."

---

### Slide 48: Architecture Decision Framework (2 min)

**Walk through the decision tree verbally:**

"Ask yourself these questions:

1. **Do I need current or private data?** If yes, retrieval is essential.
2. **Are my queries simple facts or complex relationships?** Vector DB for facts, graph for relationships.
3. **Is my retrieval sometimes wrong?** Add reranking or CAG.
4. **Do I need reasoning over multiple sources?** Use an agent.
5. **Is hallucination my top concern?** Evaluate rigorously, ground in data.

Based on your answers, you'll know which pattern fits."

**Visual:** Flowchart on slide.

---

### Slide 49: Staying Ahead (1 min)

**Practical advice:**
"1. **Read, but stay skeptical.** Not every new paper is a breakthrough.
2. **Test on your data.** Benchmarking matters; generalization is hard.
3. **Iterate.** No RAG system is 'done.'
4. **Update dependencies, but don't chase every trend.**
5. **Remember: Best is the one that solves YOUR problem.**"

**Honesty:**
"This field moves fast. But the fundamentals—retrieval, ranking, evaluation—will stick around."

---

### Slide 50: Q&A & Closing (1 min)

**Transition:**
"Alright, let's open it up. Questions?"

**Prepare for common ones:**
- "What about fine-tuning vs. RAG?" → Complement each other; both have roles.
- "Is retrieval expensive?" → Can be. Optimize embedding models, rerank carefully.
- "When does RAG fail?" → When retrieval is bad or query is ambiguous.

**Offer follow-up:**
"I'm happy to chat more. [Share contact info]. There's also the reference list [point to slides/references.md]."

**Final sentiment:**
"This is an exciting time in AI. You now understand the backbone of production systems. Go build something."

---

## General Tips

- **Pacing:** Don't rush. Let key ideas sink in. Silence is okay.
- **Transitions:** Use the "Now let's see this..." cue before demos. It signals a mode shift.
- **Engagement:** Pause mid-section to ask the audience: "Why do you think this matters?" or "What's a downside?"
- **Humility:** If you don't know an answer, say so. "Great question, I'll look that up" is fine.
- **Demos:** If one fails, move on. "Let me show you the precomputed output" keeps flow.
- **Energy:** This is 3 hours. Vary your energy. Slides can be calm; demos can be exciting.

---

**End of Speaker Notes**
