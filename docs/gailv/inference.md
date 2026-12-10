---
level: 进阶
summary: 数理统计入门：抽样分布、点估计、区间估计与假设检验的基本思路。
tags: [数理统计, 估计, 检验]
---

# 数理统计入门：估计与检验

> [!ABSTRACT]
> - 统计用样本推断总体，概率论提供推断的理论工具。
> - 点估计给出单一数值，区间估计给出可信范围。
> - 假设检验先假设，再看样本是否「过于反常」。

## 一、样本与抽样分布

```defs
定义 | 简单随机样本 | 独立同分布的随机变量 $X_1,\ldots,X_n$
定义 | 统计量 | 不含未知参数的样本函数，如样本均值 $\bar X$
定义 | 抽样分布 | 统计量的概率分布
定理 | 样本均值 | $E(\bar X)=\mu$，$D(\bar X)=\sigma^2/n$
```

```math
label: 样本均值的性质
\bar X=\frac1n\sum_{i=1}^nX_i,\qquad E(\bar X)=\mu,\quad D(\bar X)=\frac{\sigma^2}{n}
```

```example
title: 样本均值的标准差
step: 总体标准差 $\sigma=10$，样本量 $n=25$
step: 样本均值的标准差为 $\sigma/\sqrt n=10/5=2$
answer: 样本量越大，均值越稳定
```

## 二、点估计与区间估计

