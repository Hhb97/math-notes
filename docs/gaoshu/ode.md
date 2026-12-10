---
level: 进阶
summary: 微分方程入门：可分离变量、一阶线性方程与二阶常系数齐次方程的解法。
tags: [微分方程, 可分离变量, 进阶]
---

# 微分方程入门

> [!ABSTRACT]
> - 微分方程是含未知函数及其导数的方程，解是一个函数。
> - 三类基础题型：可分离变量、一阶线性、二阶常系数齐次。
> - 做题先分类，再套对应方法，不要一上来就乱算。

## 一、基本概念

```defs
定义 | 微分方程 | 含未知函数及其导数或微分的方程
定义 | 阶 | 方程中出现的最高阶导数的阶数
定义 | 通解 | 含任意常数的解，常数个数通常等于方程阶数
定义 | 特解 | 由初始条件确定常数后得到的解
```

```math
label: 一阶与二阶的例子
y'=x+1\quad\text{（一阶）},\qquad y''+y=0\quad\text{（二阶）}
```

```example
title: 验证一个函数是否为解
step: 检验 $y=Ce^{2x}$ 是否满足 $y'=2y$
step: 求导 $y'=2Ce^{2x}$
step: 计算 $2y=2Ce^{2x}$，两边相等
answer: $y=Ce^{2x}$ 是该方程的解
```

## 二、可分离变量

