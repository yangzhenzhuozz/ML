import matplotlib.pyplot as plt


class TrainingPlotter:
    def __init__(
        self,
        depth: int,
        hlines: list[tuple[float, str, str]] | None = None,
        title="Training Monitor",
    ):
        plt.ion()

        self.steps = []
        self.losses = []
        self.grads = [[] for _ in range(depth)]

        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(10, 7), num=title)

        # Loss
        (self.loss_line,) = self.ax1.plot([], [], label="Loss")

        # 水平参考线
        for value, color, label in hlines or []:
            self.ax1.axhline(y=value, color=color, linestyle="--", label=label)

        self.ax1.set_ylabel("Loss")
        self.ax1.legend()
        self.ax1.grid(True)

        # Gradients
        self.grad_lines = [
            self.ax2.plot([], [], label=f"Layer {i+1}")[0] for i in range(depth)
        ]

        self.ax2.set_xlabel("Step")
        self.ax2.set_ylabel("Gradient Norm")
        self.ax2.legend()
        self.ax2.grid(True)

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

    def update(self, step: int, loss: float, grad_norms: list[float]):
        self.steps.append(step)
        self.losses.append(loss)

        for history, value in zip(self.grads, grad_norms):
            history.append(value)

        self.loss_line.set_data(self.steps, self.losses)

        self.ax1.relim()
        self.ax1.autoscale_view()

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
