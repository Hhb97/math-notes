---
level: 衔接
summary: 离散数学研究离散对象：命题、集合、关系、图与计数。这一页建立整体地图。
tags: [衔接, 学习方法, 离散]
---

# 离散数学在学什么：和连续数学有什么不同

> [!ABSTRACT]
> - 高数处理「连续变化」，离散数学处理「一个个分开的对象」。
> - 五个板块：逻辑、集合、关系、图论、计数与递推。
> - 这门课更像「数学版的编程思维训练」，重点是把话说精确。

## 一、从「连续」到「离散」

```defs
定义 | 离散对象 | 元素个数有限或可数，彼此分开，如整数、命题、图的顶点
定义 | 连续对象 | 可在区间内任意取值，如实数、函数曲线
注意 | 思维方式 | 离散数学更关注「是否存在」「有多少种」「能否构造」
```

```math
label: 两个世界的对比
\text{连续}:\ x\in\mathbb{R},\ \lim_{x\to x_0}f(x)\qquad
\text{离散}:\ n\in\mathbb{N},\ \sum_{i=1}^{n}a_i
```

```example
title: 一个离散问题的样子
step: 问题：有 $5$ 个人，两两握手一次，一共握多少次？
step: 不能直接套连续公式，要数「无序二元子集」的个数
step: 每人与其他 $4$ 人握手，共 $5\times4$ 次，但每次被数了两遍
answer: $\dfrac{5\times4}{2}=10$ 次
```

> [!TIP] 离散数学的三个高频问法
> **是否成立**（逻辑与证明）、**有多少种**（计数）、**怎么连**（图论）。看到题目先归类，方法就清楚了一半。

## 二、五块内容一览

```defs
定义 | 逻辑 | 研究命题真假与推理规则，是证明的语言
定义 | 集合 | 研究对象的汇总、运算与计数
定义 | 关系 | 描述元素之间的联系，函数是特殊的二元关系
定义 | 图论 | 用顶点和边建模网络、路径与连通性
定义 | 计数与递推 | 排列组合、容斥原理、递推关系
```

| 板块 | 核心问题 | 关键工具 |
| --- | --- | --- |
| 命题逻辑 | 这个推理对吗 | 真值表、等值演算 |
| 谓词逻辑 | 全称与存在怎么表达 | 量词、否定规则 |
| 集合与关系 | 元素之间有什么联系 | 笛卡尔积、等价关系 |
| 图论 | 能否到达、怎样最短 | 度数、通路、树 |
| 计数递推 | 一共有多少种 | 加法乘法原理、递推式 |

## 三、怎么学

1. **符号要写规范**：$\land,\lor,\neg,\forall,\exists$ 各有含义，别混用。
2. **证明要一步一步**：离散数学的证明通常是「按定义展开 + 逻辑连接」。
3. **画图很有用**：关系用有向图，图论用点线图，集合用文氏图。
4. **小题多练**：概念题靠辨析，计数题靠分类。

> [!NOTE] 和编程的关系
> 命题逻辑对应条件判断，关系对应数据结构，图对应网络与搜索，递推对应递归算法。有编程经验会学得更快，但没有也完全能学会。

## 四、离散数学的三种「口味」

