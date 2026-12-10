---
level: 衔接
summary: 把「AI 里的数学」拆成三件事——怎么表示、怎么衡量错、怎么改。再点清四门数学课各自管哪一段。
tags: [AI, 机器学习, 数学地图, 损失函数, 参数]
---

# 数学在 AI 里到底用在哪

> [!ABSTRACT]
> - 绝大多数模型就是一个**带参数的函数**：输入 $x$，输出 $\hat y=f_\theta(x)$。
> - 训练 = 找一个 $\theta$ 让**损失** $L(\theta)$ 最小；要最小就要知道往哪个方向改，于是用微积分。
> - 四门课分工清楚：线代管「表示与计算」，微积分管「怎么改」，概率管「不确定」，离散管「结构与算得起算不起」。

## 一、一个模型的三件套

```defs
参数 | 模型内部可调的数 | 训练的全部任务就是调它，从几个到几千亿个
输入（特征） | 喂给模型的数字 | 文本先变成向量，图片先变成矩阵
输出 | 模型给出的预测 | 一个数、一组概率、一段序列
损失函数 | 衡量预测和答案差多少 | 训练的唯一指挥棒，选错损失等于练错方向
训练 | 反复算损失、按梯度改参数 | 一步 = 前向 + 反向 + 更新
推理 | 参数冻结，只做前向计算 | 线上服务时只有这一步
```

```math
label: 最简单的模型：线性回归
\hat y=w\cdot x+b=\sum_{i=1}^{d}w_ix_i+b,\qquad
L(w,b)=\frac1n\sum_{j=1}^{n}\big(\hat y_j-y_j\big)^2
```

这里 $x\in\mathbb{R}^{d}$ 是 $d$ 维向量，$w$ 同维，可调量只有 $w$ 和 $b$。训练做的事就是：在 $(w,b)$ 这个平面上找到让 $L$ 最小的一点。

现实里的模型只是把「$w\cdot x$」换成一层层矩阵乘法加非线性函数，把「平方误差」换成更合适的损失。**骨架完全一样**，这是理解所有模型的地基。

