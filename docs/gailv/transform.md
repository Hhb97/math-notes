---
level: 进阶
summary: 随机变量的变换：一维分布函数法、二维变换与雅可比行列式。
tags: [随机变量变换, 雅可比, 进阶]
---

# 随机变量的变换与多维分布

> [!ABSTRACT]
> - 求 $Y=g(X)$ 的分布，常用分布函数法或密度变换公式。
> - 一维单调变换用反函数与导数；二维变换用雅可比行列式。
> - 关键是先确定新变量的取值范围。

## 一、一维变换

```defs
方法 | 分布函数法 | 先写 $F_Y(y)=P(g(X)\le y)$，化为关于 $X$ 的事件
方法 | 密度公式 | 若 $y=g(x)$ 单调可导，则 $f_Y(y)=f_X(h(y))|h'(y)|$
注意 | 反函数 | $h$ 是 $g$ 的反函数，导数取绝对值
注意 | 取值范围 | 新变量的支撑集由 $g$ 的值域决定
```

```math
label: 一维单调变换的密度
f_Y(y)=f_X\big(h(y)\big)\,|h'(y)|,\qquad x=h(y)
```

```example
title: 线性变换
step: 设 $X\sim N(0,1)$，$Y=2X+1$
step: 反函数 $x=(y-1)/2$，导数为 $1/2$
step: $f_Y(y)=f_X\big((y-1)/2\big)\times\dfrac12$
answer: $Y\sim N(1,4)$
```

## 二、多维变换

```defs
定义 | 雅可比行列式 | 变换 $(u,v)=g(x,y)$ 的偏导行列式 $J=\dfrac{\partial(u,v)}{\partial(x,y)}$
方法 | 密度变换 | $f_{U,V}(u,v)=f_{X,Y}(x,y)\,|J|^{-1}$
注意 | 代入反函数 | 右侧的 $x,y$ 要用 $u,v$ 表示
```

```math
label: 二维变换的密度公式
f_{U,V}(u,v)=f_{X,Y}\big(x(u,v),y(u,v)\big)\cdot\left|\frac{\partial(x,y)}{\partial(u,v)}\right|
```

```example
title: 两个正态变量之和
step: $X,Y$ 独立且都服从 $N(0,1)$，求 $U=X+Y$，$V=X-Y$ 的联合密度
step: 反变换 $x=(u+v)/2$，$y=(u-v)/2$
step: 雅可比行列式绝对值为 $1/2$
step: $f_{U,V}=\dfrac{1}{2\pi}\exp\left(-\dfrac{u^2+v^2}{4}\right)\times\dfrac12$
answer: $U,V$ 独立，且都服从 $N(0,2)$，协方差为 0
```

## 三、常见问题

```defs
注意 | 非单调变换 | 如 $Y=X^2$，需要把多个原像的概率相加
注意 | 卷积公式 | 独立变量之和的密度是各自密度的卷积
注意 | 顺序统计量 | 最小值与最大值的分布可由分布函数直接求
```

```math
label: 独立变量之和的卷积
f_{X+Y}(z)=\int_{-\infty}^{+\infty}f_X(x)f_Y(z-x)\,dx
```

> [!CAUTION] 别忘记雅可比的倒数方向
> 从 $(x,y)$ 变到 $(u,v)$ 时密度乘的是 $\left|\partial(x,y)/\partial(u,v)\right|$，不是它的倒数。写反会导致结果差平方倍。


## 四、变量变换的两种算法

求 $Y=g(X)$ 的分布，有两条路：

```defs
分布函数法 | 先写 $F_Y(y)=P(g(X)\le y)$，解不等式 | 万能，单调性不要求
密度变换法 | $f_Y(y)=f_X\big(g^{-1}(y)\big)\left|\dfrac{d}{dy}g^{-1}(y)\right|$ | 快，要求 $g$ 单调可导
```

多维情形要乘雅可比行列式：

```math
label: 二维变换
f_{U,V}(u,v)=f_{X,Y}\big(x(u,v),y(u,v)\big)\,\big|J\big|,\qquad
J=\frac{\partial(x,y)}{\partial(u,v)}
```

```example
title: 和的分布就是卷积
step: $Z=X+Y$，令 $U=X$，$V=X+Y$
step: 反解 $x=u,\ y=v-u$，$|J|=1$
step: 对 $u$ 积分消去
answer: $f_Z(z)=\displaystyle\int f_{X,Y}(u,z-u)\,du$
```

> [!TIP] max / min 有捷径
> $P(\max\le t)=\prod P(X_i\le t)$，$P(\min>t)=\prod P(X_i>t)$。独立同分布时直接套，不用求密度。

- 变换前先确定 $Y$ 的取值范围，这是最容易漏的一步。
- 非单调变换（如 $Y=X^2$）用分布函数法更安全。


## 五、自测清单

- [ ] 能用分布函数法求 $Y=X^2$ 的密度
- [ ] 能写出二维变换的雅可比公式并解释它的作用
- [ ] 能用 $P(\max\le t)=\prod F(t)$ 快速求极值分布

```quiz
choice | $Y=aX+b$（$a>0$）时，$Y$ 的方差是 | $aD(X)+b$ ;; $aD(X)$ ;; $a^2D(X)$ ;; $a^2D(X)+b$ | C | 平移不影响方差，系数平方。
blank | 二维变换中需要计算的偏导行列式称为 | 雅可比行列式 ;; Jacobian | 密度变换要乘它的绝对值。
self | 说出分布函数法求 $Y=g(X)$ 分布的步骤 | 写 $P(g(X)\le y)$；化为关于 $X$ 的事件；对 $y$ 求导得密度 | 先确定 $y$ 的取值范围。
```
