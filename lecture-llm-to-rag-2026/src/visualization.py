"""
Visualization utilities for retrieval and RAG scenarios.

Includes heatmaps, bar charts, similarity plots, embedding visualizations, and rich displays.
Uses matplotlib with clean styling suitable for Colab/Jupyter notebooks.
"""

from typing import List, Dict, Tuple, Any, Optional
import numpy as np

# Try to import visualization dependencies
try:
    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False

try:
    from sklearn.decomposition import PCA
    from sklearn.manifold import TSNE
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False


# Set matplotlib style if available
if HAS_MATPLOTLIB:
    plt.style.use("default")
    # Configure for better appearance
    plt.rcParams["figure.facecolor"] = "white"
    plt.rcParams["axes.facecolor"] = "white"
    plt.rcParams["axes.edgecolor"] = "#333333"
    plt.rcParams["axes.grid"] = False
    plt.rcParams["font.size"] = 10


# ============================================================================
# SIMILARITY VISUALIZATION
# ============================================================================


def plot_similarity_heatmap(
    sim_matrix: np.ndarray,
    labels: List[str],
    title: str = "Similarity Matrix",
    figsize: Tuple[int, int] = (10, 8),
) -> None:
    """
    Plot a heatmap of similarity scores.

    Args:
        sim_matrix: 2D similarity matrix
        labels: Labels for rows/columns
        title: Plot title
        figsize: Figure size (width, height)
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return

    fig, ax = plt.subplots(figsize=figsize)

    # Plot heatmap
    im = ax.imshow(sim_matrix, cmap="YlOrRd", aspect="auto", vmin=0, vmax=1)

    # Set ticks and labels
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="right")
    ax.set_yticklabels(labels)

    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label("Similarity", rotation=270, labelpad=15)

    # Labels and title
    ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
    ax.set_xlabel("Document")
    ax.set_ylabel("Document")

    # Add values in cells
    for i in range(len(labels)):
        for j in range(len(labels)):
            text = ax.text(
                j,
                i,
                f"{sim_matrix[i, j]:.2f}",
                ha="center",
                va="center",
                color="white" if sim_matrix[i, j] > 0.5 else "black",
                fontsize=8,
            )

    plt.tight_layout()
    plt.show()


# ============================================================================
# RETRIEVAL SCORES VISUALIZATION
# ============================================================================


def plot_retrieval_scores(
    query: str,
    docs: List[Dict[str, Any]],
    scores: List[float],
    title: str = "Retrieval Scores",
    figsize: Tuple[int, int] = (12, 6),
) -> None:
    """
    Plot retrieval scores as horizontal bars.

    Args:
        query: Query string (for context)
        docs: List of document dicts with 'title' field
        scores: List of relevance scores (one per doc)
        title: Plot title
        figsize: Figure size
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return

    # Prepare data
    titles = [doc.get("title", "Untitled")[:40] for doc in docs]
    sorted_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)

    fig, ax = plt.subplots(figsize=figsize)

    # Create horizontal bar chart
    y_pos = range(len(titles))
    sorted_scores = [scores[i] for i in sorted_indices]
    sorted_titles = [titles[i] for i in sorted_indices]

    colors = ["#1f77b4" if s > 0.7 else "#ff7f0e" if s > 0.4 else "#d62728" for s in sorted_scores]

    bars = ax.barh(y_pos, sorted_scores, color=colors, alpha=0.8, edgecolor="black", linewidth=1)

    # Customize
    ax.set_yticks(y_pos)
    ax.set_yticklabels(sorted_titles, fontsize=9)
    ax.set_xlabel("Relevance Score", fontsize=11)
    ax.set_title(f"{title}\nQuery: {query[:60]}", fontsize=12, fontweight="bold", pad=15)
    ax.set_xlim(0, 1.0)

    # Add value labels on bars
    for i, (bar, score) in enumerate(zip(bars, sorted_scores)):
        ax.text(score + 0.02, i, f"{score:.3f}", va="center", fontsize=9)

    plt.tight_layout()
    plt.show()


