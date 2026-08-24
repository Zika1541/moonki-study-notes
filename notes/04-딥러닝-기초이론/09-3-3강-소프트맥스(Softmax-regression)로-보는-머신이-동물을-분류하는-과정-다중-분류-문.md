# 3-3강 소프트맥스(Softmax regression)로 보는 머신이 동물을 분류하는 과정 | 다중 분류 문제

`딥러닝 · 기초 이론`  ·  **2023-07-27**  ·  출처 · 혁펜하임 딥러닝 (강의)

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

- 결과 여러개를 나오게 하기.
- Softmax. 정의, 계산식. (공식)
- Cross랑 Likel 같음

## 📝 노트 (Note)

문제 인식
- ↳ 결과 값이 0/1 이런식으로 한 개만 나타나서? (스칼라로 나와야 해서)

  ↳ 개 vs 냥 vs 소
$$\begin{bmatrix}1\\0\\0\end{bmatrix} \quad \begin{bmatrix}0\\1\\0\end{bmatrix} \quad \begin{bmatrix}0\\0\\1\end{bmatrix}$$

→ **softmax가 필요함.**

> [도식] 입력 $x_1, x_2, x_3$ → softmax 박스 → 출력 노드. 출력식 $\dfrac{e^{x_i}}{\sum_j e^{x_j}}$

- $\dfrac{x_i}{x_1 + x_2 + x_3}$

장점:
1. Sat[포화] 문제 X
2. 상대평가 가능
3. 미분 두드러짐
4. Cross-Entropy

$$-\sum_j p_j \log q_j = -\log q_k$$
- $k$ = 원하는 인덱스 (여기 없으면 X)
- $p$ = 원래 확률, $q$ = 예측 확률

**Cross-entropy = Likelihood.**

ex)
- 개 들어가면 1번째거만 살고 $(1, 0, 0)$ 나오게
- 냥 들어가면 2번째거만 살고 $(0, 1, 0)$ 나오게
- 소 들어가면 3번째거만 살고 $(0, 0, 1)$ 나오게

## ✅ 요약 (Summary)

Softmax는 마지막 결과를 여러개로 받고 싶을 때 사용한다. ex) 개 → Yes or No.
↳ softmax
- 개 → Yes? or No
- 냥 → Yes? or No
- 소 → Yes? or No

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_145125.jpg" width="640" alt="3-3강 소프트맥스(Softmax regression)로 보는 머신이 동물을 분류하는 과정 | 다중 분류 문제 원본 노트">

</details>


⬅️ [3-2 로지스틱 회귀 | 이진 분류 문제](./08-3-2-로지스틱-회귀-이진-분류-문제.md) · [📚 목차](../../README.md) · [3-4 분류도 사실 회귀다!](./10-3-4-분류도-사실-회귀다!.md) ➡️
