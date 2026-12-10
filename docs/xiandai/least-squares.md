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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 532 326.27" width="532" height="326.27" style="max-width:532px"><g transform="translate(-34,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">无解时，退而求「误差最小」——把 b 投影到列空间</text></g>
<g transform="translate(-34,7.05)"><path d="M 70 244 L 290 184 L 550 210 L 320 270 Z" fill="var(--teal)" opacity="0.10" stroke="var(--teal)" stroke-width="1.4"/></g>
<g transform="translate(-34,7.05)"><text x="96" y="262" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">列空间 C(A)：Ax 能到达的全部位置</text></g>
<g transform="translate(-34,7.05)"><circle cx="310" cy="66" r="4.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-34,7.05)"><text x="310" y="54" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">b（观测数据，不在平面上）</text></g>
<g transform="translate(-34,7.05)"><circle cx="298" cy="216" r="3.8" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-34,7.05)"><text x="262" y="236" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="end" font-weight="600">Ax̂ 投影点</text></g>
<g transform="translate(-34,7.05)"><line x1="310" y1="72" x2="298" y2="212" stroke="var(--muted)" stroke-width="1.7" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-34,7.05)"><text x="322" y="146" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start" font-weight="600">残差 e = b − Ax̂</text></g>
<g transform="translate(-34,7.05)"><text x="322" y="166" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">垂直于整个列空间</text></g>
<g transform="translate(-34,7.05)"><path d="M 287 210 L 290 200 L 300 197" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-34,7.05)"><text x="300" y="300" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">Aᵀe = 0 就是正规方程 AᵀAx̂ = Aᵀb 的全部来源</text></g></svg>
```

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

**算一次最小二乘，再看它为什么不该这么算。** 拟合三个点 $(1,2),(2,3),(3,5)$ 到 $y=kx+b$：

```example
title: 正规方程求直线拟合
step: $A=\begin{pmatrix}1&1\\2&1\\3&1\end{pmatrix}$，$\mathbf{y}=(2,3,5)^{\mathsf T}$，未知 $(k,b)^{\mathsf T}$
step: $A^{\mathsf T}A=\begin{pmatrix}14&6\\6&3\end{pmatrix}$，$A^{\mathsf T}\mathbf{y}=(23,10)^{\mathsf T}$
step: 解 $\begin{cases}14k+6b=23\\6k+3b=10\end{cases}$ 得 $k=1.5,\ b=\dfrac13$
step: 残差 $(2-1.833,\ 3-3.333,\ 5-4.833)=(0.167,-0.333,0.167)$，和为 0 ✓
answer: $y=1.5x+\dfrac13$。残差和为零是正规方程的必然结果（常数列与残差正交）
```

**但正规方程有个硬伤：条件数被平方了。**

```text
cond(AᵀA) = cond(A)²

A 的条件数 10³（不算病态）→ AᵀA 的条件数 10⁶
双精度约有 16 位有效数字 → 解只剩 10 位可信
A 的条件数 10⁸              → AᵀA 的条件数 10¹⁶，结果完全是噪声
```

**所以实际软件不解正规方程**，而是走 QR 或 SVD：

| 方法 | 条件数 | 代价 | 什么时候用 |
| --- | --- | --- | --- |
| 正规方程 | $\operatorname{cond}(A)^2$ | 最快 | 列条件好、追求速度 |
| **QR 分解** | $\operatorname{cond}(A)$ | 约 2 倍 | **默认选择** |
| SVD | $\operatorname{cond}(A)$ | 最慢 | 秩亏损或需要伪逆 |

**「数学上等价、数值上不等价」在这里第二次出现**，而且后果比施密特那次更直接——**条件数平方意味着每损失一位，就真的少一位可信数字**。

**怎么判断自己是否该担心？** 看 $A$ 的列是否接近相关：拟合多项式时，$x,x^2,x^3,\dots$ 在 $[0,1]$ 上几乎共线，条件数增长极快，**这正是高次多项式拟合出名不稳定的原因**。

## 五、自测清单

- [ ] 能说出正规方程为什么会把条件数平方
- [ ] 能解释残差与列空间正交如何导出正规方程
- [ ] 能说出 QR 与 SVD 相对正规方程的取舍

```quiz
choice | 最小二乘解满足的条件是 | $A^\top(A\mathbf{x}-\mathbf{b})=\mathbf{0}$ ;; $A(A^\top\mathbf{x}-\mathbf{b})=\mathbf{0}$ ;; $A\mathbf{x}=\mathbf{b}$ ;; $A^\top A=\mathbf{0}$ | A | 残差与列空间正交，即 $A^\top$ 乘残差为零，这正是正规方程。
blank | 对 $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$，$A^\top A$ 的第一行第二列元素为 | 3 | 第一列 $(1,1,1)$ 与第二列 $(0,1,2)$ 的点积为 $0+1+2=3$。 | 就是两列的内积。
self | 解释为什么加 $\lambda I$ 能让病态问题变稳 | 加上 $\lambda I$ 后最小特征值被抬高到至少 $\lambda$，条件数从 $\sigma_{\max}^2/\sigma_{\min}^2$ 降到可控范围，解不再被小奇异值放大。 | 关键是特征值下界被抬高。
```
