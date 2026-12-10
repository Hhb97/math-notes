---
level: 衔接
summary: 命题逻辑：命题、联结词、真值表、永真式与基本推理规则。
tags: [逻辑, 真值表, 衔接]
---

# 命题逻辑

> [!ABSTRACT]
> - 命题是有确定真假的陈述句，疑问句和祈使句不是命题。
> - 五个联结词：$\neg,\land,\lor,\to,\leftrightarrow$。
> - 判断等值的最稳方法是列真值表。

## 一、命题与联结词

```defs
定义 | 命题 | 有唯一真值的陈述句，真记作 $T$ 或 $1$，假记作 $F$ 或 $0$
定义 | 简单命题 | 不再包含其他命题的命题
定义 | 复合命题 | 由联结词把简单命题组合而成
注意 | 悖论与祈使句 | 「这句话是假的」「请关门」都不是命题
```

```math
label: 五个基本联结词
\neg p\ (\text{非}),\quad p\land q\ (\text{且}),\quad p\lor q\ (\text{或}),\quad p\to q\ (\text{蕴含}),\quad p\leftrightarrow q\ (\text{等值})
```

```example
title: 把自然语言写成逻辑式
step: 设 $p$：今天下雨；$q$：地面湿
step: 「如果今天下雨，那么地面湿」写作 $p\to q$
step: 「今天没下雨且地面湿」写作 $\neg p\land q$
answer: 关键是先给简单命题命名，再翻译联结词
```

> [!TIP] 蕴含 $p\to q$ 的真值最容易错
> 只有「$p$ 真而 $q$ 假」时 $p\to q$ 为假，其余情况都为真。特别是 $p$ 为假时，整个式子自动为真（称为「空真」）。

## 二、真值表

```defs
定义 | 真值表 | 列出命题变元所有可能取值及复合命题真值的表
定义 | 永真式 | 在所有赋值下都为真的公式，也称重言式
定义 | 矛盾式 | 在所有赋值下都为假的公式
定义 | 可满足式 | 至少存在一种赋值使其为真
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 441.69 320.27" width="441.69" height="320.27" style="max-width:441.69px"><g transform="translate(-36,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">真值表 → 主析取范式 → 电路，是机械的三步</text></g>
<g transform="translate(-36,7.05)"><text x="82" y="70" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">p</text></g>
<g transform="translate(-36,7.05)"><text x="138" y="70" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">q</text></g>
<g transform="translate(-36,7.05)"><text x="194" y="70" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">p→q</text></g>
<g transform="translate(-36,7.05)"><rect x="52" y="82" width="170" height="26" rx="4" fill="var(--accent)" opacity="0.12" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="82" y="100" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-36,7.05)"><text x="138" y="100" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-36,7.05)"><text x="194" y="100" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><rect x="52" y="112" width="170" height="26" rx="4" fill="var(--accent)" opacity="0.12" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="82" y="130" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-36,7.05)"><text x="138" y="130" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="194" y="130" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="82" y="160" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="138" y="160" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-36,7.05)"><text x="194" y="160" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-36,7.05)"><rect x="52" y="172" width="170" height="26" rx="4" fill="var(--accent)" opacity="0.12" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="82" y="190" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="138" y="190" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="194" y="190" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-36,7.05)"><text x="137" y="220" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">取结果为 1 的三行</text></g>
<g transform="translate(-36,7.05)"><line x1="240" y1="128" x2="283.25" y2="128" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-36,7.05)"><path d="M 290 128 L 281.64 131.34 L 281.64 124.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-36,7.05)"><text x="300" y="76" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">每行写一个小项：</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="100" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start">¬p∧¬q</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="122" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start">¬p∧q</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="144" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start">p∧q</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="176" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">或起来：</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="198" font-size="12" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">(¬p∧¬q) ∨ (¬p∧q) ∨ (p∧q)</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="222" font-size="12.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">化简后 = ¬p ∨ q</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">这正是「蕴含」的等值式</text></g>
<g transform="translate(-36,7.05)"><text x="300" y="294" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">任何真值表都能这样还原成公式——所以「与或非」是功能完备的</text></g></svg>
```

```math
label: $p\to q$ 的真值表
\begin{array}{c|c|c}p&q&p\to q\\\hline T&T&T\\T&F&F\\F&T&T\\F&F&T\end{array}
```

```example
title: 用真值表验证德摩根律
step: 验证 $\neg(p\lor q)\leftrightarrow(\neg p\land\neg q)$
step: 列出 $p,q$ 的四种取值
step: $p\lor q$ 为假只在 $p=F,q=F$，此时 $\neg(p\lor q)=T$
step: 同一行 $\neg p\land\neg q=T\land T=T$
step: 其余三行两边都为 $F$，全部一致
answer: 两式等值，德摩根律成立
```

## 三、常用等值式与推理

