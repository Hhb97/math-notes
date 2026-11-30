---
level: 进阶
summary: 训练分类器就是在做极大似然估计；交叉熵 = 熵 + KL，最小化它就是让预测分布贴近真实分布。
tags: [极大似然, 交叉熵, KL散度, softmax, 贝叶斯, 正则化]
---

# 概率视角：极大似然、交叉熵与 KL

> [!ABSTRACT]
> - 训练一个模型，最普遍的解释是**极大似然**：选让观测数据出现概率最大的参数。
> - 分类用交叉熵不是习惯，而是「最小化预测分布与真实分布的 KL 散度」。
> - 高斯噪声假设下的极大似然恰好等于平方误差——MSE 是被推出来的，不是拍脑袋定的。
> - 贝叶斯把先验写进模型：高斯先验对应 L2 正则，拉普拉斯先验对应 L1。

## 一、从似然出发

```defs
似然 | 固定数据、把参数当变量看的概率 $p(D\mid\theta)$ | 不是「参数的概率」
对数似然 | 取对数把连乘变连加 | 单调变换，最优点不变
极大似然估计 | 让观测数据最可能出现的参数 | 记为 $\hat\theta_{\text{MLE}}$
独立同分布 | 样本之间互不影响，分布相同 | 似然才能写成连乘
```

```math
label: 极大似然
\hat\theta=\arg\max_\theta\prod_{i=1}^{n}p(x_i\mid\theta)
=\arg\max_\theta\sum_{i=1}^{n}\log p(x_i\mid\theta)
```

```example
title: 抛硬币的极大似然就是频率
step: $n$ 次独立抛掷，正面 $k$ 次，单次正面概率为 $p$
step: 似然 $L(p)=p^{k}(1-p)^{\,n-k}$，取对数 $\ell=k\log p+(n-k)\log(1-p)$
step: 求导置零：$\dfrac{k}{p}-\dfrac{n-k}{1-p}=0$
step: 解得 $p=\dfrac{k}{n}$
answer: 10 次 3 正，则 $\hat p=0.3$；样本少时它可能偏离真值很远，这就是需要先验的地方
```

> [!TIP] 为什么要取对数
> 概率连乘很快下溢成 0，取对数后变成求和，数值稳定且求导简单。因为 $\log$ 单调递增，$\arg\max$ 不变。

## 二、分类：交叉熵与 KL

```defs
熵 | $H(p)=-\sum p\log p$ | 分布本身的不确定性
交叉熵 | $H(p,q)=-\sum p\log q$ | 用 $q$ 编码来自 $p$ 的数据要多少比特
KL 散度 | $D_{\mathrm{KL}}(p\lVert q)=\sum p\log\dfrac{p}{q}$ | 两个分布的「距离」，不对称
softmax | $p_i=\dfrac{e^{z_i}}{\sum_j e^{z_j}}$ | 把任意实数变成概率
```

```math
label: 三个量的关系
H(p,q)=H(p)+D_{\mathrm{KL}}(p\lVert q)\ \ge\ H(p)
```

真实标签 $p$ 是固定的，所以 $H(p)$ 是常数。**最小化交叉熵等价于最小化 KL 散度**，也就是把预测分布 $q$ 往真实分布 $p$ 上推。

```example
title: 三分类的交叉熵
step: 真实标签是第 2 类，$p=(0,1,0)$
step: 模型输出 $q=(0.1,0.7,0.2)$，交叉熵 $H=-\log0.7\approx0.357$
step: 若模型输出 $q=(0.2,0.5,0.3)$，则 $H=-\log0.5\approx0.693$
step: 若输出 $q=(0.01,0.98,0.01)$，则 $H=-\log0.98\approx0.020$
answer: 正确类别的概率越高，交叉熵越接近 0；它不是「错几个」的计数，而是「多意外」的度量
```

用 one-hot 标签时，交叉熵只剩一项：$H=-\log q_{y}$。这就是几乎所有框架里 `cross_entropy` 的实际计算。

## 三、为什么回归用平方误差

假设 $y=f_\theta(x)+\varepsilon$，噪声 $\varepsilon\sim\mathcal{N}(0,\sigma^{2})$，那么

