---
level: 核心
summary: 把 70 篇笔记收成三张表：知识地图、题型对照、错题清单，以及考前两周的时间分配。
tags: [复习, 知识地图, 错题, 考试]
---

# 期末复习：把笔记收成一张图

> [!ABSTRACT]
> - 复习不是重读，而是**压缩**：把一篇笔记压成一句话，把一科压成一张表。
> - 三张表最有用：知识地图（有什么）、题型对照（怎么用）、错题清单（哪儿错）。
> - 考前两周的重点不是学新的，而是把已会的变成「不会错」。

## 一、第一张表：知识地图

把每科的主线画成一条链，每个节点写**一句话定义 + 一个典型问题**。

```defs
高数 | 极限 → 连续 → 导数 → 积分 → 级数 / 多元 → 场论 | 主线是「逼近」
线代 | 方程组 → 矩阵 → 秩 → 空间 → 特征值 → 分解 | 主线是「结构」
离散 | 逻辑 → 集合 → 关系 → 图 → 计数 → 归纳 | 主线是「构造与计数」
概率 | 样本空间 → 条件 → 分布 → 数字特征 → 极限定理 | 主线是「不确定性量化」
```

```math
label: 一张地图的检验标准
\text{能不看笔记，从任一节点说出「它从哪来、到哪去、解决什么问题」}
```

如果你做不到，说明这一块还只是「认得」，不是「掌握」。

> [!TIP] 画地图的正确顺序
> 先默写，再对照笔记补漏。直接抄目录没有用——抄的过程不产生检索。

## 二、第二张表：题型对照

每个题型写成「看到什么 → 用什么」的两列：

| 看到 | 用什么 |
| --- | --- |
| 求 $\dfrac00$ 型极限，含三角函数 | 等价无穷小或泰勒展开 |
| 含参数的方程组解的个数 | 比较 $r(A)$ 与 $r(A\vert b)$ |
| 证明不等式 | 构造函数 + 单调性 + 端点值 |
| 求 $A^n$ | 秩一分解 / 对角化 / Jordan |
| 「至少一个」 | 补集 + 容斥 |
| 「已知结果反推原因」 | 贝叶斯公式 |
| 「有多少种」 | 先判模型（可重 / 有序） |

```math
label: 题型对照的用法
\text{读题 }30\text{ 秒}\to\text{说出题型}\to\text{写出第一步}\to\text{再动笔}
```

> [!CAUTION] 只背公式不建对照表
> 公式会忘，但「看到什么该想到什么」的判断力更持久。复习时优先练判断，而不是背结论。

## 三、第三张表：错题清单

错题本不是抄题，而是记录三件事：

```defs
错因 | 计算 / 条件 / 概念 / 读题 | 分类统计才能发现系统性弱点
卡点 | 当时卡在哪一步 | 下次遇到同类题的突破口
一句话 | 用一句话总结「以后怎么办」 | 例：「看到绝对值先分区间」
```

每周统计一次错因分布：如果 60% 是「条件漏看」，那复习重点应该是审题训练，而不是多刷题。

```example
title: 一条错题记录长什么样
step: 题目：求 $y=x^3-3x$ 在 $[-2,2]$ 上的最值
step: 我的答案：驻点 $x=\pm1$，算出 $-2$ 与 $2$，漏了端点
step: 错因分类：条件（忘了端点也要比较）
step: 一句话总结：「闭区间求最值，必查端点与不可导点」
answer: 下次遇到「闭区间 + 最值」，先列候选点清单再算
```

> [!TIP] 错题要「重做」不要「重看」
> 遮住答案重做一遍，做对了才算过关。重看会产生「我会了」的错觉。

## 四、考前两周怎么排