```defs
方法 | 分离变量 | 把方程写成 $g(y)\,dy=f(x)\,dx$，两边同时积分
注意 | 丢解风险 | 分离时除以含 $y$ 的式子，要检查被除掉的是否也是解
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 502 302.27" width="502" height="302.27" style="max-width:502px"><g transform="translate(-46,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">方向场：每点画一小段斜率 y'，曲线顺着它走</text></g>
<g transform="translate(-46,7.05)"><line x1="62" y1="237.73" x2="532" y2="237.73" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="83.69" y1="252" x2="83.69" y2="38" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 532 237.73 L 525.5 240.33 L 525.5 235.14 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><path d="M 83.69 38 L 86.29 44.5 L 81.1 44.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-46,7.05)"><text x="530" y="257.73" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">x</text></g>
<g transform="translate(-46,7.05)"><text x="92.69" y="34" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">y</text></g>
<g transform="translate(-46,7.05)"><line x1="83.76" y1="229.11" x2="112.55" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84.2" y1="206.95" x2="112.1" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84.61" y1="184.01" x2="111.69" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84.72" y1="160.41" x2="111.59" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84.48" y1="136.2" x2="111.83" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84" y1="111.3" x2="112.3" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="83.69" y1="85.56" x2="112.62" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="84.26" y1="59.14" x2="112.05" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="117.74" y1="229.11" x2="146.54" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="118.19" y1="206.95" x2="146.09" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="118.6" y1="184.01" x2="145.68" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="118.7" y1="160.41" x2="145.57" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="118.46" y1="136.2" x2="145.81" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="117.99" y1="111.3" x2="146.29" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="117.68" y1="85.56" x2="146.6" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="118.25" y1="59.14" x2="146.03" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="151.72" y1="229.11" x2="180.52" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="152.17" y1="206.95" x2="180.07" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="152.58" y1="184.01" x2="179.66" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="152.69" y1="160.41" x2="179.56" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="152.45" y1="136.2" x2="179.8" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="151.97" y1="111.3" x2="180.27" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="151.66" y1="85.56" x2="180.58" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="152.23" y1="59.14" x2="180.02" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="185.71" y1="229.11" x2="214.51" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="186.16" y1="206.95" x2="214.06" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="186.57" y1="184.01" x2="213.65" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="186.67" y1="160.41" x2="213.54" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="186.43" y1="136.2" x2="213.78" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="185.96" y1="111.3" x2="214.26" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="185.65" y1="85.56" x2="214.57" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="186.21" y1="59.14" x2="214" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="219.69" y1="229.11" x2="248.49" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="220.14" y1="206.95" x2="248.04" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="220.55" y1="184.01" x2="247.63" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="220.66" y1="160.41" x2="247.53" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="220.42" y1="136.2" x2="247.77" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="219.94" y1="111.3" x2="248.24" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="219.63" y1="85.56" x2="248.55" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="220.2" y1="59.14" x2="247.99" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="253.68" y1="229.11" x2="282.48" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="254.13" y1="206.95" x2="282.03" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="254.54" y1="184.01" x2="281.62" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="254.64" y1="160.41" x2="281.51" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="254.4" y1="136.2" x2="281.75" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="253.93" y1="111.3" x2="282.23" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="253.62" y1="85.56" x2="282.54" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="254.18" y1="59.14" x2="281.97" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="287.66" y1="229.11" x2="316.46" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="288.11" y1="206.95" x2="316.01" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="288.52" y1="184.01" x2="315.6" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="288.63" y1="160.41" x2="315.5" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="288.39" y1="136.2" x2="315.74" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="287.91" y1="111.3" x2="316.21" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="287.6" y1="85.56" x2="316.52" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="288.17" y1="59.14" x2="315.95" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="321.65" y1="229.11" x2="350.44" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="322.1" y1="206.95" x2="350" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="322.51" y1="184.01" x2="349.59" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="322.61" y1="160.41" x2="349.48" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="322.37" y1="136.2" x2="349.72" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="321.9" y1="111.3" x2="350.2" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="321.58" y1="85.56" x2="350.51" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="322.15" y1="59.14" x2="349.94" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="355.63" y1="229.11" x2="384.43" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="356.08" y1="206.95" x2="383.98" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="356.49" y1="184.01" x2="383.57" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="356.6" y1="160.41" x2="383.47" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="356.35" y1="136.2" x2="383.71" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="355.88" y1="111.3" x2="384.18" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="355.57" y1="85.56" x2="384.49" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="356.14" y1="59.14" x2="383.92" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="389.62" y1="229.11" x2="418.41" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="390.07" y1="206.95" x2="417.96" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="390.47" y1="184.01" x2="417.56" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="390.58" y1="160.41" x2="417.45" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="390.34" y1="136.2" x2="417.69" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="389.87" y1="111.3" x2="418.17" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="389.55" y1="85.56" x2="418.48" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="390.12" y1="59.14" x2="417.91" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="423.6" y1="229.11" x2="452.4" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="424.05" y1="206.95" x2="451.95" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="424.46" y1="184.01" x2="451.54" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="424.57" y1="160.41" x2="451.43" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="424.32" y1="136.2" x2="451.68" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="423.85" y1="111.3" x2="452.15" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="423.54" y1="85.56" x2="452.46" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="424.11" y1="59.14" x2="451.89" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="457.59" y1="229.11" x2="486.38" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="458.04" y1="206.95" x2="485.93" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="458.44" y1="184.01" x2="485.53" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="458.55" y1="160.41" x2="485.42" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="458.31" y1="136.2" x2="485.66" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="457.83" y1="111.3" x2="486.13" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="457.52" y1="85.56" x2="486.45" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="458.09" y1="59.14" x2="485.88" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="491.57" y1="229.11" x2="520.37" y2="227.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="492.02" y1="206.95" x2="519.92" y2="201.94" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="492.43" y1="184.01" x2="519.51" y2="177.33" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="492.53" y1="160.41" x2="519.4" y2="153.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="492.29" y1="136.2" x2="519.65" y2="130.02" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="491.82" y1="111.3" x2="520.12" y2="107.37" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="491.51" y1="85.56" x2="520.43" y2="85.56" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="492.08" y1="59.14" x2="519.86" y2="64.42" stroke="var(--muted)" stroke-width="1" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 83.69 220.61 L 86.58 220.31 L 89.48 220 L 92.37 219.69 L 95.26 219.37 L 98.15 219.05 L 101.05 218.72 L 103.94 218.39 L 106.83 218.05 L 109.72 217.71 L 112.62 217.36 L 115.51 217 L 118.4 216.65 L 121.29 216.28 L 124.18 215.91 L 127.08 215.54 L 129.97 215.16 L 132.86 214.78 L 135.75 214.39 L 138.65 213.99 L 141.54 213.59 L 144.43 213.19 L 147.32 212.77 L 150.22 212.36 L 153.11 211.93 L 156 211.5 L 158.89 211.07 L 161.78 210.63 L 164.68 210.19 L 167.57 209.73 L 170.46 209.28 L 173.35 208.81 L 176.25 208.35 L 179.14 207.87 L 182.03 207.39 L 184.92 206.91 L 187.82 206.41 L 190.71 205.92 L 193.6 205.41 L 196.49 204.9 L 199.38 204.39 L 202.28 203.87 L 205.17 203.34 L 208.06 202.81 L 210.95 202.27 L 213.85 201.73 L 216.74 201.18 L 219.63 200.62 L 222.52 200.06 L 225.42 199.49 L 228.31 198.92 L 231.2 198.34 L 234.09 197.76 L 236.98 197.17 L 239.88 196.57 L 242.77 195.97 L 245.66 195.37 L 248.55 194.76 L 251.45 194.14 L 254.34 193.52 L 257.23 192.89 L 260.12 192.26 L 263.02 191.62 L 265.91 190.98 L 268.8 190.33 L 271.69 189.68 L 274.58 189.02 L 277.48 188.36 L 280.37 187.69 L 283.26 187.02 L 286.15 186.34 L 289.05 185.66 L 291.94 184.98 L 294.83 184.29 L 297.72 183.59 L 300.62 182.9 L 303.51 182.19 L 306.4 181.49 L 309.29 180.78 L 312.18 180.07 L 315.08 179.35 L 317.97 178.63 L 320.86 177.91 L 323.75 177.18 L 326.65 176.45 L 329.54 175.72 L 332.43 174.99 L 335.32 174.25 L 338.22 173.51 L 341.11 172.77 L 344 172.02 L 346.89 171.27 L 349.78 170.53 L 352.68 169.77 L 355.57 169.02 L 358.46 168.27 L 361.35 167.51 L 364.25 166.76 L 367.14 166 L 370.03 165.24 L 372.92 164.48 L 375.82 163.72 L 378.71 162.96 L 381.6 162.2 L 384.49 161.44 L 387.38 160.68 L 390.28 159.92 L 393.17 159.16 L 396.06 158.4 L 398.95 157.64 L 401.85 156.88 L 404.74 156.12 L 407.63 155.37 L 410.52 154.61 L 413.42 153.86 L 416.31 153.1 L 419.2 152.35 L 422.09 151.6 L 424.98 150.85 L 427.88 150.11 L 430.77 149.36 L 433.66 148.62 L 436.55 147.89 L 439.45 147.15 L 442.34 146.42 L 445.23 145.69 L 448.12 144.96 L 451.02 144.23 L 453.91 143.51 L 456.8 142.8 L 459.69 142.08 L 462.58 141.37 L 465.48 140.66 L 468.37 139.96 L 471.26 139.26 L 474.15 138.57 L 477.05 137.88 L 479.94 137.19 L 482.83 136.51 L 485.72 135.83 L 488.62 135.16 L 491.51 134.49 L 494.4 133.82 L 497.29 133.16 L 500.18 132.51 L 503.08 131.86 L 505.97 131.22 L 508.86 130.58 L 511.75 129.94 L 514.65 129.31 L 517.54 128.69 L 520.43 128.07 L 523.32 127.46" fill="none" stroke="var(--accent)" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 83.69 166.4 L 86.58 165.64 L 89.48 164.88 L 92.37 164.12 L 95.26 163.36 L 98.15 162.6 L 101.05 161.84 L 103.94 161.08 L 106.83 160.32 L 109.72 159.56 L 112.62 158.8 L 115.51 158.04 L 118.4 157.28 L 121.29 156.52 L 124.18 155.76 L 127.08 155.01 L 129.97 154.25 L 132.86 153.5 L 135.75 152.75 L 138.65 152 L 141.54 151.25 L 144.43 150.5 L 147.32 149.76 L 150.22 149.01 L 153.11 148.27 L 156 147.54 L 158.89 146.8 L 161.78 146.07 L 164.68 145.34 L 167.57 144.62 L 170.46 143.89 L 173.35 143.17 L 176.25 142.46 L 179.14 141.75 L 182.03 141.04 L 184.92 140.33 L 187.82 139.63 L 190.71 138.93 L 193.6 138.24 L 196.49 137.55 L 199.38 136.87 L 202.28 136.19 L 205.17 135.51 L 208.06 134.84 L 210.95 134.17 L 213.85 133.51 L 216.74 132.85 L 219.63 132.2 L 222.52 131.56 L 225.42 130.91 L 228.31 130.28 L 231.2 129.64 L 234.09 129.02 L 236.98 128.4 L 239.88 127.78 L 242.77 127.17 L 245.66 126.57 L 248.55 125.97 L 251.45 125.37 L 254.34 124.79 L 257.23 124.2 L 260.12 123.63 L 263.02 123.06 L 265.91 122.49 L 268.8 121.93 L 271.69 121.38 L 274.58 120.83 L 277.48 120.29 L 280.37 119.75 L 283.26 119.22 L 286.15 118.7 L 289.05 118.18 L 291.94 117.67 L 294.83 117.16 L 297.72 116.66 L 300.62 116.16 L 303.51 115.68 L 306.4 115.19 L 309.29 114.71 L 312.18 114.24 L 315.08 113.78 L 317.97 113.32 L 320.86 112.86 L 323.75 112.42 L 326.65 111.97 L 329.54 111.54 L 332.43 111.11 L 335.32 110.68 L 338.22 110.26 L 341.11 109.85 L 344 109.44 L 346.89 109.04 L 349.78 108.64 L 352.68 108.25 L 355.57 107.86 L 358.46 107.48 L 361.35 107.11 L 364.25 106.74 L 367.14 106.37 L 370.03 106.01 L 372.92 105.66 L 375.82 105.31 L 378.71 104.96 L 381.6 104.63 L 384.49 104.29 L 387.38 103.96 L 390.28 103.64 L 393.17 103.32 L 396.06 103.01 L 398.95 102.7 L 401.85 102.39 L 404.74 102.09 L 407.63 101.8 L 410.52 101.51 L 413.42 101.22 L 416.31 100.94 L 419.2 100.67 L 422.09 100.39 L 424.98 100.13 L 427.88 99.86 L 430.77 99.6 L 433.66 99.35 L 436.55 99.1 L 439.45 98.85 L 442.34 98.61 L 445.23 98.37 L 448.12 98.13 L 451.02 97.9 L 453.91 97.68 L 456.8 97.45 L 459.69 97.23 L 462.58 97.02 L 465.48 96.81 L 468.37 96.6 L 471.26 96.39 L 474.15 96.19 L 477.05 95.99 L 479.94 95.8 L 482.83 95.61 L 485.72 95.42 L 488.62 95.24 L 491.51 95.06 L 494.4 94.88 L 497.29 94.7 L 500.18 94.53 L 503.08 94.36 L 505.97 94.2 L 508.86 94.03 L 511.75 93.87 L 514.65 93.72 L 517.54 93.56 L 520.43 93.41 L 523.32 93.26" fill="none" stroke="var(--teal)" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><path d="M 83.69 52.27 L 86.58 53.08 L 89.48 53.87 L 92.37 54.63 L 95.26 55.38 L 98.15 56.1 L 101.05 56.8 L 103.94 57.49 L 106.83 58.15 L 109.72 58.8 L 112.62 59.43 L 115.51 60.04 L 118.4 60.64 L 121.29 61.22 L 124.18 61.78 L 127.08 62.33 L 129.97 62.87 L 132.86 63.39 L 135.75 63.89 L 138.65 64.39 L 141.54 64.87 L 144.43 65.34 L 147.32 65.8 L 150.22 66.25 L 153.11 66.68 L 156 67.11 L 158.89 67.52 L 161.78 67.92 L 164.68 68.32 L 167.57 68.7 L 170.46 69.07 L 173.35 69.44 L 176.25 69.8 L 179.14 70.14 L 182.03 70.48 L 184.92 70.81 L 187.82 71.14 L 190.71 71.45 L 193.6 71.76 L 196.49 72.06 L 199.38 72.36 L 202.28 72.64 L 205.17 72.92 L 208.06 73.2 L 210.95 73.46 L 213.85 73.73 L 216.74 73.98 L 219.63 74.23 L 222.52 74.47 L 225.42 74.71 L 228.31 74.94 L 231.2 75.17 L 234.09 75.39 L 236.98 75.61 L 239.88 75.82 L 242.77 76.03 L 245.66 76.23 L 248.55 76.43 L 251.45 76.62 L 254.34 76.81 L 257.23 77 L 260.12 77.18 L 263.02 77.35 L 265.91 77.53 L 268.8 77.7 L 271.69 77.86 L 274.58 78.02 L 277.48 78.18 L 280.37 78.34 L 283.26 78.49 L 286.15 78.63 L 289.05 78.78 L 291.94 78.92 L 294.83 79.06 L 297.72 79.19 L 300.62 79.33 L 303.51 79.46 L 306.4 79.58 L 309.29 79.71 L 312.18 79.83 L 315.08 79.95 L 317.97 80.06 L 320.86 80.18 L 323.75 80.29 L 326.65 80.4 L 329.54 80.51 L 332.43 80.61 L 335.32 80.71 L 338.22 80.81 L 341.11 80.91 L 344 81.01 L 346.89 81.1 L 349.78 81.19 L 352.68 81.28 L 355.57 81.37 L 358.46 81.45 L 361.35 81.54 L 364.25 81.62 L 367.14 81.7 L 370.03 81.78 L 372.92 81.86 L 375.82 81.93 L 378.71 82.01 L 381.6 82.08 L 384.49 82.15 L 387.38 82.22 L 390.28 82.29 L 393.17 82.36 L 396.06 82.42 L 398.95 82.49 L 401.85 82.55 L 404.74 82.61 L 407.63 82.67 L 410.52 82.73 L 413.42 82.79 L 416.31 82.84 L 419.2 82.9 L 422.09 82.95 L 424.98 83 L 427.88 83.06 L 430.77 83.11 L 433.66 83.16 L 436.55 83.21 L 439.45 83.25 L 442.34 83.3 L 445.23 83.35 L 448.12 83.39 L 451.02 83.43 L 453.91 83.48 L 456.8 83.52 L 459.69 83.56 L 462.58 83.6 L 465.48 83.64 L 468.37 83.68 L 471.26 83.72 L 474.15 83.76 L 477.05 83.79 L 479.94 83.83 L 482.83 83.86 L 485.72 83.9 L 488.62 83.93 L 491.51 83.96 L 494.4 84 L 497.29 84.03 L 500.18 84.06 L 503.08 84.09 L 505.97 84.12 L 508.86 84.15 L 511.75 84.17 L 514.65 84.2 L 517.54 84.23 L 520.43 84.26 L 523.32 84.28" fill="none" stroke="var(--amber)" stroke-width="2.1" stroke-linejoin="round" stroke-linecap="round"/></g>
<g transform="translate(-46,7.05)"><line x1="62" y1="85.56" x2="532" y2="85.56" stroke="var(--border-strong)" stroke-width="1.3" stroke-linecap="round" stroke-dasharray="5 4"/></g>
<g transform="translate(-46,7.05)"><text x="517.54" y="77.95" font-size="11" fill="var(--text)" stroke="none" text-anchor="end" font-weight="600">y=1.6 平衡解</text></g>
<g transform="translate(-46,7.05)"><text x="300" y="276" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">不解方程也能看出走向：这类方程的解都被吸向 y=1.6</text></g></svg>
```

