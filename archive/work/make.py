from pathlib import Path
from textwrap import fill
header='''"""Optimal solutions to Winkler's sorting pairs in bins (OEIS A013927).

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
'''
footer='''}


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
'''
def middle(n):
 for tag in ('mid','near','var','rand'):
  path=Path(tag+str(n))
  if not path.exists() or not path.stat().st_size:continue
  a=list(map(int,path.read_text().split()))
  if tag=='mid':return a
  h=a.pop(0)
  if n%3==1:return a+[h]
  if h in (0,2):a=a[::-1]
  if h in (1,2):a=[n//2-i for i in a]
  return a
out=header
for n in range(29,60,2):
 if n==33:continue
 a=middle(n)
 if not a:continue
 out+='    '+str(n)+': """\n'+fill(' '.join(map(str,a)),width=78,initial_indent='        ',subsequent_indent='        ')+'\n    """,\n'
Path('../outputs/winkler.py').write_text(out+footer)
