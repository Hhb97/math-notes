---
level: 进阶
summary: 注意力只有三步——打分、softmax、加权平均，全是线性代数；除以根号 d 是为了控制方差不随维度爆炸。
tags: [注意力, Transformer, softmax, 矩阵乘法, 点积, 复杂度]
---

# 注意力机制里的数学

> [!ABSTRACT]
> - 注意力做三件事：用**查询**和**键**算相似度 → softmax 归一化 → 用权重对**值**加权平均。
> - 打分是点积，加权是矩阵乘，归一化是 softmax：**没有任何一步超出线性代数**。
> - 除以 $\sqrt{d_k}$ 是为了让打分的方差不随维度增长，否则 softmax 会饱和、梯度会消失。
> - 每层复杂度 $O(n^{2}d)$：序列长度是平方项，这是长上下文昂贵的根本原因。

## 一、三个矩阵：Q、K、V

```defs
查询 Q | 当前 token「我想找什么」 | $Q=XW_Q$
键 K | 每个 token「我能提供什么」 | $K=XW_K$
值 V | 每个 token「实际给出的内容」 | $V=XW_V$
打分 | 查询与键的相似度 | 点积，越大越相关
缩放因子 | $\sqrt{d_k}$，$d_k$ 是每个头的维度 | 防止点积随维度膨胀
```

一句话里每个 token 已经是向量，堆起来就是 $X\in\mathbb{R}^{n\times d}$。三个线性变换把同一份表示投到三个不同的子空间：

```math
label: 一次线性变换，三种角色
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V,\qquad W_Q,W_K\in\mathbb{R}^{d\times d_k}
```

注意 $Q$、$K$、$V$ 都是从 $X$ 变出来的，不是三份不同的数据。这也是为什么注意力能「自己看自己」——同一句话既当查询集，又当键值集。

## 二、打分、归一化、加权

```math
label: 缩放点积注意力
\operatorname{Attn}(Q,K,V)=\operatorname{softmax}\!\left(\frac{QK^{\top}}{\sqrt{d_k}}\right)V
```

```math
label: 其中 softmax 按行做
\operatorname{softmax}(\mathbf{s})_i=\frac{e^{s_i}}{\sum_{j=1}^{n}e^{s_j}}
```

三个动作对应三个矩阵形状：

| 步骤 | 运算 | 形状变化 |
| --- | --- | --- |
| 打分 | $QK^{\top}$ | $n\times d_k$ 乘 $d_k\times n$ → $n\times n$ |
| 归一化 | 按行 softmax | 仍是 $n\times n$，每行和为 1 |
| 加权 | 乘 $V$ | $n\times n$ 乘 $n\times d_k$ → $n\times d_k$ |

