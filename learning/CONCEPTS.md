# 개념 태그 지도 (오전 Anthropic · 오후 연구실 공용)

공부한 논문들이 서로 어디서 이어지는지 보는 파일. 사용자 요청(2026-12-15): 공부할수록 최근 것을 잊지 않고, 논문끼리의 연결을 기억하고 싶다.
쓰는 법은 공통 지침(learning-loop.md) C절 "복습"과 "연결 지도" 단계에 있다. 노트에는 맨 아래 쪽 `## 연결` 절에 태그와 2~3편만 적는다.

## 태그 규칙
- **생각 태그**: 논문이 *어떻게 생각하게 만드는지*. 이게 같아야 "이어진다"고 말한다.
- **주제 태그**: 무엇에 관한 논문인지. 주제만 같으면 **"직접 연결 없음"**으로 말한다(억지 연결 금지: 같이 나타남 ≠ 이어짐).
- **사람 태그**(`@`): 같은 연구실·팀. 연구실 스터디의 "연구실 흐름"은 이 축으로 본다. Anthropic은 저자가 매번 달라 팀 단위로만, 노트에 적힌 것만 쓴다.
- 논문 하나에 생각 태그 1~3개 + 주제 태그 0~2개. 새 태그는 두 편 이상에 붙을 때만 만든다. 태그 이름을 바꾸면 이 파일과 노트를 같이 고친다.

## 생각 태그

| 태그 | 이 태그가 묻는 것 | 논문 |
|---|---|---|
| `인과-상관` | 같이 움직였다 / 줄였다 / 같이 나왔다 ≠ 원인이다. 무엇까지 말할 수 있나 | 12-09 Coding agents(무작위 실험이라 말할 수 있음) · 12-12 공출현 네트워크(같이 나옴, 왜인지 모름) · 12-13 Pretraining misalignment(빼면 줄었지만 주범인지 모름) · 12-13 Read-Grep-Synthesize(골라 준 덕인지 무작위와 비교) · 12-15 Wellbeing(관찰이라 방향 모름) · 12-16 Scaling agents(회사 가속은 동시 변화라 못 가림, 팀 크기만 바꾼 시험으로 일부 분리) · 12-17 Undercurrents(노출 산업 생산성이 더 올랐지만 AI 때문인지 모름) · 12-20 Neuron basis(켜진 문장은 상관, 끄기로 확인. 꺼서 줄면 필요한 것이지 충분한 것은 모름) |
| `시험지-만들기` | 문제를 *푸는* 논문인가, 잴 *시험지를 만드는* 논문인가 | 12-10 AIM-SciQA · 12-11 Jamendo-MT-QA · 12-14 HHH Robots · 12-15 차트 vs 지식(CVLAT) |
| `채점-믿을-수-있나` | 점수·채점자·지표가 진짜 실력을 재나 | 12-08 Pacing the frontier(loss는 RL 실력을 못 봄) · 12-10 AIM-SciQA(채점 모델이 시험도 봄) · 12-11 Jamendo-MT-QA(메모가 틀리면 맞는 답이 오답) · 12-13 Read-Grep-Synthesize(AI 심사관 하나) · 12-15 차트 vs 지식(맞혀도 읽었는지 알았는지 모름) · 12-16 Scaling agents(메시지·코드 양은 생산성을 과대평가) · 12-19 FlashProve(어긋남 점수는 "가깝다"만 봄, 축소판은 통과) · 12-20 Neuron basis(켜진 문장 기반 자동 설명은 John을 놓침, "읽힌다"는 J-lens 한 렌즈 기준) |
| `조건이-바뀌면` | 한 조건에서 잘하는 것이 다른 조건으로 옮겨 가나 | 12-11 Jamendo-MT-QA(고르기 O, 설명하기 X) · 12-12 Multi-agent governance(혼자 멀쩡, 모이면 실패) · 12-14 HHH Robots(글로는 착함, 로봇으로는 실패) · 12-15 차트 vs 지식(숫자를 바꾸면 점수가 떨어짐, 지시로 옮겨지나) · 12-16 Scaling agents(팀을 키운 효과가 과제마다 0.38~0.91) |
| `지식-잇기` | 흩어진 것을 점과 선으로 이으면 무엇이 보이나 | 12-10 AIM-SciQA(두 논문 엮기) · 12-12 공출현 네트워크 · 12-13 Read-Grep-Synthesize(다른 분야 기법 잇기) · 12-14 PubMed KG 2.0 |
| `추정·후보` | "찾았다"가 확정인가, 후보·추정·시나리오인가 | 12-10 Dwarf planet(후보 천체) · 12-11 Acceleration(시나리오 비율 ≠ 확률) · 12-14 PubMed KG 2.0(저자 = 발명자 연결은 추정) · 12-17 Undercurrents(AI 몫은 연 0.3~1%p 범위 추정) · 12-18 Claude Conjectures(수만 → 수백 추측 → 4개만 예비 증거) |

