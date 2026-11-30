---
level: 衔接
summary: 极限是高数的第一把钥匙。从「无限靠近」的直觉出发，掌握计算方法与两个重要极限。
tags: [极限, 衔接, 计算方法]
---

# 极限的概念与计算

> [!ABSTRACT]
> - 极限说的是「无限靠近某个值」，不要求真的取到那个点。
> - 计算顺序：先代入，出现 $0/0$ 等未定式再变形。
> - 两个重要极限要记牢，它们是后面导数与级数的基础。

## 一、极限到底在说什么

```defs
定义 | 极限 | 当 $x$ 无限接近 $x_0$（但不等于 $x_0$）时，$f(x)$ 无限接近常数 $A$，记作 $\lim_{x\to x_0}f(x)=A$
注意 | 不等于值 | 极限关注的是「附近」，不是 $x_0$ 那一点的函数值
注意 | 双侧 | 通常要求左右两侧靠近得到同一个值
```

```math
label: 极限的记号
\lim_{x\to x_0}f(x)=A \quad \Longleftrightarrow \quad x\to x_0 \text{ 时 } f(x)\to A
```

```example
title: 先看一个会取不到的极限
step: 设 $f(x)=\dfrac{x^2-1}{x-1}$，定义域不含 $x=1$
step: 直接代入 $x=1$ 得到 $0/0$，这是未定式，不是答案
step: 因式分解：$f(x)=\dfrac{(x-1)(x+1)}{x-1}=x+1$（$x\ne 1$）
step: 当 $x\to 1$ 时，$x+1\to 2$
answer: $\displaystyle\lim_{x\to 1}\frac{x^2-1}{x-1}=2$，尽管 $f(1)$ 根本没有定义
```

> [!TIP] 未定式不是「不能算」
> $0/0$、$\infty/\infty$、$0\cdot\infty$、$1^\infty$ 都叫未定式，意思是「现有信息不足，需要变形」。**先变形，再代入。**

## 二、常用计算方法

按顺序尝试：

1. **直接代入**：能算出数就不是未定式。
2. **因式分解 / 有理化**：处理 $0/0$。
3. **分子分母同除最高次**：处理 $x\to\infty$ 的有理式。
4. **等价无穷小替换**：处理乘除因子中的常见函数。
5. **洛必达法则**：处理 $0/0$ 与 $\infty/\infty$，后面章节再展开。

```math
label: 两个重要极限
\lim_{x\to 0}\frac{\sin x}{x}=1, \qquad \lim_{x\to\infty}\left(1+\frac{1}{x}\right)^x=e
```

```math
label: 常用的等价无穷小（$x\to 0$）
\sin x\sim x,\quad \tan x\sim x,\quad \ln(1+x)\sim x,\quad e^x-1\sim x,\quad 1-\cos x\sim \frac{x^2}{2}
```

```example
title: 有理化求极限
step: 求 $\displaystyle\lim_{x\to 0}\frac{\sqrt{1+x}-1}{x}$
step: 直接代入得 $0/0$，对分子有理化，乘共轭式
step: $\dfrac{\sqrt{1+x}-1}{x}\cdot\dfrac{\sqrt{1+x}+1}{\sqrt{1+x}+1}=\dfrac{(1+x)-1}{x(\sqrt{1+x}+1)}=\dfrac{1}{\sqrt{1+x}+1}$
step: 现在直接代入 $x=0$，得到 $\frac{1}{2}$
answer: 极限为 $\dfrac{1}{2}$
```

> [!CAUTION] 等价无穷小只能在乘除中替换
> $\sin x\sim x$ 用于因子替换没问题，但在 $\sin x - x$ 这类加减式里直接替换会得到错误答案。加减结构要考虑更高阶项。

## 三、左右极限与无穷大

```defs
定义 | 左极限 | 从 $x_0$ 左侧靠近时的极限，记作 $\lim_{x\to x_0^-}f(x)$
定义 | 右极限 | 从 $x_0$ 右侧靠近时的极限，记作 $\lim_{x\to x_0^+}f(x)$
性质 | 存在的条件 | 左右极限都存在且相等，极限才存在
```

```math
label: 分段函数在分界点必须检查左右
f(x)=\begin{cases}x+1,&x>0,\\x-1,&x\le 0.\end{cases}
\quad \lim_{x\to 0^+}f(x)=1,\ \lim_{x\to 0^-}f(x)=-1
```

> [!WARNING] 无穷大不是数
> 写 $\lim_{x\to 0}\frac{1}{x^2}=+\infty$ 表示「无限增大」，不是极限等于某个实数。若左右趋势不同，就说极限不存在。

```quiz
choice | 求 $\lim_{x\to 1}\frac{x^2-1}{x-1}$ | $0$ ;; $1$ ;; $2$ ;; 不存在 | C | 因式分解后约去 $x-1$，得到 $x+1$，代入 $x=1$ 得 $2$。
blank | $\lim_{x\to 0}\frac{\sin x}{x}=$ | 1 ;; 一 | 这是第一个重要极限。
self | 说明为什么 $[f(x)]$ 在 $x_0$ 处的值不影响 $\lim_{x\to x_0}f(x)$ | 极限只看 $x_0$ 附近但不等于 $x_0$ 时的函数值，因此该点本身取什么值都不改变极限 | 关键是「去心邻域」这个思想。
```
