---
level: 核心
summary: 加法与乘法原理、排列组合、二项式定理与容斥原理。
tags: [计数, 排列组合, 容斥]
---

# 组合计数

> [!ABSTRACT]
> - 加法原理对应「分类」，乘法原理对应「分步」。
> - 排列考虑顺序，组合不考虑顺序。
> - 重叠的计数用容斥原理修正。

## 一、两个基本原理

```defs
定义 | 加法原理 | 完成一件事有 $n$ 类办法，第 $i$ 类有 $m_i$ 种，总数为 $m_1+\cdots+m_n$
定义 | 乘法原理 | 完成一件事需 $n$ 个步骤，第 $i$ 步有 $m_i$ 种，总数为 $m_1\times\cdots\times m_n$
注意 | 关键区别 | 分类用加法，分步用乘法；先判断「做完还是做一步」
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 467 364.27" width="467" height="364.27" style="max-width:467px"><g transform="translate(-30,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">从 n 个里取 k 个：两个问题决定用哪条公式</text></g>
<g transform="translate(-30,7.05)"><text x="178" y="58" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">顺序重要？</text></g>
<g transform="translate(-30,7.05)"><text x="428" y="58" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">能重复取？</text></g>
<g transform="translate(-30,7.05)"><rect x="46" y="78" width="146" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><text x="119" y="104.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">排列 Aⁿₖ</text></g>
<g transform="translate(-30,7.05)"><text x="208" y="105" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">n!/(n−k)!</text></g>
<g transform="translate(-30,7.05)"><text x="372" y="105" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">是</text></g>
<g transform="translate(-30,7.05)"><text x="470" y="105" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">否</text></g>
<g transform="translate(-30,7.05)"><rect x="46" y="132" width="146" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><text x="119" y="158.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">重复排列 nᵏ</text></g>
<g transform="translate(-30,7.05)"><text x="208" y="159" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">nᵏ</text></g>
<g transform="translate(-30,7.05)"><text x="372" y="159" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">是</text></g>
<g transform="translate(-30,7.05)"><text x="470" y="159" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">是</text></g>
<g transform="translate(-30,7.05)"><rect x="46" y="186" width="146" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><text x="119" y="212.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">组合 Cⁿₖ</text></g>
<g transform="translate(-30,7.05)"><text x="208" y="213" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">n!/(k!(n−k)!)</text></g>
<g transform="translate(-30,7.05)"><text x="372" y="213" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">否</text></g>
<g transform="translate(-30,7.05)"><text x="470" y="213" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">否</text></g>
<g transform="translate(-30,7.05)"><rect x="46" y="240" width="146" height="44" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><text x="119" y="266.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">重复组合</text></g>
<g transform="translate(-30,7.05)"><text x="208" y="267" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">C(n+k−1, k)</text></g>
<g transform="translate(-30,7.05)"><text x="372" y="267" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">否</text></g>
<g transform="translate(-30,7.05)"><text x="470" y="267" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">是</text></g>
<g transform="translate(-30,7.05)"><text x="372" y="70" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">顺序</text></g>
<g transform="translate(-30,7.05)"><text x="470" y="70" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">重复</text></g>
<g transform="translate(-30,7.05)"><text x="300" y="316" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">例：从 5 本书取 3 本摆在书架 → 顺序重要、不重复 → A⁵₃ = 60</text></g>
<g transform="translate(-30,7.05)"><text x="300" y="338" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">例：从 5 种糖果买 3 颗 → 顺序不重要、可重复 → C(7,3) = 35</text></g></svg>
```

```math
label: 原理的记号
\text{分类}:\ \sum_{i=1}^n m_i,\qquad \text{分步}:\ \prod_{i=1}^n m_i
```

```example
title: 从 3 名男生和 4 名女生中选一人当代表
step: 这是「分类」：要么选男生，要么选女生
step: 选男生有 3 种，选女生有 4 种
answer: 共有 $3+4=7$ 种选法
```

## 二、排列与组合

```defs
定义 | 排列 | 从 $n$ 个不同元素取 $r$ 个按顺序排，记作 $P(n,r)$
定义 | 组合 | 从 $n$ 个不同元素取 $r$ 个不考虑顺序，记作 $C(n,r)$
注意 | 顺序是否重要 | 排队、排座位用排列；组队、选委员用组合
```

```math
label: 排列与组合公式
P(n,r)=\frac{n!}{(n-r)!},\qquad C(n,r)=\frac{n!}{r!(n-r)!}
C(n,r)=C(n,n-r)
```

```example
title: 从 5 人中选 3 人组成小组
step: 只关心谁入选，不关心顺序，是组合问题
step: $C(5,3)=\dfrac{5!}{3!\,2!}=10$
answer: 共有 10 种选法
```

> [!TIP] 排列与组合的关系
> $P(n,r)=C(n,r)\times r!$：先选出 $r$ 个元素，再对它们全排列。记住这个关系，两个公式就不容易混。

