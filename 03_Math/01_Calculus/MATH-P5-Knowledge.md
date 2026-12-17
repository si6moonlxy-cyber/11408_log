---
type: note
subject: 数学（二）
course: 22408
source: 武忠祥高数基础课讲义与课堂板书、个人第五章笔记与草稿、历年试卷
status: active
part: 5
tags:
  - 数学
  - 高数
  - 定积分
aliases:
  - 高数 Part5｜定积分知识主干
---

# 高数 Part 5｜定积分（Definite Integral）知识主干

[[MATH-P5-Exercises|解题推演]] · [[MATH-P4-Knowledge|前章 · 不定积分]]

## 从求和到求导

把曲线下的一段面积切成小条，得到定积分（definite integral）。让右端点移动，面积就成了函数。再问它变化得多快，就回到了导数。

| 看到什么 | 先辨认什么 | 关键一步 |
|---|---|---|
| $n$ 项和的极限 | 每小段的宽与取样点 | 提出 $1/n$，把 $k/n$ 看成 $x$ |
| 图像、大小比较 | 正负、积分方向、区间长度 | 先比较图形或函数，再计算 |
| 平均值等于某个函数值 | 积分区间的长度 | 先找到等值点，再用罗尔定理 |
| 积分里有 $x$ 和 $t$ | $x$ 出现在端点还是被积式中 | 先拆项或换元，再对端点求导 |
| 变上限积分趋零 | 被积函数与上限各自的阶 | 积分使幂次加一，再代入上限 |

## 5.1 定义与黎曼和（Riemann Sum）

将 $[a,b]$ 分为 $n$ 段，第 $i$ 段宽 $\Delta x_i=x_i-x_{i-1}$，任取 $\xi_i\in[x_{i-1},x_i]$。若最大段宽 $\lambda=\max_i\Delta x_i$ 趋零时，下式对任意分法和取点都趋于同一有限值，就称 $f$ 在此区间可积。

$$
\int_a^b f(x)\,dx=\lim_{\lambda\to0}\sum_{i=1}^n f(\xi_i)\Delta x_i.
$$

$\lambda\to0$ 保证每一段都变细。仅有 $n\to\infty$，仍可能一直保留一段固定宽度。积分变量只在积分号内起作用，换字母不改变结果。

