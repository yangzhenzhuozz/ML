# 注意力

有时候需要将输入信息和一个参照表对比得到输出，而在Attention被提出之前，有一个叫做NW核回归的方法就已经利用了这种思想。

## Nadaraya-Watson核回归

假设现在我们有一批历史样本如下：

| x   | y   |
| --- | --- |
| 1   | 1   |
| 2   | 4   |
| 5   | 25  |
| 10  | 100 |

本样例中，实际方程是 $y=x^2$，但是我们假设模型并不知道这个信息，使用一个直线方程 $y=kx$ 预测输出，对于 $x=3$，他的输出应该是什么？

- 如果我们偷懒，直接用平均数做斜率预测，得到 $k=\frac{1+4+25+100}{1+2+5+10} \approx 7.222$，$y  \approx 7.222 \times 3=21.666$，结果被10这个点拉高了
- 如果我们直接找最近的点，用 $k=\frac{4}{2} =2$，$y=2 \times 3=6$，虽然合理些，但是完全忽略了其他样本点

NW 核回归提了一个思路：每个参照点都作出贡献，但是距离输入点越近的样本参照点权重越高，无限远处权重为0，所有权重之和为1。得到这样一个公式：

$$
k_n=\sum_{i=-\infty}^\infty k_i D(n,i)
$$

其中 $D(n,i)$ 是一个根据距离打分的函数，遵循距离越近值越高，无限远处权重为0，在实数范围内积分结果为1。如果我们根据输入 $x=3$ 构造这样一个权重表（此处权重不是高斯分布的，是按照规则随意构造的）：

|     | 1    | 2   | 5    | 10   |
| --- | ---- | --- | ---- | ---- |
| k   | 1    | 2   | 5    | 10   |
| d   | 2    | 1   | 2    | 7    |
| w   | 0.19 | 0.6 | 0.19 | 0.02 |

这时候得到的 $k_3=1 \times 0.19 + 2 \times 0.6 + 5 \times 0.19 + 10 \times 0.02=2.54$，我们带入计算得到 $y_3=2.54 \times 3 =7.62$，这时候的输出更合理了。

根据距离越近值越高，无限远处权重为0，在实数范围内积分结果为1的要求和很多概率密度函数一致，都是距离中点越近值越大，累加和为1。NW核指的就是这个距离打分函数，并且用的是高斯分布函数，设 $d_i=|x-x_i|$ 则有

$$
D\sim N(0,1)=\frac{1}{\sqrt{2\pi}} e ^{-\frac{d_i^2}{2}}
$$

但是因为我们在处理数据样本的时候，得到的点都是离散的，所以会导致累加结果不等于1，所以NW核做了归一化处理：

$$
\begin{aligned}
    \alpha_i &= \frac{\frac{1}{\sqrt{2\pi}} e^{-\frac{d_i^2}{2}}}{\sum_{j=1}^n \frac{1}{\sqrt{2\pi}} e^{-\frac{d_j^2}{2}}} \\
             &= \frac{e^{-\frac{d_i^2}{2}}}{\sum_{j=1}^n e^{-\frac{d_j^2}{2}}}
\end{aligned}
$$

这样就能保证权重之和为1了，我们用

$$
K(d_i)=e^{-\frac{d_i^2}{2}}
$$

则可以简写为

$$
\alpha_i=\frac{K(d_i)}{\sum_{j=1}^n K(d_j)}
$$

最终得到输出为

$$
y = \sum_{i=1}^n\frac{K(d_i)}{\sum_{j=1}^n K(d_j)} k_i x
$$

甚至我们可以仅仅让 $x$ 参于权重计算，直接使用 $y$ 预测，即

$$
y = \sum_{i=1}^n\frac{K(d_i)}{\sum_{j=1}^n K(d_j)} y_i
$$

对于 $x=3$，我们构造这样一个权重表（距离相关，累加为1即可，这里我们就用前面提到的高斯分布来做）

|     | 1      | 2      | 5      | 10  |
| --- | ------ | ------ | ------ | --- |
| y   | 1      | 4      | 25     | 100 |
| d   | 2      | 1      | 2      | 7   |
| w   | 0.1543 | 0.6914 | 0.1543 | 0.0 |

得到 $y \approx 0.1543 \times 1 + 0.6914 \times 4 + 0.1543 \times 25 + 0.0 \times 100 \approx 6.777$

## NW核与softmax的关系

因为 $\operatorname{softmax}(x_1,x_2,\dots,x_n)_i=\frac{e^{x_i}}{\sum_{j=1}^n e^{x_j}}$，所以NW核等价于

