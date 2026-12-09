# 优化器

我们把模型训练中利用损失函数关于参数的梯度（以及历史动量、二阶矩等信息）来更新模型参数 $\theta$，后面我们把模型当前的参数写为 $\theta_t$，计算得到的梯度写为 $g_t$

## 静态学习率

### 批量梯度下降（Batch Gradient Descent）

用全部训练样本计算梯度，根据大数定理，如果样本足够随机，梯度方向将会是当前参数位置下，真实期望损失的最速下降方向（无偏梯度）。但是该方法计算量大，而且容易卡在鞍点。

### 随机梯度下降（Stochastic Gradient Descent）

使用单个样本或者小批量样本计算梯度，计算量小，而且从统计学角度来看少量样本自带噪声，更有机会跳出鞍点或者局部极小值。

BGD和SGD一般都使用 $\theta_{t+1}=\theta_t-\eta g_t$ 的方式更新参数，通常超参数学习率 $\eta$ 是一个固定值。在遇到如下两种效果比较差的情况：

- Loss震荡：Loss在某个区间震荡，对应于梯度在0附近震荡,此时固定学习率几乎无法对参数做出有效优化
- 不同参数梯度差异巨大：由于学习率全局统一，不同参数之间可能梯度差异巨大，统一的学习率并不适合所有参数

为了解决上述问题，如下解决方法

## 动量法（Momentum）

类似小球滚下坡的时候，不仅当前时刻所在的半坡有贡献，前一时刻的坡度也有贡献。动量法在计算梯度的时候，不仅仅是看当前样本计算得到的梯度，还参考了历史梯度，使用指数衰减的方式降低历史点的贡献度（即时间越久远，对当前步长的贡献就越低）。

$$
\begin{aligned}
             m_t &= \beta m_{t-1}+(1-\beta)g_t \\
     \theta_{t+1} &= \theta_t - \eta m_t
\end{aligned}
$$

我们列一个表，就能看出公式到底在干啥

|       | $g_1$                   | $g_2$                   | $g_3$                 | $g_4$           |
| ----- | ----------------------- | ----------------------- | --------------------- | --------------- |
| $m_1$ | $(1-\beta) g_1$         |                         |                       |                 |
| $m_2$ | $\beta (1-\beta) g_1$   | $(1-\beta) g_2$         |                       |                 |
| $m_3$ | $\beta^2 (1-\beta) g_1$ | $\beta (1-\beta) g_2$   | $(1-\beta) g_3$       |                 |
| $m_4$ | $\beta^3 (1-\beta) g_1$ | $\beta^2 (1-\beta) g_2$ | $\beta (1-\beta) g_3$ | $(1-\beta) g_4$ |

可以发现：

$$
m_t=\sum_{i=1}^t \beta^{t-i} (1-\beta) g_i
$$

因为 $\beta \lt 1$ ，所以随着训练次数的增加，较远的梯度影响会越来越低，直到接近0。

而且使用 $m_t = \beta m_{t-1}+(1-\beta)g_t$ 的方式更新动量，我们就不需要保存所有的历史梯度，只要为每个参数保存一个 $m$ 值，每次训练的时候更新 $m$ 即可。

如果梯度一直稳定在某个值，则得到的更新步长也会稳定，如果梯度剧烈震荡，则会被历史梯度拉平。

在SGD中，梯度会直接影响参数的更新步长，Momentum方法通过历史梯度的权重累加决定了优化参数更新的大小和方向，并不简单的只看当前梯度。

## 自适应梯度（AdaGrad）

如果某个参数的梯度为0.001，而另外一个参数的梯度为1，那么SGD的全局学习率 $\eta$ 在两个参数上的作用会导致更新步长相差上千倍，这时候让每个参数拥有不同的有效学习率就成了很自然的想法。AdaGrad则是记录参数梯度的历史累积能量来做参数更新因子，即

$$
s_t=s_{t-1}+g_t^2
$$

