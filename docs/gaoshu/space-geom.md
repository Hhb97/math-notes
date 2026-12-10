---
level: 进阶
summary: 把平面向量推广到空间，用向量积与点法式写出平面、直线方程，并算清距离与夹角。
tags: [空间向量, 平面方程, 直线方程, 向量积, 进阶]
---

# 空间向量与解析几何

> [!ABSTRACT]
> - 空间向量的运算与平面几乎一样，多出来的是**向量积**，它给出法向量。
> - 平面用「点 + 法向量」确定，直线用「点 + 方向向量」确定，两句话概括整章。
> - 距离与夹角全部化成「投影」和「点积 / 叉积」。

## 一、从平面到空间：多了一个叉积

空间向量 $\mathbf{a}=(a_1,a_2,a_3)$ 的加减、数乘、点积与平面情形完全一致，只是多了一个分量。真正的新东西是向量积。

```defs
数量积 | $\mathbf{a}\cdot\mathbf{b}=a_1b_1+a_2b_2+a_3b_3$ | 结果是数，等于模长乘夹角余弦
向量积 | $\mathbf{a}\times\mathbf{b}=\begin{vmatrix}\mathbf{i}&\mathbf{j}&\mathbf{k}\\a_1&a_2&a_3\\b_1&b_2&b_3\end{vmatrix}$ | 结果是向量，垂直于两者
垂直判据 | $\mathbf{a}\cdot\mathbf{b}=0$ | 点积为零
平行判据 | $\mathbf{a}\times\mathbf{b}=\mathbf{0}$ | 叉积为零
```

```math
label: 向量积的模与方向
|\mathbf{a}\times\mathbf{b}|=|\mathbf{a}||\mathbf{b}|\sin\theta;\qquad
\mathbf{a}\times\mathbf{b}\perp\mathbf{a},\ \mathbf{a}\times\mathbf{b}\perp\mathbf{b}
```

几何意义：$|\mathbf{a}\times\mathbf{b}|$ 是以 $\mathbf{a},\mathbf{b}$ 为邻边的平行四边形的面积。这个事实在算面积、算通量时反复出现。

> [!TIP] 右手法则
> 叉积的方向由右手法则定：四指从 $\mathbf{a}$ 转向 $\mathbf{b}$，拇指就是 $\mathbf{a}\times\mathbf{b}$。交换顺序会变号：$\mathbf{b}\times\mathbf{a}=-\mathbf{a}\times\mathbf{b}$。

- 点积管「角度与投影」，叉积管「垂直与面积」，各司其职。
- 三个向量共面 ⟺ 混合积 $(\mathbf{a}\times\mathbf{b})\cdot\mathbf{c}=0$。

## 二、平面与直线的方程

平面由「一个点 + 一个法向量」唯一确定；直线由「一个点 + 一个方向向量」唯一确定。

```math
label: 平面：点法式与一般式
A(x-x_0)+B(y-y_0)+C(z-z_0)=0
\quad\Longleftrightarrow\quad
Ax+By+Cz+D=0
```

```math
label: 直线：对称式与参数式
\frac{x-x_0}{m}=\frac{y-y_0}{n}=\frac{z-z_0}{p}
\quad\Longleftrightarrow\quad
\begin{cases}x=x_0+mt\\y=y_0+nt\\z=z_0+pt\end{cases}
```

求平面方程的固定流程：

1. 在平面上找两个不共线的向量（通常由三个点两两相减得到）；
2. 叉积得到法向量 $\mathbf{n}=\mathbf{v}_1\times\mathbf{v}_2$；
3. 代入点法式并化简。

```example
title: 求过三点的平面
step: $A(1,0,0)$，$B(0,1,0)$，$C(0,0,1)$
step: $\overrightarrow{AB}=(-1,1,0)$，$\overrightarrow{AC}=(-1,0,1)$
step: $\mathbf{n}=\overrightarrow{AB}\times\overrightarrow{AC}=(1,1,1)$
step: 过 $A$：$1(x-1)+1(y-0)+1(z-0)=0$
answer: $x+y+z=1$
```

- 平面方程里 $x,y,z$ 的系数就是法向量，缺哪个变量就说明法向量在该方向的分量为 0。
- 直线方程里分母是方向向量分量，某个分量为 0 时要写成「$x=x_0$，$\frac{y-y_0}{n}=\frac{z-z_0}{p}$」的形式，不能直接写成除以 0。

## 三、距离与夹角

```math
label: 三个高频公式
d=\frac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}\ \text{（点到平面）}
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 310.27" width="512" height="310.27" style="max-width:512px"><g transform="translate(-44,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">点到平面的距离，是向量在法向量上的投影长</text></g>
<g transform="translate(-44,7.05)"><path d="M 80 230 L 300 174 L 540 198 L 320 254 Z" fill="var(--accent)" opacity="0.10" stroke="var(--accent)" stroke-width="1.4"/></g>
<g transform="translate(-44,7.05)"><text x="100" y="248" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">平面 π：Ax+By+Cz+D=0</text></g>
<g transform="translate(-44,7.05)"><circle cx="318" cy="74" r="4" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="318" y="62" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">P₀(x₀,y₀,z₀)</text></g>
<g transform="translate(-44,7.05)"><circle cx="300" cy="204" r="3.6" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="272" y="222" font-size="11" fill="var(--teal)" stroke="none" text-anchor="end">Q 垂足</text></g>
<g transform="translate(-44,7.05)"><line x1="318" y1="80" x2="300" y2="200" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-44,7.05)"><text x="330" y="142" font-size="13" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">d</text></g>
<g transform="translate(-44,7.05)"><line x1="300" y1="204" x2="348.79" y2="113.94" stroke="var(--teal)" stroke-width="1.8" stroke-linecap="round"/></g>
<g transform="translate(-44,7.05)"><path d="M 352 108 L 350.95 116.94 L 345.08 113.76 Z" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-44,7.05)"><text x="362" y="118" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">法向量 n=(A,B,C)</text></g>
<g transform="translate(-44,7.05)"><text x="160" y="112" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">d = |A x₀ + B y₀ + C z₀ + D| / √(A²+B²+C²)</text></g>
<g transform="translate(-44,7.05)"><text x="160" y="132" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">分子是「把 P₀ 代进平面方程」，分母是法向量长度</text></g>
<g transform="translate(-44,7.05)"><text x="300" y="284" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">记不住公式就记这句话：代入值除以法向量的模</text></g></svg>
```

