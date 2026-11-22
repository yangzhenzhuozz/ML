# VC理论

## 霍夫丁不等式

### Hoeffding 引理

凸函数有个性质：函数 $f$ 上任选两点 $a,b (a \lt b)$，然后将 $a,b$ 连接成一条直线 $l$，有 $f(x)$ 在直线 $l$ 下方，只有在点 $a,b$ 处函数和直线相等。
直线方程为：

$$
y=\frac{b-x}{b-a}f(a)+\frac{x-a}{b-a}f(b)
$$

所以我们在函数 $e^{\lambda x}$ 上任选两点，有

$$
e^{\lambda x} \le \frac{b-x}{b-a}e^{\lambda a}+\frac{x-a}{b-a}e^{\lambda b}, x \in [a,b]
$$

我们计算一下上面的期望，有

$$
\begin{aligned}
E(e^{\lambda X}) &\le E(\frac{b-X}{b-a}e^{\lambda a}+\frac{X-a}{b-a}e^{\lambda b}) \\
&\le \frac{b-E(X)}{b-a}e^{\lambda a}+\frac{E(X)-a}{b-a}e^{\lambda b}
\end{aligned}
$$

如果我们预设 $E(X)=0$ 且 $X \in [a,b]$，则必然有 $a \le 0 \le b$ ，而且有

$$
\begin{aligned}
    E(e^{\lambda X}) &\le \frac{b}{b-a}e^{\lambda a}+\frac{-a}{b-a}e^{\lambda b} \\
    E(e^{\lambda X}) &\le \frac{be^{\lambda a}-ae^{\lambda b}}{b-a} \\
    E(e^{\lambda X}) &\le e^{\lambda a}\frac{b-ae^{\lambda (b-a)}}{b-a} \\
    E(e^{\lambda X}) &\le e^{\lambda a}(\frac{b}{b-a}+\frac{-a}{b-a}e^{\lambda (b-a)})
\end{aligned}
$$

令

$$
p=\frac{-a}{b-a}
$$

则

$$
1-p=\frac{b}{b-a}
$$

带入 $E(e^{\lambda X})$ 得到

$$
E(e^{\lambda X}) \le e^{\lambda a}(1-p+pe^{\lambda (b-a)})
$$

再令 $\theta = \lambda(b-a)$，则 $\lambda a=-\theta p$，上式可以化简为

$$
E(e^{\lambda X}) \le e^{-p\theta} (1 - p + p e^\theta)
$$

因为 $x=e^{\ln x}$ ,则上式可以写为

$$
\begin{aligned}
E(e^{\lambda X}) &\le e^{-p\theta} (1 - p + p e^\theta) \\
E(e^{\lambda X}) &\le e^{-p\theta} e^{\ln (1 - p + p e^\theta)} \\
E(e^{\lambda X}) &\le e^{-p\theta+\ln (1 - p + p e^\theta)}
\end{aligned}
$$

构造一个辅助函数

$$
\phi(\theta)=-p\theta+\ln (1 - p + p e^\theta)
$$

则有

$$
\begin{aligned}
    \phi'(\theta) &= -p+\frac{pe^\theta}{1-p+pe^\theta} \\
    \phi''(\theta) &= \frac{pe^\theta(1-p+pe^\theta)-pe^\theta pe^\theta}{(1-p+pe^\theta)^2} \\
                   &= \frac{pe^\theta(1-p)}{(1-p+pe^\theta)^2}
\end{aligned}
$$

我们在 $\theta=0$ 处用对 $\phi(\theta)$ 进行泰勒展开，并使用拉格朗日余项得到

$$
\begin{aligned}
    \phi(\theta) &= \phi(0)+\phi'(0)\theta+\frac{\phi''(\xi)}{2!}\theta^2\\
                 &= 0 + 0 + \frac{p(1-p)e^\xi}{(1-p+pe^\xi)^2}\frac{\theta^2}{2} \\
                 &= 0 + 0 + \frac{pe^\xi}{1-p+pe^\xi}(1-\frac{pe^\xi}{1-p+pe^\xi})\frac{\theta^2}{2}
\end{aligned}
$$

上式中，存在类似 $q(1-q)$ 的结构，这是一个开口向下的二次函数，最大值为 $\frac{1}{4}$

所以有

$$
\phi(\theta) \le \frac{1}{4} \times \frac{\theta^2}{2}=\frac{\theta^2}{8}
$$

即

$$
E(e^{\lambda X}) \le e^{\phi(\theta)} \le e^{\frac{\lambda^2(b-a)^2}{8}}
$$

### hoeffding 不等式

通过切比雪夫大数定理的证明，我们知道

$$
P(|\frac{1}{n}\sum_{i=1}^n X_i- \frac{1}{n}\sum_{i=1}^n E(X_i)|\ge \xi) \le \frac{\sum\limits_{i=1}^n D(X_i)}{n^2\xi^2} \le \frac{nc}{n^2\xi^2} = \frac{c}{n\xi^2}
$$

这个公式的收敛速度是

$$\frac{1}{n}$$

