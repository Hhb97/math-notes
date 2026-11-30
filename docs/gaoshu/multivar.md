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


## 四、可微比偏导存在强得多

一元里「可导 ⟺ 可微」，多元里这条等价关系断了：偏导数存在只是沿两条坐标轴方向的变化率，管不住斜方向。

```math
label: 一条安全的充分条件链
\text{偏导连续}\ \Rightarrow\ \text{可微}\ \Rightarrow\ \text{连续};\qquad
\text{偏导存在}\ \not\Rightarrow\ \text{连续}
```

经典反例：$f(x,y)=\dfrac{xy}{x^2+y^2}$（$(x,y)\ne(0,0)$），$f(0,0)=0$。两个偏导在原点都存在且为 $0$，但沿 $y=x$ 趋于 $\dfrac12$，所以不连续。

全微分最常见的用处是**误差估计**：$dz\approx f_x\,dx+f_y\,dy$，把测量误差直接线性传递。

```example
title: 圆柱体积的误差传递
step: $V=\pi r^2h$，故 $dV=2\pi rh\,dr+\pi r^2\,dh$
step: 取 $r=2,h=5,dr=0.02,dh=0.05$
step: $dV\approx 2\pi\cdot2\cdot5\cdot0.02+\pi\cdot4\cdot0.05=0.4\pi+0.2\pi$
answer: 体积误差约 $0.6\pi\approx1.88$
```

- 判断可微：优先看偏导是否连续；不连续时回到定义算 $\Delta z$ 的极限。
- 求极值：先解 $f_x=f_y=0$ 找驻点，再用 $AC-B^2$ 判别。


## 五、自测清单

- [ ] 能复述「偏导存在 / 可微 / 连续」三者的推出关系并各给反例
- [ ] 能用 $\dfrac{xy}{x^2+y^2}$ 说明偏导存在但不连续
- [ ] 能用全微分估算圆柱体积的相对误差

```quiz
choice | 求 $f(x,y)=x^2y$ 对 $x$ 的偏导数 | $2xy$ ;; $x^2$ ;; $2x$ ;; $y$ | A | 把 $y$ 当常数，$(x^2y)_x=2xy$。
blank | 全微分的表达式是 $dz=$ | $f_xdx+f_ydy$ ;; f_x dx + f_y dy | 两个偏导分别乘以自变量微分再相加。
self | 说出二元函数极值二阶判别的结论 | 先求驻点，再算 $D=AC-B^2$；$D>0$ 且 $A>0$ 极小，$A<0$ 极大，$D<0$ 不是极值 | 要写出 $D$ 与 $A$ 的组合判断。
```
