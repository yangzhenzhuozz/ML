import random

# -----引入曲线绘制代码-----
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))
from util.TrainingPlotter import TrainingPlotter

# -----引入曲线绘制代码-----

import math

import torch
from torch import Tensor
from torch.nn import functional as F

torch.manual_seed(42)  # 固定随机种子以便复现


class Model:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    mlp_layers: list[Tensor] = []
    out_layer: Tensor
    history: Tensor

    def __init__(self, width: int, depth: int, history: list[float]) -> None:
        """
        MLP的参数矩阵结构：
        每一行为 ω_n,b
        """

        # 第一层只接受1个输入标量，每一行为变量权重+bias=2
        self.mlp_layers.append(
            (torch.rand((width, 2), device=self.device) * 0.1).requires_grad_()
        )
        for _ in range(depth - 1):
            # 后面层是前一层的输出（width），每一行为前一层输出权重+bias=width+1
            self.mlp_layers.append(
                (
                    torch.rand((width, width + 1), device=self.device) * 0.1
                ).requires_grad_()
            )

        # 输出层需要weight_length行权重+偏置
        self.mlp_layers.append(
            torch.rand((len(history), width + 1), device=self.device).requires_grad_()
        )

        self.history = torch.tensor(history, dtype=torch.float, device=self.device)[
            None, :
        ].t()

    def forward(
        self,
        input: list[float],
        train_output: list[float] | None = None,
    ):
        with torch.set_grad_enabled(train_output is not None):
            last_layer_output = torch.tensor(
                [input], dtype=torch.float, device=self.device
            )  # 列向量
            for idx, layer in enumerate(self.mlp_layers):
                # 后面补1用于bias计算
                layer_input = torch.cat(
                    [last_layer_output, torch.ones_like(last_layer_output[:1, :])],
                    dim=0,
                )

                linear = layer @ layer_input  # 线性层

                # 不是最后一层就用激活函数
                if idx < len(self.mlp_layers) - 1:
                    last_layer_output = F.tanh(linear)
                else:
                    last_layer_output = linear

            weight_martrix = F.softmax(last_layer_output, dim=0)  # 每一列归一化

            output = weight_martrix.t() @ self.history  # 点积，得到列向量

            # 如果是在训练，就统计一个Loss
            if train_output is not None:
                loss = F.mse_loss(
                    output, torch.tensor(train_output, device=self.device)[None, :].t()
                )
                return loss
            else:
                return output

    def train(self, xs: list[float], ys: list[float], learning_rate=0.2):
        loss = self.forward(xs, ys)
        loss.backward()
        grad_normal = []
        with torch.no_grad():  # 关闭求导系统
            for layer in self.mlp_layers:
                assert layer.grad is not None
                grad_normal.append(layer.grad.norm().item())
                layer -= learning_rate * layer.grad
                layer.grad = None  # 清空梯度，避免下轮训练被累加
        return loss.item(), grad_normal


class Helper:
    @staticmethod
    def build(length: int):
        xs = [random.random() for _ in range(length)]
        ys = [x * x for x in xs]
        max_v = max(ys)
        min_v = min(ys)
        mean_base = (max_v + min_v) / 2
        mean_val = sum(ys) / len(ys)
        var_manual = sum((x - mean_val) ** 2 for x in ys) / len(ys)
        ref = [(i / length) ** 2 for i in range(length)]
        return {
            "xs": xs,
            "ys": ys,
            "mean_base": mean_base,
            "var_manual": var_manual,
            "ref": ref,
        }


para = Helper.build(100)

width = 128
depth = 2

model = Model(width, depth, para["ref"])


plotter = TrainingPlotter(
    title="测试模型",
    depth=depth,
    hlines=[
        (para["mean_base"], "red", "中值"),
        (para["var_manual"], "orange", "样本方差"),
    ],
)

for epoch in range(500):
    epoch_loss, grad_normal = model.train(para["xs"], para["ys"], learning_rate=0.3)
    plotter.update(epoch + 1, epoch_loss, grad_normal)

input()
