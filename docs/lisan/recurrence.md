---
level: 进阶
summary: 递推关系的建立、求解与常见模型：斐波那契、汉诺塔与线性递推。
tags: [递推, 特征方程, 进阶]
---

# 递推关系

> [!ABSTRACT]
> - 递推关系用前几项表示后一项，是描述离散过程的自然工具。
> - 建立递推式先想「最后一步怎么来」。
> - 常系数线性递推可用特征方程求解。

## 一、建立递推关系

```defs
定义 | 递推关系 | $a_n$ 与前面若干项之间的关系式，如 $a_n=2a_{n-1}+1$
定义 | 初始条件 | 确定数列所需的开头几项
注意 | 阶数 | 递推式中涉及前几项，就是几阶递推
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 552 314.27" width="552" height="314.27" style="max-width:552px"><g transform="translate(-64,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">T(n) = 2T(n/2) + n 的展开树</text></g>
<g transform="translate(-64,7.05)"><rect x="90" y="54" width="410" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="295" y="76.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n</text></g>
<g transform="translate(-64,7.05)"><text x="538" y="77" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">合计 n</text></g>
<g transform="translate(-64,7.05)"><rect x="90" y="108" width="200" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="190" y="130.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/2</text></g>
<g transform="translate(-64,7.05)"><rect x="300" y="108" width="200" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="400" y="130.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/2</text></g>
<g transform="translate(-64,7.05)"><text x="538" y="131" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">合计 n</text></g>
<g transform="translate(-64,7.05)"><rect x="90" y="162" width="95" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="137.5" y="184.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/4</text></g>
<g transform="translate(-64,7.05)"><rect x="195" y="162" width="95" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="242.5" y="184.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/4</text></g>
<g transform="translate(-64,7.05)"><rect x="300" y="162" width="95" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="347.5" y="184.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/4</text></g>
<g transform="translate(-64,7.05)"><rect x="405" y="162" width="95" height="36" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-64,7.05)"><text x="452.5" y="184.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">n/4</text></g>
<g transform="translate(-64,7.05)"><text x="538" y="185" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">合计 n</text></g>
<g transform="translate(-64,7.05)"><text x="300" y="218" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">⋯⋯  共 log₂n 层  ⋯⋯</text></g>
<g transform="translate(-64,7.05)"><text x="538" y="218" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">每层都是 n</text></g>
<g transform="translate(-64,7.05)"><line x1="80" y1="238" x2="600" y2="238" stroke="var(--border-strong)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-64,7.05)"><text x="300" y="262" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">T(n) = n × log₂n = Θ(n log n)</text></g>
<g transform="translate(-64,7.05)"><text x="300" y="288" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">归并排序正是这个式子；换成 2T(n/2)+1 则每层减半，结果是 Θ(n)</text></g></svg>
```

```math
label: 斐波那契递推
F_0=0,\ F_1=1,\quad F_n=F_{n-1}+F_{n-2}\ (n\ge2)
```

```example
title: 汉诺塔的递推
step: 把 $n$ 个盘子从 A 移到 C，借助 B
step: 先把上面 $n-1$ 个移到 B，需 $a_{n-1}$ 步
step: 把最大盘移到 C，需 1 步；再把 $n-1$ 个从 B 移到 C，需 $a_{n-1}$ 步
step: 所以 $a_n=2a_{n-1}+1$，$a_1=1$
answer: 解得 $a_n=2^n-1$
```

> [!TIP] 建立递推的四字诀：看最后一步
> 问自己「第 $n$ 个状态由哪个更小的状态转移而来」，把转移方式列全，就得到递推式。这和动态规划的思路一致。

## 二、求解常系数线性递推

```defs
方法 | 特征方程 | 对 $a_n=c_1a_{n-1}+c_2a_{n-2}$，写特征方程 $r^2-c_1r-c_2=0$
注意 | 通解形式 | 两个不同根 $r_1,r_2$ 时 $a_n=A r_1^n+B r_2^n$，再用初始条件定常数
注意 | 重根 | 重根 $r$ 时通解为 $a_n=(A+Bn)r^n$
```

```math
label: 二阶线性递推的特征方程
a_n=c_1a_{n-1}+c_2a_{n-2}\ \Longleftrightarrow\ r^2=c_1r+c_2
```

```example
title: 用特征方程解斐波那契数列
step: $F_n=F_{n-1}+F_{n-2}$，特征方程 $r^2=r+1$
step: 两根 $r_1=\dfrac{1+\sqrt5}{2}$，$r_2=\dfrac{1-\sqrt5}{2}$
step: 通解 $F_n=Ar_1^n+Br_2^n$
step: 代入 $F_0=0,F_1=1$ 定出 $A,B$
answer: 得到斐波那契数列的通项公式（比内公式）
```

## 三、常见模型

```defs
模型 | 等比型 | $a_n=qa_{n-1}$，解为 $a_n=a_0q^n$
模型 | 非齐次型 | $a_n=qa_{n-1}+d$，先求特解再叠加齐次解
模型 | 计数型 | 走楼梯、铺砖、股票买卖等问题，按最后一步分类
```

