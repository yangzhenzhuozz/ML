import random

# -----引入曲线绘制代码-----
from pathlib import Path
import sys
from typing import Sequence

sys.path.append(str(Path(__file__).resolve().parent.parent))
from util.TrainingPlotter import TrainingPlotter

# -----引入曲线绘制代码-----


import torch
from torch import SymInt, Tensor, dtype, layout
from torch.nn import functional as F


import math

torch.manual_seed(42)  # 固定随机种子以便复现


class Helper:
    @staticmethod
    def build(num_seqs: int = 5, seq_len: int = 50, scaler=1):
        # 形状: (num_seqs, seq_len)，每一行是一条序列，每一列是一个时间步
        xs_seqs = [
            [random.random() * scaler for _ in range(seq_len)] for _ in range(num_seqs)
        ]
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


class Adam:
    def __init__(self, ts: Sequence[Tensor]) -> None:
        self.beta1 = 0.9
        self.beta2 = 0.999
        self.rn = 1e-3

        self.t = 0
        self.ts = ts
        self.num = len(ts)
        self.m = [torch.zeros_like(x) for x in ts]
        self.v = [torch.zeros_like(x) for x in ts]

    def zero(self):
        self.t = 0
        for t in self.m:
            t.zero_()
        for t in self.v:
            t.zero_()

    def zero_grad(self):
        for t in self.ts:
            if t.grad is not None:
                t.grad.zero_()

    def step(self):
        with torch.no_grad():
            self.t += 1
            eta = self.rn
            t = self.t
            epsilon = 1e-8
            beta1 = self.beta1
            beta2 = self.beta2
            for idx in range(self.num):
                tensor = self.ts[idx]
                grad = tensor.grad
                m = self.m[idx]
                v = self.v[idx]

                assert grad is not None
                m = m * beta1 + grad * (1 - beta1)
                v = v * beta2 + grad**2 * (1 - beta2)
                self.m[idx] = m
                self.v[idx] = v

                _m = m / (1 - beta1**t)
                _v = v / (1 - beta2**t)

                tensor -= eta * (_m / (_v.sqrt() + epsilon))


class Model:
    def __init__(self, mlp_depth: int, dimension: int) -> None:
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.sqrt_d_k = math.sqrt(dimension)

        def r_tensor(size: Sequence[int | SymInt]):
            return (
                torch.rand(
                    size,
                    dtype=torch.float,
                    device=self.device,
                )
                * 0.2
                - 0.1
            ).requires_grad_()

        def init_mlp(depth):
            # 前一层输出向量的权重+bias=dimension+1
            return [r_tensor((1, dimension, dimension + 1)) for _ in range(depth)]

        self.embeding_mlp = [
            # 输入标量的权重+bias=2
            r_tensor((1, dimension, 2))
        ] + init_mlp(mlp_depth - 1)

        self.output_mlp = init_mlp(mlp_depth - 1) + [r_tensor((1, 1, dimension + 1))]

        self.q_mlp = init_mlp(mlp_depth)
        self.k_mlp = init_mlp(mlp_depth)
        self.v_mlp = init_mlp(mlp_depth)

        self.adam = torch.optim.Adam(
            self.embeding_mlp + self.output_mlp + self.q_mlp + self.k_mlp + self.v_mlp
        )

        self.history_x: Tensor | None = None

    def forward(self, batch_x: list[float], training=False):
        """
        b 批次大小
        d 向量维度
        n 序列长度
        (b,d,n)
        """

        # MLP的前向传播
        def mlp_forward(ls: list[Tensor], start_data: Tensor):
            last_output = start_data
            for layer in ls:
                last_output = torch.cat(
                    (last_output, torch.ones_like(last_output[:, :1, :])), dim=1
                )
                linear = layer @ last_output
                last_output = F.tanh(linear)
            return last_output

        with torch.set_grad_enabled(training):
            input_scalar_tensor = torch.tensor(
                [[[layer]] for layer in batch_x],
                dtype=torch.float,
                device=self.device,
            ).requires_grad_()
            if self.history_x is None:
                self.history_x = input_scalar_tensor
            else:
                self.history_x = torch.cat((self.history_x, input_scalar_tensor), dim=2)

            h = mlp_forward(self.embeding_mlp, input_scalar_tensor)

            # q (1,d,b)
            q = mlp_forward(self.q_mlp, h)

            # k (n,d,b)
            k_vecs = mlp_forward(self.embeding_mlp, self.history_x)
            k = mlp_forward(self.k_mlp, k_vecs)

            v_vecs = mlp_forward(self.embeding_mlp, self.history_x)
            v = mlp_forward(self.v_mlp, v_vecs)
            # torch自动广播
            # 点积/sqrt_d_k，然后归一化
            # weight (n)
            logits = (k * q).sum(keepdim=True, dim=1) / self.sqrt_d_k
            weight = F.softmax(logits, dim=2)

            # 用权重混合v向量
            mix = (v * weight).sum(keepdim=True, dim=2)

            # 用MLP把向量转换成标量
            out_vec = mlp_forward(self.output_mlp[:-1], mix)
            # 最后一步不用激活函数，直接使用标量输出
            out_vec = torch.cat((out_vec, torch.ones_like(out_vec[:, :1, :])), dim=1)
            out = self.output_mlp[-1:][0] @ out_vec

            return out, logits, weight

    def train(self, xs: list[float], ys: list[float], learning_rate: float):
        out, logits, weight = self.forward(xs, True)
        loss = F.mse_loss(
            out,
            torch.tensor([[[y]] for y in ys], dtype=torch.float, device=self.device),
        )
        loss.backward()
        self.adam.step()
        self.adam.zero_grad()
        grad_normal = []
        return loss, logits, weight, grad_normal


para = Helper.build(num_seqs=5, seq_len=20, scaler=1)

depth = 2

plotter = TrainingPlotter(
    title="测试模型",
    hlines=[
        (para["mean_base"], "red", "中值"),
        (para["var_manual"], "orange", "样本方差"),
    ],
)

xs_seqs, ys_seqs = para["xs_seqs"], para["ys_seqs"]


model = Model(depth, 32)
epochs = 100
step = 1
for epoch in range(epochs):

    model.history_x = None
    weight = None
    logits = None

    for t in range(len(xs_seqs[0])):
        xs_t = [seq[t] for seq in xs_seqs]
        ys_t = [seq[t] for seq in ys_seqs]
        loss, logits, weight, grad_normal = model.train(xs_t, ys_t, learning_rate=0.01)
        plotter.update(step, loss.item())
        step += 1

input("按任意键结束")
