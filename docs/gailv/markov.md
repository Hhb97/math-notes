---
level: 进阶
summary: 马尔可夫链：状态、转移矩阵、稳态分布与吸收态，随机过程的第一站。
tags: [随机过程, 马尔可夫链, 进阶]
---

# 随机过程入门：马尔可夫链

> [!ABSTRACT]
> - 马尔可夫性：下一步只依赖当前状态，与过去无关。
> - 转移矩阵描述状态间的概率，行和等于 1。
> - 稳态分布满足 $\pi P=\pi$，长期占比收敛到它。

## 一、状态与转移

```defs
定义 | 随机过程 | 一列随机变量 $\{X_n\}$，描述随时间演化的随机系统
定义 | 马尔可夫性 | $P(X_{n+1}=j\mid X_n=i,X_{n-1},\ldots)=P(X_{n+1}=j\mid X_n=i)$
定义 | 转移概率 | $p_{ij}=P(X_{n+1}=j\mid X_n=i)$
定义 | 转移矩阵 | 由 $p_{ij}$ 组成的矩阵，每行元素和为 1
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 364.58 282.22" width="364.58" height="282.22" style="max-width:364.58px"><g transform="translate(-24,-9)"><circle cx="66" cy="118" r="21" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/></g>
<g transform="translate(-24,-9)"><text x="66" y="123" font-size="13.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">晴</text></g>
<g transform="translate(-24,-9)"><circle cx="306" cy="46" r="21" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/></g>
<g transform="translate(-24,-9)"><text x="306" y="51" font-size="13.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">阴</text></g>
<g transform="translate(-24,-9)"><circle cx="306" cy="208" r="21" fill="var(--surface)" stroke="var(--accent)" stroke-width="2"/></g>
<g transform="translate(-24,-9)"><text x="306" y="213" font-size="13.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">雨</text></g>
<g transform="translate(-24,-9)"><line x1="93.49" y1="119.15" x2="276.74" y2="64.17" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 281.77 62.67 L 276.29 67.02 L 274.79 62.05 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><line x1="278.51" y1="44.85" x2="95.26" y2="99.83" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 90.23 101.33 L 95.71 96.98 L 97.21 101.95 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><line x1="87.18" y1="135.56" x2="271.71" y2="204.75" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 276.62 206.6 L 269.62 206.74 L 271.45 201.88 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><line x1="284.82" y1="190.44" x2="100.29" y2="121.25" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 95.38 119.4 L 102.38 119.26 L 100.55 124.12 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><line x1="294" y1="72" x2="294" y2="174.75" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 294 180 L 291.4 173.5 L 296.6 173.5 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><line x1="318" y1="182" x2="318" y2="79.25" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,-9)"><path d="M 318 74 L 320.6 80.5 L 315.4 80.5 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,-9)"><rect x="178.39" y="75.78" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="191.39" y="90.78" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.5</text></g>
<g transform="translate(-24,-9)"><rect x="167.61" y="60.22" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="180.61" y="75.22" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.3</text></g>
<g transform="translate(-24,-9)"><rect x="172.69" y="158.5" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="185.69" y="173.5" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.2</text></g>
<g transform="translate(-24,-9)"><rect x="173.31" y="139.5" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="186.31" y="154.5" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.4</text></g>
<g transform="translate(-24,-9)"><rect x="281" y="94.72" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="294" y="109.72" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.7</text></g>
<g transform="translate(-24,-9)"><rect x="305" y="96.72" width="26" height="18" rx="9" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-24,-9)"><text x="318" y="111.72" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.6</text></g>
<g transform="translate(-24,-9)"><text x="40" y="40" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="start">这里只画状态间的转移，自环（留在原地）从略</text></g>
<g transform="translate(-24,-9)"><text x="40" y="272" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">每一行三个转移概率之和为 1；矩阵 P 的每行元素加起来等于 1</text></g></svg>
```

```math
label: 一步转移矩阵
P=(p_{ij}),\qquad p_{ij}\ge0,\quad \sum_j p_{ij}=1
```

```example
title: 天气模型
step: 晴转晴 0.8，晴转雨 0.2；雨转晴 0.4，雨转雨 0.6
step: 状态顺序为 晴、雨
step: $P=\begin{pmatrix}0.8&0.2\\0.4&0.6\end{pmatrix}$
answer: 每行和为 1，是合法的转移矩阵
```

## 二、多步转移与稳态

```defs
定理 | 查普曼-柯尔莫哥洛夫 | $n$ 步转移矩阵为 $P^n$
定义 | 稳态分布 | 行向量 $\pi$ 满足 $\pi P=\pi$ 且分量和为 1
注意 | 存在条件 | 不可约且非周期的链存在唯一稳态分布
注意 | 长期占比 | 稳态分布表示长期停留在各状态的比例
```

```math
label: 稳态方程
\pi P=\pi,\qquad \sum_i\pi_i=1
```

```example
title: 求天气模型的稳态分布
step: 设 $\pi=(a,b)$，满足 $a+b=1$
step: $\pi P=\pi$ 给出 $0.8a+0.4b=a$
step: 代入 $b=1-a$，得 $0.8a+0.4-0.4a=a$，解出 $a=2/3$，$b=1/3$
answer: 长期约三分之二天晴，三分之一天下雨
```