$$
\alpha_i=\mathrm{softmax} \left(-\frac{d_{1}^{2}}{2},-\frac{d_{2}^{2}}{2},\dots ,-\frac{d_{n}^{2}}{2}\right)_{i}
$$

## NW 核的可学习化推演

因为NW核的是固定的高斯分布，不管什么样的样本，距离权重都是固定的计算方法，所以我们稍微改造一下，让距离权重变成可学习的数据。这里面可学习的参数很多，比如我们让方差可学习、均值可学习。

如果我们忽略NW核的距离因素，那么NW核回归可以简化为：

$$
y=\sum_{i=1}^n \alpha(x,x_i)y_i
$$

对每个 $x_i$ 生成的权重可以理解为注意力

其中 $\alpha(x,x_i)$ 是权重生成函数，我们干脆把权重生成放到MLP中，让模型自己学习如何分配权重。这样在理想情况下，不管是和距离有没有关系，我们都不用人脑计算了，让模型自己慢慢跑吧。于是我设置出这样一个结构：

```mermaid
flowchart LR
x((x))-->MLP[mlp]-->weight(("$$w$$"))-->normalize(["归一化"])-->out(["对历史数据加权求和"])
```

暂时取名叫做"MLP权重模型"，代码：`code/13-Attention/MLP-Weight.py`

但是这种结构输出的权重向量是定长的，要求历史参考数据也定长，能力比较弱。

## 注意力机制的到来

可以把我们生成的权重表示对历史参考数据的注意力，我们对不同的输入得到用不同权重列表。而且我们前面虽然用MLP来学习权重生成，效果似乎也还挺不错的，但是本质上我们还是希望权重是根据如下三点来生成结果：

- 距离输入x越远权重越低
- 权重求和归一化
- 把y列表加权求和

之前我们是用 $d=|x-x_i|$ 来表示距离的，这是一个欧式距离。如果我们遇到的输入是高维向量（我们把前面的x理解成一维向量），继续用欧式距离就不太合适了，因为欧式距离只有正数，我们可以用向量点积表示相关性，点积结果同时被方向和模长影响，而且还能表现出正相关或者负相关。

这时候公式变成了：

$$
y=\sum_{i=1}^n\operatorname{score}(x \cdot x_i)y_i
$$

到这里，$x$、$x_i$、$y_i$ 已经是向量了，score函数是归一化之后的打分。可能读者会发现，怎么像是回到NW核了，其实这里和NW核以及前一节我设计的模型都有细微差别

| 模型\核     | 特点\差异                                      |
| ----------- | ---------------------------------------------- |
| NW核        | 注意力和距离是硬编码的，使用欧式距离，算法固定 |
| MLP权重模型 | 注意力可学习，但是在大量数据下学习难度大       |
| 注意力模型  | 输入变成了向量，使用点积距离，可学习           |

### score 函数的选择

我们选择score函数的时候为了机器学习的梯度下降，还要求打分函数可导。所以score函数应该有这些特性：非负、归一、可导、能区分相关性。
如果我们使用：

$$
s(x,x_i)=\frac{x \cdot x_i}{\sum_{j=1}^n x\cdot x_j}
$$

这个函数存在负数的情况，改造一下变成

$$
s(x,x_i)=\frac{|x \cdot x_i|}{\sum_{j=1}^n |x\cdot x_j|}
$$

这个函数是线性的，对于相似度区分性不太好，所以我们可以尝试继续使用NW核的指数函数得到

$$
s(x,x_i)=\frac{e^{x \cdot x_i}}{\sum_{j=1}^n e^{x \cdot x_j}}
$$

这个函数结果都是正数，且因为指数的存在，在大于0的部分有显著的区分度。一般大家会这样简称以下向量：

$$
\begin{aligned}
    x \to q \\
    x_i \to k \\
    y \to v
\end{aligned}
$$

tips：在模型设计的时候，我们可以对同一个输入 $x_i$ 使用不同的函数（矩阵）生成查询向量 $q$ 和 索引向量 $k_i$

### 点积的维度因子

我们用 $h_i=q \cdot k_i$ 表示向量点积，设向量维度为 $d_k$，则有 $h_{ij}=q_j \cdot k_{ij}$ 表示点积计算中单个分量乘积，则 $h_i=\sum_{j=1}^{d_k} h_{ij}$。设同一次点积中，不同分量对应的乘积随机变量相互独立，且 $E(h_{ij})=\mu_{ij},D(h_{ij})=\sigma_{ij}^2$，则有：