```math
label: 分离变量的标准形式
\frac{dy}{dx}=f(x)g(y)\ \Longrightarrow\ \int\frac{dy}{g(y)}=\int f(x)\,dx
```

```example
title: 解 $y'=xy$
step: 写成 $\dfrac{dy}{y}=x\,dx$（$y\ne0$）
step: 两边积分：$\ln|y|=\dfrac{x^2}{2}+C_1$
step: 指数化：$y=\pm e^{C_1}e^{x^2/2}$，记 $C=\pm e^{C_1}$
step: $y=0$ 也满足原方程，被常数 $C=0$ 包含
answer: 通解 $y=Ce^{x^2/2}$
```

## 三、一阶线性方程

```defs
定义 | 一阶线性方程 | $y'+P(x)y=Q(x)$
方法 | 积分因子 | 乘以 $\mu(x)=e^{\int P(x)dx}$，左边化为 $(\mu y)'$
```

```math
label: 一阶线性方程通解公式
y=e^{-\int P(x)dx}\left[\int Q(x)e^{\int P(x)dx}dx+C\right]
```

```example
title: 解 $y'+y=x$
step: 这里 $P(x)=1$，$Q(x)=x$
step: 积分因子 $\mu=e^{\int 1 dx}=e^x$
step: 两边乘 $e^x$：$(ye^x)'=xe^x$
step: 积分得 $ye^x=\int xe^x dx=(x-1)e^x+C$
answer: $y=x-1+Ce^{-x}$
```

