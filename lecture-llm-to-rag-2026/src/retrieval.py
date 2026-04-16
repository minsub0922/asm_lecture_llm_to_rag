"""
Retrieval utilities: embeddings, similarity, search methods.

Includes vector search, keyword search, hybrid search, and reranking.
All methods work without API keys, using local/lightweight approaches.
"""

from typing import List, Dict, Tuple, Any, Optional
import math
from collections import Counter
import numpy as np

# Try to import optional dependencies
try:
    from sklearn.metrics.pairwise import cosine_similarities
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

try:
    from sentence_transformers import SentenceTransformer
    HAS_SENTENCE_TRANSFORMERS = True
except ImportError:
    HAS_SENTENCE_TRANSFORMERS = False


# ============================================================================
# EMBEDDING COMPUTATION
# ============================================================================

# Global vocabulary for TF-IDF fallback (built on first use)
_GLOBAL_VOCAB = {}
_VOCAB_BUILT = False


def compute_embeddings(
    texts: List[str], model_name: str = "all-MiniLM-L6-v2"
) -> np.ndarray:
    """
    Compute embeddings for a list of texts.

    Uses sentence-transformers if available, falls back to TF-IDF.

    Args:
        texts: List of text strings
        model_name: Name of sentence-transformer model to use

    Returns:
        Array of embeddings (shape: [n_texts, embedding_dim])
    """
    if HAS_SENTENCE_TRANSFORMERS:
        model = SentenceTransformer(model_name)
        return np.array(model.encode(texts, convert_to_numpy=True))
    else:
        # Fallback to TF-IDF embeddings
        return _tfidf_embeddings(texts)


def _tfidf_embeddings(texts: List[str], max_features: int = 128) -> np.ndarray:
    """
    Simple TF-IDF embedding as fallback.

    Uses a consistent global vocabulary across calls to ensure dimension compatibility.

    Args:
        texts: List of texts to embed
        max_features: Max vocabulary size

    Returns:
        Dense embeddings array with consistent dimensions
    """
    global _GLOBAL_VOCAB, _VOCAB_BUILT

    # Build global vocab on first call (from first set of texts)
    if not _VOCAB_BUILT:
        tokenized_all = [text.lower().split() for text in texts]
        word_counts = Counter()
        for tokens in tokenized_all:
            for token in tokens:
                word_counts[token] += 1

        # Keep top words
        for word, _ in word_counts.most_common(max_features):
            _GLOBAL_VOCAB[word] = len(_GLOBAL_VOCAB)

        _VOCAB_BUILT = True

    # Ensure we have a vocab
    if not _GLOBAL_VOCAB:
        _GLOBAL_VOCAB["<unk>"] = 0

    vocab_size = len(_GLOBAL_VOCAB)
    embeddings = np.zeros((len(texts), vocab_size))

    # Tokenize incoming texts
    tokenized = [text.lower().split() for text in texts]

    # Compute TF-IDF using global vocab
    for i, tokens in enumerate(tokenized):
        if len(tokens) == 0:
            continue
        term_counts = Counter(tokens)
        for word, count in term_counts.items():
            if word in _GLOBAL_VOCAB:
                j = _GLOBAL_VOCAB[word]
                tf = count / len(tokens)
                idf = math.log(len(texts) / (1 + sum(1 for t in tokenized if word in t)))
                embeddings[i, j] = tf * idf

    return embeddings


# ============================================================================
# SIMILARITY COMPUTATION
# ============================================================================


