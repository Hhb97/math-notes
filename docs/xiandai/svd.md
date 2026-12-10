---
level: 进阶
summary: 奇异值分解 SVD：把任意矩阵拆成旋转、拉伸、旋转三步，连接秩、范数与低秩近似。
tags: [SVD, 矩阵分解, 应用]
---

# 奇异值分解 SVD

> [!ABSTRACT]
> - SVD 对任意矩阵都存在，不像对角化那样受限制。
> - $A=U\Sigma V^T$，两侧是正交矩阵，中间是对角矩阵。
> - 奇异值衡量各方向的拉伸倍数，可用于降维与压缩。

## 一、分解的形式

```defs
定义 | 奇异值分解 | $A=U\Sigma V^T$，$U,V$ 正交，$\Sigma$ 对角且对角元非负
定义 | 奇异值 | $\Sigma$ 的对角元 $\sigma_1\ge\sigma_2\ge\cdots\ge0$
注意 | 与特征值不同 | 奇异值对任意矩阵有定义，不要求方阵或对称
注意 | 来源 | $\sigma_i$ 是 $A^TA$ 的特征值的正平方根
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 433.52 255" width="433.52" height="255" style="max-width:433.52px"><g transform="translate(-24,-0.23)"><text x="58" y="26" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">单位圆</text></g>
<g transform="translate(-24,-0.23)"><circle cx="92" cy="120" r="52" fill="none" stroke="var(--accent)" stroke-width="2"/></g>
<g transform="translate(-24,-0.23)"><line x1="92" y1="120" x2="138.75" y2="120" stroke="var(--teal)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><path d="M 144 120 L 137.5 122.6 L 137.5 117.4 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,-0.23)"><line x1="92" y1="120" x2="92" y2="73.25" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><path d="M 92 68 L 94.6 74.5 L 89.4 74.5 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-24,-0.23)"><text x="146" y="124" font-size="10.5" fill="var(--teal)" stroke="none" text-anchor="start">v₁</text></g>
<g transform="translate(-24,-0.23)"><text x="96" y="64" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="start">v₂</text></g>
<g transform="translate(-24,-0.23)"><text x="92" y="196" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Vᵀ：旋转</text></g>
<g transform="translate(-24,-0.23)"><line x1="160" y1="120" x2="206" y2="120" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><path d="M 212 120 L 204.57 122.97 L 204.57 117.03 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-0.23)"><text x="186" y="108" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="700">A</text></g>
<g transform="translate(-24,-0.23)"><text x="186" y="138" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">= UΣVᵀ</text></g>
<g transform="translate(-24,-0.23)"><text x="300" y="26" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">像：椭圆</text></g>
<g transform="translate(-24,-0.23)"><path d="M 416 120 L 415.9 121.88 L 415.61 123.76 L 415.13 125.64 L 414.46 127.5 L 413.59 129.35 L 412.54 131.17 L 411.3 132.98 L 409.88 134.76 L 408.27 136.51 L 406.49 138.22 L 404.54 139.9 L 402.41 141.54 L 400.12 143.14 L 397.67 144.69 L 395.06 146.19 L 392.29 147.63 L 389.39 149.02 L 386.34 150.36 L 383.16 151.63 L 379.86 152.84 L 376.43 153.98 L 372.89 155.05 L 369.24 156.05 L 365.49 156.99 L 361.65 157.84 L 357.73 158.62 L 353.73 159.32 L 349.67 159.94 L 345.54 160.49 L 341.36 160.95 L 337.14 161.33 L 332.89 161.62 L 328.61 161.83 L 324.31 161.96 L 320 162 L 315.69 161.96 L 311.39 161.83 L 307.11 161.62 L 302.86 161.33 L 298.64 160.95 L 294.46 160.49 L 290.33 159.94 L 286.27 159.32 L 282.27 158.62 L 278.35 157.84 L 274.51 156.99 L 270.76 156.05 L 267.11 155.05 L 263.57 153.98 L 260.14 152.84 L 256.84 151.63 L 253.66 150.36 L 250.61 149.02 L 247.71 147.63 L 244.94 146.19 L 242.33 144.69 L 239.88 143.14 L 237.59 141.54 L 235.46 139.9 L 233.51 138.22 L 231.73 136.51 L 230.12 134.76 L 228.7 132.98 L 227.46 131.17 L 226.41 129.35 L 225.54 127.5 L 224.87 125.64 L 224.39 123.76 L 224.1 121.88 L 224 120 L 224.1 118.12 L 224.39 116.24 L 224.87 114.36 L 225.54 112.5 L 226.41 110.65 L 227.46 108.83 L 228.7 107.02 L 230.12 105.24 L 231.73 103.49 L 233.51 101.78 L 235.46 100.1 L 237.59 98.46 L 239.88 96.86 L 242.33 95.31 L 244.94 93.81 L 247.71 92.37 L 250.61 90.98 L 253.66 89.64 L 256.84 88.37 L 260.14 87.16 L 263.57 86.02 L 267.11 84.95 L 270.76 83.95 L 274.51 83.01 L 278.35 82.16 L 282.27 81.38 L 286.27 80.68 L 290.33 80.06 L 294.46 79.51 L 298.64 79.05 L 302.86 78.67 L 307.11 78.38 L 311.39 78.17 L 315.69 78.04 L 320 78 L 324.31 78.04 L 328.61 78.17 L 332.89 78.38 L 337.14 78.67 L 341.36 79.05 L 345.54 79.51 L 349.67 80.06 L 353.73 80.68 L 357.73 81.38 L 361.65 82.16 L 365.49 83.01 L 369.24 83.95 L 372.89 84.95 L 376.43 86.02 L 379.86 87.16 L 383.16 88.37 L 386.34 89.64 L 389.39 90.98 L 392.29 92.37 L 395.06 93.81 L 397.67 95.31 L 400.12 96.86 L 402.41 98.46 L 404.54 100.1 L 406.49 101.78 L 408.27 103.49 L 409.88 105.24 L 411.3 107.02 L 412.54 108.83 L 413.59 110.65 L 414.46 112.5 L 415.13 114.36 L 415.61 116.24 L 415.9 118.12 L 416 120" fill="none" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><line x1="320" y1="120" x2="410.75" y2="120" stroke="var(--teal)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><path d="M 416 120 L 409.5 122.6 L 409.5 117.4 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,-0.23)"><line x1="320" y1="120" x2="320" y2="83.25" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-0.23)"><path d="M 320 78 L 322.6 84.5 L 317.4 84.5 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-24,-0.23)"><text x="418" y="124" font-size="10.5" fill="var(--teal)" stroke="none" text-anchor="start">σ₁v₁</text></g>
<g transform="translate(-24,-0.23)"><text x="324" y="74" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="start">σ₂v₂</text></g>
<g transform="translate(-24,-0.23)"><text x="320" y="196" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">Σ：沿两个正交方向伸缩</text></g>
<g transform="translate(-24,-0.23)"><text x="56" y="236" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">SVD：任意矩阵 = 旋转 · 拉伸 · 旋转；σ₁ 是最大放大倍数</text></g></svg>
```

