---
level: 衔接
summary: 事件的关系与运算、概率的基本性质、古典概型与几何概型。
tags: [事件, 概率性质, 古典概型]
---

# 随机事件与概率

> [!ABSTRACT]
> - 事件之间有关系：包含、相等、互斥、对立。
> - 概率三条基本性质：非负、规范、可加。
> - 古典概型的核心是数清样本点，几何概型用长度、面积或体积之比。

## 一、事件的关系

```defs
定义 | 包含 | $A\subset B$ 表示 A 发生必然导致 B 发生
定义 | 和事件 | $A\cup B$ 表示 A 或 B 至少有一个发生
定义 | 积事件 | $A\cap B$ 表示 A 与 B 同时发生
定义 | 互斥 | $A\cap B=\varnothing$，两个事件不能同时发生
定义 | 对立事件 | $\overline A=\Omega-A$，A 不发生的事件
注意 | 互斥与对立 | 对立一定互斥，互斥不一定对立
```

```math
label: 事件的运算律
A\cup B=B\cup A,\qquad \overline{A\cap B}=\overline A\cup\overline B
```

```example
title: 用事件运算描述「至少有一个发生」
step: 设 $A$：明天下雨，$B$：明天刮风
step: 「下雨或刮风」是 $A\cup B$
step: 「既不下雨也不刮风」是 $\overline A\cap\overline B$
answer: 二者互为对立事件
```

## 二、概率的基本性质

```defs
性质 | 非负性 | $0\le P(A)\le1$
性质 | 规范性 | $P(\Omega)=1$
性质 | 可加性 | 互斥事件满足 $P(A\cup B)=P(A)+P(B)$
性质 | 对立事件 | $P(\overline A)=1-P(A)$
性质 | 加法公式 | $P(A\cup B)=P(A)+P(B)-P(A\cap B)$
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 558 316.27" width="558" height="316.27" style="max-width:558px"><g transform="translate(-24,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">互斥、独立、包含：三件不同的事</text></g>
<g transform="translate(-24,7.05)"><rect x="40" y="70" width="170" height="130" rx="10" fill="none" stroke="var(--border)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><circle cx="92" cy="136" r="34" fill="var(--accent)" opacity="0.18" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><circle cx="158" cy="136" r="34" fill="var(--teal)" opacity="0.18" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="92" y="141" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-24,7.05)"><text x="158" y="141" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-24,7.05)"><text x="125" y="220" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">互斥：不相交</text></g>
<g transform="translate(-24,7.05)"><text x="125" y="240" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">P(AB) = 0</text></g>
<g transform="translate(-24,7.05)"><text x="125" y="258" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">一个发生另一个就不会</text></g>
<g transform="translate(-24,7.05)"><rect x="218" y="70" width="170" height="130" rx="10" fill="none" stroke="var(--border)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><circle cx="276" cy="136" r="38" fill="var(--accent)" opacity="0.18" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><circle cx="328" cy="136" r="38" fill="var(--teal)" opacity="0.18" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="258" y="141" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-24,7.05)"><text x="348" y="141" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-24,7.05)"><text x="303" y="141" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">∩</text></g>
<g transform="translate(-24,7.05)"><text x="303" y="220" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">独立：有交</text></g>
<g transform="translate(-24,7.05)"><text x="303" y="240" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">P(AB) = P(A)P(B)</text></g>
<g transform="translate(-24,7.05)"><text x="303" y="258" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">知道一个不改变另一个</text></g>
<g transform="translate(-24,7.05)"><rect x="396" y="70" width="170" height="130" rx="10" fill="none" stroke="var(--border)" stroke-width="1.3"/></g>
<g transform="translate(-24,7.05)"><circle cx="484" cy="136" r="46" fill="var(--teal)" opacity="0.14" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><circle cx="472" cy="136" r="23" fill="var(--accent)" opacity="0.22" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="472" y="141" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-24,7.05)"><text x="522" y="112" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-24,7.05)"><text x="481" y="220" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">包含：A ⊂ B</text></g>
<g transform="translate(-24,7.05)"><text x="481" y="240" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">P(AB) = P(A)</text></g>
<g transform="translate(-24,7.05)"><text x="481" y="258" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">A 发生则 B 必发生</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">互斥和独立是两回事：互斥（且都非零）恰恰意味着强烈相关</text></g></svg>
```

```math
label: 加法公式与对立公式
P(A\cup B)=P(A)+P(B)-P(A\cap B),\qquad P(\overline A)=1-P(A)
```

```example
title: 用对立事件简化计算
step: 袋中 3 红 2 白，任取 3 个，求「至少一个红球」的概率
step: 直接分类较麻烦，改算对立事件「全是白球」
step: 白球只有 2 个，无法取出 3 个白球，所以对立事件概率为 0
answer: 至少一个红球的概率为 $1-0=1$
```

> [!TIP] 「至少」优先想对立
> 「至少一个」「至少一个不发生」这类问题，先写 $\overline A$，往往能让计数量大幅减少。

