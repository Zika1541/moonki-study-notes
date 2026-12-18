# 대학원·기업 논문 스터디 진행 상황

규칙: 한 기관의 최신 논문 5편을 5일 연속, 하루 1편. 5편이 끝나면 다음 기관.

## 기관 순서
1. 연세대 문헌정보학과 송민 교수 (TSMM Lab) ✓ 완료 (12-14, [SUMMARY](./yonsei-min-song/SUMMARY.md))
2. **서울대 컴퓨터공학부 서진욱 교수 (HCI Lab)** ← 진행 중 (1/5, slug: snu-jinwook-seo)
3. 서울대 데이터사이언스대학원 강민석 교수
4. 중앙대 곽일엽 교수 연구실
5. 연세대 문헌정보학과 주영준 교수 (DataLab)
6. 명지대 문헌정보학과 이재윤 교수
7. 이화여대 문헌정보학과 정은경 교수
8. 성균관대 조재민 교수

## 현재 기관: 서울대 서진욱 교수 (HCI Lab) (slug: snu-jinwook-seo) · 1/5
- 소속 확인 (2026-12-15): 1번 논문(arXiv 2026-06) 저자 정보에 Seoul National University, jseo@snu.ac.kr 교신. OpenAlex 최근 소속도 서울대. 이동 정보는 찾지 못함.
- 선정 방법: 이 세션에서 DBLP는 봇 확인 페이지, 연구실 홈페이지(hcil.snu.ac.kr)는 연결이 끊겨 OpenAlex 저자 목록(2025-06 이후 23편)에서 골랐다. 원문을 공개로 읽을 수 있는 것(arXiv)과 내 관심사(해석가능성·임베딩 시각화·LLM)에 가까운 것을 우선했다.
- 제외: CrossLit(CHI 2026, 문헌 리뷰 시각화, 관심사와 가장 가깝지만 arXiv 공개본 없음, ACM 사이트는 이 세션에서 열리지 않음), OncoClaim·UIST 2026(공개본 접근 불가), GhostUI·UI 생성(관심사와 멂).

| # | 날짜 | 논문 | 학회/저널 | 링크 | 상태 |
|---|---|---|---|---|---|
| 1 | 2026-12-15 | Disentangling Visual and Factual Correctness in LVLMs' Visualization Literacy | IEEE TVCG 2026 | https://arxiv.org/abs/2606.03142 | 완료 (설명 검증 통과, [노트](./snu-jinwook-seo/2026-12-15-visual-factual-correctness.md)) |
| 2 | 2026-12-16 | Revisiting Channel Effectiveness: A Multi-Dimensional Evaluation with Primitive Visual Stimuli | arXiv 2026-08 | https://arxiv.org/abs/2608.04435 | 미완료(설명 검증 전): 12-16 스레드는 복습 1문제에서 멈춤, 12-17에 Gemini로 복습·사전 질문·카드 설명까지 하고 검증 전 중단(카드 ①④는 고르기로 부분 도달, ②③ 미도달). 이어 갈 때는 카드 ②③부터 |
| 3 | 2026-12-17 | TailVis: Expressive Chart Refinement Preserving Data-Binding Integrity | arXiv 2026-07 | https://arxiv.org/abs/2607.25386 | 예정 |
| 4 | 2026-12-18 | InFerActive: Interactive Tree-Based Exploration of LLM Sampling for Safety Evaluation | arXiv 2025-12 | https://arxiv.org/abs/2512.10234 | 예정 |
| 5 | 2026-12-19 | Stop Misusing t-SNE and UMAP for Visual Analytics | arXiv 2025-06 | https://arxiv.org/abs/2506.08725 | 예정 |

## 완료 기관: 연세대 송민 교수 (slug: yonsei-min-song) · 5/5 · [SUMMARY](./yonsei-min-song/SUMMARY.md)
- 소속 확인 (2026-12-10): ScienceDirect 저자 정보·Yonsei Pure 모두 연세대 문헌정보학과로 표시. 학과 전임교수 목록 미표시 문제는 이전 조사에서 발견됨 → 학생 지도 가능 여부는 메일로 확인 필요 (확실하지 않음)

