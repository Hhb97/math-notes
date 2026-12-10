---
level: 进阶
summary: 模型最后一步是从分布里取一个样本；温度改的是分布的锐度，蒙特卡洛用平均算积分，扩散模型学的是每一步的去噪方向。
tags: [采样, 温度, top-p, 蒙特卡洛, 扩散模型, 方差]
---

# 采样与生成：从分布到具体输出

> [!ABSTRACT]
> - 模型给出的是概率，最终要落成一个具体输出，这一步叫**采样**。
> - 温度 $T$ 只改一件事：把分布变尖或变平。$T\to0$ 退化成贪心，$T\to\infty$ 退化成均匀。
> - 蒙特卡洛用「平均」代替「积分」，误差按 $1/\sqrt N$ 缩小，而且**与维度无关**。
> - 扩散模型把「一步生成」拆成「几十步去噪」，每一步只学一个简单的方向——这是它比直接生成稳定的原因。

## 一、从概率到实际输出

```defs
贪心解码 | 每步只取概率最大的那个 | 确定、可复现，但容易重复
采样 | 按概率随机抽一个 | 同样的输入会有不同输出
温度 | softmax 里除以 $T$ | $T$ 小更尖锐，$T$ 大更平坦
top-k | 只在概率最高的 $k$ 个里抽 | 砍掉长尾的胡话
top-p | 只在累计概率达到 $p$ 的最小集合里抽 | 候选数随分布自适应
随机种子 | 伪随机数发生器的初值 | 固定它就固定了「随机」
```

```math
label: 带温度的 softmax
p_i(T)=\frac{\exp(z_i/T)}{\sum_j\exp(z_j/T)}
```

