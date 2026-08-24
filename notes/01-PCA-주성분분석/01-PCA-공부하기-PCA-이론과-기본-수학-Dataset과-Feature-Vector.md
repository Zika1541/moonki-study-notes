# PCA 공부하기 / PCA 이론과 기본 수학 / Dataset과 Feature Vector

`PCA · 주성분분석`  ·  **2024-09-12**  ·  출처 · PCA 공부하기  ·  원본 p.1

> 손으로 쓴 코넬식 노트를 원문 그대로 옮긴 것입니다. 왼쪽 단서 칼럼 = 핵심 질문, 본문 = 필기, 마지막 = 스스로 쓴 한 줄 요약.

## 🔑 핵심 질문 (Cue)

- 모집단에서 중요하고 생각이 되는 애들 뽑은게 Dataset
- Dataset에서 Feature 1종류의 성분만 모은 것이 Feature Vector
- 모든 Feature Vector끼리 표준을 맞춰서(평균을 0으로 옮겨서) 비교한다

## 📝 노트 (Note)

### 1. Dataset
- Population에서 sampling을 한 Feature Data. $Z$.
  - $n_o$ 차원인 $n$개 Feature Data $z_i$, $i = 1, 2, \dots, n$
  - $$Z = \begin{bmatrix} z_1 \\ z_2 \\ \vdots \\ z_n \end{bmatrix} = \begin{bmatrix} z_{11} & z_{12} & \cdots & z_{1j} & \cdots & z_{1n_o} \\ z_{21} & z_{22} & \cdots & z_{2j} & \cdots & z_{2n_o} \\ \vdots & \vdots & & \vdots & & \vdots \\ z_{n1} & z_{n2} & \cdots & z_{nj} & \cdots & z_{nn_o} \end{bmatrix}$$
  - $i^{th}$ Data는 row Data (행)

### 2. Feature vector
- Feature vector는 sampling한 $Z$ 중 한 Feature를 말한다.
- $j^{th}$ Feature $z_j$ 에서 얻어진 Data에서의 관측값. $z_j^{(c)} = (z_1, z_2, \dots, z_{ij}, \dots, z_{no})^T$.
  Dataset $Z$ 의 $j^{th}$ Column Vector 가 될 수 있다.
- $$Z = \left( z_1^{(c)}, z_2^{(c)}, \dots, z_j^{(c)}, \dots, z_{n_o}^{(c)} \right) = \begin{bmatrix} z_{11} & z_{12} & \cdots & z_{1j} & \cdots & z_{1n_o} \\ z_{21} & z_{22} & \cdots & z_{2j} & \cdots & z_{2n_o} \\ \vdots & \vdots & & \vdots & & \vdots \\ z_{n1} & z_{n2} & \cdots & z_{nj} & \cdots & z_{nn_o} \end{bmatrix}$$

> [도식] 위 행렬에서 $j$번째 열(column)을 붉은 펜으로 세로로 감싸 표시하여, Feature Vector가 열 벡터임을 강조함.

### 3. Dataset $Z$의 전처리 (Preprocessing)
- 전처리 예시: 각 Feature Vector의 (표본) 평균 $\bar{z}_j^{(c)}$ 로 Mean centering 함.
- $$\bar{z}_j^{(c)} = \frac{1}{n} \sum_{i=1}^{n} z_{ij}$$
- Mean centering $= z_{ij} \leftarrow z_{ij} - \bar{z}_j^{(c)}$ 를 한 것임.

## ✅ 요약 (Summary)

모델 학습을 시키기 전의 Data에 대한 설명이다. 중요 핵심 내용은 Feature (특성) 및 Feature Vector이다.

---

<details>
<summary>📷 원본 손글씨 노트 보기</summary>

<img src="../../assets/pages/20260823_144320.jpg" width="640" alt="PCA 공부하기 / PCA 이론과 기본 수학 / Dataset과 Feature Vector 원본 노트">

</details>


[📚 목차](../../README.md) · [PCA 기본 수학 / 2.1 Covariance(공분산)와 Correlation coefficient(상관계수)의 정의](./02-PCA-기본-수학-2.1-Covariance%28공분산%29와-Correlation-coefficient%28상관계.md) ➡️
