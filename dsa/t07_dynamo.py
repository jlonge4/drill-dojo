"""
T07 - TORCH.COMPILE AND DYNAMO

torch.compile(fn) has two halves:

  Dynamo reads your Python bytecode as it runs and records the tensor ops
  into FX GRAPHS. It hands each graph to a BACKEND. The default, inductor,
  generates fused kernels. backend="eager" just runs the graph as is, so it's
  instant and great for learning.

  A backend is just a function:   def my_backend(gm, example_inputs):
                                      return gm.forward     # something callable

GRAPH BREAK: when Dynamo hits something it can't put in a graph (printing,
.item(), branching on a tensor's VALUE), it ends the graph, runs that bit in
normal Python, and starts a new graph. More graphs = less fusion = slower.
fullgraph=True turns a break into an error instead.

GUARDS: each graph is only valid for what it saw (shapes, dtypes, ...). A new
shape fails a guard and causes a RECOMPILE. dynamic=True compiles with
symbolic shapes up front.

    torch._dynamo.reset()                     forget everything compiled
    torch._dynamo.explain(fn)(*args)          report: graphs, breaks, reasons
"""
import torch

from checker import check, summary, t


def count_graphs(fn, *args):
    """Compile fn with your own backend that counts the graphs it is handed,
    call it once on args, and return the count. Call torch._dynamo.reset()
    first so earlier compiles don't leak in.
    """
    # YOUR CODE HERE
    pass


def graph_ops(fn, x):
    """Compile fn and return the names of the call_function nodes in the
    FIRST graph, in order, e.g. ["mul", "add", "relu"].

    Hint: a node has .op and .target. The target's __name__ is the name.
    (x.sin() is a "call_method" node, so it wouldn't be in this list.)
    """
    # YOUR CODE HERE
    pass


def no_graph_break(x):
    """This version graph breaks, because Python's `if` needs the tensor's
    actual value:

        if x.sum() > 0:
            return x * 2
        return x - 1

    Write it so it compiles with fullgraph=True. Hint: torch.where.
    """
    # YOUR CODE HERE
    pass


def compile_dynamic(fn, backend):
    """Return fn compiled with this backend so that calling it on tensors of
    length 4, 5, 6 and 7 creates only ONE graph.

    By default, Dynamo compiles once for length 4, recompiles for 5 with
    symbolic shapes, and then reuses that. Skip the first wasted compile.
    """
    # YOUR CODE HERE
    pass


def graph_break_count(fn, x):
    """Use torch._dynamo.explain to return how many graph breaks fn has
    when called on x.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    def smooth(x):
        return x.sin().cos() * 2

    def branchy(x):
        if x.sum() > 0:
            return x * 2
        return x - 1

    def chatty(x):
        x = x + 1
        print("debugging...", end="\r")
        return x * 3

    def compiles_cleanly(x):
        torch._dynamo.reset()
        return torch.compile(no_graph_break, backend="eager", fullgraph=True)(x)

    def graphs_for_lengths():
        torch._dynamo.reset()
        graphs = []

        def backend(gm, example_inputs):
            graphs.append(gm)
            return gm.forward

        compiled = compile_dynamic(lambda x: x * 2 + 1, backend)
        results = [compiled(torch.ones(n)).sum().item() for n in (4, 5, 6, 7)]
        return results, len(graphs)

    slow = dict(time_limit=60)
    ones, minus = torch.ones(3), -torch.ones(3)
    check(count_graphs, t(smooth, ones, out=1), t(branchy, ones, out=2), **slow)
    check(graph_ops, t(lambda x: torch.relu(x * 2 + 1), ones, out=["mul", "add", "relu"]),
          t(lambda x: torch.tanh(x) - x, ones, out=["tanh", "sub"]), **slow)
    check(compiles_cleanly, t(ones, out=ones * 2), t(minus, out=minus - 1), uses=[no_graph_break], **slow)
    check(graphs_for_lengths, t(out=([12.0, 15.0, 18.0, 21.0], 1)), uses=[compile_dynamic], **slow)
    check(graph_break_count, t(smooth, ones, out=0), t(branchy, ones, out=1), t(chatty, ones, out=1), **slow)
    summary()
