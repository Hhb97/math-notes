---
level: 进阶
summary: 把一段文字描述变成可计算的数学问题：五步建模流程、三种常见模型、以及怎么检验模型没跑偏。
tags: [数学建模, 建模流程, 假设, 检验]
---

# 数学建模：从问题到方程

> [!ABSTRACT]
> - 建模不是「套公式」，而是**做假设、定变量、写关系、解、验**这一整套动作。
> - 好的假设必须写出来，并且能被检验；藏在脑子里的假设是最大的风险。
> - 模型的价值不在精确，而在能解释现象、能预测趋势。

## 一、五步流程

```defs
第一步 | 明确问题 | 要回答什么？输出是一个数、一条曲线还是一个决策？
第二步 | 做假设 | 忽略什么、近似什么——每条假设都要能说出理由
第三步 | 定变量与单位 | 变量含义写清，单位统一（米/秒，不是米/分钟）
第四步 | 建立关系 | 用守恒律、几何关系、经验规律写出方程
第五步 | 求解与检验 | 解出来，再问「这个结果合理吗」
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 551.86 330.27" width="551.86" height="330.27" style="max-width:551.86px"><g transform="translate(-24.07,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">建模是个闭环，不是一条直线</text></g>
<g transform="translate(-24.07,7.05)"><line x1="352.83" y1="74.95" x2="429.94" y2="120.74" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24.07,7.05)"><path d="M 435.1 123.8 L 427.2 122.56 L 430.23 117.46 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24.07,7.05)"><line x1="456.73" y1="154.02" x2="448.22" y2="211.88" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24.07,7.05)"><path d="M 447.35 217.82 L 445.49 210.04 L 451.37 210.9 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24.07,7.05)"><line x1="360.15" y1="239.41" x2="245.85" y2="239.41" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24.07,7.05)"><path d="M 239.85 239.41 L 247.28 236.44 L 247.28 242.37 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24.07,7.05)"><line x1="152.65" y1="217.82" x2="144.15" y2="159.96" stroke="var(--muted)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24.07,7.05)"><path d="M 143.27 154.02 L 147.29 160.94 L 141.42 161.8 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-24.07,7.05)"><line x1="164.9" y1="123.8" x2="242.01" y2="78.01" stroke="var(--amber)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-24.07,7.05)"><path d="M 247.17 74.95 L 242.3 81.29 L 239.27 76.19 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-24.07,7.05)"><rect x="228" y="44.32" width="144" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24.07,7.05)"><text x="300" y="63.32" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">① 提出问题</text></g>
<g transform="translate(-24.07,7.05)"><text x="300" y="80.32" font-size="9.5" fill="var(--muted)" stroke="none" text-anchor="middle">把现实问题说成数学问题</text></g>
<g transform="translate(-24.07,7.05)"><rect x="415.93" y="110.43" width="144" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24.07,7.05)"><text x="487.93" y="129.43" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">② 做假设</text></g>
<g transform="translate(-24.07,7.05)"><text x="487.93" y="146.43" font-size="9.5" fill="var(--muted)" stroke="none" text-anchor="middle">明确忽略了什么</text></g>
<g transform="translate(-24.07,7.05)"><rect x="344.15" y="217.41" width="144" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-24.07,7.05)"><text x="416.15" y="236.41" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">③ 建立模型</text></g>
<g transform="translate(-24.07,7.05)"><text x="416.15" y="253.41" font-size="9.5" fill="var(--muted)" stroke="none" text-anchor="middle">写出方程或算法</text></g>
<g transform="translate(-24.07,7.05)"><rect x="111.85" y="217.41" width="144" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-24.07,7.05)"><text x="183.85" y="236.41" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="middle" font-weight="600">④ 求解</text></g>
<g transform="translate(-24.07,7.05)"><text x="183.85" y="253.41" font-size="9.5" fill="var(--muted)" stroke="none" text-anchor="middle">解析解或数值解</text></g>
<g transform="translate(-24.07,7.05)"><rect x="40.07" y="110.43" width="144" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-24.07,7.05)"><text x="112.07" y="129.43" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">⑤ 检验</text></g>
<g transform="translate(-24.07,7.05)"><text x="112.07" y="146.43" font-size="9.5" fill="var(--muted)" stroke="none" text-anchor="middle">和数据对，不对就回到 ②</text></g>
<g transform="translate(-24.07,7.05)"><text x="300" y="282" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">⑤ 到 ② 那条回边才是建模的核心——第一版模型几乎一定不对</text></g>
<g transform="translate(-24.07,7.05)"><text x="300" y="304" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">报告里最该写的不是"模型多精巧"，而是"假设是什么、什么时候失效"</text></g></svg>
```

```math
label: 一个最小例子：冷却模型
\frac{dT}{dt}=-k(T-T_{\text{env}}),\qquad T(0)=T_0
\ \Longrightarrow\ T(t)=T_{\text{env}}+(T_0-T_{\text{env}})e^{-kt}
```

这条式子来自「牛顿冷却定律」：散热速率与温差成正比。它的假设是「环境温度恒定、物体内部温度均匀」——真实情况下这两条都可能不成立，所以模型只在特定范围内可信。

> [!TIP] 假设写下来才能被质疑
> 写成「假设 1：忽略空气阻力」的模型，别人能判断适用范围；只在心里假设，模型错了也找不到原因。

- 变量越少越好，但**不能少到解释不了现象**。
- 每个参数都要有物理意义，否则解出来也不知道怎么用。

