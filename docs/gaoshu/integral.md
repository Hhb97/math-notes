---
level: 核心
summary: 不定积分是求导的逆运算。掌握基本积分表、换元法与分部积分法。
tags: [积分, 换元法, 分部积分]
---

# 不定积分与基本积分法

> [!ABSTRACT]
> - 不定积分求的是「谁的导数是被积函数」，结果必须带常数 $C$。
> - 三类方法：直接积分、换元积分、分部积分。
> - 检验方法很简单：把答案求导，看是否回到被积函数。

## 一、原函数与不定积分

```defs
定义 | 原函数 | 若 $F'(x)=f(x)$，则称 $F$ 是 $f$ 的一个原函数
定义 | 不定积分 | $f$ 的全体原函数，记作 $\int f(x)\,dx=F(x)+C$
注意 | 常数 $C$ | 两个原函数只相差常数，所以结果必须写 $+C$
```

```math
label: 基本积分表（与导数表对应）
\int x^n dx=\frac{x^{n+1}}{n+1}+C\ (n\ne-1),\quad \int\frac1x dx=\ln|x|+C
\int e^x dx=e^x+C,\quad \int\sin x\,dx=-\cos x+C,\quad \int\cos x\,dx=\sin x+C
```

```example
title: 直接积分并检验
step: 求 $\int (3x^2+2x)\,dx$
step: 逐项积分：$3\cdot\frac{x^3}{3}+2\cdot\frac{x^2}{2}$
step: 化简得 $x^3+x^2+C$
step: 检验：$(x^3+x^2+C)'=3x^2+2x$，回到被积函数
answer: $\int(3x^2+2x)\,dx=x^3+x^2+C$
```

> [!TIP] $\ln|x|$ 的绝对值不能丢
> $\frac{1}{x}$ 在正负区间都有定义，原函数是 $\ln|x|$。写成 $\ln x$ 会漏掉负半轴。

## 二、第一类换元法（凑微分）

```defs
方法 | 第一类换元 | 若被积函数可写成 $f(g(x))g'(x)$，令 $u=g(x)$ 转化为 $\int f(u)\,du$
注意 | 识别技巧 | 看到复合函数内部及其导数同时出现，就考虑凑微分
```

```math
label: 换元的核心形式
\int f(g(x))g'(x)\,dx \xrightarrow{u=g(x)} \int f(u)\,du
```

```example
title: 凑微分求积分
step: 求 $\int 2x e^{x^2}\,dx$
step: 注意到 $(x^2)'=2x$，被积函数正好是 $e^{x^2}\cdot(x^2)'$
step: 令 $u=x^2$，则 $du=2x\,dx$
step: 原式变为 $\int e^u du=e^u+C$
answer: $\int 2x e^{x^2}\,dx=e^{x^2}+C$
```

## 三、分部积分法

```defs
方法 | 分部积分 | $\int u\,dv=uv-\int v\,du$，适合两类不同函数相乘
注意 | 选 $u$ 的顺序 | 对数、反三角、幂、三角、指数——靠前的优先设为 $u$
```

```math
label: 分部积分公式
\int u\,dv=uv-\int v\,du
```

```example
title: 分部积分求 $\int x e^x\,dx$
step: 设 $u=x$，$dv=e^x dx$，则 $du=dx$，$v=e^x$
step: 代入公式：$xe^x-\int e^x dx$
step: 计算剩余积分 $\int e^x dx=e^x$
answer: $\int x e^x dx=xe^x-e^x+C=(x-1)e^x+C$
```

> [!CAUTION] 别忘记积分常数
> 不定积分结果是「一族函数」，漏写 $+C$ 在考试里会直接扣分。做定积分时才不需要写。


## 四、凑微分：先问「谁是谁的导数」

不定积分没有通用算法，但有稳定的**观察顺序**：先看被积函数里有没有「某个函数的导数」。有，就凑；没有，再考虑换元、分部、部分分式。

```math
label: 常见凑微分对照
x\,dx=\tfrac12 d(x^2),\quad \frac{dx}{x}=d(\ln x),\quad e^x dx=d(e^x),\quad
\frac{dx}{1+x^2}=d(\arctan x),\quad \cos x\,dx=d(\sin x)
```

```example
title: $\displaystyle\int \frac{\ln x}{x}dx$
step: 观察 $\dfrac{dx}{x}=d(\ln x)$
step: 令 $u=\ln x$，积分变为 $\displaystyle\int u\,du$
step: 得 $\dfrac{u^2}{2}+C$
answer: $\dfrac{(\ln x)^2}{2}+C$
```

有理函数 $\dfrac{P(x)}{Q(x)}$ 的固定套路：先做多项式除法把分子次数降到低于分母，再把分母因式分解，按「单根 / 重根 / 不可约二次」三类拆部分分式。

> [!CAUTION] 别忘了 $+C$
> 不定积分的结果是一族函数。漏写常数在考试里是实打实的扣分点。

- 换元后一定要**换回原变量**，或者换掉上下限（定积分）。
- 分部积分选 $u$ 的口诀：反、对、幂、三、指，排在前面的当 $u$。


## 五、自测清单

- [ ] 能对 $\dfrac{\ln x}{x}$、$x e^{x^2}$、$\dfrac{2x}{1+x^2}$ 直接看出凑微分的办法
- [ ] 能把 $\dfrac{1}{x^2-1}$ 拆成部分分式并积分
- [ ] 能说出分部积分选 $u$ 的顺序口诀，并用它算 $\int x\ln x\,dx$

```quiz
choice | $\int 2x e^{x^2}dx=$ | $e^{x^2}+C$ ;; $2e^{x^2}+C$ ;; $x^2e^{x^2}+C$ ;; $2x e^{x^2}+C$ | A | 令 $u=x^2$，$du=2x dx$，积分为 $e^u+C$。
blank | $\int \frac{1}{x}dx=$ | $\ln\|x\|+C$ ;; ln|x|+C ;; \ln x+C | 原函数是 $\ln|x|+C$，绝对值不能丢。
self | 说出分部积分中 $u$ 的选择顺序 | 对数、反三角函数优先，其次幂函数，再三角函数，指数函数通常放最后作为 $dv$ | 口诀「反对幂三指」，靠前的设为 $u$。
```
