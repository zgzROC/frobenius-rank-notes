# 证明补充与适用范围

与 [中文笔记](note-zh.pdf) 合读。第一节只用整数矩阵。第二至四节讨论条件构造，采用文末所引公开材料的表述。

## 1. 第 10 页的精确公式

令 $V$ 为有 $d\ge 1$ 行、在有理数上满行秩的整数矩阵，固定 $u_j\in[0,1]$。对 $0<y\le 1$，在 $V$ 后追加所有满足 $u_j\ge y$ 的单位列 $e_j$，得到 $M_y$。记

$$
\delta_p=\int_0^1\bigl(d-\operatorname{rank}_{\mathbb F_p}M_y\bigr)\,dy.
$$

令 $s_1(y)\mid\cdots\mid s_d(y)$ 为 $M_y$ 的正 Smith 不变因子，$D_y$ 为其所有满阶子式绝对值的最大公因数。取 $V$ 中任意非零满阶子式的绝对值 $D$。定义 $\operatorname{rad}(m)$ 为 $m$ 的不同素因子之积，约定 $\operatorname{rad}(1)=1$。

**逐层计算。** Smith 标准形的整数行列变换模任意素数仍可逆。对角形模 $p$ 后，恰有那些被 $p$ 整除的对角元变成零。于是

$$
d-\operatorname{rank}_{\mathbb F_p}M_y
=\sum_{i=1}^d \mathbf{1}_{p\mid s_i(y)}.
$$

由行列式因子公式，$D_y=\prod_i s_i(y)$。又因原来的子式仍在，$D_y\mid D$。只需对 $D$ 的有限多个素因子求和。逐层求和并积分给出

$$
\sum_p\delta_p\log p
=\int_0^1\sum_{i=1}^d\log\operatorname{rad}(s_i(y))\,dy
\le \int_0^1\log D_y\,dy
\le \log D.
$$

这是经典 Smith 标准形的直接应用。第一个不等号取等当且仅当几乎处处的 $s_d(y)$ 无平方因子，因为其余不变因子都整除它。第二个不等号取等当且仅当几乎处处 $D_y=D$。

**为什么会损失信息？** 取一行一列、权重为 0 的矩阵 $[2]$ 与 $[4]$。两者都只在模 2 时掉一维，故左端均为 $\log 2$，但第二个矩阵的行列式给出 $\log 4$。只看模素数的秩，无法分辨同一素因子出现了几次。

第 9 页逐层选列是线性拟阵的贪心算法。按权重降序，每个门槛以上的入选列形成该门槛以上列集的一组基。把入选列的权重写成指示函数的积分再求和，就得到逐层秩公式。零权重列可用于补齐基。

## 2. 第 6 页补证，扩大后的测试过滤

采用 ULAM.AI 定义 2.6、4.1 的约定。设 $L$ 是固定有限次幂中原来的指定子空间格。经第 4 页的保秩同构后，把它与对应的像视作同一格。扩大后的格由取值于 $L$ 的强可测族按几乎处处相等取商得到，秩取积分，常值嵌入记作 $\iota$。

**单调极限。** 在同一有限次幂中，秩有界。单调列两项的秩距离等于它们的秩之差的绝对值，故逐点是柯西列。由完备性得到逐点极限，由序关系的闭性得到相应的确界。极限仍强可测，有界收敛给出积分秩距离下的收敛。可数个几乎处处成立的序关系可在同一个零集之外使用。这也给出 D5 所用的单调连续性。对任意子族，可依次取有限并逼近所有有限并秩的上确界，再取递增极限。并入任一原成员都不能再提高秩，由严格保序性得它是上界，从而是最小上界。下确界同理。

**为何要补证？** 设 $m$ 是旧过滤 $y,z$ 的中点。常值嵌入保距离，这只检验了常值测试过滤。O5、O6 要求中点不等式对扩大后的每一个测试过滤 $w$ 都成立。

**逐点恢复过滤。** 对每个有理数 $q$，选取 $w(q)$ 的强可测代表。由上一段，可在同一个零集之外同时满足有理层的单调性、左右无穷处的端点条件及每个有理层的左连续等式。对每个实数 $a$ 定义

$$
w_\omega(a)=\bigwedge_{\substack{q<a\\q\in\mathbb Q}} w_\omega(q).
$$

由有理数的稠密性和原过滤的左连续性，这个族在每个固定 $a$ 处代表 $w(a)$。从下方单调逼近 $a$ 的有理阶梯函数，例如 $(\lceil 2^j a\rceil-1)/2^j$（允许相邻项相等），给出联合可测的近似，逐点取极限可处理下面的积分。对定义 2.6 的两个非负矩积分应用 Tonelli 定理，得几乎所有 $w_\omega$ 都有有限二阶矩。零集上可改取零过滤。

**积分中点不等式。** 过滤距离的平方由非负相对维数的积分定义。扩大后的相对维数就是逐点相对维数的积分。再用 Tonelli 定理，对任意旧过滤 $y$ 有

$$
d(w,\iota y)^2=\int_\Omega d(w_\omega,y)^2\,d\mu(\omega).
$$

对几乎每个 $\omega$，旧空间的中点条件给出

$$
d(w_\omega,m)^2\le
\frac{d(w_\omega,y)^2+d(w_\omega,z)^2}{2}
-\frac{d(y,z)^2}{4}.
$$

积分后得到 $\iota m$ 对任意 $w$ 的中点条件。常值嵌入还与过滤缩放交换并保持原距离，因而可以传递 O5、O6 中用到的中点和相应距离关系。这段论证以本文选用的格模型为前提，尚未形式化。

## 3. 第 3–7 页保留了哪些数据？

