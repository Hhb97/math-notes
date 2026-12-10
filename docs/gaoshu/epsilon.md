---
level: 进阶
summary: 把「无限接近」写成精确不等式：数列极限的 ε-N 语言与函数极限的 ε-δ 语言。
tags: [极限, 证明, 严格定义]
---

# 极限的严格语言：ε-N 与 ε-δ

> [!ABSTRACT]
> - ε 是你指定的误差范围，无论多小，都能找到足够靠后的项或足够近的点。
> - 数列极限用 N 描述「多靠后」，函数极限用 δ 描述「多近」。
> - 证明的核心是：从 $\varepsilon$ 出发，反推出 $N$ 或 $\delta$。

## 一、数列极限的 ε-N 定义

```defs
定义 | 数列极限 | 对任意 $\varepsilon>0$，存在整数 $N$，使 $n>N$ 时 $|a_n-L|<\varepsilon$
定义 | ε 的含义 | 预先给定的误差上限，可以任意小
定义 | N 的含义 | 项数门槛，超过它之后所有项都落进误差范围
注意 | 关键量词 | 先给 ε，再找 N；N 一般依赖于 ε
```

```math
label: ε-N 定义
\lim_{n\to\infty}a_n=L\quad\Longleftrightarrow\quad \forall\varepsilon>0,\ \exists N,\ n>N\Rightarrow|a_n-L|<\varepsilon
```

```example
title: 证明 $\lim\limits_{n\to\infty}\frac1n=0$
step: 任给 $\varepsilon>0$
step: 要使 $\left|\frac1n-0\right|=\frac1n<\varepsilon$，只需 $n>\frac1\varepsilon$
step: 取 $N=\left\lfloor\frac1\varepsilon\right\rfloor$，则当 $n>N$ 时不等式成立
answer: 由定义得 $\lim\limits_{n\to\infty}\frac1n=0$
```

> [!TIP] 证明的标准套路
> 1. 任给 $\varepsilon>0$；2. 解不等式 $|a_n-L|<\varepsilon$，找出对 $n$ 的要求；3. 取一个满足要求的 $N$；4. 验证。四步写完，证明就完整。

## 二、函数极限的 ε-δ 定义

