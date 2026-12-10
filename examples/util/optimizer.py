from typing import Sequence

import torch


class Adam:
    def __init__(
        self, ts: Sequence[torch.Tensor], beta1=0.9, beta2=0.999, rn=1e-3
    ) -> None:
        self.beta1 = beta1
        self.beta2 = beta2
        self.rn = rn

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
