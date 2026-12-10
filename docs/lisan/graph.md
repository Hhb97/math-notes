---
level: 核心
summary: 图的基本概念、度数、连通性、通路与图的矩阵表示。
tags: [图论, 连通性, 核心]
---

# 图论基础

> [!ABSTRACT]
> - 图由顶点和边组成，可用来建模网络、关系与路径。
> - 握手定理：所有顶点度数之和等于边数的两倍。
> - 连通性判断看能否从任一顶点走到其他顶点。

## 一、图的基本概念

```defs
定义 | 图 | $G=(V,E)$，$V$ 是顶点集，$E$ 是边集
定义 | 无向图 / 有向图 | 边没有方向 / 边有方向（弧）
定义 | 度数 | 与顶点关联的边数，记作 $d(v)$；有向图分入度与出度
定义 | 简单图 | 无自环、无重边的图
注意 | 握手定理 | $\sum_{v\in V}d(v)=2|E|$
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 342.96 322.27" width="342.96" height="322.27" style="max-width:342.96px"><g transform="translate(-128.52,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">所有点的度数加起来，正好是边数的两倍</text></g>
<g transform="translate(-128.52,7.05)"><line x1="170" y1="80" x2="300" y2="62" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="300" y1="62" x2="430" y2="92" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="430" y1="92" x2="400" y2="200" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="400" y1="200" x2="210" y2="198" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="210" y1="198" x2="170" y2="80" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="170" y1="80" x2="430" y2="92" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><line x1="300" y1="62" x2="210" y2="198" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-128.52,7.05)"><circle cx="170" cy="80" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-128.52,7.05)"><text x="170" y="85" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-128.52,7.05)"><text x="170" y="56" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">deg 3</text></g>
<g transform="translate(-128.52,7.05)"><circle cx="300" cy="62" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-128.52,7.05)"><text x="300" y="67" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-128.52,7.05)"><text x="300" y="38" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">deg 3</text></g>
<g transform="translate(-128.52,7.05)"><circle cx="430" cy="92" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-128.52,7.05)"><text x="430" y="97" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">C</text></g>
<g transform="translate(-128.52,7.05)"><text x="430" y="68" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">deg 3</text></g>
<g transform="translate(-128.52,7.05)"><circle cx="400" cy="200" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-128.52,7.05)"><text x="400" y="205" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">D</text></g>
<g transform="translate(-128.52,7.05)"><text x="400" y="176" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">deg 2</text></g>
<g transform="translate(-128.52,7.05)"><circle cx="210" cy="198" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-128.52,7.05)"><text x="210" y="203" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">E</text></g>
<g transform="translate(-128.52,7.05)"><text x="210" y="174" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">deg 3</text></g>
<g transform="translate(-128.52,7.05)"><text x="300" y="248" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">度数和 = 3+3+3+2+3 = 14 = 2 × 7 条边  ✓</text></g>
<g transform="translate(-128.52,7.05)"><text x="300" y="274" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">推论：度数为奇的顶点必定成双出现，这里是 A B C E 四个</text></g>
<g transform="translate(-128.52,7.05)"><text x="300" y="296" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">每条边给两端各加 1，所以总和一定是偶数</text></g></svg>
```

```math
label: 完全图与度数
K_n\text{ 有 }n\text{ 个顶点，每两点相连},\quad d(v)=n-1,\quad |E|=\frac{n(n-1)}2
```

```example
title: 用握手定理求边数
step: 一个图有 6 个顶点，每个顶点的度数都是 3
step: 度数之和为 $6\times3=18$
step: 由握手定理 $2|E|=18$
answer: 边数 $|E|=9$
```

> [!TIP] 度数为奇数的顶点个数一定是偶数
> 这是握手定理的推论。遇到「奇数度顶点有几个」的问题，答案不可能是奇数。

## 二、通路与连通性

```defs
定义 | 通路 | 依次经过相邻顶点形成的序列，边不重复称为迹，顶点不重复称为路
定义 | 回路 | 起点与终点相同的通路
定义 | 连通 | 无向图中任意两点之间存在通路
定义 | 强连通 | 有向图中任意两点互相可达
```

```math
label: 通路的长度
\text{通路 }v_0e_1v_1e_2\cdots e_kv_k\text{ 的长度为 }k\text{（边数）}
```

```example
title: 判断连通性
step: 图 $G$ 的顶点为 $a,b,c,d$，边为 $ab,bc,cd$
step: 从 $a$ 可到 $b$，再到 $c$，再到 $d$
step: 任意两点之间都有通路
answer: $G$ 是连通图；它是一条长度为 3 的路径
```

## 三、图的矩阵表示

