---
level: 进阶
summary: 二重积分与三重积分：把一元定积分的「微调累加」推广到平面和空间区域。
tags: [重积分, 换序, 极坐标]
---

# 重积分：二重与三重积分

> [!ABSTRACT]
> - 二重积分是「面积上的累加」，三重积分是「体积上的累加」。
> - 计算核心是化为累次积分，关键是写出正确的积分限。
> - 区域有圆对称时换极坐标或柱坐标，会大幅简化计算。

## 一、二重积分

```defs
定义 | 二重积分 | $\iint_D f(x,y)\,d\sigma$，把区域 $D$ 无限细分后求和取极限
定义 | 直角坐标 | 化为 $\int_a^b dx\int_{\phi_1(x)}^{\phi_2(x)} f(x,y)\,dy$
注意 | 积分次序 | X 型区域先对 y 后对 x；Y 型区域相反
注意 | 换序 | 改变次序必须重写积分限，不能只交换上下标
```

```math
label: X 型区域的累次积分
\iint_D f(x,y)\,d\sigma=\int_a^b\left[\int_{\phi_1(x)}^{\phi_2(x)}f(x,y)\,dy\right]dx
```

```example
title: 计算二重积分
step: 求 $\iint_D xy\,d\sigma$，$D$ 由 $y=x$，$y=x^2$ 围成
step: 求交点：$x=x^2$ 得 $x=0,1$
step: 在 $[0,1]$ 上 $x\ge x^2$，取 X 型区域
step: $\int_0^1 dx\int_{x^2}^{x}xy\,dy=\int_0^1 x\cdot\dfrac{x^2-x^4}{2}dx=\dfrac12\left(\dfrac14-\dfrac16\right)$
answer: 积分值为 $\dfrac{1}{24}$
```

> [!TIP] 画区域图是第一步
> 重积分出错大多不是计算，而是积分限写错。先画草图，标出交点和上下边界，再写限。

## 二、极坐标与换序

```defs
方法 | 极坐标 | 令 $x=r\cos\theta$，$y=r\sin\theta$，面积微元 $d\sigma=r\,dr\,d\theta$
注意 | 别漏雅可比 | 极坐标下必须乘 $r$，漏掉是最常见错误
注意 | 适用范围 | 区域含圆、扇形、圆环时优先考虑极坐标
```

```math
label: 极坐标下的二重积分
\iint_D f(x,y)\,d\sigma=\int_{\alpha}^{\beta}d\theta\int_{r_1(\theta)}^{r_2(\theta)}f(r\cos\theta,r\sin\theta)\,r\,dr
```

```example
title: 用极坐标计算
step: 求 $\iint_D (x^2+y^2)d\sigma$，$D$ 是单位圆 $x^2+y^2\le1$
step: 换极坐标，$x^2+y^2=r^2$，$d\sigma=r\,dr\,d\theta$
step: $\int_0^{2\pi}d\theta\int_0^1 r^2\cdot r\,dr=2\pi\cdot\dfrac14$
answer: 积分值为 $\dfrac{\pi}{2}$
```

## 三、三重积分

```defs
定义 | 三重积分 | $\iiint_\Omega f(x,y,z)\,dV$，在三维区域上累加
方法 | 柱坐标 | $x=r\cos\theta$，$y=r\sin\theta$，$z=z$，体积微元 $r\,dr\,d\theta\,dz$
注意 | 直角坐标次序 | 先一后二或先二后一，按区域形状选择
```

```math
label: 柱坐标的体积微元
dV=r\,dr\,d\theta\,dz
```

```example
title: 三重积分的例子
step: 求单位球内 $\iiint_\Omega 1\,dV$（即球体体积）
step: 用球坐标或先二后一：先对 z 积分，再对圆盘积分
step: 在高度 $z$ 处截面半径为 $\sqrt{1-z^2}$，面积 $\pi(1-z^2)$
step: $\int_{-1}^{1}\pi(1-z^2)dz=\pi\left[z-\frac{z^3}{3}\right]_{-1}^{1}=\frac{4\pi}{3}$
answer: 单位球体积为 $\dfrac{4\pi}{3}$
```

> [!CAUTION] 极坐标的角度范围别默认写成 $0$ 到 $2\pi$
> 只有完整圆才是 $0$ 到 $2\pi$。半圆、扇形、圆环都要按实际区域写角度限。

```quiz
choice | 极坐标下二重积分的面积微元是 | $dr\,d\theta$ ;; $r\,dr\,d\theta$ ;; $r^2\,dr\,d\theta$ ;; $2\pi r\,dr$ | B | 雅可比行列式贡献一个因子 $r$。
blank | 由 $y=x$ 与 $y=x^2$ 围成区域，交点横坐标是 | 0 和 1 ;; 0,1 | 解方程 $x=x^2$。
self | 说出二重积分计算的三步 | 画区域图；确定积分次序并写出上下限；化为累次积分计算 | 关键是第一步的图。
```