```defs
方法 | 矩估计 | 令样本矩等于总体矩，解出参数
方法 | 最大似然 | 选择使样本出现概率最大的参数值
定义 | 置信区间 | 以给定置信度覆盖真参数的区间
注意 | 置信度含义 | 重复抽样构造区间，约 $95\%$ 的区间会覆盖真值
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 481.36 326.27" width="481.36" height="326.27" style="max-width:481.36px"><g transform="translate(-31.52,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">置信区间说的是「方法」的可靠性，不是「这一次」的概率</text></g>
<g transform="translate(-31.52,7.05)"><line x1="302" y1="252" x2="302" y2="44" stroke="var(--amber)" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/></g>
<g transform="translate(-31.52,7.05)"><text x="302" y="36" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">真值 0.5</text></g>
<g transform="translate(-31.52,7.05)"><line x1="195.37" y1="246.06" x2="314.37" y2="246.06" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="195.37" y1="242.06" x2="195.37" y2="250.06" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="314.37" y1="242.06" x2="314.37" y2="250.06" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="254.87" cy="246.06" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="257.04" y1="236.15" x2="376.04" y2="236.15" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="257.04" y1="232.15" x2="257.04" y2="240.15" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="376.04" y1="232.15" x2="376.04" y2="240.15" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="316.54" cy="236.15" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="280.81" y1="226.25" x2="399.81" y2="226.25" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="280.81" y1="222.25" x2="280.81" y2="230.25" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="399.81" y1="222.25" x2="399.81" y2="230.25" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="340.31" cy="226.25" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="222.74" y1="216.34" x2="341.74" y2="216.34" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="222.74" y1="212.34" x2="222.74" y2="220.34" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="341.74" y1="212.34" x2="341.74" y2="220.34" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="282.24" cy="216.34" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="191.33" y1="206.44" x2="310.33" y2="206.44" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="191.33" y1="202.44" x2="191.33" y2="210.44" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="310.33" y1="202.44" x2="310.33" y2="210.44" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="250.83" cy="206.44" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="239.98" y1="196.53" x2="358.98" y2="196.53" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="239.98" y1="192.53" x2="239.98" y2="200.53" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="358.98" y1="192.53" x2="358.98" y2="200.53" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="299.48" cy="196.53" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="260.9" y1="186.63" x2="379.9" y2="186.63" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="260.9" y1="182.63" x2="260.9" y2="190.63" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="379.9" y1="182.63" x2="379.9" y2="190.63" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="320.4" cy="186.63" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="284.78" y1="176.72" x2="403.78" y2="176.72" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="284.78" y1="172.72" x2="284.78" y2="180.72" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="403.78" y1="172.72" x2="403.78" y2="180.72" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="344.28" cy="176.72" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="195.69" y1="166.82" x2="314.69" y2="166.82" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="195.69" y1="162.82" x2="195.69" y2="170.82" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="314.69" y1="162.82" x2="314.69" y2="170.82" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="255.19" cy="166.82" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="192.72" y1="156.91" x2="311.72" y2="156.91" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="192.72" y1="152.91" x2="192.72" y2="160.91" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="311.72" y1="152.91" x2="311.72" y2="160.91" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="252.22" cy="156.91" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="269.68" y1="147.01" x2="388.68" y2="147.01" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="269.68" y1="143.01" x2="269.68" y2="151.01" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="388.68" y1="143.01" x2="388.68" y2="151.01" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="329.18" cy="147.01" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="260.75" y1="137.1" x2="379.75" y2="137.1" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="260.75" y1="133.1" x2="260.75" y2="141.1" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="379.75" y1="133.1" x2="379.75" y2="141.1" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="320.25" cy="137.1" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="301.55" y1="127.2" x2="420.55" y2="127.2" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="301.55" y1="123.2" x2="301.55" y2="131.2" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="420.55" y1="123.2" x2="420.55" y2="131.2" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="361.05" cy="127.2" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="280.32" y1="117.3" x2="399.32" y2="117.3" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="280.32" y1="113.3" x2="280.32" y2="121.3" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="399.32" y1="113.3" x2="399.32" y2="121.3" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="339.82" cy="117.3" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="238.58" y1="107.39" x2="357.58" y2="107.39" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="238.58" y1="103.39" x2="238.58" y2="111.39" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="357.58" y1="103.39" x2="357.58" y2="111.39" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="298.08" cy="107.39" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="231.94" y1="97.49" x2="350.94" y2="97.49" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="231.94" y1="93.49" x2="231.94" y2="101.49" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="350.94" y1="93.49" x2="350.94" y2="101.49" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="291.44" cy="97.49" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="341.47" y1="87.58" x2="460.47" y2="87.58" stroke="var(--amber)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="341.47" y1="83.58" x2="341.47" y2="91.58" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="460.47" y1="83.58" x2="460.47" y2="91.58" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="400.97" cy="87.58" r="2.4" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="231.38" y1="77.68" x2="350.38" y2="77.68" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="231.38" y1="73.68" x2="231.38" y2="81.68" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="350.38" y1="73.68" x2="350.38" y2="81.68" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="290.88" cy="77.68" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="212.28" y1="67.77" x2="331.28" y2="67.77" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="212.28" y1="63.77" x2="212.28" y2="71.77" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="331.28" y1="63.77" x2="331.28" y2="71.77" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="271.78" cy="67.77" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><line x1="198.67" y1="57.87" x2="317.67" y2="57.87" stroke="var(--accent)" stroke-width="2" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="198.67" y1="53.87" x2="198.67" y2="61.87" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><line x1="317.67" y1="53.87" x2="317.67" y2="61.87" stroke="var(--accent)" stroke-width="1.4" stroke-linecap="round"/></g>
<g transform="translate(-31.52,7.05)"><circle cx="258.17" cy="57.87" r="2.4" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-31.52,7.05)"><text x="99" y="152.95" font-size="11" fill="var(--muted)" stroke="none" text-anchor="end">20 次抽样</text></g>
<g transform="translate(-31.52,7.05)"><text x="300" y="276" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">20 条区间里有 1 条没盖住真值——95% 说的就是这个长期比例</text></g>
<g transform="translate(-31.52,7.05)"><text x="300" y="300" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">对已经算出来的某一条区间，真值要么在里面要么不在，没有「95% 的概率」</text></g></svg>
```

```math
label: 正态总体均值的置信区间（方差已知）
\bar X\pm z_{\alpha/2}\frac{\sigma}{\sqrt n}
```

```example
title: 求泊松参数的矩估计
step: 泊松分布 $E(X)=\lambda$
step: 样本均值 $\bar X$ 是总体均值估计
answer: $\hat\lambda=\bar X$
```

## 三、假设检验

```defs
定义 | 原假设 | 待检验的陈述 $H_0$
定义 | 备择假设 | 与原假设对立的 $H_1$
定义 | 显著性水平 | 允许的错误拒绝概率 $\alpha$
定义 | p 值 | 在原假设成立时，观察到当前或更极端样本的概率
注意 | 判别 | p 值小于 $\alpha$ 时拒绝原假设
```

```math
label: 检验的判定规则
p<\alpha\ \Rightarrow\ \text{拒绝 }H_0;\qquad p\ge\alpha\ \Rightarrow\ \text{不拒绝 }H_0
```

```example
title: 一次单侧检验
step: $H_0:\mu=100$，$H_1:\mu>100$，显著性水平 $0.05$
step: 抽样得 $\bar X=103$，计算检验统计量
step: 若对应 p 值为 $0.01<0.05$
answer: 拒绝原假设，认为均值显著大于 100
```

