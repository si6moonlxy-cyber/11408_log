---
type: note
subject: 数学（二）
course: 22408
source: 武忠祥高数基础课、个人第六章笔记与草稿、历年试卷
status: active
part: 6
tags:
  - 数学
  - 高数
  - 定积分应用
aliases:
  - 高数 Part6｜定积分的应用知识主干
---

# 高数 Part 6｜定积分的应用（Applications of Definite Integrals）知识主干

[[MATH-P6-Exercises|解题推演]] · [[MATH-P5-Knowledge|前章 · 定积分与反常积分]]

## 同一张图，先看要求的量

把区域切成窄条，或把曲线切成短弧。先画出其中一小段，再看它对总量贡献了多少。

| 所求量 | 取出的部分 | 微元 | 最容易混淆的量 |
|---|---|---|---|
| 平面面积（area） | 宽 $dx$ 的竖条 | 上下边界的高度差乘 $dx$ | 换成横条就取右减左 |
| 旋转体体积（volume of revolution） | 垂直于轴的切片 | $dV=\pi(R^2-r^2)\,dx$，轴沿 $x$ 方向 | 外、内半径分别平方 |
| 旋转体体积 | 平行于轴的窄条 | $dV=2\pi r h\,dr$ | $r$ 是到轴的距离，$h$ 是条长 |
| 弧长（arc length） | 一小段曲线 | $ds=\sqrt{dx^2+dy^2}$ | 斜边长度通常大于投影 |
| 旋转曲面面积（surface area of revolution） | 短弧扫出的窄带 | $dS=2\pi r\,ds$ | 乘弧长，不能直接乘投影宽度 |

## 6.1 平面面积（Area）

直角坐标下，竖切看上下，横切看左右。若边界在区间内交换位置，就在交点分段。选择能让一条线段贯穿区域、端点表达式变化最少的方向。

$$
S=\int_a^b|f(x)-g(x)|\,dx
=\iint_D1\,dA.
$$

这里 $D$ 是两条曲线在 $a\le x\le b$ 间围出的区域，$dA$ 是面积微元。若用横条，先固定 $y$，宽度为 $x_R(y)-x_L(y)$。见 [[MATH-P6-Exercises#双曲线与直线围成的区域]]。

极坐标（polar coordinates）下，若每条射线从原点出发到 $r=\rho(\theta)\ge0$，且区域恰好扫过一次，则

$$
S=\int_\alpha^\beta\int_0^{\rho(\theta)} r\,dr\,d\theta
=\frac12\int_\alpha^\beta\rho^2(\theta)\,d\theta.
$$

这与小扇形面积 $\frac12r^2\,d\theta$ 一致。有内边界时减去内扇形。见 [[MATH-P6-Exercises#2013 年 数学（二） 第 11 题]]。

## 6.2 旋转体体积（Volume of Revolution）

取 $D=\{(x,y):a\le x\le b,\ 0\le y\le f(x)\}$，其中 $a\ge0$、$f$ 连续非负。想象在固定的 $x$ 处画一条从 $0$ 到 $f(x)$ 的竖线。

| 同一根竖条 | 绕 $x$ 轴 | 绕 $y$ 轴 |
|---|---|---|
| 与轴的关系 | 垂直 | 平行 |
| 旋转后的形状 | 半径 $f(x)$ 的圆盘 | 半径 $x$、高 $f(x)$ 的薄壳 |
| 累积体积 | $V_x=\pi\int_a^b f^2(x)\,dx$ | $V_y=2\pi\int_a^b xf(x)\,dx$ |

**红笔订正**　用面积微元推导时，绕 $x$ 轴的半径是区域内一点的纵坐标 $y$。整根竖条上，半径从 $0$ 变到 $f(x)$。绕 $y$ 轴时，整条上的半径才固定为 $x$。

$$
V_x=2\pi\int_a^b\!\int_0^{f(x)}y\,dy\,dx,\qquad
V_y=2\pi\int_a^b\!\int_0^{f(x)}x\,dy\,dx.
$$

**推广到直线轴。** 区域位于旋转轴一侧时，绕 $Ax+By+C=0$ 旋转一周，$A^2+B^2>0$，有

$$
V=2\pi\iint_D R(x,y)\,dA,\qquad R(x,y)=\frac{|Ax+By+C|}{\sqrt{A^2+B^2}}.
$$

若区域跨轴，要检查两侧扫出的体积是否重叠。比较 [[MATH-P6-Exercises#2015 年 数学（二） 第 16 题]] 与 [[MATH-P6-Exercises#2012 年 数学（二） 第 17 题]]，后者要扣掉内孔。

## 6.3 曲线弧长（Arc Length）

设曲线分段光滑，按下表所用变量沿曲线走一次。把一小段近似成直角三角形的斜边，三种写法都来自 $ds^2=dx^2+dy^2$。

| 曲线表示 | 弧长微元（变量递增） |
|---|---|
| $y=f(x)$ | $ds=\sqrt{1+[f'(x)]^2}\,dx$ |
| $x=x(t),\ y=y(t)$ | $ds=\sqrt{[x'(t)]^2+[y'(t)]^2}\,dt$ |
| $r=\rho(\theta)$ | $ds=\sqrt{\rho^2+(\rho')^2}\,d\theta$ |

极坐标下，径向位移为 $d\rho$，切向位移为 $\rho\,d\theta$。若 $y$ 本身是积分，先调用 [[MATH-P5-Knowledge#5.5 变上限积分（Integral with a Variable Upper Limit）]] 求斜率，见 [[MATH-P6-Exercises#2011 年 数学（二） 第 11 题]]。

## 6.4 旋转曲面面积（Surface Area of Revolution）

短弧旋转一周扫出窄带，周长为 $2\pi r$，斜宽为 $ds$。当曲面没有重复覆盖时，侧面积为 $S=2\pi\int_L r\,ds$，其中 $r$ 是弧上点到轴的距离。绕 $x$ 轴时，

$$
\begin{aligned}
S&=2\pi\int_a^b|f(x)|\sqrt{1+[f'(x)]^2}\,dx\\
&=2\pi\int_{t_1}^{t_2}|y(t)|\sqrt{x'(t)^2+y'(t)^2}\,dt\\
&=2\pi\int_\alpha^\beta|\rho(\theta)\sin\theta|\sqrt{\rho^2+(\rho')^2}\,d\theta .
\end{aligned}
$$

三行表示同一条母线的三种写法。绕 $y$ 轴时半径换成 $|x|$。若题目要求封闭体的总表面积，还要检查端面。

## 6.5 物理应用与微元法

先确定变量范围，再写一小段贡献的量，最后积分。判断微元是否合理，可以先核对单位。

| 物理量 | 一小部分的贡献 | 累积时注意 |
|---|---|---|
| 液体压力 | 水平窄条受力 $dF=\rho gh\,dA$ | 密度 $\rho$ 恒定，深度 $h$ 从液面向下量，取表压 |
| 变力做功 | $dW=F_\parallel(x)\,dx$ | 取力沿运动方向的有符号分量 |
| 万有引力 | 对质量 $M$ 的引力大小 $dF=GM\,dm/r^2$ | $r$ 为距离，方向变化时先分解再累加 |
| 质心 | 质量微元的矩为 $x\,dm$、$y\,dm$ | $\bar x=\int x\,dm/\int dm$，$\bar y$ 同理，总质量为正 |