$$
D(h_i)=\sum_{j=1}^{d_k} \sigma_{ij}^2
$$

如果假设所有点积的向量中每个分量同分布，设标准差为 $\sigma$，则有

$$
D(h_i)=d_k \sigma^2
$$

可以发现向量点积结果的标准差 $\sigma'=\sqrt{d_k} \sigma$，标准差是离散度的衡量指标。如果我们有同一批数据的不同维度投影向量，我们希望消除的是点积结果的统计尺度对向量维度的依赖，所以对点积结果可以加上一个缩放系数 $\frac{1}{\sqrt{d_k}}$，对标准差加上缩放系数 $c$ 等价于方差加上缩放系数 $c^2$，即 $D(\frac{X}{c})=\frac{D(X)}{c^2}$ ，我们是希望方差不依赖向量维度，所以系数为 $\frac{1}{\sqrt{d_k}}$。

而softmax函数恰好对离散度很敏感，我们当然希望其不被向量的维度影响，所以得到

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}(\frac{Q \cdot K}{\sqrt{d_k}}) V
$$

特别注意：我们的缩放因子 $\frac{1}{\sqrt{d_k}}$ 是建立在**方差不依赖向量维度**这个优化前提上的，所以如果我们用其他优化目标时，可以用不同的缩放方法。

### Attention 记录和利用历史输入集合

在我们使用NW核或者MLP权重模型的时候，参考点都是固定的。我们对Attention模型做一些合理改造，就可以让模型学习不同的东西。

- Q、K向量生成，间接影响注意力的生成
- V值生成，怎么把权重作用到历史参照数据

我们每次前向传播的时候，让历史K、V也参与到推理，即每次推理的时候得到了Q、K、V信息，我们就把本次前向传播得到的K、V添加为历史参考数据，这样就得到了动态长度注意力机制。

架构如下：

```mermaid
flowchart LR

x((x)) --> embed_q[embed Q] --[向量]--> MLP_Q
x_history((历史x)) --> embed_k[embed K] --[向量]--> MLP_K
x_history((历史x)) --> embed_v[embed V] --[向量]--> MLP_V

x -.->|追加/更新| x_history

MLP_Q --> Q
MLP_K --> K
MLP_V --> V

subgraph Attention [Attention]
    Q & K --> Softmax(["$$\operatorname{Softmax}(\frac{Q·K}{\sqrt{d_k} })$$"])
    Softmax --[权重]--> weight([对V加权])
    V --> weight
end

weight --> out_MLP --> y
```

在实际设计中，`embed Q`、`embed K`、`embed V`可以相同的结构以减少模型参数。在训练的时候，我们缓存历史输入集合x，并使用x列表和最新参数更新K、V向量列表，推理时就可以使用缓存的KV向量简化计算。这样就实现了用Attention记录和利用历史输入集合。

## 自注意力（self attention）

在attention章节中，在传统 NW 核回归中，参照点 $x_i$ 是给定的样本点，并不由当前 Query 通过可学习的映射规则动态生成。而在我们后面设计的动态长度Attention中，我们可以令 $q_1$ $q_2$ 来自不同的生成函数，也可以让Q、K、V从不同来源生成。但是出于现实和效率的考虑，我们对Q、K、V向量做出如下约束：

1. Q、K、V向量必须源自同一原始输入X
2. 同一类型向量必须来自于同一映射规则，即
    - $q_i=f_q(x_i)$
    - $k_i=f_k(x_i)$
    - $v_i=f_v(x_i)$

    不允许出现 $q_1$ $q_2$ 来自不同的生成函数的情况

这样模型学习的是一套可以应用于不同输入元素的通用规则，而不是针对每个输入位置单独记忆一套规则，这不仅减少了参数量，也带来了更好的泛化结构。满足上面约束的Attention就是self-attention了，仔细看可以发现，我们在动态长度Attention一节设计的架构就已经是 self-attention 了

```mermaid
flowchart LR

X((X集合)) --> embed_q[embed Q] --[向量]--> MLP_Q
X --> embed_k[embed K] --[向量]--> MLP_K
X --> embed_v[embed V] --[向量]--> MLP_V

MLP_Q --> Q
MLP_K --> K
MLP_V --> V

subgraph Attention [Attention]
    Q & K --> Softmax(["$$\operatorname{Softmax}(\frac{Q·K}{\sqrt{d_k} })$$"])
    Softmax --[权重]--> weight([对V加权])
    V --> weight
end

weight --> out_MLP --> y
```

代码：`code/13-Attention/Self-Attention.py` 结合了历史输入集合和自注意力

