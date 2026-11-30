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

```math
label: 独立事件的性质
A\perp B\ \Longleftrightarrow\ P(A\cap B)=P(A)P(B)\ \Longleftrightarrow\ P(A\mid B)=P(A)
```

> [!CAUTION] 三事件独立要小心
> 两两独立不一定推出相互独立。相互独立需要验证所有子集都满足乘积等式。

```quiz
choice | 若 $A$ 与 $B$ 互斥且概率都大于零，则它们 | 一定独立 ;; 一定不独立 ;; 可能独立 ;; 无法判断 | B | 互斥时 $P(A\cap B)=0\ne P(A)P(B)$，所以不独立。
blank | 条件概率公式 $P(A\|B)=$ | $P(A\cap B)/P(B)$ ;; P(AB)/P(B) | 分母是已知事件发生概率。
self | 说出全概率公式与贝叶斯公式的方向区别 | 全概率由原因推结果，贝叶斯由结果反推原因 | 贝叶斯分母正是全概率公式的结果。
```
