---
type: note
subject: 数学（二）
course: 22408
source: 个人第四章草稿与笔记
status: active
part: 4
tags:
  - 数学
  - 高数
  - 不定积分
  - 解题推演
aliases:
  - 高数 Part4｜不定积分解题推演
---

# 高数 Part 4｜不定积分解题推演

**定义与结论：** [[MATH-P4-Knowledge]]；**前章：** [[MATH-P3-Exercises]] · [[MATH-P5-Exercises|后章 · 定积分]]。

## 1. 凑微分：内层函数与系数

### 把 $\ln x+2$ 看成一个整体

求 $\displaystyle\int\frac{(\ln x+2)^2}{x}\,dx$，$x>0$。令 $u=\ln x+2$，则 $du=dx/x$，所以

$$
\int\frac{(\ln x+2)^2}{x}\,dx=\frac{(\ln x+2)^3}{3}+C.
$$

求导时，三次幂带出的 $3$ 与分母抵消，内层求导又给出 $1/x$。若展开结果，则应为 $\frac13(\ln x)^3+2(\ln x)^2+4\ln x+C$；用二项式展开可核对系数。

### 从分母识别 $\arctan\sqrt{x}$ 的微分（Differential）

求 $\displaystyle\int\frac{\arctan\sqrt{x}}{\sqrt{x}(1+x)}\,dx$，$x>0$。因为

$$
d(\arctan\sqrt{x})=\frac{dx}{2\sqrt{x}(1+x)},
$$

被积式恰为 $2u\,du$，其中 $u=\arctan\sqrt{x}$。故结果为 $(\arctan\sqrt{x})^2+C$。这里最容易漏掉来自 $d\sqrt{x}$ 的 $1/2$。

### 怎样拆开根号上方的 $2-x$

求 $\displaystyle\int\frac{2-x}{\sqrt{3+2x-x^2}}\,dx$，$-1<x<3$。令 $u=3+2x-x^2=4-(x-1)^2$；分子拆为 $2-x=(1-x)+1$，前半段正好是 $du/2$，后半段套反正弦公式：

$$
\int\frac{2-x}{\sqrt{3+2x-x^2}}\,dx
=\sqrt{3+2x-x^2}+\arcsin\frac{x-1}{2}+C.
$$

直接求导时，根号项给出 $(1-x)/\sqrt{u}$，反正弦项给出 $1/\sqrt{u}$，相加还原原式。类似地，$\int\sec^2x\,dx=\tan x+C$；识别导数以后，不需要再给 $dx$ 另造一个变量。

## 2. 根式换元前先整理形状

### 将 $\tan x/\sqrt{\cos x}$ 改写为余弦的幂（Power）

求 $\displaystyle\int\frac{\tan x}{\sqrt{\cos x}}\,dx$，在 $\cos x>0$ 的区间上。改写为 $\sin x/\cos^{3/2}x$，令 $u=\cos x$，$du=-\sin x\,dx$，得到

$$
-\int u^{-3/2}\,du=\frac{2}{\sqrt{\cos x}}+C.
$$

核对符号：$d(2\cos^{-1/2}x)=\sin x\cos^{-3/2}x\,dx$。换元后是负的幂积分，积分结果也带负号，两次负号相消。

### 把 $x(4-x)$ 配成平方差

求 $\displaystyle\int\frac{dx}{\sqrt{x(4-x)}}$，$0<x<4$。配方 $x(4-x)=4-(x-2)^2$，直接套公式得

$$
\arcsin\frac{x-2}{2}+C.
$$

### 令 $t=\sqrt{1+e^x}$ 后怎样消去 $e^x$

求 $\displaystyle\int\sqrt{1+e^x}\,dx$。令 $t=\sqrt{1+e^x}>1$，则 $e^x=t^2-1$，$dx=2t\,dt/(t^2-1)$。积分化为

$$
\int\frac{2t^2}{t^2-1}\,dt
=2t+\ln\left|\frac{t-1}{t+1}\right|+C.
$$

代回 $t$ 后结果为

$$
2\sqrt{1+e^x}+\ln\frac{\sqrt{1+e^x}-1}{\sqrt{1+e^x}+1}+C.
$$

这里 $t>1$，所以对数真数为正。核对时把结果先看成 $t$ 的函数，求导得 $2t^2/(t^2-1)$，再乘 $dt/dx$ 即回到 $t$。

## 3. 根式换元：先固定区间

### 根号下是 $a^2-x^2$，分子是 $x^2$

