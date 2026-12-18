# 所有素数，能放进同一套模型吗？

**AI 参与的探索性数学笔记 · 尚未同行评议 · 本文推导未经 Lean 形式化**

假如给每个素数都装上一只钟，让它在经过 $\log p$ 的时间时做一次 Frobenius 变换，我们能据此认定这些钟都来自同一个算术对象吗？

这份笔记尝试把问题拆成两步。第一步在同一概率空间里为各个素数安排时间。第二步追问哪些随时间移动的子空间能够从原有的全局数据得到。第二步给出了这套构造的一条明确限制。

[阅读 14 页中文笔记](note-zh.pdf) · [证明补充与文献](NOTES.md) · [复算脚本](verify_shtuka_model.py)

## 先看一个反例

在 $p=2$ 处，取周长 $2\log 2$ 的圆。窗口在前半圈取 1，后半圈取 0。经过 $\log 2$，两半圈互换。原窗口与平移后的窗口各有秩 $1/2$，交的秩为 0，秩距离为 1。

在这里选定的嵌入下，每个来自原全局空间的约化子空间都由这个时间变换保持。因而上面会移动的窗口不可能属于这批约化子空间。还能算出它离原约化有多远。**无论挑哪个原约化子空间，秩距离都恰好是 1/2。** 因而在这个模型中，连用一列原约化逼近它也做不到。其他全局实现仍是开放的研究方向。详见[补充推导](NOTES.md#window-distance)。

## 哪些结论可以单独检查？

| 内容 | 位置 | 依据与范围 |
| --- | --- | --- |
| 所有素数的加权秩损失上界 | 第 10、12 页 | 整数矩阵的初等推导。用 Smith 标准形可写出精确公式 |
| 共同时间参数和半线性作用 | 第 2–7 页 | 给定算术高斯几何及标量扩张假设，重建剩余纤维。第 6 页须与补充说明合读 |
| 有限域窗口的数值比较 | 第 8、9、11 页 | 限于所引预印本中满足相应假设的测试 |
| 模型的限制 | 第 13 页 | 两个例子分别检验阈值缩放和原约化的像 |

全局几何粘合问题仍然存在。本文没有恢复 Levent Alpöge 未公开的定义，没有给出朗兰兹纲领中的新对应。构造的原创性有待进一步查证。

## 复算

使用 Python 3.9 或更高版本，只需标准库。在本目录执行

~~~sh
python3 verify_shtuka_model.py
~~~

脚本检查 496 个满秩整数矩阵、25 组权重和 5 个素数的全部 62,000 种组合，另检查 60,000 组有理时间参数。第 12 页算例的非零损失是 $5/4,3/4,1/2$，分别对应素数 2、3、5。脚本也检查第 13 页半圆例子的两种状态。有限测试用于发现算错和写错的地方，覆盖范围见脚本开头。

## 参与方式与讨论

项目发起人提出问题并选择探索方向。ChatGPT 参与构造、推导、撰写和编程。本文独立整理，所引作者和机构未参与本笔记的审定。欢迎指出证明缺口、已有等价构造或可检验的反例，尤其是哪些额外的算术条件可以决定相位。

## English abstract

These AI-assisted exploratory notes study a common real-time action on enlarged residue spaces, conditional on arithmetic Gaussian geometry and a base-change construction. A half-circle example separates moving windows from the embedded global reductions. An independent calculation expresses weighted rank loss across primes using Smith invariant factors. The notes make no claim of a new Langlands correspondence or of reconstructing an unpublished definition of absolute shtukas. The arguments have not been peer reviewed or formalized in Lean.
