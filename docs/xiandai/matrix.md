---
level: 核心
summary: 矩阵的加法、数乘、乘法、转置，以及矩阵乘法的运算规律。
tags: [矩阵, 运算, 核心]
---

# 矩阵与运算

> [!ABSTRACT]
> - 矩阵是数表，加减按元素做，乘法是「行乘列」。
> - 矩阵乘法一般不满足交换律，这是和数的乘法最大的不同。
> - 单位矩阵 $E$ 在矩阵乘法里扮演数字 $1$ 的角色。

## 一、矩阵的基本概念

```defs
定义 | 矩阵 | $m$ 行 $n$ 列的数表，记作 $A=(a_{ij})_{m\times n}$
定义 | 方阵 | 行数等于列数的矩阵
定义 | 单位矩阵 | 主对角线为 $1$、其余为 $0$ 的方阵，记作 $E$ 或 $I$
定义 | 零矩阵 | 所有元素都是 $0$ 的矩阵
```

```math
label: 单位矩阵（三阶）
E=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}
```

```example
title: 判断矩阵能否相加
step: $A$ 是 $2\times3$ 矩阵，$B$ 是 $3\times2$ 矩阵
step: 矩阵加法要求行数和列数分别相同
step: $A+B$ 没有意义
answer: 只有同型矩阵才能相加减
```

## 二、矩阵乘法

```defs
定义 | 矩阵乘法 | $A_{m\times s}$ 乘 $B_{s\times n}$ 得到 $C_{m\times n}$，$c_{ij}$ 是 $A$ 第 $i$ 行与 $B$ 第 $j$ 列对应元素乘积之和
注意 | 维度匹配 | 左矩阵的列数必须等于右矩阵的行数
注意 | 不交换 | 一般 $AB\ne BA$，甚至 $AB$ 有意义时 $BA$ 可能无意义
```

```math
label: 矩阵乘法的元素公式
c_{ij}=\sum_{k=1}^{s}a_{ik}b_{kj}
```

```example
title: 计算矩阵乘积
step: $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，$B=\begin{pmatrix}0&1\\2&3\end{pmatrix}$
step: 第一行第一列：$1\times0+2\times2=4$
step: 第一行第二列：$1\times1+2\times3=7$
step: 第二行第一列：$3\times0+4\times2=8$；第二行第二列：$3\times1+4\times3=15$
answer: $AB=\begin{pmatrix}4&7\\8&15\end{pmatrix}$
```

> [!TIP] 用「行扫列」的节奏算
> 算出结果矩阵第 $i$ 行第 $j$ 列时，用左手的第 $i$ 行去点乘右手的第 $j$ 列。先固定行，再扫各列，比逐元素乱算更不容易错。

## 三、转置与运算律

```defs
定义 | 转置 | 把矩阵的行与列互换，记作 $A^T$
性质 | 转置的乘法 | $(AB)^T=B^TA^T$，注意顺序要反过来
性质 | 结合律 | $(AB)C=A(BC)$
性质 | 分配律 | $A(B+C)=AB+AC$
```

```math
label: 矩阵乘法的基本性质
AE=EA=A,\qquad A(BC)=(AB)C,\qquad k(AB)=(kA)B
```

```example
title: 验证转置的乘法公式
step: 设 $A$ 为 $2\times3$，$B$ 为 $3\times2$，则 $AB$ 是 $2\times2$
step: $(AB)^T$ 也是 $2\times2$
step: $B^T$ 是 $2\times3$，$A^T$ 是 $3\times2$，乘积 $B^TA^T$ 也是 $2\times2$
answer: 维度一致，且 $(AB)^T=B^TA^T$ 成立
```

> [!CAUTION] 不能有 $AB=AC\Rightarrow B=C$
> 矩阵乘法没有消去律。除非 $A$ 可逆，否则不能约去左边的 $A$。这是考试里高频的逻辑陷阱。

```quiz
choice | 矩阵乘法 $AB$ 有意义的条件是 | $A$ 的行数等于 $B$ 的列数 ;; $A$ 的列数等于 $B$ 的行数 ;; 两者都是方阵 ;; 任意矩阵都可乘 | B | 左矩阵的列数必须等于右矩阵的行数。
blank | 单位矩阵通常用字母什么表示 | $E$ 或 $I$ ;; E ;; I | 单位矩阵在乘法中起 $1$ 的作用。
self | 说明为什么矩阵乘法一般不满足交换律 | 维度可能不匹配；即使都是方阵，交换后结果通常也不同 | 举一个二阶方阵的例子即可验证。
```
