import readline  # 导入此模块会自动接管 input() 并启用历史记录

from TrainingPlotter import TrainingPlotter

from typing import Sequence, cast

import time

import torch
from torch import Tensor
from torch.nn import functional as F
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter
from math import log, e, pow

torch.manual_seed(42)  # 固定随机种子以便复现


class RNN:
    def __init__(self, encoding_space: int, depth=2, width=2):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.depth = depth

        self.width = width

        self.encoding_space = encoding_space

        def init_layer(shape: Sequence[int]):
            # 参数直接建在目标设备上，避免后面反复 .to(device)
            return (torch.randn(shape, device=self.device) * 0.1).requires_grad_()

        # +1是让下一层的偏置bias生效
        self.out_layer = init_layer(
            (self.encoding_space, width + 1)
        )  # 输出层是一个encoding_space行向量

        # 每个矩阵的行分别是神经元的权重+偏置
        # 第一行个隐藏层因为只有一个输入向量，所以是width+8（encoding_space个权重(one-hot编码)+一个偏置+自己的反馈）
        # 后面隐藏层每行需要前一层的所有输入权重+一个偏置+自己反馈
        # +1是让下一层的偏置bias生效
        self.hidden_layers: list[Tensor] = [
            init_layer((width, self.encoding_space + 1 + width)),
            *[init_layer((width, width + 1 + width)) for _ in range(depth - 1)],
        ]

    def encoding(self, data: list[int]) -> Tensor:
        return F.one_hot(
            torch.tensor(
                data,
                dtype=torch.long,
                device=self.device,
            ),
            num_classes=self.encoding_space,
        ).t()

    def forward(
        self, x_list: list[list[int]], y_list: list[list[int]] | None = None
    ) -> Tensor:
        with torch.set_grad_enabled(y_list is not None):
            # 初始化各隐藏层上一次的输出
            last_output: list[Tensor] = [
                torch.zeros(self.width, len(x_list), device=self.device)
                for _ in range(self.depth)
            ]

            # 整个窗口的梯度
            total_loss: Tensor | None = None

            # 训练时保存每一个时刻的推导结果，推理时表示最终输出
            out: Tensor | None = None

            if y_list is not None:
                total_loss = torch.tensor(0.0, device=self.device)

            for data_idx in range(len(x_list[0])):
                encoding_vec = self.encoding([seq[data_idx] for seq in x_list])

                # 补1可以用于偏置，得到这样一个列向量 [[x_n][1]]，当前层的输入

                layer_input = torch.cat(
                    [
                        encoding_vec,
                        torch.ones_like(encoding_vec[:1, :], device=self.device),
                    ],
                    dim=0,
                )

                for l_idx in range(self.depth):

                    # 组装前一层输出和当前层上一次输出
                    lastOut = last_output[l_idx]
                    cat = torch.cat([lastOut, layer_input], dim=0)

                    layer = self.hidden_layers[l_idx]

                    inner_output = layer @ cat  # 矩阵计算

                    layer_output = F.tanh(inner_output)  # 激活函数

                    last_output[l_idx] = layer_output  # 缓存本次输出

                    # 在结果后面补一个标量1作为下一层输入，1用于偏置计算
                    layer_input = torch.cat(
                        [
                            layer_output,
                            torch.ones_like(layer_output[:1, :], device=self.device),
                        ],
                        dim=0,
                    )

                if y_list is not None:
                    # 输出层使用线性激活函数（现在系数暂时为1）
                    inner_linear = self.out_layer @ layer_input  # 线性部分
                    out = F.softmax(inner_linear, dim=0)  # 激活函数
                    target = self.encoding(
                        [str[data_idx] for str in y_list]
                    )  # 对输出编码
                    selected = out * target  # 逐元素相乘，保留正确字符对应的概率
                    prob = selected.sum(dim=0)  # 累加得到正确字符的概率
                    loss = -torch.log(prob)  #  负对数
                    assert total_loss is not None
                    total_loss = total_loss + loss
                elif data_idx == len(x_list[0]) - 1:
                    # 推理的时候，暂时不需要输出中间结果
                    # 输出层使用线性激活函数（现在系数暂时为1）
                    inner_linear = self.out_layer @ layer_input  # 线性部分
                    out = F.softmax(inner_linear, dim=0)  # 激活函数

            if y_list is not None:
                assert total_loss is not None
                return total_loss.sum()
            else:
                assert out is not None
                return out

    def train(self, xs: list[list[int]], ys: list[list[int]], learning_rate=0.05):
        total_loss = cast(Tensor, self.forward(xs, ys))

        # 平均loss
        avg_loss = total_loss / (len(xs) * len(xs[0]))

        avg_loss.backward()  # 反向传播

        with torch.no_grad():  # 关闭求导系统（别让计算图继续记录梯度的推导了）
            # 开始刷新参数
            assert self.out_layer.grad is not None
            self.out_layer -= learning_rate * self.out_layer.grad
            self.out_layer.grad = None  # 清空梯度，避免下轮训练被累加
            grad_normal = []
            for layer in self.hidden_layers:
                assert layer.grad is not None
                grad_normal.append(layer.grad.norm().item())
                layer -= learning_rate * layer.grad
                layer.grad = None  # 清空梯度，避免下轮训练被累加

        return avg_loss.item(), grad_normal