<!--FIG-->

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 632 284.15" width="632" height="284.15" style="max-width:620px"><g transform="translate(-4,2.92)"><text x="300" y="22" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">前向：算出预测，再算损失</text></g>
<g transform="translate(-4,2.92)"><rect x="20" y="42" width="112" height="52" rx="9" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="76" y="66" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">数据 x</text></g>
<g transform="translate(-4,2.92)"><text x="76" y="82" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">一批样本</text></g>
<g transform="translate(-4,2.92)"><rect x="178" y="42" width="152" height="52" rx="9" fill="var(--surface)" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="254" y="66" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">模型 f_θ</text></g>
<g transform="translate(-4,2.92)"><text x="254" y="82" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">W₂σ(W₁x + b)</text></g>
<g transform="translate(-4,2.92)"><rect x="376" y="42" width="108" height="52" rx="9" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="430" y="66" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">预测 ŷ</text></g>
<g transform="translate(-4,2.92)"><text x="430" y="82" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">前向输出</text></g>
<g transform="translate(-4,2.92)"><rect x="528" y="42" width="92" height="52" rx="9" fill="var(--surface)" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="574" y="66" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">损失 L</text></g>
<g transform="translate(-4,2.92)"><text x="574" y="82" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">差多少</text></g>
<g transform="translate(-4,2.92)"><line x1="132" y1="68" x2="170.75" y2="68" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 176 68 L 169.5 70.6 L 169.5 65.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><line x1="330" y1="68" x2="368.75" y2="68" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 374 68 L 367.5 70.6 L 367.5 65.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><line x1="484" y1="68" x2="520.75" y2="68" stroke="var(--muted)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 526 68 L 519.5 70.6 L 519.5 65.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><rect x="478" y="178" width="142" height="52" rx="9" fill="var(--surface)" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="549" y="202" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">梯度 ∇L</text></g>
<g transform="translate(-4,2.92)"><text x="549" y="218" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">反向传播</text></g>
<g transform="translate(-4,2.92)"><rect x="178" y="178" width="152" height="52" rx="9" fill="var(--surface)" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-4,2.92)"><text x="254" y="202" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">更新参数</text></g>
<g transform="translate(-4,2.92)"><text x="254" y="218" font-size="10" fill="var(--muted)" stroke="none" text-anchor="middle">θ ← θ − η∇L</text></g>
<g transform="translate(-4,2.92)"><line x1="574" y1="94" x2="574" y2="170.75" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 574 176 L 571.4 169.5 L 576.6 169.5 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><line x1="478" y1="204" x2="337.25" y2="204" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 332 204 L 338.5 201.4 L 338.5 206.6 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><line x1="254" y1="178" x2="254" y2="101.25" stroke="var(--amber)" stroke-width="1.6" stroke-linecap="round"/></g>
<g transform="translate(-4,2.92)"><path d="M 254 96 L 256.6 102.5 L 251.4 102.5 Z" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-4,2.92)"><text x="556" y="142" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="end">反向：算梯度</text></g>
<g transform="translate(-4,2.92)"><text x="404" y="172" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle">链式法则逐层回传</text></g>
<g transform="translate(-4,2.92)"><text x="240" y="130" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="end">参数动了一点</text></g>
<g transform="translate(-4,2.92)"><text x="300" y="262" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">前向算损失，反向算梯度，优化器按梯度改参数——循环到损失不再下降</text></g></svg>
```

> [!TIP] 一个够用的记法
> 模型 = 函数，训练 = 优化，推理 = 代入。遇到任何新名词，先问它在这条链的哪一环。

## 二、四科分别管哪一段

| 数学分支 | AI 里对应的东西 | 用到的概念 | 本板块 |
| --- | --- | --- | --- |
| 线性代数 | 数据表示、全连接层、注意力、降维检索 | 矩阵乘、夹角、秩、特征值、SVD | 第 2 篇 |
| 微积分 | 梯度下降、反向传播、近似与收敛 | 偏导、链式法则、梯度、泰勒 | 第 3 篇 |
| 概率论 | 损失函数、生成与采样、评估的不确定性 | 似然、KL、期望、方差 | 第 4、6 篇 |
| 离散数学 | 复杂度、图结构、搜索与组合 | 图、递推、计数、自动机 | 第 7、8 篇 |

说得具体一点：

- **线代**：一句话进模型前先变成 768 维向量；一层 768→3072 的变换就是一个 $3072\times768$ 的矩阵。前向计算从头到尾都是矩阵乘。
- **微积分**：参数有几亿个，不可能「挨个试一遍」。只能算「往哪边动一点点损失降得最快」，这个方向就是梯度。
- **概率**：模型输出的是「猫的概率 0.93」，不是「这是猫」。损失函数、采样、置信区间全靠概率语言。
- **离散**：注意力的计算量是 $O(n^{2}d)$，$n$ 是序列长度——这一句话就解释了为什么长上下文又慢又贵。

## 三、走一遍完整流程：拟合一个点

```example
title: 一步梯度下降，看损失怎么变
step: 数据 $(1,2)$，模型 $\hat y=wx$，初始 $w=0$，损失 $L=(w-2)^2$
step: 当前 $L=(0-2)^2=4$，梯度 $\dfrac{dL}{dw}=2(w-2)$，在 $w=0$ 处等于 $-4$
step: 取学习率 $\eta=0.1$，更新 $w\leftarrow0-0.1\times(-4)=0.4$
step: 新损失 $(0.4-2)^2=2.56$，比 4 小了，方向正确
answer: 一步把误差从 4 压到 2.56；继续迭代 $w$ 会趋向 2，损失趋向 0
```

短短四步里三件事同时发生了：**求值**（前向，算 $\hat y$）、**求导**（反向，算 $\frac{dL}{dw}$）、**更新**（优化器，改 $w$）。深度学习的训练循环，就是这三步的无限重复。

> [!CAUTION] 损失降了不等于模型变好
> 损失是在训练数据上算的。训练集一直降、没见过的数据却变差，就是过拟合——第 7 篇专门讲这件事。

## 四、深化：为什么「深」值得

两层网络可以写成

```math
label: 深度就是函数复合
f(x)=W_2\,\sigma(W_1x+b_1)+b_2
```

$\sigma$ 是逐元素的非线性函数（ReLU、GELU 之类）。**去掉 $\sigma$，两层矩阵乘还是一个矩阵乘**，等价于一层——非线性是深度唯一的理由。

- 复合带来「特征的再组合」：第一层看边缘，第二层看部件，第三层看物体。每层都在前一层的表示上做一次线性变换。
- 求导必须靠链式法则一层层往回传，这就是「反向传播」这个名字的来历。
- 参数量能粗算：$768\times3072$ 一层约 236 万个数，堆 12 层就是几千万。

> [!NOTE] 万能逼近定理说了什么、没说什么
> 它保证「足够宽的一层网络能逼近任意连续函数」，但没说要多宽，也没说能不能训出来。所以现实里选的是「深而窄」，靠结构先验省参数。

**三件套在一次训练里的具体分工，用一个最小例子串起来。**

```example
title: 一次线性回归的完整循环
step: 数据：$(x,y)=(1,2),(2,4),(3,5)$，模型 $\hat y=wx$，初始 $w=0$
step: 【模型】前向：$\hat y=(0,0,0)$
step: 【损失】MSE $=\dfrac13[(2-0)^2+(4-0)^2+(5-0)^2]=15$
step: 【优化】$\dfrac{\partial L}{\partial w}=-\dfrac23\sum x_i(y_i-wx_i)=-\dfrac23(2+8+15)=-16.67$
step: 　 学习率 0.1：$w\leftarrow 0-0.1\times(-16.67)=1.667$
step: 第二轮：$L=\dfrac13[(2-1.67)^2+(4-3.33)^2+(5-5)^2]=0.185$
answer: 一步就从 15 降到 0.185。最优解是 $w=1.714$，再迭代几次就到
```

**三件套各自回答一个问题：**

| 部件 | 回答 | 数学来源 |
| --- | --- | --- |
| 模型 | 从输入算出什么 | 线性代数（矩阵乘法） |
| 损失 | 算得好不好 | 概率（极大似然）或几何（距离） |
| 优化 | 怎么改参数 | 微积分（梯度） |

**三门课在这里汇合**，这也是"AI 要学数学"这句话的具体含义——不是泛泛的"数学思维"，而是这三样各自在一个位置上。

**为什么是梯度下降而不是直接解？** 线性回归确实有闭式解 $w=(X^{\mathsf T}X)^{-1}X^{\mathsf T}y$，但：

```text
参数量 n=10⁹ 时，X^T X 是 10⁹×10⁹ 的矩阵 —— 存不下，更别说求逆
而且非线性模型根本没有闭式解
```

**梯度下降的优势是：它只需要"当前点的梯度"，内存和参数量同阶。** 这是它能扩展到十亿参数的唯一原因——**不是它更聪明，是别的方法在这个规模下不可行。**

## 五、自测清单

- [ ] 能说出模型、损失、优化器三者各自的作用
- [ ] 能把「训练一步」拆成前向、反向、更新三个动作
- [ ] 能说清四门数学课各自对应 AI 的哪一环
- [ ] 能解释为什么没有非线性时多层等价于一层

```quiz
choice | 训练模型时被最小化的量是 | 参数量 ;; 损失函数 ;; 学习率 ;; 网络层数 | B | 参数是手段，损失才是被优化的目标。
choice | 反向传播主要依赖哪个数学工具 | 矩阵求逆 ;; 链式法则 ;; 泰勒展开 ;; 特征值分解 | B | 复合函数求导逐层回传，就是链式法则。
blank | 一层 $768\to3072$ 的全连接层约有几百几十万个参数，填这个数的前三位 | 236 ; 235 ; 240 | $768\times3072=2359296$，约 236 万。 | 乘一下就好。
self | 用自己的话说清线代和微积分在训练里各干什么 | 线代负责把数据与参数表示成矩阵并完成前向计算；微积分负责算出损失对每个参数的偏导，指出往哪改。 | 一个管「算」，一个管「改」。
```
