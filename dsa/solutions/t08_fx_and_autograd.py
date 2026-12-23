"""Solutions for t08_fx_and_autograd.py (one good way, not the only way)."""
import torch
import torch.nn.functional as F
from torch.fx.experimental.proxy_tensor import make_fx


def node_summary(fn):
    gm = torch.fx.symbolic_trace(fn)
    return [f"{node.op}:{getattr(node.target, '__name__', node.target)}" for node in gm.graph.nodes]


def relu_to_gelu(fn):
    gm = torch.fx.symbolic_trace(fn)
    for node in gm.graph.nodes:
        if node.op == "call_function" and node.target in (torch.relu, F.relu):
            node.target = F.gelu
            node.kwargs = {}  # drop relu's inplace=False
    gm.recompile()  # the graph changed, so regenerate its forward()
    return gm


def aten_ops(fn, x):
    gm = make_fx(fn)(x)
    return [str(node.target) for node in gm.graph.nodes if node.op == "call_function"]


class StraightThroughRound(torch.autograd.Function):
    """Round in the forward pass, but pretend it was the identity in the
    backward pass, passing the gradient straight through. The rounding in
    quantization-aware training works like this. (Plain round's gradient is 0
    everywhere, which kills learning.)
    """

    @staticmethod
    def forward(ctx, x):
        return torch.round(x)

    @staticmethod
    def backward(ctx, grad_output):
        return grad_output