class MathHelper:
    @staticmethod
    def ln(x: float):
        return log(x) / log(e)

    @staticmethod
    def info(p: float):
        return 0 if p == 0 else -MathHelper.ln(p)

    @staticmethod
    def Entropy(ps: list[float]):
        return sum([p * MathHelper.info(p) for p in ps])


class DataHelper:
    @staticmethod
    def circular_slice(
        data: list[int], width: int, start=0, step: int | None = None
    ) -> list[list[int]]:
        if not data:
            return []

        if width <= 0:
            raise ValueError("width must be positive")

        if step is None:
            step = width

        if step <= 0:
            raise ValueError("step must be positive")

        n = len(data)
        start %= n

        # 从 start 位置开始旋转列表
        data = data[start:] + data[:start]

        # 环形切片
        result: list[list[int]] = []

        for i in range(0, n, step):
            result.append([data[(i + j) % n] for j in range(width)])

        return result

    @staticmethod
    def build(text: str, seq_len=10):
        # 每种字符数量
        counts = dict(Counter(text))

        # 编号 -> 次数
        id_counts: list[int] = list(counts.values())

        # 编号 -> 字符
        id_to_char: list[str] = list(counts.keys())

        # 字符 -> 编号
        char_to_id: dict[str, int] = {char: idx for idx, char in enumerate(id_to_char)}

        # 均匀分布熵
        entropy_unif = MathHelper.Entropy([1 / len(id_to_char)] * len(id_to_char))

        # 边际熵
        entropy_edge = MathHelper.Entropy([count / len(text) for count in id_counts])

        # 文本转换为数字序列
        data = [char_to_id[char] for char in text]

        # 构建训练数据
        xs = DataHelper.circular_slice(data, seq_len)
        ys = DataHelper.circular_slice(data, seq_len, start=1)

        return {
            "xs": xs,
            "ys": ys,
            "char_to_id": char_to_id,
            "id_to_char": id_to_char,
            "entropy_unif": entropy_unif,
            "entropy_edge": entropy_edge,
        }


def main():
    train_data = DataHelper.build("aababcabcd", seq_len=10)

    rnn = RNN(len(train_data["char_to_id"]), depth=5, width=5)

    plotter = TrainingPlotter(
        depth=rnn.depth,
        hlines=[
            (train_data["entropy_unif"], "red", "Uniform Entropy"),
            (train_data["entropy_edge"], "orange", "Edge Entropy"),
        ],
    )
    for epoch in range(500):
        epoch_loss, grad_normal = rnn.train(
            train_data["xs"], train_data["ys"], learning_rate=0.2
        )

        plotter.update(epoch + 1, epoch_loss, grad_normal)

    plotter.show()

    while True:
        text = input()
        n = 1
        for _ in range(n):
            ret_tensor = rnn.forward([[train_data["char_to_id"][ch] for ch in text]])
            probability = ret_tensor.detach().flatten().tolist()
            ch_list = sorted(
                [(train_data["id_to_char"][id], p) for id, p in enumerate(probability)],
                key=lambda x: x[1],
                reverse=True,
            )  # 使用概率排序
            print(ch_list)
            print(f'"{text}"的下一个字符：{ch_list[0][0]}')
            text += ch_list[0][0]
        plt.pause(0.05)


if __name__ == "__main__":
    main()