```defs
定义 | 函数极限 | 对任意 $\varepsilon>0$，存在 $\delta>0$，使 $0<|x-x_0|<\delta$ 时 $|f(x)-A|<\varepsilon$
注意 | 去心 | $0<|x-x_0|$ 排除了 $x=x_0$ 本身，极限不看该点
注意 | δ 依赖于 ε | 通常 ε 越小，需要的 δ 也越小
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 504.6 297.42" width="504.6" height="297.42" style="max-width:504.6px"><g transform="translate(-43.4,0.2)"><line x1="62" y1="250" x2="532" y2="250" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-43.4,0.2)"><line x1="62" y1="250" x2="62" y2="30" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-43.4,0.2)"><path d="M 532 250 L 525.5 252.6 L 525.5 247.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-43.4,0.2)"><path d="M 62 30 L 64.6 36.5 L 59.4 36.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-43.4,0.2)"><text x="530" y="270" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-43.4,0.2)"><text x="71" y="26" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-43.4,0.2)"><rect x="62" y="161.17" width="470" height="49.81" fill="var(--amber)" opacity="0.1" stroke="none"/></g>
<g transform="translate(-43.4,0.2)"><rect x="227.14" y="30" width="101.62" height="220" fill="var(--teal)" opacity="0.1" stroke="none"/></g>
<g transform="translate(-43.4,0.2)"><line x1="62" y1="186.08" x2="532" y2="186.08" stroke="var(--amber)" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-43.4,0.2)"><line x1="62" y1="210.98" x2="532" y2="210.98" stroke="var(--amber)" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-43.4,0.2)"><line x1="62" y1="161.17" x2="532" y2="161.17" stroke="var(--amber)" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-43.4,0.2)"><line x1="277.95" y1="250" x2="277.95" y2="30" stroke="var(--border-strong)" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-43.4,0.2)"><line x1="227.14" y1="250" x2="227.14" y2="30" stroke="var(--teal)" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-43.4,0.2)"><line x1="328.76" y1="250" x2="328.76" y2="30" stroke="var(--teal)" stroke-width="1" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-43.4,0.2)"><path d="M 62 240.76 L 63.81 240.56 L 65.62 240.34 L 67.42 240.12 L 69.23 239.9 L 71.04 239.68 L 72.85 239.45 L 74.65 239.21 L 76.46 238.98 L 78.27 238.73 L 80.08 238.49 L 81.88 238.24 L 83.69 237.98 L 85.5 237.72 L 87.31 237.46 L 89.12 237.19 L 90.92 236.92 L 92.73 236.64 L 94.54 236.36 L 96.35 236.08 L 98.15 235.79 L 99.96 235.5 L 101.77 235.2 L 103.58 234.9 L 105.38 234.59 L 107.19 234.28 L 109 233.97 L 110.81 233.65 L 112.62 233.33 L 114.42 233 L 116.23 232.67 L 118.04 232.34 L 119.85 232 L 121.65 231.65 L 123.46 231.31 L 125.27 230.95 L 127.08 230.6 L 128.88 230.24 L 130.69 229.87 L 132.5 229.5 L 134.31 229.13 L 136.12 228.75 L 137.92 228.37 L 139.73 227.99 L 141.54 227.6 L 143.35 227.2 L 145.15 226.81 L 146.96 226.4 L 148.77 226 L 150.58 225.59 L 152.38 225.17 L 154.19 224.75 L 156 224.33 L 157.81 223.9 L 159.62 223.47 L 161.42 223.04 L 163.23 222.6 L 165.04 222.15 L 166.85 221.7 L 168.65 221.25 L 170.46 220.79 L 172.27 220.33 L 174.08 219.87 L 175.88 219.4 L 177.69 218.92 L 179.5 218.45 L 181.31 217.96 L 183.12 217.48 L 184.92 216.99 L 186.73 216.49 L 188.54 215.99 L 190.35 215.49 L 192.15 214.98 L 193.96 214.47 L 195.77 213.96 L 197.58 213.44 L 199.38 212.91 L 201.19 212.38 L 203 211.85 L 204.81 211.32 L 206.62 210.77 L 208.42 210.23 L 210.23 209.68 L 212.04 209.13 L 213.85 208.57 L 215.65 208.01 L 217.46 207.44 L 219.27 206.87 L 221.08 206.3 L 222.88 205.72 L 224.69 205.13 L 226.5 204.55 L 228.31 203.96 L 230.12 203.36 L 231.92 202.76 L 233.73 202.16 L 235.54 201.55 L 237.35 200.94 L 239.15 200.32 L 240.96 199.7 L 242.77 199.07 L 244.58 198.44 L 246.38 197.81 L 248.19 197.17 L 250 196.53 L 251.81 195.89 L 253.62 195.24 L 255.42 194.58 L 257.23 193.92 L 259.04 193.26 L 260.85 192.59 L 262.65 191.92 L 264.46 191.25 L 266.27 190.57 L 268.08 189.88 L 269.88 189.19 L 271.69 188.5 L 273.5 187.81 L 275.31 187.11 L 277.12 186.4 L 278.92 185.69 L 280.73 184.98 L 282.54 184.26 L 284.35 183.54 L 286.15 182.81 L 287.96 182.08 L 289.77 181.35 L 291.58 180.61 L 293.38 179.87 L 295.19 179.12 L 297 178.37 L 298.81 177.62 L 300.62 176.86 L 302.42 176.09 L 304.23 175.32 L 306.04 174.55 L 307.85 173.78 L 309.65 173 L 311.46 172.21 L 313.27 171.42 L 315.08 170.63 L 316.88 169.83 L 318.69 169.03 L 320.5 168.22 L 322.31 167.41 L 324.12 166.6 L 325.92 165.78 L 327.73 164.96 L 329.54 164.13 L 331.35 163.3 L 333.15 162.47 L 334.96 161.63 L 336.77 160.78 L 338.58 159.94 L 340.38 159.08 L 342.19 158.23 L 344 157.37 L 345.81 156.5 L 347.62 155.63 L 349.42 154.76 L 351.23 153.88 L 353.04 153 L 354.85 152.12 L 356.65 151.23 L 358.46 150.33 L 360.27 149.44 L 362.08 148.53 L 363.88 147.63 L 365.69 146.72 L 367.5 145.8 L 369.31 144.88 L 371.12 143.96 L 372.92 143.03 L 374.73 142.1 L 376.54 141.16 L 378.35 140.22 L 380.15 139.28 L 381.96 138.33 L 383.77 137.38 L 385.58 136.42 L 387.38 135.46 L 389.19 134.49 L 391 133.52 L 392.81 132.55 L 394.62 131.57 L 396.42 130.59 L 398.23 129.6 L 400.04 128.61 L 401.85 127.62 L 403.65 126.62 L 405.46 125.62 L 407.27 124.61 L 409.08 123.6 L 410.88 122.58 L 412.69 121.56 L 414.5 120.54 L 416.31 119.51 L 418.12 118.47 L 419.92 117.44 L 421.73 116.4 L 423.54 115.35 L 425.35 114.3 L 427.15 113.25 L 428.96 112.19 L 430.77 111.13 L 432.58 110.06 L 434.38 108.99 L 436.19 107.92 L 438 106.84 L 439.81 105.76 L 441.62 104.67 L 443.42 103.58 L 445.23 102.48 L 447.04 101.38 L 448.85 100.28 L 450.65 99.17 L 452.46 98.06 L 454.27 96.94 L 456.08 95.82 L 457.88 94.69 L 459.69 93.56 L 461.5 92.43 L 463.31 91.29 L 465.12 90.15 L 466.92 89 L 468.73 87.85 L 470.54 86.7 L 472.35 85.54 L 474.15 84.38 L 475.96 83.21 L 477.77 82.04 L 479.58 80.86 L 481.38 79.68 L 483.19 78.5 L 485 77.31 L 486.81 76.12 L 488.62 74.92 L 490.42 73.72 L 492.23 72.52 L 494.04 71.31 L 495.85 70.09 L 497.65 68.88 L 499.46 67.65 L 501.27 66.43 L 503.08 65.2 L 504.88 63.96 L 506.69 62.73 L 508.5 61.48 L 510.31 60.24 L 512.12 58.98 L 513.92 57.73 L 515.73 56.47 L 517.54 55.21 L 519.35 53.94 L 521.15 52.67 L 522.96 51.39 L 524.77 50.11 L 526.58 48.82 L 528.38 47.53 L 530.19 46.24 L 532 44.94" fill="none" stroke="var(--accent)" stroke-width="2.3" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-43.4,0.2)"><circle cx="277.95" cy="186.08" r="3.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-43.4,0.2)"><text x="333.76" y="250" font-size="12" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">δ</text></g>
<g transform="translate(-43.4,0.2)"><text x="222.14" y="250" font-size="12" fill="var(--teal)" stroke="none" text-anchor="end" font-weight="600">δ</text></g>
<g transform="translate(-43.4,0.2)"><text x="416.97" y="165.17" font-size="12" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">+ε</text></g>
<g transform="translate(-43.4,0.2)"><text x="416.97" y="226.98" font-size="12" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">−ε</text></g>
<g transform="translate(-43.4,0.2)"><text x="285.95" y="202.08" font-size="11" fill="var(--accent)" stroke="none" text-anchor="start">A=f(x₀)</text></g>
<g transform="translate(-43.4,0.2)"><text x="300" y="278" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">给定 ε 的水平带，总能找到一个 δ 竖带，使带内的曲线全部落在水平带里</text></g></svg>
```

