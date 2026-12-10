---
level: 核心
summary: 常见离散分布：两点分布、二项分布、泊松分布与几何分布。
tags: [离散分布, 二项分布, 泊松分布]
---

# 常见离散分布

> [!ABSTRACT]
> - 二项分布描述 $n$ 次独立试验中成功次数。
> - 泊松分布描述单位时间或单位面积内随机事件发生次数。
> - 先用「试验结构」判断分布类型，再套公式。

## 一、两点分布与二项分布

```defs
定义 | 两点分布 | 只取 $0$ 和 $1$，$P(X=1)=p$，$P(X=0)=1-p$
定义 | 二项分布 | $n$ 次独立重复试验，每次成功概率 $p$，$X$ 为成功次数，记作 $X\sim B(n,p)$
注意 | 适用条件 | 每次试验独立、只有两种结果、成功概率不变
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 590 284.27" width="590" height="284.27" style="max-width:590px"><g transform="translate(-26,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">四个分布，看形状就能对上场景</text></g>
<g transform="translate(-26,7.05)"><line x1="42" y1="164" x2="168" y2="164" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><line x1="76.36" y1="164" x2="76.36" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><path d="M 168 164 L 161.5 166.6 L 161.5 161.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><path d="M 76.36 44 L 78.96 50.5 L 73.77 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="63.34" y="96.2" width="26.04" height="67.8" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="120.62" y="62.31" width="26.04" height="101.69" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><text x="105" y="186" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">两点分布</text></g>
<g transform="translate(-26,7.05)"><text x="105" y="204" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">一次试验，成功或失败</text></g>
<g transform="translate(-26,7.05)"><line x1="186" y1="164" x2="312" y2="164" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><line x1="196.5" y1="164" x2="196.5" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><path d="M 312 164 L 305.5 166.6 L 305.5 161.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><path d="M 196.5 44 L 199.1 50.5 L 193.9 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="191.62" y="158.92" width="9.77" height="5.08" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="209.12" y="133.49" width="9.77" height="30.51" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="226.62" y="87.73" width="9.77" height="76.27" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="244.12" y="62.31" width="9.77" height="101.69" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="261.62" y="87.73" width="9.77" height="76.27" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="279.12" y="133.49" width="9.77" height="30.51" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="296.62" y="158.92" width="9.77" height="5.08" rx="2" fill="var(--teal)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><text x="249" y="186" font-size="12" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">二项分布</text></g>
<g transform="translate(-26,7.05)"><text x="249" y="204" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">固定 n 次，数成功几次</text></g>
<g transform="translate(-26,7.05)"><line x1="330" y1="164" x2="456" y2="164" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><line x1="342.19" y1="164" x2="342.19" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><path d="M 456 164 L 449.5 166.6 L 449.5 161.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><path d="M 342.19 44 L 344.79 50.5 L 339.6 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="336.61" y="62.31" width="11.16" height="101.69" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="356.94" y="113.15" width="11.16" height="50.85" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="377.26" y="138.58" width="11.16" height="25.42" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="397.58" y="151.29" width="11.16" height="12.71" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="417.9" y="157.64" width="11.16" height="6.36" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="438.23" y="160.82" width="11.16" height="3.18" rx="2" fill="var(--amber)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><text x="393" y="186" font-size="12" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">几何分布</text></g>
<g transform="translate(-26,7.05)"><text x="393" y="204" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">一直试，数第几次成功</text></g>
<g transform="translate(-26,7.05)"><line x1="474" y1="164" x2="600" y2="164" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><line x1="484.5" y1="164" x2="484.5" y2="44" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-26,7.05)"><path d="M 600 164 L 593.5 166.6 L 593.5 161.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><path d="M 484.5 44 L 487.1 50.5 L 481.9 50.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="479.62" y="113.15" width="9.77" height="50.85" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="497.12" y="62.31" width="9.77" height="101.69" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="514.62" y="62.31" width="9.77" height="101.69" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="532.12" y="96.2" width="9.77" height="67.8" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="549.62" y="130.1" width="9.77" height="33.9" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="567.12" y="150.44" width="9.77" height="13.56" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><rect x="584.62" y="159.48" width="9.77" height="4.52" rx="2" fill="var(--accent)" opacity="0.6" stroke="none"/></g>
<g transform="translate(-26,7.05)"><text x="537" y="186" font-size="12" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">泊松分布</text></g>
<g transform="translate(-26,7.05)"><text x="537" y="204" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">单位时间内事件数</text></g>
<g transform="translate(-26,7.05)"><text x="300" y="236" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">二项的 n 很大、p 很小时趋近泊松：λ = np</text></g>
<g transform="translate(-26,7.05)"><text x="300" y="258" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">n=1000, p=0.002 时，二项与泊松(2) 的各项概率差不到千分之一</text></g></svg>
```

```math
label: 二项分布的概率
P(X=k)=C(n,k)p^k(1-p)^{n-k},\quad k=0,1,\ldots,n
```

```example
title: 二项分布计算
step: 抛 5 次均匀硬币，求恰好 3 次正面的概率
step: $n=5$，$p=1/2$，$k=3$
step: $P(X=3)=C(5,3)(1/2)^3(1/2)^2=10/32$
answer: 概率为 $5/16$
```

> [!TIP] 判断二项分布的三问
> 是否固定次数？每次是否只有成败两种结果？各次是否独立且概率相同？三个都是，就能用 $B(n,p)$。

## 二、泊松分布

```defs
定义 | 泊松分布 | 描述稀有事件在固定时间或空间内发生次数，记作 $X\sim P(\lambda)$
注意 | 参数含义 | $\lambda$ 是单位区间内事件发生的平均次数
注意 | 近似关系 | 当 $n$ 大、$p$ 小时，$B(n,p)$ 可近似为 $P(\lambda=np)$
```

