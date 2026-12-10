---
level: 进阶
summary: 特征值与特征向量：找矩阵作用下方向不变的向量，理解相似对角化。
tags: [特征值, 特征向量, 对角化]
---

# 特征值与特征向量

> [!ABSTRACT]
> - 特征向量是在矩阵作用下只被拉伸或压缩、方向不变的向量。
> - 求法：解特征方程 $|\lambda E-A|=0$。
> - 不同特征值对应的特征向量线性无关，这是对角化的基础。

## 一、定义与求法

```defs
定义 | 特征值与特征向量 | 若 $A\xi=\lambda\xi$ 且 $\xi\ne0$，则 $\lambda$ 是特征值，$\xi$ 是对应特征向量
定义 | 特征方程 | $|\lambda E-A|=0$，其根就是特征值
定义 | 特征多项式 | $|\lambda E-A|$ 展开得到的关于 $\lambda$ 的多项式
注意 | 零向量 | 特征向量必须是非零向量
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 441.67 317.42" width="441.67" height="317.42" style="max-width:441.67px"><g transform="translate(-42,6.2)"><line x1="58" y1="177.85" x2="418" y2="177.85" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,6.2)"><line x1="131.64" y1="274" x2="131.64" y2="24" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,6.2)"><path d="M 418 177.85 L 411.5 180.44 L 411.5 175.25 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><path d="M 131.64 24 L 134.23 30.5 L 129.04 30.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><text x="416" y="197.85" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-42,6.2)"><text x="140.64" y="20" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-42,6.2)"><line x1="131.64" y1="177.85" x2="207.26" y2="145.26" stroke="var(--accent)" stroke-width="3.2" stroke-linecap="round"/></g>
<g transform="translate(-42,6.2)"><path d="M 213.45 142.59 L 207.1 148.96 L 204.46 142.83 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><line x1="131.64" y1="177.85" x2="289.07" y2="110" stroke="var(--teal)" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/></g>
<g transform="translate(-42,6.2)"><path d="M 295.27 107.33 L 288.92 113.71 L 286.28 107.58 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><text x="205.45" y="156.59" font-size="12" fill="var(--accent)" stroke="none" text-anchor="end">v</text></g>
<g transform="translate(-42,6.2)"><text x="303.27" y="101.33" font-size="12" fill="var(--teal)" stroke="none" text-anchor="start">Av = 2v</text></g>
<g transform="translate(-42,6.2)"><line x1="131.64" y1="177.85" x2="248.73" y2="220.66" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-42,6.2)"><path d="M 254.36 222.72 L 246.37 222.95 L 248.41 217.38 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><line x1="131.64" y1="177.85" x2="305.66" y2="162.35" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-42,6.2)"><path d="M 311.64 161.82 L 304.5 165.44 L 303.97 159.52 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><text x="248.36" y="228.72" font-size="12" fill="var(--amber)" stroke="none" text-anchor="end">w</text></g>
<g transform="translate(-42,6.2)"><text x="319.64" y="173.82" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">Aw</text></g>
<g transform="translate(-42,6.2)"><circle cx="131.64" cy="177.85" r="2.6" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,6.2)"><text x="300" y="292" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">A 把 v 拉长为 2 倍但方向不变（特征向量），把 w 转了个方向</text></g></svg>
```

```math
label: 特征方程的标准写法
|\lambda E-A|=0\quad\Longleftrightarrow\quad A\xi=\lambda\xi,\ \xi\ne0
```

```example
title: 求矩阵的特征值
step: $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$
step: $\lambda E-A=\begin{pmatrix}\lambda-2&-1\\-1&\lambda-2\end{pmatrix}$
step: 行列式 $(\lambda-2)^2-1=0$，即 $\lambda-2=\pm1$
answer: 特征值 $\lambda_1=3$，$\lambda_2=1$
```

```example
title: 求对应特征向量
step: 对 $\lambda=3$，解 $(3E-A)\xi=0$
step: $3E-A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$，方程化为 $\xi_1=\xi_2$
step: 取 $\xi=(1,1)^T$，非零且满足 $A\xi=3\xi$
answer: $\lambda=3$ 的一个特征向量为 $(1,1)^T$
```

> [!TIP] 求特征向量的套路
> 把每个特征值代回 $(\lambda E-A)\xi=0$，解这个齐次方程组，得到的基础解系就是对应的线性无关特征向量。

## 二、性质

```defs
性质 | 迹 | 所有特征值之和等于矩阵主对角线元素之和
性质 | 行列式 | 所有特征值之积等于矩阵的行列式
性质 | 无关性 | 不同特征值对应的特征向量线性无关
注意 | 重根 | 重根对应的线性无关特征向量个数可能小于重数
```

```math
label: 两条常用等式
\sum_{i=1}^n\lambda_i=\operatorname{tr}(A),\qquad \prod_{i=1}^n\lambda_i=|A|
```

## 三、相似对角化

