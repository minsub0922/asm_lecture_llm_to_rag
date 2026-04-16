"""
LLM Wiki / Compiled Knowledge utilities.

Includes wiki page compilation, indexing, searching, and comparison with raw documents.
"""

from typing import List, Dict, Tuple, Optional, Any
from collections import defaultdict
import re


# ============================================================================
# WIKI PAGE COMPILATION
# ============================================================================


def compile_wiki_page(topic: str, source_docs: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Compile multiple source documents into a structured wiki page.

    Args:
        topic: Topic/title for the wiki page
        source_docs: List of source document dicts with 'text' and 'title'

    Returns:
        Dictionary with compiled wiki page content
    """
    if not source_docs:
        return {"topic": topic, "content": "No information available.", "sources": []}

    # Extract content and organize by theme
    overview = ""
    details = []
    sources = [doc.get("title", "Unknown") for doc in source_docs]

    # Simple heuristic: first doc is overview, rest are details
    if source_docs:
        overview = source_docs[0].get("text", "")

    for doc in source_docs[1:]:
        title = doc.get("title", "Untitled")
        text = doc.get("text", "")
        details.append(f"### {title}\n\n{text}")

    # Compile markdown
    markdown = f"# {topic}\n\n"
    markdown += f"## Overview\n\n{overview}\n\n"

    if details:
        markdown += "## Details\n\n"
        markdown += "\n\n".join(details)

    markdown += f"\n\n## Sources\n\n"
    for i, source in enumerate(sources, 1):
        markdown += f"- {source}\n"

    return {
        "topic": topic,
        "content": markdown,
        "sources": sources,
        "num_sections": 2 + len(details),
    }


# ============================================================================
# WIKI INDEXING
# ============================================================================


def build_wiki_index(wiki_pages: List[Dict[str, Any]]) -> Dict[str, List[str]]:
    """
    Build a simple inverted index for wiki pages.

    Args:
        wiki_pages: List of wiki page dicts with 'topic' and 'content'

    Returns:
        Inverted index mapping terms to page topics
    """
    index = defaultdict(list)

    for page in wiki_pages:
        topic = page.get("topic", "Unknown")
        content = page.get("content", "").lower()

        # Tokenize: extract words and important terms
        words = re.findall(r"\b\w+\b", content)
        unique_words = set(words)

        for word in unique_words:
            if len(word) > 2:  # Skip very short words
                index[word].append(topic)

    # Convert to regular dict and remove duplicates
    return {k: list(set(v)) for k, v in index.items()}


# ============================================================================
# WIKI SEARCH
# ============================================================================


def query_wiki(
    query: str, wiki_pages: List[Dict[str, Any]], wiki_index: Dict[str, List[str]], top_k: int = 3
) -> List[Dict[str, Any]]:
    """
    Search wiki pages by query.

    Args:
        query: Query string
        wiki_pages: List of wiki page dicts
        wiki_index: Wiki index from build_wiki_index
        top_k: Number of results to return

    Returns:
        List of matching wiki pages with scores
    """
    query_terms = set(re.findall(r"\b\w+\b", query.lower()))
    query_terms = {t for t in query_terms if len(t) > 2}

    if not query_terms:
        return []

    # Score each page by term overlap
    page_scores = defaultdict(int)
    for term in query_terms:
        if term in wiki_index:
            for page_topic in wiki_index[term]:
                page_scores[page_topic] += 1

    # Get page dicts for top scored topics
    ranked_topics = sorted(page_scores.items(), key=lambda x: x[1], reverse=True)
    results = []

    for topic, score in ranked_topics[:top_k]:
        for page in wiki_pages:
            if page.get("topic") == topic:
                results.append({**page, "score": score / len(query_terms) if query_terms else 0})
                break

    return results


# ============================================================================
# COMPARISON: RAW VS COMPILED
# ============================================================================


def compare_raw_vs_compiled(
    query: str,
    raw_docs: List[Dict[str, Any]],
    wiki_page: Dict[str, Any],
) -> None:
    """
    Show comparison between raw documents and compiled wiki page.

    Args:
        query: Query about the topic
        raw_docs: Original raw documents
        wiki_page: Compiled wiki page
    """
    print("\n" + "=" * 80)
    print(f"RAW vs COMPILED COMPARISON: {query}")
    print("=" * 80 + "\n")

    # Raw approach
    print("[RAW DOCUMENT SEARCH]")
    print(f"Retrieved {len(raw_docs)} documents:")
    for i, doc in enumerate(raw_docs, 1):
        title = doc.get("title", "Untitled")
        text = doc.get("text", "")[:100]
        print(f"  {i}. {title}")
        print(f"     {text}...")
    print()

    # Compiled approach
    print("[COMPILED WIKI PAGE]")
    topic = wiki_page.get("topic", "Unknown")
    content = wiki_page.get("content", "")
    lines = content.split("\n")[:10]

    print(f"Topic: {topic}")
    print(f"Content preview:")
    for line in lines:
        print(f"  {line}")
    print(f"  ...")
    print()

    # Comparison
    print("[COMPARISON]")
    raw_size = sum(len(doc.get("text", "")) for doc in raw_docs)
    compiled_size = len(content)

    print(f"Raw approach: {len(raw_docs)} documents, {raw_size} chars total")
    print(f"Compiled: 1 wiki page, {compiled_size} chars")
    print(f"Space reduction: {(1 - compiled_size / raw_size) * 100:.1f}%")
    print()
    print("Advantages of compiled wiki:")
    print("  - Single, coherent document")
    print("  - Better organization with sections")
    print("  - Reduced redundancy")
    print("  - Clearer narrative flow")
    print()


# ============================================================================
# WIKI STRUCTURE DISPLAY
# ============================================================================


def display_wiki_tree(wiki_pages: List[Dict[str, Any]]) -> None:
    """
    Display wiki structure as a tree.

    Args:
        wiki_pages: List of wiki page dicts
    """
    print("\n" + "=" * 60)
    print("WIKI STRUCTURE")
    print("=" * 60 + "\n")

    for i, page in enumerate(wiki_pages, 1):
        topic = page.get("topic", "Unknown")
        content = page.get("content", "")
        num_sections = len(re.findall(r"^#+\s", content, re.MULTILINE))
        sources = page.get("sources", [])

        print(f"[{i}] {topic}")
        print(f"    Sections: {num_sections}")
        print(f"    Sources: {len(sources)} documents")

        if sources:
            for source in sources[:3]:
                print(f"      - {source}")
            if len(sources) > 3:
                print(f"      ... and {len(sources) - 3} more")
        print()


def display_wiki_page_formatted(wiki_page: Dict[str, Any], max_len: int = 1000) -> None:
    """
    Display a wiki page with nice formatting.

    Args:
        wiki_page: Wiki page dict
        max_len: Max characters to display
    """
    topic = wiki_page.get("topic", "Unknown")
    content = wiki_page.get("content", "")
    sources = wiki_page.get("sources", [])

    print("\n" + "=" * 80)
    print(f"{topic}")
    print("=" * 80 + "\n")

    # Display content
    if len(content) > max_len:
        content = content[:max_len] + f"\n\n... (truncated, full content: {len(content)} chars)"

    print(content)
    print()

    # Show sources
    print("\n" + "-" * 80)
    print(f"SOURCES ({len(sources)} documents)")
    print("-" * 80)
    for i, source in enumerate(sources, 1):
        print(f"  {i}. {source}")
    print()


# ============================================================================
# INCREMENTAL WIKI BUILDING
# ============================================================================


def update_wiki_with_doc(
    wiki_page: Dict[str, Any], new_doc: Dict[str, Any], insert_position: str = "end"
) -> Dict[str, Any]:
    """
    Update an existing wiki page with new document information.

    Args:
        wiki_page: Existing wiki page dict
        new_doc: New document to incorporate
        insert_position: Where to insert ('end' or section name)

    Returns:
        Updated wiki page dict
    """
    content = wiki_page.get("content", "")
    title = new_doc.get("title", "Unknown")
    text = new_doc.get("text", "")
    sources = wiki_page.get("sources", [])

    # Add new content
    new_content = content

    if insert_position == "end":
        new_content += f"\n\n### {title}\n\n{text}"
    else:
        # Try to insert under specified section
        pattern = f"(## {insert_position}.*?)(?=\n## |$)"
        match = re.search(pattern, new_content, re.DOTALL | re.IGNORECASE)
        if match:
            end_pos = match.end(1)
            new_content = new_content[:end_pos] + f"\n\n### {title}\n\n{text}" + new_content[end_pos:]
        else:
            new_content += f"\n\n### {title}\n\n{text}"

    # Update sources
    if title not in sources:
        sources.append(title)

    return {
        "topic": wiki_page.get("topic", "Unknown"),
        "content": new_content,
        "sources": sources,
        "num_sections": wiki_page.get("num_sections", 0) + 1,
    }


# ============================================================================
# WIKI STATISTICS
# ============================================================================


def get_wiki_stats(wiki_page: Dict[str, Any]) -> Dict[str, Any]:
    """
    Get statistics about a wiki page.

    Args:
        wiki_page: Wiki page dict

    Returns:
        Dictionary with wiki statistics
    """
    content = wiki_page.get("content", "")
    sources = wiki_page.get("sources", [])

    # Count various metrics
    lines = content.split("\n")
    sections = len(re.findall(r"^#+\s", content, re.MULTILINE))
    words = len(re.findall(r"\b\w+\b", content))
    links_count = len(re.findall(r"\[.*?\]\(.*?\)", content))

    return {
        "topic": wiki_page.get("topic", "Unknown"),
        "num_chars": len(content),
        "num_lines": len(lines),
        "num_sections": sections,
        "num_words": words,
        "num_links": links_count,
        "num_sources": len(sources),
        "avg_section_size": len(content) / max(sections, 1),
    }


def display_wiki_stats(wiki_page: Dict[str, Any]) -> None:
    """
    Display statistics about a wiki page.

    Args:
        wiki_page: Wiki page dict
    """
    stats = get_wiki_stats(wiki_page)

    print("\n" + "=" * 60)
    print(f"WIKI STATISTICS: {stats['topic']}")
    print("=" * 60 + "\n")

    print(f"Content size:    {stats['num_chars']:,} chars / {stats['num_words']} words")
    print(f"Structure:       {stats['num_sections']} sections / {stats['num_lines']} lines")
    print(f"Links:           {stats['num_links']} links")
    print(f"Sources:         {stats['num_sources']} documents")
    print(f"Avg section:     {stats['avg_section_size']:.0f} chars")
    print()