如果我们n变大一百倍，概率肯定也至少收敛了一百倍。但是这个速度实际上是可以远远超过一百倍，我们可以这样证明：
设

$$S_n=X_1+X_2+\cdots+X_n \qquad (X_i \text{相互独立})$$

那么我们研究一下这个概率

$$P(S_n-E[S_n] \ge t)$$

因为 $S_n-E[S_n]$ 不是恒大于0的随机变量，所以不能直接套用马尔可夫不等式，这时候可以借助指数函数的两个性质：

- $e^x \gt 0$
- $e^x$ 在整个实数定义域单调递增

在 $\lambda \gt 0$ 的情况下有

$$
P(S_n-E[S_n] \ge t)=P(e^{\lambda(S_n-E[S_n])} \ge e^{\lambda t})
$$

这时候就可以用马尔可夫不等式了

$$
\begin{aligned}
    P(e^{\lambda(S_n-E[S_n])} \ge e^{\lambda t}) &\le \frac{E(e^{\lambda(S_n-E[S_n])})}{e^{\lambda t}} \\
                              &= \frac{E(e^{\lambda(\sum\limits_{i=1}^n (X_i-E[X_i]))})}{e^{\lambda t}} \\
                              &= \frac{E(\prod\limits_{i=1}^n e^{\lambda(X_i-E[X_i])})}{e^{\lambda t}} \quad \text{（利用 } X_i \text{ 相互独立）}\\
                              &= \frac{\prod\limits_{i=1}^n E(e^{\lambda(X_i-E[X_i])})}{e^{\lambda t}}
\end{aligned}
$$

因为

$$
\begin{aligned}
    E(X_i-E[X_i]) &= E(X_i)-E(E(X_i)) \\
                  &= E(X_i)-E(X_i) \\
                  &= 0
\end{aligned}
$$

通过 hoeffding 引理，得到

$$
\begin{aligned}
        & \frac{\prod\limits_{i=1}^n E(e^{\lambda(X_i-E[X_i])})}{e^{\lambda t}} \\
    \le & \frac{\prod\limits_{i=1}^n e^{\dfrac{\lambda^2(b_i-a_i)^2}{8}}}{e^{\lambda t}} \\
      = & \frac{e^{\sum\limits_{i=1}^n \dfrac{\lambda^2(b_i-a_i)^2}{8}}}{e^{\lambda t}} \\
      = & e^{\dfrac{\lambda^2}{8} \sum\limits_{i=1}^n(a_i-b_i)^2 - \lambda t}
\end{aligned}
$$

指数部分是一个开口向上的二次函数，则

$$
\lambda = \frac{4t}{\sum_{i=1}^n (b_i - a_i)^2}
$$

时，指数部分取得最小值

$$
-\frac{2t^2}{\sum_{i=1}^n (b_i - a_i)^2}
$$

即

$$
\begin{aligned}
    P(S_n-E[S_n] \ge t) &= P(e^{\lambda(S_n-E[S_n])} \ge e^{\lambda t}) \\
                        &\le \frac{E[e^{\lambda(S_n-E[S_n])}]}{e^{\lambda t}} \\
                        &\le e^{-\dfrac{2t^2}{\sum\limits_{i=1}^n (b_i - a_i)^2}}
\end{aligned}
$$

这是单边霍夫丁不等式，即只考虑 $S_n$ 超出了 $E(S_n)$ 距离 t的情况，如果我们考虑一下 $S_n$ 低于 $E(S_n)$ 距离t的情况，因为是对称的，所以有

$$
P(E[S_n] - S_n \ge t) \le e^{-\frac{2t^2}{ \sum\limits_{i=1}^n (b_i-a_i)^2 }}
$$

我们将两者联合得到

$$
P( |S_n - E[S_n] |\ge t) \le 2 e^{-\frac{2t^2}{ \sum\limits_{i=1}^n (b_i-a_i)^2 }}
$$

## 联合界（Union Bound）

现在假设我们在进行二分类任务，记随机变量 $Z_i$ 为第 $i$ 个样本预测是否正确，即

$$
Z= \begin{cases}
   1 & \text{预测正确} \\
   0 & \text{预测错误}
\end{cases}
$$

记

$$
S_n=Z_1+Z_2+\cdots+Z_n=\sum_{i=1}^n Z_i
$$

为预测正确次数，如果我们的每次预测都是独立的，并且成功预测概率相等，则有

$$
E(S_n)=\sum_{i=1}^n E(Z_i)=n \times R(h)
$$

$R(h)$ 表示模型 $h$ 的正确率函数，带入霍夫丁不等式有

$$
P(|S_n-E(S_n)|\ge t)\le 2 e ^{-\frac{2t^2}{\sum\limits_{i=1}^n (b_i-a_i)^2}}
$$

因为 $Z_i$ 的上下界为 $[0,1]$，所以指数部分的分母变成了

$$
\begin{aligned}
     & \sum\limits_{i=1}^n (b_i-a_i)^2 \\
   = & \sum\limits_{i=1}^n 1^2 \\
   = & n
\end{aligned}
$$

于是有