等分并取右端点时，$\Delta x=(b-a)/n$，$\xi_k=a+k\Delta x$。在 $[0,1]$ 上就得到 $\frac1n\sum_{k=1}^n f(k/n)\to\int_0^1 f(x)\,dx$。对照 [[MATH-P5-Exercises#同一个分母，两种分子]]，分子里多出的 $k$ 会改变取样高度。

## 5.2 可积性（Integrability）与原函数

普通黎曼积分要求有界。闭区间上连续、单调，或有界且仅有有限个间断点，任一条件都足以保证可积。有界本身不够，狄利克雷函数在有理点取 1、无理点取 0，分别选这两类取样点就得到两个不同的和。

| 已知条件 | 可以推出什么 | 还要分清什么 |
|---|---|---|
| $f$ 连续 | 可积，且有原函数（antiderivative） | 连续是充分条件 |
| $f$ 有原函数 | $f$ 具有导数的介值性 | $f$ 可以不连续 |
| $f$ 有界可积 | $F(x)=\int_a^x f(t)\,dt$ 连续 | $F$ 在 $f$ 的跳跃点可能不可导 |

若 $\lvert f\rvert\le M$，则 $\lvert F(x+h)-F(x)\rvert\le M\lvert h\rvert$。这解释了为什么被积函数可以跳跃，累积量却不会跳跃。对照 [[MATH-P4-Knowledge]] 与 [[MATH-P5-Exercises#2013 年 数学（二） 第 3 题]]。

## 5.3 几何意义与积分方向

当 $a<b$ 时，曲线在横轴上方的面积记正，下方记负。定积分等于两者的代数和，几何总面积为 $\int_a^b\lvert f(x)\rvert\,dx$。交换上下限再变一次号。沿途经过 $c$ 时，

$$
\int_a^b f=\int_a^c f+\int_c^b f,\qquad \int_b^a f=-\int_a^b f.
$$

若 $f$ 在对称区间可积，从零起算的 $F(x)=\int_0^x f(t)\,dt$ 在 $f$ 为奇函数时为偶函数，在 $f$ 为偶函数时为奇函数。把 $F(-x)$ 中的 $t$ 换成 $-u$，得到 $-\int_0^x f(-u)\,du$。下限换成其他点会引入常数，需重新判断。见 [[MATH-P5-Exercises#2007 年 数学（二） 第 3 题]]。

## 5.4 比较与积分中值定理（Mean Value Theorem for Integrals）

在 $a<b$ 且函数可积时，$f\le g$ 可推出 $\int_a^b f\le\int_a^b g$。若两者连续且至少一点严格小于，积分也严格小于。由此得到

$$
m(b-a)\le\int_a^b f(x)\,dx\le M(b-a)\quad(m\le f\le M),\qquad
\left|\int_a^b f(x)\,dx\right|\le\int_a^b |f(x)|\,dx.
$$

连续函数能取到自己的平均高度。若 $f$ 在 $[a,b]$ 连续，则存在 $\xi\in(a,b)$ 使 $f(\xi)=\frac1{b-a}\int_a^b f(x)\,dx$。图形上，宽为 $b-a$、高为 $f(\xi)$ 的矩形与原积分有相同的有向面积。

若再有连续且不变号的权函数 $g$，则存在 $\xi\in(a,b)$ 使 $\int_a^b f g=f(\xi)\int_a^b g$。把容易估计的因子取成 $f$，保留容易积分的权重。见 [[MATH-P5-Exercises#2017 年 数学（二） 第 15 题]]。

## 5.5 变上限积分（Integral with a Variable Upper Limit）

设 $F(x)=\int_a^x f(t)\,dt$。差商 $\frac1h\int_x^{x+h}f(t)\,dt$ 是一小段的平均高度。在 $f$ 连续的内点，平均高度趋向 $f(x)$，故 $F'(x)=f(x)$。

若 $f$ 连续、上下限可导，且端点都在定义区间内，则

$$
\frac{d}{dx}\int_{u(x)}^{v(x)} f(t)\,dt
=f(v(x))v'(x)-f(u(x))u'(x).
$$

右端增加的量减去左端移走的量。若积分内还显含 $x$，先看 [[MATH-P5-Exercises#四种求导入口]]。分段函数先确定从固定下限到 $x$ 经过了哪些分界点。

**估阶。** 当 $t\to0^+$ 时，若 $f(t)\sim Ct^m$，$m>-1$，且 $\varphi(x)\sim Ax^n$，$A>0,n>0,C\ne0$，在相应积分存在时有

$$
\int_0^{\varphi(x)} f(t)\,dt
\sim \frac{C}{m+1}\varphi(x)^{m+1}
\sim \frac{CA^{m+1}}{m+1}x^{n(m+1)}\quad(x\to0^+).
$$

先把 $f(t)$ 夹在同号幂函数的常数倍之间再积分，即可得到首项。比较阶数用 $n(m+1)$，求极限还要保留系数。见 [[MATH-P5-Exercises#2020 年 数学（二） 第 1 题]]。

## 5.6 定积分的计算

| 工具 | 公式与条件 |
|---|---|
| 牛顿–莱布尼茨公式（Newton–Leibniz Formula） | $f$ 连续且 $F'=f$ 时，$\int_a^b f(x)\,dx=F(b)-F(a)$，常数相消 |
| 换元法（Substitution） | $x=\varphi(t)$ 连续可微，$\varphi(\alpha)=a,\varphi(\beta)=b$，$f$ 在所经区间连续时，$\int_a^b f(x)\,dx=\int_\alpha^\beta f(\varphi(t))\varphi'(t)\,dt$ |
| 分部积分法（Integration by Parts） | $u,v$ 连续可微时，$\int_a^b u\,dv=[uv]_a^b-\int_a^b v\,du$，先算边界项 |
| 周期与对称 | 连续周期函数在任一完整周期上的积分相同。若 $g(a+b-x)=g(x)$，则 $\int_a^b xg(x)\,dx=\frac{a+b}{2}\int_a^b g(x)\,dx$ |

对 $a>0$，配方 $\sqrt{2ax-x^2}=\sqrt{a^2-(x-a)^2}$ 后，圆心从原点移到 $(a,0)$。从 $0$ 积到 $a$ 得四分之一圆面积 $\pi a^2/4$，积到 $2a$ 得半圆面积 $\pi a^2/2$。对照 [[MATH-P5-Exercises#配方后取圆的哪一部分]]。

**华里士公式（Wallis Formula）。** 令 $I_n=\int_0^{\pi/2}\sin^n x\,dx=\int_0^{\pi/2}\cos^n x\,dx$。对整数 $n\ge2$，$I_n=\frac{n-1}{n}I_{n-2}$。偶数次降到 $I_0=\pi/2$，奇数次降到 $I_1=1$。见 [[MATH-P5-Exercises#对称换元消去乘子]]。