> [!CAUTION] 「不拒绝」不等于「接受」
> p 值大于 $\alpha$ 只说明证据不足，不能证明原假设为真。统计结论的措辞要准确。

## 四、估计与检验的两套语言

统计推断只有两件事：**猜参数**和**判真假**。

```defs
矩估计 | 用样本矩替换总体矩 | 简单，可能不唯一
极大似然 | 选使样本出现概率最大的参数 | 通常更有效，需求导
置信区间 | 以 $1-\alpha$ 的概率覆盖真值 | 不是「真值落在这里的概率」
假设检验 | 在原假设下算统计量，看是否落入拒绝域 | 控制第一类错误
```

```math
label: 正态总体均值的区间估计（$\sigma$ 未知）
\bar X\pm t_{\alpha/2}(n-1)\frac{S}{\sqrt n}
```

两类错误的 trade-off：

|  | 实际 $H_0$ 真 | 实际 $H_0$ 假 |
| --- | --- | --- |
| 判不拒绝 | 正确 | 第二类错误 $\beta$ |
| 判拒绝 | 第一类错误 $\alpha$ | 正确（功效 $1-\beta$） |

```example
title: 极大似然一步到位
step: 样本 $x_1..x_n$ 来自 $E(\lambda)$，似然 $L=\lambda^ne^{-\lambda\sum x_i}$
step: 取对数：$\ln L=n\ln\lambda-\lambda\sum x_i$
step: 求导置零：$n/\lambda-\sum x_i=0$
answer: $\hat\lambda=1/\bar x$（正好是矩估计）
```

- $p$ 值不是「$H_0$ 为真的概率」，是「$H_0$ 为真时出现这么极端结果的概率」。
- 置信区间变窄的代价是置信度下降，二者不可兼得。

**无偏和有效是两个不同的标准，而且常常要取舍。**

```example
title: 样本方差分母为什么是 n−1
step: 若用 $\tilde S^2=\dfrac1n\sum(X_i-\bar X)^2$，可以算出 $E(\tilde S^2)=\dfrac{n-1}{n}\sigma^2$
step: 系统性地偏小——因为 $\bar X$ 是从数据里估的，它比真 $\mu$ 更贴近样本
step: 乘上 $\dfrac{n}{n-1}$ 修正，得 $S^2=\dfrac{1}{n-1}\sum(X_i-\bar X)^2$，此时 $E(S^2)=\sigma^2$
answer: $n-1$ 叫自由度：$n$ 个偏差里有一个被 $\sum(X_i-\bar X)=0$ 约束掉了
```

**$n=10$ 时，用 $n$ 当分母会系统性低估方差 10%**；$n=100$ 时低估 1%。**小样本时这个修正很要紧，大样本时无所谓。**

**但无偏不等于更好。** 均方误差把两件事合在一起看：

$$\operatorname{MSE}=\underbrace{\text{偏差}^2}_{\text{系统性错}}+\underbrace{\text{方差}}_{\text{不稳定}}$$

```text
无偏估计：偏差 = 0，但方差可能很大
有偏估计：允许一点偏差，换来方差大幅下降，MSE 反而更小
```

**岭回归就是这么做的**：给最小二乘加一个惩罚项，估计变得有偏，但在共线性严重时方差降得多，总误差更小。**机器学习里的"偏差-方差权衡"，源头就在这里。**

**假设检验那边，两类错误也有同样的取舍：**

| | 含义 | 控制手段 |
| --- | --- | --- |
| 第一类错误 $\alpha$ | 真的没效果，却说有 | 直接设定，通常 0.05 |
| 第二类错误 $\beta$ | 真的有效果，却没发现 | 靠加大样本量降低 |

**$\alpha$ 定小了 $\beta$ 就上去**，这不是能同时优化的两件事。**唯一能同时改善两者的办法是增加样本量**——这就是做实验前要算样本量的原因。

## 五、自测清单

- [ ] 能分别写出矩估计与极大似然估计的步骤
- [ ] 能解释 $p$ 值的正确含义，并说明它不是什么
- [ ] 能说清第一类错误、第二类错误与样本量的关系

```quiz
choice | p 值小于显著性水平时应 | 拒绝原假设 ;; 接受原假设 ;; 无法判断 ;; 增大样本 | A | p 值小说明样本在原假设下很反常。
blank | 样本均值的方差等于 | $\sigma^2/n$ ;; sigma平方除以n | 总体方差除以样本量。
self | 说明置信区间中「95%置信」的正确含义 | 重复抽样构造的区间中约 95% 会覆盖真参数 | 不是「参数有 95% 概率落在某个固定区间」。
```
