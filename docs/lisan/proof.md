---
level: 进阶
summary: 数学归纳法、反证法、构造法与双计数：把「我觉得对」变成有效证明。
tags: [证明方法, 归纳法, 进阶]
---

# 证明方法：归纳、反证与构造

> [!ABSTRACT]
> - 证明是从已知前提出发，用有效推理得到结论。
> - 归纳法处理「对所有自然数」，反证法处理「不存在」类命题。
> - 构造法给出具体对象，比单纯证明存在更有力。

## 一、数学归纳法

```defs
定义 | 归纳基础 | 验证命题在 $n=n_0$ 时成立
定义 | 归纳假设 | 假设命题在 $n=k$ 时成立
定义 | 归纳步骤 | 由假设推出命题在 $n=k+1$ 时成立
注意 | 两步缺一不可 | 只验证基础或只做递推都不构成完整证明
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 524 302.27" width="524" height="302.27" style="max-width:524px"><g transform="translate(-46,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">三种证法，起手式完全不同</text></g>
<g transform="translate(-46,7.05)"><text x="62" y="75" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">直接证明</text></g>
<g transform="translate(-46,7.05)"><rect x="152" y="48" width="118" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="211" y="73.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">假设前提 P</text></g>
<g transform="translate(-46,7.05)"><line x1="274" y1="70" x2="294.75" y2="70" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 300 70 L 293.5 72.6 L 293.5 67.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="304" y="48" width="90" height="44" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="349" y="73.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">推导</text></g>
<g transform="translate(-46,7.05)"><line x1="398" y1="70" x2="418.75" y2="70" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 424 70 L 417.5 72.6 L 417.5 67.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="428" y="48" width="126" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="491" y="73.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">得出结论 Q</text></g>
<g transform="translate(-46,7.05)"><text x="62" y="137" font-size="12.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">反证法</text></g>
<g transform="translate(-46,7.05)"><rect x="152" y="110" width="118" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="211" y="135.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">假设 ¬Q 成立</text></g>
<g transform="translate(-46,7.05)"><line x1="274" y1="132" x2="294.75" y2="132" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 300 132 L 293.5 134.6 L 293.5 129.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="304" y="110" width="90" height="44" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="349" y="135.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">推导</text></g>
<g transform="translate(-46,7.05)"><line x1="398" y1="132" x2="418.75" y2="132" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 424 132 L 417.5 134.6 L 417.5 129.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="428" y="110" width="126" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="491" y="135.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">导出矛盾</text></g>
<g transform="translate(-46,7.05)"><text x="62" y="199" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">数学归纳</text></g>
<g transform="translate(-46,7.05)"><rect x="152" y="172" width="118" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="211" y="197.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">验 n=1 成立</text></g>
<g transform="translate(-46,7.05)"><line x1="274" y1="194" x2="294.75" y2="194" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 300 194 L 293.5 196.6 L 293.5 191.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="304" y="172" width="90" height="44" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="349" y="197.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">设 n=k 成立</text></g>
<g transform="translate(-46,7.05)"><line x1="398" y1="194" x2="418.75" y2="194" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 424 194 L 417.5 196.6 L 417.5 191.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><rect x="428" y="172" width="126" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-46,7.05)"><text x="491" y="197.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">推出 n=k+1</text></g>
<g transform="translate(-46,7.05)"><text x="300" y="252" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">反证法适合「不存在 / 无理数 / 无穷多」这类否定性命题</text></g>
<g transform="translate(-46,7.05)"><text x="300" y="276" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">归纳法适合带自然数参数的命题，但必须验基础步——跳过它能"证明"任何错话</text></g></svg>
```

```math
label: 归纳法的结构
P(n_0)\ \text{成立},\quad P(k)\Rightarrow P(k+1)\ \Rightarrow\ P(n)\ \text{对所有 }n\ge n_0\text{ 成立}
```

```example
title: 用归纳法证明求和公式
step: 证明 $1+2+\cdots+n=\dfrac{n(n+1)}2$
step: 基础：$n=1$ 时左边 $1$，右边 $1$，成立
step: 假设 $n=k$ 时成立，则 $n=k+1$ 时左边为 $\dfrac{k(k+1)}2+(k+1)$
step: 化简得 $\dfrac{(k+1)(k+2)}2$，正是右边形式
answer: 由归纳法，公式对所有正整数成立
```

> [!TIP] 归纳假设要用足
> 递推步骤里必须显式使用 $P(k)$ 的假设。如果没用上，说明你在重新证明原命题，而不是在归纳。

## 二、反证法与构造法

```defs
方法 | 反证法 | 假设结论不成立，推出矛盾，从而证明结论成立
方法 | 构造法 | 直接给出满足条件的对象，证明存在性
注意 | 反证的关键 | 矛盾必须来自已知事实或已证定理，不能来自主观感觉
注意 | 构造更强 | 构造法同时给出「存在」和「怎么找」
```

```math
label: 反证法的逻辑形式
\neg P\Rightarrow \text{矛盾}\quad\Longrightarrow\quad P
```

