"""Solutions for t01_tensor_basics.py (one good way, not the only way)."""
import torch
import torch.nn.functional as F


def add_batch_dim(x):
    return x.unsqueeze(0)


def pairwise_distances(a, b):
    diff = a[:, None, :] - b[None, :, :]
    return (diff ** 2).sum(dim=-1).sqrt()


def masked_mean(x, mask):
    mask = mask[..., None].to(x.dtype)  # (B, T, 1) broadcasts over D
    return (x * mask).sum(dim=1) / mask.sum(dim=1)


def one_hot(labels, num_classes):
    # an identity matrix's rows ARE the one-hot vectors, so just index it
    return torch.eye(num_classes, dtype=torch.int64)[labels]


def last_real_token(x, lengths):
    return x[torch.arange(x.shape[0]), lengths - 1]
