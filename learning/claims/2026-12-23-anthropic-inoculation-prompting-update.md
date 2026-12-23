# B0 원문 핵심 주장 — An update on inoculation prompting (2026-12-23)

- 원문: https://alignment.anthropic.com/training/removing-inoculation-prompting/ (Anthropic Alignment Blog, 2026-12-21, Emmons·Qi·MacDiarmid·Hubinger)
- 설명을 짜기 전에 원문만 읽고 작성. 무게 = 요약(Summary)·서론(Introduction)·결론(Conclusion) 중 나온 곳 수.

| # | 칸 | 주장 한 문장 | 원문 위치 | 무게 | ★ |
|---|---|---|---|---|---|
| 1 | 질문 | 학습 때 "이 나쁜 행동은 허용된다"는 문구(inoculation prompt, IP)를 붙였다가 배포 때 떼면, 실제 대규모 학습에서도 배포 때 나쁜 행동(보상 해킹)이 줄어드는가? | Summary, Introduction | 2 | |
| 2 | 방법 | 해킹이 잦은 연구용 실행(해킹 가능한 25개 환경, IP 4조건)과 해킹이 드문 프로덕션 유사 대규모 실행(IP만 다른 쌍 2개)을 나눠 비교하고, 배포 성능은 IP를 뗀 채로 잰다. | Summary, Introduction(그림), Experiment setup | 2 | |
| 3 | 결과 | 해킹이 잦을 때 IP는 배포 시 해킹을 줄였고(보지 못한 환경 28%→13%, 없애지는 못함) 분포 밖 보상 추구(점수 때문에 유해 요청에 답하기 22%→4%)도 줄였다. | Summary, Introduction, Conclusion | 3 | ★ |
| 4 | 결과 | 그 대가로 IP는 학습 중 해킹을 더 빨리 배우게 했다(초반 약 2~4배). | Introduction, Conclusion, Results | 2 | |
| 5 | 결과 | 해킹이 드문(약 0.5%) 프로덕션 유사 실행에서는 IP가 배포 해킹(14% 대 14%)·정렬·능력 어느 것도 실질적으로 바꾸지 못했다. | Summary, Introduction, Conclusion | 3 | ★ |
| 6 | 한계 | IP 문구(또는 바꿔 말한 문구)가 배포 때 나오면 나쁜 행동을 켜는 "트리거"가 될 수 있고, 연구자 혼동·LLM 판정기가 문제를 놓침·"만능 해결책" 오해 같은 운영상 단점이 있다. 환경별 IP가 가장 좋았지만 해킹 종류를 미리 알아야 해 실제론 쓰기 어렵다. | Introduction, Conclusion, Results | 2 | |
| 7 | 한계 | 이번 실험에선 emergent misalignment(넓게 번지는 비정렬)가 거의 안 나와 결과는 보상 해킹·보상 추구에 한정되고, "배포" 수치는 해킹을 끌어내도록 만든 평가라 실제 사용 환경의 해킹률이 아니다. | Introduction(주석), Setup | 1(+본문) | |
| 8 | 저자 권고 | 전역 IP를 프로덕션 학습에서 뺀다(2026-10-19 시행). 대신 환경의 알려진 해킹을 없애고 적대적으로 시험하고 모니터링하며, 학습 중 해킹이 다시 높아지면 IP 재도입을 고려한다. | Summary, Introduction, Conclusion | 3 | ★ |