```example
title: 用反证法证明 $\sqrt2$ 无理
step: 假设 $\sqrt2=p/q$，其中 $p,q$ 互质正整数
step: 平方得 $p^2=2q^2$，故 $p$ 为偶数，设 $p=2m$
step: 代入得 $4m^2=2q^2$，即 $q^2=2m^2$，故 $q$ 也为偶数
step: $p,q$ 同为偶数，与互质假设矛盾
answer: 假设不成立，$\sqrt2$ 是无理数
```

## 三、双计数与不变量

```defs
方法 | 双计数 | 同一个集合用两种方式计数，得到等式
方法 | 不变量 | 找操作过程中保持不变的量，证明某些状态不可达
注意 | 适用场景 | 组合恒等式用双计数，棋类与操作问题用不变量
```

```example
title: 用不变量判断可达性
step: 棋盘上棋子每次移动两格，问能否从黑格走到白格
step: 观察颜色：移动两格后所在格颜色不变
step: 颜色是不变量
answer: 从黑格出发永远到不了白格
```

> [!CAUTION] 反证法别否定错对象
> 要否定的正是结论本身。证明「不存在」时假设「存在」；证明「至少有一个」时假设「一个都没有」。

## 四、三种归纳与两种反证

归纳法有三种形态，选错会很痛苦：

```defs
第一归纳 | 证 $P(1)$，再由 $P(k)\Rightarrow P(k+1)$ | 适合自然数命题
第二归纳 | 证 $P(1..k)$ 全成立 $\Rightarrow P(k+1)$ | 适合递推、分解类问题
结构归纳 | 对递归定义的对象（树、公式）归纳 | 适合图论、逻辑公式
```

```math
label: 强归纳的标准写法
\text{假设对一切 }k<n,\ P(k)\text{ 成立；证明 }P(n)\text{ 成立}
```

反证与构造的区别：

- **反证**：假设结论不成立，推出矛盾（常配合「最小反例」）。
- **构造**：直接给出对象，再验证它满足要求。存在性命题首选构造。

```example
title: $\sqrt2$ 是无理数（反证）
step: 设 $\sqrt2=p/q$，$p,q$ 互素
step: 平方得 $p^2=2q^2$，故 $p$ 为偶数，设 $p=2k$
step: 代入得 $2k^2=q^2$，故 $q$ 也是偶数，与互素矛盾
answer: 假设不成立，$\sqrt2$ 是无理数
```

- 归纳证明必须**用到归纳假设**，否则是循环论证。
- 分类讨论要保证「不重不漏」，写清分类依据。

**三种证法各配一个经典例子，顺便看它们各自的"陷阱"。**

```example
title: 反证法 · √2 是无理数
step: 假设 $\sqrt2=\dfrac{p}{q}$，$p,q$ 互质
step: 两边平方：$p^2=2q^2$，所以 $p^2$ 是偶数，$p$ 是偶数，设 $p=2k$
step: 代回：$4k^2=2q^2$，即 $q^2=2k^2$，所以 $q$ 也是偶数
step: $p$、$q$ 都是偶数，与互质矛盾
answer: 矛盾来自"互质"这个可以无损添加的假设——这是反证法的常用技巧
```

```example
title: 归纳法 · 一个跳过基础步的"证明"
step: 命题：「所有马都是同一种颜色」
step: 归纳假设：任意 $n$ 匹马同色。取 $n+1$ 匹，去掉第一匹得 $n$ 匹同色，去掉最后一匹也得 $n$ 匹同色
step: 两组有重叠，所以全部同色
step: 错在哪？$n=1\to n=2$ 时，两组各只有 1 匹马，**没有重叠**
answer: 归纳步必须对**每个** n 都成立，而这里在 n=1 处断了。不验边界就会得出荒谬结论
```

**第三种是构造法**，它和前两种的区别在于：**它给出对象，不只是断言对象存在。**

| 证法 | 结论形式 | 强度 |
| --- | --- | --- |
| 构造 | 给出一个具体的 $x$ | **最强**，顺带给了算法 |
| 反证（存在性） | 证明"不存在"会矛盾 | 只知道有，不知道是谁 |
| 鸽巢 | 数量上一定有重合 | 同上 |

**这个差别在计算机领域很实在。** 「存在一个多项式时间算法」的非构造性证明没法拿来写代码；而构造性证明直接就是实现方案。**这也是构造性数学在计算机科学里受重视的原因。**

**选哪种证法，看结论的形状：**

```text
「所有 n 都……」          → 归纳
「不存在 / 不可能」        → 反证或不变量
「至少有两个……相同」      → 鸽巢
「存在一个……」            → 优先构造，构造不出再反证
```

## 五、自测清单

- [ ] 能区分第一归纳、第二归纳、结构归纳，并各指出一个适用场景
- [ ] 能写出「$\sqrt2$ 是无理数」的完整反证
- [ ] 能在归纳证明中明确指出哪一步用到了归纳假设

```quiz
choice | 数学归纳法中，归纳假设是 | 命题对 n=k 成立 ;; 命题对所有 n 成立 ;; 命题对 n=1 成立 ;; 命题对 n=k+1 成立 | A | 假设 $P(k)$ 成立，再推出 $P(k+1)$。
blank | 反证法的核心逻辑是推出什么 | 矛盾 ;; contradiction | 由假设不成立导出矛盾。
self | 说出构造法与单纯存在性证明的区别 | 构造法给出具体对象，存在性证明只说明对象一定存在 | 构造法信息量更大。
```
