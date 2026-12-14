# Transformer

在《Attention is all you need》之前，attention一般都是用在RNN或者CNN中的某一个环节作为辅助模块，人们在生成seq2seq的时候，往往还是用RNN做模型主体。但是通过Attention章节的学习，我们知道注意力机制+位置编码已经具有处理序列的能力。RNN在处理序列的时候，既因为串行计算导致训练慢、难扩展大模型，也因为长距离依赖下的梯度消失/梯度爆炸。所以虽然RNN设计的很符合人类对序列的直觉，但是无法利用现有硬件能力，造成其表现很一般，而Attention结构可以利用GPU的并行计算能力处理序列。《Attention is all you need》这篇论文完全舍弃了RNN，开创了新时代。

## 多头注意力（Multi-Head Attention）

我们在self-attention中，只有一组注意力结构在工作。如果改进一下，让同一个输入 $X$ 生成不同的 $Q,K,V$，让不同组的self-attention结构在不同的线性空间关注不同的点，就能捕获不同特征，假设我们生成3个不同的注意力空间，得到这样一个结构

```mermaid
flowchart LR
X((X集合)) --> embedding_1[embedding 1] & embedding_2[embedding 2] & embedding_3[embedding 3]
embedding_1 --> Attention_1[self-attention 1]
embedding_2 --> Attention_2[self-attention 2]
embedding_3 --> Attention_3[self-attention 3]

Attention_1 --> out_1((out 1))
Attention_2 --> out_2((out 2))
Attention_3 --> out_3((out 3))

out_1 & out_2 & out_3 --> Mix --> MLP --> Y((Y))
```

我们在合成3个attention的输出向量时，同样有多种合成方式，比如直接进行向量加法，transformer架构选择了向量拼接，即 $\operatorname{concat}([o_1,o_2],[o_3,o_4])=[o_1,o_2,o_3,o_4]$ 这种方式，因为如果进行向量加法，同一个结果向量可以有多种不同的源向量相加得到，而向量拼接的方式能最大程度保留不同attention得到的结果。

transformer为了灵活，在向量混合之后加了一个可学习的线性层，负责融合混合后的向量以及维度处理，对Mix之后的向量进行维度处理，得到这样的架构：

```mermaid
flowchart LR
X((X集合)) --> embedding_1[embedding 1] & embedding_2[embedding 2] & embedding_3[embedding 3]
embedding_1 --> Attention_1[self-attention 1]
embedding_2 --> Attention_2[self-attention 2]
embedding_3 --> Attention_3[self-attention 3]

Attention_1 --> out_1((out 1))
Attention_2 --> out_2((out 2))
Attention_3 --> out_3((out 3))

out_1 & out_2 & out_3 --> Mix --> linear --> MLP --> Y((Y))
```

## Transformer的位置编码

我们在Attention这一章中说过，位置编码有很多方式，比如双输入MLP，或者是将位置编码成向量，再和输入embedding 之后的向量相加，Transformer论文中使用的是正余弦向量编码。

一个理想的位置编码函数应该有如下特点：

1. 位置可区分性：不同的位置应该不相等，这是最基本的设计目标，即
    $$
     \mathit{pos}_1\ne \mathit{pos}_2 \quad\Longrightarrow \quad \operatorname{PE}(\mathit{pos}_1) \ne \operatorname{PE}(\mathit{pos}_2)
    $$
2. 相对位置可表达式性：当位置发生了固定偏移 $k$ 时，新位置能通过线性变换得到，利于机器学习，即
    $$
     \operatorname{PE}(\mathit{pos}+k)= T(k,\operatorname{PE}(\mathit{pos}))
    $$
    其中 $T(k,x)$ 表示对 $x$ 进行一个线性变换，如果函数 $T(k)$ 能生成一个矩阵，则 $T(k) \operatorname{PE}(\mathit{pos})$ 就是严格的线性变换
3. 位置-维度信息丰度：以模型目标在位置变化规律和维度变化规律之间建立合理的结构，从而提高位置特征的多样性，减少信息冗余，提升信息利用率。

transformer原始论文选择了这种形式的正余弦位置编码

$$
\operatorname{PE}(\mathit{pos},i)=\begin{cases}
  \sin(\frac{\mathit{pos}}{10000^{i/d_{\mathit{model}}}})  & i\text{是偶数} \\
  \cos(\frac{\mathit{pos}}{10000^{(i-1)/d_{\mathit{model}}}}) & i\text{是奇数}
\end{cases}
$$

我们可以简单验证一下上面三点：

先看一组正余弦编码：

$$
\begin{aligned}
  & \operatorname{PE}_i(pos) &=& \begin{bmatrix}
    \sin(\mathit{pos} \cdot \omega_i) \\
    \cos(\mathit{pos} \cdot \omega_i)
  \end{bmatrix} \\
  & \operatorname{PE}_i(pos+k) &=& \begin{bmatrix}
                                      \sin((\mathit{pos}+k) \cdot \omega_i) \\
                                      \cos((\mathit{pos}+k) \cdot \omega_i)
                                    \end{bmatrix} \\
                             &&=&  \begin{bmatrix}
                                      \sin(\mathit{pos}\cdot \omega_i+k \cdot \omega_i) \\
                                      \cos(\mathit{pos}\cdot \omega_i+k \cdot \omega_i)
                                    \end{bmatrix} \\
                            &&=&  \begin{bmatrix}
                                      \sin(\mathit{pos}\cdot \omega_i) \cos(k \cdot \omega_i) + \cos(\mathit{pos}\cdot \omega_i) \sin(k \cdot \omega_i) \\
                                      \cos(\mathit{pos}\cdot \omega_i)\cos(k \cdot \omega_i)-\sin(\mathit{pos}\cdot \omega_i)\sin(k \cdot \omega_i)
                                    \end{bmatrix} \\
                            &&=& \begin{bmatrix}
                                      \cos(k \cdot \omega_i) & \sin(k \cdot \omega_i) \\
                                      -\sin(k \cdot \omega_i) & \cos(k \cdot \omega_i)
                                 \end{bmatrix}
                                  \times
                                  \begin{bmatrix}
                                    \sin(\mathit{pos}\cdot \omega_i) \\
                                      \cos(\mathit{pos}\cdot \omega_i)
                                 \end{bmatrix}
\end{aligned}
$$

我们可以验证，正余弦编码具有相对位置可表达性，并且通过不同频率提供多尺度的位置特征。至于位置可区分性，它在实际有限的位置范围内通常能够提供良好的区分能力，但不能将其视为对任意位置域的全局单射保证。

上述三点只是我凭机器学习的直觉得到的，实际上正余弦编码只能满足这样的性质：

1. 位置可区分性：正余弦编码通过多个不同频率组合，为不同位置提供丰富的区分信息，不会碰撞；
2. 相对位置可表达性：完全满足；
3. 位置-维度信息丰度：通过不同频率提供多尺度、互补的位置特征，但不保证任务上的最优信息利用率。

## Transformer全景图

在知道了多头注意力之后，大名鼎鼎的transforer就容易理解了，transformer架构图如下：

![transformer](./res/transformer.png)

这是transformer原论文的图，这里我们拆开看：

```mermaid
flowchart LR
X((X集合)) --> embedding[embedding] --> Attention_1[self-attention 1] & Attention_2[self-attention 2] & Attention_3[self-attention 3]

Attention_1 --> out_1((out 1))
Attention_2 --> out_2((out 2))
Attention_3 --> out_3((out 3))

out_1 & out_2 & out_3 --> Mix --> linear --> MLP --> Y((Y))
```