## 二、三种常见模型骨架

| 类型 | 数学形式 | 典型场景 | 解法 |
| --- | --- | --- | --- |
| 守恒型 | 变化率 = 流入 − 流出 | 人口、库存、污染物 | 微分方程 |
| 优化型 | $\max/\min f$，受约束 $g\le0$ | 成本、排班、装箱 | 拉格朗日、线性规划 |
| 统计型 | $y=f(x)+\varepsilon$ | 预测、拟合、分类 | 最小二乘、回归 |

```math
label: 优化模型的标准写法
\min_{\mathbf{x}}\ f(\mathbf{x})\quad\text{s.t.}\quad g_i(\mathbf{x})\le0,\ h_j(\mathbf{x})=0
```

写成这个标准形式之后，「目标」「约束」一目了然，也方便判断该用哪种算法。

```example
title: 从文字到方程：混合问题
step: 问题：A 溶液含盐 10%，B 含盐 30%，要配 100 kg 含盐 18% 的溶液
step: 设取 A 为 $x$ kg，则 B 为 $100-x$ kg
step: 盐量守恒：$0.1x+0.3(100-x)=18$
step: 解得 $x=60$
answer: A 取 60 kg，B 取 40 kg
```

## 三、检验：模型有没有跑偏

```defs
量纲检验 | 等式两边单位必须一致 | 最快的第一道关
极端检验 | 让参数取 0 或无穷，看结果是否符合直觉 | 常能发现符号错误
极限检验 | 与已知特例对比（如 $k\to0$ 时应退化为无冷却） | 验证模型的自洽性
灵敏度 | 参数变 10%，结果变多少 | 判断模型是否稳健
```

> [!CAUTION] 拟合好不等于模型对
> 参数够多，任何数据都能拟合得很漂亮。要看的是**预测新数据**的能力，以及参数是否有物理意义。

- 结果出现负的人口、超过光速的速度，说明假设或定义域出了问题。
- 灵敏度太高意味着结论不可靠，需要更精确的参数。

## 四、从模型到结论

建模报告的标准结构：

1. 问题重述（一句话）；
2. 假设与符号表；
3. 模型建立（方程 + 推导）；
4. 求解（解析或数值）；
5. 结果分析与检验（含灵敏度）；
6. 局限与改进方向。

> [!TIP] 结论要能回到原问题
> 「$k=0.05$」不是结论，「约 14 分钟后温度降到 40 度」才是。永远把数学结果翻译回现实语言。

**用一个具体模型走完五步，顺便看假设在哪儿失效。**

```example
title: 传染病的 SIR 模型
step: ① 问题：一场流行病会感染多少人、峰值在什么时候
step: ② 假设：人群均匀混合、总人数不变、康复后免疫、感染率恒定
step: ③ 模型：$S'=-\beta SI/N$，$I'=\beta SI/N-\gamma I$，$R'=\gamma I$
step: ④ 求解：数值积分。关键量 $R_0=\beta/\gamma$，$R_0>1$ 才会爆发
step: ⑤ 检验：代入实际数据，若峰值时间对不上，回到 ② 改假设
answer: $R_0=2.5,\ \gamma=1/10$ 天时，峰值约在第 40 天，最终感染约 89% 的人
```

**第 ② 步的每条假设都对应一条失效场景：**

| 假设 | 现实中什么时候不成立 | 怎么改 |
| --- | --- | --- |
| 人群均匀混合 | 有社区结构、有通勤网络 | 改成网络上的模型 |
| 感染率恒定 | 戴口罩、封控、季节变化 | $\beta$ 改成时变函数 |
| 康复即免疫 | 免疫会衰减 | 改成 SIRS |
| 总人数不变 | 考虑出生死亡、人口流动 | 加上人口项 |

**所以「模型错了」通常不是公式写错，而是某条假设在当前场景下不成立。** 调试模型的第一步永远是回去看假设表，而不是调参数。

**检验要看的不只是拟合得好不好：**

```text
① 量纲对不对        —— 等式两边单位必须一致
② 极端情形对不对    —— β=0 时应该完全不传播，I 恒定
③ 守恒量对不对      —— S+I+R 应该恒等于 N
④ 和数据对不对      —— 最后才看这一条
```

**前三条不需要任何数据就能查**，而且能抓住绝大多数建模错误。**很多人直接跳到第 ④ 条，结果拿一个量纲都不对的模型去拟合数据，调参调到天亮。**

## 五、自测清单

- [ ] 能完整说出建模五步，并指出哪一步是闭环的关键
- [ ] 能举出 SIR 模型里一条假设及它失效的场景
- [ ] 能说出三条不依赖数据就能做的模型检验

```quiz
choice | 建模流程中「做假设」的直接目的是 | 把现实问题简化为可计算的数学问题 ;; 让结果更精确 ;; 增加模型复杂度 ;; 减少计算量 | A | 假设的作用是剔除次要因素，使问题在数学上可处理。
blank | 检验模型时，等式两边单位必须一致，这称为 | 量纲检验 ;; 量纲分析 | 量纲一致性是最快的错误筛查手段。 | 看单位。
self | 举一个「假设不成立导致模型失效」的例子并说明如何修正 | 例如用指数增长预测人口，假设资源无限；资源有限时应改为逻辑斯蒂模型 $\frac{dN}{dt}=rN(1-N/K)$，增长会饱和。 | 想想指数增长的隐含前提。
```
