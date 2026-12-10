---
level: 核心
summary: 条件概率、乘法公式、全概率公式、贝叶斯公式与事件独立性。
tags: [条件概率, 贝叶斯, 独立性]
---

# 条件概率与独立性

> [!ABSTRACT]
> - 条件概率是在已知 B 发生的条件下，A 发生的概率。
> - 全概率公式「由原因推结果」，贝叶斯公式「由结果推原因」。
> - 独立与互斥是完全不同的概念。

## 一、条件概率与乘法公式

```defs
定义 | 条件概率 | $P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}$，要求 $P(B)>0$
定义 | 乘法公式 | $P(A\cap B)=P(B)P(A\mid B)$
注意 | 样本空间缩小 | 条件概率相当于把样本空间缩小到 B 中
```

```math
label: 条件概率的两种算法
P(A\mid B)=\frac{P(A\cap B)}{P(B)}\quad\text{或}\quad \frac{B\text{ 中有利样本点数}}{B\text{ 中样本点总数}}
```

```example
title: 用缩小样本空间算条件概率
step: 掷一枚骰子，已知点数为偶数，求点数为 2 的概率
step: 原样本空间 $\{1,\ldots,6\}$，条件下缩小为 $\{2,4,6\}$
step: 有利结果只有 2，一个样本点
answer: $P(2\mid \text{偶数})=1/3$
```

## 二、全概率与贝叶斯公式

```defs
定义 | 完备事件组 | 事件 $B_1,\ldots,B_n$ 两两互斥，且并集为 $\Omega$
定理 | 全概率公式 | $P(A)=\sum P(B_i)P(A\mid B_i)$
定理 | 贝叶斯公式 | $P(B_j\mid A)=\dfrac{P(B_j)P(A\mid B_j)}{\sum P(B_i)P(A\mid B_i)}$
注意 | 方向 | 全概率从「原因」到「结果」，贝叶斯从「结果」反推「原因」
```

```math
label: 两个公式对照
P(A)=\sum_{i}P(B_i)P(A\mid B_i),\qquad P(B_j\mid A)=\frac{P(B_j)P(A\mid B_j)}{P(A)}
```

```example
title: 用贝叶斯公式求后验概率
step: 某病患病率 $1\%$，检测准确率 $99\%$（患病时阳性率，健康时阴性率都是 $99\%$）
step: 设 $D$ 为患病，$T$ 为阳性。$P(D)=0.01$，$P(T\mid D)=0.99$，$P(T\mid\overline D)=0.01$
step: 全概率：$P(T)=0.01\times0.99+0.99\times0.01=0.0198$
step: 贝叶斯：$P(D\mid T)=\dfrac{0.01\times0.99}{0.0198}=0.5$
answer: 检测阳性后，实际患病的概率只有 $50\%$
```

> [!TIP] 基础概率不能忘
> 上面的例子说明：当疾病本身很罕见时，即使检测很准，阳性结果也不一定代表真的患病。忽略基础概率是常见直觉错误。

## 三、独立性

```defs
定义 | 独立性 | $A,B$ 独立当且仅当 $P(A\cap B)=P(A)P(B)$
注意 | 与互斥区别 | 互斥是 $A\cap B=\varnothing$；独立是概率相乘
注意 | 独立可不互斥 | 若 $P(A),P(B)>0$，互斥事件一定不独立
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 571.78 318.27" width="571.78" height="318.27" style="max-width:571.78px"><g transform="translate(-32.76,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">把人群画成方块，贝叶斯就是在数面积</text></g>
<g transform="translate(-32.76,7.05)"><rect x="60" y="46" width="300" height="210" fill="none" stroke="var(--border-strong)" stroke-width="1.5"/></g>
<g transform="translate(-32.76,7.05)"><rect x="60" y="46" width="18" height="210" fill="var(--accent)" opacity="0.18" stroke="none"/></g>
<g transform="translate(-32.76,7.05)"><rect x="60" y="46" width="18" height="207.9" fill="var(--accent)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-32.76,7.05)"><rect x="78" y="46" width="282" height="10.5" fill="var(--amber)" opacity="0.55" stroke="none"/></g>
<g transform="translate(-32.76,7.05)"><text x="69" y="274" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">患病 1%</text></g>
<g transform="translate(-32.76,7.05)"><text x="219" y="274" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle" font-weight="600">健康 99%</text></g>
<g transform="translate(-32.76,7.05)"><text x="374" y="54" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">阳性</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="70" font-size="12.5" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">1000 人里：</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="98" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">真阳性</text></g>
<g transform="translate(-32.76,7.05)"><text x="474" y="98" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">10 × 99% ≈ 9.9 人</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="124" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="start" font-weight="600">假阳性</text></g>
<g transform="translate(-32.76,7.05)"><text x="474" y="124" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">990 × 5% ≈ 49.5 人</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="150" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">阳性合计</text></g>
<g transform="translate(-32.76,7.05)"><text x="474" y="150" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">约 59.4 人</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="186" font-size="12" fill="var(--text)" stroke="none" text-anchor="start" font-weight="600">P(患病 | 阳性)</text></g>
<g transform="translate(-32.76,7.05)"><text x="390" y="208" font-size="13" fill="var(--accent)" stroke="none" text-anchor="start" font-weight="600">= 9.9 / 59.4 ≈ 17%</text></g>
<g transform="translate(-32.76,7.05)"><text x="300" y="292" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">基础患病率只有 1% 时，假阳性的人数压倒真阳性——这是直觉最容易错的地方</text></g></svg>
```

