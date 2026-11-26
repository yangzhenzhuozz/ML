import readline  # 导入此模块会自动接管 input() 并启用历史记录

import re

from typing import Sequence, cast

import time

import torch
from torch import Tensor
from torch.nn import functional as F
import matplotlib.pyplot as plt
import numpy as np

from math import log, e, pow

torch.manual_seed(42)  # 固定随机种子以便复现

"""
将26个字母和空格使用one-hot编码，输入小说种的文本训练，然后测试模型是否能输出单词或者句子
"""


class RNN:
    def __init__(self, depth=2, width=2):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.depth = depth

        self.width = width

        self.encoding_space = 27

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

    def encoding(self, str: list[str]) -> Tensor:
        """
        把字符串变成一个二阶one-hot编码张量（列向量）
        """

        return F.one_hot(
            torch.tensor(
                [
                    self.encoding_space - 1 if s[0] == " " else ord(s[0]) - ord("a")
                    for s in str
                ],
                dtype=torch.long,
                device=self.device,
            ),
            num_classes=self.encoding_space,
        ).t()

    def decoding(self, t: Tensor) -> list[tuple[str, float]]:
        """
        将概率张量（27x1）解码为 (字符, 概率) 列表，按概率从高到低排序
        """
        probs = t.detach().flatten().tolist()  # (encoding_space,) 的一维概率列表

        result: list[tuple[str, float]] = []
        for idx, p in enumerate(probs):
            # 0~25 对应 a~z，26 对应空格
            ch = " " if idx == self.encoding_space - 1 else chr(ord("a") + idx)
            result.append((ch, float(p)))

        # 按概率从高到低排序后返回
        return sorted(result, key=lambda kv: kv[1], reverse=True)

    def forward(self, x_list: list[str], y_list: list[str] | None = None) -> Tensor:
        """
        要求str_list中的每组数据都必须
        """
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
                encoding_vec = self.encoding([str[data_idx] for str in x_list])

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

    def train(self, xs: list[str], ys: list[str], learning_rate=0.05):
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


class Helper:

    cleaned: str
    entropy_unif = 0
    entropy_edge = 0
    class_type = 27

    def __init__(self) -> None:
        self.entropy_unif = Helper.Entropy([1 / self.class_type] * self.class_type)

    @staticmethod
    def probs_to_markdown(
        probs: list[float], as_percent: bool = True, sort_by_prob: bool = False
    ) -> str:
        """将长度为 27 的概率列表转换为竖向 Markdown 表格字符串"""
        if len(probs) != 27:
            raise ValueError(f"概率列表长度必须为 27，当前长度为 {len(probs)}")

        headers = [chr(i + ord("a")) if i != 26 else "space" for i in range(27)]
        pairs = list(zip(headers, probs))

        # 如果开启排序，则按概率值（元组的第 2 个元素 x[1]）降序排列
        if sort_by_prob:
            pairs.sort(key=lambda x: x[1], reverse=True)

        lines = ["| 字符 | 概率 |", "| :--- | ---: |"]
        for char, p in pairs:
            val = f"{p * 100:.2f}%" if as_percent else f"{p:.4f}"
            lines.append(f"| {char} | {val} |")

        return "\n".join(lines)

    def build_char_chunks(
        self,
        template: str,
        n: int,
    ) -> tuple[list[str], list[str]]:

        tmp = re.sub(r"[^a-zA-Z]+", " ", template).lower()
        self.cleaned = re.sub(r" +", " ", tmp).strip()

        times = [0] * self.class_type
        for s in self.cleaned:
            code = self.class_type - 1 if s == " " else ord(s) - ord("a")
            times[code] += 1
        frequency = [num / len(self.cleaned) for num in times]

        self.entropy_edge = Helper.Entropy(frequency)

        xs: list[str] = []
        ys: list[str] = []
        for i in range(n):
            xs.append(self.cleaned[0 : len(self.cleaned) - 1])
            ys.append(self.cleaned[1 : len(self.cleaned)])

        return xs, ys

    def build_char_chunks_file(
        self, path: str, seq_len: int, step: int | None = None
    ) -> tuple[list[str], list[str]]:
        """
        从已清洗文本生成对齐的 (xs, ys)，满足 ys[i][t] == cleaned[start + t + 1]
        - seq_len: 窗口大小
        - step: 窗口滑动步长，默认等于 seq_len（无重叠）
        """
        s = ""
        with open(path, encoding="utf-8") as file:
            s = file.read()
        tmp = re.sub(r"[^a-zA-Z]+", " ", s).lower()
        self.cleaned = re.sub(r" +", " ", tmp).strip()

        times = [0] * self.class_type
        for s in self.cleaned:
            code = self.class_type - 1 if s == " " else ord(s) - ord("a")
            times[code] += 1
        frequency = [num / len(self.cleaned) for num in times]

        self.entropy_edge = Helper.Entropy(frequency)

        if step is None:
            step = seq_len

        xs: list[str] = []
        ys: list[str] = []

        # 需要 seq_len + 1 个字符才能凑齐完整输入和最后一个目标字符
        max_start = len(self.cleaned) - (seq_len + 1)
        for start in range(0, max_start + 1, step):
            xs.append(self.cleaned[start : start + seq_len])
            ys.append(self.cleaned[start + 1 : start + seq_len + 1])

        return xs, ys

    @staticmethod
    def ln(x: float):
        return log(x) / log(e)

    @staticmethod
    def info(p: float):
        return 0 if p == 0 else -Helper.ln(p)

    @staticmethod
    def Entropy(ps: list[float]):
        return sum([p * Helper.info(p) for p in ps])


