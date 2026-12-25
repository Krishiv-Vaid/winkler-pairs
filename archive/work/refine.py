from pathlib import Path
p=Path('theorem.txt')
s=p.read_text()
s=s.replace('The program proves the exact value','The proof and certificates give the exact value')
s=s.replace('The finite\nsearch in exclude_22','The first finite\nsearch in exclude_22')
s=s.replace('Doubling lemma\n--------------','''An equivalent reduced-word problem
----------------------------------
In fact for n >= 2 the minimum a(n) equals the minimum number of
blocks in a reduced adjacent-transposition expression for the reversal
of 2n distinct ranks, with these permitted blocks. Write s_j for the
swap of positions j and j+1. A block performs, in chronological order,

  s_(2i), optionally s_(2i-1), optionally s_(2i+1),    1 <= i < n.

Reduced means that the total number of adjacent transpositions is
n(2n-1), the inversion count of the descending list. Every expression
of this kind sorts the original bins at one exchange per block.

Conversely take a shortest solution and use its greedy replay, proved
below. In an untouched bin the two ranks still have the same destination
and either can represent its card. In a previously touched bin keep the
ranks increasing. The middle swap therefore exchanges representatives
of the largest left destination and smallest right destination. These
are strictly inverted. Sort each resulting pair by an optional adjacent
swap, only if inverted. All these transpositions decrease the distinct
inversion count by one. Every bin has been touched at the end and its
ranks are increasing. Thus the whole word is reduced and realizes the
claimed equality. In particular, attainment of B(n) is equivalent to
finding such a word with exactly 3B(n)-n(2n-1) optional swaps omitted.
This number is zero for n congruent to 0 or 2 modulo 3 and two otherwise.

For six bins the 22 blocks would therefore all have to be full P moves.
The second independent exclusion, meet_six, enumerates all possible
rank lists after 11 full moves from the descending start and after 11
inverse moves from the ascending goal. It requires a change of three
inversions at each step. The two sets of 3302 lists are disjoint.

Doubling lemma
--------------''')
s=s.replace('The first finite\nsearch','The first\nsearch')
s=s.replace('The resulting sequence is a fixed permutation','Once these flips are set, the sequence is a fixed permutation')
p.write_text(s)
p=Path('end.txt')
s=p.read_text()
t=Path('mitm6.py').read_text().split('goal=')[0].replace('def level','def half_six')+'''

def meet_six():
    goal = tuple(range(1, 13))
    forward = half_six(goal[::-1], False)
    backward = half_six(goal, True)
    require(len(forward) == len(backward) == 3302, "Incorrect midpoint counts")
    require(forward.isdisjoint(backward), "22-step midpoint found")
    return len(forward), len(backward)


def check_boundaries(n, word):
    # Independent replay using only boundary indices and destination labels.
    bins = [(i,i) for i in range(n,0,-1)]
    for i,_ in word:
        a,b = bins[i-1]
        c,d = bins[i]
        require(b > c, "Non-improving boundary")
        bins[i-1] = tuple(sorted((a,c)))
        bins[i] = tuple(sorted((b,d)))
    require(bins == [(i,i) for i in range(1,n+1)], "Boundary replay failed")


'''
s=s.replace('def apply(slots',t+'def apply(slots').replace('    for step,(i,flip)', '    check_boundaries(n, word)\n    for step,(i,flip)').replace('    if len(sys.argv) > 1:', '''    print("Disjoint six-bin midpoint sets of sizes", *meet_six())
    if len(sys.argv) > 1:''')
s=s.replace('        for n in sorted(sizes):','''        # Check an initial section of the family characterization as well.
        for n in range(2, 10000):
            m = n
            while m not in SEEDS and m % 2 == 1:
                m = (m+1)//2
            odd = (n-1) // ((n-1) & -(n-1))
            require((n == 6 or m in SEEDS) == (odd <= 31), "Family mismatch")
        for n in sorted(sizes):''')
p.write_text(s)