## 四、二阶常系数齐次方程

```defs
方法 | 特征方程 | 对 $y''+py'+qy=0$，写特征方程 $r^2+pr+q=0$
注意 | 三种情况 | 两个不同实根、重根、共轭复根，对应三种通解形式
```

```math
label: 三种通解形式
r_1\ne r_2:\ y=C_1e^{r_1x}+C_2e^{r_2x}
r_1=r_2:\ y=(C_1+C_2x)e^{rx}
r=\alpha\pm\beta i:\ y=e^{\alpha x}(C_1\cos\beta x+C_2\sin\beta x)
```

> [!TIP] 先写特征方程再动笔
> 二阶常系数齐次方程几乎就是一道代数题：**写出 $r^2+pr+q=0$ → 求根 → 按三种情况套形式**。不要试图直接猜解。

## 五、先分类，再选公式

微分方程的解法完全取决于**类型**。拿到方程先做三步归类：

| 形式 | 类型 | 解法 |
| --- | --- | --- |
| $y'=f(x)g(y)$ | 可分离 | 分离变量后两边积分 |
| $y'=f(y/x)$ | 齐次 | 令 $u=y/x$，化为可分离 |
| $y'+P(x)y=Q(x)$ | 一阶线性 | 乘积分因子 $e^{\int P dx}$ |
| $y'+P y=Qy^n$ | 伯努利 | 令 $z=y^{1-n}$ 化线性 |