```defs
定义 | 邻接矩阵 | $A_{ij}=1$ 表示顶点 $i$ 与 $j$ 相邻，否则为 $0$
定义 | 关联矩阵 | 行对应顶点，列对应边，记录顶点是否与边关联
注意 | 有向图 | 邻接矩阵不一定对称，行表示出边，列表示入边
```

```math
label: 邻接矩阵与通路
(A^k)_{ij}\text{ 等于从 }i\text{ 到 }j\text{ 长度为 }k\text{ 的通路条数}
```

> [!CAUTION] 简单图里不能有自环
> 自环是连接顶点自身的边，会让度数计算多出 2。题目若说明是简单图，就不要假设存在自环或重边。

## 四、握手定理与度序列

图论里几乎所有计数都从一条定理出发：

```math
label: 握手定理
\sum_{v\in V}\deg(v)=2|E|
```

推论：**奇度顶点的个数一定是偶数**。这条推论常用来证明「某种图不存在」。

```math
label: 欧拉与哈密顿的充分条件
\text{欧拉回路}\iff\text{连通且所有顶点度数为偶};\qquad
\text{哈密顿}\Leftarrow\text{完全图 }K_n\ (n\ge3)
```

```example
title: 用度序列判断图不存在
step: 候选度序列 $(3,3,3,1)$
step: 奇度顶点有 4 个，是偶数，握手定理不违背
step: 但最大度为 3 的顶点要与其余三点相连，第四个点度为 1 只能连一个
step: 尝试作图发现矛盾（可用 Havel–Hakimi 判定）
answer: 该序列不可图
```

> [!TIP] 判断可图性的实用算法
> Havel–Hakimi：每次取最大度 $d$，把它与后面 $d$ 个最大度各减 1，若出现负数则不可图。手算小规模图非常快。

- 树是「连通且无回路」的图，等价于 $|E|=|V|-1$ 且连通。
- 平面图满足欧拉公式 $|V|-|E|+|F|=2$。

**从握手定理能直接推出好几个结论，都不用计算。**

```example
title: 三个"一眼结论"
step: 【奇度点成双】度数和是偶数，偶度点贡献偶数，所以奇度点必须偶数个
step: 【六人party】6 个人里必有 3 个互相认识或 3 个互相不认识（Ramsey 数 R(3,3)=6）
step: 　 取一人，与其余 5 人之间 5 条关系，鸽巢原理保证至少 3 条同色
step: 　 若那 3 人里有一对同色，连上这人就成三角形；若没有，那 3 人互为另一色
answer: 第二条只用了鸽巢和分类讨论，一条边都不用画
```

**几个基本量的关系，画图前先算一遍能省很多事：**

| 量 | 式子 | 用途 |
| --- | --- | --- |
| 度数和 | $\sum\deg = 2\lvert E\rvert$ | 验算边数 |
| 树 | $\lvert E\rvert=\lvert V\rvert-1$ | 判断是不是树 |
| 连通图 | $\lvert E\rvert\ge\lvert V\rvert-1$ | 边太少必不连通 |
| 简单图上限 | $\lvert E\rvert\le\dfrac{n(n-1)}{2}$ | 边太多必有重边 |
| 平面图 | $\lvert V\rvert-\lvert E\rvert+\lvert F\rvert=2$ | 欧拉公式 |

```example
title: 用欧拉公式证明 K₅ 不是平面图
step: $K_5$ 有 $V=5$，$E=10$
step: 简单平面图每个面至少由 3 条边围成，每条边被两个面共用，故 $2E\ge 3F$
step: 代入欧拉公式：$F=2-V+E=2-5+10=7$
step: 检查 $2\times10=20\ge 3\times7=21$ 不成立
answer: 矛盾，所以 $K_5$ 画不成平面图——这是"证明做不到"的标准套路
```

**整条论证里没有尝试任何一种画法**，而是找了一个所有平面图都必须满足的不等式，再说明 $K_5$ 违反它。**这就是不变量法。**

## 五、自测清单

- [ ] 能用握手定理说明「奇度顶点个数为偶数」并用于反证
- [ ] 能用 Havel–Hakimi 判断一个度序列是否可图
- [ ] 能说出树的三条等价刻画

```quiz
choice | 6 个顶点每个度数为 3 的简单图，边数为 | 6 ;; 9 ;; 18 ;; 12 | B | 度数之和 $18=2\|E\|$，故边数为 9。
blank | 图中所有顶点度数之和等于边数的几倍 | 2 ;; 两倍 ;; two | 握手定理。
self | 说明无向图连通与有向图强连通的区别 | 无向图只要求两点间存在通路；有向图要求两点互相可达 | 强连通条件更强。
```
