---
level: 核心
summary: 行列式是一个数，掌握展开定理、性质与常用计算技巧。
tags: [行列式, 计算, 核心]
---

# 行列式

> [!ABSTRACT]
> - 行列式只针对方阵，结果是一个数。
> - 计算核心：按行（列）展开，降阶到二阶或三阶。
> -  行变换会改变行列式的值，要记住哪几种变、哪几种不变。

## 一、二阶与三阶行列式

```defs
定义 | 二阶行列式 | $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$
定义 | 三阶行列式 | 可用对角线法则或按行展开计算
注意 | 几何意义 | 二阶行列式的绝对值是对应平行四边形面积，三阶是平行六面体体积
```

```math
label: 三阶行列式的对角线法则
\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{vmatrix}
=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}
```

```example
title: 计算三阶行列式
step: $D=\begin{vmatrix}1&2&3\\0&1&4\\0&0&2\end{vmatrix}$
step: 这是上三角行列式，值等于主对角线元素之积
step: $D=1\times1\times2=2$
answer: 行列式等于 $2$
```

> [!TIP] 先观察再动手
> 遇到行列式先扫一眼：有没有整行整列为零？是不是上三角或下三角？有两行相同吗？这些情况能秒出答案。

## 二、行列式的性质

```defs
性质 | 转置不变 | $D^T=D$，行列式与转置行列式相等
性质 | 交换变号 | 交换两行（列），行列式变号
性质 | 倍乘 | 某一行乘 $k$，行列式乘 $k$
性质 | 成比例为零 | 有两行（列）成比例，行列式为 $0$
性质 | 倍加不变 | 某行加上另一行的 $k$ 倍，行列式不变
```

```math
label: 常用的快速结论
\text{某行全为 }0\Rightarrow D=0;\qquad \text{两行相同}\Rightarrow D=0
```

```example
title: 用性质简化计算
step: 计算 $\begin{vmatrix}1&2&3\\2&4&6\\0&1&1\end{vmatrix}$
step: 观察第二行是第一行的 $2$ 倍
step: 由「两行成比例，行列式为零」直接得到结果
answer: 行列式等于 $0$
```

## 三、展开定理

```defs
定理 | 按行展开 | $D=\sum_{j=1}^n a_{ij}A_{ij}$，其中 $A_{ij}$ 是代数余子式
定义 | 余子式 | 划去第 $i$ 行第 $j$ 列后剩下的行列式 $M_{ij}$
定义 | 代数余子式 | $A_{ij}=(-1)^{i+j}M_{ij}$
注意 | 符号规律 | 正负号按棋盘格交替，左上角为正
```

```math
label: 代数余子式的符号矩阵
\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}
```

```example
title: 按第一行展开
step: $D=\begin{vmatrix}1&2&0\\3&1&2\\0&4&1\end{vmatrix}$
step: 按第一行展开：$D=1\cdot A_{11}+2\cdot A_{12}+0\cdot A_{13}$
step: $A_{11}=\begin{vmatrix}1&2\\4&1\end{vmatrix}=1-8=-7$
step: $A_{12}=-\begin{vmatrix}3&2\\0&1\end{vmatrix}=-3$
step: $D=1\times(-7)+2\times(-3)=-13$
answer: 行列式等于 $-13$
```

> [!CAUTION] 别忘了代数余子式的符号
> 余子式 $M_{ij}$ 前面要乘 $(-1)^{i+j}$。按第一行展开时，第二项的符号是负的，这是最常见的计算错误。

## 四、行列式到底在算什么