```math
label: 一阶线性方程的通解公式
y=e^{-\int P dx}\left(\int Q\,e^{\int P dx}dx+C\right)
```

记不住公式时，用「积分因子」现场推：两边乘 $\mu=e^{\int Pdx}$，左边恰好凑成 $(\mu y)'$，再积分即可。这个方法比背公式可靠。

```example
title: 解 $y'+y=e^x$
step: $P=1$，积分因子 $\mu=e^x$
step: 两边乘 $e^x$：$(e^xy)'=e^{2x}$
step: 积分：$e^xy=\dfrac12e^{2x}+C$
answer: $y=\dfrac12e^x+Ce^{-x}$
```

- 通解里的 $C$ 个数等于方程阶数；特解靠初始条件定。
- 应用题先写「变量含义 + 单位」，再列方程，最后检查解的合理性。

**同一个方程可能落进好几类，挑最省事的那条路。** 看 $y'=\dfrac{y}{x}+1$（$x>0$）：

```example
title: 一个方程的两种解法
step: 【看作一阶线性】写成 $y'-\dfrac1x y=1$，积分因子 $\mu=e^{\int -1/x\,\mathrm{d}x}=\dfrac1x$
step: 　 $\left(\dfrac{y}{x}\right)'=\dfrac1x$，积分得 $\dfrac{y}{x}=\ln x+C$，即 $y=x\ln x+Cx$
step: 【看作齐次型】令 $u=\dfrac{y}{x}$，则 $y'=u+xu'$，代入得 $xu'=1$
step: 　 $u=\ln x+C$，回代同样得 $y=x\ln x+Cx$
answer: 两条路答案一致。这里积分因子更快，因为 $\mu=1/x$ 一眼可得
```

