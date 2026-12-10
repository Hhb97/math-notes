---
level: 进阶
summary: 生成函数把数列变成多项式或幂级数，用代数方法解决计数与递推。
tags: [生成函数, 递推, 进阶]
---

# 生成函数与递推求解

> [!ABSTRACT]
> - 生成函数把数列 $a_n$ 装进形式幂级数 $\sum a_n x^n$。
> - 递推关系变成函数方程，解出函数再展开回数列。
> - 卷积对应乘法，这是生成函数最强大的地方。

## 一、生成函数的概念

```defs
定义 | 普通生成函数 | $A(x)=\sum_{n\ge0}a_nx^n$，把数列编码为形式幂级数
注意 | 形式幂级数 | 这里不关心收敛，只关心系数运算
注意 | 系数提取 | $[x^n]A(x)$ 表示 $x^n$ 的系数 $a_n$
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 544 350.27" width="544" height="350.27" style="max-width:544px"><g transform="translate(-28,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">每个物品一个多项式，乘起来就是全部方案</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="50" width="140" height="46" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="114" y="77.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">1 元硬币</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="70" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">任意多枚</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="88" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">1 + x + x² + x³ + …</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="106" width="140" height="46" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="114" y="133.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">2 元硬币</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="126" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">任意多枚</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="144" font-size="12" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">1 + x² + x⁴ + x⁶ + …</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="162" width="140" height="46" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="114" y="189.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">5 元硬币</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="182" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">最多一枚</text></g>
<g transform="translate(-28,7.05)"><text x="196" y="200" font-size="12" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">1 + x⁵</text></g>
<g transform="translate(-28,7.05)"><line x1="44" y1="222" x2="556" y2="222" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><text x="300" y="246" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">三式相乘，xⁿ 的系数就是「凑出 n 元」的方案数</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="272" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">凑 6 元：展开后 x⁶ 的系数是 5</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="294" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">1×6 · 1×4+2 · 1×2+2×2 · 2×3 · 1+5</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="324" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">「约束」直接写进每个因子里——这是生成函数最省事的地方</text></g></svg>
```

```math
label: 常用生成函数
\frac{1}{1-x}=\sum_{n\ge0}x^n,\qquad \frac{1}{(1-x)^2}=\sum_{n\ge0}(n+1)x^n
```

```example
title: 从生成函数读回数列
step: $A(x)=\dfrac{1}{1-2x}$
step: 展开为 $\sum_{n\ge0}(2x)^n=\sum_{n\ge0}2^nx^n$
answer: 数列为 $a_n=2^n$
```

> [!TIP] 为什么叫「生成」
> 函数像一台机器，展开后「生成」出整个数列。原本要逐项递推，现在可以整体处理。

## 二、用生成函数解递推

```defs
方法 | 三步法 | 设 $A(x)$ → 把递推乘以 $x^n$ 求和 → 解出 $A(x)$ 并展开
注意 | 下标对齐 | 求和时要小心递推的适用范围，必要时单独处理前几项
注意 | 初值代入 | 已知初值决定分子中的多项式
```

```math
label: 递推到函数方程的转化
a_n=2a_{n-1}\ (n\ge1),\ a_0=1\ \Rightarrow\ A(x)=1+2xA(x)
```

```example
title: 解斐波那契递推
step: $F_0=0,F_1=1,F_n=F_{n-1}+F_{n-2}$
step: 设 $F(x)=\sum F_nx^n$，乘以 $x^n$ 求和
step: 得 $F(x)=x+xF(x)+x^2F(x)$
step: 解出 $F(x)=\dfrac{x}{1-x-x^2}$
answer: 展开即可得到斐波那契数列的通项
```

## 三、卷积与计数

```defs
定义 | 卷积 | $c_n=\sum_{k=0}^n a_kb_{n-k}$ 对应生成函数乘积 $C(x)=A(x)B(x)$
注意 | 组合意义 | 把两类选择拼起来，总大小分配为 $k$ 与 $n-k$
```

```math
label: 卷积公式
[x^n]\big(A(x)B(x)\big)=\sum_{k=0}^{n}a_kb_{n-k}
```

```example
title: 用卷积数方案
step: 用 1 元硬币和 2 元硬币凑出 $n$ 元
step: 1 元生成函数 $\frac{1}{1-x}$，2 元生成函数 $\frac{1}{1-x^2}$
step: 总生成函数 $G(x)=\dfrac{1}{(1-x)(1-x^2)}$
answer: $[x^n]G(x)$ 就是方案数
```

> [!CAUTION] 普通生成函数与指数生成函数别混
> 排列问题（有顺序）通常用指数生成函数 $\sum a_n\frac{x^n}{n!}$；组合问题用普通生成函数。

## 四、把「选择」翻译成「乘法」

