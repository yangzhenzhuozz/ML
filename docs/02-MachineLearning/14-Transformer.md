# Transformer

在《Attention is all you need》之前，attention一般都是用在RNN或者CNN中的某一个环节作为辅助模块，人们在生成seq2seq的时候，往往还是用RNN做模型主体。但是通过Attention章节的学习，我们知道注意力机制+位置编码已经具有处理序列的能力。RNN在处理序列的时候，必须按照时间步依次处理 $t_1,t_2,\dots,t_n$ 的输入，在训练和推理的时候，都无法高效的利用GPU的并行处理能力。所以虽然RNN设计的很符合人类对序列的直觉，但是无法利用现有硬件能力，造成其表现很一般，而Attention结构可以利用GPU的并行计算能力处理序列。《Attention is all you need》这篇论文完全舍弃了RNN，开创了大模型的新时代。
