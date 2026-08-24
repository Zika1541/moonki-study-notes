# 투영(projection)과 기저벡터 변환 (추정)

`선형대수 · 거리함수와 고유값 분해`

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

(왼쪽 단서 칼럼 비어 있음)

## 📝 노트 (Note)

### 6. 투영(projection)
- $a'e = a'(b - ka)$
  - $= a'b - k\,a'a = 0$ 이라서 이걸 만족하는 $k$ 를 찾는다.

### 6.2
> [도식] 원점에서 뻗은 벡터 $a$ 와 $b$, $b$ 에서 $a$ 위로 수선을 내려 직각 표시를 하고 그 발까지의 벡터를 $p$ 로 표기.

- $p = \dfrac{a'b}{a'a}\,a$ → 크기를 행렬로 구할 수 있다.
- ⇒ 위치 바꿈: $\dfrac{a'b}{a'a}\,a = \dfrac{a\,a'}{a'a}\,b = Pb$
  - 즉, $b$ 에 [사영] 행렬을 곱해주기

- **양변에 곱하기**
- $a = \begin{bmatrix} a_1 \\ \vdots \\ a_k \end{bmatrix}$ ,  $a' = [\,a_1 \cdots a_k\,]$
- $$a\,a' = \begin{bmatrix} a_1 \\ \vdots \\ a_k \end{bmatrix}\begin{bmatrix} a_1 & \cdots & a_k \end{bmatrix} = \begin{bmatrix} a_1a_1 & \cdots & a_1a_k \\ a_2a_1 & \ddots & a_2a_k \\ \vdots & & \vdots \\ a_na_1 & \cdots & a_ka_k \end{bmatrix}$$

### 6.3
- $\hat{z} = z \cdot u$  (dataset)
  - → 어느 축 위에 올려놓나 (dataset)
- $p = P\,a = \dfrac{a'b}{a'a}\,a$
> [도식] 좌표축 위에 벡터 $u$ 와, 그보다 위쪽으로 크게 뻗은 $Au$ 를 그림. "사영이 다르다.", "어떤 벡터를 이용하느냐에 따라 사영 벡터가 달라질까?"

### 8. 기저벡터를 바꾸니까 $z_1 z_2$ 곱했던 형태 사라짐.
- $\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = \dfrac{1}{\sqrt{5}} \begin{bmatrix} \ddots \end{bmatrix}\begin{bmatrix} \ \end{bmatrix}$ [판독 불가]
- $= 7y_1^2 + 2y_2^2$
  - interaction이 사라짐.

## ✅ 요약 (Summary)

(원문에 요약 없음)

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_150536.jpg" width="640" alt="투영(projection)과 기저벡터 변환 (추정) 원본 노트">

</details>


⬅️ [대칭행렬의 고유값 분해 (추정)](./08-대칭행렬의-고유값-분해.md) · [📚 목차](../../README.md) · [차원 축소와 sin/cos 구간, 좌표 계산 메모 (추정)](./10-차원-축소와-sincos-구간,-좌표-계산-메모.md) ➡️
