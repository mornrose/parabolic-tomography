# 查重与方法来源

检索日期为 2026 年 12 月 31 日。使用公开网页搜索、预印本和论文全文检索，优先核对能直接读到的原文。精确分裂、远处零阶发散和 Fock 任意有限阶构造是三条分别需要核查的命题。下表记录了最相近的结果及适用范围。没有找到给出相同假设和结论的公开陈述，不能据此认定优先权。

## 相近结果

|原文与核查位置|与当前问题的关系|
|---|---|
|[Al Helal、Lebl，Hermitian rank in ideal powers](https://arxiv.org/pdf/2503.05976)，摘要及开头的双次数条件|研究给定多项式幂乘上实解析因子之后的厄米秩下界。基本多项式的双次数至多 $(1,1)$。这里每条曲线的方程是 $(x-y)^2-2(x+y)+1+4c$，有 $(2,2)$ 双次数，而且三条曲线有不同的 $c$。不能直接套用该下界。|
|[Wellershoff，Phase retrieval of entire functions and its implications for Gabor phase retrieval](https://arxiv.org/pdf/2202.03733)，定理 1 与摘要|平行直线上单个整函数的模长恢复包括三线算术条件。此处研究两个平方模之和的差，测量集由平移抛物线构成，目标是退化参数下的整核极限。|
|[Van Herstraeten、Chabaud，Differential hierarchy of the Husimi representation](https://arxiv.org/pdf/2609.29388)，摘要与引言|利用单点导数层次研究 Husimi 函数的物理正性与秩。这里精确的秩四整核仅满足双线性配对消失。Fock 范数和调迹另在有限阶例子中验证。|
|[Cheng、Chiang，Nevanlinna Theory of the Wilson Divided-difference Operator](https://arxiv.org/pdf/1606.05575)，Wilson 平移与有限阶亚纯函数|平方根平移及其值分布理论与逐带延拓有关。本稿还同时要求三个不同中心的三点超平面配对。|
|[Krichever，Analytic theory of difference equations with rational and elliptic coefficients and the Riemann–Hilbert problem](https://arxiv.org/pdf/math-ph/0407018)，第 2 节，尤其引理 2.1|竖带上的解析求解与亚纯延拓有明确先例。原文研究矩阵线性差分系统。精确分裂稿第 2–4 节给出的算子用于非线性的三点配对，并用反射检验投影后的缺陷。|
|[Khesin、Soloviev，Integrability of higher pentagram maps](https://arxiv.org/pdf/1204.0756)，高维对偶与连续包络|以邻点确定超平面、连续极限和密切对偶已有系统研究。本稿双步递推用依赖整数的步长 $1/[n(n+1)]$，并追踪有理提升的约分次数。|
|[Glick，On singularity confinement for the pentagram map](https://arxiv.org/pdf/1110.0868)，引言|离散射影迭代存在有限步后消去奇性的现象。这也是这里不能把未约分子式次数直接当作必要重数的原因。增长证明使用约分后的有理次数和一阶变分。|

表中是具体段落的范围比对，没有声称逐页复现了这些论文。其余检索中仅有摘要、转载或缺少可核实细节的条目未作为证明依据。没有委托外部机构或作者鉴定。

## 标准工具与前稿依赖

- 联合全纯提升使用全纯芽分解及第二 Cousin 问题。参阅 [Weierstrass 预备定理](https://encyclopediaofmath.org/wiki/Weierstrass_preparation_theorem)、[Cousin 问题](https://encyclopediaofmath.org/wiki/Cousin_problems) 和 [Wehler 讲义第 3.3 节](https://www.math.lmu.de/~wehler/20190530_Stein_Manifolds_script.pdf)。只需沿序列精确分裂时，[主稿第 6 节](Exact.md) 的一元乘积法即可。
- 有限阶构造使用分布版 [Paley–Wiener–Schwartz 定理](https://math.mit.edu/~rbm/Problems4.pdf)。稿中重述了前一轮的形式递推。新增步骤是在 $t=2$ 保留可动分母的有限 Taylor 数据，用插值取代统一大幂清极点，并在调迹时固定两个节点上的乘子。
- 三重必要条件来自前稿 Parabola-Splitting-Lab.zip 的 compact_poles.md、exact_poles.md 与 triple_poles.md。新构造独立给出第一对等于 3，使用“最优”一词时另依赖前稿下界。

## 检索词与盲区

检索组合包括 three parabolas / phase retrieval / Bargmann Fock / Husimi rank，Hermitian rank / ideal powers / real analytic，meromorphic solutions / nonlinear difference equations / analytic continuation / strip / Riemann–Hilbert，Wilson divided difference / shifts，pentagram maps / projective duality / envelope / degree growth / singularity confinement。另做相关预印本全文检索。不同语言、未公开的证明或以别的几何表述出现的等价命题均可能遗漏。
