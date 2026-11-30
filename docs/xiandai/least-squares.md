---
level: 进阶
summary: 方程无解时怎么求「最接近的解」：正规方程、正交投影与正则化的几何解释。
tags: [最小二乘, 正交投影, 正规方程, 拟合, 进阶]
---

# 最小二乘与正交投影

> [!ABSTRACT]
> - 超定方程组一般无解，但可以求「使残差平方和最小」的近似解。
> - 最优解满足正规方程 $A^\top A\mathbf{x}=A^\top\mathbf{b}$，几何上就是把 $\mathbf{b}$ 投影到 $A$ 的列空间。
> - 理解了投影，就理解了为什么需要正则化、为什么要看条件数。

## 一、无解也能求「最优」

$m$ 个方程、$n$ 个未知数，$m>n$ 时通常无解。工程上不能就此罢手——测量有误差，我们要的是「整体偏差最小」。

```defs
残差 | $\mathbf{r}=A\mathbf{x}-\mathbf{b}$ | 每个方程差多少
目标 | $\min\|\mathbf{r}\|_2^2=\sum_i(a_i^\top\mathbf{x}-b_i)^2$ | 平方和最小
正规方程 | $A^\top A\mathbf{x}=A^\top\mathbf{b}$ | 目标函数的驻点条件
```

```math
label: 正规方程从求导而来
\frac{\partial}{\partial\mathbf{x}}\|A\mathbf{x}-\mathbf{b}\|^2
=2A^\top(A\mathbf{x}-\mathbf{b})=\mathbf{0}
\ \Longrightarrow\ A^\top A\mathbf{x}=A^\top\mathbf{b}
```

> [!TIP] 为什么要用平方而不是绝对值
> 平方可导，能直接求驻点；而且平方和对应「高斯噪声下的极大似然」，有统计依据。绝对值最小（$L_1$）更抗异常值，但要靠迭代求解。

- $A^\top A$ 对称半正定；当 $A$ 列满秩时正定，解唯一。
- 解的形式 $\hat{\mathbf{x}}=(A^\top A)^{-1}A^\top\mathbf{b}$ 里，$(A^\top A)^{-1}A^\top$ 就是伪逆。

## 二、几何：把 b 投影到列空间

$A\mathbf{x}$ 能取到的所有值构成列空间 $\operatorname{Col}(A)$。无解意味着 $\mathbf{b}$ 不在这个空间里，于是只能取空间中离它最近的点。

```math
label: 投影的判据
\mathbf{b}-A\hat{\mathbf{x}}\perp\operatorname{Col}(A)
\iff A^\top(\mathbf{b}-A\hat{\mathbf{x}})=\mathbf{0}
```

这与正规方程是同一句话：**残差必须与每一列正交**。正交 ⟹ 距离最短，这是投影的本质。

```example
title: 拟合一条直线
step: 数据 $(0,1),(1,3),(2,4)$，拟合 $y=a+bx$
step: $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$，$\mathbf{b}=(1,3,4)^\top$
step: $A^\top A=\begin{pmatrix}3&3\\3&5\end{pmatrix}$，$A^\top\mathbf{b}=(8,11)^\top$
step: 解得 $a=\dfrac{7}{6}$，$b=\dfrac{3}{2}$
answer: 拟合直线 $y=\dfrac76+\dfrac32x$
```

## 三、数值上的坑：条件数与正则化

正规方程会把条件数平方：$\kappa(A^\top A)=\kappa(A)^2$。所以直接解正规方程在 $A$ 病态时很不稳，实践中用 QR 分解或 SVD。

```math
label: 岭回归（$L_2$ 正则）
\hat{\mathbf{x}}=(A^\top A+\lambda I)^{-1}A^\top\mathbf{b}
```

加 $\lambda I$ 有两个效果：保证矩阵可逆（哪怕 $A$ 列不满秩），并抑制系数过大——这就是机器学习里「正则化防止过拟合」的代数解释。

> [!CAUTION] 不要显式求逆
> 数值上几乎从不计算 $(A^\top A)^{-1}$，而是解线性方程组或直接用 SVD。手算练习可以求逆，写代码时要避免。

- 判断是否病态：看最小奇异值与最大奇异值之比。
- $\lambda$ 越大，解越稳但偏差越大，需要交叉验证选。

## 四、和线代其他部分的关系

| 概念 | 在最小二乘里的角色 |
| --- | --- |
| 列空间 | 能表示的所有 $\mathbf{b}$ |
| 正交投影 | 最优近似的几何动作 |
| 秩 | 列满秩才有唯一解 |
| SVD | 稳定求解与降维（截断小奇异值） |
| 二次型 | 目标函数是 $\mathbf{x}^\top A^\top A\mathbf{x}$，正定 ⟹ 唯一极小 |

> [!TIP] 一句话总结
> 最小二乘 = 把「解方程」换成「求投影」，投影的正交条件又写成正规方程。三件事其实是一件事。

```quiz
choice | 最小二乘解满足的条件是 | $A^\top(A\mathbf{x}-\mathbf{b})=\mathbf{0}$ ;; $A(A^\top\mathbf{x}-\mathbf{b})=\mathbf{0}$ ;; $A\mathbf{x}=\mathbf{b}$ ;; $A^\top A=\mathbf{0}$ | A | 残差与列空间正交，即 $A^\top$ 乘残差为零，这正是正规方程。
blank | 对 $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$，$A^\top A$ 的第一行第二列元素为 | 3 | 第一列 $(1,1,1)$ 与第二列 $(0,1,2)$ 的点积为 $0+1+2=3$。 | 就是两列的内积。
self | 解释为什么加 $\lambda I$ 能让病态问题变稳 | 加上 $\lambda I$ 后最小特征值被抬高到至少 $\lambda$，条件数从 $\sigma_{\max}^2/\sigma_{\min}^2$ 降到可控范围，解不再被小奇异值放大。 | 关键是特征值下界被抬高。
```
