---
level: 进阶
summary: 把「无限接近」写成精确不等式：数列极限的 ε-N 语言与函数极限的 ε-δ 语言。
tags: [极限, 证明, 严格定义]
---

# 极限的严格语言：ε-N 与 ε-δ

> [!ABSTRACT]
> - ε 是你指定的误差范围，无论多小，都能找到足够靠后的项或足够近的点。
> - 数列极限用 N 描述「多靠后」，函数极限用 δ 描述「多近」。
> - 证明的核心是：从 $\varepsilon$ 出发，反推出 $N$ 或 $\delta$。

## 一、数列极限的 ε-N 定义

```defs
定义 | 数列极限 | 对任意 $\varepsilon>0$，存在整数 $N$，使 $n>N$ 时 $|a_n-L|<\varepsilon$
定义 | ε 的含义 | 预先给定的误差上限，可以任意小
定义 | N 的含义 | 项数门槛，超过它之后所有项都落进误差范围
注意 | 关键量词 | 先给 ε，再找 N；N 一般依赖于 ε
```

```math
label: ε-N 定义
\lim_{n\to\infty}a_n=L\quad\Longleftrightarrow\quad \forall\varepsilon>0,\ \exists N,\ n>N\Rightarrow|a_n-L|<\varepsilon
```

```example
title: 证明 $\lim\limits_{n\to\infty}\frac1n=0$
step: 任给 $\varepsilon>0$
step: 要使 $\left|\frac1n-0\right|=\frac1n<\varepsilon$，只需 $n>\frac1\varepsilon$
step: 取 $N=\left\lfloor\frac1\varepsilon\right\rfloor$，则当 $n>N$ 时不等式成立
answer: 由定义得 $\lim\limits_{n\to\infty}\frac1n=0$
```

> [!TIP] 证明的标准套路
> 1. 任给 $\varepsilon>0$；2. 解不等式 $|a_n-L|<\varepsilon$，找出对 $n$ 的要求；3. 取一个满足要求的 $N$；4. 验证。四步写完，证明就完整。

## 二、函数极限的 ε-δ 定义

```defs
定义 | 函数极限 | 对任意 $\varepsilon>0$，存在 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$
注意 | 去心 | $0<|x-x_0|$ 排除了 $x=x_0$ 本身，极限不看该点
注意 | δ 依赖于 ε | 通常 ε 越小，需要的 δ 也越小
```

```math
label: ε-δ 定义
\lim_{x\to x_0}f(x)=A\quad\Longleftrightarrow\quad \forall\varepsilon>0,\ \exists\delta>0,\ 0<|x-x_0|<\delta\Rightarrow|f(x)-A|<\varepsilon
```

```example
title: 证明 $\lim\limits_{x\to2}(3x+1)=7$
step: 任给 $\varepsilon>0$
step: $|(3x+1)-7|=3|x-2|$
step: 要使 $3|x-2|<\varepsilon$，只需 $|x-2|<\varepsilon/3$
step: 取 $\delta=\varepsilon/3$
answer: 当 $0<|x-2|<\delta$ 时 $|f(x)-7|<\varepsilon$，极限成立
```

## 三、常见误区

> [!CAUTION] ε 不能依赖于某个特定的 x
> 证明中要先固定 ε，再找对所有满足条件的 x 都成立的 δ。如果 δ 里还留着 x，证明就是无效的。

```math
label: 有界与收敛的区别
\text{收敛}\Rightarrow\text{有界},\qquad \text{有界}\nRightarrow\text{收敛}\quad(\text{如 }a_n=(-1)^n)
```


## 四、ε 论证的写作模板

严格证明极限不是「感觉它趋于」，而是**给定 ε 造出 δ**。写作模板固定：

```defs
开头 | 任取 | 「任给 $\varepsilon>0$」
构造 | 找 δ | 「取 $\delta=\min\{1,\varepsilon/3\}$」——先给答案，再验算
验证 | 代入放缩 | 「当 $0<|x-x_0|<\delta$ 时，$|f(x)-A|\le 3|x-x_0|<\varepsilon$」
收尾 | 结论 | 「故 $\lim f(x)=A$」
```

放缩常用的三条不等式：

```math
|\sin x|\le|x|,\qquad \big||a|-|b|\big|\le|a-b|,\qquad
|a_1+\cdots+a_n|\le|a_1|+\cdots+|a_n|
```

```example
title: 证明 $\lim\limits_{x\to2}(3x-1)=5$
step: 任给 $\varepsilon>0$，要 $|3x-1-5|=3|x-2|<\varepsilon$
step: 只需 $|x-2|<\varepsilon/3$
step: 取 $\delta=\varepsilon/3>0$
answer: 当 $0<|x-2|<\delta$ 时 $|f(x)-5|<\varepsilon$，故极限为 5
```

- $\delta$ 依赖 $\varepsilon$，但**不能**依赖 $x$。
- 出现 $\min\{1,\dots\}$ 是为了把 $|x-x_0|$ 限制在有界范围里，方便放缩。


## 五、自测清单

- [ ] 能按「任取 ε → 构造 δ → 验证 → 结论」四步写出一个 ε-δ 证明
- [ ] 能解释为什么 δ 允许依赖 ε、但不允许依赖 x
- [ ] 能说明 $\min\{1,\varepsilon/3\}$ 里那个 1 的作用

```quiz
choice | 在 ε-N 定义中，N 通常依赖于什么 | 只依赖于数列 ;; 依赖于 ε ;; 依赖于 n ;; 不依赖任何量 | B | 给定 ε 后才确定 N。
blank | 函数极限的 ε-δ 定义中，$0<\|x-x_0\|$ 的作用是 | 排除 x=x0 本身 ;; 去心 | 极限只看附近，不看该点。
self | 用 ε-N 语言写出 $\lim_{n\to\infty}a_n=L$ | 对任意 $\varepsilon>0$，存在 N，使 $n>N$ 时 $\|a_n-L\|<\varepsilon$ | 注意量词顺序：先 ε 后 N。
```
