---
level: 进阶
summary: 特征值与特征向量：找矩阵作用下方向不变的向量，理解相似对角化。
tags: [特征值, 特征向量, 对角化]
---

# 特征值与特征向量

> [!ABSTRACT]
> - 特征向量是在矩阵作用下只被拉伸或压缩、方向不变的向量。
> - 求法：解特征方程 $|\lambda E-A|=0$。
> - 不同特征值对应的特征向量线性无关，这是对角化的基础。

## 一、定义与求法

```defs
定义 | 特征值与特征向量 | 若 $A\xi=\lambda\xi$ 且 $\xi\ne0$，则 $\lambda$ 是特征值，$\xi$ 是对应特征向量
定义 | 特征方程 | $|\lambda E-A|=0$，其根就是特征值
定义 | 特征多项式 | $|\lambda E-A|$ 展开得到的关于 $\lambda$ 的多项式
注意 | 零向量 | 特征向量必须是非零向量
```

```math
label: 特征方程的标准写法
|\lambda E-A|=0\quad\Longleftrightarrow\quad A\xi=\lambda\xi,\ \xi\ne0
```

```example
title: 求矩阵的特征值
step: $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$
step: $\lambda E-A=\begin{pmatrix}\lambda-2&-1\\-1&\lambda-2\end{pmatrix}$
step: 行列式 $(\lambda-2)^2-1=0$，即 $\lambda-2=\pm1$
answer: 特征值 $\lambda_1=3$，$\lambda_2=1$
```

```example
title: 求对应特征向量
step: 对 $\lambda=3$，解 $(3E-A)\xi=0$
step: $3E-A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$，方程化为 $\xi_1=\xi_2$
step: 取 $\xi=(1,1)^T$，非零且满足 $A\xi=3\xi$
answer: $\lambda=3$ 的一个特征向量为 $(1,1)^T$
```

> [!TIP] 求特征向量的套路
> 把每个特征值代回 $(\lambda E-A)\xi=0$，解这个齐次方程组，得到的基础解系就是对应的线性无关特征向量。

## 二、性质

```defs
性质 | 迹 | 所有特征值之和等于矩阵主对角线元素之和
性质 | 行列式 | 所有特征值之积等于矩阵的行列式
性质 | 无关性 | 不同特征值对应的特征向量线性无关
注意 | 重根 | 重根对应的线性无关特征向量个数可能小于重数
```

```math
label: 两条常用等式
\sum_{i=1}^n\lambda_i=\operatorname{tr}(A),\qquad \prod_{i=1}^n\lambda_i=|A|
```

## 三、相似对角化

```defs
定义 | 相似 | 若存在可逆矩阵 $P$ 使 $P^{-1}AP=\Lambda$，则 $A$ 相似于对角阵 $\Lambda$
定理 | 可对角化条件 | $n$ 阶矩阵有 $n$ 个线性无关的特征向量时可对角化
方法 | 构造 $P$ | 把 $n$ 个线性无关特征向量按列排成 $P$，则 $P^{-1}AP$ 是对角阵
```

```math
label: 对角化的形式
A=P\Lambda P^{-1},\quad \Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)
```

> [!CAUTION] 特征向量不能为零
> 任何向量都满足 $A0=\lambda0$，如果允许零向量，每个数都会变成「特征值」。定义里明确要求 $\xi\ne0$。

```quiz
choice | 矩阵特征方程是 | $\|\lambda E-A\|=0$ ;; $|\lambda E-A|=0$ ;; $\lambda E-A=0$ ;; $A-\lambda E=0$ | B | 特征方程是特征多项式等于零，即行列式 $|\lambda E-A|=0$。
blank | 若 $A\xi=\lambda\xi$ 且 $\xi\ne0$，则 $\lambda$ 称为 | 特征值 ;; eigenvalue | 这是特征值的定义。
self | 说出矩阵可对角化的条件 | $n$ 阶矩阵有 $n$ 个线性无关的特征向量 | 把这些向量作为列构成可逆矩阵 $P$。
```
