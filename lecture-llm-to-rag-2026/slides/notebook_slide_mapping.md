# Notebook ↔ Slide Mapping (v2, 2026)

새 강연 구성(Part 0–13, 총 56슬라이드)에 맞춘 기존 노트북 매핑.

| Notebook | 대응 슬라이드 | 역할 |
|---|---|---|
| `00_setup_and_overview.ipynb` | 오프닝 전 | 환경 세팅·데모 인덱스 |
| `01_llm_evolution_and_prompting.ipynb` | **Slides 5–15** (Part 1–2) | Transformer/ChatGPT 초기 체감, instruction sensitivity |
| `02_multimodal_intro_demo.ipynb` | **Slides 26–29** (Part 6) | 멀티모달 · agent 감각 |
| `03_embeddings_vector_search_visualized.ipynb` | **Slides 34–35** (Part 8) | 임베딩·시맨틱 서치 직관 |
| `04_basic_rag_demo.ipynb` | **Slides 36–37** (Part 8) | Naive RAG와 실패 모드 |
| `05_better_rag_hybrid_rerank.ipynb` | **Slide 38** (Part 8) | Hybrid + rerank로 개선 |
| `06_graphdb_kg_structured_context_demo.ipynb` | **Slides 40–44** (Part 9) | Graph DB · KG · GraphRAG |
| `07_cag_vs_rag_small_corpus_demo.ipynb` | **Slides 45–47** (Part 10) | CAG vs RAG 비교 |
| `08_llm_wiki_compilation_demo.ipynb` | **Slides 48–50** (Part 11) | LLM Wiki · Knowledge Ops |

## 데모 순서 권장안 (3시간)

| 구간 | 슬라이드 | 노트북 |
|---|---|---|
| Part 1–2 후 | 12→13 사이 | `01_llm_evolution_and_prompting` |
| Part 6 중  | 28→29 사이 | `02_multimodal_intro_demo` (선택) |
| Part 8 초 | 35→36 사이 | `03_embeddings_vector_search_visualized` |
| Part 8 중 | 37→38 사이 | `04_basic_rag_demo` → `05_better_rag_hybrid_rerank` |
| Part 9 말미 | 44 뒤 | `06_graphdb_kg_structured_context_demo` |
| Part 10 말미 | 47 뒤 | `07_cag_vs_rag_small_corpus_demo` |
| Part 11 말미 | 50 뒤 | `08_llm_wiki_compilation_demo` |

노트북 내용 자체는 변경하지 않았고, 각 노트북 첫 셀에 "어느 슬라이드와 대응하는지" 배너만 추가했다.
필요 시 세부 코드/데이터는 기존 그대로 사용 가능하다.
