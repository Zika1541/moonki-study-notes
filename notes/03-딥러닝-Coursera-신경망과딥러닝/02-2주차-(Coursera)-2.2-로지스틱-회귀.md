# 2주차 (Coursera) 2.2 로지스틱 회귀

`딥러닝 · Coursera 신경망과 딥러닝 (2주차)`  ·  출처 · Coursera (신경망 및 딥러닝, 2주차)

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

- 로지스틱 회귀
- 로지스틱에서 활성화 함수를 사용하게 된 이유

## 📝 노트 (Note)

($y$ 가 0이거나 1인 경우 사용하는 학습 알고리즘)

### Logistic Regression

Given $x$, want

$$\boxed{\hat{y} = P(y = 1 \mid x)} \quad \text{(확률, Probability)}$$

- $\hat{y}$ 의 조건: $0 \le \hat{y} \le 1$
- $y$ 가 1이 되는 확률을 예측.
- $\hat{y}$ 과 $y$ 가 최대한 같으면 좋겠다.
- 지도학습이라 위 같은 결과값.

$$x \in \mathbb{R}^{n_x}$$

Parameters: $w \in \mathbb{R}^{n_x},\ b \in \mathbb{R}$

Output: $\hat{y} = \sigma(w^{T}x + b)$ &nbsp;&nbsp; (밑줄 친 $w^Tx+b$ 가 $z$)

> [도식] 시그모이드 곡선 그래프. 세로축 최대 1, 가운데 0.5 지점을 지나 S자 형태로 증가하는 $\sigma(z)$ 곡선, 가로축은 $z$.

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

- If $z$ large → $\sigma(z) \approx \frac{1}{1 + 0} = 1$
- If $z$ negative number
  - $\sigma(z) \approx \frac{1}{1 + e^{-z}} \approx \frac{1}{1 + \text{Big number}} \approx 0$

#### (참고사항, 오른쪽 박스)
$x_0 = 1$, $x \in \mathbb{R}^{n_x + 1}$

$$\hat{y} = \sigma(\theta^{T} x), \qquad \theta = \begin{bmatrix} \theta_0 \\ \theta_1 \\ \theta_2 \\ \vdots \\ \theta_{n_x} \end{bmatrix} \begin{matrix} \leftarrow b\ \text{역할} \\ \\ \leftarrow w\ \text{역할} \end{matrix}$$

(but 이번에는 사용 거의 X)

#### (하단 보충)
- 이를 위해 0~1의 값을 취해야 하는데, [형광펜으로 가려진 줄 — 판독 불가]
- output인 $\hat{y}$ 은 선형 조합 $w^Tx + b$ 이므로
- 0과 1 사이의 값을 벗어나기 때문에, 사용하기 어려움 (확률에 맞지 않음)
- sigmoid를 사용해서 0~1로 압축한다.

## ✅ 요약 (Summary)

요약! 로지스틱 회귀는 이진 분류를 위해 사용되는 모델로, **0~1 사이의 확률이 나와야 구분이 가능한데,** 선형 변환의 결과는 0~1 범위를 넘어버리기 때문에 sigmoid를 사용해서 범위를 압축했다.

(추가 메모) 비선형 함수 사용의 최초는 아니지만, **로지스틱 회귀가 시그모이드 함수를 비선형 변환으로써 효과적으로 사용한 초기 모델 중 하나라는** 점에서 중요한 위치를 가진다.

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_144631.jpg" width="640" alt="2주차 (Coursera) 2.2 로지스틱 회귀 원본 노트">

</details>


⬅️ [2주차 (Coursera) 2.1 이진 분류](./01-2주차-%28Coursera%29-2.1-이진-분류.md) · [📚 목차](../../README.md) · [2.3 로지스틱 비용함수](./03-2.3-로지스틱-비용함수.md) ➡️
