# From LLM to LLM Wiki — Lecture Outline v2 (2026)

## 컨셉 요약 (5~10줄)
이 강연은 "좋은 모델 하나를 고르는 시대"에서 "좋은 AI 시스템을 설계하는 시대"로 넘어온
흐름을 SW 개발자 관점에서 정리한다. Transformer/ChatGPT가 열어젖힌 대화형 LLM의
대중화, Perplexity가 제품 경험으로 대중화한 answer engine, OpenAI SearchGPT로
이어진 검색 결합형 생성, o1·DeepSeek의 reasoning 시대, Gemini long context와
Claude의 agentic coding이 만든 시스템 경쟁 지형을 따라가며, 왜 VectorDB·RAG·
GraphRAG·CAG·LLM Wiki 같은 "외부 지식 구조"가 산업의 중심축이 되었는지를 보여준다.
청중이 떠나며 갖게 될 질문은 "어떤 모델이 제일 좋은가"가 아니라 "이 문제에는 어떤
컨텍스트 전략이 맞는가"다.

---

## 전체 슬라이드 목차 (총 56장, 약 180분)

Part 0 — Opening (10분)
 1. Title
 2. 오늘의 질문 — 좋은 모델 vs 좋은 AI 시스템
 3. 발표 로드맵 (14개 토픽)
 4. 왜 지금 LLM 전체 지형을 다시 보는가

Part 1 — Transformer와 ChatGPT 초기 (25분, 상세)
 5. Transformer 이전 NLP의 한계 (RNN/LSTM)
 6. Attention Is All You Need — 왜 게임체인저였나
 7. Self-Attention 직관적으로 이해하기
 8. Pretraining → Scaling → GPT-3
 9. InstructGPT & RLHF — "잘 말하는 모델"의 탄생
 10. 2022년 ChatGPT 충격 — 무엇이 새로웠는가
 11. 초기 ChatGPT의 3대 한계: 최신성·출처·환각
 12. 이 시점의 핵심 메시지

Part 2 — LLM 대중화와 API 시대 (10분)
 13. API 시대: 개발자 도구로의 LLM
 14. 프롬프트 엔지니어링의 등장과 한계
 15. Instruction tuning 이후의 경쟁축

Part 3 — Perplexity와 Answer Engine의 충격 (15분)
 16. 초기 ChatGPT가 남긴 공백
 17. Perplexity 등장 — RAG를 "제품 경험"으로 대중화
 18. 사람들이 체감한 4가지 충격 포인트
 19. "검색엔진"이 아니라 "answer engine"이라는 패턴

Part 4 — SearchGPT와 시장의 방향 전환 (10분)
 20. SearchGPT / ChatGPT Search — OpenAI의 응답
 21. 모델 단품 경쟁 → 검색·Grounding·UX 경쟁으로

Part 5 — Reasoning 모델 시대 (15분)
 22. 왜 "생각하는 모델"이 필요해졌나
 23. OpenAI o1 — test-time compute의 등장
 24. DeepSeek-R1 — 오픈 reasoning / RL 기반 / 비용 효율
 25. Reasoning 시대의 개발자 의미

Part 6 — Long Context · Multimodal · Agent (20분)
 26. Gemini — long context와 멀티모달 워크플로우
 27. Claude Sonnet/Opus — coding과 long-running agent
 28. 멀티모달 이해: 텍스트 + 이미지 + 음성 + 비디오
 29. Agent 시대: tool use, planning, autonomy
 30. 빅테크 사례로 보는 생성형 AI 활용
 31. 최신 SOTA LLM들의 포지셔닝 지도

Part 7 — 모델 단품 → 시스템 경쟁으로 (10분)
 32. "모델 하나 고르기" 시대의 종료
 33. 왜 외부 지식 구조가 중심이 되는가

Part 8 — VectorDB와 RAG (25분)
 34. Embedding과 Semantic Search 기초
 35. VectorDB란 무엇인가
 36. RAG의 기본 파이프라인
 37. Naive RAG의 실패 모드
 38. Better RAG: Hybrid, Rerank, Query Rewriting
 39. RAG를 쓸 때와 쓰지 말아야 할 때

Part 9 — Graph DB · Knowledge Graph · GraphRAG (20분)
 40. 벡터만으론 풀 수 없는 관계형 질문
 41. Knowledge Graph의 기본 구조
 42. Graph DB (Neo4j 등) 쿼리 감각
 43. GraphRAG — Microsoft 접근
 44. GraphRAG가 빛나는 질문 vs 과한 질문

Part 10 — CAG (15분)
 45. CAG란 무엇인가 — Cache-Augmented Generation
 46. CAG vs RAG — 문맥을 가져오는 방식의 선택
 47. 언제 CAG가 더 유리한가, 언제 RAG가 필요한가

Part 11 — LLM Wiki (15분)
 48. 단순 검색을 넘어서는 "지식 운영"의 시대
 49. LLM Wiki — LLM 친화적 지식 체계
 50. Knowledge Operating System 관점

Part 12 — 통합 비교 & 정리 (15분)
 51. Long Context vs RAG vs GraphRAG vs CAG vs LLM Wiki
 52. 의사결정 프레임워크
 53. 자주 오해하는 포인트 5가지

Part 13 — 마무리 (10분)
 54. 앞으로 개발자가 가져야 할 감각
 55. 핵심 takeaway 5가지
 56. Q&A

---

## Takeaway 5개
1. 모델을 고르는 시대는 끝났다 — 시스템을 설계하는 시대다.
2. Perplexity는 RAG를 제품 경험으로 대중화했고, SearchGPT로 시장 방향이 확정됐다.
3. Reasoning, long context, agent는 "서로 대체재"가 아니라 "각자 다른 축"이다.
4. RAG·CAG·GraphRAG·LLM Wiki는 서로 다른 문제를 푼다. 선택이 곧 설계다.
5. 지식은 검색이 아니라 "운영"이다 — 사람과 LLM 양쪽이 잘 쓸 구조를 만들어야 한다.

## 청중이 오해하기 쉬운 포인트 5
- Long context가 크면 RAG가 필요 없다? — No. 비용·최신성·감사 가능성 때문에 여전히 필요.
- CAG가 RAG의 상위 호환? — No. 코퍼스 크기·변동성·레이턴시에 따라 선택.
- GraphRAG가 항상 더 좋다? — No. "관계형 질문"에서만 빛난다. 단순 사실 질문에는 과함.
- LLM Wiki = 또 다른 RAG? — No. 검색이 아니라 지식 운영의 문제.
- o1/DeepSeek이 ChatGPT를 대체? — No. 포지셔닝이 다르다. 작업 유형이 결정한다.

## 강조해야 할 비교축
- 최신성 / 출처 / 비용 / 레이턴시 / 추론 깊이 / 관계 질문 처리 / 운영 복잡도

## 디자인 적용 지침 요약
- 모노톤 + markdown 스타일, 포인트 컬러 1개
- H1/H2/H3 위계가 시각적으로 드러나게
- 한 장 한 메시지, bullet은 2~5개
- 비교는 2-column / 표 / blockquote 로
- 장식·그라데이션·화려한 일러스트 금지
