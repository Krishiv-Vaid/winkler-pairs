"""Optimal solutions to Winkler's sorting pairs in bins (OEIS A013927).

Run with Python 3. No dependencies. To print every boundary for one
instance, run e.g. python3 winkler.py 29. Boundary i is between bins i
and i+1, numbered from the left. Begin with [1,1], [2,2], ..., [n,n].
Each instruction exchanges the smallest label on the left with the
largest on the right. The two cards inside each bin are unordered.

Lower bound (Winkler, using the potential argument in Strehler, §2).
Rename cards by destination, so bin 1 starts with two n's. For each
pair of cards in different bins count 1 if the left label exceeds the
right, 1/2 for a tie, and 0 otherwise. The score goes from 2n(n-1) to 0.
Exchanging two cards changes no contribution from outside their bins.
The exchanged pair can reduce the score by at most 1. Each stationary
card has one cross-bin comparison before and one after, so each can
contribute at most 1 more. If its bin starts or ends the move with
identical cards, one of those comparisons is a tie, limiting the gain
to 1/2. Ignore exchanges of identical cards, which have no effect.
Every bin must lose its initial pair and later acquire a matching pair.
Even the middle bin must change as cards pass from one end to the other.
These 2n events cost at least n from the maximum gain of 3 per move.
Thus 3m >= 2n(n-1)+n. Each certificate below attains the rounded bound.

Construction. The outer sweeps generalize the pattern in the 27-bin
certificate of Martin Strehler, arXiv:2612.11309v1, §5 (7 Dec 2026).
For n=2k+1, in destination labels, the first sweeps leave exactly one
copy of every label from 1 to 2k in bins 1 through k. The middle list
sorts those distinct cards into [1,2], [3,4], ..., [2k-1,2k]. The
remaining sweeps finish the reversal. Only the middle lists came from
the search. The verifier below checks every actual exchange from scratch.
Source for the earlier results: https://arxiv.org/abs/2612.11309
"""

