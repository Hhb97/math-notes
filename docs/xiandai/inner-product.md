---
level: 进阶
summary: 内积空间、正交基与施密特正交化：把几何中的长度和角度搬到抽象向量空间。
tags: [内积空间, 正交化, 进阶]
---

# 内积空间与施密特正交化

> [!ABSTRACT]
> - 内积把「长度、夹角、垂直」推广到任意向量空间。
> - 正交基让坐标计算变得特别简单。
> - 施密特正交化能把任意无关向量组改造成正交组。

## 一、内积与范数

```defs
定义 | 内积 | 满足对称性、线性性、正定性的二元函数 $\langle x,y\rangle$
定义 | 范数 | $\|x\|=\sqrt{\langle x,x\rangle}$，表示向量长度
定义 | 正交 | $\langle x,y\rangle=0$ 时称两向量正交
注意 | 欧氏空间 | $\mathbb{R}^n$ 上 $\langle x,y\rangle=\sum x_iy_i$
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 472 308.27" width="472" height="308.27" style="max-width:472px"><g transform="translate(-54,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">投影：把 b 拆成「沿 a 的部分」加「垂直的部分」</text></g>
<g transform="translate(-54,7.05)"><line x1="70" y1="232.28" x2="510" y2="232.28" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><line x1="96.94" y1="254" x2="96.94" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 510 232.28 L 503.5 234.87 L 503.5 229.68 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><path d="M 96.94 44 L 99.54 50.5 L 94.34 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><line x1="96.94" y1="232.28" x2="467.38" y2="189.6" stroke="var(--teal)" stroke-width="2.2" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 474.08 188.83 L 466.16 193.1 L 465.4 186.47 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><text x="480.08" y="192.83" font-size="12" fill="var(--teal)" stroke="none" text-anchor="start">a</text></g>
<g transform="translate(-54,7.05)"><line x1="96.94" y1="232.28" x2="289.24" y2="77.2" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 294.49 72.97 L 290.08 80.81 L 285.89 75.61 Z" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><text x="300.49" y="68.97" font-size="12" fill="var(--accent)" stroke="none" text-anchor="start">b</text></g>
<g transform="translate(-54,7.05)"><line x1="96.94" y1="232.28" x2="311.49" y2="207.56" stroke="var(--amber)" stroke-width="2.6" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 318.2 206.79 L 310.27 211.06 L 309.51 204.43 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><text x="312.2" y="226.79" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle">proj</text></g>
<g transform="translate(-54,7.05)"><line x1="294.49" y1="72.97" x2="318.2" y2="206.79" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-54,7.05)"><text x="314.34" y="135.88" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">e = b − proj</text></g>
<g transform="translate(-54,7.05)"><path d="M 332.42 205.15 L 330.39 193.68 L 316.16 195.32" fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><text x="300" y="282" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">proj = (aᵀb / aᵀa)·a；误差 e 与 a 垂直——最小二乘就建立在这一点上</text></g></svg>
```

```math
label: 柯西不等式与三角不等式
|\langle x,y\rangle|\le\|x\|\|y\|,\qquad \|x+y\|\le\|x\|+\|y\|
```

```example
title: 用内积判断正交
step: 在 $\mathbb{R}^3$ 中取 $u=(1,2,1)$，$v=(2,-1,0)$
step: $\langle u,v\rangle=1\times2+2\times(-1)+1\times0=0$
answer: 两向量正交
```

> [!TIP] 内积是「投影」的代数版本
> $\langle u,v\rangle$ 衡量 $u$ 在 $v$ 方向上的分量大小。正交就是互相没有投影。

## 二、正交基

```defs
定义 | 正交基 | 基中向量两两正交
定义 | 标准正交基 | 正交基中每个向量范数为 1
性质 | 坐标计算 | 标准正交基下 $x=\sum\langle x,e_i\rangle e_i$
注意 | 好处 | 求坐标只需做内积，不用解方程组
```

```math
label: 标准正交基下的坐标公式
x=\sum_{i=1}^{n}\langle x,e_i\rangle e_i
```

```example
title: 在正交基下求坐标
step: 取标准正交基 $e_1=(0,1)$，$e_2=(1,0)$
step: 对 $x=(3,4)$，$\langle x,e_1\rangle=4$，$\langle x,e_2\rangle=3$
answer: $x=4e_1+3e_2$，坐标直接是内积值
```

## 三、施密特正交化

```defs
方法 | 施密特正交化 | 从线性无关组 $\alpha_1,\ldots,\alpha_n$ 构造正交组 $\beta_i$
注意 | 步骤 | 依次减去在已有正交向量上的投影，再单位化
注意 | 顺序影响结果 | 换输入顺序会得到不同的正交基，但张成的空间相同
```

```math
label: 施密特正交化公式
\beta_1=\alpha_1,\quad \beta_k=\alpha_k-\sum_{i=1}^{k-1}\frac{\langle\alpha_k,\beta_i\rangle}{\langle\beta_i,\beta_i\rangle}\beta_i
```

```example
title: 对两个向量正交化
step: $\alpha_1=(1,1)$，$\alpha_2=(1,0)$
step: $\beta_1=\alpha_1=(1,1)$
step: $\beta_2=\alpha_2-\dfrac{\langle\alpha_2,\beta_1\rangle}{\langle\beta_1,\beta_1\rangle}\beta_1=(1,0)-\dfrac12(1,1)=\left(\dfrac12,-\dfrac12\right)$
step: 验证 $\langle\beta_1,\beta_2\rangle=0$
answer: $\beta_1,\beta_2$ 正交，单位化后得标准正交基
```

