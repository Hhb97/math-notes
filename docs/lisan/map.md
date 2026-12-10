---
level: 核心
summary: 离散数学题型地图：逻辑、集合、关系、图论与计数各自的方法入口。
tags: [题型, 方法, 复习]
---

# 离散题型地图

> [!ABSTRACT]
> - 离散数学的题目通常很「短」，但要求定义用得准。
> - 先判断板块，再选工具：真值表、文氏图、关系图、握手定理、乘法原理。
> - 证明题按定义展开，计数题按分类分步。

## 一、逻辑与集合

```defs
方法 | 逻辑等值判定 | 列真值表最稳；熟记德摩根律、蕴含等值式可加速
方法 | 量词否定 | 量词互换，否定移到谓词前
方法 | 集合计数 | 画文氏图，用容斥公式处理重叠
注意 | 论域 | 谓词逻辑题先确认论域，否则无法判断真假
```

```math
label: 两个最常用的逻辑等值式
\neg(p\lor q)\Leftrightarrow\neg p\land\neg q,\qquad \neg\forall xP(x)\Leftrightarrow\exists x\neg P(x)
```

| 题目特征 | 优先方法 |
| --- | --- |
| 判断两个公式是否等值 | 真值表 |
| 否定一个带量词的句子 | 量词互换 + 内部否定 |
| 两个集合重叠计数 | 容斥原理 |
| 判断关系性质 | 逐条检查五个性质 |

## 二、关系与图论

```defs
方法 | 关系性质 | 自反看对角线，对称看矩阵转置，传递看复合
方法 | 连通性 | 看任意两点是否有通路；有向图要分强连通与单向连通
方法 | 树判定 | 连通 + 边数 $n-1$ + 无回路，任取两个即可推出第三个
注意 | 欧拉与哈密顿 | 欧拉管边，哈密顿管点
```

```example
title: 一道图论综合题
step: 连通图有 8 个顶点，每个顶点度数为 3
step: 由握手定理，度数和为 24，边数为 12
step: 所有度数为奇数（3 个），有 8 个奇数度顶点
step: 奇数度顶点数不为 0 或 2，所以不存在欧拉回路或欧拉通路
answer: 边数 12，且不能一笔画
```

## 三、计数与递推

```defs
方法 | 计数起步 | 先判断「分类」还是「分步」，再判断「有序」还是「无序」
方法 | 递推建模 | 按最后一步分类，写出 $a_n$ 与更小项的关系
注意 | 初始条件 | 递推式与初始条件要配套
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 452 352.27" width="452" height="352.27" style="max-width:452px"><g transform="translate(-32,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">离散题的分流：先认对象，再选工具</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="46" width="192" height="42" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="144" y="71.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">出现「所有 / 存在」</text></g>
<g transform="translate(-32,7.05)"><line x1="244" y1="67" x2="268.75" y2="67" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 274 67 L 267.5 69.6 L 267.5 64.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="284" y="72" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">翻成量词，注意否定要换量词</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="98" width="192" height="42" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="144" y="123.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">出现「有多少种」</text></g>
<g transform="translate(-32,7.05)"><line x1="244" y1="119" x2="268.75" y2="119" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 274 119 L 267.5 121.6 L 267.5 116.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="284" y="124" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">先判顺序和重复，再套计数公式</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="150" width="192" height="42" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="144" y="175.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">出现「能否连通 / 最短」</text></g>
<g transform="translate(-32,7.05)"><line x1="244" y1="171" x2="268.75" y2="171" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 274 171 L 267.5 173.6 L 267.5 168.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="284" y="176" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">画成图，数度数或跑 BFS</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="202" width="192" height="42" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="144" y="227.03" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">出现「第 n 项」</text></g>
<g transform="translate(-32,7.05)"><line x1="244" y1="223" x2="268.75" y2="223" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 274 223 L 267.5 225.6 L 267.5 220.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="284" y="228" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">写递推，再解特征方程或用生成函数</text></g>
<g transform="translate(-32,7.05)"><rect x="48" y="254" width="192" height="42" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-32,7.05)"><text x="144" y="279.02" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">出现「证明不可能」</text></g>
<g transform="translate(-32,7.05)"><line x1="244" y1="275" x2="268.75" y2="275" stroke="var(--muted)" stroke-width="1.3" stroke-linecap="round"/></g>
<g transform="translate(-32,7.05)"><path d="M 274 275 L 267.5 277.6 L 267.5 272.4 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-32,7.05)"><text x="284" y="280" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">反证、抽屉、不变量，三选一</text></g>
<g transform="translate(-32,7.05)"><text x="300" y="326" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">最后一行最常被忘：「证明做不到」几乎总是找一个不变量</text></g></svg>
```