## 三、二项式定理与容斥

```math
label: 二项式定理
(a+b)^n=\sum_{k=0}^{n}C(n,k)a^{n-k}b^k
```

```defs
方法 | 容斥原理 | 多个集合的并集大小 = 单集之和 − 两两交 + 三重交 − ……
注意 | 符号交替 | 加、减、加、减，按交集阶数交替
```

```math
label: 三集合容斥
|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|A\cap C|-|B\cap C|+|A\cap B\cap C|
```

```example
title: 用容斥原理计数
step: 1 到 100 中，能被 2 整除的有 50 个，被 3 整除的有 33 个
step: 同时被 2 和 3 整除（即被 6 整除）的有 16 个
step: 被 2 或 3 整除的个数 $50+33-16=67$
answer: 共有 67 个
```

## 四、先建模，再套公式

计数题的第一步永远是**判断这是哪一类模型**，公式只是最后一步。

| 模型 | 元素可重复 | 顺序重要 | 公式 |
| --- | --- | --- | --- |
| 排列 | 否 | 是 | $P(n,r)=\dfrac{n!}{(n-r)!}$ |
| 组合 | 否 | 否 | $\binom{n}{r}=\dfrac{n!}{r!(n-r)!}$ |
| 可重排列 | 是 | 是 | $n^r$ |
| 可重组合 | 是 | 否 | $\binom{n+r-1}{r}$ |

```math
label: 两个高频工具
\text{鸽巢：}n+1\text{ 个物体放进 }n\text{ 个盒子，必有一盒至少 2 个};\qquad
\binom{n}{r}=\binom{n-1}{r-1}+\binom{n-1}{r}
```

```example
title: 至少一个的分配问题
step: 把 10 个相同球放进 3 个不同盒子，每盒至少 1 个
step: 先给每盒 1 个，剩 7 个任意分
step: 隔板法：$\binom{7+3-1}{3-1}=\binom{9}{2}$
answer: 共 36 种
```

> [!CAUTION] 「至少」要用补集
> 直接算「至少一个」很容易重复计数，通常用「总数 − 一个都没有」。容斥是这类题的标准武器。

- 相同 vs 不同、有序 vs 无序，四个维度先分清。
- 复杂题先固定一个元素再分类讨论，比硬算安全。

**同一道题换个问法，公式就全变。** 从 5 种颜色里选 3 个涂三个格子：

```example
title: 四种模型，同一个「5 选 3」
step: 【格子有序、颜色不重复】排列 $A_5^3=5\times4\times3=60$
step: 【格子有序、颜色可重复】$5^3=125$
step: 【格子无序、颜色不重复】组合 $C_5^3=10$
step: 【格子无序、颜色可重复】重复组合 $C_{5+3-1}^{3}=C_7^3=35$
answer: 60 / 125 / 10 / 35——读题时必须先确定「有序吗」「可重复吗」
```

**最后一行的公式最难记。** 用隔板法推一次就不会忘：

```text
从 5 种里可重复取 3 个，等价于：
把 3 个相同的球放进 5 个有编号的盒子
用 4 块隔板把 3 个球分成 5 段
3 个球 + 4 块隔板 = 7 个位置，选 3 个放球
→ C(7,3) = 35
```

**隔板法的通用形式**：$x_1+x_2+\cdots+x_k=n$ 的非负整数解个数是 $C_{n+k-1}^{\,k-1}$。

```example
title: 要求每个变量至少为 1 时
step: $x_1+x_2+x_3=10$，要求 $x_i\ge 1$
step: 先给每个变量预分 1，剩下 7 个自由分配
step: 令 $y_i=x_i-1\ge 0$，转化为 $y_1+y_2+y_3=7$
step: 解数 $=C_{7+3-1}^{2}=C_9^2=36$
answer: 「至少 1 个」靠先垫底再转化，这是最常用的变形手法
```

**遇到「至多」怎么办？** 用容斥：先算无限制的，再减去违反约束的。**这是计数题里"正面难算就算反面"的典型用法。**

## 五、自测清单

- [ ] 能根据「可重复 / 有序」四个维度选出正确的计数公式
- [ ] 能用隔板法解决「每盒至少一个」的分配问题
- [ ] 能用「总数 − 补集」处理含「至少」的计数题

```quiz
choice | 从 5 人中选 3 人组队，共有多少种 | $P(5,3)=60$ ;; $C(5,3)=10$ ;; $5^3=125$ ;; $3^5=243$ | B | 不考虑顺序，用组合数 $C(5,3)=10$。
blank | $C(n,r)$ 与 $C(n,n-r)$ 的关系是 | 相等 ;; 相同 | 组合的对称性。
self | 说加法原理与乘法原理的区别 | 分类用加法，分步用乘法 | 关键是判断「几类办法」还是「几个步骤」。
```
