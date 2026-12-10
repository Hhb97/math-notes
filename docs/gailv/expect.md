---
level: 核心
summary: 数学期望、方差与标准差：描述随机变量的平均水平与离散程度。
tags: [期望, 方差, 数字特征]
---

# 期望、方差与矩

> [!ABSTRACT]
> - 期望是「长期平均」，方差是「波动大小」。
> - 期望和方差都有线性性质，但方差要加平方项。
> - 切比雪夫不等式用方差给出概率的上界。

## 一、数学期望

```defs
定义 | 期望（离散） | $E(X)=\sum x_k p_k$
定义 | 期望（连续） | $E(X)=\int_{-\infty}^{+\infty}x f(x)\,dx$
性质 | 线性 | $E(aX+bY+c)=aE(X)+bE(Y)+c$
注意 | 期望不一定能取到 | 期望是平均值，不一定是随机变量可能取的值
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 494.6 334.27" width="494.6" height="334.27" style="max-width:494.6px"><g transform="translate(-51.4,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">期望是分布的重心，方差是离重心的平均偏离</text></g>
<g transform="translate(-51.4,7.05)"><line x1="70" y1="194" x2="530" y2="194" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-51.4,7.05)"><line x1="70" y1="194" x2="70" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-51.4,7.05)"><path d="M 530 194 L 523.5 196.6 L 523.5 191.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><path d="M 70 44 L 72.6 50.5 L 67.4 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="528" y="214" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">取值</text></g>
<g transform="translate(-51.4,7.05)"><text x="79" y="40" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">概率</text></g>
<g transform="translate(-51.4,7.05)"><rect x="109.11" y="164" width="24" height="30" rx="3" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="121.11" y="157" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.1</text></g>
<g transform="translate(-51.4,7.05)"><rect x="160.22" y="134" width="24" height="60" rx="3" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="172.22" y="127" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.2</text></g>
<g transform="translate(-51.4,7.05)"><rect x="211.33" y="74" width="24" height="120" rx="3" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="223.33" y="67" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.4</text></g>
<g transform="translate(-51.4,7.05)"><rect x="262.44" y="134" width="24" height="60" rx="3" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="274.44" y="127" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.2</text></g>
<g transform="translate(-51.4,7.05)"><rect x="466.89" y="164" width="24" height="30" rx="3" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-51.4,7.05)"><text x="478.89" y="157" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.1</text></g>
<g transform="translate(-51.4,7.05)"><line x1="70" y1="208" x2="530" y2="208" stroke="var(--border-strong)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-51.4,7.05)"><path d="M 238.67 210 L 227.67 230 L 249.67 230 Z" fill="var(--amber)" stroke="var(--amber)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" opacity="0.5"/></g>
<g transform="translate(-51.4,7.05)"><text x="238.67" y="248" font-size="12.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">E(X) = 3.5</text></g>
<g transform="translate(-51.4,7.05)"><text x="300" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.1×1 + 0.2×2 + 0.4×3 + 0.2×4 + 0.1×8 = 3.5</text></g>
<g transform="translate(-51.4,7.05)"><text x="300" y="286" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">注意那个 8：概率只有 0.1，却把重心从 2.8 拉到了 3.5</text></g>
<g transform="translate(-51.4,7.05)"><text x="300" y="308" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">尾部的小概率大数值，对期望的影响被普遍低估</text></g></svg>
```

```math
label: 期望的线性性质
E(aX+b)=aE(X)+b,\qquad E(X+Y)=E(X)+E(Y)
```

```example
title: 计算离散型随机变量的期望
step: $X$ 的分布律为 $P(X=1)=0.2$，$P(X=2)=0.5$，$P(X=3)=0.3$
step: $E(X)=1\times0.2+2\times0.5+3\times0.3=2.1$
answer: 期望为 $2.1$，虽然 $X$ 只取整数值
```

## 二、方差

```defs
定义 | 方差 | $D(X)=E\big[(X-E(X))^2\big]$
定义 | 标准差 | $\sigma=\sqrt{D(X)}$
性质 | 计算公式 | $D(X)=E(X^2)-[E(X)]^2$
性质 | 线性变换 | $D(aX+b)=a^2D(X)$，平移不改变方差
```

```math
label: 方差的两个公式
D(X)=E\big[(X-E X)^2\big]=E(X^2)-[E(X)]^2
```

```example
title: 计算方差
step: 沿用上例，$E(X)=2.1$
step: $E(X^2)=1\times0.2+4\times0.5+9\times0.3=4.9$
step: $D(X)=4.9-2.1^2=4.9-4.41=0.49$
answer: 方差为 $0.49$，标准差为 $0.7$
```

> [!TIP] 方差公式怎么选
> 定义式适合理解含义，计算式 $E(X^2)-[E(X)]^2$ 适合做题。考试里优先用计算式。

## 三、切比雪夫不等式

