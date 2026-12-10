---
level: 核心
summary: 模型不懂词，只懂向量：把「意思相近」翻译成夹角小，再用矩阵分解从数据里找出主要方向。
tags: [向量, 余弦相似度, embedding, PCA, SVD, 降维]
---

# 向量与相似度：模型眼里的「意思」

> [!ABSTRACT]
> - 模型不认识字，只认识数；一句话进来先变成一串实数，这叫**向量表示**。
> - 「意思相近」被定义成「夹角小」：用余弦相似度，把长度因素剔掉，只比方向。
> - 矩阵分解（特征值、SVD）能从一堆向量里自动找出「主要方向」，这是降维、压缩、检索的数学内核。

## 一、从词到向量

```defs
one-hot | 词表第 $i$ 个词写成第 $i$ 位为 1 的向量 | 维度等于词表大小，任意两个词都正交
embedding | 学出来的稠密向量，维度几百到几千 | 语义相近的词，向量夹角小
表示矩阵 | 一张 $V\times d$ 的表，每行一个词向量 | 查表就是取矩阵的一行
隐空间 | 向量所在的那个 $\mathbb{R}^{d}$ | 降维就是找一个更低的隐空间
```

```math
label: 查表：第 $i$ 个词的向量就是矩阵的第 $i$ 行
e_i=E^{\top}\,\mathbf{1}_i\in\mathbb{R}^{d},\qquad E\in\mathbb{R}^{V\times d}
```

one-hot 的问题是又长又没信息：$V=5$ 万时每个词都是 5 万维，而且「猫」和「狗」的内积是 0，跟「猫」和「螺丝刀」一样。embedding 把维度压到几百，同时把「相似」编码进夹角里。

```example
title: 三个词的余弦相似度
step: 设 $\mathbf{a}=(1,2,0)$ 是「猫」，$\mathbf{b}=(2,1,0)$ 是「狗」，$\mathbf{c}=(0,1,2)$ 是「汽车」
step: $\mathbf{a}\cdot\mathbf{b}=1\times2+2\times1+0=4$，$\lVert\mathbf{a}\rVert=\lVert\mathbf{b}\rVert=\sqrt5$
step: $\cos(\mathbf{a},\mathbf{b})=\dfrac{4}{5}=0.8$
step: 同理 $\mathbf{a}\cdot\mathbf{c}=2$，$\lVert\mathbf{c}\rVert=\sqrt5$，$\cos(\mathbf{a},\mathbf{c})=\dfrac{2}{5}=0.4$
answer: 「猫—狗」0.8 远高于「猫—汽车」0.4，这就是「语义距离」的数值形式
```

| 度量 | 公式 | 特点 | 什么时候用 |
| --- | --- | --- | --- |
| 内积 | $\mathbf{a}\cdot\mathbf{b}$ | 同时看方向与长度 | 长度本身有信息（如热度） |
| 余弦 | $\dfrac{\mathbf{a}\cdot\mathbf{b}}{\lVert\mathbf{a}\rVert\lVert\mathbf{b}\rVert}$ | 只看方向 | 文本检索的默认选择 |
| 欧氏距离 | $\lVert\mathbf{a}-\mathbf{b}\rVert$ | 看绝对位置 | 向量已归一化时与余弦等价 |

## 二、为什么是「夹角」而不是「距离」

把向量都缩放到单位长度（除以自己的模），它们就落在单位圆上。这时**内积恰好等于余弦**：

```math
label: 归一化之后，点积就是余弦
\hat{\mathbf{a}}=\frac{\mathbf{a}}{\lVert\mathbf{a}\rVert},\qquad
\hat{\mathbf{a}}\cdot\hat{\mathbf{b}}=\cos\theta
```