$$
P(|S_n-E(S_n)|\ge t) \le 2e^{-\frac{2t^2}{n}}
$$

对于上式，我们稍微改造一下

$$
P(|\frac{S_n}{n}-\frac{E(S_n)}{n}|\ge \frac{t}{n}) \equiv P(|S_n-E(S_n)|\ge t)
$$

$\frac{S_n}{n}=\hat{R(h)}$ 表示我们预测的实际正确频率（经验正确率，在有限样本的频率），$\frac{E(S_n)}{n}=R(h)$ 表示理论正确概率（真实正确率，理论上对任意无限样本的频率）。$|\hat{R(h)}-R(h)|$ 表示模型在有限测试样本n中和其真实能力的偏差，因为模型可能在某些特定样本中表现的非常好或者差，远远偏离（虚高、虚低）了其真实能力，所以一般使用 $\epsilon$ 表示偏离阈值 $\frac{t}{n}$。

然后带入霍夫丁不等式得到

$$
P(|\hat{R(h)}-R(h)|\ge \epsilon) \le 2 e^{- 2 n \epsilon ^2}
$$

这个不等式说明：只要样本数量足够，模型的经验正确率就会趋近真实正确率。虽然按照频率派对概率的定义，我们直接就能得到 $\hat R(h)\xrightarrow{P}R(h)$，但是根据概率定义得到的结论不包含偏差的上界，马尔可夫不等式或者切比雪夫不等式给出的上界没用霍夫丁不等式优秀。

因为

$$
P(A \cup B) \le P(A)+P(B)
$$

上面不等式是针对一个确切的模型 $h$ 得到的，如果考虑到现在有两个模型，则有

$$
\begin{aligned}
        & P(\{|\hat{R(h_1)}-R(h_1)|\ge \epsilon\} \cup \{|\hat{R(h_2)}-R(h_2)|\ge \epsilon\}) \\
    \le & P(\{|\hat{R(h_1)}-R(h_1)|\ge \epsilon\})+P(\{|\hat{R(h_2)}-R(h_2)|\ge \epsilon\}) \\
    \le & 4 e^{- 2 n \epsilon ^2}
\end{aligned}
$$

我们取两个模型中偏离度更高的模型的偏离概率为

$$
P(\sup_{h\in \set{h_1,h_2}} |\hat{R(h)}-R(h)| \ge \epsilon)=P(\max(|\hat{R(h_1)}-R(h_1)|,|\hat{R(h_2)}-R(h_2)|) \ge \epsilon)
$$

因为这是单个模型的概率，必然小于等于两个模型概率之和，所以上面公式可以写为

$$
P(\sup_{h\in \set{h_1,h_2}} |\hat{R(h)}-R(h)| \ge \epsilon) \le 4 e^{- 2 n \epsilon ^2}
$$

如果把模型空间 $\mathcal{H}$ 有 $M=|\mathcal{H}|$ 个模型，两个模型的情况可以扩展为M个

$$
P(\sup_{h \in \mathcal{H}} |\hat{R(h)}-R(h)| \ge \epsilon) \le 2 M e^{- 2 n \epsilon ^2}
$$

上面的公式可能太枯燥了，我就举例说明一下，先看看在有一个模型的情况：

> 假设现在有一个预测模型，真实的正确率是40% （好像很差），现在有10个样本，我们用模型来预测，理想情况下应该是4个正确、6个错误，但是实际上就像我们抛硬币一样，如果我们只抛两次硬币，出现两次正面的可能性也是有的，只有在抛几十上百次全正面的概率比较低。
> 但是我们只用模型测试了10个样本，偏偏出现了6次正确，4次错误，得到
> $|\hat{R(h)}-R(h)|=|0.6-0.4|=0.2$
> 这个差值就是我们模型在特定样本下的表现偏差，我们可以计算一下这种情况的概率
> $P(\text{6正确，4错误})=C_{10}^6 [(0.4^6)\times (0.6^4)]=0.111476736$
> 我们用霍夫丁不等式验证一下，得到
> $P(|0.6-0.4|\ge 0.2) \le 2 e^{-2 \times 10\times 0.2^2}=0.8986579282344431$（这是所有大于0.2的情况，即正确次数为 $0, 1, 2$ 以及 $6, 7, 8, 9, 10$ 的概率总和）
> 如果我们把0.2这个阈值设置为模型在特定样本下违背自己水平的阈值，可见随着样本增加，会暴露其真实能力

一句话总结：有限模型空间下，最会针对有限样本作假（对样本过拟合或者欠拟合）的模型也一定会随着样本增加收敛于其真实水平（这个结论用切比雪夫不等式也能推导出来，只是收敛速度有区别）；实际上在无限模型空间也存在很多收敛的情况，但是我们无法通过联合界找到这个边界。

## 成长函数（growth function）

正如我们在联合界中讨论的一样，实际上在无限模型空间也存在很多收敛的情况，但是我们无法通过联合界找到这个边界，所以引入成长函数这个概念。

我们以二分类模型举例，假设现在有一个数据集

$$
S_x=\set{x_1,x_2,\dots,x_n}
$$

