"""Solutions for t07_dynamo.py (one good way, not the only way)."""
import torch


def count_graphs(fn, *args):
    torch._dynamo.reset()
    graphs = []

    def counting_backend(gm, example_inputs):
        graphs.append(gm)
        return gm.forward

    torch.compile(fn, backend=counting_backend)(*args)
    return len(graphs)


def graph_ops(fn, x):
    torch._dynamo.reset()
    graphs = []

    def backend(gm, example_inputs):
        graphs.append(gm)
        return gm.forward

    torch.compile(fn, backend=backend)(x)
    return [node.target.__name__ for node in graphs[0].graph.nodes if node.op == "call_function"]


def no_graph_break(x):
    # both branches are computed and the right one is picked per element,
    # all inside the graph
    return torch.where(x.sum() > 0, x * 2, x - 1)


def compile_dynamic(fn, backend):
    return torch.compile(fn, backend=backend, dynamic=True)


def graph_break_count(fn, x):
    torch._dynamo.reset()
    return torch._dynamo.explain(fn)(x).graph_break_count
