"""
T08 - FX GRAPHS AND CUSTOM AUTOGRAD

torch.fx is the graph format Dynamo produces. You can also make one directly:

    gm = torch.fx.symbolic_trace(fn)     a GraphModule
    for node in gm.graph.nodes:
        node.op        placeholder | call_function | call_method | call_module | output
        node.target    the function, method name or module path
    gm.recompile()                       after editing the graph, regenerate code
    print(gm.code)                       see the generated Python

Compiler passes are just loops over these nodes that rewrite them.

Below torch-level ops are ATen ops (aten.add.Tensor, ...), the small set every
backend actually implements. make_fx traces a function down to that level.

torch.autograd.Function lets you choose your own backward pass:

    class MyOp(torch.autograd.Function):
        @staticmethod
        def forward(ctx, x):            ctx.save_for_backward(x) if you need it
            ...
        @staticmethod
        def backward(ctx, grad_out):    return the gradient for each input
            ...
    MyOp.apply(x)
"""
import torch
import torch.nn.functional as F
from torch.fx.experimental.proxy_tensor import make_fx

from checker import check, summary, t


def node_summary(fn):
    """Symbolically trace fn and describe each node as "op:name", where name
    is the target's __name__ if it has one, otherwise the target itself.

    lambda x: torch.relu(x + 1).sum()  ->
    ["placeholder:x", "call_function:add", "call_function:relu",
     "call_method:sum", "output:output"]
    """
    # YOUR CODE HERE
    pass


def relu_to_gelu(fn):
    """Trace fn, replace every torch.relu or F.relu call with F.gelu, and
    return the new GraphModule (it's callable like fn).

    Watch out: print(gm.code) after tracing. F.relu shows up with an
    inplace=False keyword argument, and F.gelu doesn't accept that one.
    """
    # YOUR CODE HERE
    pass


def aten_ops(fn, x):
    """Trace fn down to ATen with make_fx(fn)(x) and return the str() of each
    call_function node's target, e.g. ["aten.add.Tensor", "aten.relu.default"].
    """
    # YOUR CODE HERE
    pass


class StraightThroughRound(torch.autograd.Function):
    """Round in the forward pass, but pretend it was the identity in the
    backward pass, passing the gradient straight through. The rounding in
    quantization-aware training works like this. (Plain round's gradient is 0
    everywhere, which kills learning.)
    """

    @staticmethod
    def forward(ctx, x):
        """Return x rounded."""
        # YOUR CODE HERE
        pass

    @staticmethod
    def backward(ctx, grad_output):
        """Return the gradient for x unchanged."""
        # YOUR CODE HERE
        pass


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(4)

    def mlp(x):
        return F.relu(x * 2).sum() + torch.relu(x).mean()

    def gelu_version():
        swapped = relu_to_gelu(mlp)
        reference = F.gelu(x * 2).sum() + F.gelu(x).mean()
        return torch.allclose(swapped(x), reference), "gelu" in swapped.code

    def straight_through():
        x = torch.tensor([0.4, 1.6, -2.3], requires_grad=True)
        y = StraightThroughRound.apply(x)
        (y * torch.tensor([1.0, 2.0, 3.0])).sum().backward()
        return y.detach(), x.grad

    check(node_summary, t(lambda x: torch.relu(x + 1).sum(),
                          out=["placeholder:x", "call_function:add", "call_function:relu", "call_method:sum", "output:output"]))
    check(gelu_version, t(out=(True, True)), uses=[relu_to_gelu])
    check(aten_ops, t(lambda x: torch.relu(x + 1), x, out=["aten.add.Tensor", "aten.relu.default"]),
          t(lambda x: x.sin() * x, x, out=["aten.sin.default", "aten.mul.Tensor"]))
    check(straight_through, t(out=(torch.tensor([0.0, 2.0, -2.0]), torch.tensor([1.0, 2.0, 3.0]))),
          uses=[StraightThroughRound.forward, StraightThroughRound.backward])
    summary()