等价于

$$
s_t=\sum_{i=1}^tg_i^2
$$

然后这样更新梯度：

$$
\theta_{t+1} = \theta_t - \eta \frac{g_t}{\sqrt{s_t}+\epsilon}
$$

$\epsilon$ 是一个比较小的正数，避免分母为0。

AdaGrad的总体趋势是参数更新步长越来越小，而且梯度累积越剧烈（比如在0震荡或者持续离0点较远），这种步长减缓效果就越强。但是因为其一直累加，分母趋于无穷大，在步数比较大的时候，模型可能还有优化空间，但是参数已经无法更新。

## RMSProp

RMSProp 对 AdaGrad做了一些改进，不再简单的把历史梯度的平方累加，而是使用类似 Momentum 的思想，距离越远的梯度平方权重越低，并且指数级降低。

$$
\begin{aligned}
             v_t &= \beta v_{t-1}+(1-\beta)g_t^2 \\
     \theta_{t+1} &= \theta_t - \eta \frac{g_t}{\sqrt{v_t}+\epsilon}
\end{aligned}
$$

通过Momentum的学习我们知道，这本质上就是

$$
v_t=\sum_{i=1}^t \beta^{t-i}(1-\beta)g_i^2
$$

这样梯度平方就不会无限累加了

## 自适应动量（Adam）

通过学习我们知道，Momentum方法通过历史梯度的权重累加决定了优化参数更新的方向，RMSProp通过梯度平方累加优化了学习率，所以Adam方法把两者合并，得到

$$
\begin{aligned}
             m_t &= \beta_1 m_{t-1}+(1-\beta_1)g_t \\
             v_t &= \beta_2 v_{t-1}+(1-\beta_2)g_t^2 \\
    \theta_{t+1} &= \theta_{t} - \eta \frac{m_t}{\sqrt{v_t}+\epsilon}
\end{aligned}
$$

Momentum方法在计算第一项的时候，因为没有 $t-1$ 时刻的数据，会导致整体向0偏移一点，以 $m_t$ 为例：

$$
\begin{aligned}
    m_t &= \beta_1 m_{t-1}+(1-\beta_1)g_t \\
        &= \sum_{i=1}^t \beta_1^{t-i} (1-\beta_1) g_i \\
        &= (1-\beta_1) \sum_{i=1}^t \beta_1^{t-i} g_i
\end{aligned}
$$

假设现在已经训练t次，把 $m_t$ 和历史梯度 $g$ 当作随机变量

$$
\begin{aligned}
    E(m_t) &= (1-\beta_1)E(g) \sum_{i=1}^t \beta_1^{t-i} \\
           &= (1-\beta_1)E(g) \frac{1-\beta_1^t}{1-\beta_1} & (\text{等比数列求和}) \\
           &= E(g)(1-\beta_1^t)
\end{aligned}
$$

按前面算出来的结果，上是因为 $m_0 = 0$ 导致多出了 $(1-\beta_1^t)$ 这个缩放系数，使 $E(m_t)$ 变为了 $E(g)(1-\beta_1^t)$。不难发现，如果 t 比较小而且 $\beta$ 比较大的时候（比如 $\beta=0.9$），$m_t$ 将会被严重压低。

> 在统计学中，如果 $E(\hat{\theta})=\theta$，则称随机变量 $\hat{\theta}$ 是参数 $\theta$ 的无偏估计量
> 如果两个随机变量期望一样，当取样够多时，依据大数定理，它们的样本均值会收敛到同一水平，不会系统性偏大或偏小

同理得到

$$
E(v_t)=E(g^2)(1-\beta_2^t)
$$

所以可以加上一个补偿得到：

$$
\begin{aligned}
       \hat{m}_t &= \frac{m_t}{1-\beta_1^t} \\
       \hat{v}_t &= \frac{v_t}{1-\beta_2^t} \\
    \theta_{t+1} &= \theta_{t} - \eta \frac{\hat{m}_t}{\sqrt{\hat{v}_t}+\epsilon}
