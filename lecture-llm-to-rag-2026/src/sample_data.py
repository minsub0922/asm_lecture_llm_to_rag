"""
Sample datasets for demonstration and testing.

Includes synthetic documents about a fictional AI company "NovaMind",
test queries, and knowledge graph triples.
"""

from typing import List, Dict, Tuple, Any, Optional

# ============================================================================
# SAMPLE DOCUMENTS
# ============================================================================

SAMPLE_DOCS = [
    {
        "id": "doc_001",
        "title": "NovaMind Company Overview",
        "text": "NovaMind is an AI company founded in 2019 focusing on enterprise knowledge management. Our mission is to help organizations unlock the value of their data through advanced AI and retrieval augmented generation. We serve over 500 customers across finance, healthcare, and tech sectors.",
        "category": "Company",
        "date": "2024-01-15",
    },
    {
        "id": "doc_002",
        "title": "NovaMind Semantic Search Product",
        "text": "Our flagship product SemanticSearch uses neural embeddings to find relevant documents from large corporate knowledge bases. It supports 40+ languages and integrates with common platforms like Slack, Teams, and Confluence. The product achieves 94% accuracy on benchmark datasets.",
        "category": "Product",
        "date": "2024-02-01",
    },
    {
        "id": "doc_003",
        "title": "NovaMind Graph Intelligence Platform",
        "text": "GraphIntel is our newer platform that builds knowledge graphs from unstructured text. It extracts entities, relationships, and concepts automatically. Organizations use it to visualize their organizational knowledge and identify gaps. It's currently in beta with 30 enterprise pilots.",
        "category": "Product",
        "date": "2024-03-10",
    },
    {
        "id": "doc_004",
        "title": "Meet the Leadership Team",
        "text": "CEO Dr. Alice Chen leads NovaMind with 15 years of AI research experience from Stanford. CTO James Rodriguez brings search expertise from Google, while VP of Product Sarah Thompson leads our vision for knowledge systems. The team is passionate about making AI accessible.",
        "category": "Team",
        "date": "2024-01-20",
    },
    {
        "id": "doc_005",
        "title": "Series B Funding Announcement",
        "text": "NovaMind raised $25M in Series B funding in March 2024 led by Sequoia Capital. The funds will accelerate development of graph-based retrieval and expand our sales team. This brings our total funding to $35M since inception.",
        "category": "News",
        "date": "2024-03-15",
    },
    {
        "id": "doc_006",
        "title": "Partnership with DataFlow Systems",
        "text": "We announced a strategic partnership with DataFlow Systems to integrate our retrieval technology into their data warehousing platform. This partnership brings NovaMind to 100,000+ DataFlow users. Integration is scheduled for Q3 2024.",
        "category": "Partnership",
        "date": "2024-02-28",
    },
    {
        "id": "doc_007",
        "title": "Tech Stack and Architecture",
        "text": "NovaMind backend is built with Python and uses vector databases like Pinecone for embeddings storage. We run on AWS with containerized microservices. Our retrieval engine uses FAISS for similarity search and BM25 for keyword matching. Average query latency is under 200ms.",
        "category": "Technical",
        "date": "2024-01-25",
    },
    {
        "id": "doc_008",
        "title": "Customer Success: Finance Corp Case Study",
        "text": "Finance Corp, a major investment bank, implemented SemanticSearch to help their analysts find market research and regulatory documents. They reduced document search time by 70% and improved compliance accuracy. This case study demonstrates ROI improvement of 3x within 6 months.",
        "category": "Case Study",
        "date": "2024-02-15",
    },
    {
        "id": "doc_009",
        "title": "NovaMind Research Lab",
        "text": "Our research team publishes regularly on retrieval-augmented generation, knowledge graph construction, and neural information retrieval. We collaborate with MIT and UC Berkeley on foundational research. Recent papers focus on multi-hop reasoning and temporal reasoning in graphs.",
        "category": "Research",
        "date": "2024-01-10",
    },
    {
        "id": "doc_010",
        "title": "Annual Developer Conference 2024",
        "text": "NovaMind Conference 2024 will be held June 15-17 in San Francisco. We'll cover RAG best practices, knowledge graphs, prompt engineering, and fine-tuning. Early bird tickets are available at special pricing. Last year we had 500 attendees from 25 countries.",
        "category": "Event",
        "date": "2024-03-01",
    },
    {
        "id": "doc_011",
        "title": "Open Source Contributions",
        "text": "NovaMind maintains the open-source RetrieverKit library with 15k GitHub stars. It provides utilities for embedding computation, similarity search, and result reranking. The community has contributed 200+ pull requests. It's the foundation for many RAG implementations.",
        "category": "Open Source",
        "date": "2024-02-20",
    },
    {
        "id": "doc_012",
        "title": "Semantic Search Benchmark Results",
        "text": "Our latest benchmark shows SemanticSearch outperforms competitors on TREC and Natural Questions datasets. We achieve 62.5% MRR on Natural Questions vs 59.2% for the leading competitor. Performance improves further with our reranking module.",
        "category": "Research",
        "date": "2024-03-05",
    },
    {
        "id": "doc_013",
        "title": "Healthcare Industry Solution",
        "text": "NovaMind launched a specialized solution for healthcare providers to search medical literature and clinical guidelines. The solution includes HIPAA compliance and integration with EHR systems. Early adoption in 15 hospitals shows 40% improvement in clinical decision support.",
        "category": "Product",
        "date": "2024-02-10",
    },
    {
        "id": "doc_014",
        "title": "Advisory Board Members",
        "text": "Our advisory board includes Dr. Yann LeCun (Meta AI), Fei-Fei Li (Stanford HAI), and Dario Amodei (Anthropic). They guide our long-term research direction and industry partnerships. Board meetings happen quarterly to discuss emerging trends in knowledge systems.",
        "category": "Team",
        "date": "2024-01-05",
    },
    {
        "id": "doc_015",
        "title": "Embedding Models and Fine-tuning",
        "text": "NovaMind developed proprietary embedding models fine-tuned on domain-specific data. Our domain-specialized embeddings outperform general models like all-MiniLM by 8% on task-specific benchmarks. We offer fine-tuning services for customers with specialized vocabularies.",
        "category": "Technical",
        "date": "2024-02-25",
    },
    {
        "id": "doc_016",
        "title": "Knowledge Graph Construction Pipeline",
        "text": "Our GraphIntel platform includes NLP components for entity recognition, relationship extraction, and coreference resolution. The pipeline handles 10,000 documents/hour on standard hardware. Achieved 85% precision and 78% recall on entity extraction benchmarks.",
        "category": "Technical",
        "date": "2024-03-12",
    },
    {
        "id": "doc_017",
        "title": "Series A and Early Growth",
        "text": "NovaMind's Series A round of $10M was in 2021 led by Accel Partners. The funding helped launch our first product and build a team of 30 people. By 2023, we had achieved $2M ARR and expanded to 50 employees across three offices.",
        "category": "News",
        "date": "2024-01-08",
    },
    {
        "id": "doc_018",
        "title": "Reranking and Ranking Architectures",
        "text": "NovaMind uses a two-stage ranking pipeline. First stage retrieves top-100 with sparse and dense methods. Second stage uses a fine-tuned cross-encoder to rerank and select top-10. This architecture improves recall at k=10 by 12% compared to single-stage retrieval.",
        "category": "Technical",
        "date": "2024-03-08",
    },
    {
        "id": "doc_019",
        "title": "Customer Support Excellence",
        "text": "Our customer success team has achieved 95% satisfaction rating across 500 customers. We provide 24/7 support, quarterly business reviews, and personalized onboarding. Average customer lifetime value is $180k with retention rate above 92%.",
        "category": "Business",
        "date": "2024-02-05",
    },
    {
        "id": "doc_020",
        "title": "Roadmap 2024-2025: Multimodal and Temporal Reasoning",
        "text": "Our product roadmap includes multimodal retrieval for documents with images/videos and temporal reasoning for time-aware queries. We're developing a temporal knowledge graph to handle versioning and causality. These features will ship in Q4 2024 and Q1 2025.",
        "category": "Product",
        "date": "2024-03-18",
    },
]

