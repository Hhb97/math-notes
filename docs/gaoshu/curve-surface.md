---
level: 进阶
summary: 第一型与第二型曲线积分、曲面积分，以及格林、高斯、斯托克斯三大定理的直觉与用法。
tags: [曲线积分, 曲面积分, 场论]
---

# 曲线积分与曲面积分：场论三定理

> [!ABSTRACT]
> - 第一型积分对弧长或面积累加，第二型积分对向量场沿路径或曲面累加。
> - 格林公式把平面闭曲线积分化为二重积分；高斯公式把闭曲面积分化为三重积分。
> - 三大定理的共同思想：边界上的积分等于内部某种「总量」。

## 一、曲线积分

```defs
定义 | 第一型曲线积分 | $\int_L f\,ds$，对弧长累加，与方向无关
定义 | 第二型曲线积分 | $\int_L P\,dx+Q\,dy$，对向量场沿路径累加，与方向有关
注意 | 方向反转 | 第二型积分反向走时变号，第一型不变
注意 | 参数化 | 把曲线写成 $x=x(t),y=y(t)$，化为定积分计算
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 608 169.42" width="608" height="169.42" style="max-width:608px"><g transform="translate(-4,-17.8)"><rect x="20" y="66" width="152" height="74" rx="9" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,-17.8)"><text x="96" y="101" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">格林公式</text></g>
<g transform="translate(-4,-17.8)"><text x="96" y="117" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">平面区域 ↔ 边界曲线</text></g>
<g transform="translate(-4,-17.8)"><rect x="232" y="66" width="152" height="74" rx="9" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,-17.8)"><text x="308" y="101" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">斯托克斯公式</text></g>
<g transform="translate(-4,-17.8)"><text x="308" y="117" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">曲面 ↔ 边界曲线</text></g>
<g transform="translate(-4,-17.8)"><rect x="444" y="66" width="152" height="74" rx="9" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,-17.8)"><text x="520" y="101" font-size="13" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">高斯公式</text></g>
<g transform="translate(-4,-17.8)"><text x="520" y="117" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">体积 ↔ 闭曲面</text></g>
<g transform="translate(-4,-17.8)"><line x1="176" y1="104" x2="220" y2="104" stroke="var(--muted)" stroke-width="1.7" stroke-linecap="round"/></g>
<g transform="translate(-4,-17.8)"><path d="M 226 104 L 218.57 106.97 L 218.57 101.03 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-4,-17.8)"><line x1="388" y1="104" x2="432" y2="104" stroke="var(--muted)" stroke-width="1.7" stroke-linecap="round"/></g>
<g transform="translate(-4,-17.8)"><path d="M 438 104 L 430.57 106.97 L 430.57 101.03 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-4,-17.8)"><text x="201" y="96" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">升一维</text></g>
<g transform="translate(-4,-17.8)"><text x="413" y="96" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">再升一维</text></g>
<g transform="translate(-4,-17.8)"><text x="20" y="44" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">同一件事：区域内部的「旋度 / 散度」总和，等于边界上的「环量 / 通量」</text></g>
<g transform="translate(-4,-17.8)"><text x="20" y="168" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">记忆口诀：边界上的积分 = 内部导数的积分；维数越高，边界越低一维</text></g></svg>
```

```math
label: 第二型曲线积分的参数化
\int_L P\,dx+Q\,dy=\int_a^b\big(P(x(t),y(t))x'(t)+Q(x(t),y(t))y'(t)\big)dt
```

```example
title: 参数化计算曲线积分
step: 求 $\int_L (x+y)\,ds$，$L$ 是单位圆第一象限弧
step: 参数化 $x=\cos t$，$y=\sin t$，$t\in[0,\pi/2]$
step: $ds=\sqrt{x'^2+y'^2}\,dt=1\,dt$
step: $\int_0^{\pi/2}(\cos t+\sin t)dt=1+1=2$
answer: 积分为 $2$
```

## 二、三大定理

```defs
定理 | 格林公式 | 平面闭曲线 $L$ 围成区域 $D$：$\oint_L P dx+Q dy=\iint_D(Q_x-P_y)d\sigma$
定理 | 高斯公式 | 闭曲面 $S$ 围成区域 $\Omega$：$\oiint_S \vec F\cdot d\vec S=\iiint_\Omega \operatorname{div}\vec F\,dV$
定理 | 斯托克斯公式 | 空间闭曲线 $L$ 张成曲面 $S$：$\oint_L\vec F\cdot d\vec r=\iint_S(\operatorname{curl}\vec F)\cdot d\vec S$
注意 | 方向约定 | 曲线取正向（逆时针），曲面取外侧，否则要加负号
```

```math
label: 散度与旋度
\operatorname{div}\vec F=P_x+Q_y+R_z,\qquad \operatorname{curl}\vec F=\nabla\times\vec F
```

```example
title: 用格林公式简化计算
step: 求 $\oint_L (x-y)dx+(x+y)dy$，$L$ 是单位圆逆时针
step: $P=x-y$，$Q=x+y$，则 $Q_x=1$，$P_y=-1$
step: $Q_x-P_y=2$
step: 由格林公式，积分 $=\iint_D 2\,d\sigma=2\pi$
answer: 积分为 $2\pi$，比直接参数化快得多
```