\end{aligned}
$$

### Adam 的动力学特性

并且Adam还有一个非常优秀的特性：当梯度趋近0时，

$$
\lim_{g \to 0} \frac{\hat{m}_t}{\sqrt{\hat{v}_t}}=1
$$

在梯度接近消失的时候，Adam也能更新参数，而梯度消失时，因为 $\epsilon$ 的存在，参数能正常停止更新。Adam有这几个优秀特性，能有效推进模型训练：

- 梯度累积量大：
    - 在0附近震荡（$E(g)=0$，但是震荡）：分子正负抵消几乎不变，分母平方累积急剧变大，抑制参数更新
    - 一直离0较远（$E(g) \ne 0$）：
        - 梯度稳定不变（$D(g)=0$）：因为任何权重累加结果为1，但是参照点的梯度值是定值，所以求和之后就是梯度定值，即 $\frac{\hat{m}_t}{\sqrt{\hat{v}_t}}=1$，这时候Adam能稳定以 $\eta$ 更新（梯度不变，更新步长不变）
        - 分子分母各有变化时：见下面的参数设计一节
- 梯度累积量小：
    - 趋近0：能以 $\eta$ 稳定更新步长
    - 等于0：停止更新

### Adam参数设计

因为

$$
\begin{aligned}
    \hat{m}_t=\frac{(1-\beta_1)\sum_{i=1}^t \beta_1^{t-i} g_i}{1-\beta_1^t} \\
    \hat{v}_t=\frac{(1-\beta_2)\sum_{i=1}^t \beta_2^{t-i} g_i^2}{1-\beta_2^t}
\end{aligned}
$$

现在我们想研究一下 $\frac{\hat{m}_t}{\sqrt{\hat{v}_t}}$ 收敛情况，我们可以先只看求和部分，这里看起来最麻烦了。如果我们能研究出

$$
\frac{\left( \sum_{i=1}^t \beta_1^{t-i} g_i \right)^2}{\sum_{i=1}^t \beta_2^{t-i} g_i^2}
$$

的收敛情况，那么也能用 $\beta_1$，$\beta_2$ 表示目标的敛散情况了。所以我们先尝试化简消除分母或者让分子分母形式一致，先这样做:

设 $\beta_1 \ge 0$，$\beta_2 \in (0, 1)$，且历史梯度不全为 $0$

$$
\sum_{i=1}^t \beta_1^{t-i} g_i=\sum_{i=1}^t \sqrt{\beta_2^{t-i}} g_i \frac{\beta_1^{t-i}}{\sqrt{\beta_2^{t-i}}}
$$

这里选择开根号是因为分母有g的平方，但是 $\beta_2$ 没有平方，为了齐次性所以选择了开根号。对于有平方的求和公式敛散性判断，常用公式是柯西-施瓦茨不等式

$$
\left( \sum_{i=1}^n ab \right)^2 \le \left( \sum_{i=1}^n a^2 \right) \left( \sum_{i=1}^n b^2 \right)
$$

于是分子有

$$
\begin{aligned}
    \left( \sum_{i=1}^t \beta_1^{t-i} g_i \right)^2 &= \left( \sum_{i=1}^t \sqrt{\beta_2^{t-i}} g_i \frac{\beta_1^{t-i}}{\sqrt{\beta_2^{t-i}}} \right)^2 \\
    &\le \left( \sum_{i=1}^t \beta_2^{t-i} g_i^2 \right) \left( \sum_{i=1}^t \frac{\beta_1^{2t-2i}}{\beta_2^{t-i}}\right)
\end{aligned}
$$

两边开根号得到

$$
\left|\sum_{i=1}^t \beta_1^{t-i} g_i \right| \le \sqrt{\sum_{i=1}^t \beta_2^{t-i} g_i^2} \sqrt{\sum_{i=1}^t \frac{\beta_1^{2t-2i}}{\beta_2^{t-i}}}
$$

