---
level: 核心
summary: 谓词逻辑：量词、谓词公式、量词否定与推理规则。
tags: [谓词逻辑, 量词, 核心]
---

# 谓词逻辑与量词

> [!ABSTRACT]
> - 命题逻辑把句子当整体，谓词逻辑能看清句子里的对象和性质。
> - 两个量词：$\forall$（任意）与 $\exists$（存在）。
> - 量词否定时，$\forall$ 与 $\exists$ 互换，否定移到里面。

## 一、谓词与量词

```defs
定义 | 谓词 | 描述对象性质或关系的表达式，含个体变元，如 $P(x)$：x 是偶数
定义 | 全称量词 | $\forall x$ 表示「对所有 x」
定义 | 存在量词 | $\exists x$ 表示「存在某个 x」
定义 | 论域 | 个体变元取值范围，量词的含义依赖论域
```

```math
label: 量词的基本形式
\forall x\,P(x)\quad\text{（所有 x 满足 P）},\qquad \exists x\,P(x)\quad\text{（存在 x 满足 P）}
```

```example
title: 把中文翻译成谓词公式
step: 论域为全体整数，$P(x)$：x 是偶数
step: 「所有整数都是偶数」写作 $\forall x P(x)$，这是假的
step: 「存在偶整数」写作 $\exists x P(x)$，这是真的
answer: 翻译时必须说明论域，否则真伪无法判断
```

> [!TIP] 论域决定真假
> 「所有人都会游泳」在「所有人」这个论域下是假命题；在「游泳队成员」这个论域下可能是真命题。写公式前先定论域。

## 二、量词的否定

```defs
规则 | 全称否定 | $\neg\forall x P(x)\Leftrightarrow\exists x\neg P(x)$
规则 | 存在否定 | $\neg\exists x P(x)\Leftrightarrow\forall x\neg P(x)$
注意 | 口诀 | 否定穿过量词时，量词互换，否定继续往里走
```

```math
label: 两条量词否定律
\neg(\forall x P(x))\Leftrightarrow\exists x\,\neg P(x),\qquad
\neg(\exists x P(x))\Leftrightarrow\forall x\,\neg P(x)
```

```example
title: 否定一个自然语言命题
step: 原句：「所有人都喜欢这门课」，形式为 $\forall x L(x)$
step: 否定：$\neg\forall x L(x)$
step: 用规则改写为 $\exists x\neg L(x)$
answer: 「存在一个人不喜欢这门课」
```

## 三、量词推理

```defs
规则 | 全称实例化 | 由 $\forall x P(x)$ 可推出 $P(c)$，其中 $c$ 是论域中任意个体
规则 | 存在实例化 | 由 $\exists x P(x)$ 可引入新常元 $c$ 使 $P(c)$ 成立
注意 | 量词顺序 | $\forall x\exists y$ 与 $\exists y\forall x$ 含义完全不同
```

```math
label: 量词顺序的区别
\forall x\exists y\,(x<y)\quad\text{（对每个 x 都有更大的 y，真）}
\exists y\forall x\,(x<y)\quad\text{（存在一个最大的 y，假）}
```

> [!CAUTION] 别把「并非所有」说成「全都不是」
> 「并非所有人都及格」是 $\exists x\neg P(x)$，意思是「至少有人不及格」；「所有人都不及格」是 $\forall x\neg P(x)$，强度完全不同。

## 四、量词的否定与顺序

