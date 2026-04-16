"""
General utility functions for the lecture.

Includes: pretty printing, text truncation, timing, and markdown formatting.
"""

from contextlib import contextmanager
from typing import Dict, List, Any
import time


def print_section(title: str, width: int = 80) -> None:
    """
    Print a pretty section header.

    Args:
        title: Section title text
        width: Total width of the header line
    """
    separator = "=" * width
    padding = (width - len(title) - 2) // 2
    print("\n" + separator)
    print(f"{' ' * padding} {title}")
    print(separator + "\n")


def print_comparison(title: str, items_dict: Dict[str, Any], indent: int = 2) -> None:
    """
    Display a side-by-side comparison of items.

    Args:
        title: Comparison title
        items_dict: Dictionary with keys as labels and values as items to compare
        indent: Indentation level
    """
    print_section(title)
    for label, item in items_dict.items():
        print(f"  {label}:")
        print(f"    {item}\n")


def display_answer_comparison(
    question: str, answers_dict: Dict[str, str]
) -> None:
    """
    Show LLM-only answer vs RAG-augmented answer side-by-side.

    Args:
        question: The question being answered
        answers_dict: Dict with keys like 'LLM-Only', 'RAG', 'Graph-RAG', etc.
    """
    print_section(f"Question: {question}")

    for approach, answer in answers_dict.items():
        print(f"[{approach}]")
        print(f"{answer}")
        print()


@contextmanager
def timer(name: str = "Operation") -> None:
    """
    Context manager to time code blocks.

    Usage:
        with timer("Embedding"):
            embeddings = compute_embeddings(texts)
    """
    start = time.time()
    try:
        yield
    finally:
        elapsed = time.time() - start
        print(f"⏱  {name} took {elapsed:.3f}s")


def truncate_text(text: str, max_len: int = 200, suffix: str = "...") -> str:
    """
    Truncate text to max length with ellipsis.

    Args:
        text: Text to truncate
        max_len: Maximum length
        suffix: Suffix to append if truncated

    Returns:
        Truncated text
    """
    if len(text) <= max_len:
        return text
    return text[: max_len - len(suffix)] + suffix


def create_markdown_table(headers: List[str], rows: List[List[str]]) -> str:
    """
    Create a markdown table string.

    Args:
        headers: List of column headers
        rows: List of rows, each row is a list of cell values

    Returns:
        Markdown table as string
    """
    # Header
    header_line = "| " + " | ".join(headers) + " |"
    separator_line = "|" + "|".join(["---"] * len(headers)) + "|"

    # Rows
    row_lines = []
    for row in rows:
        row_line = "| " + " | ".join(str(cell) for cell in row) + " |"
        row_lines.append(row_line)

    return "\n".join([header_line, separator_line] + row_lines)


def print_markdown_table(headers: List[str], rows: List[List[str]]) -> None:
    """
    Print a markdown table.

    Args:
        headers: List of column headers
        rows: List of rows, each row is a list of cell values
    """
    print(create_markdown_table(headers, rows))


def format_doc_display(doc: Dict[str, Any], max_text_len: int = 150) -> str:
    """
    Format a document for display.

    Args:
        doc: Document dict with 'title', 'text', and optionally metadata
        max_text_len: Maximum length for text preview

    Returns:
        Formatted string
    """
    title = doc.get("title", "Untitled")
    text = doc.get("text", "")
    truncated = truncate_text(text, max_text_len)

    result = f"[{title}]\n{truncated}"

    # Add metadata if present
    if "date" in doc:
        result += f"\n  (Date: {doc['date']})"
    if "category" in doc:
        result += f" [Category: {doc['category']}]"

    return result


def print_dict_as_tree(data: Dict[str, Any], indent: int = 0) -> None:
    """
    Print a nested dict as a tree structure.

    Args:
        data: Dictionary to print
        indent: Current indentation level
    """
    for key, value in data.items():
        print("  " * indent + f"├─ {key}")
        if isinstance(value, dict):
            print_dict_as_tree(value, indent + 1)
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    print("  " * (indent + 1) + f"├─ [{i}]")
                    print_dict_as_tree(item, indent + 2)
                else:
                    print("  " * (indent + 1) + f"├─ [{i}] {item}")
        else:
            print("  " * (indent + 1) + f"└─ {value}")