因为右侧因子均大于0，所以移动到左侧时不等号方向不变。

$$
\begin{aligned}
    \frac{\left|\sum_{i=1}^t \beta_1^{t-i} g_i \right|}{\sqrt{\sum_{i=1}^t \beta_2^{t-i} g_i^2}} &\le \sqrt{\sum_{i=1}^t \frac{\beta_1^{2t-2i}}{\beta_2^{t-i}}} \\
    &=\sqrt{\sum_{i=1}^t \left(\frac{\beta_1^2}{\beta_2}\right)^{t-i}}
\end{aligned}
$$

其中

$$
\sum_{i=1}^t \left(\frac{\beta_1^2}{\beta_2}\right)^{t-i}
$$

是一个公比为 $\frac{\beta_1^2}{\beta_2}$ 的等比数列求和（如果用 $\frac{\beta_1^2}{\beta_2}$ 做公比，则首项应该是 $t-i=0$，相当于是以 i 为下标的逆序数列），$S_t=\frac{a_1(1-q^t)}{1-q}$，当 $|q|<1$ 时，$S_t$ 收敛于 $\frac{a_1}{1-q}$，所以只要我们定义参数时设置 $\beta_1^2 \lt \beta_2$ 时，Adam优化器的更新步长是收敛的。在求和公式中，首项是 $t^0=1$，求和结果为：

$$
S_t=\frac{1-\left( \frac{\beta_1^2}{\beta_2} \right)^t}{1-\frac{\beta_1^2}{\beta_2}}
$$

带入最开始的研究目标得到：

$$
\frac{\hat{m}_t}{\sqrt{\hat{v}_t}} \le \frac{|\hat{m}_t|}{\sqrt{\hat{v}_t}} \le \frac{\frac{1-\beta_1}{1-\beta_1^t}}{\sqrt{\frac{1-\beta_2}{1-\beta_2^t}}} \sqrt{\frac{1-\left( \frac{\beta_1^2}{\beta_2} \right)^t}{1-\frac{\beta_1^2}{\beta_2}}}
$$

这个不等式后面这一大坨就是一个常数，我们只要设定好 $\beta_1$ 和 $\beta_2$ 的值，就能计算出收敛上界了。但是在实际工作中，这个上界机会不会出现，因为根据柯西-施瓦茨不等式，有且仅有 $a_i \propto b_i$ 时才取等号，对应Adam优化器，仅仅

$$
\sqrt{\beta_2^{t-i}} g_i = \lambda \frac{\beta_1^{t-i}}{\sqrt{\beta_2^{t-i}}}
$$

即

$$
g_i=\lambda \left( \frac{\beta_1}{\beta_2} \right) ^{t-i}
$$

时达到上限，对应我们常用的 $\beta_1=0.9,\beta_2=0.999$，其理论上限为 7.270292。

工程界认为当系数衰减到小于 $\frac{\text{峰值}}{e} \approx 0.368 \times \text{峰值}$ 时，就表示这个项对系统作用几乎没有贡献了。

通过Momentum公式我们知道，参数 $\beta$ 是控制历史数据权重的，历史数据的权重是指数级别衰减，这个参数越大（越接近1）衰减越慢，历史数据 $x_i$ 的距离 $d$ 和权重 $w$ 的关系为

$$
w=\beta^{d-1}(1-\beta)
$$

权重初始峰值为 $1-\beta$，我们带入权重公式得到：

$$
\begin{aligned}
    & \beta^{d-1}(1-\beta) = \frac{1-\beta}{e} \\
    & \beta^{d-1} = \frac{1}{e} \\
    & d-1   = \log_\beta \frac{1}{e} \\
    & d-1   = \frac{\ln \frac{1}{e}}{\ln \beta} \\
    & d-1   = -\frac{1}{\ln \beta} \\
    & d     = 1- \frac{1}{\ln \beta}