```example
title: 走楼梯问题
step: 每次可走 1 阶或 2 阶，问走上 $n$ 阶有多少种走法
step: 最后一步要么从第 $n-1$ 阶走 1 阶上来，要么从第 $n-2$ 阶走 2 阶上来
step: 所以 $a_n=a_{n-1}+a_{n-2}$
step: 初始 $a_1=1$，$a_2=2$
answer: 这是斐波那契型递推
```

> [!CAUTION] 初始条件必须与递推式匹配
> 如果递推式从 $n\ge2$ 开始，就必须给 $a_0,a_1$ 或 $a_1,a_2$。初始条件错位会导致整个数列平移。

## 四、特征方程法：一步到位

常系数线性递推 $a_n=c_1a_{n-1}+c_2a_{n-2}$ 的通解由特征方程 $r^2=c_1r+c_2$ 的根决定：

```math
label: 二阶常系数递推的通解
r_1\ne r_2:\ a_n=A r_1^n+B r_2^n;\qquad
r_1=r_2=r:/ a_n=(A+Bn)r^n
```

```example
title: 斐波那契的通项
step: $a_n=a_{n-1}+a_{n-2}$，特征方程 $r^2=r+1$
step: 根为 $\phi=\dfrac{1+\sqrt5}{2}$，$\psi=\dfrac{1-\sqrt5}{2}$
step: 由 $a_0=0,a_1=1$ 定出 $A=\dfrac{1}{\sqrt5}$，$B=-\dfrac{1}{\sqrt5}$
answer: $a_n=\dfrac{1}{\sqrt5}\left(\phi^n-\psi^n\right)$
```

非齐次递推（右边是多项式、指数、$n$ 的幂）用「待定特解」：右边是 $d^n$ 就试 $Cn d^n$（若 $d$ 是特征根则乘 $n$），右边是 $k$ 次多项式就试同次多项式。

> [!TIP] 先猜再验
> 递推题允许「猜通项再归纳证明」。猜出来用数学归纳法验证，比硬推特征方程快得多。

- 一阶递推 $a_n=pa_{n-1}+q$ 可化为等比：令 $b_n=a_n-\dfrac{q}{1-p}$。
- 递推的初值个数要等于阶数，否则解不唯一。

**特征方程法走一遍，连重根情形一起。**

```example
title: 斐波那契的通项
step: $F_n=F_{n-1}+F_{n-2}$，特征方程 $x^2=x+1$
step: 根 $x_{1,2}=\dfrac{1\pm\sqrt5}{2}$，记 $\varphi=1.618\ldots$，$\psi=-0.618\ldots$
step: 通解 $F_n=A\varphi^n+B\psi^n$，代入 $F_0=0,F_1=1$ 得 $A=-B=\dfrac{1}{\sqrt5}$
step: $F_n=\dfrac{\varphi^n-\psi^n}{\sqrt5}$
answer: 因为 $\lvert\psi\rvert<1$，$n$ 稍大时 $F_n$ 就是 $\dfrac{\varphi^n}{\sqrt5}$ 四舍五入——$F_{10}=55$，$\varphi^{10}/\sqrt5=55.0036$ ✓
```

**重根时要补一个 $n$ 的因子：**

```text
特征根 r 是 k 重根 → 通解里出现 r^n, n·r^n, n²·r^n, …, n^(k-1)·r^n

例：a_n = 4a_{n-1} − 4a_{n-2}，特征方程 (x−2)²=0
    通解 a_n = (A + Bn)·2^n，而不是 A·2^n + B·2^n（那只有一个自由度）
```

**这和微分方程里重根要乘 $x$ 是同一回事**，也和前面 Jordan 块里出现 $te^{\lambda t}$ 是同一个现象——**三处的根源都是"特征空间维数不够，要补广义解"。**

**主定理给渐近阶，不用解出通项：**

| 递推 | 比较 | 结果 |
| --- | --- | --- |
| $T(n)=2T(n/2)+n$ | 两边同阶 | $\Theta(n\log n)$，归并排序 |
| $T(n)=2T(n/2)+1$ | 分治占优 | $\Theta(n)$，树的遍历 |
| $T(n)=T(n/2)+1$ | 合并占优 | $\Theta(\log n)$，二分查找 |
| $T(n)=7T(n/2)+n^2$ | 分治占优 | $\Theta(n^{\log_2 7})\approx\Theta(n^{2.81})$，Strassen |

**最后一行就是 Strassen 矩阵乘法为什么快于 $n^3$**：把 8 次乘法减到 7 次，指数从 3 降到 2.81。**看起来只省了一次，但它在递推里被放大成了指数上的差别。**

## 五、自测清单

- [ ] 能用特征方程法解二阶常系数递推并定出系数
- [ ] 能对非齐次递推正确设出特解形式（含共振时乘 $n$）
- [ ] 能猜出通项后用归纳法证明

```quiz
choice | 汉诺塔递推式为 $a_n=2a_{n-1}+1$，$a_1=1$，则 $a_3=$ | 5 ;; 7 ;; 9 ;; 15 | B | $a_2=3$，$a_3=2\times3+1=7$。
blank | 斐波那契递推式是 $F_n=$ | $F_{n-1}+F_{n-2}$ ;; F(n-1)+F(n-2) | 前两项之和。
self | 说明建立递推式时「看最后一步」的思路 | 把第 $n$ 个状态按最后一次转移的方式分类，每类对应更小的状态 | 与动态规划的状态转移思路相同。
```