```math
label: SVD 的形式
A_{m\times n}=U_{m\times m}\ \Sigma_{m\times n}\ V^T_{n\times n}
```

```example
title: 从 $A^TA$ 求奇异值
step: 设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，则 $A^TA=\begin{pmatrix}1&0\\0&4\end{pmatrix}$
step: $A^TA$ 的特征值为 $1$ 和 $4$
step: 奇异值为 $\sqrt1=1$，$\sqrt4=2$
answer: $\Sigma=\begin{pmatrix}2&0\\0&1\end{pmatrix}$（按降序排列）
```

> [!TIP] 几何图像
> $V^T$ 先旋转输入空间，$\Sigma$ 沿坐标轴拉伸，$U$ 再旋转输出空间。任何线性变换都能这样拆。

## 二、与秩和范数的关系

```defs
性质 | 秩 | 非零奇异值的个数等于矩阵的秩
性质 | Frobenius 范数 | $\|A\|_F=\sqrt{\sum\sigma_i^2}$
性质 | 谱范数 | $\|A\|_2=\sigma_1$，最大拉伸倍数
注意 | 低秩近似 | 保留最大的 k 个奇异值，可得到最佳 k 秩近似
```

```math
label: 最佳低秩近似（Eckart-Young）
A_k=\sum_{i=1}^{k}\sigma_i u_i v_i^T,\qquad \|A-A_k\|_2=\sigma_{k+1}
```

```example
title: 低秩近似的意义
step: 一个矩阵的奇异值为 $10,5,0.1,0.05$
step: 保留前两个，误差的谱范数为 $0.1$
step: 用两个秩一矩阵的和就能近似原矩阵
answer: 这就是图像压缩和推荐系统中降维的基本原理
```

## 三、计算步骤与误区

```defs
方法 | 计算流程 | 先求 $A^TA$ 的特征向量组成 $V$；再算 $u_i=Av_i/\sigma_i$ 补成 $U$
注意 | 零奇异值 | 对应 $A$ 的零空间方向，$u_i$ 需要从正交补中补全
注意 | 数值稳定 | 实际计算不直接构造 $A^TA$，以免平方放大误差
```

