"""
T05 - ROTARY POSITION EMBEDDINGS (RoPE)

RoPE encodes position by ROTATING pairs of numbers in q and k by an angle that
grows with position. Then q_i . k_j only depends on how far apart i and j are.

Each pair gets its own speed (frequency):

    inv_freq[i] = 1 / base ** (2i / head_dim)      for i in 0 .. head_dim/2 - 1
    angle[pos, i] = pos * inv_freq[i]

The HuggingFace/Llama layout pairs dim i with dim i + head_dim/2 (not i with
i+1), which is where rotate_half comes from:

    rotate_half([x1, x2]) = [-x2, x1]        x1, x2 are the two halves
    rope(x) = x * cos + rotate_half(x) * sin

cos and sin are (T, head_dim): the angles, repeated once for each half.
"""
import math

import torch

from checker import check, summary, t


def rope_frequencies(head_dim, base=10000.0):
    """Return the (head_dim // 2,) float32 inv_freq tensor.

    4 -> [1.0, 0.01]
    """
    # YOUR CODE HERE
    pass


def rope_cos_sin(T, head_dim, base=10000.0):
    """Return (cos, sin), each (T, head_dim): the angle for every position and
    frequency, with the frequencies repeated for both halves.

    Hint: torch.outer(positions, inv_freq), then torch.cat([a, a], dim=-1).
    """
    # YOUR CODE HERE
    pass


def rotate_half(x):
    """Split the last dim into halves [x1, x2] and return [-x2, x1].

    [1, 2, 3, 4] -> [-3, -4, 1, 2]
    """
    # YOUR CODE HERE
    pass


def apply_rope(x, cos, sin):
    """x is (B, H, T, head_dim), cos and sin are (T, head_dim). Rotate it.
    Write rotate_half's logic inline, since this drill can't see your other one.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)

    def rope_keeps_length():
        x = torch.randn(1, 2, 6, 8)
        angles = torch.outer(torch.arange(6.0), 1.0 / 10000 ** (torch.arange(0, 8, 2) / 8))
        angles = torch.cat([angles, angles], -1)
        rotated = apply_rope(x, angles.cos(), angles.sin())
        return torch.allclose(rotated.norm(dim=-1), x.norm(dim=-1), atol=1e-5)

    one = torch.ones(1, 1, 2, 2) * torch.tensor([1.0, 0.0])
    cos2 = torch.tensor([[1.0, 1.0], [math.cos(1), math.cos(1)]])
    sin2 = torch.tensor([[0.0, 0.0], [math.sin(1), math.sin(1)]])

    check(rope_frequencies, t(4, out=torch.tensor([1.0, 0.01])), t(2, 100.0, out=torch.tensor([1.0])))
    check(rope_cos_sin, t(2, 2, out=(cos2, sin2)), t(1, 4, out=(torch.ones(1, 4), torch.zeros(1, 4))))
    check(rotate_half, t(torch.tensor([1.0, 2.0, 3.0, 4.0]), out=torch.tensor([-3.0, -4.0, 1.0, 2.0])))
    check(apply_rope, t(one, cos2, sin2, out=torch.tensor([[[[1.0, 0.0], [math.cos(1), math.sin(1)]]]])))
    check(rope_keeps_length, t(out=True), uses=[apply_rope])
    summary()
