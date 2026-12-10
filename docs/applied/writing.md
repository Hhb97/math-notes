---
level: 核心
summary: 把解答写得让人看得懂：符号约定、公式排版、证明结构，以及阅卷人最在意的三件事。
tags: [数学写作, 符号规范, 证明书写, 表达]
---

# 数学写作与符号规范

> [!ABSTRACT]
> - 数学写作的目标是**让读者能复现你的推理**，不是展示跳跃。
> - 符号一旦定义就不能改；量词、蕴含方向、等号的使用都有严格规矩。
> - 阅卷人只在意三件事：条件写清了吗、逻辑连得上吗、结论对得上题吗。

## 一、符号约定

```defs
变量 | 首次出现时说明含义与范围 | 「设 $x>0$ 为边长（单位：米）」
函数 | $f:A\to B$ 要写清定义域与陪域 | 避免「$f$ 在 $x=0$ 处」这种没头没尾的说法
等号 | 只在真的相等时用 | 计算过程中「$\Rightarrow$」与「$=$」不能混
蕴含 | $P\Rightarrow Q$ 表示「$P$ 成立则 $Q$ 成立」 | 反方向要另证
等价 | $\iff$ 表示双向 | 用错会把必要条件当充要条件
```

```math
label: 三种「连接词」的正确用法
A=B\ \text{（值相等）};\qquad
A\Rightarrow B\ \text{（推出）};\qquad
A\iff B\ \text{（等价）}
```

> [!CAUTION] 最容易被扣分的三个写法
> ① 一路用等号把「推导」串起来（$f'(x)=2x=2$，中间其实在代入）；② 把「存在」写成「任意」；③ 结论写「所以成立」但没说成立的是什么。

- 希腊字母不要混用：$\varepsilon$ 与 $\epsilon$、$\varphi$ 与 $\phi$ 在同一篇里要统一。
- 上下标含义固定：$x_i$ 是分量、$x^{(k)}$ 是迭代值，不要来回改。

## 二、公式排版

```defs
行内公式 | 用单个 $ 包裹 | 句子中间的符号，如「当 $x\to0$ 时」
独立公式 | 用两个 $ 包裹 | 需要强调或编号的关键式子
对齐 | 多行推导用 aligned 环境对齐等号 | 让「每一步变的是什么」一目了然
编号 | 后面要引用的式子才编号 | 避免满篇 (1)(2)(3)
```

```math
label: 对齐让推导可读
\begin{aligned}
f'(x)&=\lim_{h\to0}\frac{(x+h)^2-x^2}{h}\\
&=\lim_{h\to0}\frac{2xh+h^2}{h}\\
&=2x
\end{aligned}
```

对齐的意义在于：读者一眼能看出「每一步只改了一个地方」。如果一行里同时做了三件事，就该拆行。

> [!TIP] 一句话一行
> 一个公式只表达一个断言。把「求导 + 代入 + 化简」挤在一行，出错时自己也找不到。

## 三、证明的结构

```defs
开头 | 声明方法 | 「用反证法」「对 $n$ 归纳」
主体 | 逐步推理 | 每步给出依据（定义、定理名、已知条件）
结尾 | 明确结论 | 「与假设矛盾，故原命题成立」
引用 | 定理要写条件 | 「由拉格朗日中值定理（$f$ 在 $[a,b]$ 连续、$(a,b)$ 可导）」
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 457.63 350.27" width="457.63" height="350.27" style="max-width:457.63px"><g transform="translate(-38,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">一份能得分的证明长什么样</text></g>
<g transform="translate(-38,7.05)"><rect x="54" y="44" width="118" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-38,7.05)"><text x="113" y="70.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">已知 / 设</text></g>
<g transform="translate(-38,7.05)"><text x="186" y="72" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">把条件逐条写出，给每个对象一个符号</text></g>
<g transform="translate(-38,7.05)"><line x1="113" y1="88" x2="113" y2="93.5" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-38,7.05)"><path d="M 113 98 L 110.77 92.43 L 115.23 92.43 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-38,7.05)"><rect x="54" y="98" width="118" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-38,7.05)"><text x="113" y="124.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">要证</text></g>
<g transform="translate(-38,7.05)"><text x="186" y="126" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">把结论也写成符号，别只写"显然"</text></g>
<g transform="translate(-38,7.05)"><line x1="113" y1="142" x2="113" y2="147.5" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-38,7.05)"><path d="M 113 152 L 110.77 146.43 L 115.23 146.43 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-38,7.05)"><rect x="54" y="152" width="118" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-38,7.05)"><text x="113" y="178.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">思路一句话</text></g>
<g transform="translate(-38,7.05)"><text x="186" y="180" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">告诉读者你要干什么，比如"对 n 归纳"</text></g>
<g transform="translate(-38,7.05)"><line x1="113" y1="196" x2="113" y2="201.5" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-38,7.05)"><path d="M 113 206 L 110.77 200.43 L 115.23 200.43 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-38,7.05)"><rect x="54" y="206" width="118" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-38,7.05)"><text x="113" y="232.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">主体推导</text></g>
<g transform="translate(-38,7.05)"><text x="186" y="234" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">每一步注明依据：由哪条定理、哪个假设</text></g>
<g transform="translate(-38,7.05)"><line x1="113" y1="250" x2="113" y2="255.5" stroke="var(--muted)" stroke-width="1.2" stroke-linecap="round"/></g>
<g transform="translate(-38,7.05)"><path d="M 113 260 L 110.77 254.43 L 115.23 254.43 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-38,7.05)"><rect x="54" y="260" width="118" height="44" rx="9" fill="none" stroke="var(--teal)" stroke-width="1.5"/></g>
<g transform="translate(-38,7.05)"><text x="113" y="286.2" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">结论</text></g>
<g transform="translate(-38,7.05)"><text x="186" y="288" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="start">回到"要证"的那句话，明确收尾</text></g>
<g transform="translate(-38,7.05)"><text x="300" y="324" font-size="11.5" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">阅卷扣分最多的不是算错，是"跳步"——第四行每步写出依据能挡掉大半</text></g></svg>
```