## 位置编码

我们现在已经能处理历史输入集合了，但是RNN网络的结构不仅能记录和利用历史输入集合，而且自带序列性，而我们目前设置的attention模块，对于两个历史输入 $x_i$ 和 $x_j$，并不关心其先后顺序，甚至我们还刻意打乱顺序让模型能更好的学习权重，希望对于 $(x_i,x_j)$ 和 $(x_j,x_i)$ 都能得到一样的输出，因为我们的重点希望模型对同一个 $x_i$ 分配正确的注意力权重。

现在如果我们给输入加上位置编码就能让attention对形如 $a,\dots,a$ 中两个不同的位置的 $a$，区分出哪个在前哪个在后。如：

```mermaid
flowchart LR
x(($$x_i$$)) & pos_i(("$$\mathit{pos}_i$$")) --> MLP((双输入MLP)) -->out([合成向量])
```

以上这种方法不是唯一的，位置编码的核心是区分不同的位置，即不同位置的位置编码值必须不同。但是这个结构的 $x_i$ 和位置 $\mathit{pos}_i$ 相互干扰，模型学习和优化难度高，而且向量相加保留了内容和位置的相对独立，模型更容易学习。满足表达能力的前提下，结构越规整、梯度路径越直接，优化通常越顺畅。

所以我们稍作改造，通过如下方法将输入 $x_i$ 和位置 $\mathit{pos}_i$ 融合

```mermaid
flowchart LR
x(($$x_i$$))-->embedding
pos_i(("$$\mathit{pos}_i$$")) --> MLP

embedding & MLP --> add((同维度向量相加)) -->out([合成向量])
```

一个朴素的想法就是直接按照输入顺序直接编码为 $1,2,3,4$。

也有一些方案是采用不需要学习的位置编码，如原始transformer论文中提到的正余弦编码。在没有位置编码时，attention结构虽然能利用历史信息，但是历史信息对于模型来说只是一个无序的集合，加上位置编码后，历史集合变成了序列，这时候attention质变成能处理序列的结构了。

#### 位置编码规则的设计

设q、k都是列向量，用M表示变换矩阵，一个理想的位置编码函数应该有如下特点：

1. 单射性：若 $a\ne b\Rightarrow M(a)\ne M(b)$
2. 平移合并性：$M(a)M(b)=M(a+b)$，并且通过平移合并得到如下特性：
    - 交换性：$M(a+b)=M(b+a) \implies M(a)M(b) = M(b)M(a)$
3. 逆向一致性：设 $q'=M(a)q$，则要求通过逆变换抵消正变换，使向量能够恢复原始状态，即变换矩阵可逆且 $q=M(a)^{-1}q'$，并且有如下性质：
    - $M(-a)M(a)q=M(a)^{-1}M(a)q \implies M(-a)=M(a)^{-1}$
    - 结合平移合并性得到：$M(0)=M(a-a)=M(a)M(-a)=I$
4. Attention 相对不变性：两个向量同时位移c，注意力分数保持不变，即 $S(a+c,b+c)=S(a,b)$
   因为 $q.k=q^Tk$，位移之后的点积 $M(a)q.M(b)k=q^TM(a)^TM(b)k$
   我们先看看在ab位置的分数：

    $$
     \begin{aligned}
          S &= M(a)\times q \cdot M(b) k \\
            &= q^T \times M(a)^T M(b) k
     \end{aligned}
    $$

    再看看位移c之后的分数

    $$
     \begin{aligned}
          & M(a+c)\times q \cdot M(b+c) k \\
         =& q^T \times M(a+c)^T M(b+c) k \\
         =& q^T \times [M(a)M(c)]^T M(b+c) k \\
         =& q^T \times M(c)^T M(a)^T M(b) M(c) k
     \end{aligned}
    $$

    因为交换性，有 $M(b)M(c)=M(c)M(b)$ 于是有

    $$
     \begin{aligned}
         M(a)^T M(b) &= M(c)^T M(a)^T M(b)M(c) \\
                     &= M(c)^T M(a)^T M(c)M(b) \\
                     &\Downarrow \\
         M(a)^T&= M(c)^T M(a)^T M(c)\\
     \end{aligned}
    $$

    因为上述等式对任何a都生效，设a=0，有 $M(a)=I$，则有 $M(c)^T M(c)=I$ ，即转置矩阵=逆矩阵，在实数范围内必须是正交矩阵。
    - 假设我们现在不规定注意力相对不变这个特性，而是先假设变换矩阵是正交矩阵，则有：

        $$
          \begin{aligned}
              S(a+c,b+c)  &= q^TM(a+c)^TM(b+c)k\\
                          &=q^TM(c)^TM(a)^TM(b)M(c)k\\
                          &=q^TM(c)^TM(a)^TM(c)M(b)k\\
                          &=q^TM(a)^TM(b)k\\
                          &=S(a,b)
          \end{aligned}
        $$

        这说明在满足平移合并的特性下，

        $$
          \text{平移合并性}+\text{交换性}+\text{正交矩阵} \iff \text{注意力相对不变}
        $$

        这里是因为一维变换中，平移合并自带交换性，实际我们推导的时候同时用了平移合并+交换两个性质。

