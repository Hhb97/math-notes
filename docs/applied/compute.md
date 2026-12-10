---
level: 核心
summary: 用 Python 把公式跑起来：sympy 验算、numpy 画图、以及三个最值得自动化的检查。
tags: [Python, sympy, numpy, 验算, 工具]
---

# 用 Python 验算数学

> [!ABSTRACT]
> - 学数学最大的浪费是「算错了还不知道」。符号计算能一秒验算导数和积分。
> - `sympy` 管精确推导，`numpy` 管数值与画图，两者分工明确。
> - 值得自动化的只有三件事：求导积分、解方程、画图看形状。

## 一、符号计算：验算你的手算

```defs
sympy | 符号计算库 | 保留精确表达式，如 $\sqrt2$、$\pi$
symbols | 声明变量 | 一切符号运算的起点
simplify | 化简表达式 | 检查两个式子是否相等
solve | 解方程（组） | 给出精确解
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 535.08 310.27" width="535.08" height="310.27" style="max-width:535.08px"><g transform="translate(-30.92,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">浮点数在数轴上不是均匀分布的</text></g>
<g transform="translate(-30.92,7.05)"><line x1="50" y1="86" x2="550" y2="86" stroke="var(--border-strong)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><path d="M 550 86 L 543.5 88.6 L 543.5 83.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-30.92,7.05)"><line x1="50" y1="79" x2="50" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="50" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0</text></g>
<g transform="translate(-30.92,7.05)"><line x1="110" y1="79" x2="110" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="110" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">1</text></g>
<g transform="translate(-30.92,7.05)"><line x1="170" y1="79" x2="170" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="170" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">2</text></g>
<g transform="translate(-30.92,7.05)"><line x1="230" y1="79" x2="230" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="230" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">4</text></g>
<g transform="translate(-30.92,7.05)"><line x1="290" y1="79" x2="290" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="290" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">8</text></g>
<g transform="translate(-30.92,7.05)"><line x1="350" y1="79" x2="350" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="350" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">16</text></g>
<g transform="translate(-30.92,7.05)"><line x1="410" y1="79" x2="410" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="410" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">32</text></g>
<g transform="translate(-30.92,7.05)"><line x1="470" y1="79" x2="470" y2="93" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="470" y="110" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">64</text></g>
<g transform="translate(-30.92,7.05)"><line x1="117.5" y1="82" x2="117.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="125" y1="82" x2="125" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="132.5" y1="82" x2="132.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="140" y1="82" x2="140" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="147.5" y1="82" x2="147.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="155" y1="82" x2="155" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="162.5" y1="82" x2="162.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="177.5" y1="82" x2="177.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="185" y1="82" x2="185" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="192.5" y1="82" x2="192.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="200" y1="82" x2="200" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="207.5" y1="82" x2="207.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="215" y1="82" x2="215" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="222.5" y1="82" x2="222.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="237.5" y1="82" x2="237.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="245" y1="82" x2="245" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="252.5" y1="82" x2="252.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="260" y1="82" x2="260" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="267.5" y1="82" x2="267.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="275" y1="82" x2="275" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="282.5" y1="82" x2="282.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="297.5" y1="82" x2="297.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="305" y1="82" x2="305" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="312.5" y1="82" x2="312.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="320" y1="82" x2="320" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="327.5" y1="82" x2="327.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="335" y1="82" x2="335" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="342.5" y1="82" x2="342.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="357.5" y1="82" x2="357.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="365" y1="82" x2="365" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="372.5" y1="82" x2="372.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="380" y1="82" x2="380" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="387.5" y1="82" x2="387.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="395" y1="82" x2="395" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="402.5" y1="82" x2="402.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="417.5" y1="82" x2="417.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="425" y1="82" x2="425" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="432.5" y1="82" x2="432.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="440" y1="82" x2="440" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="447.5" y1="82" x2="447.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="455" y1="82" x2="455" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><line x1="462.5" y1="82" x2="462.5" y2="90" stroke="var(--accent)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-30.92,7.05)"><text x="140" y="64" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">这一段 8 个可表示的数</text></g>
<g transform="translate(-30.92,7.05)"><text x="470" y="64" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">这一段也是 8 个</text></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="128" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">每个二进制指数区间里数量相同，所以越往右越稀疏</text></g>
<g transform="translate(-30.92,7.05)"><rect x="70" y="150" width="460" height="108" rx="9" fill="none" stroke="var(--border)" stroke-width="1.5"/></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="174" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">直接后果</text></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="198" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">0.1 + 0.2 ≠ 0.3，因为 0.1 和 0.2 都不能精确表示</text></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="220" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">大数加小数会把小数整个吃掉：1e16 + 1 == 1e16</text></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="242" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">浮点加法不满足结合律，求和次序会改变结果</text></g>
<g transform="translate(-30.92,7.05)"><text x="300" y="284" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">所以判等要用容差，求和要从小到大加（或用 Kahan 补偿）</text></g></svg>
```

```math
label: 验算的本质是「换一种方式算同一件事」
\int x^2\sin x\,dx \quad\Longleftrightarrow\quad
\frac{d}{dx}\Big[-x^2\cos x+2x\sin x+2\cos x\Big]=x^2\sin x
```

用手算求积分，用求导验证；手算求导，用积分验证。这是最省力的自检闭环。

```example
title: 三个最常用的验算动作
step: 验算积分：对结果求导，看是否回到被积函数
step: 验算特征值：`A.eigenvals()` 与手算的 $\operatorname{tr},\det$ 对照
step: 验算极限：`limit(f, x, 0)` 与洛必达手算结果比对
answer: 三处一致，基本可以相信手算没错
```