> [!CAUTION] SVD 不唯一
> 对应相同奇异值的子空间内，正交基可以任意旋转；完整 SVD 的 $U,V$ 不唯一，但奇异值唯一。

## 四、奇异值的计算与用法

任意矩阵（不必方阵、不必对称）都有 SVD：$A=U\Sigma V^\top$，$\sigma_i$ 是 $A^\top A$ 特征值的算术平方根。

```math
label: 三条实用性质
\sigma_1=\max_{\|\mathbf{x}\|=1}\|A\mathbf{x}\|;\qquad
\operatorname{rank}A=\#\{\sigma_i>0\};\qquad
\|A\|_2=\sigma_1,\quad \|A\|_F=\sqrt{\textstyle\sum\sigma_i^2}
```

两个最常用的应用：

- **低秩近似**（Eckart–Young）：取前 $k$ 个最大奇异值，$A_k=\sum_{i\le k}\sigma_i\mathbf{u}_i\mathbf{v}_i^\top$ 是所有秩 $k$ 矩阵中在 Frobenius 范数下最接近 $A$ 的。
- **伪逆**：$A^{+}=V\Sigma^{+}U^\top$，其中 $\Sigma^{+}$ 把非零奇异值取倒数再转置。它给出最小二乘意义下的最优解。

```example
title: 用 SVD 判断「病态」
step: 若 $\sigma_{\min}=10^{-6}$、$\sigma_{\max}=1$，条件数 $10^{6}$
step: 输入有 $10^{-6}$ 的扰动，输出就可能变化 $1$
answer: 条件数大 ⟹ 数值上不可靠，需要正则化
```

- 奇异值一定是非负实数，且按从大到小排列。
- 秩就是非零奇异值的个数，比行变换更稳健（数值计算中常用）。

**先算一个小例子，再看它为什么是压缩的基础。** 取 $A=\begin{pmatrix}3&0\\0&2\end{pmatrix}$ 这种已经对角的情形太简单，换 $A=\begin{pmatrix}2&0\\0&0\\0&3\end{pmatrix}$：

```example
title: 一个 3×2 矩阵的奇异值
step: $A^{\mathsf T}A=\begin{pmatrix}4&0\\0&9\end{pmatrix}$，特征值 $9,4$
step: 奇异值是它们的算术平方根：$\sigma_1=3,\ \sigma_2=2$（按从大到小排）
step: $r(A)=2$ = 非零奇异值的个数
step: $\lVert A\rVert_2=\sigma_1=3$，条件数 $=\sigma_1/\sigma_2=1.5$
answer: 奇异值一次性给出了秩、谱范数和条件数三个量
```

**最后这句是 SVD 的核心价值**：它把矩阵的几个关键指标统一放进了一组数里。

**低秩近似为什么有用，用数字说话。** 一张 $1000\times1000$ 的灰度图：

```text
原始存储：          1000 × 1000 = 1,000,000 个数
保留前 50 个奇异值： 50×(1000 + 1000 + 1) = 100,050 个数
压缩比约 10:1，而图像通常还看得清
```

**而且这个截断是最优的**（Eckart–Young 定理）：在所有秩不超过 $k$ 的矩阵里，取前 $k$ 个奇异值得到的那个，与原矩阵的误差最小。**不存在更好的秩-$k$ 近似。**

**奇异值的衰减速度决定了能压多狠：**

| 衰减方式 | 典型来源 | 能压缩吗 |
| --- | --- | --- |
| 指数衰减 | 平滑图像、相关性强的数据 | **很能压** |
| 幂律衰减 | 自然图像、文本词频 | 能压一些 |
| 几乎不衰减 | 随机噪声 | **压不了** |

**最后一行提供了一个判断方法**：画出奇异值的对数图，若几乎水平，说明数据里没有低维结构，降维不会有好结果——**在上手 PCA 之前先看这张图，能省掉很多无用功**。

## 五、自测清单

- [ ] 能由 $A^\top A$ 的特征值算出 $A$ 的奇异值
- [ ] 能说出 SVD 与特征值分解的区别（左、右奇异向量为什么不同）
- [ ] 能解释「条件数大」为什么意味着数值不稳定

```quiz
choice | 矩阵的秩等于 | 特征值个数 ;; 非零奇异值个数 ;; 行数 ;; 列数 | B | 非零奇异值的个数就是秩。
blank | 奇异值是 $A^TA$ 特征值的 | 正平方根 ;; 平方根 | 非负的那些平方根。
self | 说出 SVD 的几何解释 | 先旋转输入，再沿坐标轴拉伸，最后旋转输出 | 对应 $V^T$、$\Sigma$、$U$ 三步。
```
