---
level: 核心
summary: 二元关系、关系的性质、等价关系与偏序关系，以及函数作为特殊关系。
tags: [关系, 等价关系, 偏序]
---

# 关系与函数

> [!ABSTRACT]
> - 二元关系是笛卡尔积的子集，用来描述「元素之间有什么联系」。
> - 五个性质：自反、反自反、对称、反对称、传递。
> - 等价关系给出划分，偏序关系给出排序结构。

## 一、二元关系

```defs
定义 | 二元关系 | $A\times B$ 的任意子集 $R$，若 $(a,b)\in R$ 记作 $aRb$
定义 | 定义域 | 关系中有元素作为第一分量的那些元素
定义 | 值域 | 关系中有元素作为第二分量的那些元素
注意 | 表示方法 | 可用有序对集合、关系矩阵或关系图表示
```

```math
label: 关系的记号
R\subseteq A\times B,\qquad (a,b)\in R\ \text{记作}\ aRb
```

```example
title: 判断关系的性质
step: 在集合 $\{1,2,3\}$ 上定义 $R=\{(1,1),(2,2),(3,3),(1,2),(2,1)\}$
step: 每个元素都与自己有关，自反
step: 若 $(a,b)\in R$ 则 $(b,a)\in R$，对称
step: $(1,2)$ 与 $(2,1)$ 都在 R 中，但 $(1,1)$ 也在，传递性需逐对检查；此处满足
answer: $R$ 是自反、对称、传递的等价关系
```

## 二、五种性质

```defs
性质 | 自反 | 对所有 $a$，$(a,a)\in R$
性质 | 反自反 | 对所有 $a$，$(a,a)\notin R$
性质 | 对称 | $(a,b)\in R\Rightarrow(b,a)\in R$
性质 | 反对称 | $(a,b)\in R$ 且 $(b,a)\in R\Rightarrow a=b$
性质 | 传递 | $(a,b)\in R$ 且 $(b,c)\in R\Rightarrow(a,c)\in R$
```

```math
label: 关系矩阵上的判断
\text{自反}\Leftrightarrow\text{主对角线全为 }1;\qquad \text{对称}\Leftrightarrow M=M^T
```

> [!TIP] 反对称不是「不对称」
> 反对称允许 $a=b$ 时的双向关系。恒等关系既是自反、对称，也是反对称。别把「反对称」理解成「一定没有反向边」。

## 三、等价关系与函数

```defs
定义 | 等价关系 | 同时满足自反、对称、传递的关系
定义 | 等价类 | 与元素 $a$ 等价的所有元素构成 $[a]$
定义 | 划分 | 等价类把集合分成互不相交的若干块
定义 | 函数 | 单值关系：每个定义域元素恰好对应一个值域元素
```

```math
label: 模 3 同余的等价类
[0]=\{\ldots,-3,0,3,\ldots\},\quad [1]=\{\ldots,-2,1,4,\ldots\}
```

```example
title: 判断整除关系是否为等价关系
step: 在正整数集上定义 $aRb$ 当且仅当 $a\mid b$
step: 自反成立：$a\mid a$
step: 传递成立：$a\mid b$ 且 $b\mid c$ 则 $a\mid c$
step: 对称不成立：$2\mid4$ 但 $4\nmid2$
answer: 不是等价关系，是自反且传递的偏序关系
```

## 四、等价关系与划分是一回事

