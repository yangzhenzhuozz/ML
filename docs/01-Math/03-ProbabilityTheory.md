# 概率论

## 随机事件与概率

### 样本空间

样本空间指随机试验中，一切可能结果的集合

### 事件

事件指随机试验中符合预期可能结果的集合

### 事件关系与运算

- 包含关系 ($A \subset B$)：事件 $A$ 发生必然导致事件 $B$ 发生。
- 互不相容（互斥）：$A \cap B = \varnothing$（即两个事件不能同时发生，全概率公式的基础）。
- 对立事件（逆事件 $\bar{A}$）：$\bar{A} = \Omega - A$，且满足 $P(A) + P(\bar{A}) = 1$。
- 德·摩根定律（De Morgan's laws）：在处理复杂概率时极常用：
    $$
    \overline{A\cup B}=\bar{A}\cap \bar{B}\quad \text{和}\quad \overline{A\cap B}=\bar{A}\cup \bar{B}
    $$

### 古典概率

$$P(A)=\frac{\text{A中所含样本点的个数} }{\Omega \text{中所含样本点的个数} }$$

如果m表示包含样本点个数，则有

$$P(A)=\frac{m(A)}{m(\Omega)}$$

### 几何概率

几何概率是古典概率的推广，设样本空间Ω和事件A都是一个n维体，占用空间m表示n维体积（一维是长度、二维是面积），且在Ω中每个样本点发生的可能性相等时，有
$$P(A)=\frac{m(A)}{m(\Omega)}$$

### 条件概率

条件概率是指在已知事件A发生的情况下，事件B发生的概率，记为 $P(B|A)$，先举个例子。

**例 1**:

> 现在投掷一个骰子，设事件A为“点数是2的倍数”，事件B为“点数是3的倍数”。现在已知事件A已经发生，求事件B的概率。
> 可以知道事件A为 $\{2,4,6\}$，因为事件A已经发生，则点数必然是 $\{2,4,6\}$ 中的一个，而且只有 $\{6\}$ 是事件B的可选样本，所以有 $P(B|A)=\frac{1}{3}$

例1中，事件A=$\{2,4,6\}$，事件B=$\{3,6\}$，所以 $P(B|A)$ 本质上就是在计算 P(A和B的交集在以A为样本空间的概率)

$$P(B|A)=\frac{m(A \cap B)}{m(A)}$$

如果分子分母同时除以总样本空间的样本点数量，则有

$$P(B|A)=\frac{m(A \cap B)}{m(A)}=\frac{\frac{m(A \cap B)}{m(\Omega)} }{\frac{m(A)}{m(\Omega)} }=\frac{P(AB)}{P(A)}$$

#### 概率的乘法公式

因为有

$$
\begin{aligned}
    P(B|A)=\frac{P(AB)}{P(A)} \\
    P(A|B)=\frac{P(AB)}{P(B)}
\end{aligned}
$$

所以有

$$P(AB)=P(A)P(B|A)=P(B)P(A|B)$$

从几何概率的角度来想，设样本空间的几何体积为1，则 $P(A)$ 表示事件A的几何体积（一个小数），自然不难想出
$$P(B|A)=\frac{P(AB)}{P(A)}$$
其中 $P(AB)$ 表示AB事件交集的几何体积，同时可以得到
$$P(AB)=P(A)-P(A-B)$$
而且从代数的角度思考，$P(B|A)$ 就是 $A \cap B$ 在事件 $A$ 的占比，自然就有 $P(AB)=P(A)P(B|A)$ 了

#### 贝叶斯公式

说起贝叶斯公式，我先吐槽一下国内教材（同济大学出版社和高等教育出版社都有），他们都是把全概率和贝叶斯公式一起讲，彷佛贝叶斯公式必须依赖于全概率公式一样，对我的学习造成了极大干扰。

根据条件概率公式和概率的乘法公式，我们不难得到

$$P(A|B)=\frac{P(AB)}{P(B)}=\frac{P(B|A)P(A)}{P(B)}$$

从几何概率的角度理解，$P(A|B)$ 是计算 $A \cap B$ 在 $B$ 的占比，$P(B|A)$ 是计算 $A \cap B$ 在 $A$ 的占比。
所以贝叶斯公式的灵魂就是：已知两个事件的几何体积，和交集在其中一个事件的占比，计算交集在另外一个事件的占比。

**例 2**

> 假设现在班里面有100个同学，有40人选修了物理，60人选修了数学，有部分同学都不选。其中选数学的同学中同时选修物理的概率有30%，问选物理的同学中选数学的概率是多少？
> 设选数学为事件A，选物理为事件B，根据贝叶斯公式有
>
> $$
> \begin{aligned}
>   P(A|B) &=\frac{P(B|A)P(A)}{P(B)} \\
>          &=\frac{0.3 \times 0.6}{0.4} \\
>          &=0.45
> \end{aligned}
> $$

有时候我们发现贝叶斯公式的分母可能不太好计算，就可以用后面介绍的全概率公式吧把分母算出来。

贝叶斯公式解决了这样一个问题：

- 先验概率：在尚未考虑事件 B 是否发生时，事件 A 的原始概率。
- 似然：在某个分布参数下，事件的发生概率。
    > 比如假设抛硬币正面概率有 $p=0.5$，连续2次正面的概率为 $P(\text{两次正面} \mid {p=0.5})$，和条件概率类似，都是写成 $P(B \mid A)$，但是是完全不同看待角度
    >
    > - 条件概率：已知A发生了，求B发生的概率，通常都是在研究A固定时，不同B的发生概率（B的发生概率）
    > - 似然：已知B发生了，在条件A下的概率，通常研究B确定发生了，以不同的A作为条件时的合理性（似然只衡量不同参数 $A$ 的相对合理性；固定 $B$ 后，让 $A$ 取遍所有可能值并累加对应的似然值 $P(B \mid A)$，总和并不等于 1）
    >   在相同的A、B下，条件概率和似然的数值是一样的，但是他们研究的对象是不同的
- 后验概率：在已知 B 发生后，根据 A 与 B 的关联程度，重新计算 A 发生的概率。

贝叶斯公式告诉我们，事件A的原始概率并不是真实发生概率，后验概率需要通过观测结果和似然进行修正。

### 全概率公式

设有一组事件 $A_1,A_2,\dots,A_n$，如果满足下面两个条件：

1. 事件两两不相容，即任选两个事件 $A_i$ 和 $A_j$，有 $A_i \cap A_j=\varnothing$
2. 所有事件的并集等于样本空间，即 $A_1 \cup A_2 \cup \cdots \cup A_n=\Omega$

则称这组事件是样本空间的一个**完备事件组**

因为

$$B=B \cap \Omega=B \cap (A_1 \cup A_2 \cup \cdots \cup A_n)=B \cap A_1 \cup B \cap A_2 \cup \cdots B \cap A_n$$

且任意的 $B \cap A_i $ 和 $B \cap A_j $ 互不相容，所以有 
$$P(B)=P(A_1B)+P(A_2B)+\cdots +P(A_nB)$$

根据概率乘法公式有
$$P(B)=\sum_{i=1}^n P(A_i)P(B|A_i)$$

当我们发现很难一下子计算事件B的概率，但是可以在不同场景下（这些场景是不相容的）单独得到事件B的概率时，就可以考虑一下全概率公式了。
**例 3**:

> 某公司销售的某款产品由三家工厂 $A_1, A_2, A_3$ 共同生产，其产量分别占总产量的 40%, 35%, 25%。已知各厂产品的合格率分别为 95%, 90%, 98%。现从市场上随机抽取一件该产品，求其是合格品的概率。

> 根据题意知道 $A_1, A_2, A_3$ 是一个完备事件组，则有
>
> $$
> \begin{aligned}
>    P(B)&=P(A_1)P(B|A_1)+P(A_2)P(B|A_2)+P(A_3)P(B|A_3) \\
>        &=0.4 \times 0.95 +0.35 \times 0.9+ 0.25 \times 0.98 \\
>        &=0.94
>    \end{aligned}
> $$

有时候贝叶斯公式的分母很难一下子就看出来，我们可以使用全概率公式来处理，得

$$
\begin{aligned}
P(A_i|B) &=\frac{P(B|A_i)P(A_i)}{P(B)} \\
&= \frac{P(B|A_i)P(A_i)}{\sum\limits_{j=1}^n[P(B|A_j)P(A_j)]}
\end{aligned}
$$

## 随机变量及其分布

### 随机变量

如果在样本空间中的每个样本点都有唯一一个实数X和其对应，我们就把这个映射关系X叫做随机变量。比如从箱子里面取球，球有红、黄、白三种演示，我们就可以这样定一个函数X

$$
X(c)=\begin{cases}
    1 & \text{c是红色}\\
    2 & \text{c是黄色}\\
    50 & \text{c是白色}
\end{cases}
$$

随机变量（函数）通常用大写字母表示，随机变量的值（函数值）通常用小写字母表示

### 累积分布函数（教材中的“分布函数”）

设X是随机变量，x是一个实数，如果有一个函数 $F(x)=P(X \leq x)$，则称该函数为随机变量X的累积分布函数。别被教材名字误导，这个函数就是表示随机变量X在小于等的总概率。

### 连续型随机变量的概率密度函数

如果对于连续型随机变量X，有

$$F(x)=\int_{-\infty}^x f(t) dt$$

则称 $f(x)$ 是随机变量 $X$ 的概率密度函数。为什么这里要这样定义呢，在几何概率中计算概率是

$$P(A)=\frac{\text{事件A的几何体积} }{\text{样本空间的几何体积} }$$

