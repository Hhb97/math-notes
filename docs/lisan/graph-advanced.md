---
level: 进阶
summary: 邻接矩阵的幂与通路计数、可达矩阵、最短路算法与图的连通度。
tags: [图论, 最短路, 矩阵]
---

# 图的矩阵、连通性与最短路

> [!ABSTRACT]
> - 邻接矩阵的 $k$ 次幂给出长度为 $k$ 的通路条数。
> - 可达矩阵回答「能不能到」，布尔运算即可。
> - 最短路问题用 Dijkstra 或 Floyd，按规模选择。

## 一、邻接矩阵的用途

```defs
定义 | 邻接矩阵 | $A_{ij}=1$ 表示顶点 $i$ 到 $j$ 有边
定理 | 通路计数 | $(A^k)_{ij}$ 等于从 $i$ 到 $j$ 长度为 $k$ 的通路条数
定义 | 可达矩阵 | $P_{ij}=1$ 表示从 $i$ 能到 $j$
注意 | 有向图 | 邻接矩阵一般不对称，行表示出边、列表示入边
```

```math
label: 邻接矩阵的幂
(A^2)_{ij}=\sum_k A_{ik}A_{kj}\quad\text{（长度为 2 的通路数）}
```

```example
title: 用矩阵数通路
step: 图 $1\to2$，$2\to3$，邻接矩阵中 $A_{12}=1$，$A_{23}=1$
step: $(A^2)_{13}=A_{12}A_{21}+A_{12}A_{23}+\cdots=1$
step: 说明从 1 到 3 有一条长度为 2 的通路
answer: $(A^2)_{13}=1$
```

## 二、连通性进阶

```defs
定义 | 点连通度 | 使图不连通所需删除的最少顶点数
定义 | 边连通度 | 使图不连通所需删除的最少边数
定义 | 强连通分量 | 有向图中互相可达的极大子图
注意 | 割点 | 删除后增加连通分支数的顶点
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 452 262.22" width="452" height="262.22" style="max-width:452px"><g transform="translate(-3,-15)"><line x1="34" y1="120" x2="154" y2="46" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="83" y="71" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="94" y="84" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">4</text></g>
<g transform="translate(-3,-15)"><line x1="34" y1="120" x2="154" y2="194" stroke="var(--border)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="83" y="145" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="94" y="158" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">8</text></g>
<g transform="translate(-3,-15)"><line x1="154" y1="46" x2="154" y2="194" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="143" y="108" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="154" y="121" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">1</text></g>
<g transform="translate(-3,-15)"><line x1="154" y1="46" x2="300" y2="96" stroke="var(--border)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="216" y="59" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="227" y="72" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">5</text></g>
<g transform="translate(-3,-15)"><line x1="154" y1="194" x2="300" y2="96" stroke="var(--border)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="216" y="133" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="227" y="146" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">8</text></g>
<g transform="translate(-3,-15)"><line x1="154" y1="194" x2="300" y2="196" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="216" y="183" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="227" y="196" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">7</text></g>
<g transform="translate(-3,-15)"><line x1="300" y1="96" x2="300" y2="196" stroke="var(--border)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="289" y="134" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="300" y="147" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">2</text></g>
<g transform="translate(-3,-15)"><line x1="300" y1="96" x2="424" y2="120" stroke="var(--border)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="351" y="96" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="362" y="109" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">9</text></g>
<g transform="translate(-3,-15)"><line x1="300" y1="196" x2="424" y2="120" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-3,-15)"><rect x="351" y="146" width="22" height="17" rx="5" fill="var(--surface)" stroke="none"/></g>
<g transform="translate(-3,-15)"><text x="362" y="159" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">3</text></g>
<g transform="translate(-3,-15)"><circle cx="34" cy="120" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="34" y="124.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-3,-15)"><circle cx="154" cy="46" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="154" y="50.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-3,-15)"><circle cx="154" cy="194" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="154" y="198.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">C</text></g>
<g transform="translate(-3,-15)"><circle cx="300" cy="96" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="300" y="100.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">D</text></g>
<g transform="translate(-3,-15)"><circle cx="300" cy="196" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="300" y="200.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">E</text></g>
<g transform="translate(-3,-15)"><circle cx="424" cy="120" r="14" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-3,-15)"><text x="424" y="124.5" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">F</text></g>
<g transform="translate(-3,-15)"><text x="34" y="258" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">最短路径 A→B→C→E→F，长度 4+1+7+3=15；绕经 D 至少要 18</text></g></svg>
```








