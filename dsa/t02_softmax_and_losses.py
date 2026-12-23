"""
T02 - SOFTMAX AND LOSSES

softmax turns scores into probabilities: exp each one, divide by the total.

    softmax(x)_i = exp(x_i) / sum_j exp(x_j)

The catch: exp(1000) is inf. Subtracting the max first changes nothing
mathematically but keeps the numbers small. Every real implementation does it.

log_softmax is the same idea in log space:

    log_softmax(x) = x - logsumexp(x)        (torch.logsumexp is stable)

Cross entropy is the loss every LLM trains on: the average of
-log(probability given to the right answer).

    tensor.gather(dim, index)   pick one value per row by index
"""
import torch
import torch.nn.functional as F

from checker import check, summary, t


def softmax(x):
    """Softmax over the last dim, numerically stable. No F.softmax or
    torch.softmax.
    """
    # YOUR CODE HERE
    pass


def log_softmax(x):
    """log of softmax over the last dim, without computing softmax first
    (that would lose precision). torch.logsumexp is allowed.
    """
    # YOUR CODE HERE
    pass


def cross_entropy(logits, targets):
    """logits is (N, C), targets is (N,) class indexes. Return the mean
    negative log probability of the correct class, a 0-dim tensor.
    No F.cross_entropy or F.nll_loss.
    """
    # YOUR CODE HERE
    pass


def accuracy(logits, targets):
    """Fraction of rows where the highest logit is the right class, as a
    plain Python float.
    """
    # YOUR CODE HERE
    pass


def perplexity(logits, targets):
    """exp(cross entropy). It's roughly "how many tokens is the model torn
    between". Return a 0-dim tensor. F.cross_entropy is allowed here.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)
    x = torch.randn(3, 5)
    huge = torch.tensor([[1000.0, 1001.0, 1002.0]])
    logits, targets = torch.randn(6, 4), torch.tensor([0, 1, 2, 3, 0, 1])

    check(softmax, t(x, out=F.softmax(x, -1)), t(huge, out=F.softmax(huge, -1)))
    check(log_softmax, t(x, out=F.log_softmax(x, -1)), t(huge, out=F.log_softmax(huge, -1)))
    check(cross_entropy, t(logits, targets, out=F.cross_entropy(logits, targets)))
    check(accuracy, t(torch.tensor([[2.0, 1.0], [0.0, 3.0]]), torch.tensor([0, 0]), out=0.5))
    check(perplexity, t(logits, targets, out=F.cross_entropy(logits, targets).exp()),
          t(torch.zeros(2, 8), torch.tensor([3, 5]), out=torch.tensor(8.0)))
    summary()