> [!CAUTION] 别把投影系数写反
> 投影系数是 $\langle\alpha_k,\beta_i\rangle/\langle\beta_i,\beta_i\rangle$，分母是已构造向量的自内积。写反会导致结果不正交。

## 四、内积给出的三样东西

内积不只是「对应相乘再相加」，它一次性给出长度、角度和投影：

```math
label: 三个基本量
\|\mathbf{x}\|=\sqrt{\langle\mathbf{x},\mathbf{x}\rangle};\qquad
\cos\theta=\frac{\langle\mathbf{x},\mathbf{y}\rangle}{\|\mathbf{x}\|\|\mathbf{y}\|};\qquad
\operatorname{proj}_{\mathbf{u}}\mathbf{v}=\frac{\langle\mathbf{v},\mathbf{u}\rangle}{\langle\mathbf{u},\mathbf{u}\rangle}\mathbf{u}
```

施密特正交化的本质就是**不断减掉在已有方向上的投影**：

```example
title: 施密特正交化两步
step: $\mathbf{u}_1=\mathbf{a}_1$
step: $\mathbf{u}_2=\mathbf{a}_2-\dfrac{\langle\mathbf{a}_2,\mathbf{u}_1\rangle}{\langle\mathbf{u}_1,\mathbf{u}_1\rangle}\mathbf{u}_1$
step: 单位化：$\mathbf{e}_i=\mathbf{u}_i/\|\mathbf{u}_i\|$
answer: 得到的 $\{\mathbf{e}_i\}$ 是标准正交基，且与原组张成同一空间
```

正交矩阵 $Q$（$Q^\top Q=I$）保持长度与角度，所以它在数值计算里特别受宠——误差不会被放大。

> [!TIP] 最小二乘就是投影
> 方程 $A\mathbf{x}=\mathbf{b}$ 无解时，最优近似解满足 $A^\top A\hat{\mathbf{x}}=A^\top\mathbf{b}$，几何上就是「把 $\mathbf{b}$ 投影到 $A$ 的列空间」。

- 正交 ⟺ 内积为 0；正交组 ⟹ 线性无关。
- 判断正交矩阵：列向量两两正交且长度为 1，或 $Q^\top Q=I$。

**施密特正交化走一遍具体的数。** 取 $\mathbf{a}_1=(1,1,0)^{\mathsf T}$，$\mathbf{a}_2=(1,0,1)^{\mathsf T}$：

```example
title: 两步正交化
step: $\mathbf{b}_1=\mathbf{a}_1=(1,1,0)^{\mathsf T}$
step: $\dfrac{\langle\mathbf{a}_2,\mathbf{b}_1\rangle}{\langle\mathbf{b}_1,\mathbf{b}_1\rangle}=\dfrac{1}{2}$
step: $\mathbf{b}_2=\mathbf{a}_2-\dfrac12\mathbf{b}_1=\left(\dfrac12,-\dfrac12,1\right)^{\mathsf T}$
step: 验证：$\langle\mathbf{b}_1,\mathbf{b}_2\rangle=\dfrac12-\dfrac12+0=0$ ✓
answer: 单位化后得标准正交基。每一步都是「减去在已有方向上的投影」
```

**正交基好在哪？三件事同时变简单：**

| 操作 | 一般基 | 正交基 |
| --- | --- | --- |
| 求坐标 | 解线性方程组 | 直接内积：$c_i=\langle \mathbf{x},\mathbf{e}_i\rangle$ |
| 求长度 | 要用 Gram 矩阵 | 勾股定理：$\lVert x\rVert^2=\sum c_i^2$ |
| 求逆（矩阵） | 消元或伴随 | 转置就是逆：$Q^{-1}=Q^{\mathsf T}$ |

**第三行是数值计算里的大事。** 正交矩阵的条件数恒等于 1，意味着它**不放大任何误差**。所以 QR 分解比 LU 稳定，SVD 比直接解正规方程稳定——**都是因为把计算挪到了正交矩阵上**。

**施密特本身却不稳定。** 经典施密特在浮点下会逐步丢失正交性：减去投影时若两个向量方向很接近，剩下的部分几乎全是舍入误差。

```text
改良施密特（MGS）：每算出一个 b_i，立刻从所有后续向量里减掉它
→ 数学上等价，数值上好得多
Householder 反射：完全避开这个问题，是实际库里的默认做法
```

**「数学上等价、数值上不等价」在这里第一次出现**，后面最小二乘那一页还会再碰到一次。

## 五、自测清单

- [ ] 能用内积写出长度、夹角、投影三个公式
- [ ] 能对两个三维向量做一遍施密特正交化
- [ ] 能说明最小二乘解为什么等价于「把 b 投影到列空间」

```quiz
choice | 两向量正交的条件是 | 内积为 1 ;; 内积为 0 ;; 范数相等 ;; 平行 | B | 正交定义为内积为零。
blank | 施密特正交化的作用是 | 把无关向量组变成正交组 ;; 正交化 | 保持张成空间不变。
self | 说出标准正交基求坐标为什么简单 | 坐标等于向量与基向量的内积，不必解方程组 | 因为基向量两两正交且范数为 1。
```
