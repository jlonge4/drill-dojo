"""Solutions for t06_kv_cache_and_decoding.py (one good way, not the only way)."""
import math

import torch
import torch.nn.functional as F


class KVCache:
    """A preallocated cache for one layer, shaped (B, H, max_len, head_dim)."""

    def __init__(self, batch, n_heads, max_len, head_dim):
        self.k = torch.zeros(batch, n_heads, max_len, head_dim)
        self.v = torch.zeros(batch, n_heads, max_len, head_dim)
        self.length = 0

    def update(self, k, v):
        start, end = self.length, self.length + k.shape[2]
        self.k[:, :, start:end] = k
        self.v[:, :, start:end] = v
        self.length = end
        return self.k[:, :, :end], self.v[:, :, :end]


def incremental_attention(q, k, v):
    keys, values, outputs = [], [], []
    for i in range(q.shape[2]):
        keys.append(k[:, :, i:i + 1])
        values.append(v[:, :, i:i + 1])
        out = F.scaled_dot_product_attention(
            q[:, :, i:i + 1], torch.cat(keys, dim=2), torch.cat(values, dim=2))
        outputs.append(out)
    return torch.cat(outputs, dim=2)


def greedy_decode(next_logits, prompt, steps):
    tokens = list(prompt)
    for _ in range(steps):
        tokens.append(next_logits(tokens).argmax().item())
    return tokens


def top_k_filter(logits, k):
    kth_largest = torch.topk(logits, k, dim=-1).values[..., -1:]
    return logits.masked_fill(logits < kth_largest, float("-inf"))


def top_p_filter(logits, p):
    probs, order = torch.sort(torch.softmax(logits, dim=-1), descending=True)
    total_before = probs.cumsum(dim=-1) - probs
    drop_sorted = total_before >= p
    drop = torch.zeros_like(drop_sorted).scatter(0, order, drop_sorted)
    return logits.masked_fill(drop, float("-inf"))