<!--FIG-->

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 416.64 236.57" width="416.64" height="236.57" style="max-width:416.64px"><g transform="translate(-22,-8.65)"><text x="221" y="34" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">键 K</text></g>
<g transform="translate(-22,-8.65)"><text x="109" y="53" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">我</text></g>
<g transform="translate(-22,-8.65)"><text x="183" y="53" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">爱</text></g>
<g transform="translate(-22,-8.65)"><text x="257" y="53" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">学</text></g>
<g transform="translate(-22,-8.65)"><text x="331" y="53" font-size="12" fill="var(--muted)" stroke="none" text-anchor="middle">数学</text></g>
<g transform="translate(-22,-8.65)"><text x="62" y="85" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">我</text></g>
<g transform="translate(-22,-8.65)"><rect x="74" y="64" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.57" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="109.5" y="85" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="700">0.55</text></g>
<g transform="translate(-22,-8.65)"><rect x="74" y="64" width="71" height="31" rx="5" fill="none" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-22,-8.65)"><rect x="148" y="64" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.27" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="183.5" y="85" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.20</text></g>
<g transform="translate(-22,-8.65)"><rect x="222" y="64" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.18" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="257.5" y="85" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.10</text></g>
<g transform="translate(-22,-8.65)"><rect x="296" y="64" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.23" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="331.5" y="85" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.15</text></g>
<g transform="translate(-22,-8.65)"><text x="62" y="119" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">爱</text></g>
<g transform="translate(-22,-8.65)"><rect x="74" y="98" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.31" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="109.5" y="119" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.25</text></g>
<g transform="translate(-22,-8.65)"><rect x="148" y="98" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.48" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="183.5" y="119" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="700">0.45</text></g>
<g transform="translate(-22,-8.65)"><rect x="148" y="98" width="71" height="31" rx="5" fill="none" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-22,-8.65)"><rect x="222" y="98" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.25" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="257.5" y="119" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.18</text></g>
<g transform="translate(-22,-8.65)"><rect x="296" y="98" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.2" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="331.5" y="119" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.12</text></g>
<g transform="translate(-22,-8.65)"><text x="62" y="153" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">学</text></g>
<g transform="translate(-22,-8.65)"><rect x="74" y="132" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.18" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="109.5" y="153" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.10</text></g>
<g transform="translate(-22,-8.65)"><rect x="148" y="132" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.27" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="183.5" y="153" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.20</text></g>
<g transform="translate(-22,-8.65)"><rect x="222" y="132" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.44" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="257.5" y="153" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="700">0.40</text></g>
<g transform="translate(-22,-8.65)"><rect x="222" y="132" width="71" height="31" rx="5" fill="none" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-22,-8.65)"><rect x="296" y="132" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.35" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="331.5" y="153" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.30</text></g>
<g transform="translate(-22,-8.65)"><text x="62" y="187" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">数学</text></g>
<g transform="translate(-22,-8.65)"><rect x="74" y="166" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.17" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="109.5" y="187" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.08</text></g>
<g transform="translate(-22,-8.65)"><rect x="148" y="166" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.2" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="183.5" y="187" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.12</text></g>
<g transform="translate(-22,-8.65)"><rect x="222" y="166" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.37" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="257.5" y="187" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">0.32</text></g>
<g transform="translate(-22,-8.65)"><rect x="296" y="166" width="71" height="31" rx="5" fill="var(--accent)" opacity="0.51" stroke="none"/></g>
<g transform="translate(-22,-8.65)"><text x="331.5" y="187" font-size="11" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="700">0.48</text></g>
<g transform="translate(-22,-8.65)"><rect x="296" y="166" width="71" height="31" rx="5" fill="none" stroke="var(--border-strong)" stroke-width="1.8"/></g>
<g transform="translate(-22,-8.65)"><text x="376" y="136" font-size="11" fill="var(--muted)" stroke="none" text-anchor="start">行和 = 1</text></g>
<g transform="translate(-22,-8.65)"><text x="222" y="226" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">左边是查询、上面是键；颜色越深权重越大，每行和为 1</text></g></svg>
```

那张 $n\times n$ 的权重矩阵就是「谁在看谁」的全部信息。它每一行是一个查询对所有键的分配比例，行和恒为 1——这是 softmax 保证的。

```example
title: 一个查询、两个键的手算
step: 取 $q=(1,0)$，键 $k_1=(1,0)$、$k_2=(0,1)$，打分为 $1$ 与 $0$
step: $\operatorname{softmax}(1,0)=\left(\dfrac{e}{e+1},\dfrac{1}{e+1}\right)\approx(0.731,\ 0.269)$
step: 值 $v_1=(2,0)$、$v_2=(0,4)$，加权求和 $0.731\,v_1+0.269\,v_2$
answer: 输出 $(1.46,\ 1.08)$：主要取了 $v_1$ 的第一维，掺了一点 $v_2$ 的第二维
```

如果先按 $\sqrt{d_k}=\sqrt2$ 缩放，打分变成 $0.707$ 和 $0$，权重变成 $(0.669,0.331)$，输出 $(1.34,1.32)$——更「平」一些。维度越大，这个差别越明显，下面就算给你看。

## 三、为什么必须除以 $\sqrt{d_k}$

设 $q,k$ 的各分量独立、均值 0、方差 $\sigma^{2}$，那么

```math
label: 点积的方差随维度线性增长
\mathbb{E}[q\cdot k]=0,\qquad
\operatorname{Var}(q\cdot k)=\sum_{i=1}^{d_k}\operatorname{Var}(q_ik_i)=d_k\sigma^{4}
```

所以点积的标准差是 $\sigma^{2}\sqrt{d_k}$。$d_k=64$ 时标准差是 $\sigma^{2}$ 的 8 倍。softmax 的输入一大，输出就退化成近似 one-hot：

- 权重全压在一个位置上，其余接近 0；
- 梯度经过 softmax 时被压到几乎为零，学不动。

除以 $\sqrt{d_k}$ 后标准差回到 $\sigma^{2}$，与维度无关。这不是调参技巧，是**方差归一化**。

> [!NOTE] 这里用到的是「方差可加」
> 独立随机变量之和的方差等于方差之和。$q_ik_i$ 之间独立，所以 $d_k$ 项直接相加。整条推导只用了一个性质。

## 四、深化：多头、掩码与代价

```defs
多头注意力 | 把 $d$ 维拆成 $h$ 份，各自算注意力再拼接 | 不同子空间学不同关系
掩码 | 打分矩阵上把不许看的位置置为 $-\infty$ | softmax 后这些位置权重恰为 0
因果掩码 | 上三角置 $-\infty$ | 生成模型只能看左边
位置编码 | 用 $\sin/\cos$ 或可学习向量注入顺序 | 注意力本身对顺序无感
```

多头不是把模型变大，而是「分头看不同东西」：

```math
\operatorname{MultiHead}(X)=\operatorname{Concat}(\text{head}_1,\dots,\text{head}_h)W_O,\qquad
\text{head}_i=\operatorname{Attn}(XW_Q^{i},XW_K^{i},XW_V^{i})
```

代价也很清楚：权重矩阵是 $n\times n$，序列翻倍，矩阵变成四倍。

- $n=4096$、32 个头、半精度，仅权重矩阵就要 $32\times4096^{2}\times2$ 字节 $\approx1$ GB。
- 这就是「长上下文」贵在显存而不是算力的原因：算力是 $O(n^{2}d)$，显存也是 $O(n^{2})$。

> [!CAUTION] 注意力本身不知道顺序
> 把句子打乱，$QK^{\top}$ 只是行列跟着换，结果集合不变。所以必须有位置编码，否则「猫追狗」和「狗追猫」在模型眼里一样。

**多头为什么有用，用维度算一遍账。**

```example
title: 单头与八头的参数量和表达力
step: 设 $d_{\text{model}}=512$。单头注意力：$Q,K,V$ 各一个 $512\times512$ 矩阵
step: 八头：每头 $d_k=512/8=64$，$Q,K,V$ 各八个 $512\times64$ 矩阵
step: 参数量：$3\times512\times512$ 对 $8\times3\times512\times64$ —— **完全相等**
step: 但八头各自在 64 维子空间里算相似度，可以关注不同的东西
answer: 参数量不变，表达力变强。这是多头几乎零成本的原因
```

**八个头实际学到了什么？** 可解释性研究发现的典型分工：

```text
有的头关注相邻词（局部语法）
有的头关注句法依存（主谓、动宾）
有的头关注指代（it 指向哪个名词）
有的头几乎什么都不做（剪枝实验发现可以删掉）
```

**最后一行有实际价值**：部分头可以剪掉而几乎不掉性能，这是模型压缩的一个常用切口。

**那个 $\sqrt{d_k}$ 的缩放，不缩会怎样：**

```example
title: 不缩放时 softmax 会饱和
step: 设 $q,k$ 各分量独立、均值 0 方差 1，则 $q\cdot k$ 的方差是 $d_k$
step: $d_k=64$ 时，点积的标准差是 8，取值常在 $\pm 20$ 这个量级
step: softmax 对差距 20 的输入几乎输出 one-hot：$e^{20}/(e^{20}+e^0)\approx 1$
step: 一旦接近 one-hot，梯度就趋近 0，训练卡住
answer: 除以 $\sqrt{d_k}=8$ 把方差拉回 1，softmax 停在敏感区间
```

**这是「数值范围决定梯度能不能流动」的典型例子**，和 batch norm、layer norm 解决的是同一类问题：**不是模型表达力不够，是数值落到了激活函数的平坦区。**

**复杂度那一面也要知道**：注意力是 $O(n^2 d)$，序列长度翻倍计算量变四倍。**这就是长上下文昂贵的根本原因**，也是稀疏注意力、线性注意力这些变体存在的理由。

## 五、自测清单

- [ ] 能写出缩放点积注意力的完整式子并说清每个矩阵的形状
- [ ] 能解释 softmax 为什么按行做、行和为什么是 1
- [ ] 能推出点积方差随 $d_k$ 线性增长，并说明缩放的作用
- [ ] 能算出单层注意力的复杂度与显存占用
- [ ] 能解释掩码为什么用 $-\infty$ 而不是 0

```quiz
choice | 缩放点积注意力里除以的是 | $d_k$ ;; $\sqrt{d_k}$ ;; $d_k^{2}$ ;; $n$ | B | 让点积标准差回到与维度无关。
choice | 打分矩阵 $QK^{\top}$ 的形状是 | $n\times d_k$ ;; $n\times n$ ;; $d_k\times d_k$ ;; $n\times 1$ | B | 每个查询对所有键各有一个分数。
blank | 序列长度翻倍时，注意力权重矩阵的元素个数变为原来的几倍 | 4 ;; 四 | $n^{2}$ 随 $n$ 平方增长。 | 平方关系。
self | 为什么掩码位置要填 $-\infty$ 而不是 0 | softmax 前把分数设为 $-\infty$，指数后为 0，归一化后权重严格为 0；若填 0，该位置仍会分到非零权重。 | 看 softmax 的指数。
```