```math
label: 泊松分布的概率
P(X=k)=\frac{\lambda^k}{k!}e^{-\lambda},\quad k=0,1,2,\ldots
```

```example
title: 泊松分布计算
step: 某路口平均每小时通过 2 辆车，求一小时内恰好通过 3 辆的概率
step: $\lambda=2$，$k=3$
step: $P(X=3)=\dfrac{2^3}{3!}e^{-2}=\dfrac{8}{6}e^{-2}$
answer: 约等于 $0.180$
```

## 三、几何分布

```defs
定义 | 几何分布 | 独立重复试验中，直到第一次成功所需试验次数，记作 $X\sim G(p)$
注意 | 取值 | $X=1,2,3,\ldots$，没有上限
```

```math
label: 几何分布的概率
P(X=k)=(1-p)^{k-1}p,\quad k=1,2,\ldots
```

```example
title: 几何分布计算
step: 每次射击命中概率 $0.2$，求第一次命中发生在第 3 次的概率
step: 前两次未中，第三次命中
step: $P(X=3)=0.8^2\times0.2=0.128$
answer: 概率为 $0.128$
```

> [!CAUTION] 几何分布和二项分布别混
> 二项分布固定试验次数、数成功次数；几何分布固定成功一次、数用了多少次试验。

## 四、三种离散分布的选择依据

| 分布 | 模型 | 参数 | 期望 / 方差 |
| --- | --- | --- | --- |
| 两点分布 | 一次试验，成功概率 $p$ | $p$ | $p$ / $p(1-p)$ |
| 二项 $B(n,p)$ | $n$ 次独立重复，数成功次数 | $n,p$ | $np$ / $np(1-p)$ |
| 泊松 $P(\lambda)$ | 单位时间/区域内的事件数 | $\lambda$ | $\lambda$ / $\lambda$ |

判别口诀：**试验次数固定 → 二项；只关心「稀有事」的计数、次数未知 → 泊松**。

```math
label: 泊松作为二项的极限
\lim_{n\to\infty}\binom{n}{k}p^k(1-p)^{n-k}=\frac{\lambda^k e^{-\lambda}}{k!},\qquad \lambda=np
```

```example
title: 什么时候能用泊松近似
step: 一本书 500 页，每页错字率 $0.002$
step: $n=500$ 很大、$p$ 很小、$np=1$ 适中
step: 用 $\lambda=1$ 的泊松近似
answer: $P(\text{错字}\le2)=e^{-1}(1+1+1/2)\approx0.92$
```

> [!TIP] 二项的对称性
> $p=0.5$ 时分布关于 $n/2$ 对称；$p\ne0.5$ 时最可能值在 $\lfloor(n+1)p\rfloor$ 附近。

- 二项要求「独立且 $p$ 不变」，抽样不放回时应用超几何分布。
- 泊松的期望等于方差，这是识别它的一个特征。

**四个分布最容易混的是二项与超几何、几何与负二项。**

| 分布 | 关键特征 | 一句话场景 |
| --- | --- | --- |
| 二项 $B(n,p)$ | 固定 $n$ 次，**有放回** | 抛 10 次硬币几次正面 |
| **超几何** | 固定 $n$ 次，**无放回** | 50 件里有 5 件次品，抽 10 件几件次品 |
| 几何 | 一直试，数**第几次**首次成功 | 摇到 6 要摇几次 |
| 负二项 | 一直试，数到**第 $r$ 次**成功 | 赢 3 局要打几场 |

```example
title: 有放回和无放回差多少
step: 100 件产品含 5 件次品，抽 10 件，求恰好 1 件次品的概率
step: 【超几何，正确】$\dfrac{C_5^1 C_{95}^9}{C_{100}^{10}}\approx 0.3393$
step: 【二项近似】$C_{10}^1(0.05)(0.95)^9\approx 0.3151$
step: 相对误差约 7%
answer: 抽样比 $10/100=10\%$ 时差别还明显；若总体是 10000 件，两者几乎一致
```

**经验判据：抽样比低于 5% 时可以用二项近似超几何**，这在抽样检验里是标准做法。

**三个分布之间的极限关系，构成一条链：**

```text
超几何  --(总体很大)-->  二项  --(n大 p小, np=λ)-->  泊松  --(λ大)-->  正态
```

```example
title: 二项到泊松的近似精度
step: $n=1000,\ p=0.002$，$\lambda=np=2$
step: 二项 $P(X=2)=C_{1000}^2(0.002)^2(0.998)^{998}=0.27070$
step: 泊松 $P(X=2)=e^{-2}\dfrac{2^2}{2!}=0.27067$
answer: 差不到万分之一。经验门槛：$n\ge 20$ 且 $p\le 0.05$ 就够用了
```

**这条链解释了为什么正态分布无处不在**：很多离散计数问题在量大之后，都会沿着这条链收敛到正态。

## 五、自测清单

- [ ] 能根据「次数固定 / 稀有事件计数」选出二项或泊松
- [ ] 能说出泊松近似成立的三条经验条件
- [ ] 能用 $E(X)=np$、$D(X)=np(1-p)$ 快速估值

```quiz
choice | 抛 10 次硬币，正面次数服从什么分布 | 两点分布 ;; 二项分布 ;; 泊松分布 ;; 几何分布 | B | 固定次数、独立、成败两种结果，是二项分布 $B(10,0.5)$。
blank | 泊松分布的参数 $\lambda$ 表示 | 平均发生次数 ;; 期望值 | 单位区间内事件发生的平均次数。
self | 说出二项分布与几何分布的区别 | 二项分布固定试验次数数成功次数；几何分布数到第一次成功用了多少次 | 关键看「固定的是次数还是成功」。
```