求 $\displaystyle\int\frac{x^2}{\sqrt{a^2-x^2}}\,dx$，$a>0$、$|x|<a$。令 $x=a\sin t$、$t=\arcsin(x/a)\in(-\pi/2,\pi/2)$，则 $\sqrt{a^2-x^2}=a\cos t>0$，原积分变为 $a^2\int\sin^2t\,dt$。用半角公式并换回 $x$：

$$
\int\frac{x^2}{\sqrt{a^2-x^2}}\,dx
=\frac{a^2}{2}\arcsin\frac{x}{a}-\frac{x}{2}\sqrt{a^2-x^2}+C.
$$

同一根式下若分子只有 $x$，凑微分更短：$\int x/\sqrt{a^2-x^2}\,dx=-\sqrt{a^2-x^2}+C$。先看分子能否配出根号内层的导数，再决定是否用三角换元。

## 4. 分部积分：降次与循环

### 对 $xe^x$ 分部一次

求 $\int xe^x\,dx$，取 $u=x$、$dv=e^x\,dx$，得 $xe^x-\int e^x\,dx=(x-1)e^x+C$。

### 对 $x^2e^{2x}$ 连续分部两次

求 $\int x^2e^{2x}\,dx$ 时，取 $u=x^2$、$dv=e^{2x}\,dx$，连续分部两次：

$$
\int x^2e^{2x}\,dx
=e^{2x}\left(\frac{x^2}{2}-\frac{x}{2}+\frac14\right)+C.
$$

每次求导使多项式降一次，指数函数的原函数则带出 $1/2$；最后对括号求导可检查三个系数。

### 两次分部后再次出现 $\int e^x\sin 2x\,dx$

求 $I=\int e^x\sin2x\,dx$。两次分部后会重新出现 $I$：

$$
I=e^x\sin2x-2\int e^x\cos2x\,dx
=e^x(\sin2x-2\cos2x)-4I.
$$

移项得

$$
\int e^x\sin2x\,dx=\frac{e^x}{5}(\sin2x-2\cos2x)+C.
$$

循环分部的关键是把重新出现的原积分移到等号同侧，不在中途随意加入多个独立的 $C$。

## 5. 对数与反三角函数：选择可微的一项

### 将 $\ln x$ 与 $(1-x)^{-2}$ 分开

求 $\displaystyle\int\frac{\ln x}{(1-x)^2}\,dx$，$x>0$、$x\ne1$。取 $u=\ln x$、$dv=dx/(1-x)^2$，则 $v=1/(1-x)$：

$$
\begin{aligned}
\int\frac{\ln x}{(1-x)^2}\,dx
&=\frac{\ln x}{1-x}-\int\frac{dx}{x(1-x)}\\
&=\frac{\ln x}{1-x}-\ln x+\ln|1-x|+C.
\end{aligned}
$$

$x>1$ 时必须保留 $\ln|1-x|$，而不能写成无实数意义的 $\ln(1-x)$。

### 处理 $\ln(\sin x)$ 与 $1/\sin^2 x$ 的乘积

求 $\displaystyle\int\frac{\ln(\sin x)}{\sin^2x}\,dx$，取 $\sin x>0$ 的区间。令 $u=\ln(\sin x)$、$dv=\csc^2x\,dx$，则 $du=\cot x\,dx$、$v=-\cot x$。于是

$$
-\cot x\ln(\sin x)+\int\cot^2x\,dx
=-\cot x\ln(\sin x)-\cot x-x+C.
$$

最后一步用 $\cot^2x=\csc^2x-1$，可避免再次分部。

### 先用 $t=e^x$ 化简 $\arcsin(e^x)/e^x$

求 $\displaystyle\int\frac{\arcsin(e^x)}{e^x}\,dx$，$x<0$。令 $t=e^x\in(0,1)$，原积分为 $\int\arcsin t/t^2\,dt$。取 $u=\arcsin t$、$dv=dt/t^2$，则

$$
\int\frac{\arcsin t}{t^2}\,dt
=-\frac{\arcsin t}{t}+\int\frac{dt}{t\sqrt{1-t^2}}
=-\frac{\arcsin t}{t}+\ln\frac{t}{1+\sqrt{1-t^2}}+C.
$$

将 $t=e^x$ 换回即可。求导时，分部产生的 $1/[t\sqrt{1-t^2}]$ 应与对数项的导数相抵消。

## 6. 有理式：分子拆成分母导数与剩余项

### 分母为 $x^2-6x+13$ 时怎样拆 $x+5$

求 $\displaystyle\int\frac{x+5}{x^2-6x+13}\,dx$。分母为 $(x-3)^2+4$，而分子 $x+5=(x-3)+8=\frac12(2x-6)+8$，所以

