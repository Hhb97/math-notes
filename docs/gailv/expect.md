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


## 五、自测清单

- [ ] 能用线性性算「配对问题」的期望，并解释为什么不需要独立
- [ ] 能说出方差可加的条件，并举一个「独立但非线性」的例子说明仍然可加
- [ ] 能用 $D(X)=E(X^2)-[E(X)]^2$ 计算方差

```quiz
choice | 若 $Y=2X+3$，则 $D(Y)=$ | $2D(X)+3$ ;; $2D(X)$ ;; $4D(X)$ ;; $4D(X)+3$ | C | 常数不影响方差，系数要平方。
blank | 方差的计算公式 $D(X)=$ | $E(X^2)-[E(X)]^2$ ;; E(X^2)-(E(X))^2 | 这是常用计算公式。
self | 说明期望与方差分别描述什么 | 期望描述平均水平，方差描述围绕期望的波动程度 | 两者合起来才大致刻画随机变量的分布特征。
```
