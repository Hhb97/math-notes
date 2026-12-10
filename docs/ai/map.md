---
level: 进阶
summary: 一张对照表加一套五步读法：把论文里的符号、模块、损失逐条对回四门数学课。
tags: [论文阅读, 符号表, 数学地图, 模块对照, LayerNorm]
---

# AI 数学地图：怎么读一篇论文

> [!ABSTRACT]
> - 论文里的数学看起来吓人，但九成只用到四件事：矩阵乘、按维标准化、softmax、求导。
> - 读式子先读**形状**，再读**谁是参数、谁是被算出来的**，最后才看它想优化什么。
> - 一张对照表放在手边：看到模块名就知道该回哪一篇补。

## 一、符号表：先把字母认全

| 符号 | 怎么读 | 在这里通常指什么 |
| --- | --- | --- |
| $\mathbb{R}^{n\times d}$ | $n$ 行 $d$ 列实矩阵 | 行常是样本或 token，列是特征 |
| $\top$ | 转置 | $W^{\top}x$ 与 $x^{\top}W$ 是同一件事的两种写法 |
| $\odot$ | 逐元素相乘 | 不是矩阵乘，两边形状必须相同 |
| $\nabla_\theta L$ | 损失对参数的梯度 | 形状与 $\theta$ 完全相同 |
| $\mathbb{E}$ | 期望 | 带下标时表示对哪个变量求期望 |
| $\lVert x\rVert_2$ | 欧氏范数 | 平方和开根，常省略下标 2 |
| $\arg\min$ | 使后面式子最小的自变量 | 返回的是参数，不是最小值 |
| $\sigma(\cdot)$ | sigmoid 或标准差 | **同一个字母两种意思**，只能看上下文 |

> [!TIP] 遇到不认识的符号，先问三件事
> 它是标量、向量还是矩阵？它是固定的还是可学的？它在哪一步被算出来？答完这三个问题，式子就懂一半了。

## 二、模块对照表

