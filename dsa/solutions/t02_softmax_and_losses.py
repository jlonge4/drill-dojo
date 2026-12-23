"""Solutions for t02_softmax_and_losses.py (one good way, not the only way)."""
import torch
import torch.nn.functional as F


def softmax(x):
    shifted = x - x.max(dim=-1, keepdim=True).values
    exp = shifted.exp()
    return exp / exp.sum(dim=-1, keepdim=True)


def log_softmax(x):
    return x - torch.logsumexp(x, dim=-1, keepdim=True)


def cross_entropy(logits, targets):
    logp = torch.log_softmax(logits, dim=-1)
    picked = logp.gather(1, targets[:, None]).squeeze(1)  # (N,)
    return -picked.mean()


def accuracy(logits, targets):
    return (logits.argmax(dim=-1) == targets).float().mean().item()


def perplexity(logits, targets):
    return F.cross_entropy(logits, targets).exp()
