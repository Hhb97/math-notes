---
level: 进阶
summary: 联合分布、边缘分布、条件分布、协方差与相关系数。
tags: [联合分布, 协方差, 进阶]
---

# 联合分布与边缘分布

> [!ABSTRACT]
> - 联合分布描述两个随机变量一起取值规律。
> - 边缘分布是把另一个变量「加起来」或「积分掉」得到的单变量分布。
> - 协方差衡量同向或反向变化，相关系数把它标准化到 $[-1,1]$。

## 一、联合分布

```defs
定义 | 联合分布律 | 离散型：$p_{ij}=P(X=x_i,Y=y_j)$
定义 | 联合密度 | 连续型：$f(x,y)$，满足双重积分等于 $1$
定义 | 边缘分布 | $p_{i\cdot}=\sum_j p_{ij}$，$p_{\cdot j}=\sum_i p_{ij}$
注意 | 非负与归一 | 联合分布的所有值非负，总和为 $1$
```

```math
label: 边缘分布的计算
P(X=x_i)=\sum_j P(X=x_i,Y=y_j),\qquad f_X(x)=\int_{-\infty}^{+\infty}f(x,y)\,dy
```

```example
title: 由联合分布律求边缘分布
step: 设 $P(X=0,Y=0)=0.2$，$P(X=0,Y=1)=0.3$，$P(X=1,Y=0)=0.1$，$P(X=1,Y=1)=0.4$
step: $P(X=0)=0.2+0.3=0.5$，$P(X=1)=0.1+0.4=0.5$
step: $P(Y=0)=0.2+0.1=0.3$，$P(Y=1)=0.3+0.4=0.7$
answer: 边缘分布分别为 $X:(0.5,0.5)$，$Y:(0.3,0.7)$
```

## 二、条件分布与独立性

```defs
定义 | 条件分布 | $P(Y=y_j\mid X=x_i)=\dfrac{p_{ij}}{p_{i\cdot}}$
定义 | 独立 | 对任意 $i,j$，$p_{ij}=p_{i\cdot}p_{\cdot j}$
注意 | 连续型 | 条件密度为 $f_{Y\mid X}(y\mid x)=\dfrac{f(x,y)}{f_X(x)}$
```

```math
label: 独立性的判定
X\perp Y\ \Longleftrightarrow\ F(x,y)=F_X(x)F_Y(y)\ \Longleftrightarrow\ f(x,y)=f_X(x)f_Y(y)
```

## 三、协方差与相关系数

```defs
定义 | 协方差 | $\operatorname{Cov}(X,Y)=E[(X-EX)(Y-EY)]$
定义 | 相关系数 | $\rho_{XY}=\dfrac{\operatorname{Cov}(X,Y)}{\sqrt{D(X)D(Y)}}$
性质 | 符号含义 | $\rho>0$ 同向变化，$\rho<0$ 反向变化，$\rho=0$ 不相关
注意 | 不相关不等于独立 | 独立一定不相关，不相关不一定独立
```

```math
label: 协方差的计算式
\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y)
```

```example
title: 用协方差判断方向
step: $E(X)=2$，$E(Y)=3$，$E(XY)=8$
step: $\operatorname{Cov}(X,Y)=8-2\times3=2>0$
answer: X 与 Y 呈同向变化关系
```

> [!CAUTION] 相关不等于因果
> 相关系数只描述线性关系的强弱和方向，不能证明一个变量导致另一个变量变化。


## 四、从联合到边缘，再到独立

二维随机变量的三个层次：

```math
label: 三个层次的关系
f_{X,Y}(x,y)\ \xrightarrow{\ \text{对另一个变量积分}\ }\ f_X(x),\ f_Y(y)
\ \xrightarrow{\ \text{相除}\ }\ f_{X\mid Y}(x\mid y)
```

独立性的判据非常直接：

```math
label: 独立的等价判据
X\perp Y\iff f(x,y)=f_X(x)f_Y(y)\ \text{（几乎处处）}\iff F(x,y)=F_X(x)F_Y(y)
```

判断「不独立」最快的方法：看联合密度的支撑区域是不是矩形。若支撑区域是三角形、圆等非矩形区域，则一定不独立（因为 $X$ 的取值范围依赖于 $Y$）。

```example
title: 三角形区域一定不独立
step: $f(x,y)=2$ 在 $0<x<y<1$ 上，其余为 0
step: 支撑不是矩形：给定 $Y=y$ 时 $X\in(0,y)$
step: 故 $f_{X\mid Y}$ 依赖 $y$，不独立
answer: 支撑非矩形 ⟹ 不独立（必要条件的快速判断）
```

- 求 $Z=X+Y$ 的密度用卷积：$f_Z(z)=\int f(x,z-x)dx$。
- 边缘分布不能反推联合分布，除非已知独立。


## 五、自测清单

- [ ] 能由联合密度求边缘密度与条件密度
- [ ] 能通过「支撑区域是否矩形」快速判断不独立
- [ ] 能用卷积公式求 $Z=X+Y$ 的密度

```quiz
choice | 相关系数 $\rho$ 的取值范围是 | $[0,1]$ ;; $[-1,1]$ ;; $(-\infty,+\infty)$ ;; $[0,+\infty)$ | B | 相关系数标准化后落在 $[-1,1]$。
blank | 协方差的计算公式是 $\operatorname{Cov}(X,Y)=$ | $E(XY)-E(X)E(Y)$ ;; E(XY)-EXEY | 常用计算公式。
self | 说明「不相关」与「独立」的关系 | 独立一定不相关；不相关不一定独立，因为相关系数只衡量线性关系 | 举非线性依赖的例子可说明。
```
