"""
T01 - TENSOR BASICS

Almost every bug in model code is a shape bug, so print .shape often.

    x = torch.randn(2, 3)        shape (2, 3)
    x.unsqueeze(0)               (1, 2, 3)   add a dim of size 1
    x[:, None, :]                (2, 1, 3)   same trick with indexing
    x.view(3, 2), x.reshape(3, 2)   view needs contiguous memory, reshape copies if it must
    x.sum(dim=-1)                (2,)        reduce a dim away
    x.sum(dim=-1, keepdim=True)  (2, 1)      ...or keep it as size 1

BROADCASTING: line shapes up from the RIGHT. Each pair of sizes must be equal,
or one of them is 1 (that one gets stretched):

    (4, 1, 3) + (5, 3)  ->  (4, 5, 3)

No Python loops in this mode. If you're writing `for`, there's a tensor op.
"""
import torch
import torch.nn.functional as F

from checker import check, summary, t


def add_batch_dim(x):
    """Turn a (d,) vector into a (1, d) batch of one.

    shape (3,) -> shape (1, 3)
    """
    # YOUR CODE HERE
    pass


def pairwise_distances(a, b):
    """a is (n, d), b is (m, d). Return the (n, m) Euclidean distances between
    every row of a and every row of b, using broadcasting and no loops.

    Hint: a[:, None, :] - b[None, :, :] is (n, m, d).
    """
    # YOUR CODE HERE
    pass


def masked_mean(x, mask):
    """x is (B, T, D) and mask is a (B, T) bool tensor, True for real tokens
    and False for padding. Average over the real tokens only: return (B, D).
    """
    # YOUR CODE HERE
    pass


def one_hot(labels, num_classes):
    """(N,) int64 labels -> (N, num_classes) int64 one-hot rows. No F.one_hot.

    [2, 0], 3 -> [[0, 0, 1], [1, 0, 0]]
    """
    # YOUR CODE HERE
    pass


def last_real_token(x, lengths):
    """x is (B, T, D). Row b has lengths[b] real tokens, then padding. Return
    the (B, D) vector of each row's LAST real token. One indexing expression.

    Hint: x[rows, cols] with two index tensors picks one item per pair.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)
    a, b = torch.randn(4, 3), torch.randn(5, 3)
    x = torch.randn(2, 4, 3)
    mask = torch.tensor([[True, True, False, False], [True, True, True, True]])
    lengths = torch.tensor([2, 4])

    check(add_batch_dim, t(torch.tensor([1.0, 2.0, 3.0]), out=torch.tensor([[1.0, 2.0, 3.0]])))
    check(pairwise_distances, t(a, b, out=torch.cdist(a, b)), t(a, a, out=torch.cdist(a, a)))
    check(masked_mean, t(x, mask, out=torch.stack([x[0, :2].mean(0), x[1].mean(0)])))
    check(one_hot, t(torch.tensor([2, 0]), 3, out=F.one_hot(torch.tensor([2, 0]), 3)),
          t(torch.tensor([1, 1, 4]), 5, out=F.one_hot(torch.tensor([1, 1, 4]), 5)))
    check(last_real_token, t(x, lengths, out=torch.stack([x[0, 1], x[1, 3]])))
    summary()