```math
label: 负对数似然
-\log p(y\mid x)=-\log\frac{1}{\sqrt{2\pi}\sigma}\exp\!\left(-\frac{(y-f_\theta(x))^{2}}{2\sigma^{2}}\right)
=\frac{(y-f_\theta(x))^{2}}{2\sigma^{2}}+\log(\sigma\sqrt{2\pi})
```

后一项与 $\theta$ 无关。所以**最大化似然 = 最小化平方误差**。MSE 不是约定俗成，它隐含了「误差服从高斯」这个假设。

同理，如果误差服从拉普拉斯分布，极大似然给出的就是**绝对值误差**（MAE）。损失函数的选择，本质上是在选你对噪声分布的信念。

> [!CAUTION] 假设不成立时 MSE 会失灵
> 数据里有离群点时，高斯假设下这些点会以平方级权重把拟合线拽偏。这时改用 MAE 或 Huber 损失，等价于换成更「厚尾」的噪声模型。

## 四、深化：为什么分类必须用交叉熵

把 softmax 与交叉熵接在一起，梯度会异常干净：

```math
label: softmax 加交叉熵的梯度
\frac{\partial L}{\partial z_i}=p_i-y_i
```

误差直接就是「预测概率减标签」，没有任何饱和因子。对比一下：若用 MSE 配 sigmoid，梯度里会多出一个 $\sigma'(z)\le\frac14$ 的因子，输出越接近 0 或 1 它越小，**学得越确定反而越学不动**。这就是「分类别用 MSE」的算术原因。

```defs
标签平滑 | 把 one-hot 换成 $(1-\epsilon)$ 与 $\epsilon/K$ 的混合 | 防止模型过度自信
温度 | softmax 里除以 $T$ | $T$ 大更平缓，$T$ 小更尖锐
高斯先验 | 参数服从 $\mathcal{N}(0,\tau^{2})$ | 等价于 L2 正则（权重衰减）
拉普拉斯先验 | 参数服从拉普拉斯分布 | 等价于 L1 正则，产生稀疏解
后验 | $p(\theta\mid D)\propto p(D\mid\theta)p(\theta)$ | 贝叶斯给出的不是一个点，是一个分布
```

推导一下 MAP 与正则的对应：取高斯先验，最大化后验

```math
\arg\max_\theta\Big[\log p(D\mid\theta)-\frac{\lVert\theta\rVert^{2}}{2\tau^{2}}\Big]
```

第二项就是 $-\lambda\lVert\theta\rVert^{2}$。所以「加 L2 正则」与「相信参数本来就在 0 附近」是同一件事的两种说法——一个从优化角度讲，一个从概率角度讲。

> [!NOTE] 概率输出不等于可信度
> 现代网络的 softmax 输出常被过度自信地校准偏离（一个错样本也可能给 0.99）。要当真用，需要温度缩放或保形预测（conformal prediction）这类后处理。

## 五、自测清单

- [ ] 能写出似然、对数似然，并求出伯努利分布的 MLE
- [ ] 能说明交叉熵、熵、KL 三者的关系
- [ ] 能推出高斯噪声下极大似然等价于最小二乘
- [ ] 能写出 softmax 加交叉熵的梯度，并解释为什么不用 MSE
- [ ] 能说清高斯先验与 L2 正则的对应

```quiz
choice | 最小化交叉熵等价于最小化 | 熵 ;; KL 散度 ;; 方差 ;; 协方差 | B | 交叉熵 = 熵 + KL，熵由数据决定是常数。
choice | 高斯噪声假设下的极大似然给出 | 绝对值误差 ;; 平方误差 ;; 交叉熵 ;; Hinge 损失 | B | 负对数似然里的平方项就是 MSE。
blank | softmax 加交叉熵时，损失对 logit 的梯度等于预测概率减去 | 标签 ;; 标签值 ;; 真实概率 | 即 $p-y$，形式极简。 | 看第四节式子。
self | 解释为什么分类任务用 MSE 会学得慢 | MSE 配 sigmoid 时梯度含 $\sigma'(z)\le1/4$，输出饱和时梯度趋零；交叉熵把这一因子约掉，梯度直接是 $p-y$。 | 想想饱和区。
```