- 限制到素域、再扩张到 $k=\overline{\mathbb F}_p$ 的步骤使用公开标量扩张构造的保秩性、稠密性和矩阵测试恒等式。本文沿用整体数据及相应的素域测试。原先剩余纤维上的任意 $k$ 系数测试可能改变。
- 例如取 $\beta\in k\setminus\mathbb F_p$。在旧空间的非零直线 $(x,\beta x)$ 上，行 $(-\beta,1)$ 的像为零，扭转后的行 $(-\beta^p,1)$ 却给出秩 1。若新嵌入要求这两项测试的秩相同，就无法保留这对旧读数。
- 第 4 页在第 $j$ 个坐标用 $\sigma^j$ 扭转标量。双向移位 $F(v)_j=v_{j+1}$ 因此是 Frobenius 半线性的。第 7 页的 $\Phi_p$ 还包含参数空间上的平移。一般时刻，进位随位置变化，只得到可逆加法作用。
- 第 5 页使用常顶悬挂流。以 $\log p$ 作为每步时长是构造的一部分。时间 $n\log p$ 保持相应圆周坐标上的窗口，无需假定双向序列具有周期。第 13 页的半圆例子仅排除给定常值约化的来源，未排除别的几何实现。

## 4. 第 8–11 页与算术张量几何的比较

标量比较限于所引预印本定理 10.12 允许的径向窗口。保持相同的扇区与底高 $a$，使用相容的归一化 $b\lambda_b=\kappa>0$ 和 $k(p)=\kappa\log p$，并核对下降条件 $r(f(r)-a)\le k(p)$。这里 $r$ 表示径向变量，$f$ 表示折叠归一化之前的高度。折叠后再用正上界 $H$ 缩放到单位区间。

联合测试另需定义 11.10 和命题 11.11 的全部假设。第 9 页使用同一扇区内的 $d$ 个独立新输入、有限域测试行的 Teichmüller 提升、零底高、零坐标高度及同一个低频带 $[b_0,qb_0)$，其中 $dHqb_0<k(p)$。第 11 页使用整数提升，行列式模 $p$ 非零时赋值为零，模 $p$ 奇异时非零行列式的罚分至少为 $k(p)/r$。相应比较仅针对这些受限测试的数值。

即使这些数值吻合，仍要解释相位从何而来、如何在各素数间给出相容的几何对象及其态射。复算脚本只涉及第 1 节的二维特例、归一化时间公式与半圆例子。

<a id="window-distance"></a>

## 5. 第 13 页的定量补充，窗口离原约化有多远？

固定一个素数，记同一空间中原全局子空间经指定嵌入得到的常值约化族为 $\mathcal C$。该空间总秩为 1。第 8 页的固定高斯过滤给出一条嵌套链 $G(c)$，其中 $0\le c\le 1$，$r(G(c))=c$。这里假定各层的常值像都属于 $\mathcal C$，包括零和全空间。令 $f$ 是概率空间上任意取值于 $[0,1]$ 的可测函数，令 $P_f$ 逐点取层 $G(f(\omega))$。

**到常值约化族的距离满足**

$$
\inf_{C\in\mathcal C}d(P_f,C)
=\min_{0\le c\le 1}\int_\Omega |f(\omega)-c|\,d\mu(\omega).
$$

证明时任取 $C\in\mathcal C$，记其常值秩为 $c$。逐点的和空间同时包含两个加数，故秩距离至少为两秩之差的绝对值。积分即得下界。反过来，对每一个 $c$ 选常值层 $G(c)$，因为与每个 $G(f(\omega))$ 嵌套，逐点都取等。右端关于 $c$ 连续，故最小值可达。也可取 $f$ 的任意中位数作为最优的 $c$。事实上，若 $m$ 是中位数且 $c\ge m$，在 $f\le m$ 的至少一半测度上，绝对误差增加 $c-m$，其余地方至多减少同一数值。另一侧同理。

**半圆例子。** 此时两半圈分别给出全空间和零空间。对任意常值秩为 $c$ 的指定子空间，秩距离恰为

$$
\frac{1-c}{2}+\frac{c}{2}=\frac12.
$$

即使把逼近对象扩大到所有被 $\Phi_2$ 保持的指定子空间，最短距离仍是 $1/2$。若 $C$ 被保持，三角不等式与等距性给出 $1=d(P_f,\Phi_2^{-1}P_f)\le 2d(P_f,C)$，零空间达到下界。这里的 $1$ 是两窗口之间的距离，$1/2$ 是到不动子空间族的距离。

这个推导只用到给定模型的常值嵌入、嵌套链和秩距离。它说明了这种嵌入的局限，未排除其他嵌入或几何实现。

## 参考资料

1. R. P. Stanley, [Smith normal form in combinatorics](https://arxiv.org/pdf/1602.00166#page=3)，定理 2.4。另见 N. S. N. Sastry, [Invariants of Incidence Matrices](https://www.isibang.ac.in/~statmath/eprints/2011/3.pdf#page=4)。
2. F. Bach, [Learning with Submodular Functions](https://arxiv.org/pdf/1111.6453)，第 3 节有关贪心算法及 Lovász 扩张的讨论。
3. I. Gottlieb-Fenves, [Examples of Dynamical Systems](https://people.math.wisc.edu/~gottliebfenv/files/Examples_of_Dynamical_Systems.pdf)，第 2.2 节。
4. ULAM.AI, [Shtukas over Spec Z](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf)，定义 2.6、4.1、5.2、5.3 及第 17 节。本文采用其对公开材料的重构作为条件假设。
5. [公开 Lean 项目](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/main/projects/13-abc-number-fields/src/P)，原文件定位见笔记第 14 页。[Peter Scholze 在 MathOverflow 的讨论](https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-numbe)说明了公开范围。
6. OpenAI, [Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026)，定理 10.12、定义 11.10 及命题 11.11。
