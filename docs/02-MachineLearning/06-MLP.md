# 多层感知机(MLP)

## 通用可微前馈网络

虽然我们在“计算图”这一章中构造的DAG计算图很强大，但是如果允许每个节点都拥有不同的内部函数、激活函数，允许节点之间随意连接，那么对于程序编写将会带来灾难性的困难。作为第一步，我们先给计算图做最小程度的规整化，得到一个**通用可微前馈网络（General Differentiable Feedforward Network）**，它只要求：

1. 节点分层，数据只允许向下一层流动（前馈、无环）
2. 每个节点内部的算子对其参数可导（可微，保证反向传播可行）
3. 每个节点拥有自己独立的参数

注意，这里**没有**限制内层算子必须是线性（线性、二次、对数皆可），也**没有**要求“至少一个隐藏层”“相邻层全连接”“同层同激活”——这些更强的约束留到后面“特化成 MLP”时再逐条追加。

对于像下面这个2×2的网络：

```mermaid
flowchart LR
%% 输入节点
X1((x1))
X2((x2))

%% 内部节点
H1((h1))
H2((h2))
H3((h3))
H4((h4))

%% 输出节点
OUT((out))

%% 连接关系
X1 --> H1
X2 --> H1
X1 --> H2
X2 --> H2

H1 --> H3
H2 --> H3
H1 --> H4
H2 --> H4

H3 --> OUT
H4 --> OUT
```

$h_1=σ_1(f(x_1,x_2;θ_1))$  
$h_2=σ_1(f(x_1,x_2;θ_2))$

我们可以发现 $h_1$、$h_2$ 的结构除了参数不一样之外，其他地方一模一样。但是这个网络还不够简洁，如果我们再把结构约束加一些，让每个神经元内层算子的定义更加简单，就能得到一个MLP(Multilayer Perceptron)的定义，将会给我们的计算带来质的飞跃。

## 多层感知机-MLP(Multilayer Perceptron)

如果我们把可微前馈网络的要求再进一步增加一些约束条件，就得到了MLP的定义（MLP是可微前馈网络的一个特例）：

1. 至少有一层隐藏层
2. 相邻层之间的节点全连接
3. 同一层的神经元采用同一类非线性激活函数，但各自拥有独立的权重与偏置
4. 每个神经元的内层算子固定为仿射变换：$z=\sum_i \omega_i x_i + b$

那么形如上面2×2的网络中就有：

$h_1=σ(ω_{11}x_1+ω_{12}x_2+b_1)$  
$h_2=σ(ω_{21}x_1+ω_{22}x_2+b_2)$

这下我们就可以使用矩阵来表示上面两个神经元的内部计算步骤：

$$
\begin{bmatrix}
ω_{11} & ω_{12} & b_1 \\
ω_{21} & ω_{22} & b_2
\end{bmatrix}
\times
\begin{bmatrix}
    x_1 \\
    x_2 \\
    1
\end{bmatrix}
=
\begin{bmatrix}
    z_1 \\
    z_2
\end{bmatrix}
$$

其中 $z_1$、$z_2$ 分别是神经元 $h_1$、$h_2$ 内部输出，然后使用激活函数得到：
$$h_1=σ(z_1)$$
$$h_2=σ(z_2)$$

我们依次对每一层执行上述动作，就能得到每一层神经元的输出。

## 反向传播的矩阵化

可以看到在前向传播的时候,用GPU能加速十倍以上，那么MLP能否在反向传播也使用GPU加速呢？

根据“计算图”这一章的知识，在MLP反向传播的过程中，我们知道后继一层节点的敏感度之后，神经元自身的敏感度计算公式为（这里的 $i$ 是后继一层的节点下表）：

$$δ =\dfrac{\partial L}{\partial z}=\left(\sum _{i}δ _{i}\dfrac{\partial z_{i}}{\partial h}\right)\dfrac{\partial h}{\partial z}$$

每个神经元内部参数为（这里的 $i$ 本层参数的下表）：

$$\dfrac{\partial L}{\partial ω_i}=δ\dfrac{\partial z}{\partial ω_i}=δx_i$$

我们继续对应本章开头2×2模型，先看看 $h_1$ 敏感度和参数梯度的计算：

$δ_1=(δ_3 ω_{31}+δ_4 ω_{41})\dfrac{\partial h_1}{\partial z_1}$ （$\dfrac{\partial h_1}{\partial z_1}$ 由不同的激活函数决定）

$\dfrac{\partial L}{\partial ω_{11}}=δ_1 x_1$

$\dfrac{\partial L}{\partial ω_{12}}=δ_1 x_2$

$\dfrac{\partial L}{\partial b_1}=δ_1$

接下来再看看 $h_2$ 的敏感度和参数梯度：

$δ_2=(δ_3 ω_{32}+δ_4 ω_{42})\dfrac{\partial h_2}{\partial z_2}$

$\dfrac{\partial L}{\partial ω_{21}}=δ_2 x_1$

$\dfrac{\partial L}{\partial ω_{22}}=δ_2 x_2$

$\dfrac{\partial L}{\partial b_2}=δ_2$

可以看到，如果我们列出这样一个矩阵连乘式子：

$$
\begin{bmatrix}
    ω_{31} & ω_{41} \\
    ω_{32} & ω_{42}
\end{bmatrix}
×
\begin{bmatrix}
    δ_3 \\
    δ_4
\end{bmatrix}
\odot
\begin{bmatrix}
    \dfrac{\partial h_1}{\partial z_1} \\ \dfrac{\partial h_2}{\partial z_2}
\end{bmatrix}
=
\begin{bmatrix}
    δ_1 \\  δ_2
\end{bmatrix}
$$

就可以得到当前层级的敏感度。我们继续用下面的式子计算：

$$
\begin{bmatrix}
    δ_1 \\  δ_2
\end{bmatrix}
\times
\begin{bmatrix}
    x_1 & x_2 & 1
\end{bmatrix}
=
\begin{bmatrix}
    δ_1 x_1 & δ_1 x_2 & δ_1 \\
    δ_2 x_1 & δ_2 x_2 & δ_2
\end{bmatrix}
$$

这个 2×3 矩阵的前两列就是权重梯度 $\dfrac{\partial L}{\partial W}$，第三列就是偏置梯度 $\dfrac{\partial L}{\partial b}$，当前层级各神经元的参数梯度就都算出来了。

至此，每一层的前向传播和反向传播都变成了纯粹的矩阵乘法。这类“规则重复、彼此独立”的计算，最适合交给 GPU 并行执行，再配合一次投喂一批数据的批量训练，就能真正吃到硬件的红利——这部分内容我们放到“GPU 加速与批量训练”这一章展开。
