---
level: 进阶
summary: 从数项级数的敛散性判别，到幂级数的收敛半径与函数展开。
tags: [级数, 幂级数, 判别法]
---

# 级数与幂级数

> [!ABSTRACT]
> - 级数研究「无穷多项相加」是否有确定的和。
> - 数项级数先做必要条件检查，再用比较、比值、根值等判别法。
> - 幂级数要先求收敛半径，再在收敛区间内讨论和函数。

## 一、数项级数

```defs
定义 | 级数 | $\sum_{n=1}^{\infty}u_n$ 是部分和数列 $S_n=u_1+\cdots+u_n$ 的极限
定义 | 收敛 | 若 $S_n$ 有有限极限 $S$，则级数收敛，和为 $S$
性质 | 必要条件 | 若级数收敛，则 $\lim_{n\to\infty}u_n=0$；反过来不成立
注意 | 调和级数 | $\sum\frac1n$ 的通项趋于零，但级数发散
```

```math
label: 两个经典级数
\sum_{n=0}^{\infty}q^n=\frac{1}{1-q}\quad(|q|<1),\qquad \sum_{n=1}^{\infty}\frac{1}{n^p}\ \text{在 }p>1\text{ 时收敛}
```

```example
title: 用比值判别法判断
step: 判断 $\sum_{n=1}^{\infty}\dfrac{n}{2^n}$ 的敛散性
step: 计算比值 $\rho=\lim\limits_{n\to\infty}\dfrac{u_{n+1}}{u_n}=\lim\limits_{n\to\infty}\dfrac{n+1}{2n}=\dfrac12$
step: $\rho<1$，满足比值判别法的收敛条件
answer: 该级数收敛
```

> [!TIP] 判别法选择顺序
> 先看通项是否趋于零（必要条件）→ 正项级数用比较或比值 → 交错级数用莱布尼茨判别法 → 一般情况考虑绝对收敛。

## 二、幂级数

```defs
定义 | 幂级数 | $\sum_{n=0}^{\infty}a_n(x-x_0)^n$，其中 $x_0$ 是中心
定义 | 收敛半径 | 使级数收敛的 $|x-x_0|$ 的上界 $R$
注意 | 端点单独看 | 收敛区间端点必须单独代入判断，不能直接包含
```

```math
label: 收敛半径（比值法）
R=\lim_{n\to\infty}\left|\frac{a_n}{a_{n+1}}\right|,\quad \text{当该极限存在时}
```

```example
title: 求幂级数的收敛半径
step: 考虑 $\sum\limits_{n=0}^{\infty}\dfrac{x^n}{n!}$
step: 系数 $a_n=\frac1{n!}$，$a_{n+1}=\frac{1}{(n+1)!}$
step: $R=\lim\limits_{n\to\infty}\left|\frac{a_n}{a_{n+1}}\right|=\lim(n+1)=+\infty$
answer: 收敛半径 $R=+\infty$，对一切实数 $x$ 都收敛
```

## 三、常见函数的展开

```math
label: 三个必须记住的展开式
e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!},\qquad \sin x=\sum_{n=0}^{\infty}\frac{(-1)^n x^{2n+1}}{(2n+1)!}
\frac{1}{1-x}=\sum_{n=0}^{\infty}x^n\quad(|x|<1)
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 494.6 305.42" width="494.6" height="305.42" style="max-width:494.6px"><g transform="translate(-43.4,4.2)"><line x1="62" y1="240" x2="522" y2="240" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-43.4,4.2)"><line x1="62" y1="240" x2="62" y2="26" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-43.4,4.2)"><path d="M 522 240 L 515.5 242.6 L 515.5 237.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><path d="M 62 26 L 64.6 32.5 L 59.4 32.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><text x="520" y="260" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">n</text></g>
<g transform="translate(-43.4,4.2)"><text x="71" y="22" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">部分和</text></g>
<g transform="translate(-43.4,4.2)"><path d="M 83.9 190.23 L 105.81 165.35 L 127.71 148.76 L 149.62 136.32 L 171.52 126.36 L 193.43 118.07 L 215.33 110.96 L 237.24 104.74 L 259.14 99.21 L 281.05 94.23 L 302.95 89.71 L 324.86 85.56 L 346.76 81.73 L 368.67 78.18 L 390.57 74.86 L 412.48 71.75 L 434.38 68.82 L 456.29 66.06 L 478.19 63.44 L 500.1 60.95" fill="none" stroke="var(--amber)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-43.4,4.2)"><path d="M 83.9 190.23 L 105.81 177.79 L 127.71 172.26 L 149.62 169.15 L 171.52 167.16 L 193.43 165.78 L 215.33 164.76 L 237.24 163.98 L 259.14 163.37 L 281.05 162.87 L 302.95 162.46 L 324.86 162.12 L 346.76 161.82 L 368.67 161.57 L 390.57 161.35 L 412.48 161.15 L 434.38 160.98 L 456.29 160.83 L 478.19 160.69 L 500.1 160.56" fill="none" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="127.71" cy="148.76" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="127.71" cy="172.26" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="193.43" cy="118.07" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="193.43" cy="165.78" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="259.14" cy="99.21" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="259.14" cy="163.37" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="324.86" cy="85.56" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="324.86" cy="162.12" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="390.57" cy="74.86" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="390.57" cy="161.35" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="456.29" cy="66.06" r="2.6" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><circle cx="456.29" cy="160.83" r="2.6" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,4.2)"><line x1="62" y1="158.14" x2="522" y2="158.14" stroke="var(--teal)" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-43.4,4.2)"><text x="511.24" y="151.14" font-size="11" fill="var(--teal)" stroke="none" text-anchor="end" font-weight="600">π²/6 ≈ 1.645</text></g>
<g transform="translate(-43.4,4.2)"><text x="324.86" y="68.3" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">Σ1/n：发散（缓慢增长）</text></g>
<g transform="translate(-43.4,4.2)"><text x="302.95" y="181.27" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">Σ1/n²：收敛</text></g>
<g transform="translate(-43.4,4.2)"><text x="300" y="282" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">同样趋于 0 的通项，累加后一个发散一个收敛：p 级数只在 p&gt;1 收敛</text></g></svg>
```

