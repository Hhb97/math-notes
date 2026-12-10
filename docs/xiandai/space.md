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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 292.27" width="520" height="292.27" style="max-width:520px"><g transform="translate(-42,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">四个基本子空间，维数被秩锁死</text></g>
<g transform="translate(-42,7.05)"><text x="152" y="50" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">Rⁿ（定义域一侧）</text></g>
<g transform="translate(-42,7.05)"><text x="452" y="50" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">Rᵐ（陪域一侧）</text></g>
<g transform="translate(-42,7.05)"><rect x="58" y="66" width="188" height="52" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-42,7.05)"><text x="152" y="96.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">行空间</text></g>
<g transform="translate(-42,7.05)"><text x="152" y="104" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">维数 = r</text></g>
<g transform="translate(-42,7.05)"><rect x="58" y="132" width="188" height="52" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-42,7.05)"><text x="152" y="162.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">零空间 N(A)</text></g>
<g transform="translate(-42,7.05)"><text x="152" y="170" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">维数 = n − r</text></g>
<g transform="translate(-42,7.05)"><rect x="358" y="66" width="188" height="52" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-42,7.05)"><text x="452" y="96.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">列空间 C(A)</text></g>
<g transform="translate(-42,7.05)"><text x="452" y="104" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">维数 = r</text></g>
<g transform="translate(-42,7.05)"><rect x="358" y="132" width="188" height="52" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-42,7.05)"><text x="452" y="162.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">左零空间</text></g>
<g transform="translate(-42,7.05)"><text x="452" y="170" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">维数 = m − r</text></g>
<g transform="translate(-42,7.05)"><line x1="250" y1="92" x2="347.25" y2="92" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 354 92 L 345.64 95.34 L 345.64 88.66 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><text x="302" y="80" font-size="11" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">A 一一对应</text></g>
<g transform="translate(-42,7.05)"><line x1="250" y1="158" x2="295.22" y2="123.63" stroke="var(--muted)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-42,7.05)"><path d="M 300 120 L 295.88 126.86 L 292.29 122.13 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-42,7.05)"><text x="306" y="150" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">全被压成 0</text></g>
<g transform="translate(-42,7.05)"><text x="300" y="216" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">秩-零化度定理：dim 行空间 + dim 零空间 = n</text></g>
<g transform="translate(-42,7.05)"><text x="300" y="240" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">行秩 = 列秩 = r，所以左右两个 r 是同一个数</text></g>
<g transform="translate(-42,7.05)"><text x="300" y="266" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">一个 3×5 矩阵若秩为 2，零空间一定是 3 维——这是算出来的，不用猜</text></g></svg>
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

**维数公式拿一个具体的例子验一遍。** 在 $\mathbb{R}^3$ 中取

$$V_1=\operatorname{span}\lbrace(1,0,0),(0,1,0)\rbrace,\qquad V_2=\operatorname{span}\lbrace(0,1,0),(0,0,1)\rbrace$$

```example
title: 交与和的维数
step: $\dim V_1=2$（$xOy$ 平面），$\dim V_2=2$（$yOz$ 平面）
step: 交：两个平面相交于 $y$ 轴，$V_1\cap V_2=\operatorname{span}\lbrace(0,1,0)\rbrace$，维数 1
step: 和：三个方向都能张成，$V_1+V_2=\mathbb{R}^3$，维数 3
step: 验公式：$\dim(V_1+V_2)=\dim V_1+\dim V_2-\dim(V_1\cap V_2)=2+2-1=3$ ✓
answer: 公式成立。注意 $2+2=4>3$，多出来的 1 正是被重复计算的交
```

**公式的形状和集合的容斥原理一模一样**，原因也一样：直接相加会把公共部分算两遍。

**一个马上能推出的结论：** $\mathbb{R}^3$ 里两个 2 维子空间**必定相交于至少一条直线**。

```text
若 dim(V₁∩V₂)=0，则 dim(V₁+V₂)=2+2-0=4 > 3，不可能
所以交的维数至少是 1
```

**这解释了为什么三维空间里两个平面不可能只交于一点**——这个几何事实，用维数公式两行就证完了。

**直和的判据也从这里来：**

| 说法 | 等价条件 |
| --- | --- |
| $V_1+V_2$ 是直和 | $V_1\cap V_2=\lbrace \mathbf{0}\rbrace$ |
| 等价地 | $\dim(V_1+V_2)=\dim V_1+\dim V_2$ |
| 等价地 | 每个 $\mathbf{v}\in V_1+V_2$ 的分解 $\mathbf{v}=\mathbf{v}_1+\mathbf{v}_2$ **唯一** |

**第三行是直和在实际中最有用的形式**：分解唯一，坐标才有意义。特征子空间的直和分解之所以重要，正是因为它让「把向量按特征方向拆开」成为一个良定义的操作。

## 五、自测清单

- [ ] 能写出维数公式，并说明为什么交集要减掉一次
- [ ] 能求出两个平面交线的维数与方向向量
- [ ] 能解释换基矩阵 $P$ 的列为什么是新基在旧基下的坐标

```quiz
choice | $\mathbb{R}^3$ 的维数是 | 1 ;; 2 ;; 3 ;; 无穷 | C | 标准基含三个向量，所以维数为 $3$。
blank | 基中向量必须满足的两个条件 | 线性无关且能张成空间 ;; 无关且张成 | 两者缺一不可。
self | 说明为什么同一向量在不同基下坐标不同 | 坐标是相对于所选基的表示系数，基变了，表示的系数自然随之改变 | 用厘米和英寸的类比即可说明。
```
