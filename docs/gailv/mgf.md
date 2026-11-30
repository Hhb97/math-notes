---
level: 进阶
summary: 矩母函数与特征函数：用一个函数生成所有矩，并简化独立变量和的分布推导。
tags: [矩母函数, 特征函数, 进阶]
---

# 矩母函数与特征函数

> [!ABSTRACT]
> - 矩母函数 $M(t)=E(e^{tX})$，其各阶导数在 0 处给出各阶矩。
> - 独立变量之和的矩母函数等于各自矩母函数之积。
> - 特征函数用 $e^{itX}$，对所有分布都存在。

## 一、矩母函数

```defs
定义 | 矩母函数 | $M_X(t)=E(e^{tX})$，在 $t=0$ 附近存在时有效
性质 | 生成矩 | $M_X^{(k)}(0)=E(X^k)$
性质 | 独立性 | 若 $X,Y$ 独立，则 $M_{X+Y}(t)=M_X(t)M_Y(t)$
注意 | 存在性 | 并非所有分布都有矩母函数，例如柯西分布
```

```math
label: 矩母函数展开
M_X(t)=1+E(X)t+\frac{E(X^2)}{2!}t^2+\cdots
```

```example
title: 用矩母函数求期望与方差
step: 已知 $M(t)=e^{\mu t+\sigma^2t^2/2}$（正态分布）
step: $M'(0)=\mu$，故 $E(X)=\mu$
step: $M''(0)=\mu^2+\sigma^2$，故 $D(X)=M''(0)-[M'(0)]^2=\sigma^2$
answer: 与正态分布的参数一致
```

## 二、常见分布的应用

```defs
方法 | 求分布 | 若能识别某个矩母函数，就确定了分布
注意 | 唯一性 | 矩母函数在零附近存在时唯一决定分布
注意 | 简化求和 | 独立同分布变量之和，矩母函数变为幂
```

```math
label: 二项分布的矩母函数
X\sim B(n,p)\ \Rightarrow\ M_X(t)=(q+pe^t)^n,\quad q=1-p
```

```example
title: 用矩母函数证明二项可加
step: $X\sim B(n,p)$，$Y\sim B(m,p)$ 且独立
step: $M_X M_Y=(q+pe^t)^n(q+pe^t)^m=(q+pe^t)^{n+m}$
answer: $X+Y\sim B(n+m,p)$
```

## 三、特征函数

```defs
定义 | 特征函数 | $\varphi_X(t)=E(e^{itX})$
性质 | 普遍存在 | 对任意随机变量都存在，因为有界
性质 | 唯一性 | 特征函数唯一决定分布
注意 | 与矩母函数关系 | 形式上是 $t$ 换成 $it$
```

```math
label: 特征函数
\varphi_X(t)=E(\cos tX)+iE(\sin tX)
```

> [!CAUTION] 矩母函数不存在时别硬套
> 重尾分布可能只有低阶矩。此时用特征函数或直接计算更稳妥。


## 四、矩母函数：把分布变成函数

$M_X(t)=E(e^{tX})$ 把一个分布编码成一个函数，好处是**独立和对应函数相乘**：

```math
label: 三条核心性质
M_{X+Y}(t)=M_X(t)M_Y(t)\ (X\perp Y);\qquad
M_X^{(k)}(0)=E(X^k);\qquad
M_X\ \text{唯一确定分布}
```

```example
title: 用 mgf 证明泊松可加
step: $X\sim P(\lambda_1)$，$M_X(t)=e^{\lambda_1(e^t-1)}$
step: $Y\sim P(\lambda_2)$，同形式
step: 相乘得 $e^{(\lambda_1+\lambda_2)(e^t-1)}$
answer: 正是 $P(\lambda_1+\lambda_2)$ 的 mgf，故 $X+Y$ 仍为泊松
```

> [!CAUTION] mgf 不一定存在
> 重尾分布（如柯西、对数正态）的 $E(e^{tX})$ 可能在任意 $t\ne0$ 都发散，这时要用特征函数 $\varphi(t)=E(e^{itX})$，它对所有分布都存在。

- 求矩：对 $M_X$ 在 $0$ 处求 $k$ 阶导。
- 判断独立性：联合 mgf 等于边缘 mgf 之积。


## 五、自测清单

- [ ] 能由 mgf 求出一阶、二阶矩
- [ ] 能用 mgf 相乘证明「泊松 + 泊松 = 泊松」
- [ ] 能说明为什么有些分布只能用特征函数

```quiz
choice | 矩母函数在 $t=0$ 处的 k 阶导数等于 | $E(X^k)$ ;; $D(X)$ ;; $P(X=k)$ ;; $E(e^{kX})$ | A | 这是矩母函数名的由来。
blank | 独立变量和的矩母函数等于各自矩母函数的 | 乘积 ;; product | 指数期望相乘。
self | 说出特征函数相对矩母函数的优势 | 对任意分布都存在，且唯一决定分布 | 因为 $e^{itX}$ 模长为 1。
```
