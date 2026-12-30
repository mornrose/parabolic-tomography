# 文献核对与可能的重合

检索日期为 2026 年 12 月 31 日。此次重点是同一素数下连续多对接近互逆的平移、投影曲线的极点分裂、单变量有理次数以及降模时的额外约分。按公开摘要、可读的正文片段和讲义比对，未定位到对这个指定步长和简单拐点给出相同增长下界的公开定理。这个检索不能证明优先权。

## 极点计数有直接先例

[Halburd，Elementary exact calculations of degree growth and entropy for discrete equations](https://discovery.ucl.ac.uk/id/eprint/1557890/) 研究有理函数域上的二阶离散方程，从奇性分析计算迭代次数。以极点或无穷远原像计算次数的方法已经存在。本稿处理三点射影对偶，使用连续细分的非阿基米德盘给出下界。UCL 条目与检索片段可读，PMC 页面直接打开时要求浏览器验证，未通过该页面通读全文。

[Halburd 与 Korhonen，Three approaches to detecting discrete integrability](https://arxiv.org/abs/1704.07927) 分别讨论亚纯函数阶、函数域次数与算术高度。[Roberts 与 Tran，Algebraic entropy of (integrable) lattice equations and their reductions](https://arxiv.org/abs/1703.01069) 讨论格方程的次数增长及约分。本稿没有调用这些系统的可积性准则，也没有由超多项式下界推出正的指数增长率。

## 约化与射影对偶

[Kanki，Integrability of Discrete Equations Modulo a Prime](https://arxiv.org/abs/1209.1715) 将几乎好约化用于离散可积性。[Glick，On singularity confinement for the pentagram map](https://arxiv.org/abs/1110.0868) 讨论五角映射中的奇性消失。[Khesin 与 Soloviev，Integrability of higher pentagram maps](https://arxiv.org/abs/1204.0756) 给出高维射影邻点操作及连续极限背景。它们与本文的相似之处在于用离散射影操作和特殊位置控制演化。这次证明在同一特征零域内保留不同尺度的极点，对每个目标节点只选择一个素数。

## 基本工具

- [Conrad，Infinite Series in p-adic Fields](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf) 提供非阿基米德级数及零点理论背景。经典的单根 Hensel 提升每层均适用。本文最后的闭盘多项式计数另有逐一次因子的直接证明。
- [Bettin 等，A lower bound for the number of Egyptian fractions](https://arxiv.org/abs/2509.10030) 和 [Bleicher、Erdős，Denominators of Egyptian fractions II](https://combinatorica.hu/~p_erdos/1976-10.pdf) 提供不同倒数和计数的研究背景。上轮需要很多可区分的和，本轮只需候选和的数量次指数增长。主稿第 7 节给出用初等分组和素数计数的短证。
- 等距主证明只需[素数定理](https://people.math.harvard.edu/~siu/math213a/prime_number_theorem_nov5_2024.pdf)所给的固定比例区间计数，不需素数短区间猜想。一般代数差比的附录使用上轮 [Windows.md](../flex/Windows.md) 的好根判据。物理模型与相邻层析文献见 [最初的比对](../lab/Literature.md)。

检索词包括 degree growth / singularity counting / p-adic reduction，pentagram maps / translated rational curves / osculating hyperplane，ramification / pole propagation / non-autonomous recurrence，Egyptian fractions / reciprocal subset sums，以及 Bargmann–Fock / phase retrieval / three parabolas。不同坐标、语言、未在摘要中突出的特例以及未公开稿件仍有遗漏可能。