## 三、古典概型与几何概型

```defs
定义 | 古典概型 | 有限个等可能样本点，概率等于有利样本点数比总数
定义 | 几何概型 | 无限个等可能结果，概率等于有利区域度量比总区域度量
注意 | 几何概型的度量 | 长度、面积、体积，要看题目属于哪一种
```

```math
label: 几何概型公式
P(A)=\frac{\text{有利区域的度量}}{\text{总区域的度量}}
```

```example
title: 几何概型例子
step: 在区间 $[0,1]$ 上随机取一点，求它落在 $[0,1/3]$ 的概率
step: 总区域长度为 1，有利区域长度为 $1/3$
answer: 概率为 $1/3$
```

## 四、互斥与独立不是一回事

两个概念极易混淆，但它们回答的是完全不同的问题：

```defs
互斥 | 不能同时发生 | $P(AB)=0$
独立 | 一个发生不影响另一个的概率 | $P(AB)=P(A)P(B)$
关系 | 若 $P(A),P(B)>0$ 且互斥，则一定不独立 | 互斥是「更强」的限制
```

```math
label: 加法公式与减法公式
P(A\cup B)=P(A)+P(B)-P(AB);\qquad
P(A-B)=P(A)-P(AB)
```

```example
title: 独立但可以同时发生
step: 抛两枚硬币，$A$=第一枚正面，$B$=第二枚正面
step: $P(AB)=\frac14=P(A)P(B)$，独立
step: 但 $AB\ne\varnothing$，可以同时发生
answer: 独立与互斥是两个正交的概念
```

> [!CAUTION] 三个事件两两独立 ≠ 相互独立
> 构造反例：$A,B$ 独立，$C$ 由 $A,B$ 决定（如 $C$ 表示「$A,B$ 同面」），则两两独立但三者不独立。

- 事件运算与集合运算完全对应，德摩根律照搬。
- 判断独立：用定义验证 $P(AB)=P(A)P(B)$，不要凭直觉。

**互斥和独立几乎是对立的，而不是相近的。**

```example
title: 互斥的非零事件一定不独立
step: 设 $P(A)>0$，$P(B)>0$，且 $A$、$B$ 互斥
step: 互斥意味着 $P(AB)=0$
step: 独立要求 $P(AB)=P(A)P(B)>0$
answer: 两者矛盾，所以互斥的非零事件必定**不独立**——知道 A 发生了，B 的概率直接归零，这是最强的相关
```

**反过来，独立的事件（概率非零时）一定不互斥。**

| | 互斥 | 独立 |
| --- | --- | --- |
| 说的是什么 | 两者**不能同时**发生 | 一个发生**不影响**另一个 |
| 公式 | $P(A\cup B)=P(A)+P(B)$ | $P(AB)=P(A)P(B)$ |
| 典型例子 | 同一次掷骰得 1 / 得 2 | 两次掷骰，第一次得 1 / 第二次得 2 |
| 能同时成立吗 | 只有当其中一个概率为 0 | 同左 |

**第三行点明了关键差别**：互斥通常出现在**同一次**试验的不同结果之间，独立通常出现在**不同次**试验之间。

**三个事件的独立比想象中严格：**

```text
两两独立：P(AB)=P(A)P(B)，P(AC)=P(A)P(C)，P(BC)=P(B)P(C)
相互独立：以上三条 + P(ABC)=P(A)P(B)P(C)
```

```example
title: 两两独立但不相互独立的经典例子
step: 抛两枚均匀硬币。$A$ = 第一枚正面，$B$ = 第二枚正面，$C$ = 两枚结果相同
step: $P(A)=P(B)=P(C)=1/2$
step: $P(AB)=P(AC)=P(BC)=1/4$ ✓ 两两独立
step: 但 $P(ABC)=P(\text{两枚都正面})=1/4\ne 1/8$
answer: 不相互独立。事实上 A 和 B 一旦确定，C 就被完全决定了
```

**所以「两两独立」不能推出「相互独立」**，证明独立性时那第四个等式必须单独验。

## 五、自测清单

- [ ] 能用定义验证两个事件是否独立，并说明互斥为什么推不出独立
- [ ] 能举出「两两独立但不相互独立」的三个事件
- [ ] 能熟练使用加法公式与减法公式

```quiz
choice | 若事件 A 与 B 互斥，则 | $P(A\cap B)=1$ ;; $P(A\cup B)=P(A)+P(B)$ ;; $P(A)=P(B)$ ;; $A=B$ | B | 互斥事件的加法公式没有交集项。
blank | 对立事件的概率公式是 $P(\overline A)=$ | $1-P(A)$ ;; 1-P(A) | 用全集概率 1 减去 A 的概率。
self | 说明互斥与对立的区别 | 互斥指不能同时发生；对立还要求两者并集是全集 | 对立一定是互斥，反过来不成立。
```