我们用模型空间的某个模型 $h$ 对样本分类，则结果为

$$
h(S_x)=(h(x_1),h(x_2),\dots,h(x_n))
$$

每个模型都会输出一个0-1序列，我们把这n个样本在不同模型下产生的序列记为

$$
\mathcal{H}(S_x)=\set{h(S_x)|h \in \mathcal{H}}
$$

那么不管有多少不同模型，在分类任务中能生成的不同序列数最多只有 $2^n$ 个，一定有大量不同模型对样本 $S_x$ 输出同一个序列。我们把

$$
m_{\mathcal{H}}(n) = \max_{x_1, \dots, x_n} \Big\vert{} \set{h(S_x)|h \in \mathcal{H}} \Big\vert{}
$$

叫做成长函数，表示模型空间 $\mathcal{H}$ 的模型对样本 $S_x$ 的不同分类种数。尤其需要注意，虽然模型空间有无限个模型，但是这些模型在有限样本中能分类出来的数量可能会远远小于 $2^n$。比如假设我们有一个一维分类器

$$
h_a(x) = \begin{cases} 1 & x \ge a \\ 0 & x < a \end{cases}, \quad a \in \mathbb{R}
$$

那么对于三个样本，不管a怎么取值，只能分出`(0,0,0), (1,0,0), (1,1,0), (1,1,1)` 这四种序列。

在二分类任务中，成长函数有如下几个性质：

1. 随 $n$ 的理论上限：$n \ge 1$ 时， $m_\mathcal{H}(n) \le 2^n$
2. 随 $n$ 单调不减：样本越多，能切出的不同结果种类不会变少，即 $m_{\mathcal{H}}(n)$ 是关于 $n$ 的非减函数。
3. 当模型空间有限时，序列数不会超过 $M$：$m_\mathcal{H}(n) \le M$

但是成长函数有个麻烦点：不同的模型族，求 $m_{\mathcal{H}}(n)$ 的精确表达式往往很困难，所以我们需要引入VC维的概念

## VC 维（VC dimension）

接下来我们都是针对二分类的情况来介绍的

### 打散（shattering）

如果某个数据集有 $k$ 个样本，模型空间 $\mathcal{H}$ 能在这个数据集产生 $2^k$ 种不同的输出/分类序列，则称 $\mathcal{H}$ 打散了这 $k$ 个样本。

注意：这里的打散是针对某个指定样本数据集，不是任意包含了 $k$ 个样本的数据集，模型空间 $\mathcal{H}$ 是包含了多个模型，可以从里面挑选出 $h_1,h_2,\dots$ 来对指定样本进行分类得到不同结果。所以打散就是选择多个模型对指定样本分类，如果能分出 $2^k$ 种不同结果，就可以说这批模型所处的模型空间能将指定样本打散。

### VC 维

我们把某个模型空间 $\mathcal{H}$ 能打散的最大样本数量 $k$ 称为模型空间的VC维，记作

$$
d_{VC}=k
$$

表示我们精挑细选出来的样本，选出最适合模型处理的一批数据交给 $\mathcal{H}$ 中的模型来分类，只能打散 $k$ 个样本，再增加一个就无法打散了。如果模型空间能打散任意多样本，则称

$$
d_{VC}=\infty
$$

比如现在我们在模型空间中只有一个一维分类器

$$
h_1(x) = \begin{cases}
0 & x \lt 1 \\
1 & x \ge 1
\end{cases}
$$

对于输入序列 $(2)$，输出序列是 $(1)$，我们发现无论怎么设计样本，比如 $\set{(0),(1),(2),(3)}$ 中选一个样本出来，都只能得到一种输出，要么是 $(0)$，要么是 $(1)$，所以说模型空间 $\mathcal{H}=\set{h_1}$ 的VC维是0。如果我们给模型空间增加一个模型，让其可以在不同位置进行一维分类，那么对于序列 $(2)$，我们可以先用阈值为1的模型分出 $(1)$，然后再用阈值为0的模型分类出 $(0)$，即

$$
   h_1(x) = \begin{cases}
            0 & x \lt 1 \\
            1 & x \ge 1
            \end{cases}
   \qquad
   h_3(x) = \begin{cases}
            0 & x \lt 3 \\
            1 & x \ge 3
            \end{cases}
$$

| 样本  | $h_1$ | $h_3$ |
| ----- | ----- | ----- |
| $(2)$ | $(1)$ | $(0)$ |

此时 $\mathcal{H}=\set{h_1,h_3}$，这个模型空间的VC维是1。并且不管我们往这个模型空间中添加多少个不同的一维分类器，其只能打散长度为1的样本。

假设模型空间为 $\mathcal{H}=\set{h_a|a \in R}$，$h_a$ 表示以 $a$ 为阈值的一维分类器，我们不管怎么设计样本数据集 $(x_1,x_2)$，始终只能得到 (0,0)、(1,0)、(1,1) 这 $3$ 种，凑不出 (0,1)（左边 $0$、右边 $1$ 办不到），所以对于仅仅包含了一维分类器的无限模型空间，其VC维是1。