```defs
定理 | 切比雪夫不等式 | 对任意随机变量，$P(|X-\mu|\ge\varepsilon)\le\dfrac{D(X)}{\varepsilon^2}$
注意 | 适用性 | 不需要知道分布类型，只知道期望和方差就能用
注意 | 结论较弱 | 给出的是上界，通常不精确，但适用范围广
```

```math
label: 切比雪夫不等式
P(|X-E(X)|\ge\varepsilon)\le\frac{D(X)}{\varepsilon^2}
```

```example
title: 用切比雪夫估计概率
step: 已知 $E(X)=10$，$D(X)=4$，求 $P(|X-10|\ge3)$ 的上界
step: $\varepsilon=3$，代入得 $4/9$
answer: 概率不超过 $4/9\approx0.444$
```

> [!CAUTION] 方差里常数项会消失
> $D(X+b)=D(X)$，因为平移不改变波动。但 $D(aX)=a^2D(X)$，系数要平方。

## 四、期望的线性性不需要独立

这是概率里最好用的性质，也是被误解最多的：

```math
label: 线性性（无条件成立）
E(aX+bY+c)=aE(X)+bE(Y)+c
```

无论 $X,Y$ 是否独立都成立。但方差没有这种性质：

```math
label: 方差的可加性需要不相关
D(X\pm Y)=D(X)+D(Y)\pm2\operatorname{Cov}(X,Y);\qquad
X,Y\text{ 独立}\Rightarrow D(X\pm Y)=D(X)+D(Y)
```

```math
label: 计算方差的两个公式
D(X)=E(X^2)-\big[E(X)\big]^2;\qquad
\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y)
```

```example
title: 用线性性秒解「配对问题」
step: $n$ 封信随机装进 $n$ 个信封，求装对的期望封数
step: 令 $X_i$ 表示第 $i$ 封是否装对，$E(X_i)=1/n$
step: $E(\sum X_i)=\sum E(X_i)=n\cdot\frac1n=1$
answer: 无论 $n$ 多大，平均装对 1 封
```

- 期望是「加权平均」，不是「最可能值」。
- 相关系数 $\rho=\dfrac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}\in[-1,1]$，只衡量线性相关。

**线性性质不要求独立，这一条能省掉大量计算。**

$$E(X_1+X_2+\cdots+X_n)=E(X_1)+\cdots+E(X_n)\quad\text{（永远成立）}$$

```example
title: 用线性性质算一个很难直接算的期望
step: $n$ 个人各带一件礼物随机交换，问平均有几个人拿到自己的
step: 直接算：要先求"恰好 $k$ 个人拿到自己"的分布，很麻烦
step: 设 $X_i=1$ 表示第 $i$ 个人拿到自己，否则 0。$X=\sum X_i$
step: $E(X_i)=P(\text{第 }i\text{ 个人拿到自己})=\dfrac{1}{n}$
answer: $E(X)=n\cdot\dfrac{1}{n}=1$。无论多少人，平均都恰好 1 个——而且 $X_i$ 之间并不独立
```

**这个技巧叫指示变量法**，用法是：**把"计数"拆成一串 0-1 变量的和，再逐个求期望。** 它对"数有多少个满足条件的"这类问题几乎万能。

```example
title: 再用一次：抛骰子直到每种点数都出现过
step: 设 $T_k$ 是"已出现 $k-1$ 种后，再出现一种新点数"所需次数
step: 此时新点数的概率是 $\dfrac{6-(k-1)}{6}$，所以 $T_k$ 服从几何分布，$E(T_k)=\dfrac{6}{7-k}$
step: 总次数 $T=\sum_{k=1}^{6}T_k$
step: $E(T)=6\left(1+\dfrac12+\dfrac13+\dfrac14+\dfrac15+\dfrac16\right)=14.7$
answer: 平均要抛约 14.7 次。这就是优惠券收集问题，一般公式是 $n H_n$
```

**方差就没这么好说话了：**

$$\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)$$

**只有协方差为零（比如独立）时，方差才可加。** 这是期望和方差最大的性质差别——**算期望可以无脑拆，算方差必须先检查相关性。**

**投资组合分散风险，依据就是这一条**：两只负相关的股票组合起来，协方差项为负，总方差小于各自方差之和。

## 五、自测清单

- [ ] 能用线性性算「配对问题」的期望，并解释为什么不需要独立
- [ ] 能说出方差可加的条件，并举一个「独立但非线性」的例子说明仍然可加
- [ ] 能用 $D(X)=E(X^2)-[E(X)]^2$ 计算方差

```quiz
choice | 若 $Y=2X+3$，则 $D(Y)=$ | $2D(X)+3$ ;; $2D(X)$ ;; $4D(X)$ ;; $4D(X)+3$ | C | 常数不影响方差，系数要平方。
blank | 方差的计算公式 $D(X)=$ | $E(X^2)-[E(X)]^2$ ;; E(X^2)-(E(X))^2 | 这是常用计算公式。
self | 说明期望与方差分别描述什么 | 期望描述平均水平，方差描述围绕期望的波动程度 | 两者合起来才大致刻画随机变量的分布特征。
```
