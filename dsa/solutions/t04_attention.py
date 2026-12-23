"""Solutions for t04_attention.py (one good way, not the only way)."""
import math

import torch
import torch.nn.functional as F


def causal_mask(T):
    return torch.tril(torch.ones(T, T, dtype=torch.bool))


def attention(q, k, v, mask=None):
    scores = q @ k.transpose(-2, -1) / math.sqrt(q.shape[-1])
    if mask is not None:
        scores = scores.masked_fill(~mask, float("-inf"))
    return torch.softmax(scores, dim=-1) @ v


def split_heads(x, n_heads):
    B, T, D = x.shape
    return x.view(B, T, n_heads, D // n_heads).transpose(1, 2)


def merge_heads(x):
    B, H, T, hd = x.shape
    return x.transpose(1, 2).reshape(B, T, H * hd)


def repeat_kv(x, n_rep):
    # expand makes a view with no copy; reshape does the one copy we need
    B, H, T, hd = x.shape
    return x[:, :, None].expand(B, H, n_rep, T, hd).reshape(B, H * n_rep, T, hd)
