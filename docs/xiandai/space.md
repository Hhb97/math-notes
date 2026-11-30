---
level: 进阶
summary: 向量空间、基、维数与坐标变换，把「向量组」升级为「空间」的语言。
tags: [向量空间, 基, 坐标]
---

# 向量空间、基与坐标

> [!ABSTRACT]
> - 向量空间是「对加法和数乘封闭」的向量集合。
> - 基是空间里既能张成全部、又线性无关的一组向量。
> - 同一个向量在不同基下的坐标不同，过渡矩阵负责转换。

## 一、向量空间

```defs
定义 | 向量空间 | 非空集合 $V$，对向量加法和数乘封闭，并满足八条运算规律
定义 | 子空间 | $V$ 的非空子集，自身也对加法和数乘封闭
定义 | 生成空间 | 向量组所有线性组合构成的集合，记作 $\text{span}\{\alpha_1,\ldots,\alpha_s\}$
注意 | 验证封闭性 | 任取两个元素相加、任取数乘，结果仍在集合中
```

```math
label: 封闭性的写法
\alpha,\beta\in V\Rightarrow\alpha+\beta\in V;\qquad \lambda\in\mathbb{R},\alpha\in V\Rightarrow\lambda\alpha\in V
```

```example
title: 判断一个集合是否为子空间
step: 设 $W=\{(x,y,0)\mid x,y\in\mathbb{R}\}\subset\mathbb{R}^3$
step: 任取两个元素 $(x_1,y_1,0)+(x_2,y_2,0)=(x_1+x_2,y_1+y_2,0)$，仍在 $W$ 中
step: 数乘 $\lambda(x,y,0)=(\lambda x,\lambda y,0)$，仍在 $W$ 中
answer: $W$ 是 $\mathbb{R}^3$ 的子空间（几何上是 $xy$ 平面）
```

## 二、基与维数

```defs
定义 | 基 | 向量空间中线性无关且能张成整个空间的一组向量
定义 | 维数 | 基所含向量的个数，记作 $\dim V$
定义 | 坐标 | 向量用基线性表示时的系数，记作 $[v]_{\mathcal{B}}$
注意 | 标准基 | $\mathbb{R}^n$ 的自然基为 $e_1,\ldots,e_n$，坐标就是通常的分量
```

```math
label: 用基表示向量
v=x_1\alpha_1+\cdots+x_n\alpha_n\quad\Longleftrightarrow\quad [v]_{\mathcal{B}}=(x_1,\ldots,x_n)^T
```

```example
title: 求向量在给定基下的坐标
step: 在 $\mathbb{R}^2$ 中取基 $\alpha_1=(1,1)$，$\alpha_2=(1,-1)$
step: 设 $v=(3,1)=x_1\alpha_1+x_2\alpha_2$
step: 列方程 $x_1+x_2=3$，$x_1-x_2=1$，解得 $x_1=2$，$x_2=1$
answer: $[v]_{\mathcal{B}}=(2,1)^T$
```

## 三、基变换与过渡矩阵

```defs
定义 | 过渡矩阵 | 由旧基到新基的变换矩阵，记作 $P$
方法 | 坐标变换 | 若 $[\alpha]_{\mathcal{B}_2}=P[\alpha]_{\mathcal{B}_1}$，则 $P$ 的列是新基在旧基下的坐标
注意 | 顺序 | 矩阵乘法顺序不能颠倒，先确认「从谁到谁」
```

```math
label: 坐标变换公式
[\alpha]_{\mathcal{B}_2}=P^{-1}[\alpha]_{\mathcal{B}_1}\quad\text{或按约定写作}\quad [\alpha]_{\mathcal{B}_1}=P[\alpha]_{\mathcal{B}_2}
```

> [!TIP] 把基想成「度量单位」
> 同一段长度，用厘米和英寸表示数字不同。基就是单位，坐标就是「用这套单位量出来的数」。换基等于换单位。


## 四、维数公式与子空间的交并

子空间的维数不能简单相加，因为交集会被重复计算：

```math
label: 维数公式
\dim(U+W)=\dim U+\dim W-\dim(U\cap W)
```

由此得到两个常用推论：

- 若 $\dim U+\dim W>n$（都在 $\mathbb{R}^n$ 中），则 $U\cap W\ne\{\mathbf{0}\}$——「挤不下」，必有公共非零向量。
- 直和 $U\oplus W$ 的条件是 $U\cap W=\{\mathbf{0}\}$，此时 $\dim(U\oplus W)=\dim U+\dim W$。

```example
title: 两个平面的交
step: 在 $\mathbb{R}^3$ 中取 $U=\{(x,y,z):x+y=0\}$，$\dim U=2$
step: $W=\{(x,y,z):x-z=0\}$，$\dim W=2$
step: $2+2-3=1$，故 $\dim(U\cap W)=1$
answer: 交集是一条直线，方向向量解两方程得 $(1,-1,1)$
```

> [!TIP] 坐标是相对的
> 同一个向量在不同基下的坐标不同，但「向量本身」不变。换基矩阵 $P$ 的列就是新基在旧基下的坐标，坐标变换是 $\mathbf{x}_{\text{新}}=P^{-1}\mathbf{x}_{\text{旧}}$。

- 求基：从生成集中挑线性无关的向量，就是该子空间的一组基。
- 判断两个子空间是否相等：互相包含，或维数相等且一个包含另一个。


## 五、自测清单

- [ ] 能写出维数公式，并说明为什么交集要减掉一次
- [ ] 能求出两个平面交线的维数与方向向量
- [ ] 能解释换基矩阵 $P$ 的列为什么是新基在旧基下的坐标

```quiz
choice | $\mathbb{R}^3$ 的维数是 | 1 ;; 2 ;; 3 ;; 无穷 | C | 标准基含三个向量，所以维数为 $3$。
blank | 基中向量必须满足的两个条件 | 线性无关且能张成空间 ;; 无关且张成 | 两者缺一不可。
self | 说明为什么同一向量在不同基下坐标不同 | 坐标是相对于所选基的表示系数，基变了，表示的系数自然随之改变 | 用厘米和英寸的类比即可说明。
```
