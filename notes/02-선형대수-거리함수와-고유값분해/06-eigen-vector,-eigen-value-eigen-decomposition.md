# eigen vector, eigen value / eigen decomposition (추정)

`선형대수 · 거리함수와 고유값 분해`  ·  원본 p.2

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

(왼쪽 단서 칼럼 비어 있음)

## 📝 노트 (Note)

1. **eigen vector, eigen value.**  $Ax = \lambda x$
   - (크기, 방향) → 크기
2. **$A$ 행렬을 분해.**
   - $A = PDP^{-1}$ ← **eigen decomposition**
   - $$A_{(n \times n)} = \underbrace{P}_{(n\times n)} \underbrace{\begin{bmatrix} \lambda_1 & & & 0 \\ & \lambda_2 & & \\ & & \ddots & \\ 0 & & & \lambda_n \end{bmatrix}}_{(n \times n)} \underbrace{P^{-1}}_{(n \times n)}$$
   - $$P = [\,P_1\ P_2\ \cdots\ P_n\,] = \begin{bmatrix} P_{11} & \cdots & P_{1n} \\ P_{21} & & \vdots \\ \vdots & & \\ P_{n1} & \cdots & P_{nn} \end{bmatrix}$$
   - $$\begin{bmatrix} P_{11} & P_{12} & \cdots & P_{1n} \\ P_{21} & \cdots & & P_{2n} \\ \vdots & & \ddots & \vdots \\ P_{n1} & \cdots & & P_{nn} \end{bmatrix} \begin{bmatrix} \lambda_1 & & & 0 \\ 0 & \lambda_2 & & \\ 0 & & \ddots & \\ 0 & & & \lambda_n \end{bmatrix} = \begin{bmatrix} \lambda_1 P_{11} & \lambda_2 P_{12} \\ \lambda_1 P_{21} & \vdots \\ \vdots & \\ \lambda_1 P_{n1} & \lambda_2 P_{n2} \end{bmatrix}$$
     - (아래 각각 $P$ , $D$ 라고 표기)
   - $AP = PDP^{-1}P$ → $AP = PD$
   - $= \lambda_1 \times \begin{bmatrix} P_{11} \\ P_{21} \\ \vdots \\ P_{n1} \end{bmatrix}$ ( $= P_1$ )
   - $AP_1 = \lambda_1 P_1$
   - $Ax = \lambda x$

## ✅ 요약 (Summary)

(원문에 요약 없음)

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_150525.jpg" width="640" alt="eigen vector, eigen value / eigen decomposition (추정) 원본 노트">

</details>


⬅️ [고유벡터의 의미와 정의 (추정)](./05-고유벡터의-의미와-정의.md) · [📚 목차](../../README.md) · [eigen decomposition 가능 조건 (추정)](./07-eigen-decomposition-가능-조건.md) ➡️
