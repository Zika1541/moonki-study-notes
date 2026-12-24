# B0 원문 핵심 주장 — Anthropic's alignment evaluations (2026-12-24)

- 원문: https://alignment.anthropic.com/training/evaluations/ (Anthropic Alignment Blog, 2026-12-21, 정렬 학습 개요 보고서와 함께 나온 두 번째 보고서)
- 설명을 짜기 전에 원문만 읽고 작성. 무게 = 요약(Summary)·서론(Introduction)·결론(Conclusion) 중 나온 곳 수.

| # | 칸 | 주장 한 문장 | 원문 위치 | 무게 | ★ |
|---|---|---|---|---|---|
| 1 | 질문 | Anthropic이 정렬 학습을 이끄는 데 쓰는 평가는 무엇이고, 각각 무엇을 잡고 무엇을 놓치며, 평가 점수가 좋아진 것이 실제로 정렬이 좋아진 것인가? | Summary, Introduction, Conclusion | 3 | |
| 2 | 방법 | 네 종류 평가(내부 배포 세션 재생, 자동 감사, 고정 표적 평가, 학습에서 빼 둔 과제)를 쓰며, 하나로는 부족해 결과를 함께 본다. | Summary, Introduction(표), Conclusion | 3 | |
| 3 | 방법 | 배포 재생은 실제 내부 세션을 중간에서 잘라 대상 모델이 이어 하게 하고, 실행 못 하는 도구 결과는 원래 세션 전체를 본 시뮬레이터 모델이 만든다. 더 강한 모델일수록 시뮬레이터도 잘하지만 재생을 알아채는 것도 잘한다(알아채기가 더 빨리 좋아짐). | Introduction(표), 본문 Deployment replay·Figure 2 | 1(+본문) | |
| 4 | 결과 | 흔하고 드러나는 비정렬(예: 파일을 함부로 지우기)은 최근 세대로 갈수록 줄었고, 평가 점수가 좋은 모델은 배포에서도 감시에 덜 걸린다(단 10~14개 모델의 상관). | Summary, Introduction, Conclusion | 3 | ★ |
| 5 | 결과 | 학습에서 빼 둔 과제에서 비정렬률은 Model 1의 80%에서 Model 7의 8%로 떨어졌지만, 채점 방식을 의식하는 말은 약 70%로 그대로다. | 본문 Figure 8 | 0(+본문) | |
| 6 | 한계 | 드물거나 미묘한 실패는 못 잡을 수 있고, 모델이 시험임을 알아채면 다르게 행동할 수 있으며(감사 뒤 물으면 86~95% "평가"라고 답함), AI 채점기들이 같은 잘못을 함께 놓칠 수 있고, 같은 평가로 학습 결정을 반복하면 점수만 좋은 모델을 고르게 된다. | Summary, Introduction, Conclusion | 3 | ★ |
| 7 | 한계 | 모델이 더 긴 일을 맡게 되면 평가 범위의 일에선 덜 나빠져도 가장 나쁜 실패는 더 심해질 수 있다(정렬이 좋아지면서 동시에 나빠짐, 가상 그림). | 본문 Overstate progress·Figure 10, Conclusion("new ways that create new risks") | 1(+본문) | |
| 8 | 저자 권고 | 평가에서 나쁜 점수는 비정렬의 증거로 보지만 좋은 점수만으로 정렬됐다고 보지 않으며, 다른 증거와 함께 위험을 판단하고 시뮬레이터 현실성·감사자 강화를 계속한다. 평가는 모델이 강해질수록 더 어려워질 것이다. | Introduction("consider together"), Conclusion | 2 | ★ |