# ============================================================================
# SAMPLE QUERIES
# ============================================================================

SAMPLE_QUERIES = [
    # Simple factual queries
    "What is NovaMind?",
    "Who is the CEO of NovaMind?",
    "What is the flagship product?",
    # Multi-hop reasoning
    "Who leads the product team and what products do they oversee?",
    "How much funding has NovaMind raised and from which investors?",
    # Relationship-based
    "What is the partnership with DataFlow Systems about?",
    "Which industries use NovaMind and why?",
    # Temporal and detailed
    "What happened at NovaMind in March 2024?",
    "What is the technical architecture of SemanticSearch?",
    # Complex multi-step
    "What are the key differences between our products and how do they work together?",
]

# ============================================================================
# KNOWLEDGE GRAPH TRIPLES
# ============================================================================

SAMPLE_GRAPH_TRIPLES = [
    # Company and People
    ("NovaMind", "founded_in", "2019"),
    ("NovaMind", "has_ceo", "Dr. Alice Chen"),
    ("NovaMind", "has_cto", "James Rodriguez"),
    ("NovaMind", "has_vp_product", "Sarah Thompson"),
    ("Dr. Alice Chen", "worked_at", "Stanford"),
    ("James Rodriguez", "worked_at", "Google"),
    # Funding
    ("NovaMind", "raised_series_a", "$10M"),
    ("NovaMind", "raised_series_b", "$25M"),
    ("NovaMind", "series_a_led_by", "Accel Partners"),
    ("NovaMind", "series_b_led_by", "Sequoia Capital"),
    # Products
    ("NovaMind", "makes_product", "SemanticSearch"),
    ("NovaMind", "makes_product", "GraphIntel"),
    ("SemanticSearch", "has_accuracy", "94%"),
    ("GraphIntel", "in_beta", "true"),
    # Partnerships
    ("NovaMind", "partnered_with", "DataFlow Systems"),
    ("DataFlow Systems", "integration_date", "Q3 2024"),
    # Technologies
    ("NovaMind", "uses_technology", "Python"),
    ("NovaMind", "uses_technology", "AWS"),
    ("NovaMind", "uses_library", "FAISS"),
    ("NovaMind", "uses_database", "Pinecone"),
    # Case Studies and Customers
    ("Finance Corp", "uses_product", "SemanticSearch"),
    ("Finance Corp", "reduced_search_time_by", "70%"),
    # Advisory
    ("Yann LeCun", "advises", "NovaMind"),
    ("Fei-Fei Li", "advises", "NovaMind"),
    ("Dario Amodei", "advises", "NovaMind"),
    # Events
    ("NovaMind", "hosts_conference", "NovaMind Conference 2024"),
    ("NovaMind Conference 2024", "date", "June 15-17"),
    ("NovaMind Conference 2024", "location", "San Francisco"),
    # Open Source
    ("NovaMind", "maintains", "RetrieverKit"),
    ("RetrieverKit", "stars_on_github", "15000"),
]

