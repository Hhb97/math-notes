---
level: 进阶
summary: 二分图匹配的增广路思想与网络流的最大流最小割定理。
tags: [二分图, 网络流, 进阶]
---

# 二分图匹配与网络流

> [!ABSTRACT]
> - 二分图匹配把「配对问题」变成图论问题。
> - 增广路是匹配算法的核心：找到它能让匹配数加一。
> - 最大流最小割定理把流的上界与割的下界连接起来。

## 一、二分图与匹配

```defs
定义 | 二分图 | 顶点可分为两部分，边只在不同部分之间
定义 | 匹配 | 若干条互不共端点的边
定义 | 最大匹配 | 边数最多的匹配
定义 | 完美匹配 | 覆盖所有顶点的匹配
注意 | 判定 | 二分图当且仅当不存在奇圈
```

```math
label: Hall 定理（存在覆盖一侧的匹配）
\forall S\subseteq X,\ |N(S)|\ge|S|
```

```example
title: 用 Hall 定理判断匹配存在
step: 左侧三个学生，右侧三个项目
step: 学生 A、B 都只愿意做项目 1
step: 取 $S=\{A,B\}$，邻居集合 $N(S)=\{1\}$，大小为 1 小于 2
answer: 不满足 Hall 条件，不存在覆盖所有学生的匹配
```

## 二、增广路

```defs
定义 | 交错路 | 边在匹配与非匹配之间交替出现的路径
定义 | 增广路 | 起点终点都是未匹配顶点的交错路
定理 | Berge 定理 | 匹配最大当且仅当不存在增广路
方法 | 匈牙利算法 | 反复寻找增广路并翻转路径上的匹配状态
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 518 344.27" width="518" height="344.27" style="max-width:518px"><g transform="translate(-36,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">最大流 = 最小割：瓶颈在哪，上限就在哪</text></g>
<g transform="translate(-36,7.05)"><line x1="70" y1="140" x2="204.6" y2="74.62" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 210 72 L 204.61 77.92 L 202.02 72.58 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="140" y="99" font-size="11" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">10</text></g>
<g transform="translate(-36,7.05)"><line x1="70" y1="140" x2="204.6" y2="205.38" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 210 208 L 202.02 207.42 L 204.61 202.08 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="140" y="167" font-size="11" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">8</text></g>
<g transform="translate(-36,7.05)"><line x1="210" y1="72" x2="374" y2="72" stroke="var(--amber)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 380 72 L 372.57 74.97 L 372.57 69.03 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="295" y="65" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">6</text></g>
<g transform="translate(-36,7.05)"><line x1="210" y1="72" x2="375.31" y2="204.25" stroke="var(--amber)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 380 208 L 372.34 205.68 L 376.05 201.04 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="295" y="133" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">4</text></g>
<g transform="translate(-36,7.05)"><line x1="210" y1="208" x2="374" y2="208" stroke="var(--amber)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 380 208 L 372.57 210.97 L 372.57 205.03 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="295" y="201" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">9</text></g>
<g transform="translate(-36,7.05)"><line x1="380" y1="72" x2="514.6" y2="137.38" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 520 140 L 512.02 139.42 L 514.61 134.08 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="450" y="99" font-size="11" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">7</text></g>
<g transform="translate(-36,7.05)"><line x1="380" y1="208" x2="514.6" y2="142.62" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 520 140 L 514.61 145.92 L 512.02 140.58 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="450" y="167" font-size="11" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">5</text></g>
<g transform="translate(-36,7.05)"><circle cx="70" cy="140" r="17" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="70" y="145" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">s</text></g>
<g transform="translate(-36,7.05)"><circle cx="210" cy="72" r="17" fill="var(--bg)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="210" y="77" font-size="12.5" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">a</text></g>
<g transform="translate(-36,7.05)"><circle cx="210" cy="208" r="17" fill="var(--bg)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="210" y="213" font-size="12.5" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">b</text></g>
<g transform="translate(-36,7.05)"><circle cx="380" cy="72" r="17" fill="var(--bg)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="380" y="77" font-size="12.5" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">c</text></g>
<g transform="translate(-36,7.05)"><circle cx="380" cy="208" r="17" fill="var(--bg)" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="380" y="213" font-size="12.5" fill="var(--border-strong)" stroke="none" text-anchor="middle" font-weight="600">d</text></g>
<g transform="translate(-36,7.05)"><circle cx="520" cy="140" r="17" fill="var(--bg)" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-36,7.05)"><text x="520" y="145" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">t</text></g>
<g transform="translate(-36,7.05)"><line x1="290" y1="36" x2="290" y2="248" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="7 5"/></g>
<g transform="translate(-36,7.05)"><text x="290" y="266" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">一条割：容量 6+4+9 = 19</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="296" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">但出口侧更紧：c→t 与 d→t 合计 7+5 = 12，这才是最小割</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="318" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">所以最大流是 12——找瓶颈比一条条增广路地试快得多</text></g></svg>
```

```math
label: 增广路的效果
\text{找到增广路}\ \Rightarrow\ \text{匹配数增加 1}
```