> [!CAUTION] 别把「至少」当成「恰好」
> 「至少一人」通常用补集计数：总数减去「一人都没有」的情况。直接分类容易漏算或重复。

## 四、离散大题的判断树

离散题型的共同点是**先归类，再选工具**：

```defs
计数题 | 问「有多少」 | 排列组合、容斥、隔板、递推
存在性 | 问「有没有」 | 构造、鸽巢、Hall 定理、反证
结构题 | 问「是什么形状」 | 图论、偏序、代数结构
证明题 | 问「为什么」 | 归纳、反证、构造、分类讨论
```

```math
label: 三条「一眼看出」的判据
\text{奇度点偶数个}\Rightarrow\text{欧拉回路候选};\qquad
|E|>|V|-1\Rightarrow\text{有回路};\qquad
n+1\text{ 个物体}\Rightarrow\text{鸽巢}
```

> [!CAUTION] 别急着算
> 离散题最大的失分不是算错，而是**模型建错**：把「不同球」当「相同球」、把「有序」当「无序」。花 30 秒确认模型，能省 10 分钟。

- 大题先画图、列表，把抽象条件变成可见结构。
- 证明题写清「用哪种方法、对什么量归纳」再动笔。

**最后那类「证明不可能」最需要练，给三个常用不变量。**

```example
title: 残缺棋盘的多米诺覆盖
step: 8×8 棋盘去掉对角两个格，能否用 31 个 1×2 多米诺骨牌铺满？
step: 染色：按国际象棋黑白相间染，对角两格**同色**
step: 去掉后剩 32 个一色、30 个另一色
step: 每块骨牌必定盖住一黑一白，31 块盖住 31 黑 31 白
answer: 32 ≠ 31，不可能。这个"黑白数量差"就是不变量
```

**三类最常见的不变量：**

| 不变量 | 典型题面 | 怎么找 |
| --- | --- | --- |
| **奇偶性** | 翻硬币、走棋盘、交换位置 | 看每步操作改变了什么的奇偶 |
| **染色 / 分类计数** | 铺砖、覆盖、填格 | 给格子染色，数各色的数量 |
| **某个量单调不增** | 排序、归约、游戏必胜 | 构造一个只减不增的整数量 |

```example
title: 第三类的一个例子：15 数码问题
step: 把空格看作第 16 块，定义「逆序数 + 空格所在行」的奇偶
step: 每次滑动：横移不改变逆序数，纵移改变逆序数 ±3 或 ±1 且行数变 1
step: 可以验证这个组合量的奇偶**永远不变**
answer: 所以只有一半的初始局面可以还原——另一半不是你没找到方法，是真的不可能
```

**找不变量的通用思路：问「每一步操作保持了什么不变」。** 操作能改变很多东西，但总有一两个量纹丝不动；找到它，再证明起点和终点的这个量不同，就完成了不可能性证明。

## 五、自测清单

- [ ] 能根据「有多少 / 有没有 / 什么结构 / 为什么」把题目归到四类之一
- [ ] 能在动笔前用一句话说清自己选的模型（球是否相同、是否有序）
- [ ] 能识别题目里暗示鸽巢、握手定理、Hall 定理的关键词

```quiz
choice | 判断两个命题公式是否等值，最稳妥的方法是 | 代入一个值试试 ;; 列真值表 ;; 看长度 ;; 凭直觉 | B | 真值表覆盖所有赋值，结论可靠。
blank | 树的边数等于顶点数 | 减一 ;; n-1 | 这是树最基本的计数性质。
self | 说出「分类用加法、分步用乘法」的判断方法 | 若几类办法各自都能独立完成，用加法；若必须依次完成各步骤，用乘法 | 用选代表和穿衣搭配举例即可。
```
