---
level: 核心
summary: 线代题型地图：从题目特征出发，选择行列式、秩、向量组或特征值的方法。
tags: [题型, 方法, 复习]
---

# 线代题型地图

> [!ABSTRACT]
> - 线代的大部分题都能归结到「秩」与「可逆性」这两个概念。
> - 先判断题目在问什么：算数、判关系、求逆、解方程组还是对角化。
> - 这张表帮你起步，熟练后要自己画出属于你的版本。

## 一、计算类题型

```defs
方法 | 行列式计算 | 先观察三角、零行、成比例；否则按行展开或用性质化简
方法 | 矩阵乘法 | 确认维度，用行乘列逐项算
方法 | 求逆矩阵 | 二阶用公式，高阶用 $(A\|E)$ 行变换
注意 | 求秩 | 一律化为行阶梯形，数非零行
```

```math
label: 可逆性的等价链条
|A|\ne0\ \Longleftrightarrow\ A\text{ 可逆}\ \Longleftrightarrow\ r(A)=n\ \Longleftrightarrow\ A\text{ 的列向量线性无关}
```

| 题目特征 | 优先方法 |
| --- | --- |
| 求具体数字的行列式 | 性质化简 + 展开 |
| 求高阶矩阵的逆 | 初等行变换 $(A\mid E)$ |
| 求矩阵的秩 | 化为行阶梯形 |
| 判断向量组相关性 | 构成矩阵求秩 |

## 二、证明与判定类题型

```defs
方法 | 线性相关判定 | 看齐次方程组是否有非零解，或看秩是否小于向量个数
方法 | 方程组判定 | 比较 $r(A)$ 与 $r(A\|b)$，再与未知数个数 $n$ 比较
方法 | 特征值计算 | 解特征方程 $|\lambda E-A|=0$
注意 | 对角化 | 检查是否有 $n$ 个线性无关特征向量
```

```example
title: 一道判定题的思路
step: 题目：设 $A$ 为三阶矩阵，$r(A)=2$，判断 $Ax=0$ 是否有非零解
step: 未知数个数 $n=3$，秩 $r(A)=2<n$
step: 齐次方程组有自由变量
answer: 有非零解，解空间维数为 $3-2=1$
```

## 三、容易混淆的点

> [!CAUTION] 常见混淆清单
> 1. 矩阵乘法不可交换，$(AB)^T=B^TA^T$，$(AB)^{-1}=B^{-1}A^{-1}$。
> 2. 行列式是数，矩阵是数表，秩是整数。
> 3. 可逆 ⇔ 行列式非零 ⇔ 满秩；三者是一回事。
> 4. 齐次方程组总有零解；有非零解才说明秩不足。
> 5. 特征向量不能用零向量。

## 四、线代大题的通用流水线