# ============================================================================
# SEARCH METHOD COMPARISON
# ============================================================================


def plot_search_comparison(
    query: str,
    keyword_results: List[Tuple[int, float, Dict]],
    vector_results: List[Tuple[int, float, Dict]],
    hybrid_results: List[Tuple[int, float, Dict]],
    figsize: Tuple[int, int] = (14, 8),
) -> None:
    """
    Side-by-side comparison of search method results.

    Args:
        query: Query string
        keyword_results: Results from keyword search (idx, score, doc)
        vector_results: Results from vector search
        hybrid_results: Results from hybrid search
        figsize: Figure size
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return

    fig, axes = plt.subplots(1, 3, figsize=figsize)
    methods = [
        ("Keyword Search", keyword_results),
        ("Vector Search", vector_results),
        ("Hybrid Search", hybrid_results),
    ]

    for ax, (method_name, results) in zip(axes, methods):
        # Prepare data
        titles = [r[2].get("title", "Untitled")[:30] for r in results]
        scores = [r[1] for r in results]

        # Plot
        y_pos = range(len(titles))
        colors = ["#1f77b4" if s > 0.6 else "#ff7f0e" for s in scores]

        ax.barh(y_pos, scores, color=colors, alpha=0.8, edgecolor="black", linewidth=1)
        ax.set_yticks(y_pos)
        ax.set_yticklabels(titles, fontsize=8)
        ax.set_xlabel("Score")
        ax.set_title(method_name, fontweight="bold")
        ax.set_xlim(0, 1.0)

    fig.suptitle(f"Search Methods Comparison\nQuery: {query[:70]}", fontsize=13, fontweight="bold", y=1.00)
    plt.tight_layout()
    plt.show()


# ============================================================================
# EMBEDDING VISUALIZATION
# ============================================================================


def plot_embedding_2d(
    embeddings: np.ndarray,
    labels: List[str],
    query_idx: Optional[int] = None,
    figsize: Tuple[int, int] = (10, 8),
    method: str = "pca",
) -> None:
    """
    Visualize embeddings in 2D using PCA or t-SNE.

    Args:
        embeddings: Array of embeddings (n_samples, n_features)
        labels: Labels for each embedding
        query_idx: Index of query embedding to highlight (optional)
        figsize: Figure size
        method: Dimensionality reduction method ('pca' or 'tsne')
    """
    if not HAS_MATPLOTLIB or not HAS_SKLEARN:
        print("Matplotlib and sklearn required for embedding visualization.")
        return

    # Reduce dimensionality
    if method.lower() == "pca":
        reducer = PCA(n_components=2, random_state=42)
    else:
        reducer = TSNE(n_components=2, random_state=42, perplexity=min(30, len(embeddings) - 1))

    reduced = reducer.fit_transform(embeddings)

    # Plot
    fig, ax = plt.subplots(figsize=figsize)

    # Plot all points
    scatter = ax.scatter(
        reduced[:, 0],
        reduced[:, 1],
        c=range(len(labels)),
        cmap="tab20",
        s=100,
        alpha=0.6,
        edgecolors="black",
        linewidth=1,
    )

    # Add labels
    for i, label in enumerate(labels):
        ax.annotate(
            label[:15],
            (reduced[i, 0], reduced[i, 1]),
            fontsize=8,
            alpha=0.8,
            xytext=(5, 5),
            textcoords="offset points",
        )

    # Highlight query if provided
    if query_idx is not None:
        ax.scatter(
            reduced[query_idx, 0],
            reduced[query_idx, 1],
            c="red",
            s=300,
            marker="*",
            edgecolors="darkred",
            linewidth=2,
            label="Query",
            zorder=5,
        )
        ax.legend()

    ax.set_title(f"Embedding Space ({method.upper()})", fontsize=12, fontweight="bold")
    ax.set_xlabel(f"Component 1")
    ax.set_ylabel(f"Component 2")
    plt.tight_layout()
    plt.show()


# ============================================================================
# BEFORE/AFTER COMPARISON
# ============================================================================


def plot_before_after(
    before_title: str,
    before_items: List[Tuple[str, float]],
    after_title: str,
    after_items: List[Tuple[str, float]],
    figsize: Tuple[int, int] = (14, 6),
) -> None:
    """
    Show before/after comparison for two scenarios.

    Args:
        before_title: Title for "before" scenario
        before_items: List of (label, value) tuples
        after_title: Title for "after" scenario
        after_items: List of (label, value) tuples
        figsize: Figure size
    """
    if not HAS_MATPLOTLIB:
        print("Matplotlib not available. Skipping visualization.")
        return

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)

    # Before
    labels_before = [item[0] for item in before_items]
    values_before = [item[1] for item in before_items]
    y_pos = range(len(labels_before))

    ax1.barh(y_pos, values_before, color="#ff7f0e", alpha=0.8, edgecolor="black", linewidth=1)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(labels_before, fontsize=9)
    ax1.set_xlabel("Score/Value")
    ax1.set_title(before_title, fontweight="bold", fontsize=11)
    ax1.set_xlim(0, 1.0)

    # After
    labels_after = [item[0] for item in after_items]
    values_after = [item[1] for item in after_items]
    y_pos = range(len(labels_after))

    ax2.barh(y_pos, values_after, color="#1f77b4", alpha=0.8, edgecolor="black", linewidth=1)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(labels_after, fontsize=9)
    ax2.set_xlabel("Score/Value")
    ax2.set_title(after_title, fontweight="bold", fontsize=11)
    ax2.set_xlim(0, 1.0)

    fig.suptitle("Before / After Comparison", fontsize=13, fontweight="bold", y=1.00)
    plt.tight_layout()
    plt.show()


# ============================================================================
# RICH TEXT DISPLAY
# ============================================================================


def display_retrieved_context(
    query: str,
    docs: List[Dict[str, Any]],
    scores: List[float],
    max_text_len: int = 200,
) -> None:
    """
    Rich display of retrieved documents with scores.

    Args:
        query: Query string
        docs: List of document dicts
        scores: Relevance scores for each doc
        max_text_len: Max characters of text to show
    """
    print("\n" + "=" * 80)
    print(f"RETRIEVED CONTEXT FOR: {query}")
    print("=" * 80 + "\n")

    for i, (doc, score) in enumerate(zip(docs, scores), 1):
        title = doc.get("title", "Untitled")
        text = doc.get("text", "")
        text_preview = text[: max_text_len] + ("..." if len(text) > max_text_len else "")

        # Color code by score
        if score > 0.7:
            status = "HIGH"
        elif score > 0.4:
            status = "MEDIUM"
        else:
            status = "LOW"

        print(f"[{i}] {title}")
        print(f"    Score: {score:.3f} ({status})")
        print(f"    {text_preview}")
        if "category" in doc:
            print(f"    Category: {doc['category']}")
        if "date" in doc:
            print(f"    Date: {doc['date']}")
        print()


def display_comparison_table(
    method_results: Dict[str, List[Tuple[int, float, Dict[str, Any]]]],
    max_text_len: int = 100,
) -> None:
    """
    Display comparison of different retrieval methods in table form.

    Args:
        method_results: Dict mapping method names to result lists
        max_text_len: Max text length to display
    """
    print("\n" + "=" * 100)
    print("METHOD COMPARISON")
    print("=" * 100 + "\n")

    for method_name, results in method_results.items():
        print(f"\n{method_name}:")
        print("-" * 100)

        for rank, (idx, score, doc) in enumerate(results, 1):
            title = doc.get("title", "Untitled")[:50]
            text_preview = doc.get("text", "")[: max_text_len]
            text_preview = text_preview.replace("\n", " ")

            print(f"  {rank}. [{score:.3f}] {title}")
            print(f"     {text_preview}...")
            print()
