# 2주차 (Coursera) 2.1 이진 분류

`딥러닝 · Coursera 신경망과 딥러닝 (2주차)`  ·  **2023-12-11**  ·  출처 · Coursera (신경망 및 딥러닝, 2주차)

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

- 이진분류란?
- 훈련예제 그룹화, X를 행렬에 입력하는 방법

## 📝 노트 (Note)

### Binary classification (이진 분류)
> [도식] 64×64 크기의 cat image → 출력 $1\ \mathrm{vs}\ 0$ (cat / not cat), 결과는 $y$.

> [도식] 64×64 이미지가 RGB 3채널(빨강/초록/파랑)로 겹쳐진 격자로 그려져 있고, 각 채널의 픽셀값을 세로로 나열한 열벡터를 만든다.

$$X = \begin{bmatrix} 3 \\ 3 \\ 255 \\ 13 \\ 5 \\ \vdots \\ 2 \\ \vdots \end{bmatrix} \quad (\text{3채널 액셀을 나열한 값},\ 12288 \times 1)$$

- 벡터 $x$ 의 전체 차원 → $64 \times 64 \times 3 = 12288$
- $n = n_x = 12288$
  - 입력 특징 벡터의 차원을 나타냄.
- $x \to y$

### Notation (표기법(이진분류))
$(x, y)$ — (하나의 훈련표본)

$$x \in \mathbb{R}^{n},\quad y \in \{0, 1\}$$

- $x$: 차원을 가진 특징 벡터
- $y$: 0이나 1의 값을 가진다는 의미

$$m \text{ training example} : \{(x^{(1)}, y^{(1)}), (x^{(2)}, y^{(2)}), \dots, (x^{(m)}, y^{(m)})\}$$
(훈련세트)
- 나의 훈련세트 — $i$번째

$$m = m_{train},\quad m_{test}$$

$$X = \begin{bmatrix} | & | & & | \\ x^{(1)} & x^{(2)} & \cdots & x^{(m)} \\ | & | & & | \end{bmatrix} \quad \updownarrow n_x,\ \longleftrightarrow m$$
(행렬)

$$X \in \mathbb{R}^{n_x \times m}, \quad X.shape = (n_x, m)$$

- NN 사용할 때는 전치가 번거로워져서 **전치를 잘 쓰지 않는다.**

$$Y = [y^{(1)}, y^{(2)}, \dots, y^{(m)}], \quad Y \in \mathbb{R}^{1 \times m}, \quad Y.shape = (1, m)$$

## ✅ 요약 (Summary)

요약! 이진분류는 0 혹은 1로 나누는 거고, 표기법은 위의 내용과 같다.

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_144616.jpg" width="640" alt="2주차 (Coursera) 2.1 이진 분류 원본 노트">

</details>


[📚 목차](../../README.md) · [2주차 (Coursera) 2.2 로지스틱 회귀](./02-2주차-%28Coursera%29-2.2-로지스틱-회귀.md) ➡️