| # | 날짜 | 논문 | 학회/저널 | 링크 | 상태 |
|---|---|---|---|---|---|
| 1 | 2026-12-10 | Automatic Inter-document Multi-hop Scientific QA Generation (AIM-SciQA) | LREC 2026 | https://aclanthology.org/2026.lrec-1.409/ | 완료 (12-11 설명 검증 통과, [노트](./yonsei-min-song/2026-12-10-aim-sciqa.md)) |
| 2 | 2026-12-11 | Jamendo-MT-QA: A Benchmark for Multi-Track Comparative Music Question Answering | Findings of ACL 2026 | https://aclanthology.org/2026.findings-acl.125/ | 완료 (설명 검증 통과, [노트](./yonsei-min-song/2026-12-11-jamendo-mt-qa.md)) |
| 3 | 2026-12-12 | Exploring academic influence of algorithms by co-occurrence network based on full-text of academic papers | Aslib J. of Information Management (2024, DOI 10.1108/AJIM-09-2023-0352) | https://arxiv.org/abs/2606.24099 | 완료 (설명 검증 통과, [노트](./yonsei-min-song/2026-12-12-algorithm-cooccurrence-network.md)) |
| 4 | 2026-12-13 | Read, Grep, and Synthesize: Diagnosing Cross-Domain Seed Exposure for LLM Research Ideation | arXiv 프리프린트 2026-05 | https://arxiv.org/abs/2605.11532 | 완료 (설명 검증 통과, [노트](./yonsei-min-song/2026-12-13-read-grep-synthesize.md)) |
| 5 | 2026-12-14 | PubMed knowledge graph 2.0: Connecting papers, patents, and clinical trials in biomedical science | Scientific Data 2025 | https://arxiv.org/abs/2410.07969 | 완료 (설명 검증 통과, [노트](./yonsei-min-song/2026-12-14-pubmed-knowledge-graph-2.md)) |

- 2026-12-11: 지식 엔티티 검색 논문(원래 2번)은 ScienceDirect 원문 접근 불가(robots 차단, 공개본 검색 실패) → Jamendo-MT-QA(원래 5번)와 순서 교체.
- Jamendo-MT-QA 원문에서 송민 교수 소속이 Onoma AI로만 표기됨(AIM-SciQA는 연세대·OnomaAI 병기). 학생 지도 여부와 함께 확인 필요.

- 2026-12-12: 수사 기법·인용 논문(원래 3번)은 Elsevier 유료, OpenAlex 기준 공개본 없음 → 알고리즘 공출현 네트워크(원래 4번, arXiv 공개본 있음)와 순서 교체. 이 논문 교신저자는 Chengzhi Zhang, 송민 교수는 공동 저자.

- 2026-12-13: 수사 기법·인용 논문(Meng, Koh, Zheng, Ba, Song, J. of Informetrics 2025)은 다시 찾았지만 공개본 없음(OpenAlex closed, ResearchGate 원문 없음, ScienceDirect robots 차단) → 송민 교수 교신 arXiv 공개 논문 Read, Grep, and Synthesize(2026-05)로 교체. 저자 표기 Yunju Choi(연세대), Min Song(OnomaAI, 교신 이메일 yonsei.ac.kr).

- 2026-12-14: 지식 엔티티 검색 논문(J. of Informetrics 2026, DOI 10.1016/j.joi.2026.101846)은 OpenAlex 기준 비공개(초록도 없음) → 송민 교수 공동 저자 공개 논문 PubMed Knowledge Graph 2.0(교신 Jian Xu, 중산대)으로 교체.

원문을 못 읽는 논문은 같은 교수의 다른 최신 논문으로 교체하고 이유를 남긴다.
