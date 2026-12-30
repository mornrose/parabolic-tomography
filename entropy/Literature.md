# 文献比对与已知工具

检索于 2026 年 12 月 31 日。使用公开论文、预印本和相关问题目录，核对题目、摘要、所列具体段落或定理。没有找到同时覆盖这里的非自治步长、任意非普通有理初值的次数下界，或将折叠模型的变分极点计数转化为 Fock 排除的相同陈述。检索有术语和收录范围的限制，不能用作原创优先权证明。

## 代数熵、射影对偶与奇性

- [Bellon、Viallet，Algebraic Entropy](https://arxiv.org/abs/chao-dyn/9805006) 以有理演化映射的次数描述全局复杂度。本轮的 $D_n$ 和 $d_n$ 都针对给定轨道关于单个自变量的次数，另有随步号改变的平移。只有明确对象以后，零指数率的说法才有意义。
- [Khesin、Soloviev，Non-integrability vs. integrability in pentagram maps](https://arxiv.org/abs/1404.6221) 给出多类高维五角映射的射影对偶与可积性讨论。[Glick，On singularity confinement for the pentagram map](https://arxiv.org/abs/1110.0868) 研究奇性在有限次迭代后消失。两者说明三点变换和消去现象已有明确先例。这里需要在平移步长精确为 $1/(k(k+1))$ 时判断约分后的次数。
- [Roberts、Tran，Algebraic entropy of (integrable) lattice equations and their reductions](https://arxiv.org/abs/1703.01069) 关注自治及非自治格方程中的次数和因子。摘要中的部分多项式增长结论以猜想为前提，本文未调用这些结论。[Halburd、Korhonen，Three approaches to detecting discrete integrability](https://arxiv.org/abs/1704.07927) 比较值分布、函数域次数和有理数高度。本文分别处理射影次数、切片增长和有限约化，未将它们相互等同。

## 埃及分数与可辨认的平移

- [Bettin、Grenié、Molteni、Sanna，A lower bound for the number of Egyptian fractions，第 2 节](https://arxiv.org/pdf/2509.10030#page=3) 定义了无法由更小分母的带符号单位分数表示的 $1/N$，并用大素数分组估计可表示的数目。原文说明其工作改进了 Bleicher 与 Erdős 的估计。这与本文 [Harmonic.md](Harmonic.md) 最接近。
- [Erdős 第 321 题的相关证明记录](https://erdosproblems.ai/wiki/problems/unit_fractions/E0321/claims/2026_07_15_young_zhu_luo) 讨论内部子集和彼此不同的最大集合与 $\log E(N)$ 的比较。此处只将该记录作为查重线索，未据此假定某个精确渐近式已经成立。本文需要的位置必须在全部 $1,\ldots,N$ 的有界整数系数关系中都被强迫取零，即使其余位置可以自由选择。还要把这些位置限制在末段，避免丢失早期极点的处理。文中给出比较引理的自足递归证明。
- 计数、选取不重叠素数区间和粗略最小公倍数估计使用 [素数定理](https://people.math.harvard.edu/~siu/math213a/prime_number_theorem_nov5_2024.pdf)。无理高度比的两个投影使用 [Lenstra，The Chebotarev Density Theorem](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3) 中可取自然密度的结论。这里必须固定有限 Galois 扩张后再令区间增长，不要求在扩张次数趋于无穷时有统一误差。

## 检索边界

检索组合包括 algebraic entropy / nonautonomous lattice equations / degree growth / common factors，pentagram maps / projective duality / singularity confinement，Egyptian fractions / harmonic subset sums / dissociated reciprocals，Fock space / phase retrieval / three parabolas / coherent state tomography。对量子读数、平方根平移与有限秩核的前期比对，见[上轮文献说明](../lab/Literature.md)。未公开的工作、论文正文中未单列的特例及不同术语下的等价结论仍可能遗漏。
