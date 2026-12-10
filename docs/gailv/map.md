---
level: 核心
summary: 概率论题型地图：从样本空间、条件概率到分布与数字特征的解题入口。
tags: [题型, 方法, 复习]
---

# 概率题型地图

> [!ABSTRACT]
> - 概率题的第一步几乎总是「写清样本空间与事件」。
> - 看到「已知……求……」先想条件概率；看到「至少」先想对立事件。
> - 分布题先识别类型：二项、泊松、均匀、指数、正态。

## 一、基础概率题

```defs
方法 | 古典概型 | 数样本点：先定样本空间，再数有利点数，最后相除
方法 | 至少问题 | 用对立事件：$P(\text{至少})=1-P(\text{一个都没有})$
方法 | 条件概率 | 缩小样本空间，或套 $P(A\|B)=P(AB)/P(B)$
注意 | 有序无序 | 抽取是否放回、是否区分顺序，会改变样本点计数
```

```math
label: 三个最常用公式
P(A\cup B)=P(A)+P(B)-P(A\cap B),\quad P(\overline A)=1-P(A)
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
```

| 题目特征 | 优先方法 |
| --- | --- |
| 「至少有一个」 | 对立事件 |
| 「已知……求……」 | 条件概率或贝叶斯 |
| 「全概率」分情况 | 完备事件组 + 全概率公式 |
| 几何区域取点 | 长度或面积之比 |

## 二、分布与数字特征

```defs
方法 | 识别分布 | 固定次数成败 → 二项；等待时间 → 指数或几何；稀有事件 → 泊松
方法 | 求期望方差 | 离散用求和，连续用积分；常套 $D(X)=E(X^2)-[E(X)]^2$
方法 | 正态概率 | 先标准化 $Z=(X-\mu)/\sigma$，再查表
注意 | 正态对称 | 求左侧概率时注意 $\Phi(-z)=1-\Phi(z)$
```

```example
title: 一道综合题的路线
step: 题目：某客服中心每小时接到的电话数服从泊松分布，平均 3 通，求一小时内接到 2 通的概率
step: 识别为泊松分布，$\lambda=3$，$k=2$
step: 代入公式 $P(X=2)=\dfrac{3^2}{2!}e^{-3}$
answer: 概率约为 $0.224$
```

> [!CAUTION] 别把密度当概率
> 连续型随机变量在单点概率为 0，必须积分区间。考试里常有人直接用 $f(x)$ 作为答案。

## 三、概率题的四步定式