| 论文里的模块 | 数学本质 | 回哪一篇 |
| --- | --- | --- |
| Embedding 层 | 查表：取表示矩阵的一行 | [向量与相似度](#/ai/vector) |
| 全连接 / MLP | 仿射变换加逐元素非线性 | [数学在 AI 里用在哪](#/ai/bridge) |
| 注意力 | 相似度矩阵乘值矩阵 | [注意力里的数学](#/ai/attention) |
| LayerNorm | 按特征维减均值、除标准差，再仿射 | 本篇第四节 |
| 损失函数 | 负对数似然 / 交叉熵 | [概率视角](#/ai/probability) |
| 优化器 | 一阶方法加自适应步长 | [梯度下降](#/ai/gradient) |
| 采样与解码 | 带温度的 softmax 加截断 | [采样与生成](#/ai/sampling) |
| 评估指标 | 比例的估计与置信区间 | [泛化与评估](#/ai/eval) |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 454.75 326.27" width="454.75" height="326.27" style="max-width:454.75px"><g transform="translate(-28,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">论文里卡住的地方，通常只有四类</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="46" width="188" height="46" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="138" y="72.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到 ‖·‖、cos、内积</text></g>
<g transform="translate(-28,7.05)"><line x1="236" y1="69" x2="258.75" y2="69" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 264 69 L 257.5 71.6 L 257.5 66.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="274" y="65" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">向量与相似度</text></g>
<g transform="translate(-28,7.05)"><text x="274" y="83" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="start">需要的基础：范数、投影、夹角</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="104" width="188" height="46" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="138" y="130.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到 ∇、∂L/∂θ、链式</text></g>
<g transform="translate(-28,7.05)"><line x1="236" y1="127" x2="258.75" y2="127" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 264 127 L 257.5 129.6 L 257.5 124.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="274" y="123" font-size="11.5" fill="var(--teal)" stroke="none" text-anchor="start" font-weight="600">梯度与反向传播</text></g>
<g transform="translate(-28,7.05)"><text x="274" y="141" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="start">需要的基础：偏导、链式法则</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="162" width="188" height="46" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="138" y="188.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到 log p、KL、CE</text></g>
<g transform="translate(-28,7.05)"><line x1="236" y1="185" x2="258.75" y2="185" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 264 185 L 257.5 187.6 L 257.5 182.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="274" y="181" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">极大似然与交叉熵</text></g>
<g transform="translate(-28,7.05)"><text x="274" y="199" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="start">需要的基础：对数、期望、凸性</text></g>
<g transform="translate(-28,7.05)"><rect x="44" y="220" width="188" height="46" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-28,7.05)"><text x="138" y="246.85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">看到 softmax、采样、温度</text></g>
<g transform="translate(-28,7.05)"><line x1="236" y1="243" x2="258.75" y2="243" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-28,7.05)"><path d="M 264 243 L 257.5 245.6 L 257.5 240.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-28,7.05)"><text x="274" y="239" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">概率分布与采样</text></g>
<g transform="translate(-28,7.05)"><text x="274" y="257" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="start">需要的基础：分布、归一化、方差</text></g>
<g transform="translate(-28,7.05)"><text x="300" y="300" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">读论文卡住时先判是哪一类，再回来补那一节，比从头重学快得多</text></g></svg>
```

```math
label: LayerNorm 只有三步
\operatorname{LN}(x)=\gamma\odot\frac{x-\mu}{\sqrt{\sigma^{2}+\epsilon}}+\beta,\qquad
\mu=\frac1d\sum_{i=1}^{d}x_i
```

## 三、五步读法

```defs
第一步：读形状 | 每个符号是几维的，乘起来合法吗 | 形状不对，理解一定错
第二步：分固定与可学 | 哪些是参数，哪些由数据算出 | 决定「训练在动什么」
第三步：找损失 | 整篇在最小化哪个量 | 一切方法的终点
第四步：找近似 | 哪里用了近似，在什么条件下成立 | 决定方法的适用范围
第五步：造小例子 | 取 $d=2$、$n=2$ 手算一遍 | 唯一的验收标准
```

这五步的顺序不能换。跳过形状直接看语义，最常见的后果是把「按行 softmax」看成「按列」。

```example
title: 用五步读懂 LayerNorm
step: ① 形状：$x\in\mathbb{R}^{d}$，$\mu,\sigma$ 是标量，$\gamma,\beta\in\mathbb{R}^{d}$
step: ② 固定与可学：$\gamma,\beta$ 是参数；$\mu,\sigma$ 由当前输入当场算出，不是参数
step: ③ 目标：让每层输入的尺度稳定，后续线性层不必反复适应不同量级
step: ④ 近似：$\epsilon$ 只是防除零的数值保护，不是数学必需
step: ⑤ 小例子：$x=(1,3)$，$\mu=2$，$\sigma=1$，归一化得 $(-1,1)$
answer: 一个乍看复杂的式子，拆开只有「减均值、除标准差、再仿射」三件事
```

## 四、深化：读不下去的三个真实原因

```defs
符号重载 | 同一字母在不同论文里意思不同 | $\sigma$ 既可能是 sigmoid 也可能是标准差
维度省略 | 默认 batch 维不写 | 矩阵乘的顺序只能靠约定补
隐式求和 | 爱因斯坦约定，重复下标即求和 | $W_{ij}x_j$ 其实是 $\sum_j$
记号漂移 | $\log$ 底数、$\lVert\cdot\rVert$ 的下标常被省略 | 深度学习里 $\log$ 默认自然对数
```

三条对策：

1. **自己补全维度**。在纸上写出每个张量的形状，标注 batch 维。这一步能查出八成「读不懂」。
2. **先信后验**。第一遍不要质疑推导，先接受结论、跑通一个小例子；第二遍再回头抠条件。
3. **对照实现**。同一个模块，论文的式子和代码往往差一个转置或一个 $\epsilon$，以代码为准去理解式子。

> [!CAUTION] 别在符号上耗太久
> 论文的核心贡献通常在「结构 + 损失」，不在记号。卡住超过二十分钟，先跳过去看实验和伪代码，回头再补。

**把读论文的流程落到一篇具体的论文上。**

```example
title: 读 Transformer 原论文时的数学卡点
step: 卡点一：$\text{Attention}(Q,K,V)=\text{softmax}\left(\dfrac{QK^{\mathsf T}}{\sqrt{d_k}}\right)V$
step: 　 需要：矩阵乘法的形状推演。$Q$ 是 $n\times d_k$，$K^{\mathsf T}$ 是 $d_k\times n$，积是 $n\times n$
step: 卡点二：为什么除 $\sqrt{d_k}$ —— 需要：方差的性质（独立和的方差相加）
step: 卡点三：位置编码用 $\sin/\cos$ —— 需要：三角恒等式，相对位置可由线性变换得到
step: 卡点四：层归一化 —— 需要：均值方差的定义，以及为什么要重新缩放
answer: 四个卡点分别落在线代、概率、三角、统计——都是本站覆盖的内容
```

**「形状推演」是读论文最高频的技能**，而且最容易练：

```text
看到任何一个公式，先把每个符号的形状标出来
形状对不上，说明理解错了（或者论文写错了，这也常有）
形状对上了，至少保证你读的是对的式子
```

**读论文的三遍法：**

| 遍数 | 读什么 | 目标 |
| --- | --- | --- |
| 第一遍 | 标题、摘要、图表、结论 | 判断值不值得细读，5 分钟 |
| 第二遍 | 正文，跳过证明细节 | 搞清方法和动机，1 小时 |
| 第三遍 | 逐式推导，必要时重现 | 真正掌握，可能要一天 |

**绝大多数论文只需要第一遍**；真正要用的那几篇才值得第三遍。**一上来就逐式推导，是读论文效率低的主要原因。**

**卡住时的优先级：**

```text
① 先看能不能跳过 —— 很多细节不影响理解主线
② 跳不过就查这个符号的定义，常常只是记号不熟
③ 还是不懂再回来补那一节数学
```

**顺序反过来（一卡住就去补数学）会把时间全花在支线上。**

## 五、自测清单

- [ ] 看到 $\mathbb{R}^{n\times d}$ 能立刻说出两维各代表什么
- [ ] 能判断一个符号是参数还是当场算出来的量
- [ ] 能独立把 LayerNorm 拆成三步并手算一个二维例子
- [ ] 知道符号重载与维度省略是读论文的主要障碍
- [ ] 能在本板块里找到任一模块对应的数学篇章

```quiz
choice | 读一个陌生式子时第一步应该看 | 它的物理意义 ;; 每个符号的形状 ;; 作者的动机 ;; 实验结果 | B | 形状不对，后面全错。
choice | LayerNorm 里的 $\mu$ 与 $\sigma$ 属于 | 可学习参数 ;; 由当前输入算出的统计量 ;; 超参数 ;; 常数 | B | 它们是每个样本当场算出来的。
blank | 本板块讲注意力机制的篇章路径是 ai 目录下的哪一篇（填英文单词） | attention | 见对照表「注意力」一行。 | 六个字母。
self | 举一个「符号重载」导致误读的例子 | $\sigma$ 在 $\sigma(x)$ 里是 sigmoid 激活，在 $\mathcal{N}(0,\sigma^{2})$ 里是标准差；$\log$ 的底数也常被省略。读前先确认定义。 | 同一个字母，两种身份。
```
