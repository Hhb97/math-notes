---
level: 核心
summary: 把高数常见题型和方法对应起来：看到什么特征，优先试什么方法。
tags: [题型, 方法, 复习]
---

# 高数题型地图

> [!ABSTRACT]
> - 这张地图不做证明，只帮你建立「题目长相 → 方法」的反射。
> - 先判断题目属于哪一类，再按对应步骤走。
> - 同一道题可能需要两种方法组合，按顺序尝试即可。

## 一、极限与连续

```defs
方法 | 极限首选 | 先代入；出现未定式再考虑因式分解、有理化、等价无穷小、洛必达
方法 | 数列极限 | 考虑夹逼准则、单调有界、或化为函数极限
注意 | 分段点 | 涉及分段函数的极限必须分别算左右极限
```

```math
label: 常用未定式处理路线
\frac00,\ \frac{\infty}{\infty}\ \to\ \text{洛必达或同除最高次};\qquad 0\cdot\infty\ \to\ \text{化为分式}
```

| 题目特征 | 优先方法 |
| --- | --- |
| 多项式相除，$x\to\infty$ | 分子分母同除最高次 |
| 根号相减，$0/0$ | 有理化 |
| 三角、对数、指数相乘除 | 等价无穷小 |
| 分段点处的极限 | 左右极限分别算 |

## 二、导数与积分

```defs
方法 | 求导 | 先确认基本公式，再判断是四则运算还是复合结构
方法 | 极值题 | 求导找驻点，列表判号；闭区间最值还要比较端点
方法 | 积分题 | 先化简，再判断直接积分、换元还是分部
注意 | 定积分 | 结果是数，不要写 $+C$；几何题先画图和求交点
```

```math
label: 两条最常用的积分路线
\int f(g(x))g'(x)dx\ \to\ \text{第一类换元};\qquad \int u\,dv\ \to\ uv-\int v\,du
```

```example
title: 一道综合题的解题顺序
step: 题目：求 $f(x)=x\ln x$ 在 $[1,e]$ 上的最值
step: 先求导：$f'=\ln x+1$，在 $[1,e]$ 上 $\ln x+1>0$，函数递增
step: 递增函数的最值在端点取到
step: $f(1)=0$，$f(e)=e$
answer: 最小值 $0$，最大值 $e$
```

## 三、级数与微分方程

```defs
方法 | 正项级数 | 先查通项是否趋于零，再用比较或比值判别法
方法 | 幂级数 | 先求收敛半径，端点单独代入判断
方法 | 微分方程 | 先判断阶数和类型：可分离、一阶线性、二阶常系数
注意 | 端点 | 幂级数的收敛区间一定要单独检查端点
```

> [!CAUTION] 题型地图不是公式表
> 它的作用是帮你**开始动笔**。真正的把握来自把每种方法亲手做上三五道题，而不是把这张表背下来。

## 四、一道综合题的完整流水线