为什么要叫做密度函数？

假设有一个粗细不均匀的铁丝，变量x表示到起点的距离，长度密度（单位长度/质量）函数为 $\rho(x)$。那么我们计算从起点开始，L长度铁丝的质量为

$$m=\int_0^L \rho(t)dt$$

因为现实生活中，速度、密度这些实际值都不可能是完全不变的，但是他们定义的时候，是假设处于完全不变的理想状态，如 $v=\frac{s}{t}$，我们可以用微积分的思想，假设这些量在极小区间内不变（即在极短时间内，路程S和时间t是线性相关的）来进行分析。假设铁丝在位置 $x$ 处的一个极小范围内，有一个长度为 $l$ 的铁丝密度完全不变，这时候这段铁丝的质量 $m=\rho l$，至于速度v，我们可以理解成路程S在时间上面的密度。

回到概率密度函数，假设密度函数在x附近是固定的，就表示在x附近取一小段几何体积作为事件A，事件A的概率=事件A的几何体积 × f(x)，所以这个函数叫做概率密度函数。

### 二项分布

如果一个随机试验，只关注事件A是否发生，即该试验只有 $A$ 和 $\overline A$ 两种试验结果，则称这种试验为 **伯努利试验**，将这个试验独立做n次（即任意两次试验互不影响），每次试验的 $P(A)$ 都是固定的，则称为 **n重伯努利试验**

在某次5重伯努利试验中，设P(A)=p，如果前3次发生事件A，后 2 次发生事件 $\overline{A}$，则这个5重伯努利试验的结果序列为

$$A,A,A,\overline{A},\overline{A}$$

这个结果序列发生的概率为

$$p \times p \times p \times (1-p) \times (1-p)=p^3 \times (1-p)^2$$

如果我们希望结果序列是

$$A,\overline{A},A,A,\overline{A}$$

即第二次发生事件 $\overline{A}$，但是事件A发生的数量还是3个，则这个序列的概率为

$$P=p \times (1-p) \times p \times p \times (1-p)=p^3 \times (1-p)^2$$

不难发现，只要事件A发生的次数是3，不管以哪个结果序列出现，每个结果序列的概率是一样的。如果我们要统计事件A发生2次的概率，只需要把所有发生3次的序列概率相加即可，因为每个序列都是不相容的，得到
$$P(\text{A发生3次})=C_5^3 p^3(1-p)^2$$

对于n重伯努利试验，随机变量X表示事件A发生的次数，有 $P(X=k)=C_n^k p^k(1-p)^{n-k}$，并且$C_n^k p^k(1-p)^{n-k}$ 正好是二项式 $(p+1-p)^n$ 的展开式中出现 $p^k$ 的那一项，所以叫做二项分布。

随机变量X服从参数为n,p的二项分布记为 $X \sim B(n,p)$

### 泊松分布

在伯努利试验中，我们设想的是事件A在每次发生的概率是一个定值 $P(A)=p$，那么在n重伯努利试验中，事件A的发生次数期望就是np，随着试验次数变化，A的发生次数也跟着线性变化。如果现在有另外一种试验，当你做了很多次的时候，A发生次数的期望是一个定值，但是每次试验的概率是相等的。可以想象有一个系统在宏观调控概率，在你做完试验之后再对所有试验加一个修正参数，动态调整事件A的发生概率p，使得次数期望为定值λ。如果从二项分布的角度考虑有

$$
P(X=k)=C_n^k p^k (1-p)^{n-k}
$$

因为有宏观系统在调整概率p使得次数期望为定值，则设次数期望 $np=\lambda$，当 $n \to \infty$ 时，有

$$
\begin{aligned}
    & \lim_{n \to \infty}P(X=k) \\
    = & \lim_{n \to \infty}C_n^k p^k (1-p)^{n-k} \\
    = & \lim_{n \to \infty}\frac{n \times (n-1) \times \cdots \times (n-k+1)}{k!}(\frac{\lambda}{n})^k (1-\frac{\lambda}{n})^{n-k} \\
    = & \lim_{n \to \infty}\frac{\lambda ^k}{k!}\frac{n \times (n-1) \times \cdots \times (n-k+1)}{n^k}(1-\frac{\lambda}{n})^n(1-\frac{\lambda}{n})^{-k} \\
\end{aligned}
$$

因为

$$
\begin{aligned}
    \lim_{n \to \infty} & = \frac{n \times (n-1) \times \cdots \times (n-k+1)}{n^k}=1 \\
    \lim_{n \to \infty} & = (1-\frac{\lambda}{n})^n=e^{-\lambda} \\
    \lim_{n \to \infty} & = (1-\frac{\lambda}{n})^{-k}=1
\end{aligned}
$$

所以有

$$\lim_{n \to \infty}P(X=k)=\frac{\lambda ^k}{k!} e^{-\lambda} $$

这种分布就是泊松分布。当n很大，p很小的时候，系统宏观调控的时候是线性调控的，这时候调控对p的影响就很小，所以这种场景下可以用泊松分布来近似二项分布。

随机变量 $X$ 服从 $np=\lambda$ 的泊松分布记为 $X \sim P(\lambda)$

### 高斯分布

我们现在在用尺子测量一个物体的长度，因为观察角度、0点偏移等各种原因，现在测量结果是 $\set{x_1,x_2,\dots,x_n}$，设真实长度是θ，则测量误差为 $\set{\theta - x_1,\theta - x_2,\dots,\theta - x_n}$，因为我们每次测量的时候，不同误差值概率是不同的（误差肯定是越靠近0概率越高，比如用一个刻度为毫米的尺子去测量10cm长的物体，误差2cm肯定比误差0.5cm的情况小得多），设误差的概率密度函数为 $p=f(\delta)$，那么我们就记这次测量数据的概率为

$$L(\theta)=f(x_1-\theta)f(x_2-\theta)\cdots f(x_n-\theta)$$

P是我们取得这次测量数据的概率密度，我们应该假设有 $\theta$ 和函数 $f$ 值使得我们取得这组数据的概率尽量大，因为我们取得这组数据的概率越大就越有代表性。为了方便计算，我们使用一个数学技巧，对函数 $L$ 对数，把乘法变成加法，即

$$\ln L=\ln f(x_1-\theta)+\ln f(x_2-\theta)+\cdots+\ln f(x_n-\theta)$$

因为对数函数也是单调递增的，即当 $t$ 取得最大值的时候，$\ln t$ 也取得最大值，对函数 $\ln L$ 求导，得到

$$(\ln L)'=\frac{f'(x_1-\theta)}{f(x_1-\theta)}+\frac{f'(x_2-\theta)}{f(x_2-\theta)}+\cdots+\frac{f'(x_n-\theta)}{f(x_n-\theta)}$$

要找出最大值，我们首先想到的就是导数为0的点可能是一个最大值点，即至少应该有