$$
\int\frac{x+5}{x^2-6x+13}\,dx
=\frac12\ln(x^2-6x+13)+4\arctan\frac{x-3}{2}+C.
$$

关键是分解后剩余常数为 **$8$**；再由 $\int dx/[(x-3)^2+4]=\tfrac12\arctan((x-3)/2)+C$ 得到系数 $4$。

### 用 $x^2+1$ 改写 $x^4+2x^2+5$

求 $\displaystyle\int\frac{x}{x^4+2x^2+5}\,dx$。令 $u=x^2+1$，则分母 $u^2+4$、$x\,dx=du/2$，故结果为 $\frac14\arctan((x^2+1)/2)+C$。

### 同时处理 $2-x$ 和 $\sqrt{1-x}$

求 $\displaystyle\int\frac{dx}{(2-x)\sqrt{1-x}}$，$x<1$。令 $t=\sqrt{1-x}>0$，则 $dx=-2t\,dt$、$2-x=1+t^2$，结果为 $-2\arctan\sqrt{1-x}+C$。第二换元法要把分母中的 $2-x$ 也写成 $t$。

## 7. 分段函数的原函数要拼接常数

### $e^x$ 与 $\cos x$ 在零点怎样拼接原函数（Antiderivative）

设 $f(x)=e^x$（$x\ge0$），$f(x)=\cos x$（$x<0$），求它在实数轴上的原函数。两侧分别积分为 $e^x+C_+$ 与 $\sin x+C_-$。要在 $0$ 可导，原函数先须连续，因此 $1+C_+=C_-$。令 $C_+=C$，得到

$$
F(x)=\begin{cases}e^x+C,&x\ge0,\\ \sin x+1+C,&x<0.\end{cases}
$$

再验 $F'(0)=\lim_{h\to0}[F(h)-F(0)]/h=1=f(0)$，两侧导数也接上。分别积分后若直接给两侧同一个常数，函数值会在 $0$ 跳开，不能成为全轴原函数。

## 8. 抽象函数先保留符号再分部积分

### 已知 $f(x)=\sin x/x$，求 $\int x^3 f^\prime(x)\,dx$

已知 $f(x)=\sin x/x$（$x\ne0$），求 $\int x^3f'(x)\,dx$。不用先展开商的导数；取 $u=x^3$、$dv=f'(x)\,dx$，则

$$
\begin{aligned}
\int x^3f'(x)\,dx
&=x^3f(x)-3\int x^2f(x)\,dx\\
&=x^2\sin x-3\int x\sin x\,dx\\
&=x^2\sin x+3x\cos x-3\sin x+C.
\end{aligned}
$$

在 $x\ne0$ 的各区间上求导可核对。保留 $f'$ 的形式先分部，能让 $x^3$ 降次后再代入已知 $f$。

## 9. 复合反三角式与根式的配合

### 分开处理 $\arcsin\sqrt{x}$ 和 $\ln x$

求 $\displaystyle\int\frac{\arcsin\sqrt{x}+\ln x}{\sqrt{x}}\,dx$，$0<x<1$。分成两项，令 $t=\sqrt{x}$ 后，第一项为 $2\int\arcsin t\,dt$，第二项为 $\int x^{-1/2}\ln x\,dx$。分别分部，得到

$$
2\sqrt{x}\arcsin\sqrt{x}+2\sqrt{1-x}
+2\sqrt{x}\ln x-4\sqrt{x}+C.
$$

### 约去 $\sqrt{x}$ 后怎样处理 $\sqrt{1-x}$

求 $\displaystyle\int\frac{\sqrt{x}}{\sqrt{1-x}}f(x)\,dx$，其中 $f(x)=\arcsin\sqrt{x}/\sqrt{x}$、$0<x<1$。先约去 $\sqrt{x}$，再注意 $dx/\sqrt{1-x}=-2\,d\sqrt{1-x}$：

$$
\begin{aligned}
\int\frac{\arcsin\sqrt{x}}{\sqrt{1-x}}\,dx
&=-2\sqrt{1-x}\arcsin\sqrt{x}
+2\int\sqrt{1-x}\,d(\arcsin\sqrt{x})\\
&=-2\sqrt{1-x}\arcsin\sqrt{x}+2\sqrt{x}+C.
\end{aligned}
$$

最后一步用 $d(\arcsin\sqrt{x})=dx/[2\sqrt{x}\sqrt{1-x}]$；先化简题设再选分部对象，比直接对 $f$ 求导短。