特别注意：**$\text{正交}+\text{注意力相对不变} \nRightarrow \text{平移合并}$ **

因为 $M(x+y)=M(x)M(y)$，所以有（矩阵对标量求导是逐元素求导，而且满足求导的加法和乘法规则，并且有 $M'(x)^T=(M(x)^T)'$，有兴趣可以自己推导一下）

$$
\frac{\partial M(x+y)}{\partial y}= M(x) \frac{\partial M(y)}{\partial y}
$$

左边：

$$
\frac{\partial M(x+y)}{\partial (x+y)}\frac{\partial (x+y)}{\partial y}=M'(t) \qquad \text{令} t=x+y
$$

右边：

$$
M(x)M'(y)
$$

则有 $M'(x+y)=M(x)M'(y)$，如果令 $y=0$，则有

$$
\begin{aligned}
    M'(x) &= M(x)M'(0) \\
    M'(x)^T &=  M'(0)^T M(x)^T
\end{aligned}
$$

其中 $M'(0)$ 是常数，为了方便，我们把 $M'(0)$ 记作矩阵 A

因为 $M(x)^TM(x)=I$，两边对x求导，有

$$
(M(x)^T)' M(x) + M(x)^T M'(x)=0
$$

把

$$
\begin{aligned}
    (M(x)^T)' &= M'(x)^T \\
    M'(x) &= M(x)A \\
    M'(x)^T &=  A^T M(x)^T
\end{aligned}
$$

带入后得到

$$
 A^T M(x)^T M(x) + M(x)^T M(x)A =0
$$

因为 $M(x)^T M(x)=I$，所以有

$$
\begin{aligned}
    A^T I+IA &= 0 \\
       A^T I &= -IA \\
       A^T I &= -A I \\
       A^T   &= -A
\end{aligned}
$$

说明 $M'(0)$ 是一个反对称矩阵。

如果假设A是一个二维矩阵，则有

$$
A=
\begin{bmatrix}
    0 & -\omega\\
    \omega & 0
\end{bmatrix}
$$

设

$$
M(x)=
    \begin{bmatrix}
        a(x)&b(x)\\
        c(x)&d(x)
    \end{bmatrix}
$$

则

$$
M'(x)=
    \begin{bmatrix}
        a'&b'\\
        c'&d'
    \end{bmatrix}
$$

$$
M(x)A=
\begin{pmatrix}
    \omega b & -\omega a\\
    \omega d & -\omega c
\end{pmatrix}
$$

这时候 $M'(x) = M(x)A$ 就变成了一个微分方程组：

$$
\begin{cases}
    a'=\omega b  \\
    b'=-\omega a  \\
    c'=\omega d  \\
    d'=-\omega c
\end{cases}
$$

先看第一组

$$
\begin{cases}
    a'=\omega b \\
    b'=-\omega a
\end{cases}
$$

我们继续对两边求导得到

$$
\begin{cases}
    a''=\omega b' \\
    b''=-\omega a'
\end{cases}
$$

得到

$$
\begin{cases}
    a''=-\omega^2 a \\
    b''=-\omega^2 b
\end{cases}
$$

常系数微分方程的解为

$$
a(x)=C_1\cos(\omega x)+C_2\sin(\omega x)
$$

$$
b(x)=C_3\cos(\omega x)+C_4\sin(\omega x)
$$

因为 $M(0)=I=\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ ，所以

$$
a(x)=\cos(\omega x)
$$

$$
b(x)=-\sin(\omega x)
$$

同理有

$$
c(x)=\sin(\omega x)
$$

$$
d(x)=\cos(\omega x)
$$

如果距离变换矩阵是二维矩阵，则必须是旋转矩阵。如果用高维矩阵对位置进行变换，因为A是反对称矩阵，所以可以分解为：

$$
A=Q^T D Q
$$

Q 为正交矩阵，

