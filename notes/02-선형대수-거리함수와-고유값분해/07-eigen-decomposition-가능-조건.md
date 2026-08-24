# eigen decomposition 가능 조건 (추정)

`선형대수 · 거리함수와 고유값 분해`

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

(왼쪽 단서 칼럼 비어 있음)

## 📝 노트 (Note)

- $\boxed{A} = PDP^{-1}$
  - ↳ $\begin{bmatrix} \lambda_1 & & 0 \\ & \lambda_2 & \\ 0 & & \lambda_n \end{bmatrix}$ → (**크기**)
  - ↓ **회전. 방향.**
    - 1.
  - → **eigen decomposition** → $(n \times n)$ 행렬 $A$.
  > [도식] 좌표축 위에 벡터 $P_1$ 을 그리고, 같은 방향으로 더 길게 뻗은 $\lambda_1 P_1$ 을 표시.

- **Q. 임의의 $(n\times n)$ $A$ 행렬은 항상 eigen decomposition 가능해?**
  - ⇒ **불가능함.**
    - 언제는 가능하고,
    - 언제는 불가능해.
  - (박스) **$n$개의 linearly independent 한 / eigen vector들이 있을 때.**
  - $A = [\,a_1,\ a_2,\ \cdots\ a_n\,]$
  > [도식] 좌표축 위에 서로 다른 방향의 벡터 $a_1$, $a_2$. 왼쪽에는 정사각형 박스 두 개를 그려 하나는 그대로, 하나는 ✗ 표시(선형종속인 경우).

- $DD^{-1} = D^{-1}D = I$
- $$\begin{bmatrix} \lambda_1 & & 0 \\ & \lambda_2 & \\ 0 & & \lambda_n \end{bmatrix} \begin{bmatrix} \frac{1}{\lambda_1} & & 0 \\ & \frac{1}{\lambda_2} & \\ 0 & & \frac{1}{\lambda_n} \end{bmatrix} = \begin{bmatrix} 1 & & 0 \\ & 1 & \\ 0 & & 1 \end{bmatrix}$$
  - ($D$ , $D^{-1}$)

## ✅ 요약 (Summary)

(원문에 요약 없음)

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_150529.jpg" width="640" alt="eigen decomposition 가능 조건 (추정) 원본 노트">

</details>


⬅️ [eigen vector, eigen value / eigen decomposition (추정)](./06-eigen-vector,-eigen-value-eigen-decomposition.md) · [📚 목차](../../README.md) · [대칭행렬의 고유값 분해 (추정)](./08-대칭행렬의-고유값-분해.md) ➡️
