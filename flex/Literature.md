# 文献与方法比对

本轮于 2026 年 12 月 31 日检索。重点核查变步长三点对偶、约分、模素数约化和形状特化。下列论文按公开摘要和可检索段落作范围比较，工具性文献列出所用结论的出处。未定位到直接处理 $(1,x,x^2,x^4)$ 与步长 $1/[k(k+1)]$ 这组数据的相同结果。未检到不能确立原创性，尤其可能遗漏用差分算子或别的坐标表述的工作。

## 射影迭代中的消去

- [Glick，On singularity confinement for the pentagram map](https://arxiv.org/abs/1110.0868) 讨论平面多边形映射中典型奇性经过有限步后消失，给出绕开奇异步骤的方案。本文处理有理曲线上一参数族的三点降秩，追问整条轨道有多少步出现公因子。局部奇性消失不能直接推出这样的频率结论。
- [Roberts 和 Tran，Algebraic entropy of (integrable) lattice equations and their reductions](https://arxiv.org/abs/1703.01069) 涉及自治、非自治格方程的次数和因子增长，部分结论依赖额外猜想。[Halburd 和 Korhonen，Three approaches to detecting discrete integrability](https://arxiv.org/abs/1704.07927) 分别考察亚纯函数增长、函数域次数和算术高度。本文只把射影轨道的实际约分次数经放大定理转为极限的必要零阶。
- [Xie，Algebraic dynamics and recursive inequalities](https://arxiv.org/abs/2402.12678) 讨论占优有理自映射族的动力次数半连续性及递推不等式。本题的步长依赖编号，有理曲线本身的次数也变化。[超越差比证明](Tuned.md) 只用每个固定步号的系数矩阵秩与形状导数，不引用一般动力次数的连续性。

## 素数与局部放大

- [Kanki，Integrability of Discrete Equations Modulo a Prime](https://arxiv.org/abs/1209.1715) 是在离散方程中借助约化研究奇性的先例。本题的算术论证在头段取密切对偶，选择一对大平移，再追踪同一局部盘里的极点。对固定代数差比，降模可能额外消去公因子。[模 17 的反例](Retention.md) 可直接验算。
- [Conrad，多元 Hensel 引理](https://kconrad.math.uconn.edu/blurbs/gradnumthy/multivarhensel.pdf) 与 [Tate 代数入门](https://cogeometry.com/assets/NAG_3.pdf) 是逐位提升和整闭盘计算的背景。本轮在两个方程的 Jacobian 为单位时作提升。取形状导数时留数可被 $p$ 整除，须在特征零中保留这个极点，再对传播系数作约化。
- [Lenstra，The Chebotarev Density Theorem](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf) 和 [Conrad，Galois Groups as Permutation Groups](https://kconrad.math.uconn.edu/blurbs/galoistheory/galoisaspermgp.pdf) 说明如何以循环型选择多项式在素数下的分解方式。本题对固定不可约三次式选三循环素数，用自然密度版保证充分大的固定比例区间中都有合适素数。

## 平移和与埃及分数

沿用前稿 [Harmonic.md](../entropy/Harmonic.md) 的强制位置估计。它与 [Bettin 等，A lower bound for the number of Egyptian fractions](https://arxiv.org/abs/2509.10030) 中的单位分数计数相关。只为排除 Fock 时，尾段素数已足够，不依赖埃及分数计数的精细增长率。此前有关 Husimi 层析和相位恢复的范围比对见 [第一轮](../lab/Literature.md) 和 [第二轮](../entropy/Literature.md)。

检索词组覆盖 pentagram map / rational curves / osculating planes，Casoratian / simple flex / translated triples，degree growth / common factors / non-autonomous recurrences，specialization / lower semicontinuity / bad reduction，discrete integrability / p-adic singularity confinement。未向任何机构或作者发送稿件。
