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


## 五、自测清单

- [ ] 能用内积写出长度、夹角、投影三个公式
- [ ] 能对两个三维向量做一遍施密特正交化
- [ ] 能说明最小二乘解为什么等价于「把 b 投影到列空间」

```quiz
choice | 两向量正交的条件是 | 内积为 1 ;; 内积为 0 ;; 范数相等 ;; 平行 | B | 正交定义为内积为零。
blank | 施密特正交化的作用是 | 把无关向量组变成正交组 ;; 正交化 | 保持张成空间不变。
self | 说出标准正交基求坐标为什么简单 | 坐标等于向量与基向量的内积，不必解方程组 | 因为基向量两两正交且范数为 1。
```
