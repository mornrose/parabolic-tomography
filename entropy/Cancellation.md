# 完整 Fock 反例必须怎样约分

在非普通放大曲线的每一步，先取互素多项式提升 $P_n$，再计算三个平移行向量的四个三阶子式。记四个子式的首一最大公因子的次数为 $g_{n+1}$。这是本篇唯一的 $g$ 记号，与极限核的标量因子分开。令 $W_n$ 为 $P_n$ 四个分量的 Wronskian 的次数。它计数有限复平面的零点，包含重数。所有结论均针对特征零下的实际约分。

## 1　正反两向的精确关系

先作常数换基，设四个分量的次数为 $d_0<d_1<d_2<d_3=D_n$。换基只给子式向量作常可逆变换及常数缩放，所以 $g_{n+1}$ 不变。则 $W_n=\sum d_i-6$。删去第 $i$ 列的三阶子式次数为 $\sum d_j-d_i-3$，因为三点差商首项是非零 Vandermonde 积乘常数。四个次数仍互异。相加后每项减去 $g_{n+1}$，再减 6 得
$$
 W_{n+1}=3W_n-4g_{n+1}.
 \tag{1}
$$
同理，从第 $n+1$ 个节点用 $T_{-a_n}$ 取回第 $n$ 个节点。三行独立由同一首项计算保证，且其对应的三个超平面都包含原点向量 $P_n(x)$，故逆变换恢复原射影曲线。于是 $W_n\le3W_{n+1}$。非普通初值下 $W_1>0$，因此
$$
 \tfrac13\le W_{n+1}/W_n\le 3,\qquad 0\le\rho_n:=g_{n+1}/W_n\le \tfrac23 .
 \tag{2}
$$
各步无穷远的四个次数差只在正、对偶两组固定值中交替，故 $W_n=4D_n+O(1)$。

## 2　消去的次数及频率

假定存在对应的非零 Fock 极限。由 [前文的放大论证](../lab/Growth.md)，$D_n\le m_n+L$，且 $\sum_{n\le N}m_n=O(N^4)$，所以 $W_n=O(n^4)$。又因 $W_n$ 是正整数，$0\le\log W_n\le4\log n+O(1)$。

对任一连续步号区间 $I=[a,b)$，记 $H=b-a$，$J$ 为 $g_{n+1}>0$ 的步数。无约分的增长率恰为 3，其余步增长率至少为 $1/3$，从而
$$
 (H-2J)\log3\le \log W_b-\log W_a .
$$
因此在任何 $b\to\infty$ 且 $H/\log b\to\infty$ 的区间序列上，
$$
 \boxed{\liminf J/H\ge\tfrac12.}
 \tag{3}
$$
还可估计平均消去量。设 $f(t)=\log(3-4t)$，在 $[0,2/3]$ 上凹。其端点弦和 Jensen 不等式给出
$$
 (1-3\bar\rho)\log3\ \le\,
 \frac{\log W_b-\log W_a}{H}\ \le\ \log(3-4\bar\rho),
 \qquad \bar\rho=H^{-1}\sum_{n\in I}\rho_n.
$$
故相同区间内 $1/3-o(1)\le\bar\rho\le1/2+o(1)$。特别地对每个固定 $0<\lambda<1/3$，满足 $g_{n+1}\ge\lambda W_n$ 的步数比例至少为
$$
 \frac{1/3-\lambda}{2/3-\lambda}-o(1).
$$
取 $\lambda=1/6$ 即至少 $1/3-o(1)$。当 $D_n\to\infty$ 时，这要求相当多的步骤消去与输入次数同阶的公因子。式 (3) 是渐近下密度结论，不能逐个有限区间直接套用。

对大约分步数还有更强的估计。若 $0<\lambda<1/2$，记 $J_\lambda$ 为 $\rho_n\ge\lambda$ 的步数。剩余步增长率大于 $3-4\lambda$，所以
$$
 \frac{J_\lambda}H\ \ge\
 \frac{\log(3-4\lambda)}{\log\!\big(3(3-4\lambda)\big)}-o(1).
$$
取 $\lambda=1/6$，下密度至少为 $\log(7/3)/\log 7$，约 $43.54\%$。

## 3　还差多少才能排除

若任何一条实际出现的放大轨道在一列长度远大于 $\log b$ 的区间内，约分比例至多 $1/2-\delta$，其中 $\delta>0$ 固定，则 (3) 的反证已经足以排除 Fock 极限。甚至只需在某些长度为常数倍 $\log b$ 的区间上控制平均增长。例如若 $W_a\gg_\varepsilon a^{\alpha-\varepsilon}$，其中通用情况 $\alpha=1$，无理差比 $\alpha=2$，且连续 $H$ 步完全不约分，则
$$
 3^H\ll_\varepsilon (a+H)^4/a^{\alpha-\varepsilon}.
$$
故沿 $a\to\infty$ 的无约分区段，$\limsup H/\log_3 a\le4-\alpha$。先从 $3^H\ll(a+H)^4$ 得 $H=O(\log a)$，再代回并令 $\varepsilon\downarrow0$ 即可。等距纯折叠轨道由 [一阶变分](Folded.md) 单独排除，无须在此用其 $W_n$。

另一种等价于消除指数主项的必要条件由 (1) 直接求和得到
$$
 \sum_{j=2}^\infty\frac{4g_j}{3^{j-1}}=W_1,\qquad
 \sum_{j>N}\frac{4g_j}{3^{j-1}}=\frac{W_N}{3^{N-1}}.
$$
这些结论没有证明约分稀少。要排除全部非零 Fock 极限，还需对所有可能出现的剩余轨道证明足够强的正增长，或给出独立的解析障碍。