$$
D=
\operatorname{diag}
\left(
\begin{pmatrix}0&-d_1\\d_1&0\end{pmatrix},
\dots,
\begin{pmatrix}0&-d_m\\d_m&0\end{pmatrix},
0_{n-2m}
\right)
$$

_注意：反对称矩阵分块对角化的Q和D是根据M得到的，不是任取Q和D都成立，但是我们下面的推导只依赖结构而不依赖Q和D的具体解_

因为

$$
\begin{aligned}
         Q^T D Q &= A \\
   Q Q^T D Q Q^T &= Q A Q^T \\
               D &= Q A Q^T
\end{aligned}
$$

因为我们把A通过一系列变换得到了D，为了形式一致性，我们考虑一下是不是可以将 $M(x)$ 变换一下，设 $N(x)=Q M(x) Q^T$，则有 $N(0)=Q M(0) Q^T=Q I Q^T = I$

$$
\begin{aligned}
    N'(x) &= Q M'(x) Q^T \\
          &= Q M(x) A Q^T \\
          &= Q M(x) Q^T D Q Q^T \\
          &= N(x) D
\end{aligned}
$$

由于

$$
D=
\operatorname{diag}
\left(
\begin{pmatrix}0&-d_1\\d_1&0\end{pmatrix},
\dots,
\begin{pmatrix}0&-d_m\\d_m&0\end{pmatrix},
0_{n-2m}
\right)
$$

我们对 D 中的任意一个块求解，设 $N_i(x)=\begin{bmatrix} a(x) & b(x) \\ c(x) & d(x)  \end{bmatrix},D_i=\begin{bmatrix} 0 & -d_i \\ d_i & 0 \end{bmatrix}$，则有

$$
\begin{aligned}
    \begin{bmatrix}
        a' & b' \\
        c' & d'
    \end{bmatrix}
    &=
    \begin{bmatrix}
        a(x) & b(x) \\
        c(x) & d(x)
    \end{bmatrix}

    \begin{bmatrix}
        0 & -d_i \\
        d_i & 0
    \end{bmatrix} \\

    &=
    \begin{bmatrix}
        d_i b & -d_i a \\
        d_i d & -d_i c
    \end{bmatrix}
\end{aligned}
$$

得到一个微分方程组为

$$
\begin{cases}
    a'=d_i b \\
    b'=-d_i a \\
    c'= d_i d \\
    d'=-d_i c
\end{cases}
$$

因为 $N_i(0)=I$，所以有 $N_i(x)= \begin{bmatrix} \cos(d_i x)&-\sin(d_i x)\\ \sin(d_i x)&\cos(d_i x) \end{bmatrix}$，对于D里面末尾的0分块有

$$
N'_0(x)=N(x) \cdot 0 = 0
$$

所以 $N_0$ 应该是一个常数矩阵，又因为 $N_0(0)=I$ ，所以 $N_0(x)=I$，这时候我们已经得到 $N(x)$ 的构造了

$$
N(x)=\operatorname{diag}
\left(
\begin{bmatrix} \cos(d_1 x)&-\sin(d_1 x)\\ \sin(d_1 x)&\cos(d_1 x) \end{bmatrix},
\dots,
\begin{bmatrix} \cos(d_i x)&-\sin(d_i x)\\ \sin(d_i x)&\cos(d_i x) \end{bmatrix},
I_{n-2m}
\right)
$$

于是有

$$
    M(x)=Q^T\begin{bmatrix}R(d_1x)&&&\\&R(d_2x)&&\\&&\ddots&\\&&&I_{n-2m}\end{bmatrix}Q
$$

如果我们直接把 $M(x)$ 构造为标准分块旋转矩阵，就相当于在当前坐标系下已经分块对角化了，此时取 $Q=I$ 即可（即 $M(x)=N(x)$），这正是 RoPE 的标准形式。对于 $a \ne b$ ，只要两个变换矩阵有 $(\theta_{a1},\theta_{a2},\dots,\theta_{an}) \ne (\theta_{b1},\theta_{b2},\dots,\theta_{bn})$，只要序列不全等即可保证单射。

#### 3维空间的位置编码设计

如果我们继续用上面的思想（暂时不考虑全局单射，在有限范围内单射即可）。

1. 平移合并性：$M(x_1+x_2,y_1+y_2,z_1+z_2)=M(x_1,y_1,z_1)M(x_2,y_2,z_2)$
    - 交换性，$M(x_1+x_2,y_1+y_2,z_1+z_2)=M(x_2+x_1,y_2+y_1,z_2+z_1) \implies M(x_1,y_1,z_1)M(x_2,y_2,z_2)=M(x_2,y_2,z_2)M(x_1,y_1,z_1)$
