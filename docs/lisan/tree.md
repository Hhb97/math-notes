---
level: 核心
summary: 树的定义与性质、生成树、最小生成树，以及欧拉图与哈密顿图的判别。
tags: [树, 生成树, 欧拉图]
---

# 树与生成树

> [!ABSTRACT]
> - 树是连通且无回路的无向图，边数 = 顶点数 − 1。
> - 生成树保留连通性又去掉所有回路，最小生成树让总权值最小。
> - 欧拉图看能否一笔画，哈密顿图看能否走过每个顶点一次。

## 一、树的定义与性质

```defs
定义 | 树 | 连通且不含回路的无向图
定义 | 叶子 | 度数为 1 的顶点
定理 | 树的等价刻画 | 连通、无回路、边数 $=n-1$、任意两点间路径唯一，四者互相等价
注意 | 非空树至少有两个叶子
```

```math
label: 树的基本计数
|E|=|V|-1,\qquad \sum_{v\in V}d(v)=2(|V|-1)
```

```example
title: 判断一个图是不是树
step: 图有 5 个顶点、4 条边，且连通
step: 边数满足 $4=5-1$
step: 检查是否存在回路：没有
answer: 该图是树
```

> [!TIP] 树的四个等价条件超好用
> 题目给出其中任意两个，常常就能推出其余的。例如「连通 + 边数 $n-1$」已经足以判定是树。

## 二、生成树与最小生成树

```defs
定义 | 生成树 | 包含原图全部顶点、且是树的子图
定义 | 最小生成树 | 带权连通图中，边权总和最小的生成树
方法 | Kruskal 算法 | 按权值从小到大选边，不成环就加入，直到有 $n-1$ 条边
方法 | Prim 算法 | 从某顶点出发，每次选连接已选与未选顶点的最小边
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 427 362.27" width="427" height="362.27" style="max-width:427px"><g transform="translate(-60,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">同一棵树，三种遍历访问顺序不同</text></g>
<g transform="translate(-60,7.05)"><line x1="300" y1="76" x2="210" y2="112" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-60,7.05)"><line x1="300" y1="76" x2="390" y2="112" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-60,7.05)"><line x1="210" y1="144" x2="160" y2="180" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-60,7.05)"><line x1="210" y1="144" x2="260" y2="180" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-60,7.05)"><line x1="390" y1="144" x2="440" y2="180" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-60,7.05)"><circle cx="300" cy="60" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="300" y="65" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-60,7.05)"><circle cx="210" cy="128" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="210" y="133" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-60,7.05)"><circle cx="390" cy="128" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="390" y="133" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">C</text></g>
<g transform="translate(-60,7.05)"><circle cx="160" cy="196" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="160" y="201" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">D</text></g>
<g transform="translate(-60,7.05)"><circle cx="260" cy="196" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="260" y="201" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">E</text></g>
<g transform="translate(-60,7.05)"><circle cx="440" cy="196" r="16" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-60,7.05)"><text x="440" y="201" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">F</text></g>
<g transform="translate(-60,7.05)"><text x="76" y="238" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">前序（根左右）</text></g>
<g transform="translate(-60,7.05)"><text x="228" y="238" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">A B D E C F</text></g>
<g transform="translate(-60,7.05)"><text x="350" y="238" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">复制一棵树</text></g>
<g transform="translate(-60,7.05)"><text x="76" y="264" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">中序（左根右）</text></g>
<g transform="translate(-60,7.05)"><text x="228" y="264" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">D B E A C F</text></g>
<g transform="translate(-60,7.05)"><text x="350" y="264" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">二叉搜索树得到有序序列</text></g>
<g transform="translate(-60,7.05)"><text x="76" y="290" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">后序（左右根）</text></g>
<g transform="translate(-60,7.05)"><text x="228" y="290" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">D E B F C A</text></g>
<g transform="translate(-60,7.05)"><text x="350" y="290" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">释放内存、算表达式值</text></g>
<g transform="translate(-60,7.05)"><text x="300" y="336" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">三者只差「根在什么时候访问」，左右子树的先后始终不变</text></g></svg>
```

```math
label: 生成树的规模
\text{任何生成树都有 }n-1\text{ 条边（}n\text{ 为顶点数）}
```

```example
title: 用 Kruskal 算法求最小生成树
step: 顶点 $a,b,c,d$，边权值 $ab=1$，$bc=2$，$cd=3$，$ac=5$
step: 按权值排序：$ab,bc,cd,ac$
step: 依次选 $ab$、$bc$、$cd$，已有 3 条边即 $n-1$ 条，停止
step: $ac$ 会成环，不选
answer: 最小生成树为 $\{ab,bc,cd\}$，总权值 $6$
```

## 三、欧拉图与哈密顿图

