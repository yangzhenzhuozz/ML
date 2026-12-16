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

我们在合成3个attention的输出向量时，同样有多种合成方式，比如直接进行向量加法，Transformer架构选择了向量拼接，即 $\operatorname{concat}([o_1,o_2],[o_3,o_4])=[o_1,o_2,o_3,o_4]$ 这种方式，因为如果进行向量加法，同一个结果向量可以有多种不同的源向量相加得到，而向量拼接的方式能最大程度保留不同attention得到的结果。

Transformer为了灵活，在向量混合之后加了一个可学习的线性层，负责融合混合后的向量以及维度处理，对Mix之后的向量进行维度处理，得到这样的架构：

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
     \operatorname{PE}(\mathit{pos}+k)= T(k)\operatorname{PE}(\mathit{pos})
    $$

3. 使用矩阵变换时，变换矩阵应该有如下性质：
    1. 向量长度不变：正交变换保持向量模长不变，能够保留特征向量的幅值信息。
    2. 满足交换律：$T(a)T(b) = T(b)T(a)$，先施加 $a$ 的变换再施加 $b$ 的变换，与交换顺序的结果一致。
    3. 群同态性质：总量为 $a+b$ 的变换等价于分步变换的乘积，即 $T(a+b) = T(a)T(b)$。
    4. 相对位置平移不变：当 $q$ 与 $k$ 对应的位置坐标同时平移相同偏移量 $\Delta$ 时，相对位置差 $(P_k + \Delta) - (P_q + \Delta) = P_k - P_q$ 不变，注意力内积结果保持不变。
    5. 正交性（转置等于逆矩阵）：满足 $R^T(P) = R^{-1}(P) = R(-P)$。设 $q' = R(P_q)q$，$k' = R(P_k)k$（以列向量表示），结合正交性与群同态可得：
        $$
        \begin{aligned}
        S &= (q')^T k' \\
          &= \big(R(P_q)q\big)^T \big(R(P_k)k\big) \\
          &= q^T R^T(P_q) R(P_k) k \\
          &= q^T R(-P_q) R(P_k) k \\
          &= q^T R(P_k - P_q) k
        \end{aligned}
        $$

    正交矩阵符合上面1、5的要求

Transformer原始论文选择了这种形式的正余弦位置编码（$i$ 是两两一组的编号，而不是向量的实际维度下标）

$$
\operatorname{PE}(\mathit{pos},i)=\begin{cases}
  \sin(\frac{\mathit{pos}}{10000^{i/d_{\mathit{model}}}}) \\
  \cos(\frac{\mathit{pos}}{10000^{i/d_{\mathit{model}}}})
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

可以发现正余弦编码本质上是做了一个二维旋转，如果我们把左侧的旋转矩阵写为

$$
\begin{bmatrix}
  \cos(\theta) & \sin(\theta) \\
  -\sin(\theta) & \cos(\theta)
\end{bmatrix}
$$

则有

$$
\theta=\frac{\mathit{pos}}{10000^{i/d_{\text{model}}}}
$$

第一性质：
假设有m对分量进行了旋转，并且到达某两个位置a,b的时候位置编码重复了，则有

$$
(\theta_{a1},\theta_{a2},\dots,\theta_{am})=(\theta_{b1},\theta_{b2},\dots,\theta_{bm}) \quad, a\ne b
$$

则第 i 对分量旋转角度差为

$$
\frac{a-b}{10000^{i/d_{\text{model}}}}
$$

根据旋转角度的周期性可知，当旋转角度差为 $2k\pi$ 时，旋转是等价的，即

$$
\frac{a-b}{10000^{i/d_{\text{model}}}}=2k_i\pi
$$

- $a-b$ 是整数，因此是代数数。
- $10000^{i/d_\text{model}}$ 是代数数，因为它是多项式 $x^{d_{\text{model}}}-10000^i=0$ 的根。
- 非零代数数的倒数仍然是代数数。
- 两个代数数相乘仍然是代数数。

对于任意 $i$，左边是代数数，右边是超越数，除非 $k=0$，否则永远无法相等。

第二性质：

其中 $R(k)$ 是一个只与偏移量 $k$ 有关的矩阵，于是我们可以得到结论，正余弦编码具有上述3点性质：

1. 位置可区分性：正余弦编码通过多个不同频率组合，为不同位置提供丰富的区分信息，在数学上不会碰撞；
2. 相对位置可表达性：做了一个旋转操作，完全满足；
3. 位置-维度信息丰度：通过不同频率提供多尺度、互补的位置特征，但不保证任务上的最优信息利用率。

第三性质：
Transformer原始论文在得到位置编码后，会直接和embedding向量进行向量加法，得到位置编码后的向量。通过推导我们发现，正余弦编码是对pos做了一个旋转操作，然后在和embedding向量相加，这样模型就需要通过Q、K、V线性变换的矩阵中学习这种机制。

### RoPE（旋转位置编码）

传统正余弦编码虽然具有相对位置的数学结构，但由于它是与 Embedding 直接相加，模型仍然需要通过训练学习如何利用这些位置特征。

RoPE 则进一步利用旋转矩阵，直接对 Q、K 向量进行位置相关的旋转，使 Attention 的点积天然具有相对位置性质。这相当于给模型引入了明确的结构先验，减少了模型需要自行学习的位置关系，可以一定程度减小训练难度。

RoPE直接对Q、K向量中每一对分量（一般依次取1、2，3、4...维度分量）直接进行旋转，这样相对位置信息就内置到Q、K向量中了。举个例子，我们从Q向量中先取一对分量编码：

$$
\operatorname{RoPE}_i(pos)=\begin{bmatrix}
                                      \cos(\theta) & \sin(\theta) \\
                                      -\sin(\theta) & \cos(\theta)
                                 \end{bmatrix}
                                  \times
                                  \begin{bmatrix}
                                    v_i \\
                                    v_{i+1}
                                 \end{bmatrix}
$$

其中

$$
\theta=\frac{\mathit{pos}}{10000^{i/d_{\text{model}}}}
$$

并且从数学上来说，RoPE完美符合对Q、K做正交变换的特征，虽然我们是成对取分量编码，但是每一对二维向量也完美满足了对矩阵的要求，点积的时候是依次取分量相乘再求和，依然满足这些性质。

多频率旋转把“不同维度对应频率通道”这一结构性先验融入了编码中，使位置表示不再是各维度同质、纯粹单一的位置量。

## Transformer全景图

在知道了多头注意力之后，大名鼎鼎的Transformer就容易理解了，Transformer架构图如下：

![Transformer](./res/transformer.png)

这是Transformer原论文的图，这里我们拆开看：

### embedding向量线性变换

我们在Attention这一章中提到，可以用MLP将embedding变换为Q、K、V向量，在原版Transformer中，则是直接使用不同的可学习的线性变换直接得到Q、K、V向量。

### 前馈网络

```mermaid

---
title: 多头注意力
---

flowchart LR
X((X集合)) --> embedding[embedding] --> Attention_1[self-attention 1] & Attention_2[self-attention 2] & Attention_3[self-attention 3]

Attention_1 --> out_1((out 1))
Attention_2 --> out_2((out 2))
Attention_3 --> out_3((out 3))

out_1 & out_2 & out_3 --> Mix --> linear --> MLP --> add_normal([add and norm])
embedding --> add_normal
add_normal --> out_vec((out vec))
```

这是原架构图中的一个多头注意力和残差连接，为了让残差连接能顺利连上，线性层会把Mix输出的向量进行维度处理，变成和embedding 输出向量维度一致的向量。

```mermaid
---
title: 前馈网络（Feed Forward Network）
---
flowchart LR
input_vec((input_vec)) --> MLP --> add_normal([add and norm]) --> out_vec((out vec))
input_vec --> add_normal([add and norm])
```

### 残差连接

FFN中的MLP通常只有2层，所以残差就这样连接了，如果我们设计出更多层的FFN，就应该在MLP内部使用残差连接。

### Nx

Nx 表示同样的结构（同样结构，但是不共享参数）重复多次，收尾相连，原论文中是6次。

### 编码器和解码器

Transformer是设计来翻译的，左半部分用于处理输入序列，叫做encoder，右半部分处理输出部分，叫做decoder。假设现在是这样一个状态：

- encoder:"I love you"
- decoder:"我"

那么很明显交叉注意力部分（左右相连部分），encoder应该提供 KV，decoder应该提供Q，因为按照注意力机制，参照序列提供的是KV。

### 掩码

decoder部分的多头注意力部分加了掩码，有两个作用：

1. Padding Mask：批量训练或者推理时，输入的历史序列长度不一致，需要用掩码补齐
2. Causal Mask：训练时为了并行计算，会一次性把完整序列（如 "I love you"）送入模型，效果上相当于同时并行处理 "I"、"I love"、"I love you" 这几个前缀预测任务；加上因果掩码遮住未来位置，防止 "I" 这一步偷看为 "I love" 这步训练准备的数据。

也就是如果我们不考虑批量数据，是可以不需要掩码的。但是如果不用批量训练，花的时间将是难以接受的。

### 编码器的Attention

在decoder部分，和我们以前理解的attention机制是类似的，输入一个 $x_i$ ，生成一个 Q、K、V 向量，但是在encoder部分，假设有n个输入，则需要生成n个 Q、K、V 向量，然后用n个Q向量依次和n个K向量点积得到注意力权重，所以点积次数是 $n^2$。因为每个Q向量会和全部的K向量点积，序列中每个词在计算注意力时都能同时看到前面的词和后面的词，所以也叫做双向注意力。

### Normal

在Transformer中的LayerNorm并不是将向量的模长缩放到1，而是采用随机变量标准化这个动作，将向量分量当作随机变量，缩放为期望为0，方差为1的随机变量。
设 d 是模型维度，每个模向量的分量为 $v_i$，在有限样本中，因为每个值的概率为 $\frac{1}{d}$ ，所以

$$
\begin{aligned}
  & \mu=E(V)=\sum_{i=1}^d \frac{1}{d} v_i =  \frac{\sum_{i=1}^d v_i}{d} \\
  & \sigma^2=E[(V-\mu)^2] = \sum_{i=1}^d \frac{1}{d} (v_i-\mu)^2
\end{aligned}
$$

通过概率论的知识我们知道标准化动作为

$$
v_{i\_\text{new}}=\frac{v_i-\mu}{\sigma}
$$

除了随机变量标准化之外，还有一种叫做RMSNorm的动作，这个动作是将随机变量的均方缩放到1（此时均方根也是1），即 $E(V_{\text{new}}^2)=1$。

我们设对随机变量V加一个缩放因子 $\frac{1}{c}$ 后，使得其均方为1，即

$$
\begin{aligned}
  & E\left[\left(\frac{V}{c}\right)^2\right] \\
 =& E\left(\frac{V^2}{c^2}\right) \\
 =& \frac{1}{c^2}E(V^2) \\
 =& 1
\end{aligned}
$$

解出

$$
c=\sqrt{E(V^2)}=\sqrt{\frac{\sum_{i=1}^d v_i^2}{d}}
$$

可见RMSNorm会比LayerNorm计算稍微简单一些，少了将随机变量减去期望和计算方差的动作。

#### Post-LN

在 `Add & Norm` 步骤，Transformer论文是先加残差后再标准化，这样梯度反向传播的时候会经过标准化动作之后才来到残差位置，对初始化、超参很敏感。如果我们先标准化再进行残差连接，残差的梯度传播就能被很好的利用，这种叫做`Pre-LN`，当然如果换成RMSNorm也有 `Post-RMSNorm`和`Pre-RMSNorm`。

用`Post`还是`Pre`对模型能力没有本质影响，为了方便训练，后来人们一般采用 `Pre-LN`。

## Transformer 的两个变种

现在人们经常只使用 Transformer 的 Encoder 部分做数据向量化或文本理解任务，只使用 Decoder 部分做序列生成与推理。

1. Encoder-Only（仅编码器）：去掉解码器，保留双向自注意力，适合做语义理解、分类以及文本向量化（Embedding），常用于检索、聚类和去重等任务。除了 BERT 这类文本模型，ViT（Vision Transformer）也是典型的 Encoder-Only——它把图像切分成 Patch 序列后送入 Encoder，让所有图像块全局互看以提取视觉特征。
2. Decoder-Only（仅解码器）：去掉编码器后，不再需要连接两边的交叉注意力（Cross-Attention），自注意力配合因果掩码（Causal Mask）即可完成自回归生成；现代大模型通常在此基础上采用 Pre-LN / Pre-RMSNorm 等改进以提升训练稳定性。

## 总结

在embedding阶段和在Attention阶段对位置编码，从理论上看，提前编码和计算阶段编码都可以让模型利用位置信息，我们是在Attention阶段利用距离信息影响注意力权重，而Attenton本身就是一个点积加权的过程，并没有可学习参数，这两种方法都需要通过调整生成Q、K向量的参数来学习。提前编码只是提供位置信息，并没有明确规定如何利用位置信息，因此模型可能需要从数据中额外学习位置与 Token 相关性之间的关系，这可能增加优化难度和数据需求，但不保证一定如此。通过增加更多和目标一致的先验约束，可以大幅度降低模型学习难度。

- 先验约束越多，模型自由度越低，学习规律的难度越低，但是模型能学习到隐藏规律（客观存在但是没有被发现的规律）的可能性越低；
- 先验约束越少，模型自由度越高，学习规律的难度越高，模型能学习到隐藏规律的可能性越高。

模型设计的目标并不是让模型拥有最大的自由度，而是让模型有足够自由度去表达目标规律，并且丢弃无意义的自由度。

这也是虽然理论上MLP无所不能（通用逼近定理说明，在一定条件下，足够宽的 MLP 可以逼近任意连续函数），但是大家都会设计特殊架构来做特定任务，比如CNN、RNN、Transformer这些架构都是为了一个明确目标进行的架构调整和优化。
