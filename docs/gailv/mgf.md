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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 544 306.27" width="544" height="306.27" style="max-width:544px"><g transform="translate(-28,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">求和分布：直接卷积很难，变到 MGF 就是相乘</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="56" width="180" height="48" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="134" y="84.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">X 的分布</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="178" width="180" height="48" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="134" y="206.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">X+Y 的分布</text></g>
<g transform="translate(-28,7.05)"><rect x="376" y="56" width="180" height="48" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="466" y="84.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">M_X(t)·M_Y(t)</text></g>
<g transform="translate(-28,7.05)"><rect x="376" y="178" width="180" height="48" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="466" y="206.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">M_{X+Y}(t)</text></g>
<g transform="translate(-28,7.05)"><line x1="224" y1="80" x2="365.25" y2="80" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 372 80 L 363.64 83.34 L 363.64 76.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="298" y="68" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">取 MGF</text></g>
<g transform="translate(-28,7.05)"><line x1="466" y1="104" x2="466" y2="167.25" stroke="var(--teal)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 466 174 L 462.66 165.64 L 469.34 165.64 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="478" y="142" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">直接相乘</text></g>
<g transform="translate(-28,7.05)"><line x1="372" y1="202" x2="234.75" y2="202" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 228 202 L 236.36 198.66 L 236.36 205.34 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="300" y="190" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">反查回去</text></g>
<g transform="translate(-28,7.05)"><line x1="134" y1="104" x2="134" y2="174" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/></g>
<g transform="translate(-28,7.05)"><path d="M 134 174 L 131.03 166.57 L 136.97 166.57 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="122" y="142" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="end" font-weight="600">卷积</text></g>
<g transform="translate(-28,7.05)"><text x="122" y="160" font-size="11" fill="var(--amber)" stroke="none" text-anchor="end">很难算</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="256" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">绕一圈反而更快——和傅里叶变换把卷积变乘法是同一个思路</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="280" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">例：两个独立泊松 λ₁、λ₂ 相加，MGF 一乘就看出还是泊松(λ₁+λ₂)</text></g></svg>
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

**MGF 的两个用途：求矩，和求和的分布。**

```example
title: 用 MGF 求正态分布的前两阶矩
step: $X\sim N(\mu,\sigma^2)$ 的 MGF 是 $M(t)=\exp\left(\mu t+\dfrac{\sigma^2t^2}{2}\right)$
step: $M'(t)=(\mu+\sigma^2 t)M(t)$，令 $t=0$ 得 $E(X)=\mu$
step: $M''(t)=\sigma^2 M(t)+(\mu+\sigma^2t)^2M(t)$，令 $t=0$ 得 $E(X^2)=\sigma^2+\mu^2$
answer: $\operatorname{Var}(X)=E(X^2)-\mu^2=\sigma^2$ ✓。"求矩"这个名字就是这么来的：求几阶矩就求几阶导
```

```example
title: 用 MGF 证明泊松的可加性
step: $X\sim P(\lambda_1)$ 的 MGF 是 $\exp\left(\lambda_1(e^t-1)\right)$
step: 独立时 $M_{X+Y}(t)=M_X(t)M_Y(t)=\exp\left((\lambda_1+\lambda_2)(e^t-1)\right)$
step: 这正是 $P(\lambda_1+\lambda_2)$ 的 MGF
answer: 由唯一性定理，$X+Y\sim P(\lambda_1+\lambda_2)$。不用算一次卷积
```

**唯一性定理是整套方法成立的前提**：MGF 相同 ⟹ 分布相同。没有它，上面最后一步就不能下结论。

**哪些分布有可加性？**

| 分布 | 可加吗 | 条件 |
| --- | --- | --- |
| 正态 | ✓ | 独立，$N(\mu_1+\mu_2,\ \sigma_1^2+\sigma_2^2)$ |
| 泊松 | ✓ | 独立 |
| 二项 | ✓ | 独立且 **$p$ 相同** |
| 指数 | ✗ | 和是伽马分布，不是指数 |
| 均匀 | ✗ | 两个均匀相加是三角分布 |

**最后两行常被想当然。** 两个 $U(0,1)$ 相加不是 $U(0,2)$——画出来是个三角形，中间厚两头薄。**这个例子也顺带说明了中心极限定理为什么起效：只加两个就已经不均匀了，加十个就很像正态。**

**MGF 不总是存在。** 柯西分布的 MGF 在 $t\ne0$ 处发散，这时要用特征函数 $\varphi(t)=E(e^{itX})$——**它对任何分布都存在**，这是理论上更常用它的原因。

## 五、自测清单

- [ ] 能由 mgf 求出一阶、二阶矩
- [ ] 能用 mgf 相乘证明「泊松 + 泊松 = 泊松」
- [ ] 能说明为什么有些分布只能用特征函数

```quiz
choice | 矩母函数在 $t=0$ 处的 k 阶导数等于 | $E(X^k)$ ;; $D(X)$ ;; $P(X=k)$ ;; $E(e^{kX})$ | A | 这是矩母函数名的由来。
blank | 独立变量和的矩母函数等于各自矩母函数的 | 乘积 ;; product | 指数期望相乘。
self | 说出特征函数相对矩母函数的优势 | 对任意分布都存在，且唯一决定分布 | 因为 $e^{itX}$ 模长为 1。
```
