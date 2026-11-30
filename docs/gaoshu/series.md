---
level: 进阶
summary: 从数项级数的敛散性判别，到幂级数的收敛半径与函数展开。
tags: [级数, 幂级数, 判别法]
---

# 级数与幂级数

> [!ABSTRACT]
> - 级数研究「无穷多项相加」是否有确定的和。
> - 数项级数先做必要条件检查，再用比较、比值、根值等判别法。
> - 幂级数要先求收敛半径，再在收敛区间内讨论和函数。

## 一、数项级数

```defs
定义 | 级数 | $\sum_{n=1}^{\infty}u_n$ 是部分和数列 $S_n=u_1+\cdots+u_n$ 的极限
定义 | 收敛 | 若 $S_n$ 有有限极限 $S$，则级数收敛，和为 $S$
性质 | 必要条件 | 若级数收敛，则 $\lim_{n\to\infty}u_n=0$；反过来不成立
注意 | 调和级数 | $\sum\frac1n$ 的通项趋于零，但级数发散
```

```math
label: 两个经典级数
\sum_{n=0}^{\infty}q^n=\frac{1}{1-q}\quad(|q|<1),\qquad \sum_{n=1}^{\infty}\frac{1}{n^p}\ \text{在 }p>1\text{ 时收敛}
```

```example
title: 用比值判别法判断
step: 判断 $\sum_{n=1}^{\infty}\dfrac{n}{2^n}$ 的敛散性
step: 计算比值 $\rho=\lim\limits_{n\to\infty}\dfrac{u_{n+1}}{u_n}=\lim\limits_{n\to\infty}\dfrac{n+1}{2n}=\dfrac12$
step: $\rho<1$，满足比值判别法的收敛条件
answer: 该级数收敛
```

> [!TIP] 判别法选择顺序
> 先看通项是否趋于零（必要条件）→ 正项级数用比较或比值 → 交错级数用莱布尼茨判别法 → 一般情况考虑绝对收敛。

## 二、幂级数

```defs
定义 | 幂级数 | $\sum_{n=0}^{\infty}a_n(x-x_0)^n$，其中 $x_0$ 是中心
定义 | 收敛半径 | 使级数收敛的 $|x-x_0|$ 的上界 $R$
注意 | 端点单独看 | 收敛区间端点必须单独代入判断，不能直接包含
```

```math
label: 收敛半径（比值法）
R=\lim_{n\to\infty}\left|\frac{a_n}{a_{n+1}}\right|,\quad \text{当该极限存在时}
```

```example
title: 求幂级数的收敛半径
step: 考虑 $\sum\limits_{n=0}^{\infty}\dfrac{x^n}{n!}$
step: 系数 $a_n=\frac1{n!}$，$a_{n+1}=\frac{1}{(n+1)!}$
step: $R=\lim\limits_{n\to\infty}\left|\frac{a_n}{a_{n+1}}\right|=\lim(n+1)=+\infty$
answer: 收敛半径 $R=+\infty$，对一切实数 $x$ 都收敛
```

## 三、常见函数的展开

```math
label: 三个必须记住的展开式
e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!},\qquad \sin x=\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n+1}}{(2n+1)!}
\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n\quad(|x|<1)
```

```example
title: 用已知展开求新展开
step: 求 $\dfrac{1}{1+x^2}$ 的幂级数展开
step: 在 $\frac{1}{1-t}=\sum t^n$ 中令 $t=-x^2$
step: 得到 $\sum(-1)^n x^{2n}$
answer: $\dfrac{1}{1+x^2}=\sum\limits_{n=0}^{\infty}(-1)^n x^{2n}$，收敛区间为 $|x|<1$
```

> [!CAUTION] 通项趋于零不能推出收敛
> 调和级数 $\sum\frac1n$ 是最经典的反例。必要条件只是「不收敛的级数一定通项不趋于零」，不能反过来用。

```quiz
choice | 级数 $\sum\frac1n$ 的敛散性 | 收敛 ;; 发散 ;; 条件收敛 ;; 无法判断 | B | 调和级数发散，尽管通项趋于零。
blank | $\sum_{n=0}^{\infty}q^n=\frac{1}{1-q}$ 成立的条件是 | $\\|q\\|<1$ ;; \|q\|<1 ;; |q|<1 | 公比绝对值小于 1 时等比级数收敛。
self | 说出比值判别法的结论 | 若 $\rho=\lim\|u_{n+1}/u_n\|<1$ 则收敛，$\rho>1$ 则发散，$\rho=1$ 时失效需换方法 | 注意 $\rho=1$ 时不能直接下结论。
```