```example
title: 用已知展开求新展开
step: 求 $\dfrac{1}{1+x^2}$ 的幂级数展开
step: 在 $\frac{1}{1-t}=\sum t^n$ 中令 $t=-x^2$
step: 得到 $\sum(-1)^n x^{2n}$
answer: $\dfrac{1}{1+x^2}=\sum\limits_{n=0}^{\infty}(-1)^n x^{2n}$，收敛区间为 $|x|<1$
```

> [!CAUTION] 通项趋于零不能推出收敛
> 调和级数 $\sum\frac1n$ 是最经典的反例。必要条件只是「不收敛的级数一定通项不趋于零」，不能反过来用。

## 四、判敛的标准流程

拿到一个级数不要乱试，按顺序走：

1. **通项趋于 0 吗？** 不趋于 0 直接发散（这是最快的判别）。
2. **是正项级数吗？** 是，用比值法 / 根值法 / 比较法（与 $p$ 级数、几何级数比）。
3. **是交错级数吗？** 用莱布尼茨判别：单调递减且趋于 0。
4. **绝对收敛还是条件收敛？** 先判 $\sum|u_n|$，收敛则绝对收敛；发散再看原级数。

```math
label: 三个高频判据
\text{比值：}\lim\frac{u_{n+1}}{u_n}=\rho<1\Rightarrow\text{收敛};\qquad
\text{根值：}\lim\sqrt[n]{u_n}=\rho<1\Rightarrow\text{收敛};\qquad
\sum\frac{1}{n^p}\text{ 收敛}\iff p>1
```

幂级数 $\sum a_n(x-x_0)^n$ 的收敛半径先算 $\rho=\lim\left|\dfrac{a_n}{a_{n+1}}\right|$，得到开区间 $|x-x_0|<\rho$，**端点必须单独代入**判断——两端的结论可能不同。

> [!TIP] $\rho=1$ 时比值法失效
> 这时要换比较法或积分判别法，比如 $\sum\dfrac1{n\ln n}$ 用积分判别才发现发散。

- 级数收敛的必要条件只是通项趋于 0，不充分（调和级数）。
- 求幂级数展开前，先确认 $x$ 落在收敛区间内。

**判敛流程走一遍，每一步砍掉一类。**

```text
① 通项趋于 0 吗？   不趋于 0 → 直接发散，结束
② 是正项级数吗？    是 → 比值/根值/比较判别法
③ 是交错级数吗？    是 → 莱布尼茨判别法
④ 都不是？          看绝对收敛，或用阿贝尔/狄利克雷
```

**第 ① 步是必要条件，不是充分条件。** $\sum\frac1n$ 的通项趋于 0 却发散——这是整个级数理论最该先记牢的一条。

```example
title: 三个长得很像的级数，结论完全不同
step: $\displaystyle\sum\frac{1}{n}$：调和级数，发散（部分和约为 $\ln n$，增长无上界）
step: $\displaystyle\sum\frac{(-1)^{n-1}}{n}$：交错，通项单调趋 0 → 收敛，和为 $\ln 2$
step: $\displaystyle\sum\left|\frac{(-1)^{n-1}}{n}\right|=\sum\frac1n$ 发散 → 上一个只是**条件收敛**
step: $\displaystyle\sum\frac{1}{n^2}$：$p=2>1$ → 绝对收敛，和为 $\dfrac{\pi^2}{6}$
answer: 通项同样趋于 0，结果可以是发散、条件收敛、绝对收敛三种
```

**条件收敛的级数有个反直觉的性质**：重排它的项，可以让和变成**任何指定的数**，甚至发散（黎曼重排定理）。而绝对收敛的级数怎么重排，和都不变。

**所以「条件收敛」不只是个分类标签**，它意味着这个和依赖于相加的顺序——在数值计算里，这直接表现为结果随求和次序变化，是浮点求和中真实会遇到的坑。

**比值判别法失效时怎么办？** $\lim\left|\frac{a_{n+1}}{a_n}\right|=1$ 时判别法什么都不说。$\sum\frac1n$ 和 $\sum\frac1{n^2}$ 的比值极限都是 1，而一个发散一个收敛——**这时要退回去用 $p$ 级数比较，或者用更精细的拉比判别法。**

## 五、自测清单

- [ ] 能按「通项 → 正项/交错 → 绝对/条件」的顺序完整判定一个级数
- [ ] 能算出 $\sum\dfrac{x^n}{n\,2^n}$ 的收敛半径并分别检验两个端点
- [ ] 能解释为什么通项趋于 0 不能推出级数收敛

```quiz
choice | 级数 $\sum\frac1n$ 的敛散性 | 收敛 ;; 发散 ;; 条件收敛 ;; 无法判断 | B | 调和级数发散，尽管通项趋于零。
blank | $\sum_{n=0}^{\infty}q^n=\frac{1}{1-q}$ 成立的条件是 | $\\|q\\|<1$ ;; \|q\|<1 ;; |q|<1 | 公比绝对值小于 1 时等比级数收敛。
self | 说出比值判别法的结论 | 若 $\rho=\lim\|u_{n+1}/u_n\|<1$ 则收敛，$\rho>1$ 则发散，$\rho=1$ 时失效需换方法 | 注意 $\rho=1$ 时不能直接下结论。
```
