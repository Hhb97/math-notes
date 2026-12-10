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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 323.64 328.27" width="323.64" height="328.27" style="max-width:323.64px"><g transform="translate(-138.18,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">容斥：加多了就减回去</text></g>
<g transform="translate(-138.18,7.05)"><circle cx="246" cy="150" r="76" fill="var(--accent)" opacity="0.14" stroke="var(--accent)" stroke-width="1.6"/></g>
<g transform="translate(-138.18,7.05)"><circle cx="354" cy="150" r="76" fill="var(--teal)" opacity="0.14" stroke="var(--teal)" stroke-width="1.6"/></g>
<g transform="translate(-138.18,7.05)"><text x="212" y="155" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">|A| = 30</text></g>
<g transform="translate(-138.18,7.05)"><text x="388" y="155" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">|B| = 25</text></g>
<g transform="translate(-138.18,7.05)"><text x="300" y="155" font-size="12.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">12</text></g>
<g transform="translate(-138.18,7.05)"><text x="300" y="174" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle">交集</text></g>
<g transform="translate(-138.18,7.05)"><text x="300" y="252" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">直接相加 30 + 25 = 55，但中间那 12 个被数了两遍</text></g>
<g transform="translate(-138.18,7.05)"><text x="300" y="276" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">|A ∪ B| = 30 + 25 − 12 = 43</text></g>
<g transform="translate(-138.18,7.05)"><text x="300" y="302" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">三个集合时要「加单个 − 加两两 + 加三个」，符号交错</text></g></svg>
```

```math
label: 笛卡尔积的大小
|A\times B|=|A|\cdot|B|
```

> [!CAUTION] 集合与多重集不同
> 集合里元素不重复，$\{1,1,2\}=\{1,2\}$。计数问题里若允许重复，要用多重集或直接用乘法原理。

## 四、集合恒等式与计数公式

集合运算与逻辑运算一一对应（$\cup\leftrightarrow\vee$，$\cap\leftrightarrow\wedge$，$^c\leftrightarrow\neg$），所以逻辑里的等值式可以整套搬过来。

```math
label: 三条最常用的恒等式
A-(B\cup C)=(A-B)\cap(A-C);\qquad
(A\cup B)^c=A^c\cap B^c;\qquad
A\subseteq B\iff A\cup B=B
```

计数方面，两个公式几乎覆盖所有基础题：

```math
label: 容斥与幂集
|A\cup B|=|A|+|B|-|A\cap B|;\qquad
|A\cup B\cup C|=\sum|A|-\sum|A\cap B|+|A\cap B\cap C|;\qquad
|\mathcal{P}(A)|=2^{|A|}
```

```example
title: 1 到 100 中既不是 2 也不是 3 的倍数
step: $|A_2|=50$，$|A_3|=33$，$|A_2\cap A_3|=|A_6|=16$
step: 是倍数的共 $50+33-16=67$
step: 剩下的 $100-67=33$ 个
answer: 共 33 个
```

> [!CAUTION] 幂集别漏空集
> $|\mathcal{P}(A)|=2^{|A|}$ 里包含了 $\varnothing$ 和 $A$ 本身。$|A|=3$ 时有 8 个子集，不是 6 个。

- 证明集合相等：双向包含，或对任意元素证「属于左边 ⟺ 属于右边」。
- 笛卡尔积：$|A\times B|=|A|\cdot|B|$，且一般 $A\times B\ne B\times A$。

**容斥原理的符号规律：奇加偶减。** 三个集合时：

$$\lvert A\cup B\cup C\rvert=\sum\lvert A_i\rvert-\sum\lvert A_i\cap A_j\rvert+\lvert A\cap B\cap C\rvert$$

```example
title: 一个标准的容斥计算
step: 100 名学生，选数学 60 人、物理 45 人、化学 30 人
step: 数物都选 25 人、数化 15 人、物化 12 人，三科都选 8 人
step: 至少选一科 $=60+45+30-25-15-12+8=91$
step: 一科都没选 $=100-91=9$ 人
answer: 9 人。注意三交那一项是 **加**回来的——它被减了三次，多减了两次
```

**为什么三交要加回来？** 数一数一个"三科都选"的学生被算了几次：

```text
在 |A|+|B|+|C| 里被加了 3 次
在 −|A∩B|−|A∩C|−|B∩C| 里被减了 3 次
小计 0 次 —— 但他确实该算 1 次
所以 +|A∩B∩C| 把他补回来
```

**这个"追踪一个元素被算了几次"的办法，对任意多个集合都管用**，也是容斥一般形式的证明思路。

**最常用的变形是「至少一个」的反面：**

```example
title: 错排问题（没有一个人拿到自己的东西）
step: $n$ 个人各带一件礼物随机交换，没人拿到自己的概率是多少
step: 设 $A_i$ 是"第 $i$ 个人拿到自己的"，要算 $\lvert \overline{A_1}\cap\cdots\cap\overline{A_n}\rvert$
step: 容斥得错排数 $D_n=n!\left(1-\dfrac{1}{1!}+\dfrac{1}{2!}-\cdots+\dfrac{(-1)^n}{n!}\right)$
step: $n=5$：$D_5=44$，概率 $44/120\approx36.7\%$
answer: $n\to\infty$ 时概率趋于 $1/e\approx36.8\%$——人再多，这个概率几乎不变
```

**最后这个结论很反直觉**：100 个人和 5 个人，"没人拿到自己"的概率几乎一样。

## 五、自测清单

- [ ] 能把集合恒等式与逻辑等值式对应起来记忆
- [ ] 能用容斥原理算「1 到 100 中与 6 互素的数」的个数
- [ ] 能说明幂集为什么有 $2^{|A|}$ 个元素

```quiz
choice | 集合 $A\times B$ 的元素个数为 | $\|A\|+\|B\|$ ;; $\|A\|\times\|B\|$ ;; $\|A\|-\|B\|$ ;; 无法确定 | B | 笛卡尔积的大小是两个集合大小的乘积。
blank | 含 $n$ 个元素的集合，幂集有几个元素 | $2^n$ ;; 2的n次方 | 每个元素选或不选。
self | 写出容斥公式并解释为什么要减去交集 | $\|A\cup B\|=\|A\|+\|B\|-\|A\cap B\|$；交集元素被加了两次，要减去一次 | 用文氏图说明最直观。
```