不管题目多花哨，解题流程是固定的：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 447.99 352.27" width="447.99" height="352.27" style="max-width:447.99px"><g transform="translate(-32,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">概率题的分流：先认清在问哪一层</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="46" width="176" height="42" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="136" y="71.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">问"至少一个"</text></g>
<g transform="translate(-32,7.05)"><line x1="228" y1="67" x2="252.75" y2="67" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 258 67 L 251.5 69.6 L 251.5 64.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="268" y="72" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">算反面：1 − P(一个都没有)</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="98" width="176" height="42" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="136" y="123.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">给了"已知……"</text></g>
<g transform="translate(-32,7.05)"><line x1="228" y1="119" x2="252.75" y2="119" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 258 119 L 251.5 121.6 L 251.5 116.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="268" y="124" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">条件概率，注意分母换成了条件</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="150" width="176" height="42" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="136" y="175.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">问"哪个原因更可能"</text></g>
<g transform="translate(-32,7.05)"><line x1="228" y1="171" x2="252.75" y2="171" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 258 171 L 251.5 173.6 L 251.5 168.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="268" y="176" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">贝叶斯，先把先验写出来</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="202" width="176" height="42" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="136" y="227.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">问平均值 / 波动</text></g>
<g transform="translate(-32,7.05)"><line x1="228" y1="223" x2="252.75" y2="223" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 258 223 L 251.5 225.6 L 251.5 220.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="268" y="228" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">期望与方差，优先用线性性质</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="254" width="176" height="42" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="136" y="279.02" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n 很大问近似</text></g>
<g transform="translate(-32,7.05)"><line x1="228" y1="275" x2="252.75" y2="275" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 258 275 L 251.5 277.6 L 251.5 272.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="268" y="280" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">中心极限定理，化成标准正态</text></g>
<g transform="translate(-32,7.05)"><text x="300" y="326" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">第四行的「线性性质」最省事：E(X+Y)=E(X)+E(Y) 不要求独立</text></g></svg>
```

```defs
第一步 | 认分布 | 明确 $X$ 是什么、服从什么分布（或联合分布）
第二步 | 写目标 | 把「求……」翻译成 $P(\cdot)$ 或 $E(\cdot)$
第三步 | 选工具 | 全概率、贝叶斯、卷积、标准化、线性性
第四步 | 检查 | 概率是否落在 $[0,1]$、期望量纲是否合理
```

```math
label: 三个「先看再算」的信号
\text{出现「已知结果反推原因」}\Rightarrow\text{贝叶斯};\qquad
\text{出现「和 / 平均」}\Rightarrow\text{CLT 或线性性};\qquad
\text{出现「至少一个」}\Rightarrow1-P(\text{一个都没有})
```

> [!CAUTION] 别一上来就积分
> 大量题目用对称性、线性性、补集事件就能一行解决。先想「有没有更简单的路」，再动笔算积分。

- 期望题优先试线性性，往往不用求分布。
- 概率题算出大于 1 或负数，一定是某一步的条件漏了。

**把判断式套在一道综合题上。**

```example
title: 一道串起多个知识点的题
step: 某系统由 3 个独立部件串联，每个可靠度 0.9，问系统可靠度；再问 100 套这样的系统里有几套能工作
step: ① 「串联且独立」→ 乘法：$0.9^3=0.729$
step: ② 「100 套里几套」→ 二项分布 $B(100,\ 0.729)$
step: ③ 期望 $=100\times0.729=72.9$ 套，方差 $=100\times0.729\times0.271=19.76$，标准差 $\approx 4.4$
step: ④ $n$ 大，用正态近似：95% 的情形落在 $72.9\pm 8.7$，即 64 到 82 套
answer: 四步各用一个工具，而每一步该用哪个，题面里的关键词已经说了
```

**关键词到工具的对应表：**

| 题面出现 | 该想到 |
| --- | --- |
| 「都」「同时」「串联」+ 独立 | 概率相乘 |
| 「至少一个」「或」 | 算反面，或用容斥 |
| 「已知……求……」 | 条件概率，注意分母 |
| 「是哪个原因造成的」 | 贝叶斯，先写先验 |
| 「平均」「期望」 | 优先用线性性质，别急着求分布 |
| 「$n$ 很大」「近似」 | 中心极限，标准化查表 |

**最容易丢分的两个细节：**

```text
① 独立性没验就用乘法 —— 串联部件独立是题目给的，不是自然成立的
② 方差直接相加 —— 只有不相关时才行，比期望严格
```

**最后一条检查：量纲和范围。** 概率必须落在 $[0,1]$，方差必须非负，期望必须在取值范围内。**算出一个 $-0.3$ 的概率或者 1.2 的概率，不用检查过程就知道错了**——这种秒级自检值得每道题都做。

## 四、自测清单

- [ ] 能在读题后 30 秒内说出 $X$ 的分布类型与要求的量
- [ ] 遇到「至少一个」时条件反射用补集
- [ ] 能用「结果是否落在合理范围」做最后检查

```quiz
choice | 题目出现「已知事件 B 发生，求 A 的概率」，应优先用 | 古典概型 ;; 条件概率 ;; 对立事件 ;; 几何概型 | B | 这是条件概率的典型信号。
blank | 「至少一个」问题通常用它的什么来算 | 对立事件 ;; 补事件 | 用 $1-P(\text{都不发生})$ 更简便。
self | 说出识别二项分布与泊松分布的关键 | 二项分布有固定试验次数和成功概率；泊松分布描述单位区间内稀有事件发生次数 | 参数分别是 $(n,p)$ 与 $\lambda$。
```