class TrainingPlotter:
    """将 Loss 与多条梯度范数曲线整合到单窗口中，支持实时刷新与鼠标悬停显示数值"""

    def __init__(
        self,
        grad_labels: list[str],
        hlines: list[tuple[float, str, str]] | None = None,
        title: str = "训练监控",
        figsize: tuple[float, float] = (10, 7),
    ):
        """
        grad_labels: 各条梯度曲线的名称，如 ["第1层梯度范数", "第2层梯度范数", "第3层梯度范数"]
        hlines: Loss 图上的水平参考线列表，每项为 (y值, 颜色, 图例名)
        """
        self.grad_labels = grad_labels
        self.steps: list[int] = []
        self.loss_history: list[float] = []
        self.grad_history: list[list[float]] = [[] for _ in grad_labels]

        plt.ion()
        self.fig, (self.ax_loss, self.ax_grad) = plt.subplots(
            2, 1, figsize=figsize, sharex=True, num=title
        )

        # 上图：Loss
        (self.loss_line,) = self.ax_loss.plot([], [], label="Loss", color="tab:blue")
        for y_val, color, label in hlines or []:
            self.ax_loss.axhline(y=y_val, color=color, linestyle="--", label=label)
        self.ax_loss.set_title(title)
        self.ax_loss.set_ylabel("平均交叉熵损失")
        self.ax_loss.legend(loc="upper right")
        self.ax_loss.grid(True)

        # 下图：各层梯度范数
        self.grad_lines = [
            self.ax_grad.plot([], [], label=name)[0] for name in grad_labels
        ]
        self.ax_grad.set_xlabel("step")
        self.ax_grad.set_ylabel("梯度范数")
        self.ax_grad.legend(loc="upper right")
        self.ax_grad.grid(True)

        self._annotations = {
            ax: self._make_annotation(ax) for ax in (self.ax_loss, self.ax_grad)
        }
        self._cid = self.fig.canvas.mpl_connect("motion_notify_event", self._on_move)

        self.fig.tight_layout()
        self.fig.show()

    @staticmethod
    def _make_annotation(ax):
        ann = ax.annotate(
            "",
            xy=(0, 0),
            xytext=(12, 12),
            textcoords="offset points",
            bbox=dict(
                boxstyle="round,pad=0.35",
                fc="#fffbe6",
                ec="#d48806",
                lw=1,
                alpha=0.95,
            ),
            arrowprops=dict(arrowstyle="->", color="#d48806", lw=0.8),
        )
        ann.set_visible(False)
        return ann

    def _on_move(self, event):
        if (
            event.inaxes not in self._annotations
            or event.xdata is None
            or event.ydata is None
        ):
            changed = False
            for ann in self._annotations.values():
                if ann.get_visible():
                    ann.set_visible(False)
                    changed = True
            if changed:
                self.fig.canvas.draw_idle()
            return

        ax = event.inaxes
        ann = self._annotations[ax]
        mouse_px = ax.transData.transform((event.xdata, event.ydata))

        lines = [self.loss_line] if ax is self.ax_loss else self.grad_lines
        best_match = None
        min_dist_px = 18.0

        for line in lines:
            xs = line.get_xdata()
            ys = line.get_ydata()
            if len(xs) == 0:
                continue

            pts_px = ax.transData.transform(np.column_stack([xs, ys]))
            dists = np.hypot(pts_px[:, 0] - mouse_px[0], pts_px[:, 1] - mouse_px[1])
            idx = int(np.argmin(dists))

            if dists[idx] < min_dist_px:
                min_dist_px = float(dists[idx])
                best_match = (line.get_label(), xs[idx], ys[idx])

        if best_match is not None:
            label, x_val, y_val = best_match
            ann.xy = (x_val, y_val)
            ann.set_text(f"{label}\nstep: {int(x_val)}\nvalue: {y_val:.6f}")
            ann.set_visible(True)
        elif ann.get_visible():
            ann.set_visible(False)

        self.fig.canvas.draw_idle()

    def update(
        self, step: int, loss: float, grad_norms: list[float], redraw: bool = True
    ):
        """记录一步指标，并按需刷新图表"""
        self.steps.append(step)
        self.loss_history.append(loss)
        for i, g in enumerate(grad_norms):
            self.grad_history[i].append(g)

        if not redraw:
            return

        self.loss_line.set_data(self.steps, self.loss_history)
        self.ax_loss.relim()
        self.ax_loss.autoscale_view()

        for i, line in enumerate(self.grad_lines):
            line.set_data(self.steps, self.grad_history[i])
        self.ax_grad.relim()
        self.ax_grad.autoscale_view()

        self.fig.canvas.draw_idle()
        plt.pause(0.01)

    def finish(self):
        """训练结束后切回交互阻塞状态，保持窗口可悬停查看"""
        self.loss_line.set_data(self.steps, self.loss_history)
        self.ax_loss.relim()
        self.ax_loss.autoscale_view()
        for i, line in enumerate(self.grad_lines):
            line.set_data(self.steps, self.grad_history[i])
        self.ax_grad.relim()
        self.ax_grad.autoscale_view()
        self.fig.canvas.draw_idle()

        plt.ioff()
        plt.show(block=False)


