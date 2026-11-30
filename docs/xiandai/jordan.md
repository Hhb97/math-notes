---
level: 进阶
summary: 当矩阵不能对角化时，Jordan 标准形给出最接近对角的形式，揭示广义特征向量。
tags: [Jordan标准形, 对角化, 进阶]
---

# 相似变换与 Jordan 标准形

> [!ABSTRACT]
> - 不是所有矩阵都能对角化，重根时可能缺少足够的特征向量。
> - Jordan 块在特征值处放对角元，上方再补 1。
> - 广义特征向量补全「缺失的方向」，让矩阵相似于 Jordan 形。

## 一、为什么需要对角化之外

```defs
定义 | 可对角化 | 存在可逆 $P$ 使 $P^{-1}AP$ 为对角阵
注意 | 失效情形 | 特征值重数大于对应线性无关特征向量个数
定义 | 代数重数 | 特征值作为特征方程根的重数
定义 | 几何重数 | 对应特征空间的维数
定理 | 可对角化条件 | 每个特征值的代数重数等于几何重数
```

```math
label: Jordan 块
J_k(\lambda)=\begin{pmatrix}\lambda&1&&\\ &\lambda&1&\\ &&\ddots&1\\ &&&\lambda\end{pmatrix}
```

```example
title: 观察一个不可对角化矩阵
step: $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$
step: 特征值 $\lambda=2$，代数重数为 2
step: $A-2E=\begin{pmatrix}0&1\\0&0\end{pmatrix}$，秩为 1，特征空间维数为 1
answer: 几何重数小于代数重数，不能对角化
```

## 二、Jordan 标准形

```defs
定义 | Jordan 标准形 | 分块对角矩阵，每块是一个 Jordan 块
定理 | 存在性 | 任意复矩阵都相似于某个 Jordan 标准形
注意 | 块的数量 | 等于线性无关特征向量的总数
注意 | 块的大小 | 由广义特征向量的链长决定
```

```math
label: Jordan 标准形的结构
J=\operatorname{diag}\big(J_{k_1}(\lambda_1),J_{k_2}(\lambda_2),\ldots\big)
```

```example
title: 写出上例的 Jordan 形
step: 已知 $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ 本身就是一个 Jordan 块
step: 特征值 2，上对角线为 1
step: 只有一个特征向量，所以只有一个块
answer: $A$ 已是 Jordan 标准形 $J_2(2)$
```

## 三、广义特征向量

```defs
定义 | 广义特征向量 | 满足 $(A-\lambda E)^k v=0$ 的非零向量
方法 | 构造 Jordan 链 | 从特征向量出发，逐级解 $(A-\lambda E)v_{i+1}=v_i$
注意 | 链长 | 等于对应 Jordan 块的阶数
```

```math
label: 广义特征向量的定义
(A-\lambda E)^k v=0\ (k\ge1),\quad v\ne0
```

> [!TIP] 什么时候真正需要它
> 求矩阵幂 $A^n$、矩阵函数或微分方程组的解时，Jordan 形能保留对角化之外的信息。单纯判断可逆或求秩并不需要它。


## 四、不可对角化时怎么办

当几何重数不足，矩阵不能对角化，但可以化成 Jordan 标准形：对角线上是特征值，上对角线是 1。

```math
label: 一个 2 阶 Jordan 块
J_2(\lambda)=\begin{pmatrix}\lambda&1\\0&\lambda\end{pmatrix}
=\lambda I+N,\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix},\ N^2=0
```

这种「对角 + 幂零」的拆法让矩阵幂变得可算：

```math
label: 利用幂零性展开
J^k=(\lambda I+N)^k=\lambda^kI+k\lambda^{k-1}N
```

因为 $N^2=0$，二项式展开只到一次项就停了。求 $e^{At}$ 时同理。

> [!TIP] 怎么找 Jordan 链
> 对每个特征值，先求 $\ker(A-\lambda I)$ 得到特征向量，再解 $(A-\lambda I)\mathbf{v}_2=\mathbf{v}_1$ 得到广义特征向量。链的长度就是块的大小。

- 判断是否可对角化：所有特征值的代数重数 = 几何重数。
- Jordan 形在不计块排列时唯一，所以它是「相似类」的标准代表。


## 五、自测清单

- [ ] 能写出 2 阶、3 阶 Jordan 块，并说明 1 的位置含义
- [ ] 能利用 $N^2=0$ 快速算出 Jordan 块的幂
- [ ] 能对一个 3 阶矩阵判断是否可对角化，不可对角化时求出 Jordan 链

```quiz
choice | 矩阵不可对角化的原因是 | 行列式为零 ;; 某特征值的几何重数小于代数重数 ;; 矩阵不可逆 ;; 特征值为负 | B | 缺少足够的线性无关特征向量。
blank | Jordan 块主对角线上方通常是 | 1 ;; 一 | 上对角线填 1，其余为零。
self | 说出代数重数与几何重数的区别 | 代数重数是特征根的重数，几何重数是对应特征空间的维数 | 可对角化要求两者相等。
```
