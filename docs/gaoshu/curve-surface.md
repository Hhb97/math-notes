---
level: 进阶
summary: 第一型与第二型曲线积分、曲面积分，以及格林、高斯、斯托克斯三大定理的直觉与用法。
tags: [曲线积分, 曲面积分, 场论]
---

# 曲线积分与曲面积分：场论三定理

> [!ABSTRACT]
> - 第一型积分对弧长或面积累加，第二型积分对向量场沿路径或曲面累加。
> - 格林公式把平面闭曲线积分化为二重积分；高斯公式把闭曲面积分化为三重积分。
> - 三大定理的共同思想：边界上的积分等于内部某种「总量」。

## 一、曲线积分

```defs
定义 | 第一型曲线积分 | $\int_L f\,ds$，对弧长累加，与方向无关
定义 | 第二型曲线积分 | $\int_L P\,dx+Q\,dy$，对向量场沿路径累加，与方向有关
注意 | 方向反转 | 第二型积分反向走时变号，第一型不变
注意 | 参数化 | 把曲线写成 $x=x(t),y=y(t)$，化为定积分计算
```

```math
label: 第二型曲线积分的参数化
\int_L P\,dx+Q\,dy=\int_a^b\big(P(x(t),y(t))x'(t)+Q(x(t),y(t))y'(t)\big)dt
```

```example
title: 参数化计算曲线积分
step: 求 $\int_L (x+y)\,ds$，$L$ 是单位圆第一象限弧
step: 参数化 $x=\cos t$，$y=\sin t$，$t\in[0,\pi/2]$
step: $ds=\sqrt{x'^2+y'^2}\,dt=1\,dt$
step: $\int_0^{\pi/2}(\cos t+\sin t)dt=1+1=2$
answer: 积分为 $2$
```

## 二、三大定理

```defs
定理 | 格林公式 | 平面闭曲线 $L$ 围成区域 $D$：$\oint_L P dx+Q dy=\iint_D(Q_x-P_y)d\sigma$
定理 | 高斯公式 | 闭曲面 $S$ 围成区域 $\Omega$：$\oiint_S \vec F\cdot d\vec S=\iiint_\Omega \operatorname{div}\vec F\,dV$
定理 | 斯托克斯公式 | 空间闭曲线 $L$ 张成曲面 $S$：$\oint_L\vec F\cdot d\vec r=\iint_S(\operatorname{curl}\vec F)\cdot d\vec S$
注意 | 方向约定 | 曲线取正向（逆时针），曲面取外侧，否则要加负号
```

```math
label: 散度与旋度
\operatorname{div}\vec F=P_x+Q_y+R_z,\qquad \operatorname{curl}\vec F=\nabla\times\vec F
```

```example
title: 用格林公式简化计算
step: 求 $\oint_L (x-y)dx+(x+y)dy$，$L$ 是单位圆逆时针
step: $P=x-y$，$Q=x+y$，则 $Q_x=1$，$P_y=-1$
step: $Q_x-P_y=2$
step: 由格林公式，积分 $=\iint_D 2\,d\sigma=2\pi$
answer: 积分为 $2\pi$，比直接参数化快得多
```

> [!TIP] 什么时候用定理
> 曲线或曲面是闭合的、被积函数较复杂但偏导简单时，优先考虑三大定理。开放路径不能直接套格林公式，需要补线段。

## 三、保守场与路径无关

```defs
定义 | 保守场 | 曲线积分只与起点终点有关，与路径无关
条件 | 判定 | 在单连通区域内，$Q_x=P_y$ 等价于路径无关
注意 | 势函数 | 保守场存在势函数 $u$，使 $\nabla u=\vec F$，积分等于终点与起点的势函数差
```

```math
label: 势函数与积分
\int_L \vec F\cdot d\vec r=u(B)-u(A),\quad \nabla u=\vec F
```

> [!CAUTION] 单连通条件不能漏
> 区域有洞时，$Q_x=P_y$ 不一定推出路径无关。经典反例是 $\frac{-y}{x^2+y^2}dx+\frac{x}{x^2+y^2}dy$ 在原点外的区域。

```quiz
choice | 格林公式把闭曲线积分转化为什么 | 二重积分 ;; 三重积分 ;; 曲线积分 ;; 曲面积分 | A | 格林公式把平面闭曲线积分化为区域上的二重积分。
blank | 第二型曲线积分反向走时，积分值 | 变号 ;; 取相反数 | 方向与积分符号相关。
self | 说出三大定理的共同思想 | 边界上的积分等于内部某种导数总量的积分 | 格林对应旋度，高斯对应散度，斯托克斯对应旋度。
```
