---
level: 核心
summary: 逆矩阵与初等变换：判断可逆、求逆矩阵，以及用初等变换化简矩阵。
tags: [逆矩阵, 初等变换, 秩]
---

# 逆矩阵与初等变换

> [!ABSTRACT]
> - 逆矩阵相当于矩阵的「倒数」，满足 $AB=BA=E$。
> - 方阵可逆的等价条件很多，行列式非零是最常用的一个。
> - 初等行变换既能求逆，也能求秩和解方程组。

## 一、逆矩阵

```defs
定义 | 逆矩阵 | 对方阵 $A$，若存在 $B$ 使 $AB=BA=E$，则 $A$ 可逆，$B=A^{-1}$
定理 | 可逆条件 | $A$ 可逆当且仅当 $|A|\ne0$
性质 | 唯一性 | 逆矩阵若存在则唯一
性质 | 乘积的逆 | $(AB)^{-1}=B^{-1}A^{-1}$，顺序要反过来
```

```math
label: 二阶矩阵的逆
A=\begin{pmatrix}a&b\\c&d\end{pmatrix},\ |A|\ne0\ \Rightarrow\
A^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}
```

```example
title: 求二阶矩阵的逆
step: $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$，行列式 $|A|=2-1=1\ne0$
step: 套公式，交换主对角线元素，副对角线取负
step: $A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$
step: 检验：$AA^{-1}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$
answer: $A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$
```

> [!TIP] 可逆的等价说法
> $|A|\ne0$ ⇔ $A$ 可逆 ⇔ $A$ 的列向量线性无关 ⇔ $A$ 满秩 ⇔ $Ax=0$ 只有零解。把这些说法看成同一件事。

## 二、初等变换

```defs
定义 | 初等行变换 | 交换两行、某行乘非零常数、某行加另一行的倍数
定义 | 行阶梯形 | 非零行在零行上方，每行首个非零元素下方全为零
定义 | 行最简形 | 在阶梯形基础上，首个非零元素为 $1$ 且其上下全为零
注意 | 不改变秩 | 初等变换不改变矩阵的秩
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 514 266.27" width="514" height="266.27" style="max-width:514px"><g transform="translate(-44,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">把 (A | E) 行变换成 (E | A⁻¹)</text></g>
<g transform="translate(-44,7.05)"><rect x="60" y="56" width="100" height="70" rx="9" fill="none" stroke="A" stroke-width="1.5"/></g>
<g transform="translate(-44,7.05)"><text x="110" y="89" font-size="13" fill="A" stroke="none" text-anchor="middle" font-weight="600">左边是待求矩阵</text></g>
<g transform="translate(-44,7.05)"><text x="110" y="107" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">var(--text)</text></g>
<g transform="translate(-44,7.05)"><rect x="60" y="56" width="100" height="70" rx="9" fill="none" stroke="A" stroke-width="1.5"/></g>
<g transform="translate(-44,7.05)"><text x="110" y="89" font-size="13" fill="A" stroke="none" text-anchor="middle" font-weight="600">左边是待求矩阵</text></g>
<g transform="translate(-44,7.05)"><text x="110" y="107" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">var(--accent)</text></g>
<g transform="translate(-44,7.05)"><rect x="160" y="56" width="100" height="70" rx="9" fill="none" stroke="E" stroke-width="1.5"/></g>
<g transform="translate(-44,7.05)"><text x="210" y="89" font-size="13" fill="E" stroke="none" text-anchor="middle" font-weight="600">右边放单位阵</text></g>
<g transform="translate(-44,7.05)"><text x="210" y="107" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">var(--muted)</text></g>
<g transform="translate(-44,7.05)"><text x="110" y="146" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">起点</text></g>
<g transform="translate(-44,7.05)"><line x1="272" y1="91" x2="323.25" y2="91" stroke="var(--muted)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 330 91 L 321.64 94.34 L 321.64 87.66 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="301" y="76" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">同一串行变换</text></g>
<g transform="translate(-44,7.05)"><text x="301" y="112" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">两边同步做</text></g>
<g transform="translate(-44,7.05)"><rect x="342" y="56" width="100" height="70" rx="9" fill="none" stroke="E" stroke-width="1.5"/></g>
<g transform="translate(-44,7.05)"><text x="392" y="89" font-size="13" fill="E" stroke="none" text-anchor="middle" font-weight="600">左边化成单位阵</text></g>
<g transform="translate(-44,7.05)"><text x="392" y="107" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">var(--muted)</text></g>
<g transform="translate(-44,7.05)"><rect x="442" y="56" width="100" height="70" rx="9" fill="none" stroke="A⁻¹" stroke-width="1.5"/></g>
<g transform="translate(-44,7.05)"><text x="492" y="89" font-size="13" fill="A⁻¹" stroke="none" text-anchor="middle" font-weight="600">右边自动变成逆</text></g>
<g transform="translate(-44,7.05)"><text x="492" y="107" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">var(--amber)</text></g>
<g transform="translate(-44,7.05)"><text x="492" y="146" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">终点</text></g>
<g transform="translate(-44,7.05)"><text x="300" y="186" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">为什么成立：一串行变换等于左乘某个 P，于是 PA=E 推出 P=A⁻¹</text></g>
<g transform="translate(-44,7.05)"><text x="300" y="210" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">右半边记录的正是这个 P——它一直在"旁听"左边做了什么</text></g>
<g transform="translate(-44,7.05)"><text x="300" y="240" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">左边化不成 E（出现全零行）就说明 A 不可逆，此时右半边没有意义</text></g></svg>
```