## 三、吸收态

```defs
定义 | 吸收态 | 进入后无法离开的状态，即 $p_{ii}=1$
定义 | 不可约 | 任意两状态互相可达
注意 | 漂移 | 有吸收态的链最终会进入某个吸收态
注意 | 应用 | 赌徒破产模型、客户流失、可靠性模型
```

```math
label: 吸收概率
u_i=P(\text{最终被某吸收态吸收}\mid X_0=i)
```

> [!CAUTION] 稳态不一定存在
> 周期为 2 的链可能在两个分布间来回震荡，不收敛到单一稳态。做题前先检查不可约与周期性。

## 四、平稳分布怎么求

马尔可夫链的长期行为由平稳分布刻画：$\boldsymbol{\pi}=\boldsymbol{\pi}P$，且 $\sum\pi_i=1$。

```math
label: 平稳分布的两个条件
\boldsymbol{\pi}P=\boldsymbol{\pi};\qquad \sum_i\pi_i=1
```

求解步骤固定：把 $\boldsymbol{\pi}P=\boldsymbol{\pi}$ 写成 $(\boldsymbol{\pi}(P-I)=\mathbf{0})$，解线性方程组，再用归一化条件定出唯一解。

```example
title: 两状态链的平稳分布
step: $P=\begin{pmatrix}0.8&0.2\\0.4&0.6\end{pmatrix}$
step: 设 $\pi=(\pi_1,\pi_2)$，方程 $0.2\pi_1=0.4\pi_2$
step: 结合 $\pi_1+\pi_2=1$
answer: $\pi=(2/3,\ 1/3)$
```

> [!TIP] 细致平衡是充分条件
> 若存在 $\pi$ 使 $\pi_i p_{ij}=\pi_j p_{ji}$（可逆链），则 $\pi$ 就是平稳分布，且不用解方程组——这是 MCMC 采样的理论基础。

- 平稳分布存在不唯一（多个闭类时）；不可约且非周期时极限分布就是平稳分布。
- 转移矩阵每行和为 1，检查这个能抓住大多数建模错误。

**平稳分布怎么算，一个三状态的例子走完。**

```example
title: 解 πP = π
step: 转移矩阵 $P=\begin{pmatrix}0.5&0.5&0\\0.3&0.4&0.3\\0&0.6&0.4\end{pmatrix}$
step: 列方程 $\pi P=\pi$ 并加上 $\pi_1+\pi_2+\pi_3=1$
step: 从第一列：$0.5\pi_1+0.3\pi_2=\pi_1$，得 $\pi_2=\dfrac{5}{3}\pi_1$
step: 从第三列：$0.3\pi_2+0.4\pi_3=\pi_3$，得 $\pi_3=\dfrac12\pi_2=\dfrac56\pi_1$
step: 归一：$\pi_1\left(1+\dfrac53+\dfrac56\right)=1$，$\pi_1=\dfrac{6}{21}$
answer: $\pi=\left(\dfrac{6}{21},\ \dfrac{10}{21},\ \dfrac{5}{21}\right)\approx(0.286,\ 0.476,\ 0.238)$
```

**验算方法：$\pi$ 右乘 $P$ 应该还是 $\pi$。** 这一步强烈建议做，方程解错很常见。

**平稳分布存在和唯一，需要两个条件：**

| 条件 | 含义 | 不满足会怎样 |
| --- | --- | --- |
| **不可约** | 任意状态都能到达任意状态 | 分裂成几块，每块各有自己的平稳分布 |
| **非周期** | 不会按固定节拍循环 | 分布会一直振荡，不收敛 |

```example
title: 周期性破坏收敛的最小例子
step: 两状态，$P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$：每步必定换状态
step: 从 $(1,0)$ 出发：$(0,1),(1,0),(0,1),\dots$ 永远振荡
step: 平稳分布 $\pi=(0.5,0.5)$ 确实存在且满足 $\pi P=\pi$
answer: 但从任意初始分布出发都收敛不到它——存在不等于能收敛过去
```

**这解释了 MCMC 为什么要刻意加自环**：给每个状态一点"原地不动"的概率，就打破了周期性，保证收敛。

**收敛速度由第二大特征值决定：**

```text
|λ₂| 越接近 1，收敛越慢
混合时间 ≈ 1 / (1 − |λ₂|)
```

**这个量在实践中很关键**：PageRank 迭代几十次就收敛，是因为它的 $\lvert\lambda_2\rvert$ 约等于阻尼系数 0.85，混合时间约 7 步左右——**几十次迭代已经远远够了。**

## 五、自测清单

- [ ] 能由 $\pi P=\pi$ 与归一化条件解出平稳分布
- [ ] 能说明细致平衡条件为什么能推出平稳分布
- [ ] 能判断一条链是否不可约、是否周期

```quiz
choice | 转移矩阵每一行的元素之和等于 | 0 ;; 1 ;; 状态数 ;; 不一定 | B | 每行是从某状态出发的概率分布。
blank | 稳态分布 $\pi$ 满足 | $\pi P=\pi$ ;; piP=pi | 再加上分量和为 1。
self | 说出马尔可夫性的含义 | 下一步只依赖当前状态，与更早的历史无关 | 也称「无记忆性」。
```