### VC维和成长函数的关系

成长函数说的是对于 $n$ 个样本，能分类出多少种不同的结果序列，VC维描述的是能打散多少个样本。我们以无限一维分类器做例子，在模型空间 $\mathcal{H}=\set{h_a|a \in R}$ 中，$d_{VC}=1$，但是针对不同的样本数量，$m_{\mathcal{H}}(n)$ 结果是不同的。下面我列个表说明一下：

| 样本数量 $n$ | $d_{\mathrm{VC}}$ | $m_{\mathcal{H}}(n)$ 实际值 | 序列组合上限 $2^n$ |
| ------------ | ----------------- | --------------------------- | ------------------ |
| 1            | 1                 | 2                           | 2                  |
| 2            | 1                 | 3                           | 4                  |
| 3            | 1                 | 4                           | 8                  |
| 4            | 1                 | 5                           | 16                 |

当 $n \le d_{\mathrm{VC}}$ 时，存在样本摆法使得 $m_{\mathcal{H}}(n) = 2^n$，当样本数量大于VC维时，因为凑不齐这么 $2^n$ 种序列，则必然有 $m_{\mathcal{H}}(n) < 2^n$

### Sauer–Shelah 引理

前面我们知道当样本数量超过VC维时，成长函数会小于 $2^n$，接下来的Sauer–Shelah 引理将会给出成长函数和 $2^n$ 的偏离程度，我在推导Sauer–Shelah 引理的同时加上一个具体例子方便理解。
设 $A$ 是大小为 $n$ 的样本集合（$|A|=n$），$\mathcal{F}$ 是定义在 $A$ 上面的二分类序列集合，每个具体序列用 $f$ 表示。如果我们把 $\mathcal{F}$ 限制在 $A$ 的子集 $S$（$S \subseteq A$）时，能得到全部的 $2^{|S|}$ 种不同序列，则称 $\mathcal{F}$ 能打散子集 $S$。设 $\mathcal{F}$ 能打散的最大子集大小为 $d$ （VC维为 $d$），则有

$$
|\mathcal{F}|\le \sum_{i=0}^d C_i^n
$$

这里我们用一个具体的例子，一步步把结论推导出来。

设 $A=\set{x_1,x_2,x_3}$ 的样本数量为3个，然后我们进行二分类之后，得到 $|\mathcal{F}|=5$，如下表

| $\mathcal{F}$ | 序列      |
| ------------- | --------- |
| $f_1$         | $(1,0,0)$ |
| $f_2$         | $(1,1,0)$ |
| $f_3$         | $(1,0,1)$ |
| $f_4$         | $(0,1,1)$ |
| $f_5$         | $(1,1,1)$ |

通过序列对集合的打散定义，我们可以看到 $\mathcal{F}$ 能分别打散 $\set{x_1}$、$\set{x_2}$、$\set{x_3}$，而且这就是 $\mathcal{F}$ 能打散的全部子集了，所以 $\mathcal{F}$ 的VC维是1。

**一、我们把集合 $\mathcal{F}$ 分成两类不相交子集**
从A中任意拿掉一个样本 $x_i$，把剩下的 $n-1$ 个样本集合记为 $A'$，此时集合 $\mathcal{F}$ 中的 $f$ 在 $A'$ 的投影结果集合为 $\mathcal{F}'$ ，元素为 $f'$ ，此时有两种情况：

1. $f'$ 在 $\mathcal{F}$ 中只出现过一次，我们把这种 $f'$ 对应的原始集合记为 $\mathcal{F}_1$
    > 即 $\mathcal{F}_1=\set{(\mathcal{F}',0)}$ 或者 $\mathcal{F}_1=\set{(\mathcal{F}',1)}$
2. $f'$ 在 $\mathcal{F}$ 中出现过两次，我们把这种 $f'$ 对应的原始集合记为 $\mathcal{F}_2$，$\mathcal{F}_2$ 中的 $x_i$ 总是成对出现的，所以数量总是偶数
    > 即 $\mathcal{F}_2=\set{(\mathcal{F}',0),(\mathcal{F}',1)}$

此时有

$$
\mathcal{F}=\mathcal{F}_1 \cup \mathcal{F}_2
$$

又因为 $\mathcal{F}_1$ 和 $\mathcal{F}_2$ 是两不相交的集合，则

$$
|\mathcal{F}|=|\mathcal{F}_1|+|\mathcal{F}_2|
$$

对应上面的例子，假设我们拿走 $x_2$，则有 $A'=\set{x_1,x_3}$，则分类情况如下

| $\mathcal{F}$ | $\mathcal{F}'$ | 分类            |
| ------------- | -------------- | --------------- |
| $f_1=(1,0,0)$ | $f_1'=(1,0)$   | $\mathcal{F}_2$ |
| $f_2=(1,1,0)$ | $f_1'=(1,0)$   | $\mathcal{F}_2$ |
| $f_3=(1,0,1)$ | $f_2'=(1,1)$   | $\mathcal{F}_2$ |
| $f_4=(0,1,1)$ | $f_3'=(0,1)$   | $\mathcal{F}_1$ |
| $f_5=(1,1,1)$ | $f_2'=(1,1)$   | $\mathcal{F}_2$ |