量词只有两条否定规则，但用错的人极多：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 316.27" width="560" height="316.27" style="max-width:560px"><g transform="translate(-20,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">换一下量词顺序，说的就是两件事</text></g>
<g transform="translate(-20,7.05)"><rect x="36" y="50" width="254" height="44" rx="9" fill="none" stroke="var(--accent)" stroke-width="1.5"/></g>
<g transform="translate(-20,7.05)"><text x="163" y="76.55" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">∀x ∃y  P(x, y)</text></g>
<g transform="translate(-20,7.05)"><text x="163" y="114" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">每个 x 都能找到配得上它的 y</text></g>
<g transform="translate(-20,7.05)"><text x="163" y="134" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">y 可以随 x 变</text></g>
<g transform="translate(-20,7.05)"><circle cx="80" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="90" cy="206" r="3.2" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="80" y1="172" x2="88.49" y2="195.76" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 90 200 L 86.03 195.5 L 90.22 194 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="114" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="124" cy="206" r="3.2" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="114" y1="172" x2="122.49" y2="195.76" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 124 200 L 120.03 195.5 L 124.22 194 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="148" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="158" cy="206" r="3.2" fill="var(--teal)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="148" y1="172" x2="156.49" y2="195.76" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 158 200 L 154.03 195.5 L 158.22 194 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><text x="163" y="230" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">三个 x 配了三个不同的 y</text></g>
<g transform="translate(-20,7.05)"><rect x="310" y="50" width="254" height="44" rx="9" fill="none" stroke="var(--amber)" stroke-width="1.5"/></g>
<g transform="translate(-20,7.05)"><text x="437" y="76.55" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">∃y ∀x  P(x, y)</text></g>
<g transform="translate(-20,7.05)"><text x="437" y="114" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">存在一个 y，对所有 x 都好使</text></g>
<g transform="translate(-20,7.05)"><text x="437" y="134" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">y 必须是同一个</text></g>
<g transform="translate(-20,7.05)"><circle cx="390" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="390" y1="172" x2="433.13" y2="197.7" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 437 200 L 431.07 199.06 L 433.35 195.24 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="424" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="424" y1="172" x2="435.1" y2="195.92" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 437 200 L 432.64 195.88 L 436.67 194.01 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="458" cy="166" r="3.2" fill="var(--accent)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><line x1="458" y1="172" x2="439.7" y2="196.4" stroke="var(--muted)" stroke-width="1.1" stroke-linecap="round"/></g>
<g transform="translate(-20,7.05)"><path d="M 437 200 L 438.56 194.21 L 442.12 196.88 Z" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><circle cx="437" cy="206" r="3.4" fill="var(--amber)" stroke="none"/></g>
<g transform="translate(-20,7.05)"><text x="437" y="230" font-size="11" fill="var(--muted)" stroke="none" text-anchor="middle">三个 x 共用同一个 y</text></g>
<g transform="translate(-20,7.05)"><text x="300" y="266" font-size="12" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">后者比前者强：∃y∀x ⟹ ∀x∃y，反过来不成立</text></g>
<g transform="translate(-20,7.05)"><text x="300" y="290" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">「每个人都有母亲」为真，「有一个人是所有人的母亲」为假</text></g></svg>
```

```math
label: 量词否定的两条规则
\neg(\forall x\,P(x))\equiv\exists x\,\neg P(x);\qquad
\neg(\exists x\,P(x))\equiv\forall x\,\neg P(x)
```

否定时**量词翻转、谓词取反、顺序不变**。

量词的顺序不能交换：

| 命题 | 含义 | 强度 |
| --- | --- | --- |
| $\forall x\exists y,\ x+y=0$ | 每个 $x$ 都能找到对应的 $y$ | 真（$y=-x$） |
| $\exists y\forall x,\ x+y=0$ | 有一个 $y$ 对所有 $x$ 都成立 | 假 |

```example
title: 否定「所有学生都通过了所有考试」
step: 原式：$\forall s\,\forall e\,\text{Pass}(s,e)$
step: 依次否定：$\exists s\,\exists e\,\neg\text{Pass}(s,e)$
answer: 「存在某个学生，有某门考试没通过」
```

> [!TIP] 翻译自然语言的三步
> 先确定论域，再找量词（「所有/存在」），最后把谓词写成原子命题。论域选错，整句就错。

- 「没有一个」= $\neg\exists$；「不都是」= $\exists\neg$，两者完全不同。
- 自由变元与约束变元要分清，换名时别把自由变元也换了。

**量词的否定是最容易出错的一步，规则只有一条：穿过去的时候换量词。**

$$\lnot\forall x\,P(x)\equiv\exists x\,\lnot P(x),\qquad
\lnot\exists x\,P(x)\equiv\forall x\,\lnot P(x)$$

```example
title: 否定一个嵌套三层的命题
step: 原命题：$\forall \varepsilon>0,\ \exists \delta>0,\ \forall x,\ (\lvert x-a\rvert<\delta\to\lvert f(x)-L\rvert<\varepsilon)$
step: 第一层：$\exists \varepsilon>0,\ \lnot[\exists\delta>0,\dots]$
step: 第二层：$\exists \varepsilon>0,\ \forall\delta>0,\ \lnot[\forall x,\dots]$
step: 第三层：$\exists \varepsilon>0,\ \forall\delta>0,\ \exists x,\ (\lvert x-a\rvert<\delta\land\lvert f(x)-L\rvert\ge\varepsilon)$
answer: 注意最后 $\to$ 的否定变成了 $\land$：$\lnot(P\to Q)\equiv P\land\lnot Q$
```

**最后这一步单独拿出来说**：很多人把 $\lnot(P\to Q)$ 写成 $\lnot P\to\lnot Q$，那是错的。记住 $P\to Q\equiv\lnot P\lor Q$，取否定得 $P\land\lnot Q$——**「前提成立而结论不成立」，这正是反例的定义。**

**上面那个否定读出来就是「极限不等于 $L$」的意思：**

```text
存在一个 ε，无论 δ 取多小，都能找到一个 x 落在 δ 邻域里却跑出了 ε 带外
```

**这就是证明"极限不存在"的标准做法**：固定一个 $\varepsilon$，对任意 $\delta$ 构造一个捣乱的 $x$。

**量词顺序的另一个常见混淆：**

| 写法 | 意思 | 例子为真吗 |
| --- | --- | --- |
| $\forall x\exists y\,(y>x)$ | 每个数都有比它大的 | 在 $\mathbb{R}$ 上**真** |
| $\exists y\forall x\,(y>x)$ | 有个数比所有数都大 | **假**（没有最大实数） |

**两个命题只差了量词顺序，真值完全相反。** 读数学定义时，量词出现的先后就是依赖关系的先后——**后面的可以依赖前面的，前面的不能依赖后面的。**

## 五、自测清单

- [ ] 能正确否定 $\forall x\exists y\,P(x,y)$ 并说明每一步依据
- [ ] 能用「每个 x 有 y」与「有一个 y 对所有 x」的区别解释量词顺序
- [ ] 能把一句含「所有」「有的」「没有一个」的中文准确符号化

```quiz
choice | $\neg\exists x P(x)$ 等值于 | $\exists x\neg P(x)$ ;; $\forall x\neg P(x)$ ;; $\neg\forall x P(x)$ ;; $P(x)$ | B | 否定存在量词得到全称量词加内部否定。
blank | 量词否定时，$\forall$ 与什么互换 | $\exists$ ;; 存在量词 | 量词互换，否定移到谓词前。
self | 翻译「并不是每个人都来了」 | 设 $P(x)$ 表示 x 来了，则 $\exists x\neg P(x)$，即至少有一人没来 | 注意不是「所有人都没来」。
```
