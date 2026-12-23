"""
T06 - KV CACHE AND DECODING

Generating text is a loop: run the model, pick the next token, append it, repeat.

Without a cache, every step re-computes keys and values for the WHOLE sequence.
But the old tokens' K and V never change, so keep them and only compute the
new token's:

    step 1 (prefill):  K, V for the whole prompt       -> store them
    step 2+ (decode):  K, V for ONE new token          -> append, then attend
                       the new query over everything stored

The new token is the last one, so it can see everything in the cache and no
causal mask is needed while decoding. Real caches PREALLOCATE max_len slots and
fill them in, since growing a tensor every step is slow.

Picking the token:
    greedy   argmax
    top-k    only the k highest logits stay in the running
    top-p    the smallest set of tokens whose probabilities add to >= p
"""
import math

import torch
import torch.nn.functional as F

from checker import check, summary, t


class KVCache:
    """A preallocated cache for one layer, shaped (B, H, max_len, head_dim)."""

    def __init__(self, batch, n_heads, max_len, head_dim):
        """Create zero tensors self.k and self.v, and self.length = 0."""
        # YOUR CODE HERE
        pass

    def update(self, k, v):
        """k and v are (B, H, t, head_dim) for t NEW tokens. Write them into
        the next free slots and return (keys, values) for everything stored so
        far, shaped (B, H, length, head_dim). Slices, no torch.cat.
        """
        # YOUR CODE HERE
        pass


def incremental_attention(q, k, v):
    """q, k, v are (B, H, T, hd) for a whole sequence. Produce the SAME output
    as causal attention, but one token at a time: at step i, add token i's key
    and value to your cache, then attend query i over the cache with no mask.
    Return the (B, H, T, hd) outputs stacked back together.

    F.scaled_dot_product_attention is allowed for each step.
    """
    # YOUR CODE HERE
    pass


def greedy_decode(next_logits, prompt, steps):
    """next_logits(tokens) takes a list of ints and returns a 1-D logits
    tensor for the next token. Append the argmax `steps` times and return the
    whole token list (prompt included) as Python ints.
    """
    # YOUR CODE HERE
    pass


def top_k_filter(logits, k):
    """Keep the k largest logits in the last dim and set the rest to -inf.

    [1, 3, 2, 0], 2 -> [-inf, 3, 2, -inf]
    """
    # YOUR CODE HERE
    pass


def top_p_filter(logits, p):
    """Nucleus filter for a 1-D logits tensor: sort the probabilities from
    high to low and keep the fewest tokens whose total is >= p. Set the
    others to -inf and return the logits in their ORIGINAL order.

    Hint: torch.sort, then cumsum. A token stays if the total BEFORE it is < p.
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    torch.manual_seed(0)
    q, k, v = torch.randn(1, 2, 6, 4), torch.randn(1, 2, 6, 4), torch.randn(1, 2, 6, 4)
    inf = float("-inf")

    def kv_cache():
        cache = KVCache(1, 2, 10, 4)
        first = cache.update(k[:, :, :4], v[:, :, :4])
        second = cache.update(k[:, :, 4:5], v[:, :, 4:5])
        return first[0], second[0], second[1], cache.length

    def counting_model(tokens):  # always predicts last token + 1 (mod 5)
        return F.one_hot(torch.tensor((tokens[-1] + 1) % 5), 5).float()

    log = torch.log(torch.tensor([0.5, 0.3, 0.15, 0.05]))
    check(kv_cache, t(out=(k[:, :, :4], k[:, :, :5], v[:, :, :5], 5)), uses=[KVCache.__init__, KVCache.update])
    check(incremental_attention, t(q, k, v, out=F.scaled_dot_product_attention(q, k, v, is_causal=True)))
    check(greedy_decode, t(counting_model, [3], 4, out=[3, 4, 0, 1, 2]), t(counting_model, [1, 2], 0, out=[1, 2]))
    check(top_k_filter, t(torch.tensor([1.0, 3.0, 2.0, 0.0]), 2, out=torch.tensor([inf, 3.0, 2.0, inf])),
          t(torch.tensor([[1.0, 2.0], [5.0, 4.0]]), 1, out=torch.tensor([[inf, 2.0], [5.0, inf]])))
    check(top_p_filter, t(log, 0.7, out=torch.tensor([log[0], log[1], inf, inf])),
          t(log, 0.1, out=torch.tensor([log[0], inf, inf, inf])), t(log.flip(0), 0.9, out=torch.tensor([inf, log[2], log[1], log[0]])))
    summary()