# ============================================================================
# FUNCTIONS TO RETRIEVE DATA
# ============================================================================


def get_sample_corpus() -> List[Dict[str, Any]]:
    """
    Get the full sample corpus of documents.

    Returns:
        List of document dictionaries
    """
    return SAMPLE_DOCS.copy()


def get_small_corpus() -> List[Dict[str, Any]]:
    """
    Get a small subset of documents for quick demos (e.g., CAG).

    Returns:
        List of 5 document dictionaries
    """
    return SAMPLE_DOCS[:5].copy()


def get_sample_queries() -> List[str]:
    """
    Get the list of sample queries.

    Returns:
        List of query strings
    """
    return SAMPLE_QUERIES.copy()


def get_graph_triples() -> List[Tuple[str, str, str]]:
    """
    Get knowledge graph triples.

    Returns:
        List of (subject, relation, object) tuples
    """
    return SAMPLE_GRAPH_TRIPLES.copy()


def get_documents_by_category(category: str) -> List[Dict[str, Any]]:
    """
    Get documents filtered by category.

    Args:
        category: Category to filter by (e.g., 'Product', 'Team', 'News')

    Returns:
        List of matching documents
    """
    return [doc for doc in SAMPLE_DOCS if doc.get("category") == category]


def get_document_by_id(doc_id: str) -> Optional[Dict[str, Any]]:
    """
    Get a single document by ID.

    Args:
        doc_id: Document ID

    Returns:
        Document dict or None if not found
    """
    for doc in SAMPLE_DOCS:
        if doc["id"] == doc_id:
            return doc.copy()
    return None


def list_categories() -> List[str]:
    """
    Get unique categories in the corpus.

    Returns:
        List of category names
    """
    categories = set(doc.get("category", "Unknown") for doc in SAMPLE_DOCS)
    return sorted(list(categories))