> [!TIP] 验算不是抄答案
> 先用笔算完，再跑代码对照。直接看代码输出会让「手感」退化，考试时写不出来。

- 符号解可能很长，用 `simplify` 或 `factor` 再比对。
- 分段函数、绝对值要用 `Piecewise` / `Abs` 明确表达。

## 二、数值与画图：看清形状

```defs
numpy | 数组与向量化运算 | 批量求值，比循环快几十倍
matplotlib | 画图 | 一眼看出单调性、极值、渐近线
linspace | 生成等距采样点 | 画曲线的标准起点
```

```math
label: 画图能发现的四类问题
\text{符号错（图上下颠倒）};\quad
\text{定义域漏（曲线突然断）};\quad
\text{极值点位置错};\quad
\text{渐近线没考虑}
```

手算出一个「最小值在 $x=3$」，画图一看曲线在 $x=3$ 还在下降——立刻知道错了。图形是最快的错误探测器。

> [!CAUTION] 采样太稀会骗人
> $y=\sin(1/x)$ 在 $x\to0$ 附近振荡无穷次，用 100 个点画出来可能是一条平滑曲线。看到「太光滑」的图，加大采样密度再确认。

## 三、三个值得自动化的检查

| 检查 | 工具 | 抓到什么错 |
| --- | --- | --- |
| 求导 / 积分互为逆运算 | `sympy.diff` / `integrate` | 计算错误、漏常数 |
| 代入特值 | `subs` | 化简错误、符号错误 |
| 画图 | `matplotlib` | 形状错误、定义域遗漏 |

```example
title: 用特值检验恒等式
step: 猜出 $\dfrac{1}{x^2-1}=\dfrac{1}{2}\left(\dfrac{1}{x-1}-\dfrac{1}{x+1}\right)$
step: 取 $x=2$：左边 $1/3$，右边 $\frac12(1-1/3)=1/3$
step: 再取 $x=3$：左边 $1/8$，右边 $\frac12(1/2-1/4)=1/8$
answer: 两次特值都成立，再用 `simplify` 确认
```

> [!TIP] 特值优先
> 手边没有电脑时，取 $x=2,3$ 代进去验算，能抓住绝大多数符号和系数错误——这是考场也能用的技巧。

## 四、别让工具代替理解

- 工具能给答案，但给不了「为什么这样做」。
- 遇到符号解很长，说明手算路径可能可以优化（先化简再积）。
- 数值结果要检查量级：算出人口是 $10^{12}$ 就该怀疑模型。

> [!TIP] 推荐的最小工作流
> 笔算 → 特值自查 → `sympy` 验算 → 画图看形状。四步走完，错误率会明显下降。

**三个工具各自擅长什么，用一道题对照着看。**

```example
title: 算 ∫₀¹ e^{-x²} dx 的三种做法
step: 【手算】没有初等原函数，只能展开级数：$1-\dfrac{1}{3}+\dfrac{1}{10}-\dfrac{1}{42}+\cdots\approx 0.7468$
step: 【SymPy】`sp.integrate(sp.exp(-x**2),(x,0,1))` 给出 $\dfrac{\sqrt\pi}{2}\operatorname{erf}(1)$，是**精确表达式**
step: 【SciPy】`quad(lambda x: np.exp(-x**2), 0, 1)` 给出 $0.7468241328$ 和误差估计 $8.3\times10^{-15}$
answer: 三者分工：手算理解结构，符号算给闭式，数值算给可信的小数
```

| 工具 | 给什么 | 什么时候必须用 |
| --- | --- | --- |
| 符号计算（SymPy / Mathematica） | 闭式表达式 | 要做进一步推导、要看参数依赖 |
| **数值计算（NumPy / SciPy）** | **带误差估计的数** | 没有闭式，或只要一个数 |
| 画图 | 形状和趋势 | 验算、找反例、判断单调凹凸 |

**第三行最被低估。** 画一张图能在十秒内发现符号推导里的错误：

```text
算出一个"概率"，画出来发现有一段是负的      → 推导错了
算出一个"单调函数"，画出来中间有拐点        → 条件漏了
算出一个"收敛级数"，部分和画出来在涨         → 判敛错了
```

**三条自检，每条都不用重新推导。**

**但工具不能替代判断。** 两个常见的翻车：

```text
数值积分遇到奇点：quad 对 ∫₀¹ 1/√x dx 需要显式告知端点奇异，否则结果不可靠
符号化简爆炸：    SymPy 对复杂表达式可能卡住，或给出一个比原式更长的"化简"结果
```

**所以正确的顺序是：先手算判断结构（有没有奇点、大概多大），再用工具算数。** 反过来做，工具给出错误答案时你没有任何察觉的依据。

## 五、自测清单

- [ ] 能说出浮点数为什么不满足结合律，并举一个例子
- [ ] 能解释什么时候该用符号计算、什么时候该用数值计算
- [ ] 能说出三条不需要重新推导就能自检的办法

```quiz
choice | 想确认不定积分算得对不对，最快的办法是 | 对结果求导，看是否等于被积函数 ;; 再积一次 ;; 求定积分 ;; 画图 | A | 积分与求导互逆，求导验证最直接。
blank | 画函数图像时若不指定采样点数，曲线可能因为采样过稀而失真，这种误差称为 | 采样误差 ;; 离散化误差 | 本质是离散化带来的近似误差。 | 与数值积分里的截断误差同源。
self | 说明「先笔算再验算」比「直接看代码输出」好在哪里 | 笔算训练手感与推理能力，考试与面试无法调用工具；先算后验还能定位错在哪一步，直接看答案则学不到过程。 | 想想学习目标。
```