```math
label: 独立事件的性质
A\perp B\ \Longleftrightarrow\ P(A\cap B)=P(A)P(B)\ \Longleftrightarrow\ P(A\mid B)=P(A)
```

> [!CAUTION] 三事件独立要小心
> 两两独立不一定推出相互独立。相互独立需要验证所有子集都满足乘积等式。

## 四、全概率与贝叶斯的树图法

条件概率的所有计算都可以画成一棵树：**先分支（原因），再挂概率（条件概率）**，路径相乘、同层相加。

```math
label: 全概率与贝叶斯
P(B)=\sum_i P(A_i)P(B\mid A_i);\qquad
P(A_i\mid B)=\frac{P(A_i)P(B\mid A_i)}{\sum_j P(A_j)P(B\mid A_j)}
```

```example
title: 阳性检测的「假阳性陷阱」
step: 患病率 $0.1\%$，检出率 $99\%$，误检率 $5\%$
step: $P(+)=0.001\times0.99+0.999\times0.05\approx0.0509$
step: $P(\text{病}\mid+)=\dfrac{0.00099}{0.0509}\approx1.9\%$
answer: 检测阳性也只有约 2% 真的患病——基率压倒准确率
```

> [!TIP] 贝叶斯就是「更新」
> 先验 $P(A_i)$ 乘上似然 $P(B\mid A_i)$ 再归一化，得到后验。样本越多，后验越集中，这就是机器学习里贝叶斯更新的原型。

- 分母是「全概率」，分子是「其中一条路径」，结构别记反。
- 条件概率也是概率，满足同样的公理，可以继续条件化。

**那个 17% 的结果值得再往下推一层：检测再准也救不了低患病率。**

```example
title: 把灵敏度提到 99.9%，结果会好多少
step: 患病率仍 1%，1000 人中患病 10 人
step: 真阳性：$10\times 0.999\approx 10$ 人
step: 假阳性：$990\times 0.05\approx 49.5$ 人（特异度没变）
step: $P(\text{患病}\mid\text{阳性})=10/59.5\approx 16.8\%$
answer: 几乎没变。瓶颈不在灵敏度，在**假阳性率**
```

**把特异度从 95% 提到 99%（假阳性率 5% → 1%）：**

```text
真阳性 9.9 人，假阳性 990 × 1% = 9.9 人
P(患病|阳性) = 9.9 / 19.8 = 50%
```

**同样是提高一个指标，效果差了三倍。** 这解释了筛查设计里的一条原则：**在低发病率人群里，降低假阳性比提高灵敏度重要得多。**

**换个角度看，用「似然比」更快：**

$$\frac{P(D\mid +)}{P(\bar D\mid +)}=\underbrace{\frac{P(D)}{P(\bar D)}}_{\text{先验几率}}\times\underbrace{\frac{P(+\mid D)}{P(+\mid \bar D)}}_{\text{似然比}}$$

```text
先验几率 = 1:99
似然比 = 0.99 / 0.05 ≈ 19.8
后验几率 = 19.8 : 99 ≈ 1 : 5  →  概率 1/6 ≈ 17%  ✓
```

**几率形式的贝叶斯只要一次乘法**，不用算全概率那个分母。多次独立证据时更明显：**似然比直接连乘，而每次都写全概率公式会很啰嗦。**

**最后一条实际建议**：看到「检测准确率 99%」这种说法要追问是灵敏度还是特异度——**它们在低患病率下的作用完全不对称。**

## 五、自测清单

- [ ] 能用树图写出全概率公式与贝叶斯公式的分母、分子
- [ ] 能算「检测阳性后真正患病」的概率并解释基率的影响
- [ ] 能说明条件概率为什么也满足概率的三条公理

```quiz
choice | 若 $A$ 与 $B$ 互斥且概率都大于零，则它们 | 一定独立 ;; 一定不独立 ;; 可能独立 ;; 无法判断 | B | 互斥时 $P(A\cap B)=0\ne P(A)P(B)$，所以不独立。
blank | 条件概率公式 $P(A\|B)=$ | $P(A\cap B)/P(B)$ ;; P(AB)/P(B) | 分母是已知事件发生概率。
self | 说出全概率公式与贝叶斯公式的方向区别 | 全概率由原因推结果，贝叶斯由结果反推原因 | 贝叶斯分母正是全概率公式的结果。
```
