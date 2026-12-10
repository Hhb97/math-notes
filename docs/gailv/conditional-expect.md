---
level: 进阶
summary: 条件期望：把随机性按条件分解，是全概率公式与贝叶斯思想的统一形式。
tags: [条件期望, 迭代期望, 进阶]
---

# 条件期望

> [!ABSTRACT]
> - 条件期望 $E(Y\mid X)$ 是 $X$ 的函数，本身也是随机变量。
> - 迭代期望：$E[E(Y\mid X)]=E(Y)$。
> - 条件方差公式把总方差拆成两部分。

## 一、定义与计算

```defs
定义 | 条件期望（离散） | $E(Y\mid X=x)=\sum_y y\,P(Y=y\mid X=x)$
定义 | 条件期望（连续） | $E(Y\mid X=x)=\int y\,f_{Y\mid X}(y\mid x)dy$
注意 | 随机变量性 | $E(Y\mid X)$ 随 $X$ 取值变化，是 $X$ 的函数
注意 | 与条件概率的关系 | 条件期望是条件分布下的平均值
```

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500.6 294.27" width="500.6" height="294.27" style="max-width:500.6px"><g transform="translate(-47.4,7.05)"><text x="300" y="20" font-size="13" fill="var(--text)" stroke="none" text-anchor="middle" font-weight="600">E(Y|X) 是一个随 X 变化的量，不是一个数</text></g>
<g transform="translate(-47.4,7.05)"><line x1="66" y1="242" x2="532" y2="242" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="66" y1="242" x2="66" y2="42" stroke="var(--border-strong)" stroke-width="1.5" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><path d="M 532 242 L 525.5 244.6 L 525.5 239.4 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><path d="M 66 42 L 68.6 48.5 L 63.4 48.5 Z" fill="var(--border-strong)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><text x="530" y="262" font-size="12" fill="var(--muted)" stroke="none" text-anchor="end">X</text></g>
<g transform="translate(-47.4,7.05)"><text x="75" y="38" font-size="12" fill="var(--muted)" stroke="none" text-anchor="start">Y</text></g>
<g transform="translate(-47.4,7.05)"><circle cx="185.03" cy="193.46" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="344.2" cy="125.71" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="353.68" cy="112.34" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="445.78" cy="84.79" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="194.34" cy="159.25" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="286.07" cy="55.79" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="445.34" cy="121.86" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="147.04" cy="177.3" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="357.66" cy="94.23" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="403.93" cy="122.33" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="373.55" cy="70.91" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="338.62" cy="104.42" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="212.56" cy="112.36" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="287.15" cy="127.79" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="394.17" cy="74.39" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="482.15" cy="102.01" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="253.32" cy="139.85" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="488.45" cy="98.42" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="463.78" cy="69.56" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="175.91" cy="165.52" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="501.45" cy="100.81" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="212.46" cy="147.82" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="302.15" cy="150.17" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="336" cy="106.48" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="335.64" cy="90.68" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="485.56" cy="95.04" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="454.01" cy="46.54" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="152.47" cy="182.94" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="329.06" cy="135.94" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="392" cy="92.32" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="330.98" cy="77.58" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="205.47" cy="118.58" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="512.03" cy="46.05" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="120.03" cy="183.24" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="147.11" cy="206.97" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="209.36" cy="156.54" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="348.81" cy="79.41" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="225.48" cy="146.24" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="464.67" cy="50.89" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="515.82" cy="67.48" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="216.22" cy="130.36" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="95.18" cy="183.54" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="167.38" cy="204.78" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="149.47" cy="163.03" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="99.99" cy="183.09" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="498.49" cy="85.48" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="471.52" cy="98.11" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="307.73" cy="111.57" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="361.58" cy="139.92" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="351.25" cy="134.94" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="490.64" cy="98.51" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="394.82" cy="104" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="184.89" cy="192.16" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="308.19" cy="65.24" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="320.06" cy="101.06" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="333.78" cy="120.61" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="90.26" cy="227.26" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="107.66" cy="218.77" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="354.38" cy="152.7" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="234.88" cy="146.37" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="389.01" cy="105.09" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="107.88" cy="200.47" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="375.56" cy="90.51" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="280" cy="144.13" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="339.31" cy="130.82" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="217.52" cy="138.38" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="242.09" cy="169.42" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="245.57" cy="162.81" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="417.42" cy="63.56" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="401.28" cy="95.28" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="216.37" cy="152.52" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="185.35" cy="125.8" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="163.04" cy="212.96" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="125.83" cy="174.1" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="221.57" cy="182.37" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="272.22" cy="101.35" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="453.63" cy="72.89" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="364.34" cy="92.83" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="466.41" cy="96.8" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="134.13" cy="181.34" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="311.89" cy="113.04" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="161.38" cy="186.07" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="360.73" cy="69.16" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="432.2" cy="98.22" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="208.51" cy="151.91" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="426.81" cy="95.58" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="262.86" cy="122.45" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="264.11" cy="192.32" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="149.38" cy="151.53" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="83.56" cy="154.77" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="510.77" cy="83.46" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="270.45" cy="88.39" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="178.13" cy="190.21" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="405.79" cy="80.19" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="307.27" cy="162.54" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="207.25" cy="172.93" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="111.14" cy="179.04" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="337.57" cy="131.76" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="101.14" cy="153.01" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="474.54" cy="96.81" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="471.48" cy="131.37" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="472.83" cy="81.31" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="405.69" cy="101.22" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="156.26" cy="190.98" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="309.86" cy="95.1" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="261.49" cy="113.83" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><circle cx="230" cy="168.74" r="2" fill="var(--muted)" stroke="none"/></g>
<g transform="translate(-47.4,7.05)"><line x1="89.3" y1="187.42" x2="174.73" y2="187.42" stroke="var(--amber)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="174.73" y1="242" x2="174.73" y2="42" stroke="var(--border)" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-47.4,7.05)"><line x1="174.73" y1="159.92" x2="260.17" y2="159.92" stroke="var(--amber)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="260.17" y1="242" x2="260.17" y2="42" stroke="var(--border)" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-47.4,7.05)"><line x1="260.17" y1="132.42" x2="345.6" y2="132.42" stroke="var(--amber)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="345.6" y1="242" x2="345.6" y2="42" stroke="var(--border)" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-47.4,7.05)"><line x1="345.6" y1="104.92" x2="431.03" y2="104.92" stroke="var(--amber)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="431.03" y1="242" x2="431.03" y2="42" stroke="var(--border)" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-47.4,7.05)"><line x1="431.03" y1="77.42" x2="516.47" y2="77.42" stroke="var(--amber)" stroke-width="2.4" stroke-linecap="round"/></g>
<g transform="translate(-47.4,7.05)"><line x1="516.47" y1="242" x2="516.47" y2="42" stroke="var(--border)" stroke-width="0.9" stroke-linecap="round" stroke-dasharray="3 3"/></g>
<g transform="translate(-47.4,7.05)"><path d="M 89.3 201.17 L 90.94 200.64 L 92.59 200.11 L 94.23 199.58 L 95.87 199.05 L 97.51 198.52 L 99.16 197.99 L 100.8 197.46 L 102.44 196.94 L 104.09 196.41 L 105.73 195.88 L 107.37 195.35 L 109.02 194.82 L 110.66 194.29 L 112.3 193.76 L 113.94 193.23 L 115.59 192.71 L 117.23 192.18 L 118.87 191.65 L 120.52 191.12 L 122.16 190.59 L 123.8 190.06 L 125.44 189.53 L 127.09 189 L 128.73 188.47 L 130.37 187.95 L 132.02 187.42 L 133.66 186.89 L 135.3 186.36 L 136.95 185.83 L 138.59 185.3 L 140.23 184.77 L 141.87 184.24 L 143.52 183.71 L 145.16 183.19 L 146.8 182.66 L 148.45 182.13 L 150.09 181.6 L 151.73 181.07 L 153.38 180.54 L 155.02 180.01 L 156.66 179.48 L 158.3 178.96 L 159.95 178.43 L 161.59 177.9 L 163.23 177.37 L 164.88 176.84 L 166.52 176.31 L 168.16 175.78 L 169.8 175.25 L 171.45 174.72 L 173.09 174.2 L 174.73 173.67 L 176.38 173.14 L 178.02 172.61 L 179.66 172.08 L 181.31 171.55 L 182.95 171.02 L 184.59 170.49 L 186.23 169.96 L 187.88 169.44 L 189.52 168.91 L 191.16 168.38 L 192.81 167.85 L 194.45 167.32 L 196.09 166.79 L 197.73 166.26 L 199.38 165.73 L 201.02 165.21 L 202.66 164.68 L 204.31 164.15 L 205.95 163.62 L 207.59 163.09 L 209.24 162.56 L 210.88 162.03 L 212.52 161.5 L 214.16 160.97 L 215.81 160.45 L 217.45 159.92 L 219.09 159.39 L 220.74 158.86 L 222.38 158.33 L 224.02 157.8 L 225.66 157.27 L 227.31 156.74 L 228.95 156.21 L 230.59 155.69 L 232.24 155.16 L 233.88 154.63 L 235.52 154.1 L 237.17 153.57 L 238.81 153.04 L 240.45 152.51 L 242.09 151.98 L 243.74 151.46 L 245.38 150.93 L 247.02 150.4 L 248.67 149.87 L 250.31 149.34 L 251.95 148.81 L 253.59 148.28 L 255.24 147.75 L 256.88 147.22 L 258.52 146.7 L 260.17 146.17 L 261.81 145.64 L 263.45 145.11 L 265.1 144.58 L 266.74 144.05 L 268.38 143.52 L 270.02 142.99 L 271.67 142.46 L 273.31 141.94 L 274.95 141.41 L 276.6 140.88 L 278.24 140.35 L 279.88 139.82 L 281.52 139.29 L 283.17 138.76 L 284.81 138.23 L 286.45 137.71 L 288.1 137.18 L 289.74 136.65 L 291.38 136.12 L 293.03 135.59 L 294.67 135.06 L 296.31 134.53 L 297.95 134 L 299.6 133.47 L 301.24 132.95 L 302.88 132.42 L 304.53 131.89 L 306.17 131.36 L 307.81 130.83 L 309.46 130.3 L 311.1 129.77 L 312.74 129.24 L 314.38 128.71 L 316.03 128.19 L 317.67 127.66 L 319.31 127.13 L 320.96 126.6 L 322.6 126.07 L 324.24 125.54 L 325.88 125.01 L 327.53 124.48 L 329.17 123.96 L 330.81 123.43 L 332.46 122.9 L 334.1 122.37 L 335.74 121.84 L 337.39 121.31 L 339.03 120.78 L 340.67 120.25 L 342.31 119.72 L 343.96 119.2 L 345.6 118.67 L 347.24 118.14 L 348.89 117.61 L 350.53 117.08 L 352.17 116.55 L 353.81 116.02 L 355.46 115.49 L 357.1 114.96 L 358.74 114.44 L 360.39 113.91 L 362.03 113.38 L 363.67 112.85 L 365.32 112.32 L 366.96 111.79 L 368.6 111.26 L 370.24 110.73 L 371.89 110.21 L 373.53 109.68 L 375.17 109.15 L 376.82 108.62 L 378.46 108.09 L 380.1 107.56 L 381.74 107.03 L 383.39 106.5 L 385.03 105.97 L 386.67 105.45 L 388.32 104.92 L 389.96 104.39 L 391.6 103.86 L 393.25 103.33 L 394.89 102.8 L 396.53 102.27 L 398.17 101.74 L 399.82 101.21 L 401.46 100.69 L 403.1 100.16 L 404.75 99.63 L 406.39 99.1 L 408.03 98.57 L 409.67 98.04 L 411.32 97.51 L 412.96 96.98 L 414.6 96.46 L 416.25 95.93 L 417.89 95.4 L 419.53 94.87 L 421.18 94.34 L 422.82 93.81 L 424.46 93.28 L 426.1 92.75 L 427.75 92.22 L 429.39 91.7 L 431.03 91.17 L 432.68 90.64 L 434.32 90.11 L 435.96 89.58 L 437.61 89.05 L 439.25 88.52 L 440.89 87.99 L 442.53 87.46 L 444.18 86.94 L 445.82 86.41 L 447.46 85.88 L 449.11 85.35 L 450.75 84.82 L 452.39 84.29 L 454.03 83.76 L 455.68 83.23 L 457.32 82.71 L 458.96 82.18 L 460.61 81.65 L 462.25 81.12 L 463.89 80.59 L 465.54 80.06 L 467.18 79.53 L 468.82 79 L 470.46 78.47 L 472.11 77.95 L 473.75 77.42 L 475.39 76.89 L 477.04 76.36 L 478.68 75.83 L 480.32 75.3 L 481.96 74.77 L 483.61 74.24 L 485.25 73.71 L 486.89 73.19 L 488.54 72.66 L 490.18 72.13 L 491.82 71.6 L 493.47 71.07 L 495.11 70.54 L 496.75 70.01 L 498.39 69.48 L 500.04 68.96 L 501.68 68.43 L 503.32 67.9 L 504.97 67.37 L 506.61 66.84 L 508.25 66.31 L 509.89 65.78 L 511.54 65.25 L 513.18 64.72 L 514.82 64.2 L 516.47 63.67" fill="none" stroke="var(--accent)" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 4"/></g>
<g transform="translate(-47.4,7.05)"><text x="423.27" y="65.33" font-size="11.5" fill="var(--amber)" stroke="none" text-anchor="middle" font-weight="600">每一竖条内取平均</text></g>
<g transform="translate(-47.4,7.05)"><text x="399.97" y="208.67" font-size="11.5" fill="var(--accent)" stroke="none" text-anchor="middle" font-weight="600">连起来就是 E(Y|X)</text></g>
<g transform="translate(-47.4,7.05)"><text x="300" y="268" font-size="11.5" fill="var(--muted)" stroke="none" text-anchor="middle">全期望公式：把各条的平均按各条的概率再平均一次，就回到 E(Y)</text></g></svg>
```

```math
label: 条件期望的两种形式
E(Y\mid X=x)=\sum_y y\,p(y\mid x),\qquad E(Y\mid X=x)=\int y f(y\mid x)dy
```

```example
title: 分段条件下的期望
step: 某班级男生占 60%，平均身高 175；女生占 40%，平均身高 165
step: 设 $X$ 表示性别，$Y$ 表示身高
step: $E(Y\mid X=\text{男})=175$，$E(Y\mid X=\text{女})=165$
answer: 总平均 $E(Y)=0.6\times175+0.4\times165=171$
```

## 二、迭代期望与方差

```defs
定理 | 迭代期望 | $E[E(Y\mid X)]=E(Y)$
定理 | 条件方差公式 | $D(Y)=E[D(Y\mid X)]+D[E(Y\mid X)]$
注意 | 直觉 | 总波动 = 组内平均波动 + 组间均值波动
```

```math
label: 两个核心公式
E[E(Y\mid X)]=E(Y),\qquad D(Y)=E[D(Y\mid X)]+D[E(Y\mid X)]
```

```example
title: 用条件方差分解
step: 两个班组，每人产量方差都是 4，两组均值分别为 10 与 20，各占一半
step: 组内平均方差 $E[D(Y\mid X)]=4$
step: 组间均值方差 $D[E(Y\mid X)]=25$
answer: 总方差为 $4+25=29$
```

## 三、常用性质

```defs
性质 | 提出已知量 | $E[g(X)Y\mid X]=g(X)E(Y\mid X)$
性质 | 线性 | $E(aY+bZ\mid X)=aE(Y\mid X)+bE(Z\mid X)$
注意 | 不能提出未知量 | 若变量不是 $X$ 的函数，不能直接提到条件期望外
```

> [!TIP] 条件期望是「按信息分组求平均」
> 已知 $X$ 后，你对 $Y$ 的最佳猜测就是 $E(Y\mid X)$。信息越多，猜测越准，但仍是随机变量。

## 四、条件期望是一个随机变量

$E(X\mid Y)$ 不是数，它是 $Y$ 的函数，因此本身是随机变量。这一点是理解全部公式的关键。

```math
label: 全期望公式（重期望）
E(X)=E\big(E(X\mid Y)\big)
```

```math
label: 条件方差分解
D(X)=E\big(D(X\mid Y)\big)+D\big(E(X\mid Y)\big)
```

第二式说：**总波动 = 组内波动的平均 + 组间波动**。这就是方差分析（ANOVA）的思想来源。

```example
title: 分层抽样求期望
step: 工厂两台机器产量占比 $0.6/0.4$，次品率 $0.01/0.03$
step: $E(\text{次品率}\mid\text{机器})$ 分别为 $0.01,0.03$
step: 全期望：$0.6\times0.01+0.4\times0.03$
answer: 总体次品率 $0.018$
```

> [!TIP] 条件期望的「最好预测」性质
> $E(X\mid Y)$ 是所有 $Y$ 的函数中对 $X$ 的均方误差最小的预测，这就是回归的数学基础。

- $X,Y$ 独立时 $E(X\mid Y)=E(X)$。
- 求 $E(X\mid Y=y)$：先写条件密度，再按定义积分。

**$E(Y\mid X)$ 是随机变量，$E(Y\mid X=x)$ 是数**——这个区别是整页的关键。

```example
title: 一个两步实验
step: 先掷骰子得 $X$，再抛 $X$ 枚硬币，$Y$ 是正面数
step: 给定 $X=x$ 时，$Y\sim B(x,0.5)$，所以 $E(Y\mid X=x)=\dfrac{x}{2}$
step: 把 $x$ 换回 $X$：$E(Y\mid X)=\dfrac{X}{2}$，这是个随机变量
step: 全期望：$E(Y)=E\left[\dfrac{X}{2}\right]=\dfrac{E(X)}{2}=\dfrac{3.5}{2}=1.75$
answer: 1.75。不用写出 Y 的分布，两步就算完了
```

**这就是全期望公式的价值：把一个难算的期望拆成两层容易算的。**

$$E(Y)=E\big[E(Y\mid X)\big]$$

**方差也有对应的分解，而且解释力更强：**

$$\operatorname{Var}(Y)=\underbrace{E\big[\operatorname{Var}(Y\mid X)\big]}_{\text{组内波动}}+\underbrace{\operatorname{Var}\big(E(Y\mid X)\big)}_{\text{组间波动}}$$

```example
title: 接着上面算方差
step: 组内：$\operatorname{Var}(Y\mid X=x)=x\cdot0.5\cdot0.5=\dfrac{x}{4}$，取期望得 $\dfrac{3.5}{4}=0.875$
step: 组间：$\operatorname{Var}\left(\dfrac{X}{2}\right)=\dfrac{\operatorname{Var}(X)}{4}=\dfrac{35/12}{4}\approx0.729$
step: 合计 $\operatorname{Var}(Y)\approx1.604$
answer: 两部分意义不同：0.875 来自"硬币本身随机"，0.729 来自"抛几枚也随机"
```

**这个分解在统计里到处都是**：方差分析（ANOVA）就是在比较组间和组内；分层抽样之所以能降低方差，正是因为它消掉了组间那一项。**知道"波动来自哪一层"，才知道该往哪儿使劲。**

## 五、自测清单

- [ ] 能解释「条件期望是随机变量」这句话的含义
- [ ] 能用全期望公式算分层总体的期望
- [ ] 能写出条件方差分解并说明两项各自的含义

```quiz
choice | 迭代期望公式是 | $E[E(Y\|X)]=E(X)$ ;; $E[E(Y\|X)]=E(Y)$ ;; $E(Y\|X)=Y$ ;; $D(Y\|X)=D(Y)$ | B | 对条件期望再取期望得到原期望。
blank | 条件期望 $E(Y\|X)$ 是关于什么的函数 | X ;; 随机变量X | 它随 $X$ 的取值变化。
self | 说出条件方差公式的含义 | 总方差等于组内方差的平均加上组间均值的方差 | 分解的是波动来源。
```
