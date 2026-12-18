# Understanding the acceleration in AI capabilities

| 항목 | 내용 |
|---|---|
| 제목 | Understanding the acceleration in AI capabilities (워킹페이퍼: Recursive Self-Improvement and the Pace of AI Progress) |
| 저자/기관 | Charles I. Jones, Johannes Hermle, Benjamin F. Jones, Anton Korinek, Christopher Tonetti, Peter McCrory · Anthropic 경제팀 / The Anthropic Institute Working Paper No. 2026-04 |
| 날짜 | 2026-12-10 |
| 원문 | [블로그](https://www.anthropic.com/research/acceleration-in-ai-capabilities) · [워킹페이퍼](https://www.anthropic.com/research/working-papers/2026-04) · [PDF](https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf) |
| 공부한 날 | 2026-12-11 |
| 분야 유형 | 경제 모델·전망 연구 |
| 학습 분석 | [learning/2026-12-11-anthropic-acceleration-ai-capabilities.md](../learning/2026-12-11-anthropic-acceleration-ai-capabilities.md) |

---

## 핵심 흐름 카드

| 칸 | 내용 |
|---|---|
| 이 논문이 답하려는 질문 | AI가 AI 연구를 돕기 시작했다. 그럼 AI 발전이 계속 빨라질까, 빨라진다면 어디까지? |
| 그래서 한 일 | "AI가 연구를 돕는 고리" vs "아이디어가 점점 고갈됨"의 줄다리기를 경제 성장 모델로 세우고, 정확히 모르는 값은 여러 개 넣어 과거 추세와 맞는 시나리오를 많이 만들어 돌렸다 |
| 알게 된 것 | 고리가 고갈보다 세면 가속한다. 넣어 본 경우 대부분(약 70%)에서 2028년 말쯤 능력이 **"GPT-2에서 지금까지 오른 만큼을 한 번 더"** 오른다. 가속이 없는 직선 추세라면 거기까지 못 간다 |
| 이 논문으로 말할 수 없는 것 | ① 약 70%는 **확률이 아니다**(저자가 고른 시나리오 목록 안의 비율) ② 능력 지수가 오른다고 경제·의학 성과가 바로 따라오지 않는다("지능은 GDP가 아니다") ③ 속도 조절(pacing)을 안 한다는 가정이다 |

## 한 줄 비유

> 광산에서 금을 캐서 더 좋은 곡괭이를 만들고, 그 곡괭이로 또 캔다(자동화 고리). 그런데 광산은 깊어질수록 같은 삽질에 나오는 금이 줄어든다(아이디어 고갈). **곡괭이가 좋아지는 속도가 광산이 깊어지는 속도를 이기면 가속.**
> (대화 중 나온 변형: 비트코인 채굴처럼 할수록 같은 노력의 보상이 줄어든다. 단 비트코인은 프로토콜이 일부러 난이도를 올리고, β는 쉬운 아이디어가 먼저 소진돼 저절로 생긴다는 점이 다르다.)

---

## 1. 문제 정의

- Anthropic은 Claude가 AI 연구 속도를 높이고 있고, 전체 능력 발전 속도를 두 배로 만들고 있을 수 있다고 본다.
- 질문: 이런 **재귀적 자기 개선(RSI)** 이 계속 가속으로 이어질 조건은 무엇이고, 그렇다면 몇 년 안에 어디까지 가나?

## 2. 방법

```mermaid
flowchart LR
    A["AI 능력 ↑"] --> B["AI가 더 좋은 연구자<br/>(연구 투입 ↑)"]
    B --> C["새 아이디어 ↑"]
    C --> A
    D["아이디어 고갈 β<br/>(갈수록 캐기 어려움)"] -. 브레이크 .-> C
    E["약한 고리<br/>(AI가 못 하는 공정)"] -. 브레이크 .-> B
```

| 요소 | 쉬운 말 |
|---|---|
| 연구 투입 | 연구자 + 컴퓨트. 컴퓨트 쪽이 AI 능력만큼 "더 똑똑한 연구자"가 된다 |
| β (아이디어 고갈) | 능력이 높을수록 같은 노력으로 얻는 발전이 줄어드는 정도. 모든 연구에 고르게 걸림 |
| λ·s_K (자동화 고리의 세기) | λ: 연구 투입이 늘 때 성과가 얼마나 느나, s_K: 연구에서 컴퓨트 비중 |
| 약한 고리 (weak links) | 연구 감각처럼 AI가 못 하는 **가장 느린 일**이 전체를 붙잡음. β와 다른 별도 브레이크 |
| 가속 조건 | 대략 **λ·s_K > β** (약한 고리가 있으면 그만큼 고리가 약해짐) |
| 측정 | AECI: Epoch 능력 지수의 Anthropic판(여러 벤치마크를 묶은 **AI 능력 지수**, 경제 지표 아님) |
| 시나리오 | λ 등 모르는 값을 범위 안에서 바꿔 216개 조합 + 약한 고리 예시 3개. 모두 과거 AECI 추세와 맞게 맞춤 |

- 오늘 몰라도 되는 부분: 식 유도, 두 모델(컴퓨트 비중 일정/상승)의 세부 차이, 속도 조절 표의 개월 수, METR 시간 지평 환산.

## 3. 핵심 결과

- **꼭 기억할 것: 넣어 본 경우 대부분에서 2028년 말쯤 "GPT-2→지금만큼을 한 번 더" 오른다.** 가속이 없는 직선 추세라면 거기까지 못 간다 → 결론은 **가속 가정**에서 나온다.
- 컴퓨트 비중이 점점 커진다고 보면 더 빨리, 약한 고리(병목)가 있으면 더 늦게 간다.
- 속도 조절을 넣으면 도달이 늦춰진다.
- 저자들의 주관적 견해: 속도 조절이 없으면 2028년 말까지 대부분의 인지 작업에서 최고의 인간을 크게 넘을 가능성이 반반보다 높다.

<details>
<summary>세부 숫자(기록용)</summary>

- 현재 AECI 약 186, 기준선 300.
- 2028년 말 300 도달: 216개 중 69% (컴퓨트 비중 일정 44%, 상승 94%). 측정 오차를 반영하면 39%~96%.
- 2026년 추세 직선 외삽: 2028년 말 254, 300은 2030년 6월.
- 약한 고리 예시 3개: 2028년 말 260~335, 가장 느린 경로도 2030년까지 300.
- 속도 조절: 2027년 1월부터 입력 동결 시 중앙값 약 12.6개월 지연, 출시 전 1/2/3개월 대기 시 3.5/6.4/9.0개월 지연.

</details>

## 4. 한계·비판

- **비율 ≠ 확률**: 시나리오 목록을 저자가 골랐다. 목록을 바꾸면 비율도 바뀐다. 능력 지수 측정 오차만 반영해도 비율이 크게 흔들린다.
- AECI는 벤치마크 묶음이라 코딩·수학처럼 **검증하기 쉬운 분야**에 치우칠 수 있다.
- "지능은 GDP가 아니다": 실험·규제 때문에 실제 경제·의학 성과는 느릴 수 있다.
- 아이디어 생산 방식이 과거와 같다고 가정하고 외삽했다. λ, θ 값은 저자도 추측적이라고 인정한다.
- 속도 조절이 없다고 가정한다(규제뿐 아니라 회사가 스스로 늦추는 것 포함).
- 비판(추측입니다): 저자 다수가 Anthropic 소속·자문이라 "속도 조절이 필요하다"는 회사 입장과 결론이 같은 방향이다. 외부 검증을 직접 요청한 점은 이를 의식한 것으로 보인다.

---

## 내가 헷갈렸던 것

| 처음 생각 | 실제 | 바뀌게 한 설명 |
|---|---|---|
| β = 병목 현상 | β는 모든 연구에 걸리는 "갈수록 캐기 어려움", 병목은 AI가 못 하는 **한 공정**(약한 고리) | 광산 비유로 두 개를 한 문장씩 나눠 줌 |
| 가속 이유 = "할 게 많아서" | 능력 ↑ → 연구 투입 ↑ → 능력 더 빨리 ↑ 의 **고리**가 고갈을 이겨서 | 고리를 화살표로 풀어 줌 |
| 본 모델이 직선 가정(254) | 본 모델은 가속 가정, 직선은 **비교용 기준선** | "반대예요" 직접 대비 |
| 300 = 경제 지표 | AECI는 **AI 능력 지수** | 용어 정의 재확인 |
| 69% = 확률 | 저자가 고른 시나리오 목록 안의 **비율** | 요리사가 고른 레시피 비유 → 국어 시험 출제자가 고른 문제 비유 |
| (복습) 왜소행성 탐색은 한 천체를 정해 따라감 | 위치를 모르니 경로를 25,000개 가정해 전부 시도 | 어제 노트 내용으로 재설명 |

## 복습용 O/X

1. 가속 조건은 "자동화 고리의 세기 > 아이디어 고갈 속도"이다.
2. β와 약한 고리(weak links)는 같은 개념을 다르게 부른 것이다.
3. "2028년 말 도달 69%"는 그 일이 일어날 확률이 69%라는 뜻이다.
4. AECI는 AI 능력을 재는 지수이지 경제 지표가 아니다.
5. 이 분석은 회사나 정부가 속도를 늦추지 않는다고 가정한다.

<details>
<summary>정답</summary>

1. O
2. X: β는 모든 연구에 걸리는 고갈, 약한 고리는 AI가 못 하는 특정 공정의 병목.
3. X: 저자가 고른 시나리오 목록 안의 비율. 저자도 확률이 아니라고 함.
4. O
5. O

</details>

---

## 연결

- 태그: `추정·후보` · `AI가-연구를-돕나` · `AI와-사회` ([전체 개념 지도](../learning/CONCEPTS.md))
- [Dwarf planet](2026-12-10-dwarf-planet-public-data.md) · 추정·후보
  - 닮은 점: 결과를 확정처럼 읽으면 안 된다.
  - 다른 점: 여기는 "대부분"이 확률이 아니라 고른 시나리오 안의 비율, Dwarf planet은 확정 전 후보.
- [Coding agents in the social sciences](2026-12-09-coding-agents-social-sciences.md) · AI가-연구를-돕나 (주제만 같음 · 직접 연결 없음)
  - 닮은 점: 둘 다 "AI 도움 → 연구가 빨라지나".
  - 다른 점: 여기는 수학 모델로 전망했고, Coding agents는 실제로 끝낸 논문 수가 안 늘었다는 실험. 두 논문이 서로를 다뤘는지는 확인하지 않음.

## 관련 논문

- [Measuring model capabilities for pacing the frontier](./2026-12-08-measuring-capabilities-pacing-frontier.md) (12-08 노트): 속도 조절을 위한 능력 측정
- Jones et al., *Are Ideas Getting Harder to Find?* — β 개념의 원조
- Epoch AI, Epoch Capabilities Index · METR, 긴 작업 수행 능력 측정
- Dario Amodei, *We must pace the frontier*

## 출처

- https://www.anthropic.com/research/acceleration-in-ai-capabilities
- https://www.anthropic.com/research/working-papers/2026-04
- https://www.anthropic.com/research/working-papers/2026-04/recursive-self-improvement-and-the-pace-of-ai-progress.pdf

---

## 시각 자료 · 공부 후 깨달음

- 서문 판: [다섯 마디로 보기](https://zika1541.github.io/moonki-study-notes/study/2026-12-11-acceleration-ai-capabilities.html) (훈민정음 서문 짜임으로 줄인 한 장)
- 방법 흐름 그림: [왜 → 방법 → "아 이거구나" (저절로 흐르는 그림)](https://zika1541.github.io/moonki-study-notes/anthropic-papers/visuals/2026-12-11-acceleration-ai-capabilities-flow.html) ([파일](./visuals/2026-12-11-acceleration-ai-capabilities-flow.html))