```math
label: 必须记住的等值式
\neg(p\lor q)\Leftrightarrow\neg p\land\neg q,\qquad \neg(p\land q)\Leftrightarrow\neg p\lor\neg q
p\to q\Leftrightarrow\neg p\lor q,\qquad \neg(p\to q)\Leftrightarrow p\land\neg q
```

```defs
规则 | 假言推理 | 由 $p\to q$ 和 $p$ 可推出 $q$
规则 | 逆否命题 | $p\to q$ 与 $\neg q\to\neg p$ 等值
注意 | 不能逆推 | 由 $p\to q$ 和 $q$ 不能推出 $p$
```

> [!CAUTION] 否定蕴含时别写错
> $\neg(p\to q)$ 等价于 $p\land\neg q$，不是 $\neg p\to\neg q$。这是考试高频错误。

## 四、等值演算的三步套路

判断两个命题公式是否等值，不用列真值表，按固定三步变形即可：

1. **消去 $\to$ 和 $\leftrightarrow$**：$p\to q\equiv\neg p\vee q$；
2. **把否定往里推**（德摩根）：$\neg(p\wedge q)\equiv\neg p\vee\neg q$；
3. **用分配律、吸收律、幂等律化简**。

```math
label: 六条必背等值式
p\to q\equiv\neg p\vee q;\qquad
\neg(p\wedge q)\equiv\neg p\vee\neg q;\qquad
p\vee(p\wedge q)\equiv p;\qquad
p\wedge(p\vee q)\equiv p;\qquad
p\vee\neg p\equiv\mathbf{T};\qquad
p\wedge\neg p\equiv\mathbf{F}
```

```example
title: 证明 $(p\to q)\to p$ 与 $p$ 不等值
step: $(p\to q)\to p\equiv\neg(\neg p\vee q)\vee p$
step: 德摩根：$(p\wedge\neg q)\vee p$
step: 吸收律：$\equiv p$
answer: 其实等值——吸收律常常能把「看起来复杂」的式子直接吃掉
```

> [!CAUTION] 蕴含的真值表反直觉
> $p\to q$ 只在 $p$ 真 $q$ 假时为假。所以「若 2+2=5，则月亮是奶酪」是真命题——前提为假时，蕴含恒真。

- 判断重言式：化简到只剩 $\mathbf{T}$；或找反例赋值。
- 逻辑等价与「值相等」是一回事，可以放心地做代数变形。

**从真值表到电路，三步都是机械的。** 以「三人表决，多数通过」为例：

```example
title: 三变量多数函数的完整推导
step: 真值表里结果为 1 的行有四行：$(0,1,1),(1,0,1),(1,1,0),(1,1,1)$
step: 每行写一个小项：$\lnot p\land q\land r$，$p\land\lnot q\land r$，$p\land q\land\lnot r$，$p\land q\land r$
step: 析取起来得主析取范式
step: 化简：合并后三项 $(p\land q)\lor(q\land r)\lor(p\land r)$
answer: 四个与门加一个或门 → 化简后只要三个与门加一个或门，省下一个门
```

**为什么这个过程保证能走通？** 因为任何真值表都能这样还原——$\lbrace\land,\lor,\lnot\rbrace$ 是**功能完备**的。

**更强的结论：只用一个联结词就够。**

```text
与非 NAND：  ¬p = p↑p
             p∧q = (p↑q)↑(p↑q)
             p∨q = (p↑p)↑(q↑q)
```

**这就是为什么现实的芯片大量用 NAND 门**：一种门能搭出任何电路，工艺上只需优化一种结构。

**化简的两条常用路线：**

| 方法 | 适用 | 代价 |
| --- | --- | --- |
| 等值演算 | 变量少，形式规整 | 靠经验，容易漏 |
| **卡诺图** | 变量 $\le$ 4 | **机械，保证最简** |
| Quine–McCluskey | 变量多 | 可编程，但指数时间 |

**逻辑最小化在一般情形是 NP 难的**，所以第三行的指数时间不是算法写得差。**实际 EDA 工具用的是启发式，不追求绝对最简，只追求"足够好且算得完"**——这和前面讲的「近似算法」是同一种妥协。

## 五、自测清单

- [ ] 能把含 $\to$、$\leftrightarrow$ 的公式化成只剩 $\neg,\wedge,\vee$ 的形式
- [ ] 能用吸收律把 $(p\wedge\neg q)\vee p$ 化简成 $p$
- [ ] 能解释为什么前提为假时蕴含式恒真

```quiz
choice | 当 $p$ 为真、$q$ 为假时，$p\to q$ 的真值是 | 真 ;; 假 ;; 不确定 ;; 取决于上下文 | B | 蕴含式只有前件真后件假时为假。
blank | $\neg(p\lor q)$ 等值于 | $\neg p\land\neg q$ ;; 非p且非q | 德摩根律。
self | 说明为什么「$p\to q$」与它的逆否命题等值 | 两者真值表完全相同；$p\to q$ 等价于 $\neg p\lor q$，逆否命题是 $\neg q\to\neg p=q\lor\neg p$，相同 | 用真值表说明最稳。
```
