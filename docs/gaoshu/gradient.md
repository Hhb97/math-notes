---
level: 进阶
summary: 方向导数与梯度给出函数变化最快的方向，拉格朗日乘数法解决带约束的极值问题。
tags: [梯度, 拉格朗日乘数, 多元极值]
---

# 方向导数、梯度与拉格朗日乘数

> [!ABSTRACT]
> - 偏导只沿坐标轴，方向导数沿任意方向。
> - 梯度指向函数增长最快的方向，其模长是最大变化率。
> - 带约束极值用拉格朗日乘数：把约束并入目标函数。

## 一、方向导数与梯度

```defs
定义 | 方向导数 | 函数沿单位向量 $u=(\cos\theta,\sin\theta)$ 的变化率，记作 $\dfrac{\partial f}{\partial u}$
定义 | 梯度 | $\nabla f=(f_x,f_y)$，各偏导组成的向量
性质 | 最大变化率 | 方向导数最大值为 $\|\nabla f\|$，方向为梯度方向
注意 | 等值线 | 梯度垂直于等值线 $f(x,y)=c$
```

```math
label: 方向导数与梯度的关系
\frac{\partial f}{\partial u}=\nabla f\cdot u=\|\nabla f\|\cos\phi
```

```example
title: 求方向导数
step: 设 $f(x,y)=x^2+y^2$，求沿 $u=\left(\frac{1}{\sqrt2},\frac{1}{\sqrt2}\right)$ 的方向导数
step: 梯度 $\nabla f=(2x,2y)$
step: 点积 $\nabla f\cdot u=\dfrac{2x+2y}{\sqrt2}=\sqrt2(x+y)$
answer: 方向导数为 $\sqrt2(x+y)$，在点 $(1,0)$ 处为 $\sqrt2$
```

> [!TIP] 梯度的三个用途
> 1. 找增长最快方向；2. 判断等值线法向；3. 构造拉格朗日条件。三者本质上是同一件事。

## 二、拉格朗日乘数法

```defs
方法 | 带约束极值 | 求 $f(x,y)$ 在约束 $g(x,y)=0$ 下的极值，设 $L=f+\lambda g$
注意 | 必要条件 | $\nabla f=-\lambda\nabla g$，即目标函数梯度与约束梯度平行
注意 | 多约束 | 每个约束配一个乘数，方程个数随之增加
```

```math
label: 一约束的拉格朗日方程组
\begin{cases}f_x+\lambda g_x=0\\ f_y+\lambda g_y=0\\ g(x,y)=0\end{cases}
```

```example
title: 在圆周上求函数的最大值
step: 求 $f(x,y)=xy$ 在 $x^2+y^2=1$ 上的最大值
step: 设 $L=xy+\lambda(x^2+y^2-1)$
step: $L_x=y+2\lambda x=0$，$L_y=x+2\lambda y=0$
step: 两式相乘并消去 $\lambda$，得 $x^2=y^2$；结合约束得 $x=\pm\frac{1}{\sqrt2}$，$y=\pm\frac{1}{\sqrt2}$
answer: 最大值 $\frac12$（同号取），最小值 $-\frac12$（异号取）
```

## 三、几何理解

```defs
注意 | 相切条件 | 极值点处目标函数的等值线与约束曲线相切
注意 | 梯度平行 | 相切意味着两条曲线的法向量平行，即 $\nabla f\parallel\nabla g$
注意 | 不是充分条件 | 解出驻点后还要比较函数值，才能确定最大或最小
```

> [!CAUTION] 别漏掉约束方程
> 拉格朗日方程组必须包含 $g(x,y)=0$。只解前两个偏导方程，会得到无穷多解，无法确定具体点。

```quiz
choice | 梯度 $\nabla f$ 的方向表示 | 函数减小最快的方向 ;; 函数增大最快的方向 ;; 等值线方向 ;; 约束方向 | B | 梯度方向是方向导数取最大值的方向。
blank | 拉格朗日乘数法中，每个约束对应几个乘数 | 一个 ;; 1 | 约束数量等于乘数数量。
self | 说出拉格朗日乘数法的几何含义 | 极值点处目标函数等值线与约束曲线相切，梯度平行 | 由此得到 $\nabla f=-\lambda\nabla g$。
```
