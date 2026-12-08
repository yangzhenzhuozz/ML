import matplotlib.pyplot as plt
from matplotlib.axes import Axes


class TrainingPlotter:
    def __init__(
        self,
        depth: int = 0,  # 默认 0，表示关闭梯度监控，只画 Loss
        hlines: list[tuple[float, str, str]] | None = None,
        title="Training Monitor",
    ):
        plt.ion()

        self.steps: list[int] = []
        self.losses: list[float] = []
        self.ax2: Axes | None = None

        if depth > 0:
            self.grads: list[list[float]] = [[] for _ in range(depth)]
            self.fig, (self.ax1, self.ax2) = plt.subplots(
                2, 1, figsize=(10, 7), num=title
            )
        else:
            self.grads = []
            self.fig, self.ax1 = plt.subplots(1, 1, figsize=(10, 4), num=title)

        # Loss
        (self.loss_line,) = self.ax1.plot([], [], label="Loss")

        # 水平参考线
        for value, color, label in hlines or []:
            self.ax1.axhline(y=value, color=color, linestyle="--", label=label)

        self.ax1.set_ylabel("Loss")
        if self.ax2 is None:
            self.ax1.set_xlabel("Step")
        self.ax1.legend()
        self.ax1.grid(True)

        # Gradients（直接用 self.ax2 is not None 判断，类型检查器会自动识别）
        if self.ax2 is not None:
            self.grad_lines = [
                self.ax2.plot([], [], label=f"Layer {i+1}")[0] for i in range(depth)
            ]
            self.ax2.set_xlabel("Step")
            self.ax2.set_ylabel("Gradient Norm")
            self.ax2.legend()
            self.ax2.grid(True)
        else:
            self.grad_lines = []

        self.fig.tight_layout()
        self.fig.show()

        self.annotation = self.ax1.annotate(
            "",
            xy=(0, 0),
            xytext=(10, 10),
            textcoords="offset points",
            bbox=dict(boxstyle="round", fc="white"),
        )
        self.annotation.set_visible(False)

        self.fig.canvas.mpl_connect("motion_notify_event", self._on_hover)

    def update(
        self, step: int, loss: float, grad_norms: list[float] | None = None
    ):
        self.steps.append(step)
        self.losses.append(loss)

        self.loss_line.set_data(self.steps, self.losses)
        self.ax1.relim()
        self.ax1.autoscale_view()

        # 同样用 self.ax2 is not None 收窄类型
        if self.ax2 is not None:
            if grad_norms is None or len(grad_norms) != len(self.grads):
                raise ValueError(
                    f"grad_norms 长度与初始化的 depth ({len(self.grads)}) 不一致"
                )
            for history, value in zip(self.grads, grad_norms):
                history.append(value)

            for line, history in zip(self.grad_lines, self.grads):
                line.set_data(self.steps, history)

            self.ax2.relim()
            self.ax2.autoscale_view()

        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()

    def _on_hover(self, event):
        if event.inaxes != self.ax1 or event.xdata is None:
            self.annotation.set_visible(False)
            self.fig.canvas.draw_idle()
            return

        if not self.steps:
            return

        idx = min(
            range(len(self.steps)), key=lambda i: abs(self.steps[i] - event.xdata)
        )

        self.annotation.xy = (self.steps[idx], self.losses[idx])
        self.annotation.set_text(
            f"Step: {self.steps[idx]}\nLoss: {self.losses[idx]:.6f}"
        )
        self.annotation.set_visible(True)
        self.fig.canvas.draw_idle()

    def show(self):
        plt.ioff()
        plt.show()