```math
label: ε-δ 定义
\lim_{x\to x_0}f(x)=A\quad\Longleftrightarrow\quad \forall\varepsilon>0,\ \exists\delta>0,\ 0<|x-x_0|<\delta\Rightarrow|f(x)-A|<\varepsilon
```

```example
title: 证明 $\lim\limits_{x\to2}(3x+1)=7$
step: 任给 $\varepsilon>0$
step: $|(3x+1)-7|=3|x-2|$
step: 要使 $3|x-2|<\varepsilon$，只需 $|x-2|<\varepsilon/3$
step: 取 $\delta=\varepsilon/3$
answer: 当 $0<|x-2|<\delta$ 时 $|f(x)-7|<\varepsilon$，极限成立
```

## 三、常见误区

> [!CAUTION] ε 不能依赖于某个特定的 x
> 证明中要先固定 ε，再找对所有满足条件的 x 都成立的 δ。如果 δ 里还留着 x，证明就是无效的。

```math
label: 有界与收敛的区别
\text{收敛}\Rightarrow\text{有界},\qquad \text{有界}\nRightarrow\text{收敛}\quad(\text{如 }a_n=(-1)^n)
```

## 四、ε 论证的写作模板

严格证明极限不是「感觉它趋于」，而是**给定 ε 造出 δ**。写作模板固定：

