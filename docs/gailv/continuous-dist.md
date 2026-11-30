---
level: 核心
summary: 常见连续分布：均匀分布、指数分布与正态分布。
tags: [连续分布, 正态分布, 指数分布]
---

# 常见连续分布

> [!ABSTRACT]
> - 均匀分布：区间内处处等可能。
> - 指数分布：描述等待时间，具有无记忆性。
> - 正态分布是自然界最常见的分布，重点掌握标准化。

## 一、均匀分布

```defs
定义 | 均匀分布 | 在区间 $[a,b]$ 上密度恒定，记作 $X\sim U(a,b)$
注意 | 密度值 | $f(x)=\dfrac{1}{b-a}$，区间外为 $0$
```

```math
label: 均匀分布的密度与分布函数
f(x)=\begin{cases}\frac{1}{b-a},&a\le x\le b\\0,&\text{其他}\end{cases}
\qquad F(x)=\begin{cases}0,&x<a\\\frac{x-a}{b-a},&a\le x\le b\\1,&x>b\end{cases}
```

```example
title: 均匀分布概率计算
step: $X\sim U(0,10)$，求 $P(2<X<5)$
step: 用长度比：$\dfrac{5-2}{10-0}=0.3$
answer: 概率为 $0.3$
```

## 二、指数分布

```defs
定义 | 指数分布 | 描述两次随机事件发生之间的等待时间，记作 $X\sim E(\lambda)$
性质 | 无记忆性 | $P(X>s+t\mid X>s)=P(X>t)$
注意 | 参数含义 | $\lambda$ 是单位时间内事件发生的平均次数
```

```math
label: 指数分布的密度与分布函数
f(x)=\lambda e^{-\lambda x}\ (x\ge0),\qquad F(x)=1-e^{-\lambda x}\ (x\ge0)
```

```example
title: 指数分布计算
step: 某服务台平均每分钟服务 0.5 人，求等待时间超过 2 分钟的概率
step: $\lambda=0.5$，$P(X>2)=1-F(2)=e^{-1}$
answer: 概率约为 $0.368$
```

## 三、正态分布

```defs
定义 | 正态分布 | 密度呈钟形，记作 $X\sim N(\mu,\sigma^2)$
定义 | 标准正态 | $\mu=0,\sigma=1$ 的正态分布，记作 $N(0,1)$
方法 | 标准化 | 若 $X\sim N(\mu,\sigma^2)$，则 $Z=\dfrac{X-\mu}{\sigma}\sim N(0,1)$
注意 | 对称性 | 密度关于 $x=\mu$ 对称
```

```math
label: 正态分布的密度
f(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2}}
```

```example
title: 标准化求正态概率
step: 设 $X\sim N(100,15^2)$，求 $P(X<130)$
step: 标准化：$Z=\dfrac{130-100}{15}=2$
step: 查标准正态表得 $\Phi(2)\approx0.9772$
answer: $P(X<130)\approx0.9772$
```

> [!TIP] 三个常用经验值
> 标准正态下：$\Phi(1)\approx0.8413$，$\Phi(2)\approx0.9772$，$\Phi(3)\approx0.9987$。约 $68\%$、$95\%$、$99.7\%$ 的数据落在均值附近 $1$、$2$、$3$ 个标准差内。

```quiz
choice | 若 $X\sim N(0,1)$，则 $P(X\le0)=$ | 0 ;; 0.5 ;; 1 ;; 0.8413 | B | 标准正态关于 0 对称，左侧概率为 $0.5$。
blank | 指数分布的分布函数是 $F(x)=$ | $1-e^{-\lambda x}$ ;; 1-exp(-lambda x) | 适用于 $x\ge0$。
self | 说明正态标准化的公式和目的 | $Z=(X-\mu)/\sigma$，把一般正态转为标准正态以便查表 | 标准化不改变概率的结构，只改变刻度。
```