可以看到 $f_1'$ 和 $f_3'$ 是一对，$f_2'$ 和 $f_5'$ 又是一对

$$
|\mathcal{F}|=|\mathcal{F}_1|+|\mathcal{F}_2|=1+4=5
$$

**二、构造两个降维序列**

接下来我们使用 $\mathcal{F}'$ 构造两个新集合，用来给数学归纳法提供支撑

1. 因为 $\mathcal{F}_1$ 对数量贡献只有一次，$\mathcal{F}_2$ 贡献了两次，所以有
    $$
     |\mathcal{F}'|=|\mathcal{F}_1|+|\frac{\mathcal{F}_2}{2}|
    $$
2. 因为 $\mathcal{F}_2$ 中每个 $x_i$ 贡献两次，对于 $\mathcal{F}_2$ 在 $A'$ 投影之后得到的新集合 $\mathcal{F}_2'$ 有
    $$
    |\mathcal{F}_2'|=\frac{|\mathcal{F}_2|}{2}
    $$

上面两个式子配合不相交子集的公式，有

$$
\begin{aligned}
    |\mathcal{F}| &= |\mathcal{F}_1|+|\mathcal{F}_2| \\
                  &= |\mathcal{F}_1|+|\frac{\mathcal{F}_2}{2}|+\frac{|\mathcal{F}_2|}{2} \\
                  &= |\mathcal{F}'|+|\mathcal{F}_2'|
\end{aligned}
$$

这是一个很关键的点，把原集合大小拆解为两个 $n-1$ 集合相关的和。

对应于前面的例子，有

| $\mathcal{F}'$            | $\mathcal{F}_2'$    |
| ------------------------- | ------------------- |
| $\set{(0,1),(1,0),(1,1)}$ | $\set{(1,0),(1,1)}$ |

$$
|\mathcal{F}|=|\mathcal{F}'|+|\mathcal{F}_2'|=3+2=5
$$

**三、前面两个集合的VC维上限**