## 주제 태그

| 태그 | 논문 |
|---|---|
| `AI가-연구를-돕나` | 12-09 Coding agents · 12-10 Dwarf planet · 12-11 Acceleration · 12-13 Read-Grep-Synthesize · 12-16 Scaling agents · 12-18 Claude Conjectures |
| `AI-정렬·안전` | 12-08 Pacing the frontier · 12-12 Multi-agent governance · 12-13 Pretraining misalignment · 12-14 HHH Robots · 12-19 FlashProve · 12-20 Neuron basis · 12-21 Neuron basis part 2 |
| `AI와-사회` | 12-09 Coding agents · 12-11 Acceleration · 12-12 Multi-agent governance · 12-15 Wellbeing · 12-17 Undercurrents |

## 사람 태그

| 태그 | 논문 |
|---|---|
| `@송민-연구실` (연세대) | 12-10 AIM-SciQA · 12-11 Jamendo-MT-QA · 12-12 공출현 네트워크 · 12-13 Read-Grep-Synthesize · 12-14 PubMed KG 2.0 (5편 종합: [SUMMARY](../lab-papers/yonsei-min-song/SUMMARY.md)) |
| `@서진욱-연구실` (서울대 HCI Lab) | 12-15 차트 vs 지식(CVLAT) |
| `@Anthropic-Alignment-Science` | 12-13 Pretraining misalignment · 12-14 HHH Robots |

## 논문별 태그 (새 논문은 여기 한 줄 + 위 표에 추가)