```defs
定义 | 欧拉回路 | 经过每条边恰好一次并回到起点的回路
定义 | 欧拉图 | 含欧拉回路的连通图
定理 | 欧拉判别 | 无向连通图是欧拉图当且仅当所有顶点度数为偶数
定义 | 哈密顿回路 | 经过每个顶点恰好一次并回到起点的回路
注意 | 两者区别 | 欧拉管「边」，哈密顿管「点」
```

```math
label: 欧拉通路的条件
\text{恰有两个奇数度顶点}\Rightarrow\text{存在欧拉通路但无欧拉回路}
```

> [!CAUTION] 哈密顿图没有简单的充要条件
> 欧拉图有漂亮的度数判别法，哈密顿图没有同等简单的判别。考试里通常要用定义、构造或必要条件（如去掉任意 $k$ 个顶点后连通分支数不超过 $k$）。

## 四、生成树与最优选择

树是最「省」的连通图：$n$ 个顶点只需 $n-1$ 条边，且任意两点间路径唯一。

```math
label: 树的等价刻画
T\text{ 是树}\iff T\text{ 连通且 }|E|=|V|-1\iff T\text{ 无回路且连通}\iff \text{任意两点间路径唯一}
```

求最小生成树有两个贪心算法，都基于同一条「割性质」：**跨越任意割的最小边一定属于某棵最小生成树**。

| 算法 | 策略 | 复杂度（朴素实现） |
| --- | --- | --- |
| Kruskal | 按边权排序，不成环就加入 | $O(E\log E)$ |
| Prim | 从一个点出发，每次选连接树内外的最近点 | $O(V^2)$ |

```example
title: 哈夫曼编码的思想
step: 每次取频率最小的两个结点合并，新结点频率为两者之和
step: 重复直到只剩一个根
step: 左枝记 0、右枝记 1，得到前缀码
answer: 频率高的字符码短，平均码长最小
```

> [!TIP] 二叉树的三条计数公式
> 叶子数 $n_0$ 与度为 2 的结点数 $n_2$ 满足 $n_0=n_2+1$；高度为 $h$ 的二叉树至多 $2^h-1$ 个结点。

- 判断是否为树：连通 + 边数 = 顶点数 − 1，两条都查。
- 生成树计数可用矩阵树定理（拉普拉斯矩阵的任一余子式）。

**树的三个等价定义，用哪个取决于你手上有什么。**

| 定义 | 验证代价 | 什么时候用 |
| --- | --- | --- |
| 连通且无环 | 要跑一次搜索 | 定义本身 |
| 连通且 $\lvert E\rvert=\lvert V\rvert-1$ | **数一下就行** | 最省事 |
| 任意两点间有唯一路径 | 概念性 | 用来推性质 |

```example
title: 用边数快速排除
step: 一个图有 10 个顶点、12 条边，问它是不是树
step: 树要求 $E=V-1=9$，现在有 12 条
step: 多了 3 条 → 至少有 3 个独立的环
answer: 不是树。连搜索都不用跑，数边就够了
```

**生成树的两个经典算法，适用场景不同：**

```text
Kruskal：按边权从小到大加，不成环就要    → 边稀疏时快，O(E log E)
Prim：  从一个点开始，每次加最近的点    → 边稠密时快，O(V²) 或 O(E + V log V)
```

**两者都是贪心，而且都正确**——这在算法里不常见。原因是最小生成树有**割性质**：任何一个割里权最小的边一定在某棵最小生成树中。两个算法都在反复利用这一条，只是选割的方式不同。

```example
title: 一个边权相同就会出问题的误解
step: 若所有边权互不相同，最小生成树**唯一**
step: 若有相同权值，可能有多棵最小生成树，但总权重一样
step: 所以两个算法在有重复权值时可能给出不同的树
answer: 结果不同不是 bug——题目若要求"输出最小生成树"，任何一棵都对
```

**树在计算机里为什么无处不在？** 因为 $E=V-1$ 意味着**结构最省**：用最少的边保持连通。文件系统、DOM、语法树、索引（B 树）、决策树，都在利用这同一个性质——**加一条边就有环，减一条边就断开，树正好卡在这个临界点上。**

## 五、自测清单

- [ ] 能说出树的至少三条等价刻画
- [ ] 能分别用 Kruskal 和 Prim 手算同一张图的最小生成树
- [ ] 能用 $n_0=n_2+1$ 解二叉树结点计数题

```quiz
choice | 有 $n$ 个顶点的树有多少条边 | $n$ ;; $n-1$ ;; $n+1$ ;; $2n$ | B | 树的边数等于顶点数减一。
blank | 无向连通图是欧拉图的充要条件是所有顶点度数为 | 偶数 ;; even | 度数全为偶数才能一笔画回到起点。
self | 说出欧拉回路与哈密顿回路的区别 | 欧拉回路经过每条边恰好一次，哈密顿回路经过每个顶点恰好一次 | 「欧拉管边，哈密顿管点」。
```