证明里最常见的三个漏洞：

1. **循环论证**：用结论证结论，或归纳时没用归纳假设。
2. **条件缺失**：用了中值定理却没验证连续、可导。
3. **分类不全**：讨论 $x>0$ 与 $x<0$，漏了 $x=0$。

```example
title: 一段合格的证明长什么样
step: 命题：若 $f$ 在 $[0,1]$ 上连续且 $f(0)<0<f(1)$，则存在 $\xi$ 使 $f(\xi)=0$
step: 依据：$f$ 在闭区间上连续，可用介值定理
step: 由 $f(0)<0<f(1)$ 知 $0$ 介于两端函数值之间
step: 故存在 $\xi\in(0,1)$ 使 $f(\xi)=0$
answer: 每步都点明了依据，条件和结论都对得上
```

## 四、写作检查清单

| 检查项 | 自问 |
| --- | --- |
| 符号 | 每个字母第一次出现时定义了吗？ |
| 条件 | 用定理前，前提都验证了吗？ |
| 逻辑 | 每一步是「推出」还是「等价」？ |
| 结论 | 最后一句回答的是题目问的吗？ |
| 可读性 | 别人只看过程能不能复现？ |

> [!TIP] 三分钟复查法
> 写完后只做三件事：把条件逐条对照、把等号换成「推出」读一遍、把结论读一遍看是否回答了问题。

**同一个证明，写得好和写得差差在哪，对照着看。**

```example
title: 证明「若 n² 是偶数，则 n 是偶数」
step: 【差的写法】「显然 n 是偶数，因为奇数的平方是奇数。」
step: 　 问题：用了"奇数的平方是奇数"却没证，而且这几乎就是原命题的逆否
step: 【好的写法】设 $n$ 为整数，要证 $n^2$ 偶 $\Rightarrow$ $n$ 偶。用逆否命题
step: 　 设 $n$ 为奇数，则存在整数 $k$ 使 $n=2k+1$
step: 　 $n^2=4k^2+4k+1=2(2k^2+2k)+1$，形如 $2m+1$，为奇数
step: 　 逆否命题成立，故原命题成立
answer: 差别不在长度，在于每一步都能指出依据，而且说清了用的是哪种证法
```

**「显然」这个词的正确用法：只在读者能在一步之内自行补全时使用。** 如果你自己写下它时心里没底，那就是跳步。

**四个高频扣分点：**

| 问题 | 例子 | 怎么改 |
| --- | --- | --- |
| 符号未定义 | 突然出现一个 $k$ | 「存在整数 $k$ 使……」 |
| 量词不清 | 「对 $x$，有……」 | 写明「对任意」还是「存在」 |
| **循环论证** | 用结论证明结论 | 检查每条依据是否独立于结论 |
| 逆命题当原命题 | 证了 $Q\Rightarrow P$ 当成 $P\Rightarrow Q$ | 写完回头对一遍"要证"那句 |

**第三行最隐蔽。** 它常常伪装成"由定理 X 可知"，而定理 X 的证明又用了当前要证的命题。**检查方法：把依赖关系画成一张图，看有没有环。**

**排版上的三条，便宜又有效：**

```text
① 独立成行的公式用 display 模式，不要塞在行内
② 多步推导每步对齐等号，方便逐行核对
③ 关键结论加粗或单独成段，别埋在长段落中间
```

**第二条在手写时也适用**：等号对齐的推导，自己检查时快一倍，批改的人也更容易给分。

## 五、自测清单

- [ ] 能说出「显然」这个词什么时候可以用
- [ ] 能指出循环论证的检查办法
- [ ] 能列出一份证明该有的五个部分

```quiz
choice | 下列写法中规范的是 | 由 $f$ 在 $[a,b]$ 连续、在 $(a,b)$ 可导，据拉格朗日中值定理得…… ;; 由拉格朗日中值定理直接得…… ;; 因为 $f'=0$ 所以 $f$ 是常数 ;; 所以命题成立 | A | 使用定理必须写出它要求的条件，A 完整交代了连续与可导。
blank | 表示「当且仅当」的符号是 | \\iff ;; \\Leftrightarrow ;; ⇔ | 双向蕴含记作 $\\iff$ 或 $\\Leftrightarrow$。 | 双向箭头。
self | 说明为什么「一路用等号串起推导」是坏习惯 | 推导中的「代入」「取极限」不是相等关系，用等号会让读者误以为每步都在做恒等变形，出错时也无法定位。应改用 $\\Rightarrow$ 或分行书写。 | 想想等号和推出的区别。
```