def cosine_similarity_matrix(embeddings: np.ndarray) -> np.ndarray:
    """
    Compute pairwise cosine similarity between embeddings.

    Args:
        embeddings: Array of embeddings (shape: [n, d])

    Returns:
        Similarity matrix (shape: [n, n])
    """
    if HAS_SKLEARN:
        # sklearn version
        return cosine_similarities(embeddings)
    else:
        # Manual implementation
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        normalized = embeddings / (norms + 1e-8)
        return np.dot(normalized, normalized.T)


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Compute cosine similarity between two vectors.

    Args:
        vec1: First vector
        vec2: Second vector

    Returns:
        Similarity score in [0, 1]
    """
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    if norm1 < 1e-8 or norm2 < 1e-8:
        return 0.0
    return float(np.dot(vec1, vec2) / (norm1 * norm2))


# ============================================================================
# VECTOR SEARCH
# ============================================================================


def vector_search(
    query_embedding: np.ndarray,
    doc_embeddings: np.ndarray,
    top_k: int = 5,
) -> List[Tuple[int, float]]:
    """
    Vector search using cosine similarity.

    Args:
        query_embedding: Query embedding vector
        doc_embeddings: Array of document embeddings
        top_k: Number of top results to return

    Returns:
        List of (doc_index, similarity_score) tuples, sorted by score descending
    """
    scores = []
    for i, doc_emb in enumerate(doc_embeddings):
        sim = cosine_similarity(query_embedding, doc_emb)
        scores.append((i, sim))

    # Sort by score descending and return top-k
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_k]


# ============================================================================
# KEYWORD SEARCH
# ============================================================================


def keyword_search(
    query: str, documents: List[Dict[str, Any]], top_k: int = 5
) -> List[Tuple[int, float]]:
    """
    Keyword-based search using TF-IDF scoring.

    Args:
        query: Query string
        documents: List of document dicts with 'text' field
        top_k: Number of top results

    Returns:
        List of (doc_index, score) tuples
    """
    query_tokens = set(query.lower().split())
    scores = []

    for i, doc in enumerate(documents):
        text = doc.get("text", "").lower()
        doc_tokens = set(text.split())

        # Compute overlap and length penalty
        overlap = len(query_tokens & doc_tokens)
        if overlap == 0:
            scores.append((i, 0.0))
        else:
            # TF-IDF-like score
            precision = overlap / len(query_tokens) if query_tokens else 0
            recall = overlap / len(doc_tokens) if doc_tokens else 0
            f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
            scores.append((i, f1))

    # Sort and return top-k
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:top_k]


# ============================================================================
# HYBRID SEARCH
# ============================================================================


def hybrid_search(
    query: str,
    query_embedding: np.ndarray,
    documents: List[Dict[str, Any]],
    doc_embeddings: np.ndarray,
    top_k: int = 5,
    alpha: float = 0.5,
) -> List[Tuple[int, float]]:
    """
    Hybrid search combining keyword and vector search.

    Args:
        query: Query string
        query_embedding: Query embedding vector
        documents: List of documents with 'text' field
        doc_embeddings: Array of document embeddings
        top_k: Number of results to return
        alpha: Weight for vector search (1 - alpha for keyword). In [0, 1].

    Returns:
        List of (doc_index, combined_score) tuples
    """
    # Vector search
    vector_results = vector_search(query_embedding, doc_embeddings, top_k=len(documents))
    vector_scores = {idx: score for idx, score in vector_results}

    # Keyword search
    keyword_results = keyword_search(query, documents, top_k=len(documents))
    keyword_scores = {idx: score for idx, score in keyword_results}

    # Normalize scores to [0, 1]
    max_vector = max(vector_scores.values()) if vector_scores else 1.0
    max_keyword = max(keyword_scores.values()) if keyword_scores else 1.0

    max_vector = max(max_vector, 1e-6)
    max_keyword = max(max_keyword, 1e-6)

    # Combine
    combined_scores = []
    for i in range(len(documents)):
        v_score = (vector_scores.get(i, 0.0) / max_vector) * alpha
        k_score = (keyword_scores.get(i, 0.0) / max_keyword) * (1 - alpha)
        combined = v_score + k_score
        combined_scores.append((i, combined))

    # Sort and return top-k
    combined_scores.sort(key=lambda x: x[1], reverse=True)
    return combined_scores[:top_k]


# ============================================================================
# RERANKING
# ============================================================================


def simple_rerank(
    query: str,
    candidates: List[Tuple[int, float, Dict[str, Any]]],
    top_k: int = 3,
) -> List[Tuple[int, float, Dict[str, Any]]]:
    """
    Simple reranking by keyword overlap and length heuristic.

    Args:
        query: Query string
        candidates: List of (doc_index, score, doc_dict) tuples
        top_k: Number of results to keep

    Returns:
        Reranked list of top-k candidates
    """
    query_tokens = set(query.lower().split())
    reranked = []

    for idx, score, doc in candidates:
        text = doc.get("text", "").lower()
        doc_tokens = set(text.split())

        # Keyword overlap score
        overlap = len(query_tokens & doc_tokens)
        keyword_score = overlap / len(query_tokens) if query_tokens else 0

        # Length heuristic (prefer medium-length docs)
        ideal_length = 100
        actual_length = len(doc_tokens)
        length_score = 1.0 - min(abs(actual_length - ideal_length) / ideal_length, 1.0)

        # Combined reranking score
        rerank_score = 0.6 * score + 0.3 * keyword_score + 0.1 * length_score
        reranked.append((idx, rerank_score, doc))

    # Sort by new score and return top-k
    reranked.sort(key=lambda x: x[1], reverse=True)
    return reranked[:top_k]


# ============================================================================
# HELPER: GET RETRIEVED DOCS
# ============================================================================


def get_retrieved_docs(
    indices: List[int], documents: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """
    Get document objects from indices.

    Args:
        indices: List of document indices
        documents: List of all documents

    Returns:
        List of document dicts
    """
    return [documents[i] for i in indices if 0 <= i < len(documents)]
