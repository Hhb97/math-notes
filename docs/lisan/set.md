---
level: 衔接
summary: 集合的表示、运算、文氏图与计数公式，离散数学的通用语言。
tags: [集合, 运算, 容斥]
---

# 集合与运算

> [!ABSTRACT]
> - 集合由确定的元素组成，元素不重复、无顺序。
> - 五种基本运算：交、并、差、补、对称差。
> - 两个有限集并集的大小用容斥公式计算。

## 一、集合的表示

```defs
定义 | 集合 | 由一些确定对象组成的整体，元素具有确定性、互异性、无序性
定义 | 子集 | $A\subseteq B$ 表示 A 的每个元素都在 B 中
定义 | 真子集 | $A\subset B$ 表示 A 是子集且 A 不等于 B
定义 | 幂集 | 集合 A 的所有子集组成的集合，记作 $2^A$
注意 | 空集 | $\varnothing$ 是任何集合的子集
```

```math
label: 常用数集
\mathbb{N}\text{ 自然数},\quad \mathbb{Z}\text{ 整数},\quad \mathbb{Q}\text{ 有理数},\quad \mathbb{R}\text{ 实数}
```

```example
title: 求幂集
step: 设 $A=\{1,2\}$
step: 子集包括 $\varnothing$、$\{1\}$、$\{2\}$、$\{1,2\}$
answer: $2^A=\{\varnothing,\{1\},\{2\},\{1,2\}\}$，共 $2^2=4$ 个元素
```

> [!TIP] 幂集大小
> 含 $n$ 个元素的集合，幂集有 $2^n$ 个元素。每个元素「选或不选」，正好对应二进制。

## 二、集合运算

```math
label: 五种基本运算
A\cap B=\{x\mid x\in A\ \text{且}\ x\in B\}
A\cup B=\{x\mid x\in A\ \text{或}\ x\in B\}
A-B=\{x\mid x\in A\ \text{且}\ x\notin B\}
\overline{A}=U-A,\qquad A\oplus B=(A-B)\cup(B-A)
```

```defs
性质 | 交换律 | $A\cap B=B\cap A$，$A\cup B=B\cup A$
性质 | 结合律 | $(A\cap B)\cap C=A\cap(B\cap C)$
性质 | 分配律 | $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$
性质 | 德摩根律 | $\overline{A\cap B}=\overline A\cup\overline B$
```

```example
title: 用容斥公式计数
step: 某班 40 人，参加数学社的 20 人，参加编程社的 15 人，两个都参加的 5 人
step: 容斥公式 $|A\cup B|=|A|+|B|-|A\cap B|$
step: $20+15-5=30$
answer: 至少参加一个社团的有 30 人
```

## 三、有序组与笛卡尔积

```defs
定义 | 有序对 | $(a,b)$ 有顺序，$a$ 是第一元素，$b$ 是第二元素
定义 | 笛卡尔积 | $A\times B=\{(a,b)\mid a\in A,b\in B\}$
注意 | 顺序重要 | $(a,b)\ne(b,a)$（除非 $a=b$）
```

```math
label: 笛卡尔积的大小
|A\times B|=|A|\cdot|B|
```

> [!CAUTION] 集合与多重集不同
> 集合里元素不重复，$\{1,1,2\}=\{1,2\}$。计数问题里若允许重复，要用多重集或直接用乘法原理。

```quiz
choice | 集合 $A\times B$ 的元素个数为 | $\|A\|+\|B\|$ ;; $\|A\|\times\|B\|$ ;; $\|A\|-\|B\|$ ;; 无法确定 | B | 笛卡尔积的大小是两个集合大小的乘积。
blank | 含 $n$ 个元素的集合，幂集有几个元素 | $2^n$ ;; 2的n次方 | 每个元素选或不选。
self | 写出容斥公式并解释为什么要减去交集 | $\|A\cup B\|=\|A\|+\|B\|-\|A\cap B\|$；交集元素被加了两次，要减去一次 | 用文氏图说明最直观。
```
