"""
T04 - ATTENTION

    scores  = q @ k.transpose(-2, -1) / sqrt(head_dim)     (..., Tq, Tk)
    scores  = scores.masked_fill(~mask, float("-inf"))     hide what you can't see
    weights = softmax(scores, dim=-1)
    out     = weights @ v                                   (..., Tq, head_dim)

Shapes: (B, H, T, head_dim). Each head attends on its own.

CAUSAL means token i only sees tokens 0..i, which is a lower triangle.

Multi-head attention splits the hidden size D into H heads of D/H:
(B, T, D) -> (B, T, H, D/H) -> transpose -> (B, H, T, D/H).

Grouped-query attention (GQA) has fewer K/V heads than Q heads, so each KV
head is repeated to line up with the query heads.
"""
import math

import torch
import torch.nn.functional as F

from checker import check, summary, t


def causal_mask(T):
    """(T, T) bool mask, True where query i may look at key j (j <= i)."""
    # YOUR CODE HERE
    pass


def attention(q, k, v, mask=None):
    """Scaled dot-product attention. mask is bool, True = allowed, and
    broadcasts against the (..., Tq, Tk) scores. No F.scaled_dot_product_attention.
    """
    # YOUR CODE HERE
    pass


def split_heads(x, n_heads):
    """(B, T, D) -> (B, n_heads, T, D // n_heads)."""
    # YOUR CODE HERE
    pass


def merge_heads(x):
    """(B, H, T, head_dim) -> (B, T, H * head_dim). The inverse of split_heads.

    Watch out: after transpose the memory isn't contiguous, so .view fails.
    """
    # YOUR CODE HERE
    pass


def repeat_kv(x, n_rep):
    """GQA: (B, H_kv, T, hd) -> (B, H_kv * n_rep, T, hd), each head repeated
    n_rep times IN A ROW (h0, h0, h1, h1, ...). Try it with expand + reshape
    instead of repeat_interleave, the way Llama does.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)
    q, k, v = torch.randn(2, 3, 5, 4), torch.randn(2, 3, 5, 4), torch.randn(2, 3, 5, 4)
    m = torch.tril(torch.ones(5, 5, dtype=torch.bool))
    x = torch.randn(2, 5, 12)
    kv = torch.randn(1, 2, 3, 4)

    check(causal_mask, t(3, out=torch.tensor([[True, False, False], [True, True, False], [True, True, True]])),
          t(1, out=torch.tensor([[True]])))
    check(attention, t(q, k, v, out=F.scaled_dot_product_attention(q, k, v)),
          t(q, k, v, m, out=F.scaled_dot_product_attention(q, k, v, attn_mask=m)))
    check(split_heads, t(x, 3, out=x.view(2, 5, 3, 4).permute(0, 2, 1, 3)))
    check(merge_heads, t(x.view(2, 5, 3, 4).permute(0, 2, 1, 3), out=x))
    check(repeat_kv, t(kv, 2, out=torch.repeat_interleave(kv, 2, dim=1)), t(kv, 1, out=kv))
    summary()