2. 可逆性：$q'=M(x,y,z)q$ 和 $M(x,y,z)^{-1}q'=q$
    - $M(-x,-y,-z)=M(x,y,z)^{-1}$
    - $M(0,0,0)=I$
3. 正交性：变换矩阵是方阵，且$M(x,y,z)^T M(x,y,z)=I$，保证注意力相对不变性

如果 $f(x)$ 和 $y$ 无关则有

$$
\frac{\partial f(x)}{\partial y} =0
$$

因为

$$
M(x,y,z)M(0,0,0)=M(x,y,z)
$$

所以有

$$
\begin{align}
    \frac{\partial M(x,y,z)M(0,0,0)}{\partial x}=\frac{\partial M(x,y,z)}{\partial x}=M(x,y,z)M'_x(0,0,0) \\
    \frac{\partial M(x,y,z)M(0,0,0)}{\partial y}=\frac{\partial M(x,y,z)}{\partial y}=M(x,y,z)M'_y(0,0,0) \\
    \frac{\partial M(x,y,z)M(0,0,0)}{\partial z}=\frac{\partial M(x,y,z)}{\partial z}=M(x,y,z)M'_z(0,0,0)
\end{align}
$$

得到 $A=M'_x(0,0,0),B=M'_y(0,0,0),C=M'_z(0,0,0)$ 都是反对称矩阵。

因为 $M(x,0,0)M(0,y,0)=M(0,y,0)M(x,0,0)$，对x求偏导得（这是两个函数相乘的形式，用导数计算规则即可，$M'_x$ 特指对x的偏导）

$$
\begin{aligned}
    \text{左边}=\frac{\partial M(x,0,0)M(0,y,0)}{\partial x}=M'_x(x,0,0)M(0,y,0) \\
    \text{右边}=\frac{\partial M(0,y,0)M(x,0,0)}{\partial x}=M'_x(0,y,0)M(x,0,0)
\end{aligned}
$$

得到

$$
M'_x(x,0,0)M(0,y,0)=M(0,y,0)M'_x(x,0,0)
$$

我们继续对 $y$ 求偏导最终得到

$$
M'_x(x,0,0)M'_y(0,y,0)=M'_y(0,y,0)M'_x(x,0,0)
$$

即 $AB=BA$，说明 A、B 不仅都是反对称矩阵，而且还必须相互交换，同理有 $AC=CA,BC=CB$，即：

$$
\begin{aligned}
    A^T=-A,\quad B^T=-B,\quad C^T=-C \\
    AB=BA,\quad AC=CA,\quad BC=CB
\end{aligned}
$$

这里我们可以发现，和1维距离变换很类似了，并且任意正交矩阵 $Q$ 均有 $Q^T $，我们可以知道 A、B、C 三个矩阵都能进行正交旋转分解，即

$$
\begin{aligned}
    Q_A^T D_a Q_A=A \\
    Q_B^T D_b Q_B=B \\
    Q_C^T D_c Q_C=C
\end{aligned}
$$

因为 $AB=BA$，所以存在一个正交矩阵 $Q=Q_A=Q_B$ 能同时对 $A$、$B$ 进行正交分块对角化，因为 $AB=BA,\quad AC=CA,\quad BC=CB$，所以存在一个正交矩阵Q能同时对A、B、C进行正交分块对角化，即

$$
\begin{aligned}
    Q^T D_a Q=A \\
    Q^T D_b Q=B \\
    Q^T D_c Q=C
\end{aligned}
$$

同样的套路，我们令 $N(x,y,z)=QM(x,y,z)Q^T$，然后从 $D_a,D_b,D_c$ 各取一个块，得到

$$
\begin{aligned}
    \begin{bmatrix}
        a'_x & b'_x \\
        c'_x & d'_x
    \end{bmatrix}
    =
    \begin{bmatrix}
        d_{ai} b & -d_{ai} a \\
        d_{ai} d & -d_{ai} c
    \end{bmatrix} \\

    \begin{bmatrix}
        a'_y & b'_y \\
        c'_y & d'_y
    \end{bmatrix}
    =
    \begin{bmatrix}
        d_{bi} b & -d_{bi} a \\
        d_{bi} d & -d_{bi} c
    \end{bmatrix} \\

    \begin{bmatrix}
        a'_z & b'_z \\
        c'_z & d'_z
    \end{bmatrix}
    =
    \begin{bmatrix}
        d_{ci} b & -d_{ci} a \\
        d_{ci} d & -d_{ci} c
    \end{bmatrix}