```math
label: 夹角用绝对值处理
\cos\theta=\frac{|\mathbf{n}_1\cdot\mathbf{n}_2|}{|\mathbf{n}_1||\mathbf{n}_2|}\ \text{（两平面）};\qquad
\sin\theta=\frac{|\mathbf{s}\cdot\mathbf{n}|}{|\mathbf{s}||\mathbf{n}|}\ \text{（直线与平面）}
```

线线角、线面角、面面角都规定在 $[0,\pi/2]$ 内，所以一律取绝对值——这是最容易漏的一步。

```example
title: 点到平面的距离
step: 点 $P(1,1,1)$，平面 $2x+2y+z-1=0$
step: 代入：$|2+2+1-1|=4$
step: 分母 $\sqrt{4+4+1}=3$
answer: $d=\dfrac43$
```

> [!CAUTION] 三种距离别混
> 点到平面用公式；点到直线要「投影 + 勾股」；异面直线距离要算公垂线的长度（$\frac{|(\overrightarrow{AB})\cdot(\mathbf{s}_1\times\mathbf{s}_2)|}{|\mathbf{s}_1\times\mathbf{s}_2|}$）。

## 四、常见错误与检查

| 错误 | 症状 | 修正 |
| --- | --- | --- |
| 法向量取错 | 平面过点代入不成立 | 代回三个点验证 |
| 夹角忘取绝对值 | 算出钝角 | 结果应在 $[0,\pi/2]$ |
| 直线分母写 0 | 方程无意义 | 分量为 0 时单列等式 |
| 混淆方向向量与法向量 | 与平面位置关系判断反了 | 平面配法向量，直线配方向向量 |

> [!TIP] 用「代入验证」收尾
> 求出平面或直线方程后，把已知点代进去，一秒钟就能发现符号错误。这个习惯能挽回大量失分。

**三个最高频的错误，各给一个能当场发现的检查动作。**

| 错误 | 症状 | 检查动作 |
| --- | --- | --- |
| 叉积当成可交换 | 法向量方向反了 | $\mathbf{a}\times\mathbf{b}=-\mathbf{b}\times\mathbf{a}$，算完用右手定则核一次 |
| 点积叉积混用 | 维度对不上 | 点积出**数**，叉积出**向量**——结果类型不对立刻停 |
| 距离公式漏取模 | 距离出现负数 | 距离必非负，出负数一定是分子忘了绝对值 |

```example
title: 一道题里把三个检查都用上
step: 求点 $P(1,2,3)$ 到平面 $2x-y+2z-6=0$ 的距离
step: 法向量 $\mathbf{n}=(2,-1,2)$，$|\mathbf{n}|=\sqrt{4+1+4}=3$
step: 代入：$2(1)-1(2)+2(3)-6=2-2+6-6=0$
step: 距离 $=\dfrac{|0|}{3}=0$
answer: 距离为 0，说明 $P$ **就在平面上**——代入得零不是算错，是在告诉你一个几何事实
```

**最后这步容易被当成错误。** 分子为 0 时很多人会回头反复检查计算，其实它只是说点落在平面上。**公式的分子就是「把点代进平面方程」，为零天然意味着满足方程。**

**再给一个叉积方向的检查：** 求两平面交线的方向向量时用 $\mathbf{n}_1\times\mathbf{n}_2$。

```text
n₁=(1,0,0), n₂=(0,1,0)  →  n₁×n₂=(0,0,1)
两个平面分别是 yOz 面和 xOz 面，交线是 z 轴  ✓
```

**用一个你知道答案的简单情形验证公式方向**，比重新推导一遍快得多，也更不容易出错。这个习惯在整个空间解析几何里都适用。

## 五、自测清单

- [ ] 能说出点到平面距离公式里分子和分母各是什么
- [ ] 能解释距离算出为 0 意味着什么
- [ ] 能用一个已知答案的简单情形检验叉积的方向

```quiz
choice | 过点 $(1,2,3)$ 且以 $\mathbf{n}=(1,-1,2)$ 为法向量的平面方程是 | $x-y+2z-5=0$ ;; $x-y+2z+5=0$ ;; $x+y+2z-9=0$ ;; $x-y-2z+7=0$ | A | 点法式 $(x-1)-(y-2)+2(z-3)=0$，整理得 $x-y+2z-5=0$。
blank | 向量 $\mathbf{a}=(1,0,1)$ 与 $\mathbf{b}=(0,1,1)$ 的叉积 $\mathbf{a}\times\mathbf{b}=$ | (-1,-1,1) ;; (-1, -1, 1) | 按第一行展开：$(0\cdot1-1\cdot1,\ 1\cdot0-1\cdot1,\ 1\cdot1-0\cdot0)=(-1,-1,1)$。 | 注意分量顺序：第一个分量用的是 $y,z$。
self | 说明为什么「直线与平面夹角」的正弦用方向向量与法向量的点积 | 方向向量与法向量夹角的余弦，等于直线与平面夹角的正弦，因为两者互余。
```
