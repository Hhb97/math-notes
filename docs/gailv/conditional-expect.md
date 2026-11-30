---
level: 进阶
summary: 条件期望：把随机性按条件分解，是全概率公式与贝叶斯思想的统一形式。
tags: [条件期望, 迭代期望, 进阶]
---

# 条件期望

> [!ABSTRACT]
> - 条件期望 $E(Y\mid X)$ 是 $X$ 的函数，本身也是随机变量。
> - 迭代期望：$E[E(Y\mid X)]=E(Y)$。
> - 条件方差公式把总方差拆成两部分。

## 一、定义与计算

```defs
定义 | 条件期望（离散） | $E(Y\mid X=x)=\sum_y y\,P(Y=y\mid X=x)$
定义 | 条件期望（连续） | $E(Y\mid X=x)=\int y\,f_{Y\mid X}(y\mid x)dy$
注意 | 随机变量性 | $E(Y\mid X)$ 随 $X$ 取值变化，是 $X$ 的函数
注意 | 与条件概率的关系 | 条件期望是条件分布下的平均值
```

```math
label: 条件期望的两种形式
E(Y\mid X=x)=\sum_y y\,p(y\mid x),\qquad E(Y\mid X=x)=\int y f(y\mid x)dy
```

```example
title: 分段条件下的期望
step: 某班级男生占 60%，平均身高 175；女生占 40%，平均身高 165
step: 设 $X$ 表示性别，$Y$ 表示身高
step: $E(Y\mid X=\text{男})=175$，$E(Y\mid X=\text{女})=165$
answer: 总平均 $E(Y)=0.6\times175+0.4\times165=171$
```

## 二、迭代期望与方差

```defs
定理 | 迭代期望 | $E[E(Y\mid X)]=E(Y)$
定理 | 条件方差公式 | $D(Y)=E[D(Y\mid X)]+D[E(Y\mid X)]$
注意 | 直觉 | 总波动 = 组内平均波动 + 组间均值波动
```

```math
label: 两个核心公式
E[E(Y\mid X)]=E(Y),\qquad D(Y)=E[D(Y\mid X)]+D[E(Y\mid X)]
```

```example
title: 用条件方差分解
step: 两个班组，每人产量方差都是 4，两组均值分别为 10 与 20，各占一半
step: 组内平均方差 $E[D(Y\mid X)]=4$
step: 组间均值方差 $D[E(Y\mid X)]=25$
answer: 总方差为 $4+25=29$
```

## 三、常用性质

```defs
性质 | 提出已知量 | $E[g(X)Y\mid X]=g(X)E(Y\mid X)$
性质 | 线性 | $E(aY+bZ\mid X)=aE(Y\mid X)+bE(Z\mid X)$
注意 | 不能提出未知量 | 若变量不是 $X$ 的函数，不能直接提到条件期望外
```

> [!TIP] 条件期望是「按信息分组求平均」
> 已知 $X$ 后，你对 $Y$ 的最佳猜测就是 $E(Y\mid X)$。信息越多，猜测越准，但仍是随机变量。

```quiz
choice | 迭代期望公式是 | $E[E(Y\|X)]=E(X)$ ;; $E[E(Y\|X)]=E(Y)$ ;; $E(Y\|X)=Y$ ;; $D(Y\|X)=D(Y)$ | B | 对条件期望再取期望得到原期望。
blank | 条件期望 $E(Y\|X)$ 是关于什么的函数 | X ;; 随机变量X | 它随 $X$ 的取值变化。
self | 说出条件方差公式的含义 | 总方差等于组内方差的平均加上组间均值的方差 | 分解的是波动来源。
```