1. 因为 $\mathcal{F}'$ 是 $\mathcal{F}$ 在 $A'$ 的投影，少了一个元素 $x_i$，所以有
    $$
    \operatorname{VC}(\mathcal{F}_1') \le \operatorname{VC}(\mathcal{F})=d
    $$
    不等式只有在 $x_i$ 0、1都有的情况下取等号
2. 如果 $\mathcal{F}_2'$ 能打散 $A'$ 的某个子集 S（$S \subseteq A'$），此时 $\operatorname{VC}(\mathcal{F}_2')=|S|$。并且 $\mathcal{F}_2$ 能打散 $S \cup \set{x_i}$ 这个集合（因为 $x_i$ 取0或者1），则 $\operatorname{VC}(\mathcal{F}_2)=|S|+1$。又因为 $\mathcal{F}=\mathcal{F}_1 \cup \mathcal{F}_2$，所以有

    $$
    \operatorname{VC}(\mathcal{F}_2) \le \operatorname{VC}(\mathcal{F})=d
    $$

    进一步得到

    $$
    \operatorname{VC}(\mathcal{F}_2')=\operatorname{VC}(\mathcal{F}_2)-1 \le d-1
    $$

**四、数学归纳法**

我们在样本空间 $A$ 中挑选一个子集 $S$ ，其规模为 $n$。分类序列 $\mathcal{F}$ 的VC维为 $d$，设其规模上限函数为 $B(n,d)$

> 需要注意 $B(n,d)$ 是指在样本空间挑选 $n$ 个样本作为一个子集 $S$，VC维为 $d$ 的序列规模上限，
>
> - 当 $d \ge n$ 时，且刚好 $\mathcal{F}$ 能打散的样本和 $S$ 相等，有 $|\mathcal{F}|=2^n$。
> - 当 $d \lt n$ 时，$\mathcal{F}$ 仅能打散的唯一 $d$ 元子集包含在 $S$ 中，并且子集 $S$ 的剩余 $n-d$ 个样本全部由打散子集决定，有 $|\mathcal{F}|=2^d \lt 2^n$
>   | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6, x_7$（不在 $S$ 中） |
>   | --- | --- | --- | --- | --- | --- |
>   | 0 | 0 | $f_3(0,0)$ | $f_4(0,0)$ | $f_5(0,0)$ | 不计入当前长为 $n=5$ 的序列 |
>   | 0 | 1 | $f_3(0,1)$ | $f_4(0,1)$ | $f_5(0,1)$ | 不计入当前长为 $n=5$ 的序列 |
>   | 1 | 0 | $f_3(1,0)$ | $f_4(1,0)$ | $f_5(1,0)$ | 不计入当前长为 $n=5$ 的序列 |
>   | 1 | 1 | $f_3(1,1)$ | $f_4(1,1)$ | $f_5(1,1)$ | 不计入当前长为 $n=5$ 的序列 |
>
>     设样本空间为 $(x_1,x_2,x_3,x_4,x_5,x_6,x_7)$，我们选择了 $x_1,\dots,x_5$ 作为子集 $S$，$\mathcal{F}$ 仅仅能打散 $(x_1,x_2)$（如果 $\mathcal{F}$ 能打散 $(x_1,x_2)$ 和 $(x_1,x_3)$ 都是 $d=2$，但是此时有 $|\mathcal{F}| \gt 2^d$），并且对于打散子集 $(x_1,x_2)$ 的每一组值，$(x_3,x_4,x_5)$ 的值都是确定的（以 $x_3$ 举例，假设 $(x_1,x_2)=(0,0)$ ，则不能同时出现 $(x_1,x_2,x_3)=(0,0,0)$ 和 $(x_1,x_2,x_3)=(0,0,1)$，否则 $\mathcal{F}$ 就得增加一条序列来容纳 $x_3$ 的另一个取值），此时有$|\mathcal{F}|=2^d$
>
> - 如果 $S$ 中没有包含 $\mathcal{F}$ 能打散的全部样本，则 $|\mathcal{F}|$ 甚至可能小于 $2^d$，当然也有可能大于 $2^d$，但是理论上限是 $2^n$，正因为情况太复杂，所以我们用上限函数表示

根据我们前面列的式子有

$$
\begin{aligned}
    |\mathcal{F}| &\le B(n,d) \\
    |\mathcal{F}'| &\le B(n-1,d) \\
    |\mathcal{F}_2'| &\le B(n-1,d-1)
\end{aligned}
$$

代入下面等式右边

$$
|\mathcal{F}|=|\mathcal{F}_1|+|\mathcal{F}_2|
$$

得到

$$
|\mathcal{F}| \le B(n-1,d) + B(n-1,d-1)
$$

因为 $B(n,d)$ 本身是我们设计的规模 $|\mathcal{F}|$ 上限，所以有

$$
B(n,d) \le B(n-1,d) + B(n-1,d-1)
$$

这个式子是不是很容易让人联想到排列组合中的帕斯卡恒等式

$$
C_d^n=C_{d-1}^{n-1}+C_{d}^{n-1}
$$

## 后续内容

你现在手握 **Hoeffding 不等式** 的完整第一性原理证明，其实已经攻克了统计学习理论中最硬核的**概率论地基**。接下来通往 **VC 维（Vapnik-Chervonenkis Dimension）** 的路线非常清晰，你只需要再补齐 **4 块核心拼图**（大约需要再写 3～4 篇你刚才那种体量的笔记），就能彻底打通 VC 维泛化界的完整证明。

下面按“从直觉痛点到严密证明”的顺序，为你规划完整的进阶路线图：

---

### 路线全景图：你现在处于哪一步？

```
[已完成] 单个假设的收敛：Hoeffding 不等式
   │
   ▼  （痛点：模型会从假设空间 H 中挑选表现最好的那个，必须同时控制所有假设！）
[第 1 步] 有限假设空间：Union Bound（联合界） ──► 揭示为什么“无限空间”会失效
   │
   ▼  （破局：无限个假设在有限样本上的“有效行为”其实是有限的！）
[第 2 步] 组合计数工具：增长函数（Growth Function） + 打散（Shattering） + VC 维定义
   │
   ▼  （核心定理：把指数爆炸变成多项式增长！）
[第 3 步] 组合数学巅峰：Sauer-Shelah 引理（VC 维最硬核的纯数学证明）
   │
   ▼  （收官：把组合计数塞回 Hoeffding 不等式！）
[第 4 步] 对称化技巧（Symmetrization / 幽灵样本） ──► 最终得到 VC 维泛化误差界

```

---

### 详细拆解：你需要依次掌握的 4 个模块

#### 模块 1：有限假设空间与一致收敛（Uniform Convergence）

- **为什么需要它**：Hoeffding 不等式只能保证**固定一个**模型 $h$ 时，经验误差 $\hat{R}(h)$ 接近真实误差 $R(h)$。但训练时我们是在整个假设空间 $\mathcal{H}$ 里挑误差最小的那个 $\hat{h}$，因此必须要求 $\mathcal{H}$ 里**所有假设同时收敛**。
- **需要的数学工具**：极其简单，只需要概率论最基础的 **Union Bound（布尔不等式）**：$P(\bigcup_{i=1}^M A_i) \le \sum_{i=1}^M P(A_i)$。
- **你会推导出的结论**：当假设空间大小 $\vert{}\mathcal{H}\vert{} = M$ 有限时，结合 Hoeffding 不等式立刻得到：

$$P\left(\sup_{h \in \mathcal{H}} \vert{}\hat{R}(h) - R(h)\vert{} \ge \epsilon\right) \le 2M \exp(-2n\epsilon^2)$$

- **暴露出的致命问题**：如果 $\mathcal{H}$ 是二维平面上的所有直线（感知机），$M = \infty$，右边直接变成 $+\infty$，不等式彻底失效！这正是引出 VC 维的直接动机。

---

#### 模块 2：核心概念——打散（Shattering）、增长函数与 VC 维

- **核心直觉**：平面上的直线虽然有无穷多条，但如果你在平面上固定 $n$ 个样本点，这些直线能对这 $n$ 个点做出的**二分类结果组合**是有限的（最多 $2^n$ 种）。
- **你需要掌握的 3 个定义**：

1. **对分（Dichotomy）**：假设空间 $\mathcal{H}$ 作用在样本集 $S = \{x_1, \dots, x_n\}$ 上所能产生的所有 $\{0, 1\}^n$ 标签组合。
2. **增长函数（Growth Function）$m_{\mathcal{H}}(n)$**：在所有大小为 $n$ 的样本集中，能产生出的**最大**对分数量。显然 $m_{\mathcal{H}}(n) \le 2^n$。
3. **打散（Shatter）与 VC 维 $d_{VC}$**：如果存在某 $n$ 个点能被 $\mathcal{H}$ 产生出全部 $2^n$ 种组合，就称这 $n$ 个点能被 $\mathcal{H}$ **打散**。**能被打散的最大点数 $n$，就是 $\mathcal{H}$ 的 VC 维**（一旦样本数超过 $d_{VC}$，增长函数 $m_{\mathcal{H}}(n)$ 就再也达不到 $2^n$ 了）。

- **建议亲手算几个例子**：试着用笔记算一下“一维数轴上的区间”、“二维平面上的直线”、“二维平面上的圆”各自的 VC 维是多少（这是理解定义的最佳练习）。

---

#### 模块 3：Sauer-Shelah 引理（组合数学证明）

- **它在证明中的地位**：相当于你刚刚证完的 **Hoeffding 引理**，是整个 VC 维理论中最精妙的纯数学引理。
- **它证明了什么**：一旦样本数 $n > d_{VC}$，增长函数 $m_{\mathcal{H}}(n)$ 就会发生相变——从原本的指数增长 $2^n$，瞬间坍缩为**多项式增长** $O(n^{d_{VC}})$：

$$m_{\mathcal{H}}(n) \le \sum_{i=0}^{d_{VC}} \binom{n}{i} \le \left(\frac{en}{d_{VC}}\right)^{d_{VC}}$$

- **需要的数学工具**：完全不需要高深数学，只需要高中/大学低年级的**数学归纳法**和**组合数恒等式** $\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$。

---

#### 模块 4：对称化技巧（Symmetrization）与最终泛化界

- **为什么不能直接把 $M$ 替换成 $m_{\mathcal{H}}(n)$？**
  你可能会想：既然在 $n$ 个样本上只有 $m_{\mathcal{H}}(n)$ 种有效假设，那直接把模块 1 公式里的 $M$ 换成 $m_{\mathcal{H}}(n)$ 不就行了吗？
  **这里有个巨大的陷阱**：$m_{\mathcal{H}}(n)$ 只能控制**经验误差** $\hat{R}(h)$ 上的分类结果，但**真实误差** $R(h)$ 依赖于整个未知的数据分布（无穷多个潜在样本），无法直接用 $n$ 个样本的对分去替代！
- **需要的神级技巧——幽灵样本（Ghost Sample）**：
  这是 Vapnik 和 Chervonenkis 最天才的构造：

1. 凭空想象另一份独立同分布的“幽灵测试集” $S' = \{x'_1, \dots, x'_n\}$，用 $S'$ 上的误差 $\hat{R}'(h)$ 去替代不可知的真实误差 $R(h)$（这一步叫**对称化引理**，证明过程中只需要用到切比雪夫不等式）。
2. 一旦把 $R(h)$ 替换成了 $\hat{R}'(h)$，整个问题就完全限制在了 $S \cup S'$ 这 **$2n$ 个有限样本**上！此时就可以合法地使用增长函数 $m_{\mathcal{H}}(2n)$ 和 Union Bound 了。
3. 最后再利用交换 $S$ 和 $S'$ 中对应样本的对称性（引入伯努利随机符号 $\sigma_i \in \{-1, +1\}$），直接套用你刚证完的 **Hoeffding 不等式**，最终推导出教科书上的经典 **VC 维泛化误差界**：

$$P\left(\sup_{h \in \mathcal{H}} \vert{}\hat{R}(h) - R(h)\vert{} \ge \epsilon\right) \le 4 m_{\mathcal{H}}(2n) \exp\left(-\frac{n\epsilon^2}{8}\right)$$

---

### 总结：你还需要多少前置知识？

好消息是，**你几乎不需要补充任何新的高深数学分支**。你已经掌握的微积分、基础概率论（期望、独立性、切比雪夫/马尔可夫/Hoeffding 不等式）已经覆盖了 90% 的工具需求。唯一需要热身的是**组合数学中的归纳法技巧**（用于 Sauer-Shelah 引理）。

**推荐的下一步行动**：
不要一上来就啃幽灵样本和对称化。你可以紧接着刚才的笔记，先写一篇 **《有限假设空间的一致收敛 + 增长函数与 VC 维》**，亲手推导几个几何图形（如平面直线、凸多边形）的打散过程，把组合直觉建立起来，然后再攻克 Sauer-Shelah 引理。