生成函数的核心动作只有一个：**一个选择对应一个因子，多种选择对应因子相加，独立选择对应因子相乘**。

| 组合场景 | 因子 |
| --- | --- |
| 选 $k$ 个（$k$ 任意） | $1+x+x^2+\cdots=\dfrac1{1-x}$ |
| 最多选 1 个 | $1+x$ |
| 至少选 1 个 | $x+x^2+\cdots=\dfrac{x}{1-x}$ |
| 恰好选 $k$ 个 | $\dbinom{n}{k}x^k$（从 $(1+x)^n$ 取） |

```math
label: 用生成函数解递推
A(x)=\sum_{n\ge0}a_nx^n;\qquad
a_n=a_{n-1}+a_{n-2}\Rightarrow A(x)=\frac{a_0+(a_1-a_0)x}{1-x-x^2}
```

然后做部分分式分解，把 $\dfrac{1}{1-x-x^2}$ 拆成两个几何级数之和，系数就是通项——这就是斐波那契通项的另一种推法。

```example
title: 邮票问题
step: 用 1 分、2 分、5 分邮票凑 $n$ 分，方案数
step: 生成函数 $\dfrac{1}{(1-x)(1-x^2)(1-x^5)}$
step: 展开后 $x^n$ 的系数就是方案数
answer: 系数即答案，可用部分分式或递推求
```

> [!TIP] 指数生成函数
> 涉及「排列」而非「组合」时改用 $\sum a_n\dfrac{x^n}{n!}$，乘法自动处理去重，例如 $\left(e^x\right)^k=e^{kx}$ 对应「分成 $k$ 组再排列」。

- 卷积对应「先分堆再合并」，这是生成函数乘法的组合意义。
- 求系数时先化简成部分分式，再套几何级数展开。

**用生成函数解一个递推，看它为什么比猜通项可靠。** 解 $a_n=3a_{n-1}-2a_{n-2}$，$a_0=1,a_1=3$：

```example
title: 生成函数解递推的四步
step: 设 $A(x)=\sum_{n\ge0}a_nx^n$，用递推式两边乘 $x^n$ 求和
step: 整理得 $A(x)(1-3x+2x^2)=a_0+(a_1-3a_0)x=1$
step: 分解分母：$1-3x+2x^2=(1-x)(1-2x)$，部分分式 $A(x)=\dfrac{-1}{1-x}+\dfrac{2}{1-2x}$
step: 展开：$\dfrac{1}{1-cx}=\sum c^nx^n$，于是 $a_n=-1+2\cdot 2^n=2^{n+1}-1$
answer: 验算 $a_0=1,a_1=3,a_2=7$ ✓。全程机械操作，不用猜形式
```

**和特征方程法比，差别在哪？**

| | 特征方程法 | 生成函数 |
| --- | --- | --- |
| 齐次线性递推 | 快，推荐 | 也行，稍绕 |
| **带非齐次项** | 要猜特解形式 | **直接加进去，不用猜** |
| **非常系数** | 基本不行 | 常常还能做 |
| 组合恒等式 | 不适用 | **主力工具** |

**第二行最能体现差距。** 解 $a_n=2a_{n-1}+n$ 时，特征方程法要猜特解是 $An+B$ 的形式；生成函数直接把 $\sum nx^n=\dfrac{x}{(1-x)^2}$ 加到方程里，一路算下去。

**几个必须记住的展开式：**

```text
1/(1−x)       = 1 + x + x² + x³ + ⋯
1/(1−x)²      = 1 + 2x + 3x² + 4x³ + ⋯      系数是 n+1
1/(1−x)ᵏ      = Σ C(n+k−1, k−1) xⁿ          正是重复组合
(1+x)ⁿ        = Σ C(n,k) xᵏ                 二项式
```

**第三行把计数和生成函数接上了**：重复组合的公式，本质就是 $1/(1-x)^k$ 的展开系数——**两套看似无关的工具，在这里是同一个式子。**

## 五、自测清单

- [ ] 能把「最多选 1 个 / 至少选 1 个 / 任意个」分别翻译成生成函数因子
- [ ] 能用 $\dfrac{1}{1-x-x^2}$ 的部分分式推出斐波那契通项
- [ ] 能说明生成函数乘法为什么对应「先分堆再合并」

```quiz
choice | $[x^n]A(x)$ 表示 | 第 n 项系数 ;; 导数值 ;; 积分值 ;; n 的阶乘 | A | 系数提取记号。
blank | 生成函数中，数列卷积对应函数的什么 | 乘法 ;; product | 卷积定理。
self | 说出用生成函数解递推的三步 | 设生成函数；乘 $x^n$ 求和得到函数方程；解出函数并展开取系数 | 关键是把递推整体化。
```
