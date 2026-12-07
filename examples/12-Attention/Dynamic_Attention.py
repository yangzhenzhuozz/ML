import random

# -----引入曲线绘制代码-----
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))
from util.TrainingPlotter import TrainingPlotter

# -----引入曲线绘制代码-----


import torch
from torch import Tensor
from torch.nn import functional as F

import math

torch.manual_seed(42)  # 固定随机种子以便复现


class Model:
    def __init__(self, mlp_depth: int, dimension: int) -> None:
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.sqrt_d_k = math.sqrt(dimension)
        self.q_encoder = [
            # 输入标量的权重+bias=2
            torch.rand(
                (dimension, 2), dtype=torch.float, device=self.device
            ).requires_grad_(),
        ] + [
            # 前一层输出向量的权重+bias=dimension+1
            torch.rand(
                (dimension, dimension + 1), dtype=torch.float, device=self.device
            ).requires_grad_()
            for _ in range(mlp_depth - 1)
        ]
        self.k_encoder = [
            # 输入标量的权重+bias=2
            torch.rand(
                (dimension, 2), dtype=torch.float, device=self.device
            ).requires_grad_(),
        ] + [
            # 前一层输出向量的权重+bias=dimension+1
            torch.rand(
                (dimension, dimension + 1), dtype=torch.float, device=self.device
            ).requires_grad_()
            for _ in range(mlp_depth - 1)
        ]
        self.decoder = [
            # 前一层输出向量的权重+bias=dimension+1
            torch.rand(
                (dimension, dimension + 1), dtype=torch.float, device=self.device
            ).requires_grad_()
            for _ in range(mlp_depth - 1)
        ] + [
            # 最终把输出向量收拢为一个标量
            torch.rand(
                (1, dimension + 1), dtype=torch.float, device=self.device
            ).requires_grad_()
        ]

        self.history_k: list[list[float]] = []
        self.history_v: list[list[float]] = []

    def forward(self, batch_x: list[float], batch_y: list[float] | None):

        # MLP的前向传播
        def mlp_forward(ls: list[Tensor], start_data: Tensor):
            last_output = start_data
            for layer in ls:
                linear = layer @ last_output
                last_output = F.tanh(linear)
                last_output = torch.cat(
                    (last_output, torch.ones_like(last_output[:1, :])), dim=0
                )
            return last_output

        with torch.set_grad_enabled(batch_y is not None):
            self.history_k.append(batch_x)
            q = mlp_forward(
                self.q_encoder,
                torch.tensor(
                    [[x for x in batch_x], [1 for x in batch_x]],  # 1是留给偏置使用
                    dtype=torch.float,
                    device=self.device,
                ).requires_grad_(),
            )
            k = mlp_forward(
                self.k_encoder,
                torch.tensor(
                    [
                        [[x][1] for x in batch_k] for batch_k in self.history_k
                    ],  # (n,2,b)
                    dtype=torch.float,
                    device=self.device,
                ).requires_grad_(),
            )

            return torch.tensor([])

    def train(self, xs: list[float], ys: list[float], learning_rate: float):
        out = self.forward(xs, ys)
        loss = F.mse_loss(
            out,
            torch.tensor([[[y]] for y in ys], dtype=torch.float, device=self.device),
        )
        loss.backward()
        # grad_normal: list[float] = []
        # with torch.no_grad():
        #     assert self.encoder.grad is not None
        #     assert self.decoder.grad is not None
        #     self.encoder -= learning_rate * self.encoder.grad
        #     self.decoder -= learning_rate * self.decoder.grad

        #     assert self.encoder.grad is not None
        #     assert self.decoder.grad is not None
        #     grad_normal.append(self.encoder.grad.norm().item())
        #     grad_normal.append(self.decoder.grad.norm().item())
        #     self.encoder.grad = None  # 清空梯度，避免下轮训练被累加
        #     self.decoder.grad = None  #
        # return loss, grad_normal


class Helper:
    @staticmethod
    def build(num_seqs: int = 100, seq_len: int = 50):
        # 形状: (num_seqs, seq_len)，每一行是一条序列，每一列是一个时间步
        xs_seqs = [[random.random() for _ in range(seq_len)] for _ in range(num_seqs)]
        ys_seqs = [[x * x for x in seq] for seq in xs_seqs]

        flat_ys = [y for seq in ys_seqs for y in seq]
        max_v = max(flat_ys)
        min_v = min(flat_ys)
        mean_base = (max_v + min_v) / 2
        mean_val = sum(flat_ys) / len(flat_ys)
        var_manual = sum((y - mean_val) ** 2 for y in flat_ys) / len(flat_ys)

        return {
            "xs_seqs": xs_seqs,  # [num_seqs][seq_len]
            "ys_seqs": ys_seqs,  # [num_seqs][seq_len]
            "mean_base": mean_base,
            "var_manual": var_manual,
        }

    @staticmethod
    def shuffle_sync(xs: list[float], ys: list[float]):
        # 1. 打包成样本对并随机打乱
        paired = list(zip(xs, ys))
        random.shuffle(paired)

        # 2. 拆包还原为同步打乱后的 xs 和 ys（处理空列表边界情况）
        if not paired:
            return [], []
        xs_shuffled, ys_shuffled = zip(*paired)
        return list(xs_shuffled), list(ys_shuffled)


learning_rate = 0.3
para = Helper.build(num_seqs=5, seq_len=50)

plotter = TrainingPlotter(
    title="测试模型",
    depth=2,
    hlines=[
        (para["mean_base"], "red", "中值"),
        (para["var_manual"], "orange", "样本方差"),
    ],
)

xs_seqs, ys_seqs = para["xs_seqs"], para["ys_seqs"]

model = Model(5, 128)

# 100个序列走50个时间步
for t in range(len(xs_seqs[0])):
    xs_t = [seq[t] for seq in xs_seqs]
    ys_t = [seq[t] for seq in ys_seqs]
    loss, grad_normal = model.train(xs_t, ys_t, learning_rate)
    plotter.update(t + 1, loss.item(), grad_normal)

input("按任意键结束")
