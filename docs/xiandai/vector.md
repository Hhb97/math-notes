---
level: 核心
summary: 向量组的线性相关与无关、极大无关组与秩，是理解方程组解结构的关键。
tags: [向量, 线性相关, 秩]
---

# 向量、线性相关与秩

> [!ABSTRACT]
> - 线性相关意味着某个向量能被其他向量表示，是「多余」的。
> - 判断方法：看齐次方程组有没有非零解。
> - 向量组的秩等于它极大线性无关组所含向量的个数。

## 一、线性组合与线性相关

```defs
定义 | 线性组合 | $k_1\alpha_1+\cdots+k_s\alpha_s$ 称为向量组的线性组合
定义 | 线性相关 | 存在不全为零的 $k_i$ 使 $k_1\alpha_1+\cdots+k_s\alpha_s=0$
定义 | 线性无关 | 只有当所有 $k_i=0$ 时等式才成立
注意 | 几何直观 | 二维中两个向量共线则相关；三维中三个向量共面则相关
```

```math
label: 判断线性相关的方程
k_1\alpha_1+k_2\alpha_2+\cdots+k_s\alpha_s=0
\quad\text{有非零解}\Rightarrow\text{线性相关}
```

```example
title: 判断两个向量是否线性相关
step: $\alpha_1=(1,2)$，$\alpha_2=(2,4)$
step: 设 $k_1\alpha_1+k_2\alpha_2=0$，得方程组 $k_1+2k_2=0$，$2k_1+4k_2=0$
step: 两个方程实质相同，存在非零解，例如 $k_1=-2$，$k_2=1$
answer: $\alpha_1,\alpha_2$ 线性相关（$\alpha_2=2\alpha_1$）
```

> [!TIP] 快速识别
> 如果某个向量是另一个向量的倍数，或者某个向量是其他向量的和，这组向量一定线性相关。

## 二、极大无关组与秩

```defs
定义 | 极大线性无关组 | 向量组中最大的线性无关部分组
定义 | 向量组的秩 | 极大无关组所含向量的个数
性质 | 与矩阵秩的关系 | 把向量作为列构成矩阵，向量组的秩等于矩阵的秩
注意 | 不唯一 | 极大无关组可以有多种选法，但秩唯一
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 570.25 324.27" width="570.25" height="324.27" style="max-width:570.25px"><g transform="translate(-42,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">线性相关 = 有人是多余的</text></g>
<g transform="translate(-42,7.05)"><line x1="58" y1="201.68" x2="258" y2="201.68" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><line x1="85.03" y1="226" x2="85.03" y2="46" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 258 201.68 L 251.5 204.27 L 251.5 199.08 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><path d="M 85.03 46 L 87.62 52.5 L 82.43 52.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><line x1="85.03" y1="201.68" x2="208.36" y2="160.05" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 214.76 157.89 L 207.91 163.73 L 205.77 157.4 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><line x1="85.03" y1="201.68" x2="126.09" y2="81.58" stroke="var(--teal)" stroke-width="2.2" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 128.27 75.19 L 128.73 84.18 L 122.41 82.02 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><text x="219.76" y="161.89" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start">a₁</text></g>
<g transform="translate(-42,7.05)"><text x="133.27" y="73.19" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start">a₂</text></g>
<g transform="translate(-42,7.05)"><text x="158" y="248" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">无关：张成整个平面</text></g>
<g transform="translate(-42,7.05)"><text x="158" y="266" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">去掉任何一个都少一维</text></g>
<g transform="translate(-42,7.05)"><line x1="342" y1="201.68" x2="542" y2="201.68" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><line x1="369.03" y1="226" x2="369.03" y2="46" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 542 201.68 L 535.5 204.27 L 535.5 199.08 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><path d="M 369.03 46 L 371.62 52.5 L 366.43 52.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><line x1="369.03" y1="201.68" x2="427.5" y2="181.94" stroke="var(--accent)" stroke-width="2.2" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 433.89 179.78 L 427.04 185.62 L 424.91 179.29 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><line x1="369.03" y1="201.68" x2="508.58" y2="154.58" stroke="var(--teal)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 514.97 152.42 L 508.12 158.25 L 505.99 151.93 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><text x="429.89" y="195.78" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle">a₁</text></g>
<g transform="translate(-42,7.05)"><text x="518.97" y="146.42" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start">a₂ = 2.25 a₁</text></g>
<g transform="translate(-42,7.05)"><text x="442" y="248" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">相关：只张成一条直线</text></g>
<g transform="translate(-42,7.05)"><text x="442" y="266" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">去掉 a₂ 什么也没少</text></g>
<g transform="translate(-42,7.05)"><text x="300" y="298" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">判定就是解 k₁a₁+k₂a₂=0：只有全零解才无关，有非零解就相关</text></g></svg>
```

```math
label: 秩的判定
r(\alpha_1,\ldots,\alpha_s)=s\Rightarrow\text{线性无关}
r(\alpha_1,\ldots,\alpha_s)<s\Rightarrow\text{线性相关}
```

```example
title: 求向量组的秩
step: $\alpha_1=(1,0,0)$，$\alpha_2=(0,1,0)$，$\alpha_3=(1,1,0)$
step: 按列构成矩阵 $\begin{pmatrix}1&0&1\\0&1&1\\0&0&0\end{pmatrix}$
step: 已是行阶梯形，非零行有 $2$ 行
step: $\alpha_3=\alpha_1+\alpha_2$，是多余的
answer: 秩为 $2$，极大无关组可取 $\alpha_1,\alpha_2$
```