```defs
定义 | 相似 | 若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$，则 $A$ 相似于对角阵 $\Lambda$
定理 | 可对角化条件 | $n$ 阶矩阵有 $n$ 个线性无关的特征向量时可对角化
方法 | 构造 $P$ | 把 $n$ 个线性无关特征向量按列排成 $P$，则 $P^{-1}AP$ 是对角阵
```

```math
label: 对角化的形式
A=P\Lambda P^{-1},\quad \Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)
```

> [!CAUTION] 特征向量不能为零
> 任何向量都满足 $A0=\lambda0$，如果允许零向量，每个数都会变成「特征值」。定义里明确要求 $\xi\ne0$。

## 四、代数重数与几何重数

特征值 $\lambda_0$ 的**代数重数**是它在特征多项式里的重数，**几何重数**是特征子空间 $\dim\ker(A-\lambda_0 I)$ 的维数。永远有

```math
label: 两个重数的关系
1\le \dim\ker(A-\lambda_0I)\le m_{\text{代数}}(\lambda_0)
```

矩阵可对角化的充要条件：**每个特征值的两个重数都相等**（等价于有 $n$ 个线性无关的特征向量）。

```example
title: 为什么 $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ 不可对角化
step: 特征多项式 $(\lambda-1)^2$，代数重数 2
step: 解 $(A-I)\mathbf{x}=0$ 得 $x_2=0$，只有一维解空间
step: 几何重数 1 < 2
answer: 特征向量不够，不能对角化，只能化成 Jordan 形
```

> [!TIP] 实对称矩阵的特殊待遇
> 实对称矩阵一定可正交对角化，特征值全为实数，不同特征值的特征向量自动正交。这条性质在线代里几乎是「免费的午餐」。

- 求特征值：先算 $|\lambda I-A|=0$，再对每个 $\lambda$ 解 $(\lambda I-A)\mathbf{x}=\mathbf{0}$。
- 验证答案：$\sum\lambda_i=\operatorname{tr}A$，$\prod\lambda_i=|A|$，两个检查能抓住大部分计算错误。

**手算一个 2×2，把整条链路走完。** 取 $A=\begin{pmatrix}3&1\\0&2\end{pmatrix}$：

```example
title: 从特征方程到对角化
step: 特征方程 $\det(A-\lambda E)=(3-\lambda)(2-\lambda)=0$，得 $\lambda_1=3,\ \lambda_2=2$
step: $\lambda=3$：解 $(A-3E)\mathbf{x}=0$，即 $\begin{pmatrix}0&1\\0&-1\end{pmatrix}\mathbf{x}=0$，得 $\mathbf{v}_1=(1,0)^{\mathsf T}$
step: $\lambda=2$：$\begin{pmatrix}1&1\\0&0\end{pmatrix}\mathbf{x}=0$，得 $\mathbf{v}_2=(1,-1)^{\mathsf T}$
step: 两个特征向量无关 → 可对角化，$P=\begin{pmatrix}1&1\\0&-1\end{pmatrix}$，$\Lambda=\operatorname{diag}(3,2)$
answer: $A=P\Lambda P^{-1}$。验算：$\operatorname{tr}A=5=3+2$，$\det A=6=3\times2$ ✓
```

**最后那行验算几乎零成本，强烈建议每次都做**：特征值之和等于迹，之积等于行列式。算错一个特征值，这两条里至少有一条会对不上。

**对角化真正的用处是算矩阵幂：**

```text
A¹⁰ = P Λ¹⁰ P⁻¹，而 Λ¹⁰ 只是把对角线各自十次方
直接乘十次：  10 次 2×2 矩阵乘法
对角化之后：  两次矩阵乘法 + 两个数的十次方
n 大时差距是 O(n⁴) 对 O(n³)
```

**什么时候一定可对角化？** 两个充分条件最常用：

```text
① n 个互不相同的特征值 ⇒ 一定可对角化
② 实对称矩阵 ⇒ 一定可正交对角化（P 还能取成正交阵）
```

**但「可对角化」不是必需 $n$ 个不同特征值**：单位阵的特征值全是 1，照样已经是对角的。判据的本质是**几何重数等于代数重数**，特征值互不相同只是保证这一点的一个方便条件。

## 五、自测清单

- [ ] 能区分代数重数与几何重数，并各举一个两者不等的例子
- [ ] 能用迹与行列式验算特征值算得对不对
- [ ] 能说明实对称矩阵为什么一定能正交对角化

```quiz
choice | 矩阵特征方程是 | $\|\lambda E-A\|=0$ ;; $|\lambda E-A|=0$ ;; $\lambda E-A=0$ ;; $A-\lambda E=0$ | B | 特征方程是特征多项式等于零，即行列式 $|\lambda E-A|=0$。
blank | 若 $A\xi=\lambda\xi$ 且 $\xi\ne0$，则 $\lambda$ 称为 | 特征值 ;; eigenvalue | 这是特征值的定义。
self | 说出矩阵可对角化的条件 | $n$ 阶矩阵有 $n$ 个线性无关的特征向量 | 把这些向量作为列构成可逆矩阵 $P$。
```