MIDDLE = {
    29: """
        13 12 11 10 9 8 7 6 5 4 3 2 1 2 4 3 5 4 6 5 7 6 8 7 9 8 10 9 11 10 12
        11 13 12 13 3 5 2 7 6 8 7 9 10 8 9 10 11 12 6 7 8 9 10 11 5 4 5 6 7 8
        9 10 11 12 3 4 5 6 4 5 3 4 2 3 2 8 7 6 5 4 3 9 8 7 6 5 4 9 10 11 6 7 8
        9 10 8 9 7 8 5 6 7 6 5
    """,
    31: """
        3 4 5 6 7 8 9 10 11 12 13 14 4 5 6 7 8 9 10 11 12 13 5 6 7 8 9 10 11
        12 6 7 8 9 10 11 8 7 9 8 10 9 6 5 4 3 2 3 4 5 6 7 8 4 6 5 7 6 5 7 4 3
        2 1 4 3 2 3 5 4 6 5 4 6 5 7 9 8 10 9 3 10 11 12 13 14 11 12 13 10 6 7
        8 9 8 10 11 12 7 9 10 11 6 8 9 10 7 8 9 7 6 5 4 5 6 7 8 7 6 5 3 4 3
    """,
    35: """
        3 4 5 6 7 8 9 10 11 12 13 14 15 16 4 5 6 7 8 9 10 11 12 13 14 15 5 6 7
        8 9 10 11 12 13 14 6 7 8 9 10 11 12 13 7 8 9 10 11 12 8 9 10 11 10 9 8
        7 6 5 4 3 2 1 3 4 5 6 7 8 9 10 5 4 6 5 7 6 8 7 2 3 4 5 6 7 8 2 3 4 5 3
        4 2 3 6 7 9 10 11 12 13 14 15 16 11 12 13 14 15 5 6 8 4 5 4 10 9 8 10
        11 12 13 14 7 9 10 11 12 13 8 9 10 11 12 9 10 11 6 8 7 6 8 9 10 5 7 8
        9 2 6 7 8 7 6 5 4 6 3 5 4
    """,
    41: """
        3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 4 5 6 7 8 9 10 11 12 13 14
        15 16 17 18 5 6 7 8 9 10 11 12 13 14 15 16 17 6 7 8 9 10 11 12 13 14
        15 16 7 8 9 10 11 12 13 14 15 8 9 10 11 12 13 14 9 10 11 12 13 10 11
        12 11 2 3 4 5 6 7 8 9 10 3 4 5 6 7 8 9 4 5 6 7 8 7 6 5 6 3 4 5 2 3 4 2
        1 3 2 5 4 3 4 5 6 7 8 9 10 6 7 8 9 11 12 13 14 15 16 17 18 19 11 12 13
        14 15 16 17 18 5 6 7 8 7 6 5 6 4 3 10 11 12 13 14 15 16 17 10 11 12 13
        14 15 16 9 10 11 12 13 14 15 9 10 11 12 13 14 5 4 5 2 3 7 8 9 10 11 12
        13 8 9 10 11 12 4 6 7 8 9 10 11 7 8 9 10 6 7 8 9 6 7 8 5 6 7 5 6 4 5 4
        3
    """,
    45: """
        3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 4 5 6 7 8 9 10 11 12
        13 14 15 16 17 18 19 20 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 6 7 8
        9 10 11 12 13 14 15 16 17 18 7 8 9 10 11 12 13 14 15 16 17 8 9 10 11
        12 13 14 15 16 9 10 11 12 13 14 15 10 11 12 13 14 11 12 13 12 2 3 4 5
        6 7 8 9 10 11 3 4 5 6 7 8 9 10 4 5 6 7 8 9 5 6 7 8 7 6 2 4 3 5 4 3 2 1
        2 3 4 5 6 5 4 3 4 7 8 9 10 11 2 6 7 8 9 10 12 13 14 15 16 17 18 19 20
        21 12 13 14 15 16 17 18 19 20 3 11 12 13 14 15 16 17 18 19 11 12 13 14
        15 16 17 18 5 6 7 8 9 5 6 7 8 7 6 10 11 12 13 14 15 16 17 10 11 12 13
        14 15 16 5 4 5 6 3 9 10 11 12 13 14 15 9 10 11 12 13 14 4 5 4 2 3 7 8
        9 10 11 12 13 8 9 10 11 12 7 8 9 10 11 7 8 9 10 6 7 8 9 6 7 8 5 6 7 5
        6 4 5 4 3
    """,
    57: """
        3 4 5 4 2 6 5 7 6 5 8 7 6 9 8 7 6 3 4 3 10 9 8 7 11 10 9 8 7 12 11 10
        9 8 13 12 11 10 9 8 5 4 6 5 4 14 13 12 11 10 9 15 14 13 12 11 10 9 16
        15 14 13 12 11 10 17 16 15 14 13 12 11 10 7 6 5 8 7 6 5 18 17 16 15 14
        13 12 11 19 18 17 16 15 14 13 12 11 9 8 7 6 10 9 8 7 6 5 3 2 20 19 18
        17 16 15 14 13 12 21 20 19 18 17 16 15 14 13 12 22 21 20 19 18 17 16
        15 14 13 23 22 21 20 19 18 17 16 15 14 13 24 23 22 21 20 19 18 17 16
        15 14 25 24 23 22 21 20 19 18 17 16 15 14 11 10 9 8 7 12 11 10 9 8 7
        26 25 24 23 22 21 20 19 18 17 16 15 27 26 25 24 23 22 21 20 19 18 17
        16 15 4 3 4 5 6 5 4 13 12 11 10 9 8 14 13 12 11 10 9 8 2 7 6 5 3 4 3 2
        1 2 3 4 5 6 5 4 3 7 6 5 4 3 2 8 9 8 7 10 9 8 7 6 11 10 9 8 7 6 5 12 11
        10 9 8 7 6 5 4 13 12 11 10 9 8 7 6 5 4 3 14 13 12 11 10 9 8 7 6 5 4 3
        2 15 16 15 14 17 16 15 14 13 18 17 16 15 14 13 12 19 18 17 16 15 14 13
        12 11 20 19 18 17 16 15 14 13 12 11 10 21 20 19 18 17 16 15 14 13 12
        11 10 9 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 23 22 21 20 19 18
        17 16 15 14 13 12 11 10 9 8 7 24 23 22 21 20 19 18 17 16 15 14 13 12
        11 10 9 8 7 6 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6
        5 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 27 26
        25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3
    """,
}


def moves(n):
    """Expand a certificate into individual one-based boundaries."""
    k = n // 2
    for j in range(2, n - 1):
        yield from range(j - 1, (j + 1) // 2 - 1, -1)
    yield from range(n - 2, 0, -1)
    yield from range(n - 1, k, -1)
    yield from range(2, n)
    yield from map(int, MIDDLE[n].split())
    for j in range(n - 1, 1, -1):
        yield from range((j + 1) // 2, j)


def verify(n):
    """Use the original ascending labels. Each step is one legal swap."""
    start = [[i, i] for i in range(1, n + 1)]
    bins = [pair.copy() for pair in start]
    sequence = list(moves(n))
    for step, i in enumerate(sequence, 1):
        if not 1 <= i < n:
            raise ValueError((n, step, i))
        left, right = bins[i - 1], bins[i]
        a, b = min(left), max(right)
        left.remove(a)
        right.remove(b)
        left.append(b)
        right.append(a)
    if bins != start[::-1]:
        raise ValueError(f"Incorrect final arrangement for n={n}")
    bound = (n * (2 * n - 1) + 2) // 3
    if len(sequence) != bound:
        raise ValueError(f"Length {len(sequence)} differs from {bound}")
    return sequence


if __name__ == "__main__":
    import sys

    for size in (map(int, sys.argv[1:]) if sys.argv[1:] else sorted(MIDDLE)):
        certificate = verify(size)
        print(f"n={size}   {len(certificate)} swaps   optimal")
        if sys.argv[1:]:
            print(*certificate)