```example
title: 增广路如何增加匹配
step: 已有匹配边 $\{a_1-b_1\}$
step: 找到路径 $a_2-b_1-a_1-b_2$，两端 $a_2,b_2$ 未匹配
step: 翻转：去掉 $b_1-a_1$，加入 $a_2-b_1$ 与 $a_1-b_2$
answer: 匹配边从 1 条变成 2 条
```

## 三、网络流

```defs
定义 | 流网络 | 有向图，每条边有容量，含源点与汇点
定义 | 可行流 | 满足容量限制与流量守恒的流
定义 | 割 | 把顶点分成含源和含汇两部分的划分
定理 | 最大流最小割 | 最大流值等于最小割容量
```

```math
label: 流量守恒
\sum_{\text{入}}f(e)=\sum_{\text{出}}f(e)\quad\text{（除源汇外每个顶点）}
```

```example
title: 用割给出流的上界
step: 网络中有割，割边容量之和为 10
step: 任何流都必须穿过这个割
answer: 最大流不超过 10；若能构造流量为 10 的流，即为最大流
```

> [!TIP] 三个问题之间的转换
> 二分图匹配可以转成最大流问题：源点连左侧，左侧连右侧，右侧连汇点，容量都设为 1。最大流就是最大匹配。

## 四、匹配、覆盖与最大流

网络流的所有结论都围绕一对「对偶」量展开：

```math
label: 最大流最小割
\max\text{flow}=\min\text{cut}
```

这不是巧合：它是线性规划对偶定理在图上的特例。求最大流时，**残量网络里找不到增广路**就是最优的证明。

二分图匹配有两条必知结论：

- **Hall 定理**：存在饱和左部所有顶点的匹配 $\iff$ 对任意 $S\subseteq L$，有 $|N(S)|\ge|S|$。
- **König 定理**：二分图中最大匹配数 = 最小顶点覆盖数。

```example
title: 用 Hall 定理判断匹配不存在
step: 左部 $\{a,b,c\}$，右部 $\{1,2\}$
step: 取 $S=\{a,b,c\}$，$N(S)=\{1,2\}$，$|N(S)|=2<3$
step: Hall 条件不满足
answer: 不存在饱和左部的匹配
```

> [!TIP] 建模比算法重要
> 排队、调度、任务分配、网络带宽都能化成流网络。关键是找准「源、汇、容量」三样东西。

- 增广路算法：Ford–Fulkerson（可能慢）、Edmonds–Karp（BFS 找最短路，$O(VE^2)$）、Dinic。
- 最小割的容量等于最大流，割边就是瓶颈所在。

**最大流最小割定理把两个看似无关的问题绑在一起，而它的用处是把别的问题"翻译"成网络流。**

```example
title: 二分图最大匹配转成最大流
step: 左边 $n$ 个点、右边 $m$ 个点，原有的边容量设为 1
step: 加超级源 $s$ 连所有左点，容量 1；加超级汇 $t$，所有右点连 $t$，容量 1
step: 跑最大流，流值就是最大匹配数
step: 容量 1 保证了每个点最多被用一次——这正是匹配的定义
answer: 不用另写匹配算法，直接复用网络流
```

**这种"建模成流"的套路覆盖面很广：**

| 原问题 | 怎么建模 |
| --- | --- |
| 二分图最大匹配 | 上面这个 |
| 最小点覆盖 | König 定理：等于最大匹配 |
| 项目选择收益最大化 | 最小割 |
| 图像前景背景分割 | 最小割 |

**第三、四行的共同点是「必须二选一，选错有代价」**——这类问题几乎总能写成最小割。

**霍尔定理给了匹配存在性的一个判据：**

```text
二分图左侧每个子集 S 都满足 |N(S)| ≥ |S|  ⟺  存在覆盖左侧的完美匹配
```

**它的用法通常是反着来的**：要证明匹配**不存在**，只需找出一个 $S$ 使 $\lvert N(S)\rvert<\lvert S\rvert$。

```example
title: 用霍尔定理说明为什么配不上
step: 三个工人 A B C，A 和 B 都只会岗位 1，C 会岗位 1 和 2
step: 取 $S=\lbrace A,B\rbrace$，$N(S)=\lbrace 1\rbrace$
step: $\lvert N(S)\rvert=1<2=\lvert S\rvert$
answer: 不存在完美匹配，而且指出了瓶颈：A 和 B 抢同一个岗位
```

**找出违反霍尔条件的那个 $S$，等于直接给出了"哪里人手不够"的诊断**——这比只回答"配不上"有用得多。

## 五、自测清单

- [ ] 能写出 Hall 定理并用它判断匹配是否存在
- [ ] 能说明「最大流 = 最小割」为什么成立（残量网络视角）
- [ ] 能把一个任务分配问题建成流网络（定源、汇、容量）

```quiz
choice | Berge 定理说明匹配最大当且仅当 | 存在增广路 ;; 不存在增广路 ;; 图连通 ;; 所有点已匹配 | B | 没有增广路是最大匹配的充要条件。
blank | 最大流的值等于什么的最小容量 | 最小割 ;; min cut | 最大流最小割定理。
self | 说出 Hall 定理的直观含义 | 任意一组左侧顶点的邻居数不少于这组顶点数，否则无法一一配对 | 这是「资源是否够分配」的条件。
```
