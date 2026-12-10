---
level: 进阶
summary: 用状态与转移描述「计算」：DFA、NFA、正则表达式的等价，以及正则语言的封闭性。
tags: [自动机, 正则语言, DFA, 形式语言, 进阶]
---

# 有限自动机与正则语言

> [!ABSTRACT]
> - 有限自动机 = 有限个状态 + 一张转移表 + 起始与接受状态，它是「最简单的计算模型」。
> - DFA、NFA、正则表达式三者描述同一类语言，可以互相转换。
> - 正则语言对并、交、补、连接、闭包封闭，但数不了「配对」。

## 一、DFA：用状态记住历史

判断一个 0-1 串里 1 的个数是奇数还是偶数，只需要两个状态——这就是有限状态机的核心思想：**状态是历史的压缩**。

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 502.32 316.27" width="502.32" height="316.27" style="max-width:502.32px"><g transform="translate(-30,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">接受「含偶数个 1」的 DFA</text></g>
<g transform="translate(-30,7.05)"><circle cx="180" cy="120" r="34" fill="none" stroke="var(--accent)" stroke-width="1.8"/></g>
<g transform="translate(-30,7.05)"><circle cx="180" cy="120" r="39" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><text x="180" y="125" font-size="14" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">q₀</text></g>
<g transform="translate(-30,7.05)"><circle cx="420" cy="120" r="34" fill="none" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-30,7.05)"><text x="420" y="125" font-size="14" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">q₁</text></g>
<g transform="translate(-30,7.05)"><line x1="72" y1="120" x2="129.25" y2="120" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-30,7.05)"><path d="M 136 120 L 127.64 123.34 L 127.64 116.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-30,7.05)"><text x="68" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">起始</text></g>
<g transform="translate(-30,7.05)"><path d="M 206 100 Q 300 44 394 100" fill="none" stroke="var(--teal)" stroke-width="1.7"/></g>
<g transform="translate(-30,7.05)"><path d="M 394 100 L 387.55 95.27 L 392.58 92.13 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-30,7.05)"><text x="300" y="50" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">读到 1</text></g>
<g transform="translate(-30,7.05)"><path d="M 394 140 Q 300 196 206 140" fill="none" stroke="var(--teal)" stroke-width="1.7"/></g>
<g transform="translate(-30,7.05)"><path d="M 206 140 L 212.45 144.73 L 207.42 147.87 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-30,7.05)"><text x="300" y="190" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">读到 1</text></g>
<g transform="translate(-30,7.05)"><path d="M 156 92 A 22 22 0 1 1 152 124" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><path d="M 152 124 L 150.57 117.15 L 155.69 118.05 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-30,7.05)"><text x="118" y="78" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">读到 0</text></g>
<g transform="translate(-30,7.05)"><path d="M 444 92 A 22 22 0 1 0 448 124" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-30,7.05)"><path d="M 448 124 L 444.31 118.05 L 449.43 117.15 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-30,7.05)"><text x="482" y="78" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">读到 0</text></g>
<g transform="translate(-30,7.05)"><text x="180" y="236" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle">接受态：1 的个数为偶</text></g>
<g transform="translate(-30,7.05)"><text x="420" y="236" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">非接受态：1 的个数为奇</text></g>
<g transform="translate(-30,7.05)"><text x="300" y="268" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">有限状态只记得住「奇偶」这一位，记不住「数了多少个」</text></g>
<g transform="translate(-30,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">这正是 0ⁿ1ⁿ 不是正则语言的原因</text></g></svg>
```

```defs
五元组 | $M=(Q,\Sigma,\delta,q_0,F)$ | 状态集、字母表、转移函数、起始状态、接受状态集
DFA | $\delta:Q\times\Sigma\to Q$ | 每个状态每个输入恰好一条出边
NFA | $\delta:Q\times\Sigma\to 2^Q$ | 可以有多个后继，也可以走空边
接受 | 读完整个串后停在接受状态 | 中途停不算
```

```math
label: 被接受的语言
L(M)=\{w\in\Sigma^*:\ \hat\delta(q_0,w)\in F\}
```

其中 $\hat\delta$ 是 $\delta$ 沿串逐字符复合的结果。

```example
title: 「1 的个数为偶数」的 DFA
step: 状态 $q_0$（偶数个 1）、$q_1$（奇数个 1），起始 $q_0$
step: 读 0 时状态不变；读 1 时在两个状态间切换
step: 接受状态集 $\{q_0\}$
answer: 该 DFA 接受所有含偶数个 1 的串
```

> [!TIP] 画状态图比背定义快
> 圆圈是状态，双圈是接受状态，箭头标字符。先画出图，再写五元组，思路不会乱。

- DFA 的转移「全定义」：每个状态对每个字符都必须有出边。
- 有限状态装不下「计数任意大」，所以 $\{0^n1^n\}$ 不是正则语言。

## 二、NFA 与子集构造

NFA 允许「猜」，因此写起来短，但要判断它接受什么，得转成 DFA。

```math
label: 子集构造的核心
\delta_D(S,a)=\bigcup_{q\in S}\delta_N(q,a)\ \text{（再取 }\varepsilon\text{-闭包）}
```

DFA 的每个状态是 NFA 状态集的**子集**，最坏情况状态数指数增长，这是 NFA 简洁性的代价。

| 模型 | 表达能力 | 判定是否接受 | 适合 |
| --- | --- | --- | --- |
| DFA | 正则语言 | 线性时间，直接跑 | 词法分析器、协议状态机 |
| NFA | 正则语言（同上） | 需转 DFA 或并行模拟 | 写起来简洁 |
| 正则表达式 | 正则语言（同上） | 先转 NFA 再跑 | 文本匹配 |

> [!CAUTION] NFA 的「猜对一条路」就接受
> 只要存在一条转移路径到达接受状态，就算接受。这与 DFA 的「唯一路径」不同，模拟时要把所有可能状态同时保留。

## 三、正则表达式与封闭性

```math
label: 三种基本运算
L_1\cup L_2\ \text{（并）};\qquad L_1L_2\ \text{（连接）};\qquad L^*\ \text{（闭包）}
```

由这三种运算从单字符集出发构造出来的语言，恰好就是正则语言——这就是 Kleene 定理。

封闭性一览（都可以用来证明某语言不是正则）：

- 并、交、补、连接、闭包、反转都封闭；
- 同态像与原像封闭；
- **不**对「取子串计数」「括号配对」封闭。

```example
title: 用泵引理说明 $\{0^n1^n\}$ 不是正则
step: 假设它正则，取泵长度 $p$
step: 考察 $w=0^p1^p$，泵引理要求前 $p$ 个字符里有一段可重复
step: 重复后 0 的个数变多，$0$ 与 $1$ 不再相等，得到矛盾
answer: 该语言不是正则语言
```

> [!TIP] 泵引理的直觉
> 有限状态必然有回路，走回路可以「多绕几圈」，所以足够长的串里必有一段能任意重复。数不了「配对的个数」，就是因为回路无法记住已经数了多少。

## 四、和离散其他部分的关系

| 概念 | 在这里的对应 |
| --- | --- |
| 关系 | 转移关系是 $Q\times\Sigma\to Q$ 的映射 |
| 图 | 状态图就是有向图，可达性即接受性 |
| 归纳 | 证明「自动机接受某语言」通常对串长归纳 |
| 布尔代数 | 正则语言的封闭性证明用布尔运算 |

> [!TIP] 学完能做什么
> 正则表达式引擎、词法分析器、协议状态机、硬件控制器，本质都是有限自动机。理解了状态爆炸，就理解了为什么复杂规则不要硬写正则。

**三者的表达力完全相同，但大小可以差指数级。**

| 模型 | 描述什么 | 转成 DFA 的代价 |
| --- | --- | --- |
| 正则表达式 | 模式 | 可能指数爆炸 |
| NFA | 带猜测的自动机 | 子集构造，最坏 $2^n$ |
| DFA | 确定的状态机 | — |

```example
title: 子集构造的指数爆炸，一个具体的族
step: 取语言「倒数第 $n$ 个字符是 1」，字母表 $\lbrace 0,1\rbrace$
step: NFA 只要 $n+1$ 个状态：猜一个位置，然后数 $n$ 步
step: DFA 必须记住最近 $n$ 个字符，否则无法判断
step: 最近 $n$ 个字符共有 $2^n$ 种，每种都要是不同状态
answer: $n=20$ 时 NFA 用 21 个状态，DFA 需要 1048576 个——这是下界，不是实现不好
```

**所以正则引擎有两条路线：**

```text
DFA 引擎（grep、RE2）     匹配一定是 O(文本长度)，但不支持反向引用
回溯引擎（PCRE、Java）    功能多，但最坏情况指数时间
```

**后者会导致真实的线上事故**。经典的灾难性回溯模式：

```text
正则 (a+)+$ 碰上输入 "aaaaaaaaaaaaaaaaaaaaX"
引擎要尝试所有把 a 串切成若干段的方式，共 2^n 种
20 个 a 就要几秒，30 个 a 要几十分钟
```

**这叫 ReDoS**，是一类真实的拒绝服务漏洞。防法有两条：用 RE2 这类保证线性时间的引擎，或者给正则匹配加超时。**认出 `(x+)+`、`(x*)*`、`(x|x)*` 这三种嵌套量词形状，是代码审查时的基本功。**

## 五、自测清单

- [ ] 能说出 NFA 转 DFA 为什么可能指数爆炸，并举一个例子
- [ ] 能认出三种容易引发灾难性回溯的正则形状
- [ ] 能解释为什么 DFA 引擎不支持反向引用

```quiz
choice | 判断「二进制串中 1 的个数为偶数」至少需要几个状态 | 2 ;; 1 ;; 3 ;; 无穷多 | A | 只需记「偶数 / 奇数」两种状态，起始为偶数。
blank | 正则语言对并、连接、闭包三种运算是否封闭（填「是」或「否」） | 是 | 这三种正是正则表达式的构造运算，Kleene 定理保证封闭。 | 想想正则表达式怎么定义的。
self | 说明为什么有限自动机无法判断「0 和 1 个数是否相等」 | 有限状态无法存储任意大的计数值，超过状态数后必然出现回路，重复回路会破坏相等关系，泵引理可严格证明。 | 关键是「状态数有限」。
```
