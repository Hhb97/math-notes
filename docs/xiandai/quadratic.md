---
level: 进阶
summary: 二次型及其矩阵表示、正交变换化标准形、正定矩阵的判别。
tags: [二次型, 正定, 进阶]
---

# 二次型与正定矩阵

> [!ABSTRACT]
> - 二次型是二次齐次多项式，可用对称矩阵表示。
> - 正交变换能把它化为只含平方项的标准形。
> - 正定矩阵的所有特征值为正，判别用顺序主子式最方便。

## 一、二次型与矩阵表示

```defs
定义 | 二次型 | $f(x_1,\ldots,x_n)=\sum a_{ij}x_ix_j$，每项次数都是二
定义 | 对称矩阵 | $A=A^T$，二次型可写成 $f=x^TAx$
注意 | 交叉项 | $x_ix_j$ 的系数平分到 $a_{ij}$ 与 $a_{ji}$，各占一半
注意 | 唯一性 | 对称矩阵表示唯一
```

```math
label: 二次型的矩阵形式
f(x_1,x_2)=x_1^2+4x_1x_2+3x_2^2
\ \Longleftrightarrow\ A=\begin{pmatrix}1&2\\2&3\end{pmatrix}
```

```example
title: 写出二次型的矩阵
step: $f=x^2+2xy+3y^2$
step: 平方项系数放对角线：$a_{11}=1$，$a_{22}=3$
step: 交叉项系数 $2$ 平分：$a_{12}=a_{21}=1$
step: 得到 $A=\begin{pmatrix}1&1\\1&3\end{pmatrix}$
answer: $f=x^TAx$，其中 $A$ 如上
```

## 二、标准形与惯性定理

```defs
方法 | 正交变换 | 对实对称矩阵 $A$，存在正交矩阵 $P$ 使 $P^TAP$ 为对角阵
定义 | 标准形 | 只含平方项的形式 $\lambda_1 y_1^2+\cdots+\lambda_n y_n^2$
定理 | 惯性定理 | 标准形中正系数与负系数的个数不随变换改变
注意 | 系数来源 | 对角元就是矩阵的特征值
```

```math
label: 正交变换化标准形
x=Py\ \Rightarrow\ x^TAx=y^T(P^TAP)y=\sum\lambda_i y_i^2
```

```example
title: 化为标准形
step: 二次型矩阵 $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$
step: 特征值 $\lambda_1=3$，$\lambda_2=1$
step: 对应正交单位特征向量构成 $P$
answer: 标准形为 $3y_1^2+y_2^2$
```

## 三、正定矩阵

```defs
定义 | 正定 | 对任意非零 $x$，$x^TAx>0$
定义 | 半正定 | $x^TAx\ge0$
定理 | 特征值判别 | 对称矩阵正定当且仅当所有特征值大于零
定理 | 顺序主子式判别 | 各阶顺序主子式全为正，则正定
注意 | 应用 | 正定矩阵对应椭球，也是优化中的凸性条件
```

```math
label: 二阶矩阵的正定判别
A=\begin{pmatrix}a&b\\b&c\end{pmatrix}\text{ 正定}\ \Longleftrightarrow\ a>0,\ ac-b^2>0
```

```example
title: 判断正定
step: $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$
step: 一阶顺序主子式 $2>0$
step: 二阶行列式 $4-1=3>0$
answer: 各阶顺序主子式为正，矩阵正定
```

> [!CAUTION] 对称是前提
> 正定判别通常针对实对称矩阵。一般矩阵谈「正定」要先确认对称性，否则结论可能不成立。


## 四、正定性的五条等价判据

判断二次型 $f=\mathbf{x}^\top A\mathbf{x}$ 是否正定，有五条随时可切换的判据：

```defs
特征值 | 所有 $\lambda_i>0$
顺序主子式 | 各阶顺序主子式全大于 0（最常用）
配方法 | 配方后所有平方项系数为正
合同 | 与单位矩阵合同：$A=P^\top P$
定义 | 对任意 $\mathbf{x}\ne\mathbf{0}$ 有 $\mathbf{x}^\top A\mathbf{x}>0$
```

```math
label: 二阶情形可以直接算
A=\begin{pmatrix}a&b\\b&c\end{pmatrix}\ \text{正定}\iff a>0\ \text{且}\ ac-b^2>0
```

```example
title: 判定含参二次型
step: $f=x_1^2+2x_1x_2+tx_2^2$ 的矩阵为 $\begin{pmatrix}1&1\\1&t\end{pmatrix}$
step: 一阶顺序主子式 $1>0$
step: 二阶顺序主子式 $t-1>0$
answer: 当 $t>1$ 时正定；$t=1$ 时半正定；$t<1$ 时不正定
```

> [!CAUTION] 只看对角线不够
> 对角线元素都大于 0 并不能保证正定。$\begin{pmatrix}1&2\\2&1\end{pmatrix}$ 的对角线都是 1，但特征值为 $3,-1$。

- 化标准形：正交变换保持几何形状（长度不变），配方法计算更快。
- 惯性定理：不论用什么可逆变换，正、负平方项的个数都不变。


## 五、自测清单

- [ ] 能说出正定的至少四条等价判据，并各举一个适用场景
- [ ] 能用顺序主子式判定含参二次型的正定性
- [ ] 能举出「对角线全正但不正定」的反例

```quiz
choice | 二次型 $x^2+2xy+3y^2$ 的矩阵中 $a_{12}$ 是 | 2 ;; 1 ;; 3 ;; 0 | B | 交叉项系数平分，$a_{12}=a_{21}=1$。
blank | 实对称矩阵正定等价于所有特征值 | 大于零 ;; 为正 | 特征值判别法。
self | 说出顺序主子式判别法 | 各阶顺序主子式都大于零则矩阵正定 | 二阶情形是 $a>0$ 且 $ac-b^2>0$。
```