> [!TIP] 什么时候用定理
> 曲线或曲面是闭合的、被积函数较复杂但偏导简单时，优先考虑三大定理。开放路径不能直接套格林公式，需要补线段。

## 三、保守场与路径无关

```defs
定义 | 保守场 | 曲线积分只与起点终点有关，与路径无关
条件 | 判定 | 在单连通区域内，$Q_x=P_y$ 等价于路径无关
注意 | 势函数 | 保守场存在势函数 $u$，使 $\nabla u=\vec F$，积分等于终点与起点的势函数差
```

```math
label: 势函数与积分
\int_L \vec F\cdot d\vec r=u(B)-u(A),\quad \nabla u=\vec F
```

> [!CAUTION] 单连通条件不能漏
> 区域有洞时，$Q_x=P_y$ 不一定推出路径无关。经典反例是 $\frac{-y}{x^2+y^2}dx+\frac{x}{x^2+y^2}dy$ 在原点外的区域。

## 四、方向与定向：最容易丢分的地方

三大定理的公式好背，错几乎都错在**方向**上：

```defs
格林 | 正向边界 | 沿边界走时区域在左侧（逆时针）
斯托克斯 | 右手法则 | 右手四指沿曲线方向，拇指指向曲面法向
高斯 | 外法向 | 闭曲面一律取外侧
```

```math
label: 三定理的统一形式
\int_{\partial\Omega}\omega=\int_{\Omega}d\omega
```

这个统一形式说明它们其实是同一个定理在不同维数下的样子：**边界上的积分 = 内部的导数积分**。

保守场的四条等价命题，做题时按需取用：

- 环量 $\oint_L \mathbf{F}\cdot d\mathbf{r}=0$ 对任意闭曲线成立；
- 路径积分与路径无关；
- 存在势函数 $u$ 使 $\mathbf{F}=\nabla u$；
- $\nabla\times\mathbf{F}=\mathbf{0}$（单连通区域内）。

> [!CAUTION] 区域的连通性
> 「旋度为零 ⟹ 保守」要求区域单连通。$\mathbf{F}=\left(\dfrac{-y}{x^2+y^2},\dfrac{x}{x^2+y^2}\right)$ 在挖掉原点的区域里旋度为零，但绕原点一圈的环量是 $2\pi$。

- 算之前先画图，标清法向与曲线方向。
- 遇到不闭的曲线，补一段直线使其闭合，再用格林公式减去补上的部分。

**把三条定理放在一起，会看到同一个模式。** 它们说的都是：

> 区域内部某种「导数」的积分 = 边界上的积分

| 定理 | 内部积的是什么 | 边界上积的是什么 | 维数 |
| --- | --- | --- | --- |
| 牛顿-莱布尼茨 | $f'$ 在区间上 | 两个端点的函数值之差 | 1 → 0 |
| 格林公式 | 旋度分量在平面区域上 | 沿闭曲线的环量 | 2 → 1 |
| 高斯公式 | 散度在空间区域上 | 穿过闭曲面的通量 | 3 → 2 |
| 斯托克斯 | 旋度在曲面上 | 沿曲面边界的环量 | 2 → 1（曲面在三维里） |

```example
title: 用格林公式算一块面积
step: 取 $P=-\dfrac{y}{2}$，$Q=\dfrac{x}{2}$，则 $\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}=1$
step: 格林公式右边变成 $\iint_D 1\,\mathrm{d}A$，正是面积
step: 对椭圆 $x=a\cos t,\ y=b\sin t$ 代入左边的曲线积分
step: $\dfrac12\oint(x\,\mathrm{d}y-y\,\mathrm{d}x)=\dfrac12\int_0^{2\pi}ab\,\mathrm{d}t=\pi ab$
answer: 椭圆面积 $\pi ab$——只沿边界走一圈，就得到了内部的面积
```

**这正是这组定理真正有用的地方**：把一个二维（或三维）的积分换成低一维的积分。工程上测流量、算环量常常只能在边界上测量，内部根本够不着——**定理保证了边界上的信息已经够了**。

**用之前必须验三件事**：闭合（曲线/曲面要封闭）、定向（外法向、逆时针）、以及区域内**没有奇点**。第三条最容易翻车：$\oint\frac{-y\,\mathrm{d}x+x\,\mathrm{d}y}{x^2+y^2}$ 绕原点一圈等于 $2\pi$ 而不是 $0$，因为原点处被积函数无定义。

## 五、自测清单

- [ ] 能分别说出格林、斯托克斯、高斯公式对方向/定向的约定
- [ ] 能把保守场的四条等价命题互相推导
- [ ] 能解释为什么「旋度为零」在挖洞区域推不出保守

```quiz
choice | 格林公式把闭曲线积分转化为什么 | 二重积分 ;; 三重积分 ;; 曲线积分 ;; 曲面积分 | A | 格林公式把平面闭曲线积分化为区域上的二重积分。
blank | 第二型曲线积分反向走时，积分值 | 变号 ;; 取相反数 | 方向与积分符号相关。
self | 说出三大定理的共同思想 | 边界上的积分等于内部某种导数总量的积分 | 格林对应旋度，高斯对应散度，斯托克斯对应旋度。
```