```math
label: 用初等变换求逆的思路
(A\mid E)\ \xrightarrow{\text{行变换}}\ (E\mid A^{-1})
```

```example
title: 用初等行变换把矩阵化为阶梯形
step: $A=\begin{pmatrix}1&2&3\\2&4&7\end{pmatrix}$
step: 第二行减去两倍第一行，得 $\begin{pmatrix}1&2&3\\0&0&1\end{pmatrix}$
step: 已是行阶梯形；继续化简可得行最简形 $\begin{pmatrix}1&2&0\\0&0&1\end{pmatrix}$
step: 非零行有 $2$ 行
answer: 矩阵的秩为 $2$
```

## 三、秩

```defs
定义 | 秩 | 矩阵中非零子式的最高阶数，等于行阶梯形中非零行的行数
性质 | 满秩 | $n$ 阶方阵秩为 $n$ 时满秩，等价于可逆
性质 | 秩的范围 | $0\le r(A)\le\min(m,n)$
```

> [!CAUTION] 初等列变换也可以用，但求逆时固定用行变换
> $(A\mid E)$ 只能通过**行变换**化成 $(E\mid A^{-1})$，混用列变换会破坏右侧的单位矩阵。

## 四、可逆的等价条件清单

对 $n$ 阶方阵 $A$，下面这些说法**完全等价**，做题时任选一条最方便的判断：

- $|A|\ne0$；
- $r(A)=n$（满秩）；
- $A$ 的列（行）向量线性无关；
- $A\mathbf{x}=\mathbf{0}$ 只有零解；
- $A$ 的特征值都不为 0；
- $A$ 可写成若干初等矩阵的乘积。

```math
label: 求逆的两条路线
A^{-1}=\frac{1}{|A|}A^{*}\quad\text{（伴随，适合 2、3 阶）};\qquad
[A\mid I]\xrightarrow{\text{行变换}}[I\mid A^{-1}]\quad\text{（适合高阶）}
```

```math
label: 逆的运算规则（顺序要反）
(AB)^{-1}=B^{-1}A^{-1},\qquad (A^\top)^{-1}=(A^{-1})^\top,\qquad |A^{-1}|=\frac{1}{|A|}
```

> [!CAUTION] 三个常见错误
> $(A+B)^{-1}\ne A^{-1}+B^{-1}$；$(kA)^{-1}\ne kA^{-1}$ 而是 $\frac1kA^{-1}$；$(A^{-1})^{-1}=A$ 才对。

- 二阶矩阵求逆：主对角互换、副对角变号、除以行列式。
- 分数与参数出现在分母上时，务必回头检查参数是否让行列式为 0。

**清单上的每一条都是同一件事的不同说法。** 对 $n$ 阶方阵 $A$，以下全部等价：

```text
① A 可逆
② det A ≠ 0
③ r(A) = n
④ Ax = 0 只有零解
⑤ A 的列向量线性无关
⑥ A 的行向量线性无关
⑦ A 可以写成若干初等矩阵的乘积
⑧ 0 不是 A 的特征值
⑨ 对任意 b，Ax = b 有唯一解
```

**考试里的用法是「选最便宜的那条去验」。**

```example
title: 判断一个 4 阶矩阵是否可逆，三条路的代价
step: $A=\begin{pmatrix}1&2&3&4\\0&1&2&3\\0&0&1&2\\0&0&0&0\end{pmatrix}$
step: 【走 ②】上三角，对角线有 0 → $\det A=0$，一步到位
step: 【走 ③】已是阶梯形，非零行只有 3 行 → $r=3<4$，也是一步
step: 【走 ④】要解方程组，最慢
answer: 不可逆。矩阵已经是阶梯形时，②③ 都是看一眼的事
```

**反过来，判断「不可逆」时第 ⑤ 条往往最快**：列向量里能一眼看出成比例或某列是另两列之和，就直接结论了，连算都不用算。

**一个常见的错误推广**：$AB=E$ 能不能推出 $BA=E$？

```text
方阵：可以。AB=E ⇒ det A·det B=1 ⇒ det A≠0 ⇒ A 可逆 ⇒ B=A⁻¹ ⇒ BA=E
非方阵：不行。A 是 2×3、B 是 3×2 时可以有 AB=E₂，但 BA 是 3×3 且秩至多 2，不可能是 E₃
```

**「方阵」这个前提不能省**——这是单侧逆与双侧逆的分界，在后面讲广义逆（伪逆）时还会回来。

## 五、自测清单

- [ ] 能一口气说出四条「$A$ 可逆」的等价条件
- [ ] 能用初等行变换求一个 3 阶矩阵的逆，并验算 $AA^{-1}=I$
- [ ] 能解释 $|A^{-1}|=1/|A|$ 是怎么来的

```quiz
choice | 方阵 $A$ 可逆的充要条件是 | $|A|=0$ ;; $|A|\ne0$ ;; $A$ 的元素全非零 ;; $A$ 是上三角 | B | 行列式非零是可逆的充要条件。
blank | 初等行变换不改变矩阵的什么 | 秩 ;; rank | 秩是初等变换下的不变量。
self | 说出 $(AB)^{-1}$ 等于什么，并说明顺序 | $B^{-1}A^{-1}$，顺序要反过来 | 因为 $(AB)(B^{-1}A^{-1})=A(BB^{-1})A^{-1}=E$。
```