$$\sum_{i=1}^n \frac{f'(x_i-\theta)}{f(x_i-\theta)}=0$$

并且我们做一个假设：测量数据的平均值 $\overline{x}$ 就是我们想要的 $\theta$ 值。这时候约束就变成了

1. $\sum\limits_{i=0}^n (x_i-\overline{x})=0$ (以算术平均数为基准，误差的累积为0)
2. $\sum\limits_{i=1}^n \frac{f'(x_i-\overline{x})}{f(x_i-\overline{x})}=0$

为了方便书写，令 $\epsilon_i=x_i-\overline{x}$，$g(\epsilon)=\ln f(\epsilon)$，上述的两个约束就变成了

1. $\sum\limits_{i=0}^n \epsilon_i=0$
2. $\sum\limits_{i=0}^n g'(\epsilon_i)=0$

根据上述两个约束，我们可以推导出 $g'$的重要性质：

- 假设测量了2个值，则得到2个误差，则有:
    1. $a+b=0 \implies a=-b$
    2. $g'(a)+g'(b)=0 \implies g'(a)=-g'(-a) \implies \text{g'为奇函数}$

- 假设测量了3个值，则得到3个误差，因为误差之和为0，则有:
    1. $a+b+c=0 \implies a+b=-c$
    2. $g'(a)+g'(b)=-g'(c)=-g'(-(a+b))=g'(a+b)$

如果我们再假设g'是连续函数，根据 $g'(a)+g'(b)=g'(a+b)$ 可以得到 $g'(ax)=ag'(x)$，所以有 $g'(x)=C_1x$ （过原点的一条直线）。
所以有 $g(x)=\frac{C_1}{2}x^2+C_2$，代回 $g(x)=\ln f(x)$，得到
$$f(x)=e^{C_2}e^{C_1x^2}$$

概率密度函数的无穷积分为1，即$\int_{-\infty}^\infty e^{C_2}e^{C_1x^2} dx =1$，$\int_{-\infty}^\infty e ^{-x^2}dx$ 这个积分是著名的高斯积分（不要试图在一维代数计算，可以用二维的极坐标来计算），当 $x^2$ 的系数小于0时，公式如下：

$$\int_{-\infty}^\infty e^{-kx^2} dx=\sqrt {\frac{\pi}{k} } \qquad \text{(k>0)}$$

为了书写方便，我们把 $f(x)$ 写成

$$f(x)=e^{C_2}e^{-C_1x^2}$$

因为概率密度的无穷积分为1，我们可以计算出 $C_1$、$C_2$ 的关系

$$
\begin{aligned}
    1 &=\int_{-\infty}^\infty e^{C_2}e^{-C_1x^2} \\
      &=e^{C_2}\sqrt{\frac{\pi}{C_1}}
\end{aligned}
$$

得到

$C_2=-\frac{1}{2}\ln \frac{\pi}{C_1}$

这时候我们代入原式得到

$$
\begin{aligned}
    f(x)&=e^{C_2}e^{-C_1x^2}\\
        &=\frac{1}{\sqrt \frac{\pi}{C_1}}e^{-C_1x^2} \\
        &=\sqrt \frac{C_1}{\pi}e^{-C_1x^2}
\end{aligned}
$$

这就是正态分布的概率密度函数。并且我们前面的假设：测量数据的平均值 $\overline{x}$ 就是我们想要的 $\theta$ 值说明，在以平均值为最优的情况下的概率分布就是高斯分布。一般的，我们对上面函数进行转换处理，使用

$$f(x)=\frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{(x-\mu)^2}{2\sigma^2} }$$

表示 $X\sim N(\mu,\sigma^2)$ ，其中 $\mu$ （均值）影响概率密度函数的中心，$\sigma$ （标准差）影响概率密度函数的胖瘦

## 多维随机变量

### 二维随机变量

如果样本空间中的每一个样本点 $\omega$ 都有一对随机变量 $(X(\omega),Y(\omega))$ 与之对应，那么就把 $(X,Y)$ 称为二维随机变量。

### 二维概率密度函数

和一维概率密度函数一样，如果有
$$P(X \le x,Y \le y)=\int_{-\infty}^x \int_{-\infty}^y f(u,v)dudv$$

则称 $f(x,y)$ 为二维随机变量 $(X,Y)$ 的概率密度函数

### 边缘密度函数

设X,Y是二维随机变量，则

$$f_X(x)=\int_{-\infty}^\infty f(x,y)dy$$

称为边缘概率密度函数，就是完全把y的影响消除，只考虑x的影响。

$$P(a \le X \le b)=\int_{a}^b \int_{-\infty}^\infty f(x,y)dydx$$

为随机变量X落入区间 $[a,b]$ 的概率

### 条件概率密度

$$f_{X|Y}(x|y)=\frac{f(x,y)}{f_Y(y)}$$

称为在给定 $\{Y=y\}$ 的条件下，X的条件密度

## 事件和随机变量非常容易弄混淆的点

先强调几个概念：

- 独立事件：两个事件互不干扰，A发生了不影响B
- 不相容事件：如果发生了事件A就绝对不可能发生事件B，则称为不相容事件
    - tip：两个独立事件如果概率大于0，就不可能是不相容事件。比如选两个球，分别记为事件A、B，只要发生了事件A，肯定不能再发生事件B，但是这时候事件AB就不再是独立事件，因为事件A会影响到事件B。
- 独立随机变量：两个随机变量各自取值

事件角度：

1. $P(AB)=P(A)-P(A-B)$ 对于任意情况都生效
2. $P(AB)=P(A) \times P(B)$ 只有对两个独立事件才正确

随机变量角度：

1. $P(XY)=P(X) \times P(Y)$ 只有X和Y两个随机变量是相互独立的才生效
2. 二维随机变量中，两个变量独立则相关系数为0，但是不能通过相关系数为0推导出相互独立

所以在条件概率公式下：

$$
P(A|B)=\frac{P(AB)}{P(B)}
$$

永远生效，但是能不能把 $P(AB)$ 变成 $P(A) \times P(B)$ 必须看他们是否独立。对应的在二维随机变量中

$$
P(X|Y)=\frac{P(X,Y)}{P(Y)}
$$

也是在任何情况下都正确，但是只有 X,Y 是两个独立随机变量时（独立变量相关系数为0，但是不能反推），$P(X,Y)=P(X)P(Y)$ 才正确

## 随机变量的数字特征

### 期望

对于离散型随机变量，如果 $\sum\limits_{i=0}^\infty xp_i$ 绝对收敛，则把
$$E(X)=\sum_{i=0}^\infty xp_i$$
叫做离散型随机变量的期望。而对于连续型随机变量，$f(x)$ 为其概率密度函数，如果 $\int_{-\infty}^\infty xf(x)dx$ 绝对收敛，则把
$$E(x)=\int_{-\infty}^\infty xf(x)dx$$
叫做连续型随机变量的期望。如果继续用铁丝的密度函数类比，期望就是这根铁丝的重心坐标。期望的数学性质：

1. 如果c为常数，则 $E(c)=c$
2. 设X为随机变量，k、c为常数，则 $E(kX+c)=kE(X)+c$
3. 设X、Y为任意随机变量（不管是否相关），则 $E(X+Y)=E(X)+E(Y)$
4. 设X、Y为独立的随机变量（必须完全独立），则 $E(XY)=E(X)E(Y)$

### 方差和标准差

对于随机变量X，我们把

$$D(X)=E\{[X-E(x)]^2\}$$

叫做方差（如果存在），方差的算术平方根

$$\sigma=\sqrt{D}$$

叫做标准差，方差和标准差是衡量和期望偏离程度的指标。

离散型随机变量的方差
$$D(X)=\sum_{i=0}^\infty (x_i-\sum_{j=0}^\infty x_jp_j)^2p_i$$

连续型随机变量的方差

$$D(x)=\int_{-\infty}^\infty(x-\int_{-\infty}^\infty tf(t)dt)^2f(x)dx$$

方差的数学性质：

1. $D(X)=0$ 的充要条件是 $P(X=c)=1$，即X服从参数为c的退化分布。
2. $D(kX+c)=k^2D(X)$，其中k、c为常数。
3. $D(X \pm Y)=D(X)+D(Y) \pm 2E\{[X-E(X)][Y-E(Y)]\}$
    1. 如果XY是相互独立的随机变量，因为 $E{[X-E(X)][Y-E(Y)]}=[E(X)-E(X)][E(Y)-E(Y)]=0$ （只有相互独立的随机变量期望才能拆分相乘）。则有 $D(X \pm Y)=D(X)+D(Y)$

### 标准化

很多时候，我们需要研究随机变量的分布形状，但并不关心它的位置（期望）和变化幅度（标准差）。这时可以通过平移和缩放，把它变换成期望为 $0$、标准差为 $1$ 的变量，便于统一研究，这个过程就叫标准化。

设随机变量 $X$ 的期望为 $E(X)$，标准差为 $\sigma = \sqrt{D(X)}$（且 $\sigma > 0$），我们构造标准化后的新变量 $Y$：

1. 平移（让期望为 0）：先减去期望，得到 $X - E(X)$
2. 缩放（让标准差为 1）：再除以 $X$ 的标准差 $\sigma$，得到最终的标准化变量：
   $$Y=\frac{X-E(X)}{\sigma }$$

此时随机变量 $Y$ 的期望为：

$$
E(Y)=E\left[\frac{X-E(X)}{\sigma}\right]=\frac{E(X)-E(X)}{\sigma}=0
$$

方差为：

$$
\begin{aligned}
    D(Y) &= D \left(\frac{X-E(X)}{\sigma}\right)=\frac{D(X-E(X))}{\sigma^2} \\
         &= \frac{D(X)+D[E(X)]-2E \{  [X-E(X)] \big[ E(X)-E[E(X)] \big] \}  }{\sigma^2} \\
         &= \frac{D(X)}{\sigma^2} \\
         &= 1
\end{aligned}
$$

所以标准差也是1。随机变量 $Y$ 就变成了期望为 $0$、标准差为 $1$ 的标准变量，且保留了原变量 $X$ 的分布形状。

### 协方差

设(X、Y)是二维随机变量，则把 $\operatorname{cov}(X,Y)= E\{[X-E(X)][Y-E(Y)]\}$ 叫做两个变量的协方差（如果存在），协方差是衡量两个变量同时偏离自己期望的指标。因为

$$
\begin{aligned}
     & E\{[X-E(X)][Y-E(Y)]\} \\
    =& E\{XY-XE(Y)-YE(X)+E(X)E(Y)\} \\
    =& E(XY)-E(X)E(Y)-E(Y)E(X)+E(X)E(Y) \\
    =& E(XY)-E(X)E(Y)
\end{aligned}
$$

所以 $\operatorname{cov}(X,Y)=E(XY)-E(X)E(Y)$ 是协方差的快速计算方法。协方差的一些数学性质：

设X、Y、$X_1$ 与 $X_2$ 为任意的随机变量，c、k和l为常数，则有：

1. $\operatorname{cov}(X,c)=0$
2. $\operatorname{cov}(X,Y)=\operatorname{cov}(Y,X)$
3. $\operatorname{cov}(kX,lY)=kl\operatorname{cov}(X,Y)$
4. $\operatorname{cov}(X_1+X_2,Y)=\operatorname{cov}(X_1,Y)+\operatorname{cov}(X_2,Y)$

### 相关系数

我们在计算协方差的时候，如果选择了不同的单位，比如身高-体重，用米和千克或者厘米和克，协方差会差十万倍。可以将随机变量标准化之后再计算协方差，令 $X^*=\frac{X-E(X)}{\sqrt{D(X)}}$、$Y^*=\frac{Y-E(Y)}{\sqrt{D(Y)}}$，然后再计算 $\operatorname{cov}(X^*,Y^*)$，得到的就是相关系数，也叫做标准化协方差。

$$
\begin{aligned}
    \operatorname{cov}(X^*,Y^*) &= \operatorname{cov}(\frac{X-E(X)}{\sqrt{D(X)}},\frac{Y-E(Y)}{\sqrt{D(Y)}})\\
                                &= E(\frac{X-E(X)}{\sqrt{D(X)}}\frac{Y-E(Y)}{\sqrt{D(Y)}})-E(\frac{X-E(X)}{\sqrt{D(X)}})E(\frac{Y-E(Y)}{\sqrt{D(Y)}})
\end{aligned}
$$

因为

$$
\begin{aligned}
    E(\frac{X-E(X)}{\sqrt{D(X)} })=\frac{E(X)-E(X)}{\sqrt{D(X)} }=0 \\
    E(\frac{Y-E(Y)}{\sqrt{D(Y)} })=\frac{E(Y)-E(Y)}{\sqrt{D(Y)} }=0
\end{aligned}
$$

所以

$$\rho(X,Y)=\operatorname{cov}(X^*,Y^*)=\frac{\operatorname{cov}(X,Y)}{\sqrt{D(X)D(Y)} }$$

相关系数的数学性质：

1. $|\rho_{xy}|=1$ 时，说明X、Y完全线性相关，有 $P(Y=aX+b)=1$，就是对X的每一个样本点，在Y中都有y=ax+b对应的样本点。
2. X、Y不相关时，$|\rho_{xy}|=0$，但是不能由 $|\rho_{xy}|=0$ 推导出X、Y线性无关。
3. $0<\rho_{xy}<1$ 时，表示Y随着X增大的总体增大趋势（存在部分样本随X增大而减小）
4. $-1<\rho_{xy}<0$ 时，表示Y随着X增大的总体减小趋势（存在部分样本随X增大而增大）

### k阶矩

设X、Y是随机变量，k、l是常数，则成称

1. $E(X^k)$ 是随机变量X的k阶原点矩
2. $E[(X-E(X)]^k)$ 是随机变量X的k阶中心距
3. $E(X^k Y^l)$ 是随机变量X、Y的 $(k,l)$ 阶联合原点矩
4. $E\{[X-E(x)]^k[Y-E(Y)]^l\}$ 是随机变量X、Y的 $(k,l)$ 阶联合中心矩

通过矩的定义可以发现这个性质：

| 阶数 | 原点距       | k阶中心矩      |
| ---- | ------------ | -------------- |
| 1    | 期望         | 恒等于0        |
| 2    | 均方值       | 方差           |
| 3    | 较少单独命名 | 标准化后是偏度 |
| 4    | 较少单独命名 | 标准化后是峰度 |

这些性质在后面的参数估计中会用到

## 大数定理与中心极限定理

### 概率不等式（收敛性推导的基础）

在推导大数定理前，需要两个衡量“偏差概率上限”的重要数学工具：

1. 马尔可夫不等式：
   对于非负随机变量 $X \ge 0$ 和任意 $a > 0$：
   $$P(X \ge a) \le \frac{E(X)}{a}$$
   证：

    > 因为随机变量非负数，所以有 $E(X)=\int_0^\infty x f(x)dx$
    > 我们在x=a处切一下，得到 $E(X)=\int_0^a x f(x)dx+\int_a^\infty x f(x)dx$
    > 因为 $\int_0^a x f(x)dx>0$，$\int_a^\infty x f(x)dx>\int_a^\infty a f(x)dx$（在这个积分区间，x都是大于a）
    > 所以有 $E(X) \ge \int_a^\infty a f(x)dx$
    > 而 $P(X\ge a)=\int_a^\infty f(x)dx$
    > 所以 $aP(X\ge a)=a\int_a^\infty f(x)dx=\int_a^\infty af(x)dx$
    > 即 $aP(X\ge a)\le E(X)$
    > 得到 $P(X \ge a) \le \frac{E(X)}{a}$

    _直觉_：若平均考分是 60 分，考到 120 分以上的人不可能超过 $60/120 = 50\%$。

2. 切比雪夫不等式：
   有时候我们想研究随机变量偏离期望的概率，即 $P(|X-\mu| \ge \epsilon )$，这时候应该怎么算呢？
   因为 $|X-\mu| \ge 0$，$\epsilon \ge 0$
   所以 $|X-\mu| \ge \epsilon$ 和 $(X-\mu)^2\ge \epsilon ^ 2$ 完全等价
   即 $P(|X-\mu| \ge \epsilon )=P((X-\mu)^2 \ge \epsilon^2 )$
   这时候就变成了一个马尔可夫不等式，得到
   $$P((X-\mu)^2 \ge \epsilon^2 )\le \frac{E(X-\mu)^2}{\epsilon^2}$$
   右边分子就是方差 $D(X)$，所以得到
   $$P(|X-\mu| \ge \epsilon )\le \frac{D(X)}{\epsilon^2}$$
   _直觉_：随机变量偏离其期望超过 $\varepsilon$ 的概率，受制于方差的大小。方差越小，偏离大偏差的可能性就越低。

### 依概率收敛

类似于数列的极限，对于任意随机变量 $X_i$ 和任意 $\epsilon>0$，如果有

$$\lim_{n \to \infty}P(|X_n-c| < \epsilon)=1$$

则称随机变量 $X_i$ 依概率收敛于c.

需要注意的是，我们不管 $X_i$ 到底是什么，每个 $X_i$ 可以是完全不同的试验对象、样本空间，只要这个随机变量序列满足上面的定义，就可以说随机变量序列依概率收敛于某个常数。比如下面的序列：

1. $X_1$ 是抛一百次硬币中，正面向上的次数，$X_2$ 是掷十次骰子的点数，从 $X_3$ 开始，每个 $X_n=c$，我们也可以说这组随机变量序列依概率收敛于c
2. $X_{1,3,5 \cdots }$ 是第n次掷骰子的点数，$X_{2,4,6 \cdots }$ 是抛n次硬币的正面次数，这也是一个随机事件序列。因为掷骰子的点数机会均等不收敛， 且硬币正面次数随着 $n$ 增大也不收敛，所以这个序列不会依概率收敛。

通过这两个序列的例子，可以发现概率论能把不同的事件统一起来（需要统一样本空间和概率测度），并且在后面介绍的大数定理中发力。

### 统一样本空间

假设我们有两种完全不同的物理模型抛硬币和掷骰子，$\Omega_{\text{硬币}}=\set{\text{正},\text{反}}$，$\Omega_\text{骰子}=\set{1,2,\dots,6}$，我们把两个样本空间进行笛卡尔积得到 $\Omega=\set{\text{(正,1)},\text{(反,1)},\dots,\text{(正,6)},\text{(反,6)}}$，称为统一样本空间

### 统一概率测度

为了更具体说明，我们假设硬币正面概率为90%，反面概率为10%，那么事件 $A=\set{(\text{正},1)}$ 的发生概率 $P(A)=\frac{9}{10}\times\frac{1}{6}=\frac{3}{20}$，如果事件B只关注正面，那就是 $B=\set{(\text{正},1),(\text{正},2),\dots,(\text{正},6)}=\set{\text{正}} \cap \set{1,2,\dots,6}$，$P(B)=P(\text{正})=0.9$，这就是概率测度

看起来是不是引入一个好像没什么用的概念。假设没有引入统一测度，我们在计算 $X_1+X_2$ 的时候，根据随机变量的定义我们知道随机变量是一个实数，那这两实数相加之后表示什么呢，为什么两个表达内容完全不同的随机变量可以相加。在有统一样本空间和测度之后，我们知道 $X_1$、$X_2$ 其实是在同一个样本空间中对不同事件的转换，所以他们才能相加。

---

### 大数定理

#### 切比雪夫大数定理

设 $X_1, X_2, \dots, X_n$ 序列是两两不相关的随机变量，若存在常数c满足 $D(X_i) \le c \lt \infty$，简单来说就是 $c\ge \max\{D(X_i)\}$，对于任意 $\epsilon>0$，都有
$$\lim_{n \to \infty}P(|\frac{1}{n}\sum_{i=1}^n X_i-\frac{1}{n}\sum_{i=1}^n E(X_i)|<\epsilon)=1$$

证：

> 设
> $$Y_n=\frac{X_1+X_2+X_3+\cdots+X_n}{n}$$
> tips: 这里我曾经吃过亏，大数定理研究是的平均值，而我当时是设 $Y_n=X_1+X_2+X_3+\cdots+X_n$，变成研究随机变量的和，一直证不出来。
>
> 根据切比雪夫不等式
>
> $$
> P(|X-\mu|\ge \epsilon) \le \frac{D(X)}{\epsilon^2}
> $$
>
> 因为是两两不相关的随机变量，所以有
>
> $$
> \begin{aligned}
>   Y_n &=  \frac{1}{n}\sum_{i=1}^n X_i \\
>  \mu &=E(\frac{1}{n}\sum_{i=1}^n X_i)=\frac{1}{n}\sum_{i=1}^n E(X_i) \\
>  D(Y_n) &=D(\frac{1}{n}\sum_{i=1}^n X_i)=\frac{1}{n^2}\sum_{i=1}^n D(X_i)
> \end{aligned}
> $$
>
> 设 $D(X_i) \le c\lt \infty$ （无限序列不一定能取到max，比如一个无限逼近1的数列，上确界是1，但是永远不等于1）
>
> 根据切比雪夫不等式
>
> $$
> P(|Y_n-\mu|\ge \epsilon) \le \frac{D(Y_n)}{\epsilon^2}
> $$
>
> 我们把 $Y_n$ 代入切比雪夫不等式中有
>
> $$
> P(|\frac{1}{n}\sum_{i=1}^n X_i- \frac{1}{n}\sum_{i=1}^n E(X_i)|\ge \epsilon) \le \frac{\sum\limits_{i=1}^n D(X_i)}{n^2\epsilon^2} \le \frac{nc}{n^2\epsilon^2}
> $$
>
> 因为
>
> $$
> \lim_{n \to \infty} \frac{nc}{n^2\epsilon^2}=\lim_{n \to \infty} \frac{c}{n\epsilon^2}=0
> $$
>
> 因为 $0 \le p \le 1$，由夹逼定理得
>
> $$
> \lim_{n \to \infty}P(|\frac{1}{n}\sum_{i=1}^n X_i- \frac{1}{n}\sum_{i=1}^n E(X_i)|\ge \epsilon) = 0
> $$
>
> 我们取反事件则有
>
> $$
> \lim_{n \to \infty}P(|\frac{1}{n}\sum_{i=1}^n X_i- \frac{1}{n}\sum_{i=1}^n E(X_i)| \lt \epsilon) = 1
> $$
>
> 绝对值中第一项是均值，第二项是期望。
> 证毕

切比雪夫大数定理说明只要随机变量方差有上界，当变量足够多时，算术平均值依概率收敛于期望。只要随机变量之间两两不相关就能使用切比雪夫大数定理（如果有任意两个随机变量相关，那么 $D(X+Y)=D(X)+D(Y)+2E(X-E(X))$ 中的 $2\operatorname{cov}(X,Y)$ 就消不掉）

#### 伯努利大数定理

在 $n$ 重伯努利试验中，设事件 $A$ 的概率为 $p$，任意 $\epsilon >0$，则有

$$\lim_{n \to \infty}P(|\frac{1}{n}\sum_{i=1}^n X_i-p|<\epsilon)=1$$

在n重伯努利试验中，$E(X_i)=p$，代入切比雪夫大数定理中即可得到

### 中心极限定理（Central Limit Theorem, CLT）

大数定理说明了 $\bar{X}_n \to \mu$ 的极限趋势，而中心极限定理则回答了：**在收敛的过程中，样本均值的误差服从什么分布？**

#### （经典中心极限定理）列维-林德伯格定理

设 $X_1, X_2, \dots, X_n$ 独立同分布，期望为 $\mu$，方差为 $\sigma^2 > 0$。当 $n$ 足够大时，和变量 $\sum_{i=1}^n X_i$ 的标准化结果收敛到标准正态分布：
$$\lim_{n \to \infty}\left(\frac{\sum\limits_{i=1}^n X_i-n\mu}{\sqrt{n}\sigma}\right) \le \Phi(x)$$

独立是指各个随机变量之间互不影响。同分布则指这些随机变量遵循完全相同的概率规律（期望、方差自然一致）。中心极限定理证明较复杂，涉及特征函数等工具，此处略过。

在更一般的林德伯格-费勒定理中，即使随机变量**不同分布**，只要每个变量对总和的影响是微不足道的（满足林德伯格条件），标准化后依然收敛到标准正态分布。这说明只要足够多的微小随机因素叠加，宏观上必然呈现出高斯分布。

---

## 参数估计

已知总体分布的形式（如高斯分布 $N(\mu, \sigma^2)$、伯努利分布 $B(1, p)$），但其中参数 $\theta$ 未知，需要通过样本数据 $x_1, x_2, \dots, x_n$ 推算 $\theta$。

### 矩估计法

矩估计的核心思想是：用样本的原点矩替换总体原点矩。设总体X的k阶原点矩为 $\mu_k=E(X^k)$，参数为 $\theta=\varphi(\mu_1,\mu_2,\dots,\mu_m)$，样本的k阶原点矩为 $A_k=\frac{1}{n}\sum\limits_{i=1}^n X_i^k$ （大数定理，期望依概率收敛于算术平均值），则 $\theta$ 的估计量 $\hat{\theta}=\varphi(A_1,A_2,\dots,A_m)$

**例 4**：

> 设现在有样本 $(X_1,X_2,\dots,X_n)$ 是取自总体X的一个样本，求下面两种情况下的矩估计量.
>
> 1. $X\sim B(1,p)$
> 2. $X \sim N(\mu,\sigma^2)$
>
> 解：
>
> 1. 因为伯努利分布 $B(1,p)$ 满足 $E(X)=p$，样本的一阶原点矩为 $\bar X=\frac{1}{n}\sum\limits_{i=1}^nX_i$，总体X只有一个参数p，用样本一阶原点矩代入得p的矩估计量为 $\hat p= \bar X$
> 2. 高斯分布的一阶原点矩为 $\mu$，二阶原点矩为 $\sigma^2+\mu^2$，所以我们只需要分别计算样本的一二阶原点矩即可得到总体X的两个参数矩估计量。
>    $\hat \mu=\bar X$
>    $\hat \sigma=\sqrt{\overline{X^2}-{\bar X}^2}$ （因为 $\sigma$ 应该取大于0的值）

---

### 极大似然估计法（MLE）

假设总体X的分布可取多种参数 $(\theta_1,\theta_2,\dots,\theta_n)$，那么应该选择让现有样本出现概率（似然度）最大的参数。

**例 5**

> 假设现在箱子中有100个球，只有黑白两种颜色，并且有99个同色球，1个另外颜色的球。现在我们从箱子里面随机取两次球（放回再取）都是白球。问箱子中哪种颜色的球只有一个？
>
> 解：
> 设箱子中白色球的比例为p，则p有两种可能，即 $p=0.01$ 或者 $p=0.99$，我们分别讨论：
>
> 1. p=0.01的情况下，两次取白球的概率为 $P(\text{两次百球})=0.01 \times 0.01 =0.0001$
> 2. p=0.99的情况下，两次取白球的概率为 $P(\text{两次百球})=0.99 \times 0.99 =0.9801$
>
> 说明在 $p=0.99$ （只有一个黑球）的情况下，两次都取白球的概率更大，即 $\hat p=0.99$

**例 6**

> 假设生产的产品有合格不合格两种品质，我们可以用一个随机变量X表示其品质，
>
> $$
> X=\begin{cases}
>  0,&\text{不合格} \\
>  1,&\text{合格}
> \end{cases}
> $$
>
> 很明显X服从参数为p的0-1分布，假设现在放回抽样得到一组样本观测值为 $(x_1,x_2,\dots,x_n)$，则这批样本的发生概率为
> $$P(X_1=x_1,\dots,X_n=x_n;p)=\prod_{i-1}^n p^{x_i}(1-p)^{1-x_i}=p^{\sum\limits_{i=1}^n {x_i} } (1-p)^{n-\sum\limits_{i=1}^n x_i}$$
> 因为 $x_i$ 只能取 0、1，设1的概率为p，则 $P(X=v)=p^v(1-p)^{1-v}$ ，即通过指数取0、1控制该项选p还是(1-p)
> 我们令
> $$L(p)=p^{\sum\limits_{i=1}^n {x_i} } (1-p)^{n-\sum\limits_{i=1}^n x_i}$$
> 称函数 $L(p)$ 是p的似然函数。
> 这时候如果我们要取最大值，应该尝试找驻点（导数为0的点），为了方便求导，我们可以在等式两边取对数简化计算，即
> $$\ln L=(\sum_{i=0}^nx_i) \ln p + (n-\sum_{i=0}^nx_i) \ln (1-p)$$
> 因为 $\sum\limits_{i=0}^nx_i=n\bar x$，所以上式可写为
> $$\ln L=n\bar x\ln p + n(1-\bar x) \ln (1-p)$$
> 因为对数函数也是单调递增的，所以对 $\ln L$ 的最大值也是 $L$ 的最大值，我们对等号两边求导得
> $$\frac{d\ln L}{dp}=\frac{n\bar x}{p}-\frac{n(1-\bar x)}{1-p}=0$$
> 上面方程的解为：
> $$p=\bar x$$
> 因为在 $p=\bar x$ 是方程唯一一阶导为0的点，且二阶导严格小于0，所以 $p=\bar x$ 处是这个函数最大值。

一般的，对于样本 $x_1,x_2,\dots,x_n$，我们通过如下步骤求解最大似然估计量：

1. 构造似然函数：
    - 离散型：$L(\theta)=\prod_{i=1}^n P(X=x_i;\theta)$
    - 连续型：$L(\theta)=\prod_{i=1}^n f(x_i;\theta)$

2. 将似然函数取对数，把连乘变称连加，方便求导
   $$\ln L(\theta)=\sum_{i=1}^n\ln f(x_i;\theta)$$
3. 求导并解出导数为0的 $\hat \theta$ 值。_对于指数族分布（正态、伯努利、泊松等），对数似然函数为严格凹函数，驻点唯一即为全局极大值点。_
   $$\frac{d\ln L}{d\theta}=0$$

**例 6**

> 设总体X服从正态分布 $X\sim N(\mu,\sigma^2)$，现在观测到一组样本为 $(x_1,x_2,\dots,x_n)$，使用最大似然计算 $\hat \mu$ 和 $\hat \sigma$
>
> 解：
>
> 列出似然函数
>
> $$
> L(\mu,\sigma)=\prod_{i=1}^n \frac{1}{\sqrt{2\pi} \sigma}e ^{-\frac{(x_i-\mu)^2}{2\sigma^2} }
> $$
>
> 取对数得
> $$\ln L(\mu,\sigma)=\sum_{i=1}^n \ln [\frac{1}{\sqrt{2\pi} \sigma}e ^{-\frac{(x_i-\mu)^2}{2\sigma^2} }]$$
>
> 化简
>
> $$
> \begin{aligned}
>       \ln L(\mu,\sigma) &=\sum_{i=1}^n \left\{ \ln \frac{1}{\sqrt{2\pi} \sigma}+\ln \left[e^{-\frac{(x_i-\mu)^2}{2\sigma^2} }\right]\right\}\\
>         &=\sum_{i=1}^n \left[ \ln \frac{1}{\sqrt{2\pi} \sigma}- \frac{(x_i-\mu)^2}{2\sigma^2} \right] \\
>         &=-n \ln (\sqrt{2\pi}\sigma)-\frac{1}{2\sigma^2} \sum_{i=1}^n(x_i-\mu)^2 \\
>         &=-n \ln (\sqrt{2\pi}) -n \ln \sigma -\frac{1}{2\sigma^2} \sum_{i=1}^n(x_i-\mu)^2
> \end{aligned}
> $$
>
> 求导
>
> $$
> \begin{aligned}
>  \frac{\partial \ln L}{\partial \mu} &=0-0-\frac{1}{2\sigma^2} \sum_{i=1}^n[2(x_i-\mu)(-1)] \\
>        &= \frac{1}{\sigma^2}\sum_{i=1}^n(x_i-\mu) \\
>        &= \frac{1}{\sigma^2}\sum_{i=1}^nx_i-\frac{1}{\sigma^2}\sum_{i=1}^n\mu\\
>        &= \frac{n\bar x}{\sigma^2}-\frac{n\mu}{\sigma^2}
> \end{aligned}
> $$
>
> 令导数为0，解方程
> $$\frac{n\bar x}{\sigma^2}-\frac{n\mu}{\sigma^2}=0$$
> 得到 $\hat \mu=\bar x$
>
> 接下来对 $\sigma$ 求导
>
> $$\frac{\partial \ln L}{\partial \sigma}=0-\frac{n}{\sigma}+\frac{1}{\sigma^3}\sum\limits_{i=1}^n(x_i-\mu)^2$$
>
> 令导数为0，解方程
>
> $$
> \begin{aligned}
>   \frac{1}{\sigma^3}\sum\limits_{i=1}^n(x_i-\mu)^2 - \frac{n}{\sigma} &=0 \\
>   \frac{1}{\sigma^3}\sum\limits_{i=1}^n(x_i-\mu)^2 &=\frac{n}{\sigma} \\
>   \frac{1}{\sigma^2}\sum\limits_{i=1}^n(x_i-\mu)^2 &=n \\
>    \sigma ^2 &= \frac{\sum\limits_{i=1}^n(x_i-\mu)^2}{n}
> \end{aligned}
> $$
>
> 在正态分布中，$\sigma>0$，我们一般把 $\sigma^2$ 做为一个参数，不用细化到 $\sigma=\sqrt{\sigma^2}$
>
> 因为我们前面已经算出 $\hat \mu=\bar x$，代入上面方程得
>
> $$\hat \sigma ^2 = \frac{\sum\limits_{i=1}^n(x_i-\bar x)^2}{n}$$

### 经验频率下的最大似然

假设离散随机变量X的样本空间为 $\Omega=\set{x_1,x_2,\dots,x_c}$，现在我们观测到一批样本为 $(y_1,y_2,\dots,y_n)$，那么通过下面的推导我们可以发现一个有趣的性质：

已知

$$P(X=x_1)+P(X=x_2)+\cdots+P(X=x_c)=1$$

设样本中共出现了 $m \le n$ 种样本点（比如 $a_1,a_2,a_1$ 就算是有 $a_1,a_2$ 两种），设每种样本点出现的次数为 $r_1,r_2,\dots,r_m$，出现的样本点为 $a_1,a_2,\dots,a_m$，那么构造的似然函数为

$$
L=\prod_{i=1}^m P(X=a_i)^{r_i}
$$

而没在样本空间种出现过的样本点也不会出现在似然函数中，所以令没出现过的样本点概率为0，可以使似然函数更大。所以有
$$P(X=a_1)+P(X=a_2)+\cdots+P(X=a_m)=1$$

我们简化一下写成

$$p_i=P(X=a_i)$$

则有

$$
L=\prod_{i=1}^m p_i^{r_i}
$$

取对数得

$$
\ln L=\sum_{i=1}^m [r_i\ln p_i]
$$

因为有

$$
p_1+p_2+\dots+p_m=1
$$

即在 $p_1,p_2,\dots,p_m$ 中有 $m-1$ 个独立自由变量，剩余的一个可以用 $1-p_1-p_2$ 这种形式表示出来，我们可以任意选择一个变量进行消去，最终结果不变。为了方便，选择消去 $p_m$，保留 $p_1,\ldots,p_{m-1}$ 作为独立变量。

$$p_m=1-p_1-p_2-\dots-p_{m-1}$$

这时候对数似然函数就可以表示为

$$
\ln L=r_1\ln p_1 + \cdots +r_i \ln p_i + \cdots + r_m \ln (1-p_1-\cdots-p_i-\cdots-p_{m-1})
$$

求偏导等于0

$$
\frac{\partial \ln L}{\partial p_i}=\frac{r_i}{p_i}-\frac{r_m}{1-p_1-\cdots-p_i-\cdots-p_{m-1}}=0
$$

因为

$$
p_m=1-p_1-\cdots-p_i-\cdots-p_{m-1}
$$

所以上式可以写为

$$
\frac{\partial \ln L}{\partial p_i}=\frac{r_i}{p_i}-\frac{r_m}{p_m}=0
$$

得到

$$
\frac{r_i}{p_i}=\frac{r_m}{p_m}
$$

我们对似然函数进行二阶微分得

$$
 d^2\ln L= -\sum_{i=1}^{m-1} \frac{r_i}{p_i^2}(dp_i)^2 -\frac{r_m}{p_m^2} \left(\sum_{i=1}^{m-1}dp_i\right)^2
$$

因为 $r_i>0$、$p_i>0$，所以第一项小于等于零，因为 $r_m>0$、$p_m>0$，所以第二项小于等于零。只要方向不为零，就至少有一个 $dp_i\ne0$，因此第一项严格小于零。因为二阶微分恒小于0，所以驻点就是最大值点。

根据 $\frac{r_i}{p_i} = \frac{r_m}{p_m}$ 以及 $\sum p_i = 1$ 解出

$$p_i = \frac{r_i}{n}$$

就是最优解。

那么已经可以得出结论：观测样本中，样本点的比例就是最大似然的概率之比，且概率之和为1。

这在机器学习中经常会遇到，当我们模型的能力不足时，很容易退化成一个边缘概率模型：

- 类别概率的 MLE：输出每个类别在训练样本中的经验频率。
- 最大概率类别：选择经验频率最高的那个类别，也就是训练样本中出现次数最多的类别。

### 似然角度下的高斯分布

假设我们有 $n$ 个测量数据，我们假设真实值为 $\theta$，其中 $\epsilon_i=x_i-\theta$，那么我们做出如下假设：

1. 误差值相等的时候，偏正和偏负是等概率的，概率密度函数也相等，即 $f(\epsilon)=f(-\epsilon)$
2. 越靠近真实值的概率越大，即 $0 \le a \lt b$ 时，有 $f(0) \gt f(a) \gt f(b)$
3. 假设概率密度函数 $f(\epsilon)$ 一阶连续可导，且 $f(\epsilon) > 0$
4. 最大似然：当前的测量数据是最合理的，当估计值取样本平均值（即 $\sum \epsilon_i=0$）时，似然函数取得最大值。

我们列出似然函数

$$
\ln L=\sum_{i=1}^n \ln f(\epsilon_i)
$$

两边对参数 $\theta$ 求导得

$$
\begin{aligned}
    (\ln L)' &= \sum_{i=1}^n \frac{f'(\epsilon_i)}{f(\epsilon_i)}\frac{d \epsilon_i}{d \theta}  \\
             &= \sum_{i=1}^n \frac{f'(\epsilon_i)}{f(\epsilon_i)}\cdot(-1)
\end{aligned}
$$

设 $g(x)=\frac{f'(x)}{f(x)}$

于是得到

1. $\sum \epsilon_i =0$
2. $\sum -g(\epsilon_i)=0 \implies \sum g(\epsilon_i)=0$

然后根据 $\sum \epsilon_i =0$ 推导出函数 $g$ 的可加性和齐次性

设n=2 则有 $\epsilon_1+\epsilon_2=0$，所以 $-\epsilon_2=\epsilon_1$

又因为 $g(\epsilon_1)+g(\epsilon_2)=0$，所以有

$$
\begin{aligned}
    g(\epsilon_1) &= -g(\epsilon_2) \\
                  &= -g(-\epsilon_1)
\end{aligned}
$$

设n=3 则有 $\epsilon_1+\epsilon_2+\epsilon_3=0$，所以 $\epsilon_3=-(\epsilon_1+\epsilon_2)$

又因为 $g(\epsilon_1)+g(\epsilon_2)+g(\epsilon_3)=0$，所以有

$$
\begin{aligned}
    g(\epsilon_1)+g(\epsilon_2) &= -g(\epsilon_3) \\
                                &= -g(-(\epsilon_1+\epsilon_2)) \\
                                &= g(\epsilon_1+\epsilon_2)
\end{aligned}
$$

因为一元连续函数可加必定齐次，我们得到 $g(x)=Cx$，接下来只要解微分方程 $\frac{f'(x)}{f(x)}=Cx$，微分方程的通解是 $f(\epsilon) = A e^{\frac{1}{2}C\epsilon^2}$。
由假设 2（单调递减性），当 $\epsilon > 0$ 时 $f'(\epsilon) < 0$，因此 $g(\epsilon) = C\epsilon < 0$，从而确定常数 $C < 0$。令 $C = -\frac{1}{\sigma^2}$，再利用概率密度积分为 $1$（高斯积分）求出归一化常数 $A = \frac{1}{\sqrt{2\pi}\sigma}$，最后将 $\epsilon = x - \mu$ 代回即可。

$$
f(x)=\frac{1}{\sqrt{2\pi} \sigma} e ^{-\frac{(x-\mu)^2}{2\sigma^2}}
$$

### 似然角度下的拉普拉斯分布

假设我们有 $n$ 个测量数据，我们假设真实值为 $\theta$，其中 $\epsilon_i=x_i-\theta$，那么我们做出如下假设：

1. 误差值相等的时候，偏正和偏负是等概率的，概率密度函数也相等，即 $f(\epsilon)=f(-\epsilon)$
2. 越靠近真实值的概率越大，即 $0 \lt a \lt b$ 时，有 $f(0) \gt f(a) \gt f(b)$
3. 假设概率密度函数 $f(\epsilon)$ 处处连续，在 $\epsilon \ne 0$ 时一阶连续可导，且 $f(\epsilon) > 0$ （即允许在 $\epsilon=0$ 处有尖点）
4. 最大似然：当前的测量数据是最合理的，当估计值取样本中位数时，似然函数取得最大值（假设有偶数个样本已经排好序，下标从1开始计算，那么第 $\frac{n}{2}$ 和 $\frac{n}{2}+1$ 中间任意插入一个假想值都是中位数）。

我们同样的列出似然函数 $L$ 然后取对数得到

$$
(\ln L(\theta))'= \sum_{i=1}^n \frac{f'(\epsilon_i)}{f(\epsilon_i)}\cdot(-1)
$$

设 $g(x)=\frac{f'(x)}{f(x)}$ 得到 $\sum -g(\epsilon_i)=0 \implies \sum g(\epsilon_i)=0$

对概率密度函数对称性恒等式 $f(x)=f(-x)$ 两边求导得到 $f'(x)=-f'(-x)$。进而得到

$$
g(-x)=\frac{f'(-x)}{f(-x)}=\frac{-f'(x)}{f(x)}=-g(x)
$$

注意：_$f'(x)$ 不是求导的动作，$f'$ 是一个函数，所以不要看到 $f'(-x)$ 就想成是对 $f(-x)$ 求导，这是很多数学初学者容易犯的错，对 $f(-x)$ 求导会写成 $[f(-x)]'$_

接下来我们利用中位数假设

假设现有2个测量样本 $\set{x_1,x_2}$ 已经从小到大排序（即 $x_1 \le x_2$），则有

1. $g(\epsilon_1)+g(\epsilon_2)=0$
2. $\epsilon_1 \le 0 \le \epsilon_2$

并且因为中位数假设的存在 $\theta \in [x_1,x_2]$，不管 $\epsilon_1$ 和 $\epsilon_2$ 怎么变化，只要有 $\epsilon_1 \le 0 \le \epsilon_2$，恒有 $g(\epsilon_1)+g(\epsilon_2) \equiv 0$。如果我们让 $\epsilon_2$ 不动，设 $g(\epsilon_2)=C$，$\epsilon_1$ 在小于0的任意位置随便移动，可以看出 $g(\epsilon_1) \equiv -C$。 通过上式中分别固定 $\epsilon_1$ 和 $\epsilon_2$，可以得到一个结论：在0点两侧 $g(x)$ 都是定值，并且有

$$
g(x)=\begin{cases}
    C & x \gt 0 \\
    -C & x \lt 0 \\
\end{cases}
$$

我们解微分方程得到

$$
 f(\epsilon)=\begin{cases}
    Ae^{C\epsilon} & \epsilon \gt 0 \\
    Ae^{-C\epsilon} & \epsilon \lt 0
 \end{cases}
$$

在0点两侧，$C$ 分别取 $C$ 和 $-C$。并且因为总概率为1，所以我们需要在整个实数域上积分，并且因为对称性，得到：

$$
    \int_{-\infty}^0 Ae^{-C\epsilon} d\epsilon=0.5 \quad \text{和} \quad \int_{0}^\infty Ae^{C\epsilon} d\epsilon=0.5
$$

左边用牛顿-莱布尼茨公式得到 $[-\frac{A}{C}e^{-Cx}]_{-\infty}^0=0.5$，当 $C \gt 0$ 时，$x \to -\infty$ 有 $-Cx \to \infty$

$$
[-\frac{A}{C}e^{-Cx}]_{-\infty}^0=-\frac{A}{C}-\infty=0.5
$$

方程无解，所以必须有 $C \lt 0$，此时有

$$
[-\frac{A}{C}e^{-Cx}]_{-\infty}^0=-\frac{A}{C}-0=0.5
$$

得到 $A=-\frac{C}{2}$，并且代入右边也成立。一般大家都令 $C=-\frac{1}{b} \lt 0$ 后把拉普拉斯分布写为

$$
f(x)=\frac{1}{2b} e ^{-\frac{\vert x-\theta \vert}{b}}
$$

## 极大似然估计法与机器学习损失函数的推导

### 均方误差（MSE）

现在假设有一组样本 $(y_1,y_2,\dots,y_n)$，我们简单设想了一下采样目标的分布情况但是完全不知道样本数据的情况下做了一个样本预测 $(\hat{y_1},\hat{y_2},\dots,\hat{y_n})$，则误差值为 $\delta_i=y_i-\hat{y_i}$。设 $\delta_1,\delta_2,\dots,\delta_n$ 服从正态分布，则这组误差的似然函数为：
$$L=\prod_{i=1}^n \left[\frac{1}{\sqrt{2\pi}\sigma}e^{\frac{-(\delta_i-\mu)^2}{2\sigma^2} }\right]$$
同样的，取对数似然，得

$$
\begin{aligned}
    \ln L &=\sum_{i=1}^n\left\{ \ln \left[\frac{1}{\sqrt{2\pi}\sigma}e^{\frac{-(\delta_i-\mu)^2}{2\sigma^2}}\right] \right\} \\
    & = \sum_{i=1}^n \left[ \ln \frac{1}{\sqrt{2\pi}\sigma}+\frac{-(\delta_i-\mu)^2}{2\sigma^2} \right]
\end{aligned}
$$

实际上 $\delta_i$ 也是可以被我们的预测方法改变的，刚刚我把似然函数简写成了 $L$ ，但是实际上他由3个参数控制，即
$$L=L(\mu,\sigma,\delta)$$

也就是要让 $L$ 尽可能大，我们只需要让 $(\delta_i-\mu)^2$ 尽可能的小即可（因为上式第二项是负号）。

假设我们的训练目标是让模型预测似然度尽量大，用 $\operatorname{Loss}=\sum\limits_{i=1}^n(\delta_i-\mu)^2$ 做损失函数就行了，但是我们可以很简单的加一条训练目标：让模型预测结果不仅似然度大，而且还要令平均误差为0，因为一个优秀的无偏预测模型，其在训练集上的误差平均值就应该是0。我们把损失函数调整成
$$\operatorname{Loss}=\sum_{i=1}^n\delta_i^2$$

这就是均方误差损失函数。

### 二元交叉熵（BCE）

假设现在有一组样本 $(y_1,y_2,\dots,y_n)$ 服从伯努利分布，模型输出结果为1的一组概率序列为 $(\hat{y_1},\hat{y_2},\dots,\hat{y_n})$ ，根据前面的例子我们知道伯努利似然函数为

$$L(p)=\prod_{i=1}^n p^{y_i}(1-p)^{1-yi}$$

我们把模型的输出代入似然函数得到

$$L(p)=\prod_{i=1}^n \hat{y_i}^{y_i}(1-\hat{y_i})^{1-yi}$$

同理，取对数简化运算得

$$
\begin{aligned}
 \ln L &=\sum_{i=1}^n \ln [\hat{y_i}^{y_i}(1-\hat{y_i})^{1-yi}] \\
       &=\sum_{i=1}^n \{  \ln\hat{y_i}^{y_i}+\ln (1-\hat{y_i})^{1-yi} \} \\
       &=\sum_{i=1}^n [y_i \ln \hat{y_i}+(1-y_i)\ln(1-\hat{y_i})]
\end{aligned}
$$

最大化似然函数等价于最小化负似然函数，即用

$$-\sum_{i=1}^n [y_i \ln \hat{y_i}+(1-y_i)\ln(1-\hat{y_i})]$$

做Loss函数即可

### 多类别交叉熵（CCE）

在前面的二元交叉熵中，每个样本都是用1或者0表示发生或者不发生。如果我们改造一下，每个样本都是一个数组，在每个样本点数组中只允许一个1，其他都是0。即按照下表映射一下

| 原样本 $y_i$                       | 0     | 1     |
| ---------------------------------- | ----- | ----- |
| 改造后的样本 $y_i=(y_{i1},y_{i2})$ | (0,1) | (1,0) |

模型输出也跟着调整

| 原输出（为1的概率）$\hat{p}=\hat{y_i}$                     | $\hat{p}=\hat{y_i}$   |
| ---------------------------------------------------------- | --------------------- |
| 改造后的概率输出 $\hat{y_i}=(\hat{y_{i1} },\hat{y_{i2} })$ | $(\hat{p},1-\hat{p})$ |

原来的伯努利似然函数

$$L(p)=\prod_{i=1}^n \hat{y_i}^{y_i}(1-\hat{y_i})^{1-y_i }$$

也可以跟着调整

$$L(p)=\prod_{i=1}^n \left[ \hat{y_{i1} }^{y_{i1}  }\hat{y_{i2} }^{y_{i2 } } \right]$$

并且因为 $\hat{y_i}$ 里面只有一个1，其余都是0，所以样本中的每个样本点只有一个类别生效。如果我们扩展到C个类别，即检测样本中的样本点是一个c维向量，每个向量中只有一个分量为1，其余分量都是0，就得到了多类别交叉熵的似然函数。

$$L(p)=\prod_{i=1}^n \left[ \prod_{k=1}^c \hat{y_{ik} }^{y_{ik}  } \right]$$

同理取对数似然，得到

$$\ln L(p)=\sum_{i=1}^n  \sum_{k=1}^c  \left[ y_{ik} \ln \hat{y_{ik} } \right]$$

然后为了统一并且方便梯度下降，取负似然，最终得到

$$-\ln L(p)=- \sum_{i=1}^n  \sum_{k=1}^c  \left[ y_{ik} \ln \hat{y_{ik} } \right]$$

## 最大后验估计（MAP）

这里我简单介绍一下统计学的内容，如果需要系统的学习，前置知识会很多。

统计学中有频率派（classical）和贝叶斯派两种统计学派，在频率派中概率可以简单的表示为：
$$P(A)=\frac{\text{事件A的样本点数} }{\text{样本空间的样本点数} }$$

只要我们独立做试验的次数够多，频率就等于概率，比如抛n次均匀的硬币，最终正面向上的次数就是
$$\frac{n}{2}$$
并且概率模型中，事件和参数各自在自己的空间中，也就是概率模型的参数是一个定值，只要我们独立重复试验的次数趋于无穷大，最终的频率一定收敛于概率。而贝叶斯派会写成类似下面这样

| p值 | 概率 | 理由                                |
| --- | ---- | ----------------------------------- |
| 0.2 | 0.05 | 作弊硬币硬币抛出8成反面的概率比较低 |
| 0.5 | 0.9  | 我非常相信这个硬币是公平的          |
| 0.8 | 0.05 | 作弊硬币硬币抛出8成正面的概率比较低 |

假设现在我们抛10次硬币，样本D=有8次正面。用二项分布公式计算不同p值的似然度

$$L=C_{10}^8 p^8(1-p)^2$$

得到如下结果：

| p值 | 似然度 $P(D \vert p)$ | 先验概率 |
| --- | --------------------- | -------- |
| 0.2 | 0.000073728           | 0.05     |
| 0.5 | 0.0439453125          | 0.9      |
| 0.8 | 0.301989888           | 0.05     |

然后上贝叶斯公式
$$P(p|D)=\frac{P(D|p)P(p)}{P(D)}$$

发现 $P(D)$ 好像不怎么直观，所以我们用上贝叶斯公式的全概率形式

$$P(p_i|D)=\frac{P(D|p_i)P(p_i)}{\sum\limits_{j=1}^3[P(D|p_j)P(p_j)]}$$
则

$$
\begin{aligned}
P(D) &= 0.000073728 \times 0.05 + 0.0439453125 \times 0.9 + 0.301989888 \times 0.05 \\
 &= 0.0546539621
\end{aligned}
$$

得到三个P值的后验概率为

| p值 | 似然度 $P(D \vert p)$ | 先验概率 | 后验概率                                                    |
| --- | --------------------- | -------- | ----------------------------------------------------------- |
| 0.2 | 0.000073728           | 0.05     | $$\frac{0.000073728\times0.05}{0.0546539621}=0.0000674498$$ |
| 0.5 | 0.0439453125          | 0.9      | $$\frac{0.0439453125\times0.9}{0.0546539621}=0.7236580802$$ |
| 0.8 | 0.301989888           | 0.05     | $$\frac{0.301989888\times0.05}{0.0546539621}=0.27627447$$   |

可以发现，通过对样本的观察，我们调整了后验概率，P(p=0.2) 的后验概率从5%下降到了0.0067%。并且因为我们极强的先验概率信念，导致 p=0.5 的后验概率还是很大。

我们把离散变量变成连续变量，使用二维随机变量的条件概率密度公式

$$
\begin{aligned}
    f_{X|Y}(x|y)=\frac{f(x,y)}{f_Y(y)} \\
    f_{Y|X}(y|x)=\frac{f(x,y)}{f_X(x)}
\end{aligned}
$$

根据上述两个公式得到

$$f(x,y)=f_{X|Y}(x|y)f_Y(y)=f_{Y|X}(y|x)f_X(x)$$

则有

$$f_{X|Y}(x|y)=\frac{f_{Y|X}(y|x)f_X(x)}{f_Y(y)}$$

这就是连续随机变量的贝叶斯公式。
因为

$$f_Y(y)=\int_{-\infty}^\infty f(x,y) dx $$
$$f(x,y)=f\_{Y|X}(y|x)f_X(x) $$

得到

$$f_Y(y)=\int_{-\infty}^\infty f_{Y|X}(y|x)f_X(x) dx$$

类似全概率形式下的贝叶斯公式，这个连续随机变量变量下的贝叶斯公式也有

$$
f_{X|Y}(x|y)=\frac{f_{Y|X}(y|x)f_X(x)}{\int_{-\infty}^\infty f_{Y|X}(y|x)f_X(x) dx}
$$

我们继续用贝叶斯派的思想，把概率模型的参数也当成随机变量，得

$$f(\theta|D) = \frac{f(D|\theta)f(\theta)}{f(D)}=\frac{f(D|\theta)f(\theta)}{\int_{-\infty}^\infty f(D|\theta)f(\theta)d\theta}$$

其中 $D$ 是已知样本，$\theta$ 是模型的参数。

分母 $f(D)$ 是在把参数 $\theta$ 所有可能值考虑进去的概率，所以是一个大于0的常数（可以参考前面说的抛硬币例子），并且 $\theta$ 积分之后，会消掉 $\theta$（对一个确定函数 $f$ 在一个确定区间积分，其结果是固定的，即 $\int_{-\infty}^\infty f(D|\theta)f(\theta)d\theta$ 变成了和 $D$ 相关的函数，和 $\theta$ 无关，而 $D$ 又是一个确定的值）。

MAP 的目标是找到一个参数 $\theta$，使得后验概率 $f(\theta\vert{}D)$ 最大化。由于分母与 $\theta$ 无关，最大化后验概率等价于最大化分子 $f(D\vert{}\theta)f(\theta)$，进而等价于最小化它的负对数。所以我们在设计损失函数的时候可以只考虑分子。和MLE类似，我们取负对数得到

$$
\begin{aligned}
    \operatorname{Loss} &=-\ln[f(D|\theta)f(\theta)] \\
    &=-\ln f(D|\theta)-\ln f(\theta)
\end{aligned}
$$

设当前的参数为 $\theta=(\omega_1,\omega_2,\dots,\omega_n)$，$-\ln f(D|\theta)$ 就是负对数似然，我们已经很熟悉了，而 $f(\theta)$ 则是先验概率，有

$$f(\theta)=\prod_{i=1}^n p(\omega_i)$$

取了对数之后有

$$\ln f(\theta)=\sum_{i=1}^n \ln p(\omega_i)$$

### L2 正则化

如果我们假设每个 $\omega$ 都有 $\omega_i \sim N(0,\sigma^2)$ （参数同分布，均值为0），则有

$$
\begin{aligned}
    \ln f(\theta) &=\sum_{i=1}^n \ln\left[\frac{1}{\sqrt{2\pi}\sigma}e^{-\frac{\omega_i^2}{2\sigma^2}}\right] \\
                  &=\sum_{i=1}^n \left[ \ln\frac{1}{\sqrt{2\pi}\sigma}+ \ln e^{-\frac{\omega_i^2}{2\sigma^2}}\right] \\
                  &=\sum_{i=1}^n \left[ \ln \frac{1}{\sqrt{2\pi}\sigma}  -\frac{\omega_i^2}{2\sigma^2}  \right] \\
                  &= n \ln \frac{1}{\sqrt{2\pi}\sigma} -\frac{1}{2\sigma^2}\sum_{i=1}^n \omega_i^2
\end{aligned}
$$

因为 $\sigma$ 是我们假设的参数分布属性，属于概率模型的超参，在计算中可以当成常数使用。令 $\lambda=\frac{1}{2\sigma^2}$，则 $n \ln \frac{1}{\sqrt{2\pi}\sigma}$ 也是一个常数 $C$，带入得到

$$
\ln f(\theta) =C -\lambda \sum_{i=1}^n \omega_i^2
$$

代入 Loss函数，L2正则化的MAP为

$$
\operatorname{Loss}=-\ln f(D|\theta)-C+\lambda \sum_{i=1}^n \omega_i^2
$$

其中 $-\ln f(D|\theta)$ 就是我们在用MLE方法得到的负对数似然 $\operatorname{NLL}$，$\lambda>0$ 是正则化系数，如果我们的Loss 是设计给机器学习用的，因为要计算导数，常数求导结果为0，所以上面的Loss可以简化为

$$
\operatorname{Loss}= \operatorname{NLL} +\lambda \sum_{i=1}^n \omega_i^2
$$

### L1 正则化

如果我们假设每个 $\omega$ 都有 $\omega_i \sim L(0,b)$（每个参数的中位数都是0，同分布），则有

$$
\begin{aligned}
    \ln f(\theta) &= \sum_{i=1}^n \ln \left[ \frac{1}{2b} e ^{-\frac{\vert \omega_i \vert}{b}} \right] \\
                  &= \sum_{i=1}^n \left ( \ln  \frac{1}{2b} - \frac{\vert \omega_i \vert}{b} \right) \\
                  &= \sum_{i=1}^n \ln  \frac{1}{2b} - \frac{1}{b}\sum_{i=1}^n \vert \omega_i \vert
\end{aligned}
$$

同理，如果我们是用在机器学习上，可以令 $\lambda=\frac{1}{b}$，Loss可以简化为

$$
\operatorname{Loss}= \operatorname{NLL} + \lambda \sum_{i=1}^n \vert \omega_i \vert
$$
