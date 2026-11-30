---
level: 进阶
summary: 微分方程入门：可分离变量、一阶线性方程与二阶常系数齐次方程的解法。
tags: [微分方程, 可分离变量, 进阶]
---

# 微分方程入门

> [!ABSTRACT]
> - 微分方程是含未知函数及其导数的方程，解是一个函数。
> - 三类基础题型：可分离变量、一阶线性、二阶常系数齐次。
> - 做题先分类，再套对应方法，不要一上来就乱算。

## 一、基本概念

```defs
定义 | 微分方程 | 含未知函数及其导数或微分的方程
定义 | 阶 | 方程中出现的最高阶导数的阶数
定义 | 通解 | 含任意常数的解，常数个数通常等于方程阶数
定义 | 特解 | 由初始条件确定常数后得到的解
```

```math
label: 一阶与二阶的例子
y'=x+1\quad\text{（一阶）},\qquad y''+y=0\quad\text{（二阶）}
```

```example
title: 验证一个函数是否为解
step: 检验 $y=Ce^{2x}$ 是否满足 $y'=2y$
step: 求导 $y'=2Ce^{2x}$
step: 计算 $2y=2Ce^{2x}$，两边相等
answer: $y=Ce^{2x}$ 是该方程的解
```

## 二、可分离变量

```defs
方法 | 分离变量 | 把方程写成 $g(y)\,dy=f(x)\,dx$，两边同时积分
注意 | 丢解风险 | 分离时除以含 $y$ 的式子，要检查被除掉的是否也是解
```

```math
label: 分离变量的标准形式
\frac{dy}{dx}=f(x)g(y)\ \Longrightarrow\ \int\frac{dy}{g(y)}=\int f(x)\,dx
```

```example
title: 解 $y'=xy$
step: 写成 $\dfrac{dy}{y}=x\,dx$（$y\ne0$）
step: 两边积分：$\ln|y|=\dfrac{x^2}{2}+C_1$
step: 指数化：$y=\pm e^{C_1}e^{x^2/2}$，记 $C=\pm e^{C_1}$
step: $y=0$ 也满足原方程，被常数 $C=0$ 包含
answer: 通解 $y=Ce^{x^2/2}$
```

## 三、一阶线性方程

```defs
定义 | 一阶线性方程 | $y'+P(x)y=Q(x)$
方法 | 积分因子 | 乘以 $\mu(x)=e^{\int P(x)dx}$，左边化为 $(\mu y)'$
```

```math
label: 一阶线性方程通解公式
y=e^{-\int P(x)dx}\left[\int Q(x)e^{\int P(x)dx}dx+C\right]
```

```example
title: 解 $y'+y=x$
step: 这里 $P(x)=1$，$Q(x)=x$
step: 积分因子 $\mu=e^{\int 1 dx}=e^x$
step: 两边乘 $e^x$：$(ye^x)'=xe^x$
step: 积分得 $ye^x=\int xe^x dx=(x-1)e^x+C$
answer: $y=x-1+Ce^{-x}$
```

## 四、二阶常系数齐次方程

```defs
方法 | 特征方程 | 对 $y''+py'+qy=0$，写特征方程 $r^2+pr+q=0$
注意 | 三种情况 | 两个不同实根、重根、共轭复根，对应三种通解形式
```

```math
label: 三种通解形式
r_1\ne r_2:\ y=C_1e^{r_1x}+C_2e^{r_2x}
r_1=r_2:\ y=(C_1+C_2x)e^{rx}
r=\alpha\pm\beta i:\ y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)
```

> [!TIP] 先写特征方程再动笔
> 二阶常系数齐次方程几乎就是一道代数题：**写出 $r^2+pr+q=0$ → 求根 → 按三种情况套形式**。不要试图直接猜解。

```quiz
choice | 方程 $y'=2y$ 的通解是 | $y=Ce^{2x}$ ;; $y=2Ce^x$ ;; $y=Cx^2$ ;; $y=Ce^{x/2}$ | A | 分离变量得 $\ln\|y\|=2x+C$，即 $y=Ce^{2x}$。
blank | 一阶线性方程的标准形式是 $y'+P(x)y=$ | $Q(x)$ ;; Q(x) | 右边是 $Q(x)$。
self | 说出二阶常系数齐次方程特征方程的三种根对应的通解形式 | 两个不同实根用指数线性组合；重根多乘一个 $x$；共轭复根写成指数乘三角函数 | 关键是记住三种形式。
```