三种等价的理解，做题时按需切换：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 497.74 308.27" width="497.74" height="308.27" style="max-width:497.74px"><g transform="translate(-44,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">二阶行列式 = 单位方格被变换后的面积</text></g>
<g transform="translate(-44,7.05)"><line x1="60" y1="196.97" x2="250" y2="196.97" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><line x1="90.65" y1="226" x2="90.65" y2="46" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 250 196.97 L 243.5 199.56 L 243.5 194.37 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><path d="M 90.65 46 L 93.24 52.5 L 88.05 52.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="248" y="216.97" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-44,7.05)"><text x="99.65" y="42" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-44,7.05)"><path d="M 90.65 196.97 L 151.94 196.97 L 151.94 138.9 L 90.65 138.9 Z" fill="var(--accent)" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.14"/></g>
<g transform="translate(-44,7.05)"><path d="M 90.65 196.97 L 151.94 196.97 L 151.94 138.9 L 90.65 138.9 Z" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><line x1="90.65" y1="196.97" x2="145.94" y2="196.97" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 151.94 196.97 L 144.51 199.94 L 144.51 194 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><line x1="90.65" y1="196.97" x2="90.65" y2="144.9" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 90.65 138.9 L 93.61 146.33 L 87.68 146.33 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="155" y="250" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">单位正方形，面积 1</text></g>
<g transform="translate(-44,7.05)"><line x1="262" y1="136" x2="311.25" y2="136" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 318 136 L 309.64 139.34 L 309.64 132.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="290" y="124" font-size="13" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-44,7.05)"><line x1="330" y1="196.97" x2="520" y2="196.97" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><line x1="360.65" y1="226" x2="360.65" y2="46" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 520 196.97 L 513.5 199.56 L 513.5 194.37 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><path d="M 360.65 46 L 363.24 52.5 L 358.05 52.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="518" y="216.97" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-44,7.05)"><text x="369.65" y="42" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-44,7.05)"><path d="M 360.65 196.97 L 483.23 167.94 L 513.87 80.84 L 391.29 109.87 Z" fill="var(--amber)" stroke="var(--amber)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" opacity="0.14"/></g>
<g transform="translate(-44,7.05)"><path d="M 360.65 196.97 L 483.23 167.94 L 513.87 80.84 L 391.29 109.87 Z" fill="none" stroke="var(--amber)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><line x1="360.65" y1="196.97" x2="477.39" y2="169.32" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 483.23 167.94 L 476.68 172.54 L 475.31 166.76 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><line x1="360.65" y1="196.97" x2="389.3" y2="115.53" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 391.29 109.87 L 391.62 117.86 L 386.03 115.89 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="425" y="250" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">平行四边形，面积 = |det A| = 2.25</text></g>
<g transform="translate(-44,7.05)"><text x="300" y="282" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">det = 0 意味着被压扁成一条线：面积没了，信息也没了，所以不可逆</text></g></svg>
```

| 视角 | 含义 |
| --- | --- |
| 几何 | $\lvert A\rvert$ 是线性变换对面积/体积的放大倍数，符号表示是否翻转定向 |
| 代数 | $\lvert A\rvert\ne0\iff A$ 可逆 $\iff$ 列向量线性无关 |
| 谱 | $\lvert A\rvert=\prod\lambda_i$（含重数） |

```math
label: 三条最省力的计算性质
|A^\top|=|A|,\qquad |AB|=|A||B|,\qquad |kA|=k^n|A|
```

计算策略：先用行变换把矩阵化成三角形（只交换行会变号、某行乘 $k$ 则行列式乘 $k$、行相加不变），最后取对角线乘积；或者挑零最多的行/列做展开。

```example
title: 上三角化算行列式
step: $\begin{vmatrix}2&1&1\\4&3&2\\2&1&3\end{vmatrix}$，第二行减第一行的 2 倍
step: 得 $\begin{vmatrix}2&1&1\\0&1&0\\2&1&3\end{vmatrix}$，第三行减第一行
step: 得 $\begin{vmatrix}2&1&1\\0&1&0\\0&0&2\end{vmatrix}=4$
answer: 行列式为 4
```

> [!CAUTION] $|A+B|\ne|A|+|B|$
> 行列式对加法没有线性性，这是最常见的计算错误之一。只有乘法有 $|AB|=|A||B|$。

- 判断可逆：算行列式是否为 0，比求逆矩阵快得多。
- 含参数的行列式，先提公因子再展开，能省大量计算。

**把「面积倍数」这个解释用来快速判断几件事。**

```example
title: 不算行列式也能知道它是零
step: $A=\begin{pmatrix}1&2&3\\2&4&6\\5&1&9\end{pmatrix}$，第二行是第一行的 2 倍
step: 两行成比例 → 三个行向量共面 → 体积为零
answer: $\det A=0$，不用展开。行（列）相关是 det=0 最常见的来源
```

**几个性质用几何一眼就明白：**

| 性质 | 几何含义 |
| --- | --- |
| 交换两行，行列式变号 | 定向翻转（左手系变右手系） |
| 某行乘 $k$，行列式乘 $k$ | 一条边拉长 $k$ 倍，体积也是 |
| 某行加上另一行的倍数，不变 | 平行四边形"推斜"，底和高都没变 |
| $\det(AB)=\det A\cdot\det B$ | 连做两个变换，倍数相乘 |

**第三行解释了为什么消元不改变行列式**——这是计算时最常用的一条。

```example
title: 用消元算一个三阶行列式
step: $\begin{vmatrix}2&1&3\\4&3&8\\6&5&16\end{vmatrix}$，$r_2-2r_1$、$r_3-3r_1$
step: 变成 $\begin{vmatrix}2&1&3\\0&1&2\\0&2&7\end{vmatrix}$，再 $r_3-2r_2$
step: 得上三角 $\begin{vmatrix}2&1&3\\0&1&2\\0&0&3\end{vmatrix}$
answer: 对角线相乘 $=2\times1\times3=6$。$n$ 阶消元只要 $O(n^3)$，而按定义展开要 $n!$ 项
```

**这个复杂度差距在 $n$ 大时很夸张**：$n=20$ 时 $n!\approx2.4\times10^{18}$，而 $n^3=8000$。**所以实际计算行列式从来不用代数余子式展开**，那只是理论工具。

## 五、自测清单

- [ ] 能说出行列式的几何意义，并解释「行列式为 0」在几何上意味着降维
- [ ] 能熟练用行变换化三角计算三阶、四阶行列式
- [ ] 能说明为什么 $|A+B|\ne|A|+|B|$ 并举反例

```quiz
choice | 交换行列式的两行，行列式的值 | 不变 ;; 变号 ;; 变为两倍 ;; 变为零 | B | 交换两行行列式变号。
blank | 行列式中有两行成比例时，行列式等于 | 0 ;; 零 | 这是行列式性质的重要结论。
self | 说出代数余子式与余子式的区别 | 代数余子式等于余子式乘以 $(-1)^{i+j}$，多了正负号 | 关键是符号因子。
```
