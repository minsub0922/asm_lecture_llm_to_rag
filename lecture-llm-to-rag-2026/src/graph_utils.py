"""
Graph and Knowledge Graph utilities.

Includes KG construction, visualization, entity relationship finding, and comparison utilities.
"""

from typing import List, Dict, Tuple, Set, Optional, Any
from collections import defaultdict, deque

# Try to import optional dependencies
try:
    import networkx as nx
    HAS_NETWORKX = True
except ImportError:
    HAS_NETWORKX = False

try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False


# ============================================================================
# KNOWLEDGE GRAPH CONSTRUCTION
# ============================================================================


def build_knowledge_graph(
    triples: List[Tuple[str, str, str]], directed: bool = True
) -> Optional[Any]:
    """
    Build a NetworkX knowledge graph from triples.

    Args:
        triples: List of (subject, relation, object) tuples
        directed: Whether to create a directed graph

    Returns:
        NetworkX graph or None if networkx not available
    """
    if not HAS_NETWORKX:
        print("NetworkX not available. Cannot build graph.")
        return None

    G = nx.DiGraph() if directed else nx.Graph()

    for subject, relation, obj in triples:
        G.add_edge(subject, obj, relation=relation)

    return G


def get_graph_stats(G: Any) -> Dict[str, Any]:
    """
    Get statistics about a knowledge graph.

    Args:
        G: NetworkX graph

    Returns:
        Dictionary with graph statistics
    """
    if not HAS_NETWORKX:
        return {}

    return {
        "num_nodes": G.number_of_nodes(),
        "num_edges": G.number_of_edges(),
        "density": nx.density(G),
        "is_connected": nx.is_connected(G.to_undirected()),
        "num_components": nx.number_connected_components(G.to_undirected()),
    }


# ============================================================================
# GRAPH VISUALIZATION
# ============================================================================


def visualize_kg(
    G: Any,
    title: str = "Knowledge Graph",
    highlight_nodes: Optional[List[str]] = None,
    figsize: Tuple[int, int] = (12, 8),
) -> None:
    """
    Visualize a knowledge graph.

    Args:
        G: NetworkX graph
        title: Plot title
        highlight_nodes: Nodes to highlight
        figsize: Figure size
    """
    if not HAS_NETWORKX or not HAS_MATPLOTLIB:
        print("NetworkX and Matplotlib required for visualization.")
        return

    fig, ax = plt.subplots(figsize=figsize)

    # Layout
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

    # Draw edges
    nx.draw_networkx_edges(
        G,
        pos,
        ax=ax,
        edge_color="#cccccc",
        width=1.5,
        alpha=0.6,
        arrows=True,
        arrowsize=15,
        arrowstyle="->",
        connectionstyle="arc3,rad=0.1",
    )

    # Draw nodes
    node_colors = []
    for node in G.nodes():
        if highlight_nodes and node in highlight_nodes:
            node_colors.append("#ff6b6b")  # Red for highlighted
        else:
            node_colors.append("#4a90e2")  # Blue for regular

    nx.draw_networkx_nodes(
        G,
        pos,
        ax=ax,
        node_color=node_colors,
        node_size=500,
        alpha=0.8,
        edgecolors="black",
        linewidths=1.5,
    )

    # Draw labels
    nx.draw_networkx_labels(
        G,
        pos,
        ax=ax,
        font_size=8,
        font_weight="bold",
        font_color="white",
    )

    # Draw edge labels (relations)
    edge_labels = nx.get_edge_attributes(G, "relation")
    if edge_labels:
        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels,
            ax=ax,
            font_size=7,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.5),
        )

    ax.set_title(title, fontsize=14, fontweight="bold", pad=20)
    ax.axis("off")

    plt.tight_layout()
    plt.show()


# ============================================================================
# ENTITY RELATIONSHIP FINDING
# ============================================================================


def find_related_entities(
    G: Any, entity: str, max_depth: int = 2
) -> Dict[str, List[str]]:
    """
    Find related entities using BFS.

    Args:
        G: NetworkX graph
        entity: Starting entity
        max_depth: Maximum depth to explore

    Returns:
        Dictionary mapping depth level to related entities
    """
    if not HAS_NETWORKX:
        return {}

    if entity not in G:
        return {}

    related = defaultdict(list)
    visited = {entity}
    queue = deque([(entity, 0)])

    while queue:
        current, depth = queue.popleft()

        if depth > 0:
            related[depth].append(current)

        if depth < max_depth:
            for neighbor in G.neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, depth + 1))

    return dict(related)


