---
level: 衔接
summary: 高中数学会算，大学数学要懂为什么。这一页讲清三个转变，并给出第一把钥匙：极限。
tags: [衔接, 学习方法, 函数]
---

# 从高中数学到大学数学：变了什么

> [!ABSTRACT]
> - 高中重在**按公式算出结果**，大学重在**从定义推出结果**。
> - 三个变化：从有限到无限、从常量到变化率、从一个变量到多个变量。
> - 别急着刷题，先把「定义说了什么」翻译成自己的话。

## 一、三个真正的转变

高中最常问「答案是多少」，大学最常问「为什么是这个答案」。

```defs
定义 | 高中数学 | 给定公式，代入计算，追求速度和准确率
定义 | 大学数学 | 从定义和条件出发，推导结论，追求逻辑完整性
注意 | 衔接关键 | 高中会的工具仍是基础，但使用工具前要先确认条件
```

```math
label: 大学数学最常见的思维动作
\text{具体问题} \xrightarrow{\text{抽象}} \text{定义} \xrightarrow{\text{推理}} \text{结论} \xrightarrow{\text{验证}} \text{回到问题}
```

```example
title: 从平均速度到瞬时速度
step: 高中：汽车两小时走一百二十公里，平均速度是 $120/2=60$ 公里每小时
step: 大学：如果想知道「第十秒那一刻」的速度，必须取一个越来越短的时间段
step: 让时间间隔 $\Delta t \to 0$，平均速度的极限就是瞬时速度
answer: 极限 $\displaystyle v=\lim_{\Delta t\to 0}\frac{\Delta s}{\Delta t}$，这就是导数
```

> [!TIP] 第一周最重要的习惯
> 每学一个新概念，先问三句话：**它定义在什么对象上？它想衡量什么？什么时候能用？** 这三句话能挡掉大半的公式误用。

## 二、函数的视角也要升级

