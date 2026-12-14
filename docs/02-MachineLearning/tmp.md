# Transformer 中的位置编码：设计目标与正弦余弦编码

## 1. 为什么需要位置编码？

Self-Attention 本身不直接包含序列顺序信息。对于相同的一组 Token，仅改变排列顺序，注意力机制无法仅凭 Token 内容天然识别它们原来的位置关系。

因此，需要额外向模型提供位置信息。位置编码（Positional Encoding，PE）将位置 `pos` 映射为一个向量，并与 Token Embedding 相加：

\[
X_{pos}=Embedding(token)+PE(pos)
\]

其中两者具有相同的维度 \(d_{\text{model}}\)。

## 2. 一个理想的位置编码函数应考虑的性质

设位置编码函数为：

\[
PE(pos)\in\mathbb{R}^{d_{\text{model}}}
\]

可以从以下三个方面理解它的设计目标。

### 2.1 位置可区分性

不同位置应尽可能对应不同的位置向量：

\[
pos_1\neq pos_2
\quad\Longrightarrow\quad
PE(pos_1)\neq PE(pos_2)
\]

这是位置编码最基本的目标：让模型能够获得区分位置所需的信息。

### 2.2 相对位置可表达性

希望位置发生固定偏移 \(k\) 时，新位置向量能够通过一个简单的变换从原位置向量得到：

\[
\boxed{PE(pos+k)=T(k)PE(pos)}
\]

其中 \(T(k)\) 只依赖偏移量 \(k\)，而不依赖原始位置 \(pos\)。

如果 \(T(k)\) 是矩阵，那么这就是一个线性变换。这样的结构有利于模型利用向量运算学习位置之间的关系。

**注意：这与要求 PE 本身是线性函数不是同一件事。**

若要求 PE 对位置变量满足线性映射定义，则应有：

\[
\begin{aligned}
PE(pos+k)&=PE(pos)+PE(k)\\
PE(a\cdot pos)&=a\cdot PE(pos)
\end{aligned}
\]

原始 Transformer 的正弦余弦位置编码并不满足这两个条件；它满足的是前面的“固定偏移对应线性变换”性质。

### 2.3 特征丰富性

位置向量的不同维度应尽可能提供有用、互补的位置特征，减少简单复制或缩放造成的信息冗余。

例如：

- 不同维度可以具有不同的变化规律；
- 不同频率可以提供不同尺度的位置信息；
- 不同位置的向量应具有足够丰富的几何差异。

维度之间不必严格线性无关，但如果所有维度都只是同一个数值的固定倍数，那么虽然向量维数较高，实际只有一个自由度。

## 3. 为什么简单的自然数编码不够丰富？

考虑一个四维位置编码：

\[
PE(pos)=pos
\begin{bmatrix}
1\\2\\3\\4
\end{bmatrix}
=
\begin{bmatrix}
pos\\2pos\\3pos\\4pos
\end{bmatrix}
\]

它满足位置变量的线性映射性质：

\[
PE(pos+k)=PE(pos)+PE(k)
\]

\[
PE(a\cdot pos)=a\cdot PE(pos)
\]

不同位置也会得到不同向量。但是，所有位置向量都落在同一条直线上：

\[
PE(pos)=pos\cdot
\begin{bmatrix}
1\\2\\3\\4
\end{bmatrix}
\]

因此，四个维度并没有提供四份独立的位置特征，实际只有一个自由度。这说明“维度多”不等于“特征丰富”。

## 4. Transformer 原始正弦余弦位置编码

原始 Transformer 使用不同频率的正弦和余弦函数构造位置向量：

\[
PE(pos,2i)=
\sin\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)
\]

\[
PE(pos,2i+1)=
\cos\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)
\]

其中：

- \(pos\)：Token 在序列中的位置；
- \(i\)：维度对的索引；
- \(d_{\text{model}}\)：位置向量的维度。

偶数维使用正弦函数，奇数维使用余弦函数。不同维度对具有不同频率。

### 4.1 不同频率提供不同尺度的特征

高频维度随位置变化较快，对较小的位置变化更敏感；低频维度变化较慢，可以提供较大尺度的位置特征。

多种频率组合起来，使位置向量包含不同尺度的信息。

### 4.2 正弦与余弦配对带来的相对位置性质

考虑一对维度：

\[
PE(pos)=
\begin{bmatrix}
\sin(pos\omega)\\
\cos(pos\omega)
\end{bmatrix}
\]

位置增加固定偏移 \(k\) 后：

\[
\begin{aligned}
&\begin{bmatrix}
\sin((pos+k)\omega)\\
\cos((pos+k)\omega)
\end{bmatrix}\\
&=
\begin{bmatrix}
\cos(k\omega)&\sin(k\omega)\\
-\sin(k\omega)&\cos(k\omega)
\end{bmatrix}
\begin{bmatrix}
\sin(pos\omega)\\
\cos(pos\omega)
\end{bmatrix}
\end{aligned}
\]

因此：

\[
\boxed{PE(pos+k)=R(k)PE(pos)}
\]

其中 \(R(k)\) 是只依赖偏移量 \(k\) 和频率 \(\omega\) 的二维旋转矩阵。

这意味着固定的相对位置偏移，可以通过一个与原始位置无关的线性变换表示。

## 5. 总结

理解位置编码时，可以抓住三个核心目标：

1. **位置可区分性**：不同位置应能产生可区分的位置向量。
2. **相对位置可表达性**：固定位置偏移最好能对应简单的向量变换。
3. **特征丰富性**：不同维度尽可能提供互补的位置特征，避免严重冗余。

原始 Transformer 的正弦余弦位置编码通过多频率构造丰富的位置特征，并利用正余弦的和角公式，使固定偏移对应二维旋转变换。

需要注意，这些是理解位置编码设计的分析框架，不代表正弦余弦编码是唯一或数学上最优的位置编码方案。正弦函数具有周期性，因此在无限位置范围内，也不能保证所有不同整数位置都映射为不同向量。