与连续数学相比，离散数学关心的对象可以一个个数出来，因此它的方法论有三条主线：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 451 338.27" width="451" height="338.27" style="max-width:451px"><g transform="translate(-34,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">四块内容，都在回答「有限对象怎么数、怎么连、怎么证」</text></g>
<g transform="translate(-34,7.05)"><rect x="50" y="48" width="150" height="50" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-34,7.05)"><text x="125" y="77.38" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">逻辑与证明</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="70" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start">命题 · 量词 · 证明方法</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="88" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">回答「这句话对不对」</text></g>
<g transform="translate(-34,7.05)"><rect x="50" y="110" width="150" height="50" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-34,7.05)"><text x="125" y="139.38" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">集合与关系</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="132" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start">集合 · 关系 · 函数 · 等价类</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="150" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">回答「怎么把对象分组」</text></g>
<g transform="translate(-34,7.05)"><rect x="50" y="172" width="150" height="50" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-34,7.05)"><text x="125" y="201.38" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">图论与树</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="194" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start">连通 · 路径 · 匹配 · 流</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="212" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">回答「谁和谁连着」</text></g>
<g transform="translate(-34,7.05)"><rect x="50" y="234" width="150" height="50" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-34,7.05)"><text x="125" y="263.38" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">计数与递推</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="256" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start">排列组合 · 递推 · 生成函数</text></g>
<g transform="translate(-34,7.05)"><text x="214" y="274" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">回答「一共有多少个」</text></g>
<g transform="translate(-34,7.05)"><text x="300" y="312" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">它们之间互相调用：证明用到计数，计数用到递推，递推常画成图</text></g></svg>
```

```defs
构造 | 能不能造出来 | 存在性证明常给算法：构造图、构造编码、构造反例
归纳 | 从有限推无限 | 数学归纳法、递推关系、生成函数都是这条线
计数 | 有多少个 | 排列组合、容斥、鸽巢，回答「规模」问题
```

```math
label: 一个「离散的极限」：生成函数的收敛半径
\sum_{n\ge0}a_nx^n\ \text{在}\ |x|<R\ \text{内收敛},\quad
a_n\sim\frac{c}{\rho^n}\Rightarrow R=\rho
```

生成函数把计数问题变成幂级数问题，这是离散与连续之间最漂亮的一座桥：**用连续的工具解离散的问题**。

> [!TIP] 学离散的正确姿势
> 每学一个概念，都问自己三件事：怎么表示（集合/矩阵/图）？怎么算（递推/闭式）？怎么证（归纳/反证/构造）？

- 离散的「定理」往往有明确的算法含义，别只当公式背。
- 遇到「证明存在」的题，先想能不能构造，再想反证。

**「离散」到底和「连续」差在哪，看四个对照就清楚了。**

| | 连续（高数） | 离散 |
| --- | --- | --- |
| 基本操作 | 求极限、求导、积分 | 计数、枚举、归纳 |
| 「接近」有意义吗 | 有，$\varepsilon$-$\delta$ 的全部基础 | **没有**，相邻就是相邻 |
| 主要工具 | 逼近与估计 | 构造与反证 |
| 典型问句 | 「趋势如何」 | 「有多少种 / 能不能做到」 |

**第二行是根本差别。** 连续世界里可以说「$x$ 无限接近 2」，离散世界里整数 2 的邻居就是 1 和 3，没有中间地带。这让极限、导数这套语言整个用不上，也让**归纳法**成为离散里的主力——**因为自然数有「下一个」，而实数没有。**

```example
title: 同一个问题的两种问法
step: 【连续】$f(x)=x^2$ 在 $[0,1]$ 上的积分是多少 → $\dfrac13$，一个实数
step: 【离散】$1^2+2^2+\cdots+n^2$ 等于多少 → $\dfrac{n(n+1)(2n+1)}{6}$，一个公式
step: 两者有联系：$n\to\infty$ 时离散和除以 $n^3$ 趋于 $\dfrac13$
answer: 离散版给出的是**精确值**，连续版给出的是**渐近行为**——各有各的用处
```

**计算机专业为什么必修离散？** 因为计算机里一切都是离散的：

```text
数据结构   → 图、树、集合
算法分析   → 递推、计数、渐近阶
程序正确性 → 逻辑、归纳证明
数据库     → 关系（就是集合的子集）
编译原理   → 自动机、正则语言
密码学     → 数论、群
```

**六行里没有一行用得上导数**——这就是为什么离散数学是另一门课，而不是高数的一章。

## 五、自测清单

- [ ] 能说出离散数学「构造 / 归纳 / 计数」三条主线各解决什么问题
- [ ] 能解释生成函数为什么能把计数问题变成幂级数问题
- [ ] 遇到「证明存在」的题目时，能先尝试构造再考虑反证

```quiz
choice | 离散数学主要研究的对象是 | 连续函数 ;; 离散对象 ;; 极限 ;; 微分方程 | B | 离散数学处理整数、命题、图等分离的对象。
blank | 五个常见板块中，研究「能否到达」的是 | 图论 ;; graph theory | 图论用顶点和边描述连通性。
self | 说出离散数学与高等数学在研究对象上的区别 | 高数处理连续变化与极限，离散数学处理有限或可数的分离对象 | 用整数与实数作对比即可。
```