高中把函数看成 $y=f(x)$ 的对应关系；大学更强调「定义域 + 对应法则」这个整体。

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 552 300.27" width="552" height="300.27" style="max-width:552px"><g transform="translate(-24,5.05)"><text x="300" y="22" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">同一个函数，两种看法</text></g>
<g transform="translate(-24,5.05)"><ellipse cx="145" cy="150" rx="78" ry="104" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-24,5.05)"><ellipse cx="455" cy="150" rx="78" ry="104" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-24,5.05)"><text x="145" y="38" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">定义域 D</text></g>
<g transform="translate(-24,5.05)"><text x="455" y="38" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">值域（含在陪域里）</text></g>
<g transform="translate(-24,5.05)"><circle cx="145" cy="88" r="3.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="455" cy="92" r="3.4" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><line x1="152" y1="88" x2="442.75" y2="91.93" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-24,5.05)"><path d="M 448 92 L 441.46 94.51 L 441.54 89.32 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="145" cy="122" r="3.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="455" cy="140" r="3.4" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><line x1="152" y1="122" x2="442.76" y2="139.68" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-24,5.05)"><path d="M 448 140 L 441.35 142.2 L 441.67 137.01 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="145" cy="168" r="3.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="455" cy="140" r="3.4" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><line x1="152" y1="168" x2="442.77" y2="140.49" stroke="var(--amber)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-24,5.05)"><path d="M 448 140 L 441.77 143.2 L 441.28 138.03 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="145" cy="205" r="3.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><circle cx="455" cy="196" r="3.4" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><line x1="152" y1="205" x2="442.75" y2="196.16" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-24,5.05)"><path d="M 448 196 L 441.58 198.79 L 441.42 193.6 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,5.05)"><text x="300" y="76" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">每个输入恰好一个输出</text></g>
<g transform="translate(-24,5.05)"><text x="300" y="162" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle">两个不同输入可以指向同一个输出</text></g>
<g transform="translate(-24,5.05)"><text x="300" y="232" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">不要求「有公式」，也不要求「能画出来」</text></g>
<g transform="translate(-24,5.05)"><text x="300" y="276" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">高中把函数当公式，大学把它当「集合之间的对应」——分段、递归、只存在而写不出的函数都合法</text></g></svg>
```

```defs
定义 | 函数 | 给定集合 $D$，对每个 $x\in D$ 都有唯一的 $y$ 与之对应，记作 $f:D\to\mathbb{R}$
定义 | 定义域 | 自变量的允许范围，做题第一步就要检查它
定义 | 值域 | 所有可能的函数值组成的集合
```

```math
label: 分段函数的写法
f(x)=\begin{cases}x^2, & x\ge 0,\\ -x, & x<0.\end{cases}
```

> [!WARNING] 高中习惯带来的坑
> 高中常默认定义域是全体实数；大学里 $\sqrt{x}$、$\ln x$、$\frac{1}{x}$ 都会自动缩小定义域。**先写定义域，再谈单调和极值。**

## 三、怎么学这门课

1. **定义先于例题**：读定义时举一个正例和一个反例。
2. **例题遮住答案自己做**：卡住时看第一步，不要一口气看完。
3. **每章画一张题型地图**：把「题目长什么样 → 用什么方法」对应起来。
4. **错题写清原因**：是定义没记住、条件没检查，还是计算出错。

## 四、怎么读一条数学定义

大学教材的定义几乎都是同一个骨架：**先划定对象，再给条件，最后下结论**。读的时候拿笔把这三段分开，符号就不再吓人。

```defs
对象 | 定义的开头 | 「设 $f$ 在 $x_0$ 的某去心邻域内有定义」——先说清在哪儿谈
条件 | 定义的中段 | 「对任意 $\varepsilon>0$，存在 $\delta>0$」——条件常以量词开头
结论 | 定义的结尾 | 「当 $0<|x-x_0|<\delta$ 时，有 $|f(x)-A|<\varepsilon$」——条件满足后必然发生的事
```

```math
label: 把「极限」按三段拆开
\underbrace{\forall\varepsilon>0\ \exists\delta>0}_{\text{条件}}\quad
\underbrace{0<|x-x_0|<\delta}_{\text{前提}}\;\Rightarrow\;
\underbrace{|f(x)-A|<\varepsilon}_{\text{结论}}
```

> [!TIP] 量词顺序不能换
> 「$\forall\varepsilon\exists\delta$」是我先给你误差、你再找邻域；换成「$\exists\delta\forall\varepsilon$」就变成「有一个邻域能对付所有误差」，含义完全不同。

- 看到定义先问：对象是什么？条件有几个？结论是哪一句？
- 定理的每个条件都要能举出「去掉它就失败」的反例，否则不算读懂。

**拿一条定义练手。** 「$f$ 在 $x_0$ 连续」的完整写法是：

$$\forall \varepsilon>0,\ \exists \delta>0,\ \text{使得 } |x-x_0|<\delta \Rightarrow |f(x)-f(x_0)|<\varepsilon$$

按上面的读法拆开：

| 成分 | 这条定义里是什么 | 去掉会怎样 |
| --- | --- | --- |
| 量词顺序 | 先任给 $\varepsilon$，再找 $\delta$ | 顺序反过来就变成了「一致连续」 |
| 主语 | 是 $f$ 在**某一点**的性质 | 不是整条曲线的性质 |
| 结论 | $\lvert f(x)-f(x_0)\rvert$ 可以任意小 | 注意这里要用到 $f(x_0)$ 本身 |
| 隐含条件 | $f$ 在 $x_0$ **有定义** | 没定义就谈不上连续 |

**和「极限存在」比一比，差别只在最后两行**：极限用的是去心邻域，不要求 $f(x_0)$ 存在；连续要求 $f(x_0)$ 存在，而且极限值恰好等于它。

```example
title: 读定义读出一个反例
step: 取 $f(x)=\dfrac{\sin x}{x}$，在 $x=0$ 处没有定义
step: 极限存在：$\lim_{x\to 0}f(x)=1$
step: 但「连续」要求 $f(0)$ 存在且等于 1，而 $f(0)$ 根本没定义
answer: 所以它在 $0$ 处不连续，只是「可去间断」——补上 $f(0)=1$ 才连续
```

**这就是读定义的收益**：不是背下来，而是能当场造出满足一半条件的例子。能造反例，才算真读懂了。

## 五、自测清单

- [ ] 能把极限的 ε-δ 定义按「对象 / 条件 / 结论」三段拆开讲一遍
- [ ] 能说出「∀ε∃δ」与「∃δ∀ε」的区别，并各举一个生活化解释
- [ ] 能对「连续」「可导」两条定义指出它们的条件差在哪

```quiz
choice | 大学数学与高中数学最核心的区别是 | 只做更难的计算 ;; 从定义和条件出发推理 ;; 不再需要画图 ;; 只记更多公式 | B | 大学数学强调定义的准确使用与逻辑推导，计算仍是基础但不是全部。
blank | 函数 $f:D\to\mathbb{R}$ 中，$D$ 称为函数的什么 | 定义域 ;; 域 ;; domain | 先看定义域，再讨论函数的性质。
self | 用自己的话解释「瞬时速度是平均速度的极限」 | 取一串越来越短的时间间隔，平均速度趋于某个固定值，这个值就是瞬时速度 | 关键是「越来越短」和「趋于固定值」两层意思。
```
