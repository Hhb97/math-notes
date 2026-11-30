---
level: 核心
summary: 导数就是瞬时变化率。从定义出发，掌握基本求导公式、四则运算与复合函数求导。
tags: [导数, 求导法则, 核心]
---

# 导数与求导法则

> [!ABSTRACT]
> - 导数是差商当 $\Delta x\to 0$ 时的极限，几何意义是切线斜率。
> - 先记基本公式，再练四则法则和复合函数（链式法则）。
> - 复合函数求导最容易漏乘内层导数。

## 一、导数的定义

```defs
定义 | 导数 | $f'(x_0)=\displaystyle\lim_{\Delta x\to 0}\frac{f(x_0+\Delta x)-f(x_0)}{\Delta x}$
定义 | 可导 | 上述极限存在，此时函数在 $x_0$ 处可导
性质 | 可导与连续 | 可导一定连续；连续不一定可导
注意 | 几何意义 | $f'(x_0)$ 是曲线 $y=f(x)$ 在 $x_0$ 处切线的斜率
```

```math
label: 导数的两种常用写法
f'(x)=\frac{dy}{dx}=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}
```

```example
title: 用定义求 $f(x)=x^2$ 的导数
step: 写出差商 $\dfrac{(x+h)^2-x^2}{h}$
step: 展开分子：$x^2+2xh+h^2-x^2=2xh+h^2$
step: 约去 $h$（因为 $h\ne0$），得 $2x+h$
step: 令 $h\to0$，得到 $2x$
answer: $(x^2)'=2x$
```

> [!TIP] 凸角不可导
> $y=|x|$ 在 $x=0$ 处连续，但左右导数分别是 $-1$ 和 $1$，所以不可导。图像上有尖角的地方通常不可导。

## 二、基本公式与四则法则

```math
label: 必须熟记的基本导数
(c)'=0,\quad (x^n)'=nx^{n-1},\quad (\sin x)'=\cos x,\quad (\cos x)'=-\sin x
(e^x)'=e^x,\quad (\ln x)'=\frac1x,\quad (\tan x)'=\sec^2 x
```

```math
label: 四则运算法则
(u\pm v)'=u'\pm v',\quad (uv)'=u'v+uv',\quad \left(\frac uv\right)'=\frac{u'v-uv'}{v^2}
```

```example
title: 求 $f(x)=x^2\sin x$ 的导数
step: 识别为乘积，设 $u=x^2$，$v=\sin x$
step: $u'=2x$，$v'=\cos x$
step: 用乘积法则：$f'=u'v+uv'=2x\sin x+x^2\cos x$
answer: $f'(x)=2x\sin x+x^2\cos x$
```

## 三、复合函数与链式法则

```defs
方法 | 链式法则 | 若 $y=f(u)$，$u=g(x)$，则 $\dfrac{dy}{dx}=f'(u)\cdot g'(x)$
注意 | 常见错误 | 只对外层求导，忘记乘以内层导数
```

```math
label: 链式法则的记忆法
\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}\quad\text{（外层导数 × 内层导数）}
```

```example
title: 求 $y=\sin(x^2)$ 的导数
step: 外层是 $\sin u$，内层是 $u=x^2$
step: 外层导数 $\cos u$，内层导数 $2x$
step: 相乘：$\cos(x^2)\cdot 2x$
answer: $y'=2x\cos(x^2)$
```

```example
title: 求 $y=\dfrac{1}{1+x^2}$ 的导数
step: 写成复合形式 $y=(1+x^2)^{-1}$
step: 外层：$-1\cdot(1+x^2)^{-2}$，内层：$2x$
step: 相乘得 $-2x(1+x^2)^{-2}$
answer: $y'=-\dfrac{2x}{(1+x^2)^2}$
```

> [!CAUTION] 商的导数别把分母也当成常数
> $\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}$，分子是「上导下不导减上不导下导」。别忘了平方在分母。

```quiz
choice | $\dfrac{d}{dx}\sin(x^2)=$ | $\cos(x^2)$ ;; $2x\cos(x^2)$ ;; $2\cos x$ ;; $x^2\cos x$ | B | 链式法则：外层 $\cos(x^2)$ 乘以内层 $2x$。
blank | 若 $f(x)=x^3$，则 $f'(2)=$ | 12 ;; 十二 | 先求导 $3x^2$，再代入 $x=2$ 得 $12$。
self | 说明为什么 $y=|x|$ 在 $x=0$ 处不可导 | 左导数为 $-1$，右导数为 $1$，左右不相等，所以导数不存在 | 关键是左右导数不相等。
```