\end{aligned}
$$

于是得到有12个方程组成的微分方程组即：

$$
\begin{cases}
    a'_x=d_{ai}b\\
    b'_x=-d_{ai}a\\
    c'_x=d_{ai}d\\
    d'_x=-d_{ai}c\\
    a'_y=d_{bi}b\\
    b'_y=-d_{bi}a\\
    c'_y=d_{bi}d\\
    d'_y=-d_{bi}c\\
    a'_z=d_{ci}b\\
    b'_z=-d_{ci}a\\
    c'_z=d_{ci}d\\
    d'_z=-d_{ci}c
\end{cases}
$$

结合

$$
N_i(0,0,0)=I_2 \qquad I_2\text{表示2阶单位矩阵}
$$

同样的，方程组中 a、b是一组，c、d是一组，我们先解和a、b相关的方程组，即

$$
\begin{cases}
    a'_x=d_{ai}b\\
    b'_x=-d_{ai}a\\
    a'_y=d_{bi}b\\
    b'_y=-d_{bi}a\\
    a'_z=d_{ci}b\\
    b'_z=-d_{ci}a\\
\end{cases}
$$

为了简化记号，令：

$$
\alpha=d_{ai},\quad
\beta=d_{bi},\quad
\gamma=d_{ci}.
$$

于是方程组为：

$$
\begin{cases}
a'_x=\alpha b\\
b'_x=-\alpha a\\
a'_y=\beta b\\
b'_y=-\beta a\\
a'_z=\gamma b\\
b'_z=-\gamma a
\end{cases}
$$

完整的二阶偏导数关系为

$$
\begin{cases}
    a'_{xx}=-\alpha^2a\\
    a'_{yy}=-\beta^2a\\
    a'_{zz}=-\gamma^2a\\
    a'_{xy}=-\alpha\beta a\\
    a'_{xz}=-\alpha\gamma a\\
    a'_{yz}=-\beta\gamma a
\end{cases}
$$

结合 $a(0,0,0)=1$ 最终得到 $a(x,y,z)=\cos(\alpha x+\beta y+\gamma z)$，依次解出 b、c、d，得到

$$
N(x,y,z)=\operatorname{diag}
\left(
\begin{bmatrix} \cos(\alpha x+\beta y+\gamma z)&-\sin(\alpha x+\beta y+\gamma z)\\ \sin(\alpha x+\beta y+\gamma z)&\cos(\alpha x+\beta y+\gamma z) \end{bmatrix},
\dots,
I_{n-2m}
\right)
$$

其中：

1. 不同二维块的 $\alpha_i,\beta_i,\gamma_i$ 可以不同。
2. 同一个二维块中，三个系数分别对应 $x,y,z$ 三个方向，不要求彼此相等。
3. 最后的 $I_{n-2m}$ 对应三个生成矩阵共同的零空间，因此这些维度不会随位置发生旋转。

回到原始基下：

$$
    M(x,y,z)=Q^TN(x,y,z)Q
$$

同样的若直接将 $M(x,y,z)$ 设为各 $2\times 2$ 块各自绕对应方向旋转的标准分块形式，则无需额外做基变换，可取 $Q=I$，此时 $M(x,y,z)=N(x,y,z)$。

### Attention 对历史序列的并行化

正如上一节中我们对位置编码的介绍，通过位置编码让Attention具有序列的能力，并且不再需要像RNN那样，对长度为n的输入序列，必须推理 $1+2+\cdots+n$ 次。加了位置编码之后，我们可以通过一次矩阵计算让 Attention 结构输出 $n+1$ 次的结果，这结合现代GPU的并行计算能力，带来了质的突变。

## 掩码

当我们在批量训练模型的时候，某些数量可能参照点有5个，有的只有3个参照点，但是矩阵计算的时候必须保持形状一致，这样既是数学上的要求，也是GPU等硬件并行加速计算的要求。这时候我们可以对较短数据的参照点加上掩码，让模型前向传播的时候以5个参照点计算，但是对只有3个参照点的这批数据，将另外两个参照点的相似度强制设置为 $-\infty$ （代码中设置为足够小的负数），这样softmax中对应分子为 $e^{-\infty}=0$ ，归一化之后得到的注意力也为0，并且在梯度下降的时候，也不需要更新对应两个参照点相关的模型参数。

关于位置编码和掩码部分就暂时不写代码了，后面章节我们介绍transformer架构的时候，会把相关代码都补上。