考试里的大题往往把极限、导数、积分串起来。稳定的解题流水线是：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 478.96 334.27" width="478.96" height="334.27" style="max-width:478.96px"><g transform="translate(-54,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">拿到题先问四句话，再动笔</text></g>
<g transform="translate(-54,7.05)"><rect x="70" y="42" width="212" height="46" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-54,7.05)"><text x="176" y="69.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">① 这是什么对象</text></g>
<g transform="translate(-54,7.05)"><text x="298" y="62" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">极限 / 导数 / 积分 / 级数</text></g>
<g transform="translate(-54,7.05)"><line x1="176" y1="88" x2="176" y2="98.75" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 176 104 L 173.4 97.5 L 178.6 97.5 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><rect x="70" y="104" width="212" height="46" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-54,7.05)"><text x="176" y="131.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">② 直接代入行吗</text></g>
<g transform="translate(-54,7.05)"><text x="298" y="124" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">行就结束，不行记下未定式类型</text></g>
<g transform="translate(-54,7.05)"><line x1="176" y1="150" x2="176" y2="160.75" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 176 166 L 173.4 159.5 L 178.6 159.5 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><rect x="70" y="166" width="212" height="46" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-54,7.05)"><text x="176" y="193.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">③ 该用哪条工具</text></g>
<g transform="translate(-54,7.05)"><text x="298" y="186" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">因式分解 · 等价无穷小 · 洛必达 · 泰勒</text></g>
<g transform="translate(-54,7.05)"><line x1="176" y1="212" x2="176" y2="222.75" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-54,7.05)"><path d="M 176 228 L 173.4 221.5 L 178.6 221.5 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-54,7.05)"><rect x="70" y="228" width="212" height="46" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-54,7.05)"><text x="176" y="255.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">④ 结果合理吗</text></g>
<g transform="translate(-54,7.05)"><text x="298" y="248" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">量纲、符号、特殊值各验一次</text></g>
<g transform="translate(-54,7.05)"><text x="300" y="308" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">④ 最容易被跳过，却是唯一能自己发现算错的一步</text></g></svg>
```

```defs
第一步 | 审条件 | 定义域、连续性、可导性、是否分段——条件决定能用哪些定理
第二步 | 定目标 | 求极限？判单调？算面积？目标决定工具
第三步 | 选工具 | 洛必达（要满足 0/0）、泰勒（要抵消）、中值定理（要存在性）
第四步 | 验算 | 量纲、端点、特值代入、图像大致形状
```

```math
label: 三个「用之前必须检查」的前提
\text{洛必达：}\frac00\ \text{或}\ \frac{\infty}{\infty};\qquad
\text{泰勒：}x\to x_0\ \text{且展开点足够光滑};\qquad
\text{中值定理：闭区间连续、开区间可导}
```

> [!CAUTION] 洛必达不是万能
> $\lim\limits_{x\to\infty}\dfrac{x+\sin x}{x}$ 用洛必达会得到不存在的极限，但原极限明明是 1。前提不满足时，洛必达会给出错误答案。

- 大题按步骤给分：写出「因为……所以可用……」比直接跳结果更安全。
- 最后一步的合理性检查能救回大量计算错误。

**把流水线套在一道真题上，看每一步砍掉了什么。**

```example
title: 求 lim (x→0) [ (1+x)^(1/x) − e ] / x
step: ① 对象：$0/0$ 型极限，分子里有幂指函数
step: ② 直接代入：分子 $e-e=0$，分母 $0$ → 确认是 $0/0$
step: ③ 选工具：幂指函数先取对数化形，$(1+x)^{1/x}=e^{\frac{\ln(1+x)}{x}}$
step: 　 指数部分 $\dfrac{\ln(1+x)}{x}=1-\dfrac{x}{2}+\dfrac{x^2}{3}-\cdots$
step: 　 于是 $(1+x)^{1/x}=e\cdot e^{-x/2+o(x)}=e\left(1-\dfrac{x}{2}+o(x)\right)$
step: 　 分子 $=-\dfrac{ex}{2}+o(x)$，除以 $x$ 得 $-\dfrac{e}{2}$
step: ④ 验算：$x=0.01$ 时数值算得 $-1.3509$，而 $-e/2=-1.3591$，量级吻合
answer: $-\dfrac{e}{2}$。第 ③ 步的关键动作是「见幂指先取对数」
```

**第 ④ 步值得单独说。** 很多人觉得代个数验算是浪费时间，但它能抓住两类最常见的错误：**符号错**（答案正负反了）和**系数错**（差个 2 或 $\frac12$）。这两类占了计算失分的大头，而且都能被一次代值发现。

**验算的三种便宜做法：**

```text
代特殊值    取 x=0.01 或 0.1，和答案比量级与符号
看量纲/齐次  各项的「阶」是否一致
看极端情形   参数取 0 或 ∞ 时答案是否退化成已知结果
```

**第三种在带参数的题里最有效**：算出 $\int_0^a f$ 的结果后，令 $a\to0$ 应该得到 $0$；若不然，一定错了。

## 五、自测清单

- [ ] 能说出洛必达、泰勒、中值定理各自的前提条件，并各举一个前提不满足的例子
- [ ] 能把一道「证明不等式」的题拆成构造函数 + 单调性 + 端点值三步
- [ ] 养成算完用特值或量纲验算的习惯

```quiz
choice | 求 $\lim_{x\to\infty}\frac{3x^2+1}{x^2-x}$ 优先用什么方法 | 洛必达 ;; 分子分母同除最高次 ;; 有理化 ;; 等价无穷小 | B | 有理式在无穷远处，同除最高次最直接。
blank | 分段函数在分界点求极限，必须分别求 | 左右极限 ;; 左极限和右极限 | 两侧极限相等，极限才存在。
self | 说出闭区间上求最值的完整步骤 | 求导找驻点和不可导点；计算这些点的函数值；再算两个端点值；比较得出最大最小 | 端点不能漏。
```