<!--FIG-->

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 277.42" width="600" height="277.42" style="max-width:600px"><g transform="translate(-8,-9.8)"><line x1="24" y1="214" x2="592" y2="214" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-8,-9.8)"><text x="108" y="36" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">T = 0.5</text></g>
<g transform="translate(-8,-9.8)"><rect x="44" y="77.21" width="20" height="136.79" rx="3" fill="var(--accent)" opacity="0.83" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="54" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">A</text></g>
<g transform="translate(-8,-9.8)"><rect x="70" y="186.38" width="20" height="27.62" rx="3" fill="var(--accent)" opacity="0.45" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="80" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">B</text></g>
<g transform="translate(-8,-9.8)"><rect x="96" y="208.42" width="20" height="5.58" rx="3" fill="var(--accent)" opacity="0.37" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="106" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">C</text></g>
<g transform="translate(-8,-9.8)"><rect x="122" y="212.32" width="20" height="1.68" rx="3" fill="var(--accent)" opacity="0.36" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="132" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">D</text></g>
<g transform="translate(-8,-9.8)"><rect x="148" y="213.66" width="20" height="0.34" rx="3" fill="var(--accent)" opacity="0.35" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="158" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">E</text></g>
<g transform="translate(-8,-9.8)"><text x="54" y="69.21" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.80</text></g>
<g transform="translate(-8,-9.8)"><text x="298" y="36" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">T = 1</text></g>
<g transform="translate(-8,-9.8)"><rect x="234" y="119.07" width="20" height="94.93" rx="3" fill="var(--accent)" opacity="0.68" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="244" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">A</text></g>
<g transform="translate(-8,-9.8)"><rect x="260" y="171.34" width="20" height="42.66" rx="3" fill="var(--accent)" opacity="0.5" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="270" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">B</text></g>
<g transform="translate(-8,-9.8)"><rect x="286" y="194.83" width="20" height="19.17" rx="3" fill="var(--accent)" opacity="0.42" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="296" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">C</text></g>
<g transform="translate(-8,-9.8)"><rect x="312" y="203.48" width="20" height="10.52" rx="3" fill="var(--accent)" opacity="0.39" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="322" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">D</text></g>
<g transform="translate(-8,-9.8)"><rect x="338" y="209.27" width="20" height="4.73" rx="3" fill="var(--accent)" opacity="0.37" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="348" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">E</text></g>
<g transform="translate(-8,-9.8)"><text x="244" y="111.07" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.55</text></g>
<g transform="translate(-8,-9.8)"><text x="488" y="36" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">T = 2</text></g>
<g transform="translate(-8,-9.8)"><rect x="424" y="149.72" width="20" height="64.28" rx="3" fill="var(--accent)" opacity="0.57" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="434" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">A</text></g>
<g transform="translate(-8,-9.8)"><rect x="450" y="170.91" width="20" height="43.09" rx="3" fill="var(--accent)" opacity="0.5" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="460" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">B</text></g>
<g transform="translate(-8,-9.8)"><rect x="476" y="185.12" width="20" height="28.88" rx="3" fill="var(--accent)" opacity="0.45" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="486" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">C</text></g>
<g transform="translate(-8,-9.8)"><rect x="502" y="192.6" width="20" height="21.4" rx="3" fill="var(--accent)" opacity="0.42" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="512" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">D</text></g>
<g transform="translate(-8,-9.8)"><rect x="528" y="199.66" width="20" height="14.34" rx="3" fill="var(--accent)" opacity="0.4" stroke="none"/></g>
<g transform="translate(-8,-9.8)"><text x="538" y="230" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">E</text></g>
<g transform="translate(-8,-9.8)"><text x="434" y="141.72" font-size="10.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">0.37</text></g>
<g transform="translate(-8,-9.8)"><text x="300" y="268" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">温度越低越尖、越高越平；概率最大的那一项始终没变</text></g></svg>
```

两个极端可以直接看出来：
- $T\to0$：最大项相对其他项被放大到无穷，$p$ 趋于 one-hot，等价于 $\arg\max$；
- $T\to\infty$：所有 $z_i/T\to0$，$p$ 趋于均匀分布，输出接近瞎猜。

```example
title: 同一组 logits，三档温度
step: 取 logits $(2.2,\ 1.4,\ 0.6,\ 0.0,\ -0.8)$
step: $T=1$：$p\approx(0.55,\ 0.25,\ 0.11,\ 0.06,\ 0.03)$
step: $T=0.5$：$p\approx(0.80,\ 0.16,\ 0.03,\ 0.01,\ 0.002)$
step: $T=2$：$p\approx(0.37,\ 0.25,\ 0.17,\ 0.12,\ 0.08)$
answer: 温度降低只是把原本的优势放大，并没有引入新信息；最可能的那个 token 始终没变
```

> [!CAUTION] 温度不是「创造力」旋钮
> 它无法让概率为零的东西出现，只是在已有分布上重新分配质量。想真正扩大候选范围，得靠 top-p 这类截断策略，或者换模型。

## 二、蒙特卡洛：用平均算积分

```defs
蒙特卡洛 | 用随机样本的平均值逼近期望 | 积分难算但采样容易时最有用
无偏估计 | 期望等于真值 | 平均是期望的无偏估计
标准误 | 估计量的标准差 $\sigma/\sqrt N$ | 决定误差量级
重要性采样 | 从更好采的分布抽，再按权重修正 | 降低方差
中心极限定理 | 样本均值近似正态 | 才能给出误差条
```

```math
label: 大数定律与误差量级
\frac1N\sum_{i=1}^{N}f(x_i)\xrightarrow{\ \text{a.s.}\ }\mathbb{E}[f(X)],\qquad
\text{误差}\sim\frac{\sigma}{\sqrt N}
```

```example
title: 用随机点估 π
step: 在单位正方形里均匀撒点，统计落在四分之一圆内的比例 $\hat p$
step: 理论值 $p=\pi/4\approx0.7854$，所以 $\hat\pi=4\hat p$
step: 单个点的指示变量方差 $\sigma^{2}=p(1-p)\approx0.1685$，$\sigma\approx0.41$
step: $N=10^{4}$ 时 $\hat p$ 的标准误约 $0.0041$，故 $\hat\pi$ 误差约 $0.016$
answer: 想多一位小数，样本量要翻 100 倍——精度是「买」来的，不是算出来的
```

这就是蒙特卡洛的脾气：**收敛慢但极其稳**。它不要求被积函数光滑，也不怕维度高。

## 三、生成模型：把采样拆成很多步

最直接的生成是「一次从分布里抽」，但高维分布极难直接采样。扩散模型换了个思路：

```defs
重参数化 | 把 $x=\mu+\sigma\varepsilon$ 写成「确定性部分 + 噪声」 | 让梯度能穿过采样
前向加噪 | 逐步往数据里加高斯噪声 | 每步都是已知的线性变换
反向去噪 | 学一个网络预测每步该减掉的噪声 | 训练目标就是回归 $\varepsilon$
得分函数 | $\nabla_x\log p(x)$，概率密度的梯度 | 指向「更像数据」的方向
```

```math
label: 前向过程可以一步到位
x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\varepsilon,\qquad \varepsilon\sim\mathcal{N}(0,I)
```

训练时网络看 $x_t$ 和时间 $t$，回归出 $\varepsilon$；采样时从纯噪声出发，反复减去预测的噪声。数学上它学的是 $\nabla_x\log p_t(x)$（得分函数），每一步都只是「往概率密度更高的方向挪一点」。

> [!NOTE] 为什么这比一次生成容易
> 一次生成要直接建模一个极复杂的高维分布；拆成几十步后，每一步的分布都接近高斯，网络只需要学一个近似线性的小修正。这是「把难题分解成很多简单题」的典型。

## 四、深化：方差、维度与代价

- **与维度无关**：蒙特卡洛误差是 $\sigma/\sqrt N$，没有 $d$。而网格法要把每维分成 $m$ 份，总点数 $m^{d}$——$d=10$、$m=10$ 就是一百亿点。这一条让蒙特卡洛成为高维积分唯一可行的通用办法。
- **方差的三种降法**：增大 $N$（线性变贵）、重要性采样（换分布）、控制变量法（减掉已知均值部分）。三者都是在分子 $\sigma$ 上做文章。
- **重参数化的必要性**：直接写「从 $\mathcal{N}(\mu,\sigma^2)$ 采样」这个操作不可导，梯度传不回去；改写成 $\mu+\sigma\varepsilon$ 后，随机性被挪到与参数无关的 $\varepsilon$ 上，梯度就能正常反传。
- **采样的成本**：自回归生成 $n$ 个 token 要跑 $n$ 次前向，扩散生成要跑几十步。推理比训练慢，慢在这里。

> [!TIP] 什么时候该用哪种解码
> 要稳定可复现（代码、翻译）：贪心或极低温度；要多样性（创意写作）：$T$ 略高 + top-p；要严格可控：加约束解码或前缀。

**温度到底改变了什么，算一组具体数。** 设三个候选的 logits 是 $(2.0,\ 1.0,\ 0.5)$：

| 温度 $T$ | softmax 概率 | 行为 |
| --- | --- | --- |
| 0.5 | $(0.84,\ 0.11,\ 0.04)$ | 近乎贪心，输出稳定但单调 |
| 1.0 | $(0.63,\ 0.23,\ 0.14)$ | 原始分布 |
| 2.0 | $(0.47,\ 0.29,\ 0.23)$ | 更平，更随机 |
| $\to 0$ | $(1,\ 0,\ 0)$ | 完全贪心 |
| $\to\infty$ | $(0.33,\ 0.33,\ 0.33)$ | 完全均匀 |

```example
title: 温度是怎么起作用的
step: softmax 带温度：$p_i=\dfrac{e^{z_i/T}}{\sum_j e^{z_j/T}}$
step: $T$ 小 → $z_i/T$ 的差距被放大 → 大的更大 → 分布变尖
step: $T$ 大 → 差距被压缩 → 分布变平
answer: 温度不改变**排序**，只改变各项的相对比例——最可能的那个永远最可能
```

**「不改变排序」这一点很重要**：调温度不会让模型突然偏好一个它本来认为很差的选项，只会调整它多大程度上愿意偏离最优。

**三种采样策略的组合用法：**

```text
top-k：    只保留概率最高的 k 个，重新归一化 → 砍掉长尾
top-p：    保留累积概率到 p 的最小集合      → 自适应个数
temperature：调整保留下来的这些之间的相对比例
```

**top-p 比 top-k 更合理的原因**：分布尖锐时（模型很确定）只留一两个，分布平坦时（有多种合理续写）留更多——**k 是固定的，p 会自适应。**

**采样随机性与质量的权衡，没有通用最优：**

| 场景 | 建议 | 理由 |
| --- | --- | --- |
| 代码生成、事实问答 | 低温（0.0–0.3） | 要确定性和正确性 |
| 创意写作 | 高温（0.8–1.2） | 要多样性 |
| 需要自洽的长文 | 中温 + top-p | 兼顾 |

**一个常被忽略的点：温度为 0 不等于可复现。** 浮点运算的非确定性、批处理顺序、GPU 内核选择都可能让同样的输入产生不同输出——**"贪心解码"只保证了算法确定，不保证实现确定。**

## 五、自测清单

- [ ] 能写出带温度的 softmax，并说明 $T\to0$ 与 $T\to\infty$ 的极限
- [ ] 能解释 top-k 与 top-p 的区别
- [ ] 能估计蒙特卡洛的标准误，并说出样本量翻倍误差降多少
- [ ] 能说明为什么蒙特卡洛的误差与维度无关
- [ ] 能说清重参数化为什么必要

```quiz
choice | 温度 $T\to0$ 时，带温度的 softmax 趋于 | 均匀分布 ;; one-hot 分布 ;; 正态分布 ;; 拉普拉斯分布 | B | 最大项被放大到占满全部概率。
choice | 蒙特卡洛估计的误差量级是 | $1/N$ ;; $1/\sqrt N$ ;; $1/N^{2}$ ;; 与 $N$ 无关 | B | 标准误 $\sigma/\sqrt N$。
blank | 样本量放大 100 倍，蒙特卡洛误差变为原来的几分之一 | 10 ;; 十 | $\sqrt{100}=10$。 | 开平方。
self | 为什么扩散模型要把生成拆成几十步 | 高维分布难以一次直接采样；拆步后每步分布接近高斯，网络只需学一个小修正（预测噪声），训练更稳定、覆盖更全。 | 一步难，多步易。
```