<!--FIG-->

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 427.83 371.42" width="427.83" height="371.42" style="max-width:427.83px"><g transform="translate(-54,0.2)"><line x1="70" y1="246" x2="400" y2="246" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-54,0.2)"><line x1="177.44" y1="326" x2="177.44" y2="30" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-54,0.2)"><path d="M 400 246 L 393.5 248.6 L 393.5 243.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-54,0.2)"><path d="M 177.44 30 L 180.04 36.5 L 174.85 36.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-54,0.2)"><text x="398" y="266" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-54,0.2)"><text x="186.44" y="26" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-54,0.2)"><path d="M 254.19 246 L 254.08 241.81 L 253.77 237.64 L 253.24 233.49 L 252.51 229.37 L 251.57 225.29 L 250.43 221.28 L 249.09 217.33 L 247.55 213.46 L 245.82 209.68 L 243.9 206 L 241.8 202.43 L 239.53 198.98 L 237.08 195.65 L 234.47 192.47 L 231.71 189.43 L 228.79 186.55 L 225.74 183.83 L 222.55 181.28 L 219.24 178.91 L 215.81 176.72 L 212.28 174.72 L 208.66 172.92 L 204.94 171.31 L 201.16 169.92 L 197.3 168.73 L 193.4 167.75 L 189.45 166.98 L 185.46 166.44 L 181.46 166.11 L 177.44 166 L 173.43 166.11 L 169.42 166.44 L 165.44 166.98 L 161.49 167.75 L 157.58 168.73 L 153.73 169.92 L 149.94 171.31 L 146.23 172.92 L 142.6 174.72 L 139.07 176.72 L 135.64 178.91 L 132.33 181.28 L 129.15 183.83 L 126.09 186.55 L 123.18 189.43 L 120.41 192.47 L 117.8 195.65 L 115.35 198.98 L 113.08 202.43 L 110.98 206 L 109.06 209.68 L 107.33 213.46 L 105.79 217.33 L 104.45 221.28 L 103.31 225.29 L 102.37 229.37 L 101.64 233.49 L 101.12 237.64 L 100.8 241.81 L 100.7 246 L 100.8 250.19 L 101.12 254.36 L 101.64 258.51 L 102.37 262.63 L 103.31 266.71 L 104.45 270.72 L 105.79 274.67 L 107.33 278.54 L 109.06 282.32 L 110.98 286 L 113.08 289.57 L 115.35 293.02 L 117.8 296.35 L 120.41 299.53 L 123.18 302.57 L 126.09 305.45 L 129.15 308.17 L 132.33 310.72 L 135.64 313.09 L 139.07 315.28 L 142.6 317.28 L 146.23 319.08 L 149.94 320.69 L 153.73 322.08 L 157.58 323.27 L 161.49 324.25 L 165.44 325.02 L 169.42 325.56 L 173.43 325.89 L 177.44 326 L 181.46 325.89 L 185.46 325.56 L 189.45 325.02 L 193.4 324.25 L 197.3 323.27 L 201.16 322.08 L 204.94 320.69 L 208.66 319.08 L 212.28 317.28 L 215.81 315.28 L 219.24 313.09 L 222.55 310.72 L 225.74 308.17 L 228.79 305.45 L 231.71 302.57 L 234.47 299.53 L 237.08 296.35 L 239.53 293.02 L 241.8 289.57 L 243.9 286 L 245.82 282.32 L 247.55 278.54 L 249.09 274.67 L 250.43 270.72 L 251.57 266.71 L 252.51 262.63 L 253.24 258.51 L 253.77 254.36 L 254.08 250.19 L 254.19 246" fill="none" stroke="var(--border)" stroke-width="1" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="3 4"/></g>
<g transform="translate(-54,0.2)"><line x1="346.28" y1="166" x2="230.31" y2="115.1" stroke="var(--teal)" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="4 4"/></g>
<g transform="translate(-54,0.2)"><line x1="177.44" y1="246" x2="230.31" y2="115.1" stroke="var(--teal)" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="4 4"/></g>
<g transform="translate(-54,0.2)"><circle cx="230.31" cy="115.1" r="3" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-54,0.2)"><line x1="177.44" y1="246" x2="340.86" y2="168.57" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-54,0.2)"><path d="M 346.28 166 L 340.84 171.86 L 338.29 166.5 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-54,0.2)"><line x1="177.44" y1="246" x2="236.59" y2="99.56" stroke="var(--amber)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-54,0.2)"><path d="M 238.84 94 L 238.81 102 L 233.3 99.78 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-54,0.2)"><text x="357.28" y="182" font-size="13" fill="var(--accent)" stroke="none" text-anchor="start">a</text></g>
<g transform="translate(-54,0.2)"><text x="246.84" y="89" font-size="13" fill="var(--amber)" stroke="none" text-anchor="start">b</text></g>
<g transform="translate(-54,0.2)"><path d="M 220.76 225.48 L 220.13 224.08 L 219.45 222.71 L 218.74 221.36 L 217.98 220.04 L 217.19 218.74 L 216.36 217.46 L 215.49 216.22 L 214.58 215 L 213.64 213.81 L 212.67 212.65 L 211.65 211.53 L 210.61 210.44 L 209.54 209.38 L 208.43 208.36 L 207.29 207.37 L 206.13 206.43 L 204.93 205.52 L 203.71 204.65 L 202.47 203.82 L 201.2 203.03 L 199.91 202.28 L 198.59 201.57 L 197.26 200.91 L 195.91 200.29" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-54,0.2)"><text x="224.52" y="199.53" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">θ</text></g>
<g transform="translate(-54,0.2)"><text x="281.05" y="238" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">cos θ = 0.74</text></g>
<g transform="translate(-54,0.2)"><text x="300" y="352" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">夹角越小越相似；虚线是 a 在 b 上的投影，长度正是 a·b/|b|</text></g></svg>
```

夹角越小，相似度越高。下面把投影也画出来了：$\mathbf{a}$ 在 $\mathbf{b}$ 上的投影长度是 $\dfrac{\mathbf{a}\cdot\mathbf{b}}{\lVert\mathbf{b}\rVert}$，方向余弦乘上模长就得到它。

这条恒等式很实用：向量数据库只做「内积」一种运算，用户在入库前把向量归一化，就免费得到了余弦相似度。

> [!CAUTION] 长度被丢掉，有时是坏事
> $\mathbf{a}$ 与 $3\mathbf{a}$ 的余弦是 1，但它们显然不是同一个东西。在推荐里，「看了 1 次」和「看了 30 次」不应同分，这时该用内积或加权。

## 三、从数据里找主要方向：PCA 与 SVD

```defs
协方差矩阵 | $C=\frac1nX^{\top}X$（数据中心化后） | 描述各维之间的相关性
特征值 | 满足 $C\mathbf{v}=\lambda\mathbf{v}$ 的 $\lambda$ | 该方向上的方差大小
主成分 | 最大特征值对应的特征向量 | 数据「摊得最开」的方向
奇异值 | $X=U\Sigma V^{\top}$ 中 $\Sigma$ 的对角元 | 每个方向的「能量」
低秩近似 | 只保留前 $k$ 个奇异值 | 用 $k$ 维近似原来的 $d$ 维
```

```math
label: PCA 就是「找方差最大的方向」
C\mathbf{v}_j=\lambda_j\mathbf{v}_j,\qquad \lambda_1\ge\lambda_2\ge\cdots\ge\lambda_d\ge0
```

```math
label: SVD 给出同一件事的更一般写法
X=U\Sigma V^{\top}\approx\sum_{j=1}^{k}\sigma_j\,\mathbf{u}_j\mathbf{v}_j^{\top}
```

```example
title: 四个点的主成分
step: 数据 $(1,1),(2,2),(-1,-1),(-2,-2)$，均值为 0，无需中心化
step: $C=\dfrac14\begin{pmatrix}1+4+1+4 & 1+4+1+4\\ 1+4+1+4 & 1+4+1+4\end{pmatrix}=\begin{pmatrix}2.5&2.5\\2.5&2.5\end{pmatrix}$
step: 特征方程 $(2.5-\lambda)^2-2.5^2=0$，得 $\lambda_1=5,\ \lambda_2=0$
step: $\lambda_1$ 对应方向 $\mathbf{v}_1=(1,1)/\sqrt2$，正是这四个点所在的那条直线
answer: 第二主成分方差为 0——数据其实是一维的，用 1 维就能无损表示
```

方差为 0 是最理想的情形。真实数据里 $\lambda_2$ 只是很小，保留前 $k$ 个方向就丢掉了「噪声」那部分，这就是降维、图像压缩、推荐系统里「隐因子」的共同来源。

> [!TIP] 判断保留几维
> 看累计方差比 $\dfrac{\lambda_1+\cdots+\lambda_k}{\lambda_1+\cdots+\lambda_d}$。到 90%～95% 通常就够，再多往往只是在拟合噪声。

## 四、深化：维度高了会出什么事

直觉上「维度越高信息越多」，但几何直觉会失效。

- **距离集中**：各坐标独立、方差 $\sigma^2$ 时，$\mathbb{E}\lVert\mathbf{x}-\mathbf{y}\rVert^2=2d\sigma^2$，而标准差只有 $O(\sqrt d)\sigma^2$。相对波动约 $1/\sqrt d$，$d$ 一大，任意两点的距离都差不多，「最近邻」就失去了区分度。
- **体积跑偏**：$d$ 维单位球里，半径 $0.9$ 的内球只占 $0.9^{d}$ 的体积；$d=100$ 时约 $0.00003$。也就是说球的体积几乎全在表皮附近。
- **计算变贵**：$n$ 条向量两两算相似度是 $O(n^{2}d)$，而注意力机制正是这个形状。

工程上的三条对策：

1. **降维**：PCA / SVD 压到几十维再算，误差可控（Eckart–Young 定理保证截断 SVD 是最优低秩近似）。
2. **近似最近邻**：先用聚类或哈希分桶，只在候选桶里精确比。召回率换速度。
3. **归一化 + 内积**：让向量库只实现一种算子，余弦与欧氏都能退化到它。

> [!NOTE] 为什么 embedding 常是 768 或 1536
> 不是数学定理，是工程折中：维度太小装不下语义差异，太大则存储和 $O(n^{2}d)$ 的注意力都吃不消。选值多为「注意力头数 × 每头维度」的整数倍，方便并行。

**维度灾难的具体数字，比"高维很反直觉"这句话有用。**

```example
title: 高维球体的体积几乎全在表皮上
step: $d$ 维单位球里，半径 $0.9$ 以内的部分占比是 $0.9^d$
step: $d=3$：$0.729$，大部分体积在内部
step: $d=10$：$0.349$
step: $d=100$：$0.9^{100}\approx 2.7\times10^{-5}$
answer: 100 维时，99.997% 的体积挤在最外面那 10% 的壳里——"中心"几乎是空的
```

**这带来三个实际后果：**

| 现象 | 后果 |
| --- | --- |
| 体积集中在表面 | "平均点"附近没有数据，均值不代表典型样本 |
| **所有点的距离趋于相等** | 最近邻和最远邻的比值趋近 1，KNN 失效 |
| 随机向量近乎正交 | 两个随机高维向量的夹角集中在 90° 附近 |

```example
title: 第三条的数字
step: $d$ 维单位球面上随机取两个向量，夹角余弦的标准差约 $1/\sqrt d$
step: $d=1000$ 时，标准差约 0.032
step: 所以余弦相似度几乎总落在 $[-0.1,\ 0.1]$ 之间
answer: 这正是"高维空间很空"的另一种说法——也解释了为什么向量检索里 0.3 的余弦相似度就已经算高了
```

**第三条其实是个好消息**：因为随机方向近乎正交，高维空间能"装下"非常多互不干扰的方向。词嵌入之所以能在几百维里编码几万个概念，靠的就是这一点。

**降维为什么有用，从另一头看：** 真实数据虽然名义上是高维的，但往往集中在一个低维流形附近。

```text
一张 100×100 的人脸灰度图：名义 10000 维
但真实人脸的变化（姿态、光照、表情、身份）可能只有几十个自由度
→ 数据实际占据的是 10000 维里一个很薄的子集
```

**PCA 能用的前提正是这个**：若奇异值衰减得快，说明低维结构存在；**若几乎不衰减，数据就是真的高维，降维只会丢信息。** 动手之前先画奇异值谱，是最省时间的一步。

## 五、自测清单

- [ ] 能算出两个三维向量的余弦相似度
- [ ] 能解释为什么归一化后点积等于余弦
- [ ] 能说出 PCA 求的是协方差矩阵的什么，以及特征值的含义
- [ ] 能举一个「余弦相似度高但东西不同」的例子
- [ ] 能说清维度变高为什么会让最近邻失效

```quiz
choice | 把向量都归一化到单位长度后，内积等于 | 欧氏距离 ;; 余弦相似度 ;; 曼哈顿距离 ;; 方差 | B | 单位向量内积就是夹角余弦。
choice | PCA 保留的主成分是 | 方差最大的方向 ;; 均值方向 ;; 与坐标轴平行的方向 ;; 方差最小的方向 | A | 投影后方差最大，信息损失最小。
blank | 四个点 $(1,1),(2,2),(-1,-1),(-2,-2)$ 的第二主成分方差为 | 0 ;; 零 ;; 0.0 | 数据全在一条直线上，垂直于它的方向没有变化。 | 秩是几？
self | 为什么高维空间里「最近邻」会变得不可靠 | 各维独立时点间距离集中在 $\sqrt{2d}\sigma$ 附近，相对波动约 $1/\sqrt d$，最近与最远的差距被压缩，区分度下降。 | 想想距离的方差。
```
