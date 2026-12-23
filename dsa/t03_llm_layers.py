"""
T03 - LLM LAYERS FROM SCRATCH

Every one of these is a few lines. Rebuilding them is how you stop being
scared of model code.

    Linear:     y = x @ W.T + b          W is (out_features, in_features)
    LayerNorm:  (x - mean) / sqrt(var + eps) * weight + bias
    RMSNorm:    x / sqrt(mean(x^2) + eps) * weight      no mean subtraction
    SiLU:       x * sigmoid(x)
    SwiGLU MLP: down( silu(gate(x)) * up(x) )            Llama's MLP

Norms work over the LAST dim (the hidden size) only, so use dim=-1 with
keepdim=True and let broadcasting do the rest. Use biased variance
(unbiased=False, or correction=0), which is what LayerNorm uses.
"""
import torch
import torch.nn.functional as F

from checker import check, summary, t


def linear(x, weight, bias):
    """Do what nn.Linear does. No F.linear."""
    # YOUR CODE HERE
    pass


def layer_norm(x, weight, bias, eps=1e-5):
    """LayerNorm over the last dim. No F.layer_norm."""
    # YOUR CODE HERE
    pass


def rms_norm(x, weight, eps=1e-6):
    """RMSNorm over the last dim (Llama, Mistral, ...). No F.rms_norm."""
    # YOUR CODE HERE
    pass


def swiglu_mlp(x, w_gate, w_up, w_down):
    """Llama's MLP. Each w is a Linear weight with no bias:
    down( silu(x @ w_gate.T) * (x @ w_up.T) ). Write silu yourself.
    """
    # YOUR CODE HERE
    pass


def embed(token_ids, table):
    """table is (vocab, D). Turn a (B, T) tensor of token ids into (B, T, D)
    vectors. No F.embedding or nn.Embedding. It's simpler than you think.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(2, 3, 8)
    w, b = torch.randn(4, 8), torch.randn(4)
    nw, nb = torch.randn(8), torch.randn(8)
    g, u, d = torch.randn(16, 8), torch.randn(16, 8), torch.randn(8, 16)
    ids, table = torch.tensor([[0, 3], [3, 1]]), torch.randn(5, 8)

    check(linear, t(x, w, b, out=F.linear(x, w, b)))
    check(layer_norm, t(x, nw, nb, out=F.layer_norm(x, (8,), nw, nb, 1e-5)))
    check(rms_norm, t(x, nw, out=F.rms_norm(x, (8,), nw, 1e-6)))
    check(swiglu_mlp, t(x, g, u, d, out=F.linear(F.silu(F.linear(x, g)) * F.linear(x, u), d)))
    check(embed, t(ids, table, out=F.embedding(ids, table)))
    summary()