```math
label: 连通度的基本不等式
\kappa(G)\le\lambda(G)\le\delta(G)
```

```example
title: 找割点
step: 路径图 $1-2-3-4$
step: 删除顶点 2 后，图分成 $\{1\}$ 与 $\{3,4\}$
answer: 顶点 2 是割点，同理 3 也是
```

## 三、最短路

```defs
方法 | Dijkstra | 非负权图，从起点逐步确定最短距离，适合单源问题
方法 | Floyd | 动态规划，求任意两点间最短路，适合小规模稠密图
注意 | 负权边 | 有负权时 Dijkstra 失效，需改用 Bellman-Ford
```

```math
label: Floyd 的递推
d_{ij}^{(k)}=\min\big(d_{ij}^{(k-1)},\ d_{ik}^{(k-1)}+d_{kj}^{(k-1)}\big)
```

```example
title: Dijkstra 的基本步骤
step: 起点距离设为 0，其余设为无穷大
step: 每次选当前距离最小的未确定顶点
step: 用它更新邻居的距离
answer: 重复到所有顶点确定，得到单源最短路
```

> [!CAUTION] 邻接矩阵幂数的是「通路」不是「简单路径」
> $(A^k)_{ij}$ 允许重复顶点和边。若要数简单路径，不能直接用矩阵幂。


## 四、用矩阵算图的问题

邻接矩阵 $A$ 把图变成代数对象，很多问题直接变成矩阵运算：

```math
label: 三条矩阵刻画
(A^k)_{ij}=\text{从 }i\text{ 到 }j\text{ 长度恰为 }k\text{ 的路径数};\qquad
\text{连通}\iff (A+A^2+\cdots+A^{n-1})_{ij}>0;\qquad
\text{无向图 }A\text{ 对称}
```

最短路两个算法各有主场：

| 算法 | 适用 | 复杂度 |
| --- | --- | --- |
| Dijkstra | 单源、非负权 | $O(E\log V)$ |
| Floyd | 全源、可有负权（无负环） | $O(V^3)$ |

```example
title: Floyd 的核心一行
step: 对每个中转点 $k$，对每对 $(i,j)$
step: 若 $d[i][k]+d[k][j]<d[i][j]$，则更新
step: 三重循环，$k$ 必须在最外层
answer: 结束后 $d[i][j]$ 即最短距离
```

> [!CAUTION] Dijkstra 不能处理负权
> 负权边会让「已经确定的最短路」被后来的路径推翻。有负权就用 Bellman–Ford（$O(VE)$）或 Floyd。

- 路径计数用 $A^k$；连通性用可达矩阵（Warshall）。
- 判断二分图：二着色，或看是否存在奇长度回路。


## 五、自测清单

- [ ] 能用 $A^k$ 的元素解释「长度恰为 k 的路径数」
- [ ] 能说明为什么 Floyd 的 $k$ 循环必须在最外层
- [ ] 能解释 Dijkstra 为什么不能处理负权边

```quiz
choice | $(A^3)_{ij}$ 表示 | 长度为 3 的通路条数 ;; 距离为 3 ;; 三点连通 ;; 度数 | A | 邻接矩阵幂的元素给出对应长度的通路条数。
blank | Dijkstra 算法要求边权 | 非负 ;; 大于等于零 | 有负权时该算法不正确。
self | 说出割点与桥的区别 | 割点是删除后图不连通的顶点，桥是删除后图不连通的边 | 一个对应点，一个对应边。
```
