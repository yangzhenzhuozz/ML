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


class Model:
    def __init__(self, dimension: int) -> None:
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.dimension = dimension

    def forward(self):
        pass