关系 $R$ 的三条性质决定它的用途：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454.5 316.27" width="454.5" height="316.27" style="max-width:454.5px"><g transform="translate(-24,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">等价关系与划分是同一件事的两种说法</text></g>
<g transform="translate(-24,7.05)"><rect x="44" y="52" width="220" height="192" rx="14" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="154" y="44" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">集合 S = {0,1,…,8}</text></g>
<g transform="translate(-24,7.05)"><rect x="62" y="60" width="186" height="40" rx="10" fill="var(--accent)" opacity="0.12" stroke="var(--accent)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><text x="155" y="85" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">[0] = {0,3,6}</text></g>
<g transform="translate(-24,7.05)"><rect x="62" y="120" width="186" height="40" rx="10" fill="var(--teal)" opacity="0.12" stroke="var(--teal)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><text x="155" y="145" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">[1] = {1,4,7}</text></g>
<g transform="translate(-24,7.05)"><rect x="62" y="180" width="186" height="40" rx="10" fill="var(--amber)" opacity="0.12" stroke="var(--amber)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><text x="155" y="205" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">[2] = {2,5,8}</text></g>
<g transform="translate(-24,7.05)"><text x="154" y="268" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">模 3 同余的三个等价类</text></g>
<g transform="translate(-24,7.05)"><text x="400" y="72" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">三条性质各对应一件事</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="106" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">自反 a~a</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="126" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">每个元素都在自己的类里</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="158" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">对称 a~b⇒b~a</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="178" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">同类关系不分先后</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="210" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">传递 a~b,b~c⇒a~c</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="230" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">类不会"串门"，所以互不相交</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">缺任何一条，"类"就会重叠或漏掉元素，不再是划分</text></g></svg>
```

```defs
自反 | $\forall x,\ (x,x)\in R$ | 等价关系、偏序都要
对称 | $(x,y)\in R\Rightarrow(y,x)\in R$ | 等价关系需要
传递 | $(x,y),(y,z)\in R\Rightarrow(x,z)\in R$ | 等价关系、偏序都要
反对称 | $(x,y),(y,x)\in R\Rightarrow x=y$ | 偏序需要
```

**等价关系 ⟺ 划分**：每个等价关系把集合分成互不相交的等价类，反过来每个划分也定义一个等价关系。这是离散数学里最漂亮的一一对应。

```math
label: 关系的复合与闭包
(S\circ R)=\{(x,z):\exists y,\ (x,y)\in R\wedge(y,z)\in S\};\qquad
R^{+}=\bigcup_{k\ge1}R^k\quad\text{（传递闭包）}
```

```example
title: 模 3 同余是一个等价关系
step: 自反：$a\equiv a$；对称：$a\equiv b\Rightarrow b\equiv a$
step: 传递：$a\equiv b,b\equiv c\Rightarrow a\equiv c$
step: 等价类为 $\{0\},\{1\},\{2\}$ 三个划分块
answer: 三个等价类正好把整数集划分开
```

- 判断关系性质：在关系矩阵上看对角线与对称性，在关系图上看自环与双向边。
- 传递闭包用 Warshall 算法（$R$ 的矩阵反复「或」上自身平方）最稳。

**三条性质缺一条会怎样，各举一例。**

| 关系 | 自反 | 对称 | 传递 | 能分类吗 |
| --- | --- | --- | --- | --- |
| 「模 3 同余」 | ✓ | ✓ | ✓ | **能**，分成 3 类 |
| 「相差不超过 1」 | ✓ | ✓ | ✗ | 不能，类会互相重叠 |
| 「小于」 | ✗ | ✗ | ✓ | 不能 |
| 「是……的朋友」 | ✓ | ✓ | ✗ | 不能，朋友的朋友不一定是朋友 |

```example
title: 传递性断了会发生什么
step: 取关系「$\lvert a-b\rvert\le 1$」，在 $\lbrace 1,2,3\rbrace$ 上
step: $1\sim 2$，$2\sim 3$，但 $1\not\sim 3$
step: 若硬要分类：1 的"类"是 $\lbrace1,2\rbrace$，2 的"类"是 $\lbrace1,2,3\rbrace$
step: 两个类不相等也不互斥 → 不是划分
answer: 传递性正是保证「类要么相同要么不交」的那一条
```

**等价关系 ↔ 划分的对应是一一的**，这是离散里最常用的结构性结论之一。它的实际用处是：**想对一堆对象分类时，先检查你定义的"相似"是不是等价关系。** 不是的话，分类就会出现歧义。

**几个常见的等价关系，以及它们的商集：**

```text
整数模 n 同余        → Z/nZ，n 个剩余类，是密码学的基础
向量相差一个子空间    → 商空间，线代里的 V/W
图的同构             → 同构类，图论计数的对象
进程状态的双模拟      → 行为等价，验证里用来化简状态空间
```

**最后一行是个实用例子**：模型检查时状态空间可能上亿，但很多状态"行为上无法区分"。按双模拟等价把它们合并成一个，状态数常常能降几个数量级——**而这个合并之所以安全，正是因为双模拟是等价关系，商集良定义。**

## 五、自测清单

- [ ] 能判断一个关系的自反、对称、传递、反对称四条性质
- [ ] 能说明「等价关系」与「集合的划分」为什么一一对应
- [ ] 能用模 $n$ 同余的例子写出等价类

```quiz
choice | 等价关系必须同时满足 | 自反、对称、传递 ;; 自反、反对称、传递 ;; 对称、传递 ;; 自反、对称 | A | 三个条件缺一不可。
blank | 函数是一种特殊的关系，要求每个定义域元素对应几个值 | 恰好一个 ;; 唯一一个 | 单值性是函数的关键。
self | 说明等价类为什么会形成划分 | 等价类之间要么完全相同要么互不相交，且并集是全集 | 这是等价关系的基本定理。
```
