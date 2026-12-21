# 2维Transformer

Transformer是把注意力建立一维线性序列上的，如果我们对模型做一些改造，让注意力在水平、纵向之间都工作，就得到了2维结构的Transformer架构，本章中我们用x，y表示2维空间中两个方向距离。下面讨论中，我们都保留了不同分量不同旋转频率。

## 轴间旋转编码（Axial 2D RoPE）

在一维 RoPE 中，不同频率的旋转角能有效编码相对位置。将其推广到二维时，一种直观做法是将特征按维度分组：部分分量按 $x$ 方向位移做旋转，其余分量按 $y$ 方向位移做旋转（常见做法是按通道分组后，每 2 个分量组成一个二维旋转单元，分别施加 $x$ 或 $y$ 方向的旋转）。

$$
\begin{bmatrix}
    \cos(\theta_x)&-\sin(\theta_x)&0&0\\
    \sin(\theta_x)&\cos(\theta_x)&0&0\\
    0&0&\cos(\theta_y)&-\sin(\theta_y)\\
    0&0&\sin(\theta_y)&\cos(\theta_y)
\end{bmatrix}
\times v
$$

其中 $v$ 为 4 维向量，$\theta_x$、$\theta_y$ 分别对应 $x$、$y$ 方向的旋转角度。这种方式每对分量只承载单一方向的位移，双轴信息的汇总依赖最终注意力点积对各维度的求和；优点是结构清晰、满足正交性与平移不变性，缺点是单对分量无法直接表达跨轴联合旋转。

## 混合旋转编码（Mixed 2D RoPE）

另一种思路是在同一对二维分量上同时叠加 $x$ 与 $y$ 方向的旋转角度：

$$
\begin{bmatrix}
    \cos(\theta_x+\theta_y)&-\sin(\theta_x+\theta_y)\\
    \sin(\theta_x+\theta_y)& \cos(\theta_x+\theta_y)
\end{bmatrix}
\times v
$$

这和我们在Attention这一章的3维位置编码推导的形式一致了，只要小心设计不同分块的旋转频率等参数，就能保证单射性

$$
\theta_x+\theta_y = \frac{\alpha_i x + \beta_i y}{10000^{i/d_{\text{model}}}}
$$

1. $\alpha_i, \beta_i$ 为代数数（例如有理数或整数）；
2. 至少存在两个不同的分块 $i \neq j$，使得 $(\alpha_i, \beta_i)$ 与 $(\alpha_j, \beta_j)$ 不成比例，即 $\alpha_i \beta_j - \alpha_j \beta_i \neq 0$。

比如取 $\alpha=i,\beta=i+1$ 就行
