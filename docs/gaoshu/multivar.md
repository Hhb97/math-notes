---
level: 进阶
summary: 从一元函数走向多元函数：偏导数、全微分、复合函数求偏导与极值判别。
tags: [多元函数, 偏导数, 进阶]
---

# 多元函数与偏导数

> [!ABSTRACT]
> - 偏导数就是把其他变量暂时看作常数，只对一个变量求导。
> - 全微分描述函数在所有方向上的总变化。
> - 多元极值要检查驻点，并用二阶条件判别。

## 一、二元函数与偏导数

```defs
定义 | 二元函数 | $z=f(x,y)$，定义域是平面上的区域而非区间
定义 | 偏导数 | 固定 $y$ 对 $x$ 求导，记作 $\frac{\partial f}{\partial x}$ 或 $f_x$
定义 | 全微分 | $dz=f_x\,dx+f_y\,dy$，描述两个方向变化的合成
注意 | 记号 | 偏导用 $\partial$，不要写成普通导数的 $d$
```

```math
label: 偏导数的定义
f_x(x,y)=\lim_{h\to0}\frac{f(x+h,y)-f(x,y)}{h}
```

```example
title: 求 $f(x,y)=x^2y+\sin y$ 的偏导
step: 对 $x$ 求偏导时把 $y$ 当常数：$f_x=2xy+0$
step: 对 $y$ 求偏导时把 $x$ 当常数：$f_y=x^2+\cos y$
answer: $f_x=2xy$，$f_y=x^2+\cos y$
```

> [!TIP] 「固定谁，谁就是常数」
> 求 $f_x$ 时，凡是只含 $y$ 的项导数都是 $0$；求 $f_y$ 时反过来。先在心里说一句「现在固定 $y$」，能避免大量低级错误。

## 二、复合函数与隐函数

```defs
方法 | 链式法则 | 若 $z=f(u,v)$，$u=u(x,y)$，$v=v(x,y)$，则偏导沿每条路径相加
方法 | 隐函数求导 | 对方程 $F(x,y)=0$ 两边同时对 $x$ 求导，再解出 $y'$
```

```math
label: 多元链式法则
\frac{\partial z}{\partial x}=\frac{\partial z}{\partial u}\frac{\partial u}{\partial x}+\frac{\partial z}{\partial v}\frac{\partial v}{\partial x}
```

```example
title: 隐函数求导
step: 已知 $x^2+y^2=1$，求 $\frac{dy}{dx}$
step: 两边对 $x$ 求导：$2x+2y\,y'=0$
step: 解出 $y'=-\dfrac{x}{y}$（要求 $y\ne0$）
answer: $\dfrac{dy}{dx}=-\dfrac{x}{y}$
```

## 三、多元函数的极值

```defs
定义 | 驻点 | 满足 $f_x=0$ 且 $f_y=0$ 的点
定理 | 二阶判别 | 记 $A=f_{xx}$，$B=f_{xy}$，$C=f_{yy}$，看 $AC-B^2$ 的符号
注意 | 判别结论 | $AC-B^2>0$ 且 $A>0$ 为极小值，$A<0$ 为极大值；$AC-B^2<0$ 不是极值
```

```math
label: 二阶判别式
D=AC-B^2,\quad A=f_{xx}(x_0,y_0),\ B=f_{xy}(x_0,y_0),\ C=f_{yy}(x_0,y_0)
```

```example
title: 判断驻点是否为极值
step: 设 $f(x,y)=x^2+y^2$，驻点为 $(0,0)$
step: $A=2$，$B=0$，$C=2$
step: $D=AC-B^2=4>0$，且 $A=2>0$
answer: $(0,0)$ 是极小值点，极小值为 $0$
```

> [!CAUTION] $D<0$ 时不要硬说极值
> $AC-B^2<0$ 说明该驻点是鞍点，不是极值点。多元函数没有「一阶导变号」这么简单的判别法。

```quiz
choice | 求 $f(x,y)=x^2y$ 对 $x$ 的偏导数 | $2xy$ ;; $x^2$ ;; $2x$ ;; $y$ | A | 把 $y$ 当常数，$(x^2y)_x=2xy$。
blank | 全微分的表达式是 $dz=$ | $f_xdx+f_ydy$ ;; f_x dx + f_y dy | 两个偏导分别乘以自变量微分再相加。
self | 说出二元函数极值二阶判别的结论 | 先求驻点，再算 $D=AC-B^2$；$D>0$ 且 $A>0$ 极小，$A<0$ 极大，$D<0$ 不是极值 | 要写出 $D$ 与 $A$ 的组合判断。
```