## 三、与方程组的关系

```defs
定理 | 齐次方程组 | $Ax=0$ 只有零解 ⇔ $A$ 的列向量线性无关 ⇔ $r(A)=$ 未知数个数
定理 | 非齐次方程组 | $Ax=b$ 有解 ⇔ $b$ 可由 $A$ 的列向量线性表示
注意 | 核心桥梁 | 方程组问题可以完全翻译成向量组问题
```

> [!CAUTION] 向量个数多于维数一定相关
> 在 $\mathbb{R}^n$ 中，任意 $n+1$ 个向量必定线性相关。这是判断相关性的一个快速结论。

## 四、线性相关的判定流程

拿到一组向量，判断线性相关性有一个稳定顺序：

1. 把它们按列排成矩阵 $A$；
2. 做行变换化成阶梯形，数非零行的个数，得到 $r(A)$；
3. 若 $r(A)<$ 向量个数，则相关；否则无关。

```math
label: 相关性的三种等价说法
\{\mathbf{a}_1,\dots,\mathbf{a}_m\}\text{ 线性相关}
\iff \exists\,\mathbf{c}\ne\mathbf{0},\ A\mathbf{c}=\mathbf{0}
\iff r(A)<m
```

相关不等于「有一个向量能由其余表示」这么弱——准确说是**存在**某个向量可由其余线性表示。极大无关组就是这个向量组的「最小生成集」。

```example
title: 求极大无关组
step: 三个向量 $\mathbf{a}_1=(1,2,3),\mathbf{a}_2=(2,4,6),\mathbf{a}_3=(1,0,1)$ 按列排成矩阵
step: 行变换后主元在第 1、3 列
step: 因此 $\{\mathbf{a}_1,\mathbf{a}_3\}$ 是极大无关组，$r=2$
answer: 秩为 2，$\mathbf{a}_2=2\mathbf{a}_1$ 是多余的那个
```

- 含参数的向量组，先算行列式定出「相关/无关」的参数分界点。
- 判断能否线性表示：把目标向量增广进去，比较前后秩。

**判定线性相关的三条路，代价差别很大。**

```example
title: 判断三个向量是否线性相关
step: $\mathbf{a}_1=(1,2,3),\ \mathbf{a}_2=(2,4,7),\ \mathbf{a}_3=(1,2,4)$
step: 【看行列式】$\begin{vmatrix}1&2&3\\2&4&7\\1&2&4\end{vmatrix}$：第 1、3 列看起来不成比例，老实算
step: 　 $r_2-2r_1,\ r_3-r_1$ 得 $\begin{vmatrix}1&2&3\\0&0&1\\0&0&1\end{vmatrix}=0$ → 相关
step: 【看秩】同样的消元，非零行只有 2 行 → $r=2<3$ → 相关
step: 【找组合】从阶梯形回代：$\mathbf{a}_2-\mathbf{a}_1-\mathbf{a}_3=(0,0,0)$ ✓
answer: 相关，而且给出了具体的组合关系。消元一次，三个问题同时回答了
```

**消元是性价比最高的入口**：一次行变换同时给出秩、相关性和具体的线性关系。**行列式只能回答"是否"，给不出"怎么组合"。**

**几个一眼就能判的情形，不用算：**

```text
向量个数 > 维数        → 必定相关（n+1 个 n 维向量一定相关）
含有零向量             → 必定相关（取零向量系数为 1，其余为 0）
两个向量成比例          → 必定相关
含有相同的两个向量      → 必定相关
```

**第一条用得最多**：4 个三维向量，不用算就知道相关。

**相关性与秩的关系要分清两个方向：**

| 说法 | 对吗 |
| --- | --- |
| 向量组无关 $\Rightarrow$ 秩 = 向量个数 | 对 |
| 秩 = 向量个数 $\Rightarrow$ 无关 | 对（两者等价） |
| 部分组相关 $\Rightarrow$ 整体相关 | 对 |
| **整体相关 $\Rightarrow$ 部分组相关** | **不对** |

**最后一行容易想当然。** $\lbrace(1,0),(2,0),(0,1)\rbrace$ 整体相关（3 个二维向量），但其中 $\lbrace(1,0),(0,1)\rbrace$ 这个部分组是无关的。**相关性是"整体性质向下不遗传"，无关性才是"向下遗传"的那一个。**

## 五、自测清单

- [ ] 能按「排成矩阵 → 行变换 → 数非零行」的流程判断相关性
- [ ] 能求出一个向量组的极大无关组，并把其余向量用它的线性组合表示
- [ ] 能解释「相关」为什么等价于「存在非零组合等于零向量」

```quiz
choice | 向量组 $\alpha_1=(1,0),\alpha_2=(2,0)$ 线性相关，因为 | 它们都是二维向量 ;; $\alpha_2=2\alpha_1$ ;; 它们不同 ;; 无法判断 | B | 一个向量是另一个的倍数，存在非零组合使等式为零。
blank | 向量组的秩等于它的什么所含向量个数 | 极大线性无关组 ;; 极大无关组 | 这是向量组秩的定义。
self | 说出「列向量线性无关」与齐次方程组解的关系 | $A$ 的列向量线性无关等价于 $Ax=0$ 只有零解，也等价于秩等于未知数个数 | 这是线代最重要的一组等价关系。
```