| 时间 | 做什么 | 目标 |
| --- | --- | --- |
| 第 14–10 天 | 过知识地图，补缺口 | 每科地图能默写 |
| 第 9–6 天 | 按题型专项练，一天一类 | 每类题能写出第一步 |
| 第 5–3 天 | 整套限时训练 | 时间分配与检查流程成型 |
| 第 2–1 天 | 只看错题清单与公式表 | 不引入新内容 |
| 考前 | 睡够，不做新题 | 状态优先 |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 502.71 316.27" width="502.71" height="316.27" style="max-width:502.71px"><g transform="translate(-45.29,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">每次复习，遗忘曲线都变得更平</text></g>
<g transform="translate(-45.29,7.05)"><line x1="66" y1="238" x2="532" y2="238" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><line x1="66" y1="238" x2="66" y2="42" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><path d="M 532 238 L 525.5 240.6 L 525.5 235.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><path d="M 66 42 L 68.6 48.5 L 63.4 48.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><text x="530" y="258" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">天</text></g>
<g transform="translate(-45.29,7.05)"><text x="75" y="38" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">记得住的比例</text></g>
<g transform="translate(-45.29,7.05)"><path d="M 66 59.82 L 69.64 88.96 L 73.28 113.33 L 76.92 133.72 L 80.56 150.77" fill="none" stroke="var(--muted)" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><path d="M 80.56 59.82 L 84.2 73.21 L 87.84 85.59 L 91.48 97.05 L 95.12 107.64 L 98.77 117.44 L 102.41 126.5 L 106.05 134.88 L 109.69 142.63" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><line x1="80.56" y1="150.77" x2="80.56" y2="59.82" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/></g>
<g transform="translate(-45.29,7.05)"><circle cx="80.56" cy="59.82" r="3" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><text x="80.56" y="49.13" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">D+1</text></g>
<g transform="translate(-45.29,7.05)"><path d="M 109.69 59.82 L 113.33 66.07 L 116.97 72.1 L 120.61 77.92 L 124.25 83.54 L 127.89 88.96 L 131.53 94.19 L 135.17 99.23 L 138.81 104.1 L 142.45 108.8 L 146.09 113.33 L 149.73 117.7 L 153.38 121.93 L 157.02 126 L 160.66 129.93 L 164.3 133.72 L 167.94 137.38" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><line x1="109.69" y1="142.63" x2="109.69" y2="59.82" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/></g>
<g transform="translate(-45.29,7.05)"><circle cx="109.69" cy="59.82" r="3" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><text x="109.69" y="49.13" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">D+3</text></g>
<g transform="translate(-45.29,7.05)"><path d="M 167.94 59.82 L 171.58 62.97 L 175.22 66.07 L 178.86 69.11 L 182.5 72.1 L 186.14 75.04 L 189.78 77.92 L 193.42 80.76 L 197.06 83.54 L 200.7 86.27 L 204.34 88.96 L 207.98 91.6 L 211.62 94.19 L 215.27 96.73 L 218.91 99.23 L 222.55 101.69 L 226.19 104.1 L 229.83 106.47 L 233.47 108.8 L 237.11 111.08 L 240.75 113.33 L 244.39 115.54 L 248.03 117.7 L 251.67 119.83 L 255.31 121.93 L 258.95 123.98 L 262.59 126 L 266.23 127.98 L 269.88 129.93" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><line x1="167.94" y1="137.38" x2="167.94" y2="59.82" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/></g>
<g transform="translate(-45.29,7.05)"><circle cx="167.94" cy="59.82" r="3" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><text x="167.94" y="49.13" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">D+7</text></g>
<g transform="translate(-45.29,7.05)"><path d="M 269.88 59.82 L 273.52 61.4 L 277.16 62.97 L 280.8 64.53 L 284.44 66.07 L 288.08 67.6 L 291.72 69.11 L 295.36 70.61 L 299 72.1 L 302.64 73.58 L 306.28 75.04 L 309.92 76.49 L 313.56 77.92 L 317.2 79.34 L 320.84 80.76 L 324.48 82.15 L 328.12 83.54 L 331.77 84.91 L 335.41 86.27 L 339.05 87.62 L 342.69 88.96 L 346.33 90.28 L 349.97 91.6 L 353.61 92.9 L 357.25 94.19 L 360.89 95.46 L 364.53 96.73 L 368.17 97.99 L 371.81 99.23 L 375.45 100.47 L 379.09 101.69 L 382.73 102.9 L 386.38 104.1 L 390.02 105.29 L 393.66 106.47 L 397.3 107.64 L 400.94 108.8 L 404.58 109.95 L 408.22 111.08 L 411.86 112.21 L 415.5 113.33 L 419.14 114.44 L 422.78 115.54 L 426.42 116.63 L 430.06 117.7 L 433.7 118.77 L 437.34 119.83 L 440.98 120.88 L 444.62 121.93 L 448.27 122.96 L 451.91 123.98 L 455.55 124.99 L 459.19 126 L 462.83 126.99 L 466.47 127.98 L 470.11 128.96 L 473.75 129.93 L 477.39 130.89 L 481.03 131.84 L 484.67 132.78 L 488.31 133.72 L 491.95 134.65 L 495.59 135.56 L 499.23 136.48 L 502.88 137.38 L 506.52 138.27 L 510.16 139.16 L 513.8 140.04 L 517.44 140.91 L 521.08 141.77 L 524.72 142.63" fill="none" stroke="var(--accent)" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-45.29,7.05)"><line x1="269.88" y1="129.93" x2="269.88" y2="59.82" stroke="var(--amber)" stroke-width="1.4" stroke-linecap="round" stroke-dasharray="4 3"/></g>
<g transform="translate(-45.29,7.05)"><circle cx="269.88" cy="59.82" r="3" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-45.29,7.05)"><text x="269.88" y="49.13" font-size="10.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">D+14</text></g>
<g transform="translate(-45.29,7.05)"><line x1="66" y1="148.91" x2="532" y2="148.91" stroke="var(--border)" stroke-width="1" stroke-linecap="round" stroke-dasharray="4 4"/></g>
<g transform="translate(-45.29,7.05)"><text x="517.44" y="141.78" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="end">一半</text></g>
<g transform="translate(-45.29,7.05)"><text x="98.04" y="202.36" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">第一次</text></g>
<g transform="translate(-45.29,7.05)"><text x="98.04" y="220.18" font-size="10.5" fill="var(--muted)" stroke="none" text-anchor="middle">一天半就忘一半</text></g>
<g transform="translate(-45.29,7.05)"><text x="415.5" y="109.71" font-size="11" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">最后一次：四周才掉一半</text></g>
<g transform="translate(-45.29,7.05)"><text x="300" y="266" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">1 / 3 / 7 / 14 / 30 天这组间隔，正是沿着曲线"快掉完时再推一把"</text></g>
<g transform="translate(-45.29,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">关键不是复习次数多，而是每次都卡在快忘的那个点上</text></g></svg>
```

> [!CAUTION] 最后一天别刷新题
> 新题做不出来只会打击信心。最后一天的任务是「确认已经会的不会错」。

## 五、考场上的检查流程

1. 先花 2 分钟通览全卷，标出必得分的题；
2. 按「稳 → 中 → 难」顺序做，卡住超过 5 分钟就跳；
3. 每道题算完做一次量纲 / 特值检查；
4. 留 10 分钟专查：条件有没有漏、结论有没有答非所问、抄写有没有错。

**把复习安排落到一张具体的时间表上。**

```example
title: 三周复习一章的间隔安排
step: D+0 第一次学完，当天晚上做一遍自测清单（这一步最省时也最有效）
step: D+1 回看错题，只看错的，约 15 分钟
step: D+3 不看笔记默写核心公式和定义，再对照
step: D+7 做一套综合题，混合本章和前面章节
step: D+14 / D+30 只扫自测清单，能答上就跳过
answer: 五次复习总计约 3 小时，比临考前集中 6 小时的留存率高得多
```

**为什么间隔重复有效？** 因为每次"快忘了又想起来"的过程，比"还记得时再看一遍"更能加固记忆。**复习得太频繁反而浪费——你还记着，提取没有难度，等于没练。**

**三种复习方式的效率差别很大：**

| 方式 | 相对效果 | 原因 |
| --- | --- | --- |
| 重读笔记 | 最低 | 熟悉感冒充了掌握感 |
| 画重点 / 做摘抄 | 偏低 | 仍然是被动输入 |
| **自测、默写、讲给别人** | **最高** | 强迫主动提取 |

**第一行的"熟悉感冒充掌握感"是复习里最大的陷阱**：翻过三遍的内容看起来都眼熟，但合上书写不出来。**自测清单的作用就是把这个幻觉戳破。**

**考前一周的分配建议：**

```text
40%  做整套真题，限时，模拟考场
30%  重做错题本上的题（只做错过的）
20%  扫各章自测清单，查漏
10%  整理公式卡片，考前最后一遍
```

**错题本的用法有个常见错误：抄一遍题目和答案。** 正确做法是**只记"当时为什么会错"**——是概念不清、是算错、还是读错题。**这三类的补救方式完全不同**，分不清就补不对。

## 六、自测清单

- [ ] 能说出间隔重复为什么比集中复习有效
- [ ] 能解释「重读笔记」为什么效率最低
- [ ] 能说出错题本该记什么（不是抄题和答案）

```quiz
choice | 考前最后一天最该做的是 | 只看错题清单与公式表 ;; 刷新题 ;; 从头重读笔记 ;; 做一套新卷子 | A | 最后一天的目标是稳定状态、巩固已会内容，新题只会增加焦虑。
blank | 复习时把每篇笔记压成一句话、每科压成一张表，这个动作的核心是 | 压缩 ;; 检索 ;; 归纳 | 压缩迫使你提炼主线，同时完成一次主动检索。 | 与「重读」相对。
self | 说明为什么「错题重做」比「错题重看」有效 | 重看只是识别（认得答案），重做需要独立检索与重建推理链，才能暴露是否真正掌握，符合「检索练习」的学习原理。 | 想想考试时需要什么能力。
```