**分类的判断顺序（从快到慢）：**

```text
① 能不能分离变量         —— 最省事，优先试
② 是不是一阶线性 y'+P y=Q —— 套积分因子，公式固定
③ 是不是齐次型 y'=f(y/x)  —— 换元 u=y/x
④ 是不是恰当方程          —— 验 ∂M/∂y=∂N/∂x
⑤ 二阶常系数              —— 写特征方程
```

**初值条件决定的是 $C$，不是通解形式。** 上面那个方程若给 $y(1)=0$，代入得 $C=0$，特解为 $y=x\ln x$。

**但要小心解的存在区间。** 这个解在 $x>0$ 上有效，$x=0$ 处方程本身就不成立（$y/x$ 无定义）。**微分方程的解总是带定义区间的**，写答案时漏掉区间，在应用题里会直接给出物理上不可能的结论——比如一个浓度模型算出负浓度，往往就是把解外推到了有效区间之外。

## 六、自测清单

- [ ] 能对 $y'=xy$、$y'=y/x$、$y'+y=e^x$ 分别说出类型与解法
- [ ] 能不背公式、用积分因子现场推出一阶线性方程的通解
- [ ] 能用 $y(0)=1$ 从通解中定出特解

```quiz
choice | 方程 $y'=2y$ 的通解是 | $y=Ce^{2x}$ ;; $y=2Ce^x$ ;; $y=Cx^2$ ;; $y=Ce^{x/2}$ | A | 分离变量得 $\ln\|y\|=2x+C$，即 $y=Ce^{2x}$。
blank | 一阶线性方程的标准形式是 $y'+P(x)y=$ | $Q(x)$ ;; Q(x) | 右边是 $Q(x)$。
self | 说出二阶常系数齐次方程特征方程的三种根对应的通解形式 | 两个不同实根用指数线性组合；重根多乘一个 $x$；共轭复根写成指数乘三角函数 | 关键是记住三种形式。
```
