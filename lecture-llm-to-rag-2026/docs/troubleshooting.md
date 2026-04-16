# Troubleshooting Guide

This document addresses common issues encountered when running the lecture notebooks and demos. Each section covers a specific problem, root cause, and solution.

---

## Table of Contents

1. [Environment & Installation](#environment--installation)
2. [GPU & Hardware](#gpu--hardware)
3. [Model Downloads & Caching](#model-downloads--caching)
4. [Package Conflicts](#package-conflicts)
5. [Jupyter & Notebook Issues](#jupyter--notebook-issues)
6. [API Key Issues](#api-key-issues)
7. [Embedding & Vector Search](#embedding--vector-search)
8. [LLM Generation](#llm-generation)
9. [Visualization & Display](#visualization--display)
10. [Network & Firewall](#network--firewall)
11. [Performance & Timeout](#performance--timeout)

---

## Environment & Installation

### Problem: ModuleNotFoundError (e.g., `No module named 'langchain'`)

**Root cause:** Package not installed or virtual environment not activated.

**Solution:**

1. **Verify virtual environment is active:**
   ```bash
   which python  # Should show path to venv/bin/python
   ```
   If not, activate:
   ```bash
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Reinstall dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Check for typos:**
   - `langchain` (not `lang-chain` or `langChain`)
   - `sentence_transformers` (not `sentence-transformers` in imports)

4. **If specific package fails:**
   ```bash
   pip install langchain==0.1.0  # Pin to known-good version
   ```

### Problem: Version conflict (e.g., `langchain-core==0.1.0 conflicts with langchain==0.2.0`)

**Root cause:** Incompatible package versions.

**Solution:**

1. **Clear pip cache:**
   ```bash
   pip cache purge
   ```

2. **Install from scratch:**
   ```bash
   rm -rf venv
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **If a specific package is incompatible, pin versions explicitly:**
   Edit `requirements.txt`:
   ```
   langchain==0.1.0
   langchain-community==0.0.20
   langchain-openai==0.0.10
   ```

### Problem: Python version mismatch (e.g., `Python 3.7 detected, 3.8+ required`)

**Root cause:** System Python is older than required.

**Solution:**

1. **Check Python version:**
   ```bash
   python --version
   ```

2. **Install Python 3.8+:**
   - macOS: `brew install python@3.11`
   - Ubuntu: `sudo apt-get install python3.11 python3.11-venv`
   - Windows: Download from python.org

3. **Create venv with specific version:**
   ```bash
   python3.11 -m venv venv
   ```

---

## GPU & Hardware

### Problem: GPU not detected (`cuda: No CUDA runtime found`)

**Root cause:** NVIDIA drivers not installed or CUDA toolkit missing.

**Solution:**

1. **Check for GPU:**
   ```bash
   nvidia-smi  # Should list GPU if available
   ```
   If command not found, NVIDIA drivers need installation.

2. **Install NVIDIA drivers:**
   - macOS: GPU support varies; check if using M1/M2 (different path)
   - Ubuntu: `sudo apt-get install nvidia-driver-530`
   - Windows: Download from NVIDIA website

3. **Install CUDA (optional, for faster embedding/search):**
   ```bash
   # For CPU-only, skip this; it just runs slower
   ```

4. **For demos, CPU is fine.** Embedding with CPU takes ~2–5 seconds; GPU is <1 second. Not critical for a lecture.

5. **Use CPU explicitly in code:**
   ```python
   model = SentenceTransformer('all-MiniLM-L6-v2')  # Auto-selects CPU if CUDA unavailable
   # Or explicitly:
   model = SentenceTransformer('all-MiniLM-L6-v2', device='cpu')
   ```

### Problem: Out of memory (OOM) error during embedding

**Root cause:** Vector DB or model is too large for available RAM.

**Solution:**

1. **Check available memory:**
   ```bash
   free -h  # Linux/macOS
   # or on Windows: Task Manager → Performance → Memory
   ```

2. **Reduce dataset size:**
   Edit notebook:
   ```python
   documents = documents[:100]  # Use only first 100 docs instead of all
   ```

3. **Use smaller embedding model:**
   ```python
   # Instead of:
   model = SentenceTransformer('all-mpnet-base-v2')  # 420M params
   # Use:
   model = SentenceTransformer('all-MiniLM-L6-v2')  # 22M params, faster & smaller
   ```

4. **Use CPU (can use swap space, slower but works):**
   ```python
   model = SentenceTransformer('...', device='cpu')
   ```

5. **Batch embeddings:**
   ```python
   embeddings = model.encode(documents, batch_size=32)  # Process in chunks
   ```

### Problem: Fan noise / laptop overheating during demos

**Root cause:** GPU or CPU under heavy load.

**Solution:**

1. **Close unnecessary apps:** Browser tabs, Slack, etc.
2. **Run demos in sequence, not parallel:** Finish one demo before starting next
3. **Use smaller models:** See "Use smaller embedding model" above
4. **Give system breaks:** Between demos, pause for 1–2 minutes to cool down
5. **Ensure good ventilation:** Don't block laptop vents

---

## Model Downloads & Caching

### Problem: Model download stalls or hangs (e.g., downloading Sentence-BERT)

**Root cause:** Network issues, download server slow, or disk space full.

**Solution:**

1. **Check available disk space:**
   ```bash
   df -h  # At least 5GB free recommended
   ```

2. **Check internet speed:**
   ```bash
   speedtest-cli  # If installed; or use speedtest.net
   ```

3. **Increase timeout:**
   ```python
   import os
   os.environ['HF_HUB_TIMEOUT'] = '600'  # 10 minutes instead of default
   model = SentenceTransformer('all-MiniLM-L6-v2')
   ```

4. **Pre-download models before lecture:**
   Run this script a day before:
   ```python
   from sentence_transformers import SentenceTransformer
   model = SentenceTransformer('all-MiniLM-L6-v2')
   # Will cache to ~/.cache/huggingface/hub/
   ```

5. **Manually download and use local path:**
   ```bash
   # Download model from Hugging Face Hub manually (via browser)
   # Save to ./models/all-MiniLM-L6-v2/
   # Then in code:
   model = SentenceTransformer('./models/all-MiniLM-L6-v2/')
   ```

### Problem: Model cached locally but code can't find it

**Root cause:** Cache location changed or path misconfigured.

**Solution:**

1. **Find Hugging Face cache directory:**
   ```bash
   echo $HF_HOME  # Linux/macOS
   # If empty, default is ~/.cache/huggingface/
   ```

2. **Manually set cache path in code:**
   ```python
   import os
   os.environ['HF_HOME'] = '/custom/path/to/cache'
   from sentence_transformers import SentenceTransformer
   model = SentenceTransformer('all-MiniLM-L6-v2')
   ```

3. **Clear and recache:**
   ```bash
   rm -rf ~/.cache/huggingface/
   # Then re-run the embedding cell; it will re-download
   ```

---

## Package Conflicts

### Problem: `ImportError: cannot import name 'FAISS' from 'langchain'`

**Root cause:** FAISS not installed or langchain API changed.

**Solution:**

1. **Install FAISS:**
   ```bash
   pip install faiss-cpu  # Or faiss-gpu if you have NVIDIA GPU
   ```

2. **Update import (newer langchain):**
   ```python
   # Old:
   from langchain.vectorstores import FAISS
   # New:
   from langchain_community.vectorstores import FAISS
   ```

3. **Check langchain version:**
   ```bash
   pip show langchain | grep Version
   ```

### Problem: `AttributeError: 'SentenceTransformer' has no attribute 'encode'`

**Root cause:** Sentence-transformers version mismatch or import confusion.

**Solution:**

1. **Verify correct import:**
   ```python
   # Correct:
   from sentence_transformers import SentenceTransformer
   model = SentenceTransformer('all-MiniLM-L6-v2')
   embeddings = model.encode(['text'])
   
   # Wrong (don't use):
   from sentence_transformers.util import cos_sim
   # cos_sim is for similarity, not encoding
   ```

2. **Reinstall sentence-transformers:**
   ```bash
   pip uninstall sentence-transformers
   pip install sentence-transformers
   ```

---

## Jupyter & Notebook Issues

### Problem: Jupyter kernel crashes or becomes unresponsive

**Root cause:** Out of memory, infinite loop, or killed process.

**Solution:**

1. **Restart kernel:**
   - Jupyter UI: Kernel → Restart
   - Or Ctrl+M, I (press I twice)

2. **Clear cell outputs:**
   - Cell → All Output → Clear

3. **If kernel keeps crashing, check system resources:**
   ```bash
   htop  # View process list and memory usage
   ```

4. **Kill hung Jupyter process and restart:**
   ```bash
   jupyter notebook --list  # Find running servers
   pkill -f "jupyter notebook"  # Kill all Jupyter processes
   jupyter notebook  # Restart
   ```

### Problem: Cells take forever to execute (>5 minutes)

**Root cause:** Expensive operation (embedding large corpus, LLM inference, etc.)

**Solution:**

1. **Check if it's actually hanging or just slow:**
   - Add progress bar: `from tqdm import tqdm`
   - Wrap loops: `for doc in tqdm(documents):`
   - See cell output; if it's printing, it's running

2. **Interrupt if genuinely stuck:**
   - Press `Ctrl+C` in the cell
   - Or click stop button in Jupyter UI

3. **Reduce problem size:**
   ```python
   documents = documents[:10]  # Use first 10 instead of all
   ```

4. **Use precomputed results instead:**
   ```python
   embeddings = np.load('precomputed_embeddings.npy')
   ```

### Problem: Changes to code not reflected in notebook output

**Root cause:** Kernel not restarted, or code not re-executed.

**Solution:**

1. **Save notebook:** Ctrl+S
2. **Restart kernel and run all:**
   - Kernel → Restart and Run All
   - Or Ctrl+M, R

3. **If it's a dependency issue:**
   ```bash
   pip install --upgrade [package]
   # Then restart Jupyter completely
   ```

---

## API Key Issues

### Problem: `OpenAIError: Incorrect API key provided`

**Root cause:** API key not set, invalid, or wrong.

**Solution:**

1. **Set API key as environment variable:**
   ```bash
   export OPENAI_API_KEY='sk-...'  # Paste your key
   # Then restart Jupyter: it will read the env var
   ```

2. **Or set in notebook (not recommended for security):**
   ```python
   import os
   os.environ['OPENAI_API_KEY'] = 'sk-...'
   ```

3. **Verify key format:**
   - OpenAI keys start with `sk-`
   - Should be 48+ characters
   - Check for accidental spaces: `export OPENAI_API_KEY='sk-abc def'` is wrong

4. **If key is wrong:**
   - Regenerate at https://platform.openai.com/account/api-keys
   - Wait a moment for key to activate

5. **If no key available:**
   - Use local open-source LLM instead
   - See [LLM Generation](#llm-generation) section

### Problem: API quota exceeded or rate limited

**Root cause:** Used up monthly quota or making requests too fast.

**Solution:**

1. **Check quota:**
   - OpenAI: https://platform.openai.com/account/usage/overview
   - Set spend limit to avoid surprise bills

2. **Use free credits (if new account):**
   - OpenAI provides $5 free trial for new accounts (limited time)

3. **Use local model instead:**
   ```python
   from transformers import pipeline
   generator = pipeline('text-generation', model='gpt2')
   response = generator('Your prompt here', max_length=100)[0]['generated_text']
   ```

4. **If only rate-limited (not quota):**
   - Slow down requests: add `time.sleep(1)` between API calls
   - Or use batch API

### Problem: API key accidentally committed to git

**Root cause:** Hardcoded key in notebook, uploaded to GitHub.

**Solution (urgent):**

1. **Immediately regenerate the key:**
   - Go to https://platform.openai.com/account/api-keys
   - Delete the old key
   - Generate a new one
   - Update environment variable

2. **Remove from git history:**
   ```bash
   git filter-branch --force --index-filter 'git rm --cached --ignore-unmatch notebooks/*.ipynb' -- --all
   # Or use BFG Repo-Cleaner (easier)
   ```

3. **For future: use `.env` file and `.gitignore`:**
   ```
   # .env
   OPENAI_API_KEY=sk-...
   # .gitignore
   .env
   ```

---

## Embedding & Vector Search

### Problem: All queries return the same top result

**Root cause:** Embedding model issue, vector DB not populated, or data corrupted.

**Solution:**

1. **Verify documents are in vector DB:**
   ```python
   print(len(retriever.get_relevant_documents("test")))  # Should be >0
   ```

2. **Check embedding model is working:**
   ```python
   from sentence_transformers import SentenceTransformer
   model = SentenceTransformer('all-MiniLM-L6-v2')
   emb1 = model.encode("Hello")
   emb2 = model.encode("World")
   print(np.dot(emb1, emb2))  # Should be low (~0.0)
   ```

3. **Reinitialize vector DB:**
   ```python
   from langchain_community.vectorstores import Chroma
   vector_db = Chroma.from_documents(documents, embedding_model)
   ```

4. **Check if documents are diverse:**
   If all documents are similar, retrieval will appear broken but isn't.

### Problem: Retrieval returns irrelevant documents

**Root cause:** Bad embedding model, too few documents, or query is ambiguous.

**Solution:**

1. **Use better embedding model:**
   ```python
   # Instead of:
   model = SentenceTransformer('all-MiniLM-L6-v2')  # Small, weak
   # Use:
   model = SentenceTransformer('all-mpnet-base-v2')  # Larger, better quality
   # Or (if API available):
   from openai import OpenAI
   # Use text-embedding-3-large
   ```

2. **Clarify the query:**
   Instead of "latest on AI," ask "What are the latest developments in artificial intelligence safety?"

3. **Rewrite query with LLM:**
   ```python
   query_rewrite_prompt = f"Clarify this query for a search engine: {query}"
   rewritten = llm(query_rewrite_prompt)
   results = retriever.get_relevant_documents(rewritten)
   ```

4. **Use hybrid retrieval (keyword + semantic):**
   ```python
   semantic_results = semantic_retriever.get_relevant_documents(query)
   keyword_results = bm25_retriever.get_relevant_documents(query)
   combined = list(set(semantic_results + keyword_results))
   ```

### Problem: Vector search is very slow (>5 seconds per query)

**Root cause:** Large vector DB and using naive O(n) search, or index not optimized.

**Solution:**

1. **Use FAISS with index optimization:**
   ```python
   from langchain_community.vectorstores import FAISS
   vector_db = FAISS.from_documents(documents, embedding_model)
   # FAISS uses approximate NN, much faster
   ```

2. **Limit document size:**
   Only include necessary documents:
   ```python
   embeddings = model.encode(documents[:1000])  # Top 1000 docs, not all
   ```

3. **Use batch retrieval (if querying multiple):**
   ```python
   queries = [...]
   results = [retriever.get_relevant_documents(q) for q in queries]
   # Vectorize the whole batch at once
   ```

4. **Upgrade hardware (GPU):**
   See [GPU & Hardware](#gpu--hardware) section.

---

## LLM Generation

### Problem: LLM generation is very slow (>10 seconds per response)

**Root cause:** Model is large, hardware is slow, or API is throttled.

**Solution:**

1. **Use smaller/faster model:**
   ```python
   # Instead of:
   model = 'gpt-4'  # Slow
   # Use:
   model = 'gpt-3.5-turbo'  # Faster, cheaper
   # Or local:
   from transformers import pipeline
   pipe = pipeline('text-generation', model='gpt2')  # Very fast, less capable
   ```

2. **Reduce input context length:**
   ```python
   # Instead of:
   prompt = full_document + query
   # Truncate:
   prompt = full_document[:500] + query  # Only first 500 chars
   ```

3. **Use streaming to show progress:**
   ```python
   # For OpenAI:
   response = client.chat.completions.create(..., stream=True)
   for chunk in response:
       print(chunk.choices[0].delta.content, end='', flush=True)
   ```

4. **Cache results if reusing same query:**
   ```python
   import pickle
   cache = {}
   if query in cache:
       return cache[query]
   else:
       result = llm(query)
       cache[query] = result
       pickle.dump(cache, open('cache.pkl', 'wb'))
   ```

### Problem: LLM hallucinates / makes up information despite retrieval

**Root cause:** Model ignored retrieved documents, or documents were unhelpful.

**Solution:**

1. **Make instruction clearer:**
   ```python
   # Instead of:
   prompt = f"Answer: {query}\n\n{documents}"
   # Use:
   prompt = f"""Answer the following question ONLY using the provided documents.
   If the answer is not in the documents, say 'I don't know'.
   
   Question: {query}
   
   Documents:
   {documents}
   
   Answer:"""
   ```

2. **Use constrained generation:**
   ```python
   # Force model to cite sources:
   prompt = "Answer with: [quote from doc] + [reasoning]"
   ```

3. **Verify documents are relevant:**
   ```python
   # Check if top-K docs actually contain info
   print(documents[0])  # What did retrieval return?
   ```

4. **Add verification step:**
   ```python
   answer = llm.generate(...)
   verification_prompt = f"Is this answer supported by: {documents}?"
   verified = llm.generate(verification_prompt)
   if "no" in verified.lower():
       answer = "I don't have enough information."
   ```

### Problem: `NameError: name 'llm' is not defined`

**Root cause:** LLM object not initialized in notebook.

**Solution:**

1. **Initialize before use:**
   ```python
   from langchain_openai import ChatOpenAI
   llm = ChatOpenAI(model_name='gpt-3.5-turbo', temperature=0)
   response = llm.invoke('test')
   ```

2. **For local models:**
   ```python
   from transformers import pipeline
   llm = pipeline('text-generation', model='gpt2')
   response = llm('test')
   ```

3. **If using custom LLM class, ensure it's imported:**
   ```python
   from src.llm_utils import CustomLLM
   llm = CustomLLM()
   ```

---

## Visualization & Display

### Problem: t-SNE/UMAP projection hangs or is very slow

**Root cause:** Slow dimensionality reduction algorithm, or too many samples.

**Solution:**

1. **Use faster algorithm:**
   ```python
   # Instead of (slow):
   from sklearn.manifold import TSNE
   vis = TSNE(n_components=2, perplexity=30)
   # Use (faster):
   from sklearn.decomposition import PCA
   vis = PCA(n_components=2)
   coords = vis.fit_transform(embeddings)
   ```

2. **Reduce samples:**
   ```python
   # Instead of all embeddings:
   embeddings_subset = embeddings[:100]  # Use first 100
   coords = TSNE(n_components=2).fit_transform(embeddings_subset)
   ```

3. **Pre-compute and cache:**
   ```bash
   # Run once, save result:
   np.save('embedding_projection_2d.npy', coords)
   # Load in notebook:
   coords = np.load('embedding_projection_2d.npy')
   ```

4. **Use precomputed visualization:**
   ```python
   from PIL import Image
   img = Image.open('precomputed_embedding_viz.png')
   plt.imshow(img)
   ```

### Problem: Matplotlib plots not rendering in Jupyter

**Root cause:** Matplotlib backend not configured, or `plt.show()` not called.

**Solution:**

1. **Add magic command at start of notebook:**
   ```python
   %matplotlib inline  # For inline plots
   # or:
   %matplotlib widget  # For interactive plots
   ```

2. **Explicitly show plot:**
   ```python
   import matplotlib.pyplot as plt
   plt.scatter(...)
   plt.show()  # Might be needed even with %matplotlib
   ```

3. **Check for errors silently:**
   ```python
   import warnings
   warnings.filterwarnings('ignore')
   plt.scatter(...)  # If there's an error, it's hidden; check console
   ```

4. **Use different backend:**
   ```python
   import matplotlib
   matplotlib.use('Agg')  # Non-interactive backend
   import matplotlib.pyplot as plt
   ```

### Problem: Graph visualization (NetworkX) not displaying

**Root cause:** Matplotlib not rendering, or graph layout algorithm is slow.

**Solution:**

1. **Ensure matplotlib is configured:**
   ```python
   %matplotlib inline
   import matplotlib.pyplot as plt
   import networkx as nx
   
   G = nx.Graph()
   nx.draw(G)
   plt.show()
   ```

2. **Use faster layout:**
   ```python
   # Instead of (slow):
   pos = nx.spring_layout(G, iterations=50)
   # Use (faster):
   pos = nx.spring_layout(G, iterations=20)
   # Or even faster:
   pos = nx.circular_layout(G)
   ```

3. **Save and display as image:**
   ```python
   nx.draw(G, pos)
   plt.savefig('graph.png', dpi=150, bbox_inches='tight')
   plt.close()
   
   from IPython.display import Image
   Image('graph.png')
   ```

---

## Network & Firewall

### Problem: Cannot download models (connection refused, timeout)

**Root cause:** Firewall blocking Hugging Face, network timeout, or server down.

**Solution:**

1. **Check internet connection:**
   ```bash
   ping google.com  # Should work
   ```

2. **Check if specific host is reachable:**
   ```bash
   ping huggingface.co
   curl -I https://huggingface.co  # Check HTTP status
   ```

3. **Use VPN if Hugging Face is blocked:**
   - Some organizations/countries block HF Hub
   - Use a VPN to bypass

4. **Download model manually and use locally:**
   - Visit https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
   - Download via browser or git-lfs
   - Save to local directory
   - Use: `model = SentenceTransformer('/path/to/local/model')`

5. **Use alternative host if available:**
   - ModelScope (China): https://modelscope.cn/
   - Or use pre-cached models in Docker/container

### Problem: API calls timeout or fail intermittently

**Root cause:** Network instability, API server under load, or rate limiting.

**Solution:**

1. **Add timeout and retry logic:**
   ```python
   import requests
   from tenacity import retry, stop_after_attempt, wait_exponential
   
   @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
   def api_call(prompt):
       response = openai.ChatCompletion.create(...)
       return response
   ```

2. **Increase timeout for API calls:**
   ```python
   client = OpenAI(api_key=key, timeout=30)  # 30 seconds
   ```

3. **Use regional endpoints if available:**
   ```python
   # Some APIs have regional URLs
   client = OpenAI(api_key=key, base_url="https://api.openai.com/v1")
   ```

4. **Monitor API status:**
   - OpenAI status: https://status.openai.com/
   - Check before lecture; if degraded, use local models

---

## Performance & Timeout

### Problem: Notebook execution runs out of memory (OOM)

**Root cause:** Large embeddings matrix, huge vector DB, or memory leak.

**Solution:**

1. **Monitor memory usage:**
   ```python
   import psutil
   process = psutil.Process()
   print(process.memory_info().rss / 1024 / 1024)  # MB
   ```

2. **Clear large objects:**
   ```python
   del embeddings  # Free memory
   gc.collect()  # Force garbage collection
   ```

3. **Use generators instead of lists:**
   ```python
   # Instead of:
   documents = [load_doc(i) for i in range(10000)]  # All in memory
   # Use:
   def doc_generator():
       for i in range(10000):
           yield load_doc(i)
   ```

4. **Batch process:**
   ```python
   batch_size = 100
   for i in range(0, len(documents), batch_size):
       batch = documents[i:i+batch_size]
       process_batch(batch)
   ```

5. **Reduce precision if applicable:**
   ```python
   embeddings = embeddings.astype(np.float32)  # Instead of float64
   ```

### Problem: Cell execution timeout (Colab / cloud notebooks)

**Root cause:** Operation takes longer than allowed timeout (e.g., 60 minutes on Colab).

**Solution:**

1. **Checkpoint progress:**
   ```python
   # Save intermediate results
   np.save('embeddings_checkpoint.npy', embeddings)
   # Load in next cell
   embeddings = np.load('embeddings_checkpoint.npy')
   ```

2. **Break into smaller chunks:**
   ```python
   # Instead of:
   all_results = [process(doc) for doc in documents]  # Long loop
   # Break it up:
   results_part1 = [process(doc) for doc in documents[:500]]
   results_part2 = [process(doc) for doc in documents[500:]]
   all_results = results_part1 + results_part2
   ```

3. **Use persistent storage (Colab):**
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   # Save to Google Drive (survives disconnect)
   np.save('/content/drive/My Drive/embeddings.npy', embeddings)
   ```

4. **Use background execution:**
   - For very long operations, consider async/background jobs
   - Or schedule as a separate job

---

## Quick Reference Table

| Issue | Quick Fix |
|-------|-----------|
| Module not found | `pip install [package]` |
| API key error | `export OPENAI_API_KEY='sk-...'` |
| Out of memory | Use smaller model, subset data |
| Slow embedding | Use MiniLM instead of MPNet |
| Slow LLM | Use gpt-3.5-turbo instead of gpt-4 |
| Kernel crash | Restart kernel, reduce data size |
| Network timeout | Add retry logic, use local models |
| GPU not found | Use CPU (slower but works) |
| Visualization hangs | Use PCA instead of t-SNE |
| Model download hangs | Increase timeout, pre-download model |

---

## Getting Help

### If you're still stuck:

1. **Check README.md** for initial setup
2. **Search issue list** on GitHub
3. **Post error message** on Stack Overflow with tag `[langchain]` or `[sentence-transformers]`
4. **Check library docs:**
   - LangChain: https://python.langchain.com/
   - Sentence-Transformers: https://www.sbert.net/
   - Hugging Face: https://huggingface.co/docs
5. **Ask in communities:**
   - Hugging Face forums: https://discuss.huggingface.co/
   - LangChain Discord: https://discord.gg/langchain

---

**End of Troubleshooting Guide**

Remember: Most issues are temporary. Take a deep breath, check the basics (API key, virtual environment, internet), and iterate. Good luck!