线代大题几乎都能按同一条流水线推进：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 466.26 316.27" width="466.26" height="316.27" style="max-width:466.26px"><g transform="translate(-40,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">线代题的判断顺序</text></g>
<g transform="translate(-40,7.05)"><rect x="56" y="44" width="190" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-40,7.05)"><text x="151" y="70.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到方程组</text></g>
<g transform="translate(-40,7.05)"><line x1="250" y1="66" x2="276.75" y2="66" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-40,7.05)"><path d="M 282 66 L 275.5 68.6 L 275.5 63.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-40,7.05)"><text x="292" y="71" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">先算秩：r(A) 和 r(A|b) 比一比</text></g>
<g transform="translate(-40,7.05)"><rect x="56" y="100" width="190" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-40,7.05)"><text x="151" y="126.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到方阵求逆</text></g>
<g transform="translate(-40,7.05)"><line x1="250" y1="122" x2="276.75" y2="122" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-40,7.05)"><path d="M 282 122 L 275.5 124.6 L 275.5 119.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-40,7.05)"><text x="292" y="127" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">先算 det：为零直接不可逆，省掉消元</text></g>
<g transform="translate(-40,7.05)"><rect x="56" y="156" width="190" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-40,7.05)"><text x="151" y="182.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到"是否可对角化"</text></g>
<g transform="translate(-40,7.05)"><line x1="250" y1="178" x2="276.75" y2="178" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-40,7.05)"><path d="M 282 178 L 275.5 180.6 L 275.5 175.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-40,7.05)"><text x="292" y="183" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">先算特征值重数，再比几何重数</text></g>
<g transform="translate(-40,7.05)"><rect x="56" y="212" width="190" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-40,7.05)"><text x="151" y="238.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到二次型</text></g>
<g transform="translate(-40,7.05)"><line x1="250" y1="234" x2="276.75" y2="234" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-40,7.05)"><path d="M 282 234 L 275.5 236.6 L 275.5 231.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-40,7.05)"><text x="292" y="239" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">先配方或算顺序主子式，定正定性</text></g>
<g transform="translate(-40,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">共同点：先算一个"便宜的量"，用它砍掉大半可能，再动手算</text></g></svg>
```

```defs
第一步 | 写成矩阵 | 把条件（方程组、变换、二次型）统一成矩阵语言
第二步 | 化简 | 行变换求秩、求逆、解方程组都用它
第三步 | 问结构 | 秩、特征值、特征向量、正定性、标准形
第四步 | 回到原题 | 把矩阵结论翻译成几何或原问题的语言
```

```math
label: 四个高频结论（值得背下来）
r(AB)\le\min\{r(A),r(B)\};\qquad
r(A)+r(B)-n\le r(AB);\qquad
A\sim B\Rightarrow \operatorname{tr}A=\operatorname{tr}B,\ |A|=|B|;\qquad
A^2=A\Rightarrow A\text{ 可对角化，特征值只能是 }0,1
```

> [!CAUTION] 相似与合同不能混
> 相似 $B=P^{-1}AP$ 保持特征值；合同 $B=P^\top AP$ 保持惯性指数（正负特征值个数）。二次型化标准形用合同，研究 $A^n$ 用相似。

- 遇到「证明某矩阵可逆」：证 $|A|\ne0$ 或证 $A\mathbf{x}=0$ 只有零解。
- 遇到「证明秩的不等式」：常用「构造齐次方程 + 维数公式」。

**把流水线套在一道综合题上。**

```example
title: 已知 A 是 3 阶方阵，r(A)=2，求 Ax=0 的解空间维数和 A 的一个特征值
step: ① 看到秩，先用秩-零化度：$\dim N(A)=n-r=3-2=1$
step: ② 解空间非平凡 ⇒ 存在非零 $\mathbf{x}$ 使 $A\mathbf{x}=0=0\cdot\mathbf{x}$
step: ③ 所以 $\lambda=0$ 是特征值，且几何重数为 1
step: ④ 验算：$r(A)<n$ 与 $\det A=0$ 与 $0$ 是特征值，三者等价，互相印证
answer: 解空间 1 维，$\lambda=0$ 是特征值。整道题没有算一个具体数字
```

**这道题展示了线代解题的核心手法：用"等价条件网"在概念之间跳，而不是埋头算。**

**几个最常走的跳转：**

```text
r(A) < n        ⟺  det A = 0  ⟺  0 是特征值  ⟺  列相关  ⟺  Ax=0 有非零解
A 实对称         ⟹  可正交对角化，特征值全实
A 正定          ⟺  特征值全正  ⟺  顺序主子式全正  ⟺  存在可逆 C 使 A=CᵀC
相似            ⟹  同特征值、同迹、同行列式、同秩（反之不成立）
```

**最后那个括号很重要**：同特征值不能推出相似。$\begin{pmatrix}2&0\\0&2\end{pmatrix}$ 和 $\begin{pmatrix}2&1\\0&2\end{pmatrix}$ 特征值相同，但前者可对角化后者不行，**它们不相似**。区分要看几何重数，也就是 Jordan 形。

**考前自查的三个高频失分点：**

```text
① 特征向量忘了归一化（要求正交矩阵时必须单位化）
② 二次型配方后漏掉变量替换是否可逆
③ 秩的计算在行变换后忘了"非零行数"而去数列
```

## 五、自测清单

- [ ] 能把一道二次型题按「矩阵化 → 化简 → 问结构 → 翻译」四步走完
- [ ] 能说出相似与合同各自保持什么不变量
- [ ] 能用 $r(AB)\ge r(A)+r(B)-n$ 证明一个秩的不等式

```quiz
choice | 判断向量组线性相关最通用的方法是 | 看向量个数 ;; 构成矩阵求秩 ;; 看元素是否全非零 ;; 直接观察 | B | 秩小于向量个数时线性相关。
blank | 非齐次方程组有解的充要条件是 $r(A)$ 与 $r(A\|b)$ 满足 | 相等 ;; r(A)=r(A\|b) | 两者相等才有解。
self | 说出可逆、行列式非零、满秩、列向量线性无关之间的关系 | 四者互为充要条件，可以互相推出 | 这是线代最常用的等价链。
```