\end{aligned}
$$

这个对数并不太好计算，所以在 $\beta \to 1$ 时，一般使用 $d \approx \frac{1}{1-\beta}$ 估算，这是一个负偏估计（估计值小于实际值），得到近似有效历史数据数量（有效步长 $n$）为：

| $\beta$ | 有效步长 | 距离为n时的权重 |
| ------- | -------- | --------------- |
| 0.9     | 10       | 0.0387          |
| 0.999   | 1000     | 0.000368        |

$$
\begin{aligned}
    \beta_1 &= 0.9 \\
    \beta_2 &= 0.999
\end{aligned}
$$

工程界的步数预估是不严谨的，但是可以让我们拍脑袋想出 $100 \le 1000$，而且留有余量（用前面的推导可以知道理论上界为 7.270292），工程方法也很值得我们学习。

## 自适应动量权重（Adamw）

在机器学习中，我们经常在Loss 中增加 L2正则化：

$$
\operatorname{Loss}=\operatorname{NLL}+\lambda \sum ||\theta_i||^2
$$

则针对某个参数 $\theta$ 的梯度有（求和可以让我们轻松剥离其他参数的影响）

$$
g=\frac{\partial \operatorname{NLL}}{\partial \theta}+2\lambda \theta
$$

为了方便，我把负对数似然对参数的偏导记为原始梯，用大写字母 $G$ 表示。

如果我们在Loss用正则化做权重抑制（weight decay），可以发现在Loss阶段看似累加了所有参数，但是一旦求导就变成了参数只对自己起作用。

> - 从MAP角度看，L2正则化是假设参数同分布且服从 $N(0,\sigma^2)$

如果我们用SGD更新参数，则有

$$
\theta_t=\theta_{t-1}-\eta G - 2 \eta \lambda \theta
$$

如果用Adam更新参数，则会让正则项的梯度也参与 $m$、$v$ 的计算，但是假如某个参数的正则惩罚项本来应该很大的，但是到了Adam中反而会被分母抑制，这就和我们引入正则惩罚的目的相背而行了。

人们基于这个问题，对Adam做了一些改进:

- 训练的Loss函数不能引入L2正则惩罚项
- 将正则惩罚放到优化器中

得到 Adamw 优化器

$$
\begin{aligned}
             m_t &= \beta_1 m_{t-1}+(1-\beta_1)g_t \\
             v_t &= \beta_2 v_{t-1}+(1-\beta_2)g_t^2 \\
       \hat{m}_t &= \frac{m_t}{1-\beta_1^t} \\
       \hat{v}_t &= \frac{v_t}{1-\beta_2^t} \\
    \theta_{t+1} &= \theta_{t} - \eta \frac{\hat{m}_t}{\sqrt{\hat{v}_t}+\epsilon}-2\lambda \eta \theta_t
\end{aligned}
$$

**注：**

1. 公式中的 $2\lambda$ 是一个超参，如果损失函数的正则惩罚项系数是 $\frac{\lambda}{2}$，则求导之后在优化器中写为 $\lambda$ ，看习惯，数学上是统一的
2. 如果强行在Loss中加上正则惩罚，会导致Adam方法计算的 $m$、$t$ 混入正则项，导致公式不干净，所以用Adamw的约定就是Loss只使用负对数似然

## 总结

| 方法     | 特性                                                       |
| -------- | ---------------------------------------------------------- |
| SGD      | 直接使用梯度更新                                           |
| Momentum | 根据历史梯度使用距离指数加权，得到等效梯度（大小和方向）   |
| AdaGrad  | 根据历史梯度变化量衰减有效学习率，变化越剧烈衰减越快       |
| RMSProp  | 使用动量法思想衰减学习率                                   |
| Adam     | 结合Momentum+RMSProp，同时调整等效梯度和等效学习率         |
| Adamw    | 通过对Loss函数的使用约定，在优化器中结合了Adam和L2正则优化 |
