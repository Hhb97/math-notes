---
level: 进阶
summary: 偏序关系、哈斯图、格与布尔代数，从「先后次序」走向代数结构。
tags: [偏序, 格, 布尔代数]
---

# 偏序、格与布尔代数

> [!ABSTRACT]
> - 偏序只要求部分元素可比较，全序则任意两个都可比较。
> - 格是任意两元素都有最小上界和最大下界的偏序集。
> - 布尔代数把逻辑运算变成代数运算，是数字电路的基础。

## 一、偏序关系

```defs
定义 | 偏序 | 满足自反、反对称、传递的关系，记作 $\preceq$
定义 | 可比 | 若 $a\preceq b$ 或 $b\preceq a$，称两者可比
定义 | 全序 | 任意两个元素都可比的偏序
注意 | 典型例子 | 整除关系、集合包含关系都是偏序
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 308 314.22" width="308" height="314.22" style="max-width:308px"><g transform="translate(-10,-5)"><line x1="150" y1="34" x2="72" y2="116" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="150" y1="34" x2="150" y2="116" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="72" y1="116" x2="104" y2="196" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="150" y1="116" x2="104" y2="196" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="150" y1="116" x2="196" y2="196" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="104" y1="196" x2="150" y2="268" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><line x1="196" y1="196" x2="150" y2="268" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-10,-5)"><circle cx="150" cy="34" r="12" fill="var(--surface)" stroke="var(--accent)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="150" y="38" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">12</text></g>
<g transform="translate(-10,-5)"><circle cx="72" cy="116" r="12" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="72" y="120" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">4</text></g>
<g transform="translate(-10,-5)"><circle cx="150" cy="116" r="12" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="150" y="120" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">6</text></g>
<g transform="translate(-10,-5)"><circle cx="104" cy="196" r="12" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="104" y="200" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">2</text></g>
<g transform="translate(-10,-5)"><circle cx="196" cy="196" r="12" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="196" y="200" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">3</text></g>
<g transform="translate(-10,-5)"><circle cx="150" cy="268" r="12" fill="var(--surface)" stroke="var(--accent)" stroke-width="1.6"/></g>
<g transform="translate(-10,-5)"><text x="150" y="272" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">1</text></g>
<g transform="translate(-10,-5)"><text x="214" y="32" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="start">12 = 最大元</text></g>
<g transform="translate(-10,-5)"><text x="232" y="276" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="start">1 = 最小元</text></g>
<g transform="translate(-10,-5)"><text x="26" y="300" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">哈斯图省掉自反与传递的边，只画「紧邻」的覆盖关系</text></g></svg>
```

```math
label: 偏序的三条件
a\preceq a;\quad a\preceq b\ \text{且}\ b\preceq a\Rightarrow a=b;\quad a\preceq b\ \text{且}\ b\preceq c\Rightarrow a\preceq c
```

```example
title: 判断整除是否为偏序
step: 在正整数集上定义 $a\preceq b$ 当且仅当 $a\mid b$
step: 自反：$a\mid a$；反对称：$a\mid b$ 且 $b\mid a$ 则 $a=b$；传递显然
answer: 整除关系是偏序，但 $2$ 与 $3$ 不可比，所以不是全序
```

## 二、哈斯图与特殊元素

```defs
定义 | 哈斯图 | 省略自反与传递边，只画覆盖关系的偏序图
定义 | 极大元 | 没有比它更大的元素
定义 | 最大元 | 比所有元素都大
定义 | 上界 | 大于等于某子集所有元素的元素
注意 | 极大不唯一 | 最大元若存在则唯一，极大元可以有多个
```

```math
label: 几种特殊元素
\text{极大元}\ne\text{最大元};\qquad \text{极小元}\ne\text{最小元}
```

```example
title: 用哈斯图找最大元
step: 集合 $\{2,3,4,6,12\}$ 按整除关系排序
step: 12 被所有其他元素整除，即其他元素都 $\preceq 12$
answer: 12 是最大元；2 与 3 都是极小元
```

## 三、格与布尔代数

```defs
定义 | 格 | 任意两元素都有最小上界 $a\vee b$ 和最大下界 $a\wedge b$ 的偏序集
定义 | 分配格 | 满足 $\vee$ 对 $\wedge$ 的分配律
定义 | 布尔代数 | 有补元的分配格，记作 $(B,\vee,\wedge,\neg,0,1)$
注意 | 对应逻辑 | $\vee$ 对应或，$\wedge$ 对应且，$\neg$ 对应非
```

```math
label: 布尔代数的两条基本律
a\vee\neg a=1,\qquad a\wedge\neg a=0
```