```defs
开头 | 任取 | 「任给 $\varepsilon>0$」
构造 | 找 δ | 「取 $\delta=\min\{1,\varepsilon/3\}$」——先给答案，再验算
验证 | 代入放缩 | 「当 $0<|x-x_0|<\delta$ 时，$|f(x)-A|\le 3|x-x_0|<\varepsilon$」
收尾 | 结论 | 「故 $\lim f(x)=A$」
```

放缩常用的三条不等式：

```math
|\sin x|\le|x|,\qquad \big||a|-|b|\big|\le|a-b|,\qquad
|a_1+\cdots+a_n|\le|a_1|+\cdots+|a_n|
```

```example
title: 证明 $\lim\limits_{x\to2}(3x-1)=5$
step: 任给 $\varepsilon>0$，要 $|3x-1-5|=3|x-2|<\varepsilon$
step: 只需 $|x-2|<\varepsilon/3$
step: 取 $\delta=\varepsilon/3>0$
answer: 当 $0<|x-2|<\delta$ 时 $|f(x)-5|<\varepsilon$，故极限为 5
```

- $\delta$ 依赖 $\varepsilon$，但**不能**依赖 $x$。
- 出现 $\min\{1,\dots\}$ 是为了把 $|x-x_0|$ 限制在有界范围里，方便放缩。

**模板走一遍完整的例子。** 证明 $\lim\limits_{x\to 2}(3x-1)=5$：

```example
title: 一个线性函数的 ε-δ 证明
step: 先写出目标：$|f(x)-A|=|3x-1-5|=|3x-6|=3|x-2|$
step: 要让它小于 $\varepsilon$，只需 $|x-2|<\dfrac{\varepsilon}{3}$
step: 于是取 $\delta=\dfrac{\varepsilon}{3}$（这一步叫「反解」，是草稿，不是证明）
step: 正式写：任给 $\varepsilon>0$，取 $\delta=\varepsilon/3$，当 $0<|x-2|<\delta$ 时，$|f(x)-5|=3|x-2|<3\delta=\varepsilon$
answer: 证毕。草稿里从 ε 倒推 δ，正式稿里从 δ 正推 ε
```

**非线性的要多一步「先限制范围」。** 证 $\lim\limits_{x\to2}x^2=4$：

$$|x^2-4|=|x-2|\,|x+2|$$

$|x+2|$ 是个变量，不能直接当常数。做法是**先把 $\delta$ 限制在 1 以内**：若 $|x-2|<1$，则 $1<x<3$，于是 $|x+2|<5$，从而

$$|x^2-4|<5|x-2|$$

最后取 $\delta=\min\left\lbrace 1,\ \dfrac{\varepsilon}{5}\right\rbrace$ 即可。

**那个 $\min$ 是 ε-δ 证明的标志性动作**：一个条件管住系数，一个条件管住精度，两个都要满足就取最小。看到 $\min$ 出现，说明作者先做了范围限制——**这是读别人证明时的一个有用线索**。

## 五、自测清单

- [ ] 能按「任取 ε → 构造 δ → 验证 → 结论」四步写出一个 ε-δ 证明
- [ ] 能解释为什么 δ 允许依赖 ε、但不允许依赖 x
- [ ] 能说明 $\min\{1,\varepsilon/3\}$ 里那个 1 的作用

```quiz
choice | 在 ε-N 定义中，N 通常依赖于什么 | 只依赖于数列 ;; 依赖于 ε ;; 依赖于 n ;; 不依赖任何量 | B | 给定 ε 后才确定 N。
blank | 函数极限的 ε-δ 定义中，$0<\|x-x_0\|$ 的作用是 | 排除 x=x0 本身 ;; 去心 | 极限只看附近，不看该点。
self | 用 ε-N 语言写出 $\lim_{n\to\infty}a_n=L$ | 对任意 $\varepsilon>0$，存在 N，使 $n>N$ 时 $\|a_n-L\|<\varepsilon$ | 注意量词顺序：先 ε 后 N。
```
