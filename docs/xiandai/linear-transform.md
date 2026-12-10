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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 552 318.27" width="552" height="318.27" style="max-width:552px"><g transform="translate(-24,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">同一个变换，换组基就换个矩阵</text></g>
<g transform="translate(-24,7.05)"><rect x="226" y="46" width="148" height="40" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="300" y="70.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">抽象的线性变换 T</text></g>
<g transform="translate(-24,7.05)"><line x1="170" y1="96" x2="123.11" y2="124.86" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24,7.05)"><path d="M 118 128 L 122.77 121.58 L 125.88 126.63 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,7.05)"><line x1="430" y1="96" x2="476.89" y2="124.86" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24,7.05)"><path d="M 482 128 L 474.12 126.63 L 477.23 121.58 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,7.05)"><text x="140" y="116" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">取基 B₁</text></g>
<g transform="translate(-24,7.05)"><text x="462" y="116" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">取基 B₂</text></g>
<g transform="translate(-24,7.05)"><rect x="40" y="132" width="170" height="46" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="125" y="159.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">A = [T]_{B₁}</text></g>
<g transform="translate(-24,7.05)"><rect x="390" y="132" width="170" height="46" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="475" y="159.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">A′ = [T]_{B₂}</text></g>
<g transform="translate(-24,7.05)"><line x1="214" y1="155" x2="379.25" y2="155" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-24,7.05)"><path d="M 386 155 L 377.64 158.34 L 377.64 151.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24,7.05)"><text x="300" y="142" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">A′ = P⁻¹AP</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="198" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">P 是基变换矩阵：把 B₂ 的坐标翻译成 B₁ 的坐标</text></g>
<g transform="translate(-24,7.05)"><rect x="120" y="222" width="360" height="44" rx="9" fill="none" stroke="var(--border)" stroke-width="1.5"/></g>
<g transform="translate(-24,7.05)"><text x="300" y="240" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">不随基变化的量：行列式、迹、秩、特征值</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="258" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">它们描述的是 T 本身，不是某个矩阵表示</text></g>
<g transform="translate(-24,7.05)"><text x="300" y="292" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">所以「相似矩阵」不是巧合，是同一个变换的不同视角</text></g></svg>
```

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

**换基的具体算一遍。** 设 $T$ 在标准基下的矩阵是 $A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$，新基取 $\mathbf{p}_1=(1,0)^{\mathsf T}$，$\mathbf{p}_2=(1,1)^{\mathsf T}$：

```example
title: 换一组基，矩阵变了但变换没变
step: $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$（新基向量按列排），$P^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$
step: $A'=P^{-1}AP=\begin{pmatrix}1&-1\\0&1\end{pmatrix}\begin{pmatrix}2&1\\0&3\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}$
step: 算得 $A'=\begin{pmatrix}2&0\\0&3\end{pmatrix}$
answer: 在新基下 $T$ 居然是对角的——换基的目的就是找一组让矩阵最简单的基
```

**对角化本质上就是在问：有没有一组基，让这个变换变成「各轴独立缩放」。** 有的话，新基就是特征向量，对角元就是特征值。

**哪些量不随基变化？**

| 量 | 不变吗 | 为什么 |
| --- | --- | --- |
| 行列式 | **不变** | $\det(P^{-1}AP)=\det A$ |
| 迹 | **不变** | $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ |
| 秩 | **不变** | 乘可逆阵不改变秩 |
| 特征值 | **不变** | 特征多项式相同 |
| 具体的矩阵元素 | 变 | 它只是某组基下的"坐标" |
| 特征向量的坐标 | 变 | 方向没变，但坐标表示换了 |

**这张表解释了一个常见困惑**：「为什么迹和行列式这么重要」。因为它们是**变换本身的性质**，而不是你挑的那组基的产物。一个量只要能被基的选择改变，它就不是几何事实。

**$P$ 的方向容易记反。** 记忆方法：$P$ 的**列是新基在旧基下的坐标**，所以 $P$ 把「新坐标」翻译成「旧坐标」。$A'$ 作用在新坐标上，流程是：新坐标 $\xrightarrow{P}$ 旧坐标 $\xrightarrow{A}$ 旧坐标 $\xrightarrow{P^{-1}}$ 新坐标——**连起来正好是 $P^{-1}AP$，顺序一推就出来了。**

## 五、自测清单

- [ ] 能说明「同一变换在不同基下的矩阵相似」以及相似保持哪些量
- [ ] 能用秩-零化度定理算出一个变换的核与像的维数
- [ ] 能由 $T$ 在标准基上的像写出变换矩阵

```quiz
choice | 下列映射中是线性变换的是 | $T(x)=x+1$ ;; $T(x,y)=(2x,y)$ ;; $T(x)=x^2$ ;; $T(x)=\sin x$ | B | 只有第二个保持加法和数乘且无常数项。
blank | 同一线性变换在不同基下的矩阵满足 | 相似关系 ;; 相似 | $B=P^{-1}AP$。
self | 说出秩-零化度定理 | $\dim\ker T+\dim\operatorname{Im}T=\dim V$ | 核的维数加像的维数等于空间维数。
```
