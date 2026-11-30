---
level: 进阶
summary: 线性变换的抽象定义、矩阵表示、核与像，以及基变换下的相似关系。
tags: [线性变换, 矩阵表示, 进阶]
---

# 线性变换与矩阵表示

> [!ABSTRACT]
> - 线性变换是保持加法和数乘的映射，是「向量的函数」。
> - 选定基之后，每个线性变换对应一个矩阵。
> - 换基会让矩阵相似，变换本身没变，只是坐标变了。

## 一、线性变换

```defs
定义 | 线性变换 | $T(u+v)=T(u)+T(v)$ 且 $T(\lambda u)=\lambda T(u)$
定义 | 核 | $\ker T=\{v\mid T(v)=0\}$，被映成零向量的向量集合
定义 | 像 | $\operatorname{Im}T=\{T(v)\mid v\in V\}$
定理 | 秩-零化度 | $\dim\ker T+\dim\operatorname{Im}T=\dim V$
```

```math
label: 线性性的两条要求
T(u+v)=T(u)+T(v),\qquad T(\lambda u)=\lambda T(u)
```

```example
title: 判断一个映射是否线性
step: $T(x,y)=(2x+y,x-y)$
step: 验证加法：$T((x_1,y_1)+(x_2,y_2))=T(x_1,y_1)+T(x_2,y_2)$
step: 验证数乘：$T(\lambda x,\lambda y)=\lambda T(x,y)$
answer: 两条都成立，所以 $T$ 是线性变换
```

> [!TIP] 快速排除法
> 只要出现常数项（如 $T(x)=x+1$）或平方项（如 $T(x)=x^2$），就一定不是线性变换。先扫一眼能省很多时间。

## 二、矩阵表示

```defs
定义 | 矩阵表示 | 给定基 $\mathcal{B}$，把 $T(e_j)$ 的坐标作为第 $j$ 列，得到 $[T]_{\mathcal{B}}$
方法 | 求坐标 | $[T(v)]_{\mathcal{B}}=[T]_{\mathcal{B}}[v]_{\mathcal{B}}$
注意 | 依赖基 | 同一个变换在不同基下矩阵不同
```

```math
label: 矩阵表示的核心等式
[T(v)]_{\mathcal{B}}=[T]_{\mathcal{B}}\,[v]_{\mathcal{B}}
```

```example
title: 求线性变换的矩阵
step: $T(x,y)=(2x+y,x-y)$，取标准基 $e_1=(1,0)$，$e_2=(0,1)$
step: $T(e_1)=(2,1)$，$T(e_2)=(1,-1)$
step: 把这两个坐标作为列
answer: $[T]=\begin{pmatrix}2&1\\1&-1\end{pmatrix}$
```

## 三、基变换与相似

```defs
定理 | 相似关系 | 同一变换在两组基下的矩阵 $A,B$ 满足 $B=P^{-1}AP$
注意 | $P$ 的含义 | 过渡矩阵，列是新基在旧基下的坐标
注意 | 不变量 | 秩、迹、行列式、特征值在相似变换下不变
```

```math
label: 相似变换
B=P^{-1}AP\quad\Rightarrow\quad \operatorname{tr}(B)=\operatorname{tr}(A),\ |B|=|A|
```

> [!CAUTION] 相似与合同不同
> 相似是 $P^{-1}AP$，保持特征值；合同是 $P^TAP$，用于二次型。两者不要混用。


## 四、同一变换，不同矩阵

线性变换是几何对象，矩阵只是它在某组基下的「照片」。换一组基，矩阵变成 $B=P^{-1}AP$，但秩、特征值、行列式、迹都不变。

```math
label: 两个核心子空间
\ker T=\{\mathbf{x}:T\mathbf{x}=\mathbf{0}\};\qquad
\operatorname{Im}T=\{T\mathbf{x}\};\qquad
\dim\ker T+\dim\operatorname{Im}T=\dim V
```

这个维数定理（秩-零化度定理）说明：**信息要么被保留（像空间），要么被丢掉（核），总量守恒**。

```example
title: 求一个变换的矩阵
step: $T(x,y)=(x+y,\ 2x)$，取标准基 $\mathbf{e}_1,\mathbf{e}_2$
step: $T\mathbf{e}_1=(1,2)$，$T\mathbf{e}_2=(1,0)$
step: 按列拼起来
answer: $[T]=\begin{pmatrix}1&1\\2&0\end{pmatrix}$
```

> [!TIP] 怎么选基让矩阵好看
> 想让矩阵是对角形，就取特征向量作基；想让它接近对角形，就取 Jordan 链作基；想做 SVD，就取奇异向量作基。

- 复合变换对应矩阵乘法，顺序不能反。
- 判断线性：$T(\mathbf{0})=\mathbf{0}$ 是必要条件，先用它快速排除。


## 五、自测清单

- [ ] 能说明「同一变换在不同基下的矩阵相似」以及相似保持哪些量
- [ ] 能用秩-零化度定理算出一个变换的核与像的维数
- [ ] 能由 $T$ 在标准基上的像写出变换矩阵

```quiz
choice | 下列映射中是线性变换的是 | $T(x)=x+1$ ;; $T(x,y)=(2x,y)$ ;; $T(x)=x^2$ ;; $T(x)=\sin x$ | B | 只有第二个保持加法和数乘且无常数项。
blank | 同一线性变换在不同基下的矩阵满足 | 相似关系 ;; 相似 | $B=P^{-1}AP$。
self | 说出秩-零化度定理 | $\dim\ker T+\dim\operatorname{Im}T=\dim V$ | 核的维数加像的维数等于空间维数。
```