```example
title: 集合的幂集是布尔代数
step: 取 $2^{\{1,2\}}=\{\varnothing,\{1\},\{2\},\{1,2\}\}$
step: 并集对应 $\vee$，交集对应 $\wedge$，补集对应 $\neg$
step: 全集是 $1$，空集是 $0$
answer: 幂集构成一个布尔代数
```

> [!CAUTION] 偏序图不是哈斯图
> 哈斯图要去掉自环和可由传递推出的边，只保留「覆盖」关系。画满所有边会让图难以辨认。

## 四、从偏序到布尔代数

三层结构依次加强：

```defs
偏序集 | 有自反、反对称、传递的关系 | 哈斯图表示
格 | 任意两元素都有上确界与下确界 | $\vee$、$\wedge$ 封闭
布尔代数 | 有补分配格 | 可对应逻辑运算与集合运算
```

```math
label: 格的分配律与补元
a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c);\qquad
a\vee a'=\mathbf{1},\quad a\wedge a'=\mathbf{0}
```

判定口诀：**先画哈斯图，再看「任意两点有没有最近公共上界、最远公共下界」**。有，就是格；再检查分配律，成立才是分配格。

```example
title: 幂集格是布尔代数
step: 取 $X=\{1,2\}$，$\mathcal{P}(X)$ 在 $\subseteq$ 下是偏序集
step: 任意两个子集的并与交就是上确界与下确界
step: 补元为 $A'=X-A$，且满足分配律
answer: $(\mathcal{P}(X),\cup,\cap,^c)$ 是布尔代数
```

> [!TIP] 布尔函数与范式
> 任何布尔函数都能写成「最小项之和」（析取范式）或「最大项之积」（合取范式），这也解释了为什么用与门、或门、非门就能搭出任何逻辑电路。

- 哈斯图只画覆盖关系，省掉自反与传递边。
- 最大元/最小元不一定存在；存在时唯一。

**从偏序到格，多的是两个运算。**

```text
偏序集：任意两元素可以"不可比"
格：    任意两元素都有唯一的上确界 ∨ 和下确界 ∧
```

```example
title: 一个是格，一个不是
step: 【是】$\lbrace 1,2,3,6\rbrace$ 按整除：$2\vee 3=6$（最小公倍数），$2\wedge 3=1$（最大公约数）
step: 　 任意两个都有，是格
step: 【不是】$\lbrace 1,2,3,4,6,12\rbrace$ 去掉 12 后，$4\vee 6$ 应是 12，但 12 不在集合里
step: 　 上确界不存在 → 不是格
answer: 格的要求不是"有上界"，而是"有**最小的**上界，且它在集合内"
```

**布尔代数是格再加三条：**

| 条件 | 含义 |
| --- | --- |
| 有界 | 有最大元 1 和最小元 0 |
| 分配 | $a\wedge(b\vee c)=(a\wedge b)\vee(a\wedge c)$ |
| 有补 | 每个 $a$ 有唯一 $a'$ 使 $a\vee a'=1$，$a\wedge a'=0$ |

**幂集 $\mathcal{P}(X)$ 在 $\subseteq$ 下是最典型的布尔代数**：$\vee$ 是并，$\wedge$ 是交，补就是集合的补。而命题逻辑在等值关系下也是——**这解释了为什么集合运算和逻辑联结词的定律长得一模一样**（德摩根律在两边都成立，不是巧合）。

**不分配的格确实存在：**

```text
五元素的"钻石格" M₃：0 < a,b,c < 1，a b c 互不可比
a∧(b∨c) = a∧1 = a
(a∧b)∨(a∧c) = 0∨0 = 0
a ≠ 0 → 不满足分配律
```

**这个例子说明「分配」是额外要求，不是格自带的。** 量子逻辑用的正是非分配格——**经典逻辑里理所当然的分配律，在那里不成立**，这也是量子力学"反直觉"的形式根源之一。

## 五、自测清单

- [ ] 能判断一个偏序集是不是格（任意两点是否有上确界与下确界）
- [ ] 能画出 $\{1,2,3,6\}$ 在整除关系下的哈斯图
- [ ] 能说明幂集格为什么是布尔代数

```quiz
choice | 偏序关系必须满足 | 自反、对称、传递 ;; 自反、反对称、传递 ;; 对称、传递 ;; 反自反、对称 | B | 这是偏序的定义。
blank | 格中两个元素的最小上界记作 | $a\vee b$ ;; a∨b | 最大下界记作 $a\wedge b$。
self | 说出极大元与最大元的区别 | 极大元没有更大的元素；最大元大于等于所有元素 | 最大元至多一个，极大元可以多个。
```
