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

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 526 293.05" width="526" height="293.05" style="max-width:526px"><g transform="translate(-28,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">矩阵乘法为什么那样定义：它是变换的复合</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="58" width="118" height="44" rx="9" fill="none" stroke="var(--muted)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="103" y="84.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">x</text></g>
<g transform="translate(-28,7.05)"><line x1="166" y1="80" x2="205.25" y2="80" stroke="var(--teal)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 212 80 L 203.64 83.34 L 203.64 76.66 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="189" y="66" font-size="12.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">B</text></g>
<g transform="translate(-28,7.05)"><rect x="216" y="58" width="118" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="275" y="84.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">Bx</text></g>
<g transform="translate(-28,7.05)"><line x1="338" y1="80" x2="377.25" y2="80" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 384 80 L 375.64 83.34 L 375.64 76.66 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="361" y="66" font-size="12.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">A</text></g>
<g transform="translate(-28,7.05)"><rect x="388" y="58" width="150" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="463" y="84.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">A(Bx)</text></g>
<g transform="translate(-28,7.05)"><line x1="103" y1="110" x2="103" y2="134" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="4 4"/></g>
<g transform="translate(-28,7.05)"><line x1="463" y1="110" x2="463" y2="134" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round" stroke-dasharray="4 4"/></g>
<g transform="translate(-28,7.05)"><line x1="103" y1="138" x2="448.25" y2="138" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 455 138 L 446.64 141.34 L 446.64 134.66 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="279" y="126" font-size="12.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">一步到位：(AB)x</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="176" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">要让两条路结果相同，AB 的定义就只能是「行乘列」那一种</text></g>
<g transform="translate(-28,7.05)"><rect x="70" y="200" width="460" height="70" rx="9" fill="none" stroke="var(--border)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="300" y="222" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">顺序不能换：先 B 后 A 写作 AB，右边的先作用</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="244" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">AB ≠ BA 不是"矩阵很怪"，是"先转再缩"和"先缩再转"本来就不同</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">而 (AB)C = A(BC) 成立，因为复合本来就满足结合律</text></g></svg>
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

## 四、矩阵乘法的三种读法

$C=AB$ 不是「元素相乘再相加」这么一句话能概括的，它有三种等价的解读：

```defs
逐元素 | $c_{ij}=\sum_k a_{ik}b_{kj}$ | 适合编程实现
按列看 | $C$ 的第 $j$ 列 = $A$ 乘 $B$ 的第 $j$ 列 | 适合理解「列变换」
按行看 | $C$ 的第 $i$ 行 = $A$ 的第 $i$ 行乘 $B$ | 适合理解「行组合」
秩一分解 | $AB=\sum_k \mathbf{a}_k\mathbf{b}_k^\top$（$A$ 的列乘 $B$ 的行） | 适合理解低秩结构
```

```math
label: 乘法不交换，但结合律成立
AB\ne BA\ \text{（一般情形）};\qquad (AB)C=A(BC);\qquad A(B+C)=AB+AC
```

秩一分解是最有用的视角：任何矩阵都能写成若干个「一列乘一行」之和，项数的最小值就是秩。

```example
title: 秩一矩阵的幂
step: 设 $A=\mathbf{u}\mathbf{v}^\top$，则 $A^2=\mathbf{u}(\mathbf{v}^\top\mathbf{u})\mathbf{v}^\top$
step: 其中 $\mathbf{v}^\top\mathbf{u}$ 是数，记为 $c$
step: 于是 $A^k=c^{k-1}A$
answer: 秩一矩阵的任意次幂都还是它的倍数
```

- 判断两个矩阵能否相乘：左矩阵的列数 = 右矩阵的行数。
- 求 $A^n$：先看能否拆成秩一矩阵、对角矩阵或「对角 + 幂零」。

**「行乘列」和「列组合」是同一件事的两种读法，各自好用的场合不同。**

```example
title: 同一个乘法，两种算法
step: $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$，$B=\begin{pmatrix}5&6\\7&8\end{pmatrix}$
step: 【行乘列】$(AB)_{11}=1\cdot5+2\cdot7=19$，逐个元素算，共 8 次乘法
step: 【列组合】$AB$ 的第 1 列 $=5\begin{pmatrix}1\\3\end{pmatrix}+7\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}19\\43\end{pmatrix}$
step: 第 2 列 $=6\begin{pmatrix}1\\3\end{pmatrix}+8\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}22\\50\end{pmatrix}$
answer: $AB=\begin{pmatrix}19&22\\43&50\end{pmatrix}$。两种算法结果当然一样，但后者直接说明「$AB$ 的列都在 $A$ 的列空间里」
```

**后面这句话是个有用的结论**：$C(AB)\subseteq C(A)$，于是 $r(AB)\le r(A)$。同理按行看得到 $r(AB)\le r(B)$，合起来：

$$r(AB)\le\min\lbrace r(A),\ r(B)\rbrace$$

**这条不等式不用记，从「列组合」的读法直接就能推出来。**

**几个容易记反的性质：**

| 式子 | 对不对 | 说明 |
| --- | --- | --- |
| $AB=BA$ | **一般不对** | 复合有先后 |
| $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$ | 对 | 注意顺序反过来 |
| $(AB)^{-1}=B^{-1}A^{-1}$ | 对 | 同样反序：先脱外套后脱毛衣 |
| $AB=0\Rightarrow A=0$ 或 $B=0$ | **不对** | $\begin{pmatrix}1&0\\0&0\end{pmatrix}\begin{pmatrix}0&0\\0&1\end{pmatrix}=0$ |

**最后一行叫零因子，是矩阵与实数最本质的差别之一。** 它的直接后果是**矩阵不能随便约分**：$AB=AC$ 推不出 $B=C$，除非 $A$ 可逆。这条在化简矩阵等式时每次都要确认。

## 五、自测清单

- [ ] 能分别用逐元素、按列、按行三种方式解释 $C=AB$ 的一个元素
- [ ] 能说明为什么秩一矩阵的幂是自身倍数，并用它算 $A^{100}$
- [ ] 能举出 $AB=0$ 但 $A\ne0,B\ne0$ 的例子

```quiz
choice | 矩阵乘法 $AB$ 有意义的条件是 | $A$ 的行数等于 $B$ 的列数 ;; $A$ 的列数等于 $B$ 的行数 ;; 两者都是方阵 ;; 任意矩阵都可乘 | B | 左矩阵的列数必须等于右矩阵的行数。
blank | 单位矩阵通常用字母什么表示 | $E$ 或 $I$ ;; E ;; I | 单位矩阵在乘法中起 $1$ 的作用。
self | 说明为什么矩阵乘法一般不满足交换律 | 维度可能不匹配；即使都是方阵，交换后结果通常也不同 | 举一个二阶方阵的例子即可验证。
```