def main():
    rnn = RNN(depth=5, width=5)
    
    print(f"训练设备: {rnn.device}")

    helper = Helper()

    # x_str, y_str = helper.build_char_chunks("aaaa", n=1000)
    x_str, y_str = helper.build_char_chunks_file("data.txt", seq_len=20)

    plotter = TrainingPlotter(
        grad_labels=[f"第{i+1}层梯度范数" for i in range(rnn.depth)],
        hlines=[
            (helper.entropy_unif, "red", "均匀分布熵"),
            (helper.entropy_edge, "orange", "标签边际熵"),
        ],
    )

    plot_every = 1
    max_epoch = 500
    for epoch in range(max_epoch):
        start = time.perf_counter()
        epoch_loss, grad_normal = rnn.train(x_str, y_str, learning_rate=0.3)

        should_draw = (
            (epoch + 1) % plot_every == 0 or epoch == 0 or epoch == max_epoch - 1
        )
        plotter.update(epoch + 1, epoch_loss, grad_normal, redraw=should_draw)

        print(f"训练完成{epoch+1}轮 耗时 {time.perf_counter() - start:.2f}s")

    plotter.finish()

    while True:
        text = input()
        n = 1
        for _ in range(n):
            ret = rnn.forward([text])
            print(
                helper.probs_to_markdown(
                    ret.detach().flatten().tolist(), sort_by_prob=True
                )
            )
            ch, p = rnn.decoding(ret)[0]
            print(f'"{text}"的下一个字符：{ch}')
            text += ch
        plt.pause(0.05)


if __name__ == "__main__":
    main()