| 날짜 | 트랙 | 논문 | 생각 태그 | 주제·사람 태그 |
|---|---|---|---|---|
| 12-08 | 오전 | [Pacing the frontier](../anthropic-papers/2026-12-08-measuring-capabilities-pacing-frontier.md) | 채점-믿을-수-있나 | AI-정렬·안전 |
| 12-09 | 오전 | [Coding agents in the social sciences](../anthropic-papers/2026-12-09-coding-agents-social-sciences.md) | 인과-상관 | AI가-연구를-돕나 · AI와-사회 |
| 12-10 | 오전 | [Dwarf planet](../anthropic-papers/2026-12-10-dwarf-planet-public-data.md) | 추정·후보 | AI가-연구를-돕나 |
| 12-10 | 오후 | [AIM-SciQA](../lab-papers/yonsei-min-song/2026-12-10-aim-sciqa.md) | 시험지-만들기 · 채점-믿을-수-있나 · 지식-잇기 | @송민-연구실 |
| 12-11 | 오전 | [Acceleration in AI capabilities](../anthropic-papers/2026-12-11-acceleration-ai-capabilities.md) | 추정·후보 | AI가-연구를-돕나 · AI와-사회 |
| 12-11 | 오후 | [Jamendo-MT-QA](../lab-papers/yonsei-min-song/2026-12-11-jamendo-mt-qa.md) | 시험지-만들기 · 채점-믿을-수-있나 · 조건이-바뀌면 | @송민-연구실 |
| 12-12 | 오전 | [Multi-agent governance](../anthropic-papers/2026-12-12-multi-agent-governance.md) | 조건이-바뀌면 | AI-정렬·안전 · AI와-사회 |
| 12-12 | 오후 | [공출현 네트워크](../lab-papers/yonsei-min-song/2026-12-12-algorithm-cooccurrence-network.md) | 지식-잇기 · 인과-상관 | @송민-연구실 |
| 12-13 | 오전 | [Pretraining misalignment](../anthropic-papers/2026-12-13-pretraining-misalignment.md) | 인과-상관 | AI-정렬·안전 · @Anthropic-Alignment-Science |
| 12-13 | 오후 | [Read, Grep, and Synthesize](../lab-papers/yonsei-min-song/2026-12-13-read-grep-synthesize.md) | 인과-상관 · 채점-믿을-수-있나 · 지식-잇기 | AI가-연구를-돕나 · @송민-연구실 |
| 12-14 | 오전 | [HHH Robots](../anthropic-papers/2026-12-14-hhh-robots.md) | 시험지-만들기 · 조건이-바뀌면 | AI-정렬·안전 · @Anthropic-Alignment-Science |
| 12-14 | 오후 | [PubMed KG 2.0](../lab-papers/yonsei-min-song/2026-12-14-pubmed-knowledge-graph-2.md) | 지식-잇기 · 추정·후보 | @송민-연구실 |
| 12-15 | 오전 | [Wellbeing and AI use](../anthropic-papers/2026-12-15-wellbeing-ai-use.md) | 인과-상관 | AI와-사회 |
| 12-15 | 오후 | [차트 vs 지식 (Visual and Factual Correctness)](../lab-papers/snu-jinwook-seo/2026-12-15-visual-factual-correctness.md) | 시험지-만들기 · 채점-믿을-수-있나 · 조건이-바뀌면 | @서진욱-연구실 |
| 12-16 | 오전 | [Scaling agents](../anthropic-papers/2026-12-16-scaling-agents.md) | 인과-상관 · 채점-믿을-수-있나 · 조건이-바뀌면 | AI가-연구를-돕나 |
| 12-17 | 오전 | [Economic Index: Undercurrents](../anthropic-papers/2026-12-17-economic-index-undercurrents.md) | 인과-상관 · 추정·후보 | AI와-사회 |
| 12-18 | 오전 | [Claude Conjectures](../anthropic-papers/2026-12-18-claude-conjectures.md) | 추정·후보 | AI가-연구를-돕나 |

## 지도를 그리는 규칙 (스터디가 따름)
1. 오늘 논문에 태그를 붙인다(위 표에서 고르고, 맞는 게 없으면 새로 만들되 두 편 이상일 때만).
2. 생각 태그를 가장 많이 공유하는 논문 중 **2~3편만** 고른다. 같으면 최근 것 우선, 1주 전 것 하나를 섞는다.
3. 각 연결에 **닮은 점 한 줄 + 다른 점 한 줄**. 다른 점이 없으면 연결이 아니라 같은 논문 반복이니 뺀다.
4. 주제·사람 태그만 겹치면 이어졌다고 하지 않는다. 적더라도 "(주제만 같음 · 직접 연결 없음)"으로 표시한다. 생각 태그가 겹치는 논문이 없는 날은 "직접 연결 없음" 한 줄로 끝내도 된다.
5. 근거는 노트 내용만. 두 논문이 서로 인용했는지 같은 원문 사실은 확인하지 않았으면 쓰지 않는다.
| 12-19 | 오전 | [FlashProve 업데이트](../anthropic-papers/2026-12-19-flashprove-progress.md) | 채점-믿을-수-있나 | AI-정렬·안전 |
| 12-20 | 오전 | [Neuron basis part 1](../anthropic-papers/2026-12-20-neuron-basis-objections.md) | 인과-상관 · 채점-믿을-수-있나 | AI-정렬·안전 |
| 12-21 | 오전 | [Neuron basis part 2](../anthropic-papers/2026-12-21-neuron-basis-applications.md) | 채점-믿을-수-있나 · 인과-상관 | AI-정렬·안전 |
