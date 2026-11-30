---
level: 进阶
summary: 奇异值分解 SVD：把任意矩阵拆成旋转、拉伸、旋转三步，连接秩、范数与低秩近似。
tags: [SVD, 矩阵分解, 应用]
---

# 奇异值分解 SVD

> [!ABSTRACT]
> - SVD 对任意矩阵都存在，不像对角化那样受限制。
> - $A=U\Sigma V^T$，两侧是正交矩阵，中间是对角矩阵。
> - 奇异值衡量各方向的拉伸倍数，可用于降维与压缩。

## 一、分解的形式

```defs
定义 | 奇异值分解 | $A=U\Sigma V^T$，$U,V$ 正交，$\Sigma$ 对角且对角元非负
定义 | 奇异值 | $\Sigma$ 的对角元 $\sigma_1\ge\sigma_2\ge\cdots\ge0$
注意 | 与特征值不同 | 奇异值对任意矩阵有定义，不要求方阵或对称
注意 | 来源 | $\sigma_i$ 是 $A^TA$ 的特征值的正平方根
```

```math
label: SVD 的形式
A_{m\times n}=U_{m\times m}\ \Sigma_{m\times n}\ V^T_{n\times n}
```

```example
title: 从 $A^TA$ 求奇异值
step: 设 $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$，则 $A^TA=\begin{pmatrix}1&0\\0&4\end{pmatrix}$
step: $A^TA$ 的特征值为 $1$ 和 $4$
step: 奇异值为 $\sqrt1=1$，$\sqrt4=2$
answer: $\Sigma=\begin{pmatrix}2&0\\0&1\end{pmatrix}$（按降序排列）
```

> [!TIP] 几何图像
> $V^T$ 先旋转输入空间，$\Sigma$ 沿坐标轴拉伸，$U$ 再旋转输出空间。任何线性变换都能这样拆。

## 二、与秩和范数的关系

```defs
性质 | 秩 | 非零奇异值的个数等于矩阵的秩
性质 | Frobenius 范数 | $\|A\|_F=\sqrt{\sum\sigma_i^2}$
性质 | 谱范数 | $\|A\|_2=\sigma_1$，最大拉伸倍数
注意 | 低秩近似 | 保留最大的 k 个奇异值，可得到最佳 k 秩近似
```

```math
label: 最佳低秩近似（Eckart-Young）
A_k=\sum_{i=1}^{k}\sigma_i u_i v_i^T,\qquad \|A-A_k\|_2=\sigma_{k+1}
```

```example
title: 低秩近似的意义
step: 一个矩阵的奇异值为 $10,5,0.1,0.05$
step: 保留前两个，误差的谱范数为 $0.1$
step: 用两个秩一矩阵的和就能近似原矩阵
answer: 这就是图像压缩和推荐系统中降维的基本原理
```

## 三、计算步骤与误区

```defs
方法 | 计算流程 | 先求 $A^TA$ 的特征向量组成 $V$；再算 $u_i=Av_i/\sigma_i$ 补成 $U$
注意 | 零奇异值 | 对应 $A$ 的零空间方向，$u_i$ 需要从正交补中补全
注意 | 数值稳定 | 实际计算不直接构造 $A^TA$，以免平方放大误差
```

> [!CAUTION] SVD 不唯一
> 对应相同奇异值的子空间内，正交基可以任意旋转；完整 SVD 的 $U,V$ 不唯一，但奇异值唯一。

```quiz
choice | 矩阵的秩等于 | 特征值个数 ;; 非零奇异值个数 ;; 行数 ;; 列数 | B | 非零奇异值的个数就是秩。
blank | 奇异值是 $A^TA$ 特征值的 | 正平方根 ;; 平方根 | 非负的那些平方根。
self | 说出 SVD 的几何解释 | 先旋转输入，再沿坐标轴拉伸，最后旋转输出 | 对应 $V^T$、$\Sigma$、$U$ 三步。
```