def get_shortest_path(G: Any, source: str, target: str) -> Optional[List[str]]:
    """
    Get shortest path between two entities.

    Args:
        G: NetworkX graph
        source: Starting entity
        target: Target entity

    Returns:
        Shortest path as list of nodes, or None if no path exists
    """
    if not HAS_NETWORKX:
        return None

    try:
        return nx.shortest_path(G, source, target)
    except (nx.NodeNotFound, nx.NetworkXNoPath):
        return None


# ============================================================================
# GRAPH-BASED QUESTION ANSWERING
# ============================================================================


def answer_with_graph(
    G: Any, question_entities: List[str], max_depth: int = 2
) -> Dict[str, Any]:
    """
    Extract subgraph around question entities for answering.

    Args:
        G: NetworkX graph
        question_entities: Entities mentioned in the question
        max_depth: Max depth to explore from each entity

    Returns:
        Dictionary with subgraph info and related entities
    """
    if not HAS_NETWORKX:
        return {}

    # Find all related entities
    all_related = set(question_entities)
    for entity in question_entities:
        if entity in G:
            related = find_related_entities(G, entity, max_depth)
            for depth_entities in related.values():
                all_related.update(depth_entities)

    # Create subgraph
    if all_related:
        subgraph = G.subgraph(list(all_related))
    else:
        subgraph = G.subgraph([])

    # Collect edge information
    edges_info = []
    for s, t, data in subgraph.edges(data=True):
        edges_info.append({"source": s, "target": t, "relation": data.get("relation", "")})

    return {
        "num_related_entities": len(all_related),
        "entities": sorted(list(all_related)),
        "edges": edges_info,
        "num_edges": len(edges_info),
    }


# ============================================================================
# COMPARISON: CHUNK-BASED VS GRAPH-BASED
# ============================================================================


def compare_chunk_vs_graph(
    query: str,
    chunk_answer: str,
    chunk_sources: List[str],
    graph_context: Dict[str, Any],
    graph_sources: Optional[List[str]] = None,
) -> None:
    """
    Show comparison between chunk-based and graph-based retrieval.

    Args:
        query: Query string
        chunk_answer: Answer from chunk-based retrieval
        chunk_sources: Source documents for chunk answer
        graph_context: Context from graph traversal
        graph_sources: Source entities from graph (optional)
    """
    print("\n" + "=" * 80)
    print(f"RETRIEVAL APPROACH COMPARISON: {query}")
    print("=" * 80 + "\n")

    # Chunk-based
    print("[CHUNK-BASED RETRIEVAL]")
    print(f"Answer:\n  {chunk_answer}\n")
    print(f"Sources: {len(chunk_sources)} documents")
    for i, source in enumerate(chunk_sources, 1):
        print(f"  {i}. {source}")
    print()

    # Graph-based
    print("[GRAPH-BASED RETRIEVAL]")
    print(f"Related Entities: {graph_context.get('num_related_entities', 0)}")
    entities = graph_context.get("entities", [])
    for i, entity in enumerate(entities[:10], 1):
        print(f"  {i}. {entity}")
    if len(entities) > 10:
        print(f"  ... and {len(entities) - 10} more")
    print()

    print(f"Relations Found: {graph_context.get('num_edges', 0)}")
    edges = graph_context.get("edges", [])[:5]
    for edge in edges:
        print(f"  {edge['source']} --({edge['relation']}--> {edge['target']}")
    if graph_context.get("num_edges", 0) > 5:
        print(f"  ... and {graph_context.get('num_edges', 0) - 5} more")
    print()

    # Comparison
    print("[COMPARISON]")
    print("Chunk-based: Fast, focused on explicit mentions")
    print("Graph-based: Slower, captures relationships and connections")
    print("Hybrid: Combine both for best coverage")
    print()


def display_graph_structure(G: Any, max_nodes: int = 20) -> None:
    """
    Display graph structure as text.

    Args:
        G: NetworkX graph
        max_nodes: Max nodes to display
    """
    if not HAS_NETWORKX:
        return

    print("\n" + "=" * 60)
    print("KNOWLEDGE GRAPH STRUCTURE")
    print("=" * 60 + "\n")

    nodes = list(G.nodes())[:max_nodes]
    print(f"Nodes ({len(G.nodes())} total):")
    for i, node in enumerate(nodes, 1):
        in_degree = G.in_degree(node) if hasattr(G, "in_degree") else 0
        out_degree = G.out_degree(node) if hasattr(G, "out_degree") else G.degree(node)
        print(f"  {i}. {node} (degree: {out_degree})")

    print(f"\nEdges ({G.number_of_edges()} total):")
    edges = list(G.edges(data=True))[:max_nodes]
    for i, (s, t, data) in enumerate(edges, 1):
        relation = data.get("relation", "?")
        print(f"  {i}. {s} --({relation})--> {t}")

    if len(G.edges()) > max_nodes:
        print(f"  ... and {len(G.edges()) - max_nodes} more edges")
    print()
