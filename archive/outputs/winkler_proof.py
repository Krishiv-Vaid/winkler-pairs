"""Winkler's sorting pairs in bins | Certificates and a doubling lemma

Run with Python 3. No external packages are needed.
  python3 winkler_proof.py            Check all seeds, small cases and lifts.
  python3 winkler_proof.py 24         Print the 376 one-based boundaries.
  python3 winkler_proof.py 26 --moves Print the cards to exchange at each step.

Problem
-------
Start with n bins in a row. Bin i contains two cards labelled i.
One move exchanges one card from each of two adjacent bins.
What is the minimum number a(n) of moves needed to reverse all bins?

Scope
-----
The proof and certificates give the exact value for every n from 1 through 39
and for infinitely many larger n. The full conjecture remains unresolved
here. For n >= 2 this covers exactly the sizes for which the odd
part of n-1 is at most 37. The first size left undecided here is 40.
The search that discovered the data is unnecessary for verification.

Write B(n) = ceil(n(2n-1)/3). The claimed exact answers are 0 at n=1,
23 at n=6, and B(n) at every n=1+(s-1)*2^j for s in SEEDS and j>=0.
The finite part of the proof consists of the actual integer operations
in this file. The induction for unbounded j is given below.

Lower bound for n >= 2
----------------------
Name cards by destination, so labels start in descending order. Each
cross-bin pair contributes 1 if inverted, 1/2 if equal, and 0 otherwise.
The total must decrease by 2n(n-1). A swap affects the moving pair and
the comparisons of each stationary card in the two bins with the card
across from it. Comparisons with external bins are unchanged in total.
Each of these three contributions decreases by at most 1.

Ignore exchanges between equal cards. If a touched bin starts or ends a
move with two identical cards, its stationary card has one tie in its
before/after comparisons. This costs at least 1/2 of the possible gain.
Both events cannot occur for that bin in the same swap. Every bin must
first lose a matching pair and later regain one. This includes a middle
bin as the end cards must pass through it. Thus 3 times the move count
is at least 2n(n-1)+n, as required.

At n=6 equality at 22 would force every move to achieve all its allowed
gain. In particular, the moving left card must exceed the moving right
card. Each stationary label must lie in the closed interval between
them, since outside it the comparison gains nothing. Therefore only
the largest left and smallest right labels can be exchanged. The first
search in exclude_22 tries every such boundary at every step and rules
out a solution. The 23-step witness is checked separately.

Distinct slots
--------------
Represent bin j by positions 2j-1 and 2j. Initially they hold ranks
2n,2n-1,...,1 in that order across the row. The two ranks 2i-1 and 2i
represent the same destination i. It suffices to sort the distinct ranks.

For a boundary i let P_i take (a,b | c,d) to (c,a | d,b). This exchanges
b and c, with free reorderings inside the two bins. An instruction can
also flip either resulting pair at no cost. The verifier records those
flips when it decodes a seed. The decoded word permutes fixed slots,
so it works with arbitrary objects substituted for the ranks.
All seed words start with the unmodified sweep P_1,...,P_(s-1). Each
seed is verified independently for its length, its slot permutation and
its effect in the original puzzle.

An equivalent reduced-word problem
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
--------------
Suppose a word on m bins sorts all 2m ranks in B(m) exchanges and starts
with that unmodified sweep. Allow arbitrary legal slot swaps and free
internal reorderings after the sweep. Put n=2m-1. Let T perform, in increasing
order of i=1,...,m-1, the sweep P_i,...,P_(n-i). Write U for the old word
with its first sweep deleted. Apply T, then U on the first m bins, then
the instructions of T in reverse order. Each step in that last part
still uses P.

Here are the slot calculations establishing the identity. A sweep from
bin i to bin b, on pairs (L_j,H_j), leaves (L_(i+1),L_i) at i, puts
(L_(j+1),H_j) at each i<j<b and leaves (H_b,H_i) at b. This follows
by following H_i rightwards. Consequently after t sweeps of T the
remaining interval t<j<=n-t has pairs (2(n-j-t+1),2(n-j)+1).
The first coordinate has shifted t positions and the second has stayed
put. Substituting at the fixed endpoints gives this state X after T.

  j < m    (4(m-j), 4(m-j)+2)
  j = m    (2, 2m-1)
  j = m+r  (2m-1-2r, 2m-1+2r) for 1 <= r < m.

Let S flip both slots within every bin. We have S P_i S = inverse(P_i).
Define f(u)=2n+2-u for even u, and f(u)=2n-u for odd u. Reversing the
slots within each bin and then applying f to every label sends the
descending start to the ascending goal. Applying these two operations
to X therefore gives the state Y required before the final reverse
list of instructions. Indeed slot flips conjugate each P to its inverse,
and relabelling commutes with every fixed permutation of positions.

Y agrees with X to the right of m. Its first m pairs are
  (4j-2, 4j) for j < m, then (2m-1, 4m-2).
Label the entries of this part of Y by position 1,...,2m. In these
position labels the corresponding part of X reads
  (2m-2,2m), (2m-4,2m-3), ..., (2,3), (1,2m-1),
where the interior pairs are (2(m-j),2(m-j)+1) for 2 <= j < m.
This is exactly the descending m-bin start after the first sweep, by
the same sweep formula. U sorts those labels, so it takes X to Y.

T has m(m-1) moves. The total is
  2m(m-1) + B(m) - (m-1) = B(2m-1).
The resulting word again starts with the required sweep. Induction
proves the assertion for all j. There is no reliance on large finite
tests as evidence for the induction step.

Why the opening sweep can always be arranged
-------------------------------------------
For the minimum a(m), the construction in fact gives the inequality

  a(2m-1) <= a(m) + (2m-1)(m-1)    for every m >= 2.

Here is why the sweep condition entails no extra cost.

First, retain the boundaries of any shortest solution. At each boundary
exchange the largest left label for the smallest right label if the
former is larger, otherwise skip the step. This greedy replay still
sorts. To prove this fix a threshold and let F_i count the labels above
it in bins 1 through i, including F_0=0. Only F_i changes at boundary i.
In the greedy replay its new value is

  max(F_(i-1), F_(i+1)-2, F_i-1).

Indeed one large card moves right precisely if the left bin has a large
card and the right bin has space for one. Otherwise the count is unchanged.
Every permitted swap is bounded below by the same expression, by the
capacity of the right bin and the limit of one exchanged card. Since
this expression is nondecreasing in every argument, the greedy counts
are at most the original counts after every step. The sorted final
counts are already the smallest possible for each threshold and prefix.
Thus the replay attains them all, determining the sorted bins. Minimality
rules out skipped steps.

Next, use two fixed physical slots per bin and distinguish copies. Each
exchange can be written as a transposition of two slots, with no internal
reordering needed. Follow the first copy of m to leave bin 1. If both
copies later share a bin, choose that tracked copy for the next move to
the right. It can never move left because every exchange is improving.
When it is in bin j<m, the next use of boundary j must move it right.
It therefore makes a sweep through fixed slots c_1,...,c_m, one per bin.

While it waits at j, all other swaps are either at boundaries less than
j or greater than j. Those on the left avoid c_j, so they are disjoint
from every remaining sweep transposition. Those on the right are
disjoint from every preceding sweep transposition. An earlier left
swap and a later right swap are disjoint from each other, since the
tracked bin index only increases. Hence commuting disjoint swaps
collects the word into A, the full sweep, B. Here A consists of right
swaps and B of left swaps, each retaining its original order. Swaps
after the tracked copy reaches m are included in B.

Let D be the permutation taking each initial slot to its final slot.
It sends every bin to its mirror bin. With right-to-left composition
we have D = B C A, where C is the sweep. Now

  (D A D^(-1)) B C = D.

Thus one may start with C, follow with B, and finish with A with all
its slot addresses mapped by D. Mirroring preserves adjacency. The
new sequence has the original length and achieves exactly D.

Finally, freely order the two slots of each initial bin so the tracked
card starts second and every subsequent c_j is first. During the sweep
use P at each step, so the tracked card stays second as it advances.
This only changes the internal ordering of the bins. Carry along the
slot addresses for the later swaps accordingly. At the end each pair
can be freely ordered to put the distinct ranks in ascending order.
This gives precisely the premise of the doubling construction with
a(m) in place of B(m). When m=2 the first sweep alone cannot finish
the task, and the same argument applies. In general, the remaining
instructions may use any pair of physical slots of adjacent bins.

Consequently the excess a(n)-B(n) cannot increase under n -> 2n-1.
A proof for all even n >= 2 other than 6 would suffice for the full
conjecture, using the separate verified seed 11. Indeed, repeatedly
replace an odd n>1 by (n+1)/2 until an even number is reached. If
this reaches 6 from a larger number, its predecessor was 11. The
missing step is a uniform construction for the remaining even sizes.

Coverage
--------
Write n-1 = q * 2^j with q odd. The substitution n -> 2n-1 doubles
n-1. For every odd q from 1 through 37 except 5 the file supplies the
even seed q+1. For q=5 use the exceptional solution at n=6 and start
the induction at 11 when j >= 1. Every additional seed also has odd
part of s-1 at most 37. This proves the stated coverage, since for
n=39 the odd part is 19 and for n=40 it is 39.

References
----------
Winkler's lower bound and the potential argument are discussed in
M. Strehler, arXiv:2612.11309v1, sections 2 and 5.
https://arxiv.org/abs/2612.11309
The odd-size recursion follows the sweep idea of H. Ito, J. Teruyama
and Y. Yoshida, Progress in Informatics 9 (2012), section 2.2.
https://www.nii.ac.jp/pi/n9/9_3.pdf
The distinct-slot formulation lets the verifier substitute any of the
included seed certificates. No claim of publication priority is made.
"""
import sys
from functools import lru_cache

# The character at index i stands for boundary i (one-based).
DIGITS = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
SEEDS = {
    2: (
        "11"
    ),
    4: (
        "1231231212"
    ),
    8: (
        "1234567345621234534232165476543234546123"
    ),
    10: (
        "1234567891321457687654345678923456781234567823456754321432365465"
    ),
    11: (
        "123456789a124327654389567876543564549a876897876512345678912345678234"
        "567123465"
    ),
    12: (
        "123456789ab23456789a34567894567876215234356214532434235768765987654a"
        "9876543ba987654327123456"
    ),
    14: (
        "123456789abcd1232435467856765ba98765434c5abcd9a98765bca7898767bab989"
        "a123456789abc123456789ab23456789a1234567893456784567213654"
    ),
    16: (
        "123456789abcdef3456789abcde456789abcd56789abc6789ab789aa432135465678"
        "945763234567874563243543256978aba987cba9876dcba98765edcba987654fedcb"
        "a98765431234567898abcde1234567"
    ),
    18: (
        "123456789abcdefgh23456789abcdefg3456789abcdef456789abcde56789abcd678"
        "9abc9ab89a3217832435674567898453243675654321234567563454387a9ba98cba"
        "987dcba9876edcba98765fedcba987654gfedcba9876543hgfedcba98765432b1234"
        "56789a"
    ),
    20: (
        "123456789abcdefghij23456789abcdefghi3456789abcdefgh456789abcdefg5678"
        "9abcdef6789abcde789abcd89abcba4321923456789a765432154653243678978654"
        "76567873243546542365987bacba9dcba98edcba987fedcba9876gfedcba98765hgf"
        "edcba987654ihgfedcba9876543jihgfedcba98765432b123456789a"
    ),
    22: (
        "123456789abcdefghijkl1876543421536765489876534768dcbaedcba9fedcba98g"
        "fedcba987hgfedcba9876ihgfedcba98765jihgfedcba987654kjihgfedcba987654"
        "3cdefghijklb23456789abcdefghijk123456789abcdefghijkihgfedcba98765432"
        "1hgfedcba98765432gfedcba9876543fedcba987654edcba98765dcba9876cba987b"
        "a98a9edcbjihgfedcbadefghijghifghefgdefedcbdc"
    ),
    24: (
        "123456789abcdefghijklmn23456789abcdefghijklm3456789abcdefghijkl45678"
        "9abcdefghijk56789abcdefghij6789abcdefghi789abcdefgh89abcdefg9abcdefa"
        "bcdedc54321b23456789abc987654321456789ab56789a6789734562435456327879"
        "a6898754345652768b743456a98dcedcbfedcbagfedcba9hgfedcba98ihgfedcba98"
        "7jihgfedcba9876kjihgfedcba98765lkjihgfedcba987654mlkjihgfedcba987654"
        "3nmlkjihgfedcba98765432d123456789abc"
    ),
    26: (
        "123456789abcdefghijklmnop2156789abcd6789abc987a9865437654356787654a9"
        "babc9878de654675a989aba9cd87678bcba98567654a9bfegfedhgfedcihgfedcbji"
        "hgfedcbakjihgfedcba9lkjihgfedcba98mlkjihgfedcba987nmlkjihgfedcba9876"
        "onmlkjihgfedcba98765323456789abcdefghijklmnop123456789abcdefghijklmn"
        "o23456789abcdefghijklmnc123456789abmlkjihgfedcba987654321lkjihgfedcb"
        "a98765432kjihgfedcba9876543jihgfedcba987654ihgfedcba98765hgfedcba987"
        "6gfedcba987fedcba98edcba9dcbaijklm"
    ),
    28: (
        "123456789abcdefghijklmnopqr56789abcde6789abcd789abc89ab9a67897654658"
        "765432345768789abcde6545f676a98978abcdabc9ab89a789678675654edcbagfhg"
        "feihgfedjihgfedckjihgfedcblkjihgfedcbamlkjihgfedcba9nmlkjihgfedcba98"
        "onmlkjihgfedcba987ponmlkjihgfedcba9876qponmlkjihgfedcba987653456789a"
        "bcde123456789abcdefghijklmnopqrf23456789abcde123456789abcdefghijklmn"
        "opqfghijklmnoponmlkjihgfedcba987654321nmlkjihgfedcba98765432mlkjihgf"
        "edcba9876543lkjihgfedcba987654kjihgfedcba98765jihgfedcba9876ihgfedcb"
        "a987hgfedcba98gfedcba9fedcbaedcbdclmno"
    ),
    30: (
        "123456789abcdefghijklmnopqrst456789abcdefghijklmnopqrs56789abcdefghi"
        "jklmnopqr6789abcdefghijklmnopq789abcdefghijklmnop89abcdefghijklmno9a"
        "bcdefghijklmnabcdefghijklmbcdefghijklcdefghijkdefghijefghifghgabcb98"
        "78656da798978a9bacba9864735645645efdcba7876987653456edcba987867354b9"
        "acba98dcba987edcba9876fedcba98765123456789abcde23456789abcdfe1234567"
        "gfhgihgfedjihgfedckjihgfedcblkjihgfedcbamlkjihgfedcba9nmlkjihgfedcba"
        "98onmlkjihgfedcba987ponmlkjihgfedcba9876qponmlkjihgfedcba98765rqponm"
        "lkjihgfedcba987654srqponmlkjihgfedcba9876543tsrqponmlkjihgfedcba9876"
        "5432feghijklmnopqrs123456789abcdefghijklmnopqr"
    ),
    31: (
        "123456789abcdefghijklmnopqrstu23435465476587659876a9876ba987cba987dc"
        "ba98edcba98fedcba9gfedcba9hgfedcbaihgfedcbajihgfedcbkjihgfedcblkjihg"
        "fedcmlkjihgfedcnmlkjihgfedonmlkjihgfedponmlkjihgfeqponmlkjihgferqpon"
        "mlkjihgfsrqponmlkjihgfedcba987654321tsrqponmlkjihg23456789abcdefghij"
        "klmnopqrstu3456789abcde456789abcd56789abc6789ab8798a9654323456784657"
        "657432143235465465798a93abcdebcda67898abc79ab689a78976545678765343fg"
        "hijklmnopqrstfghijklmnopqrsefghijklmnopqrefghijklmnopqdefghijklmnopd"
        "efghijklmnocdefghijklmncdefghijklmbcdefghijklbcdefghijkabcdefghijabc"
        "defghi9abcdefgh9abcdefg89abcdef89abcde789abcd789abc6789ab6789a567895"
        "6784567456345342321"
    ),
    32: (
        "123456789abcdefghijklmnopqrstuv256789abcdefghijklmnopqrstu6789abcdef"
        "ghijklmnopqrst789abcdefghijklmnopqrs89abcdefghijklmnopqr9abcdefghijk"
        "lmnopqabcdefghijklmnopbcdefghijklmnocdefghijklmndefghijklmefghijklfg"
        "hijkghijhi1876543gfedcba9876543256789abcdefgh6789abcdefg789abcdef89a"
        "bcde9abcdabc789ab654765487659876589a789434765678769abcdefgbcdefabcde"
        "h9abcdgf5a98978abcab9a897846765edcbijihkjihglkjihgfmlkjihgfenmlkjihg"
        "fedonmlkjihgfedcponmlkjihgfedcbqponmlkjihgfedcbarqponmlkjihgfedcba9s"
        "rqponmlkjihgfedcba98tsrqponmlkjihgfedcba987utsrqponmlkjihgfedcba9876"
        "vutsrqponmlkjihgfedcba987653456789abcdefgh23456789abcdefg123456789ab"
        "cdefghijklmnopqrstuhijklmnopqrst123456789abcdefghijklmnopqrs"
    ),
    34: (
        "123456789abcdefghijklmnopqrstuvwx456789abcdefghijklmnopqrstuvw56789a"
        "bcdefghijklmnopqrstuv6789abcdefghijklmnopqrstu789abcdefghijklmnopqrs"
        "t89abcdefghijklmnopqrs9abcdefghijklmnopqrabcdefghijklmnopqbcdefghijk"
        "lmnopcdefghijklmnodefghijklmnefghijklmfghijklghijkhijibcdca9b8a79687"
        "65456e7345f8697a89babcdcb9abg87edcfedcb6a987867545634567hba987659876"
        "gfedacba987654cbdcba9edcba98fedcba987123456789abcde23456789abcdhgfed"
        "cbba987654gfedcba9876534hg12345678ihjikjihgflkjihgfemlkjihgfednmlkji"
        "hgfedconmlkjihgfedcbponmlkjihgfedcbaqponmlkjihgfedcba9rqponmlkjihgfe"
        "dcba98srqponmlkjihgfedcba987tsrqponmlkjihgfedcba9876utsrqponmlkjihgf"
        "edcba98765vutsrqponmlkjihgfedcba987654wvutsrqponmlkjihgfedcba9876543"
        "xwvutsrqponmlkjihgfedcba98765432hgijklmnopqrstuvw123456789abcdefghij"
        "klmnopqrstuv"
    ),
    35: (
        "123456789abcdefghijklmnopqrstuvwxy23435465476587659876a9876ba987cba9"
        "87dcba98edcba98fedcba9gfedcba9hgfedcbaihgfedcbajihgfedcbkjihgfedcblk"
        "jihgfedcmlkjihgfedcnmlkjihgfedonmlkjihgfedponmlkjihgfeqponmlkjihgfer"
        "qponmlkjihgfsrqponmlkjihgftsrqponmlkjihgutsrqponmlkjihgvutsrqponmlkj"
        "ihwvutsrqponmlkjihgfedcba987654321xwvutsrqponmlkji23456789abcdefghij"
        "klmnopqrstuvwxy3456789abcdefg456789abcdef56789abcde6789abcd789abc89a"
        "ba9876543213456789a54657687234567823453423679abcdefgbcdef568454a98ab"
        "cde79abcd89abc9ab687689a5789267876546354hijklmnopqrstuvwxhijklmnopqr"
        "stuvwghijklmnopqrstuvghijklmnopqrstufghijklmnopqrstfghijklmnopqrsefg"
        "hijklmnopqrefghijklmnopqdefghijklmnopdefghijklmnocdefghijklmncdefghi"
        "jklmbcdefghijklbcdefghijkabcdefghijabcdefghi9abcdefgh9abcdefg89abcde"
        "f89abcde789abcd789abc6789ab6789a5678956784567456345342321"
    ),
    36: (
        "123456789abcdefghijklmnopqrstuvwxyzcba987657898defcdba9bcdefghaba9cd"
        "ecbadcbfgedcfede876543298786543765469abc87987654a98bab9acdbc7687989a"
        "b6afedcdfgh79efedcb8a9gfedcba98ihgfedcba985765478ihgfedcba34567891jk"
        "jilkjihmlkjihgnmlkjihgfonmlkjihgfeponmlkjihgfedqponmlkjihgfedcrqponm"
        "lkjihgfedcbsrqponmlkjihgfedcbatsrqponmlkjihgfedcba9utsrqponmlkjihgfe"
        "dcba98vutsrqponmlkjihgfedcba987wvutsrqponmlkjihgfedcba9876xwvutsrqpo"
        "nmlkjihgfedcba98765yxwvutsrqponmlkjihgfedcba98765423456789abcdefghij"
        "klmnopqrstuvwxyz23456789abcdefgh123456789abcdefghijklmnopqrstuvwxyij"
        "klmnopqrstuvwxhijklmnopqrstuvwvutsrqponmlkjihgfedcba987654321utsrqpo"
        "nmlkjihgfedcba98765432tsrqponmlkjihgfedcba9876543srqponmlkjihgfedcba"
        "987654rqponmlkjihgfedcba98765qponmlkjihgfedcba9876ponmlkjihgfedcba98"
        "7onmlkjihgfedcba98nmlkjihgfedcba9mlkjihgfedcbalkjihgfedcbkjihgfedcji"
        "hgfedihgfehgfgonmlkjihmlkjipjqrstuvk"
    ),
    38: (
        "123456789abcdefghijklmnopqrstuvwxyzAB2654578967896785345678a9a345678"
        "97654ba9876543cbdcbaedcba9fedcba98gfedcba987hgfedcba9876ihgfedcba987"
        "65jihgfedcba987654kjihgfedcba9876543123456789ab12lkjmlkjinmlkjihonml"
        "kjihgponmlkjihgfqponmlkjihgferqponmlkjihgfedsrqponmlkjihgfedctsrqpon"
        "mlkjihgfedcbutsrqponmlkjihgfedcbavutsrqponmlkjihgfedcba9wvutsrqponml"
        "kjihgfedcba98xwvutsrqponmlkjihgfedcba987yxwvutsrqponmlkjihgfedcba987"
        "6zyxwvutsrqponmlkjihgfedcba98765Azyxwvutsrqponmlkjihgfedcba987654lmn"
        "opqrstuvwxyzABk3456789abcdefghijklmnopqrstuvwxyzA23456789abcdefghijk"
        "lmnopqrstuvwxyz123456789abcdefghijklmnopqrstuvwxyxwvutsrqponmlkjihgf"
        "edcba987654321wvutsrqponmlkjihgfedcba98765432vutsrqponmlkjihgfedcba9"
        "876543utsrqponmlkjihgfedcba987654tsrqponmlkjihgfedcba98765srqponmlkj"
        "ihgfedcba9876rqponmlkjihgfedcba987qponmlkjihgfedcba98ponmlkjihgfedcb"
        "a9onmlkjihgfedcbanmlkjihgfedcbmlkjihgfedclkjihgfedkjihgfejihgfihgqpr"
        "stsuvuorwvntutxwvustsmrqrspqropqnopqrstsrqlutkmnoplmnopqrqsjklmnop"
    ),
    41: (
        "123456789abcdefghijklmnopqrstuvwxyzABCDE23435465476587659876a9876ba9"
        "87cba987dcba98edcba98fedcba9gfedcba9hgfedcbaihgfedcbajihgfedcbkjihgf"
        "edcblkjihgfedcmlkjihgfedcnmlkjihgfedonmlkjihgfedponmlkjihgfeqponmlkj"
        "ihgferqponmlkjihgfsrqponmlkjihgftsrqponmlkjihgutsrqponmlkjihgvutsrqp"
        "onmlkjihwvutsrqponmlkjihxwvutsrqponmlkjiyxwvutsrqponmlkjizyxwvutsrqp"
        "onmlkjAzyxwvutsrqponmlkjBAzyxwvutsrqponmlkCBAzyxwvutsrqponmlkjihgfed"
        "cba987654321DCBAzyxwvutsrqponml23456789abcdefghijklmnopqrstuvwxyzABC"
        "DE3456789abcdefghij456789abcdefghi56789abcdefgh6789abcdefg789abcdef8"
        "9abcde9abcdabcb23456789a34567894567876563452342132543456789a6789bcde"
        "fghijbcdefghi5678765643abcdefghabcdefg9abcdef9abcde54523789abcd89abc"
        "46789ab789a6789678567564543klmnopqrstuvwxyzABCDklmnopqrstuvwxyzABCjk"
        "lmnopqrstuvwxyzABjklmnopqrstuvwxyzAijklmnopqrstuvwxyzijklmnopqrstuvw"
        "xyhijklmnopqrstuvwxhijklmnopqrstuvwghijklmnopqrstuvghijklmnopqrstufg"
        "hijklmnopqrstfghijklmnopqrsefghijklmnopqrefghijklmnopqdefghijklmnopd"
        "efghijklmnocdefghijklmncdefghijklmbcdefghijklbcdefghijkabcdefghijabc"
        "defghi9abcdefgh9abcdefg89abcdef89abcde789abcd789abc6789ab6789a567895"
        "6784567456345342321"
    ),
    57: (
        "123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTU234354654765"
        "87659876a9876ba987cba987dcba98edcba98fedcba9gfedcba9hgfedcbaihgfedcb"
        "ajihgfedcbkjihgfedcblkjihgfedcmlkjihgfedcnmlkjihgfedonmlkjihgfedponm"
        "lkjihgfeqponmlkjihgferqponmlkjihgfsrqponmlkjihgftsrqponmlkjihgutsrqp"
        "onmlkjihgvutsrqponmlkjihwvutsrqponmlkjihxwvutsrqponmlkjiyxwvutsrqpon"
        "mlkjizyxwvutsrqponmlkjAzyxwvutsrqponmlkjBAzyxwvutsrqponmlkCBAzyxwvut"
        "srqponmlkDCBAzyxwvutsrqponmlEDCBAzyxwvutsrqponmlFEDCBAzyxwvutsrqponm"
        "GFEDCBAzyxwvutsrqponmHGFEDCBAzyxwvutsrqponIHGFEDCBAzyxwvutsrqponJIHG"
        "FEDCBAzyxwvutsrqpoKJIHGFEDCBAzyxwvutsrqpoLKJIHGFEDCBAzyxwvutsrqpMLKJ"
        "IHGFEDCBAzyxwvutsrqpNMLKJIHGFEDCBAzyxwvutsrqONMLKJIHGFEDCBAzyxwvutsr"
        "qPONMLKJIHGFEDCBAzyxwvutsrQPONMLKJIHGFEDCBAzyxwvutsrRQPONMLKJIHGFEDC"
        "BAzyxwvutsSRQPONMLKJIHGFEDCBAzyxwvutsrqponmlkjihgfedcba987654321TSRQ"
        "PONMLKJIHGFEDCBAzyxwvut23456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJK"
        "LMNOPQRSTU34542657658769876343a987ba987cba98dcba9854654edcba9fedcba9"
        "gfedcbahgfedcba7658765ihgfedcbjihgfedcb9876a9876532kjihgfedclkjihgfe"
        "dcmlkjihgfednmlkjihgfedonmlkjihgfeponmlkjihgfeba987cba987qponmlkjihg"
        "frqponmlkjihgf4345654dcba98edcba98276534321234565437654328987a9876ba"
        "98765cba987654dcba9876543edcba98765432fgfehgfedihgfedcjihgfedcbkjihg"
        "fedcbalkjihgfedcba9mlkjihgfedcba98nmlkjihgfedcba987onmlkjihgfedcba98"
        "76ponmlkjihgfedcba98765qponmlkjihgfedcba987654rqponmlkjihgfedcba9876"
        "543stuvwxyzABCDEFGHIJKLMNOPQRSTstuvwxyzABCDEFGHIJKLMNOPQRSrstuvwxyzA"
        "BCDEFGHIJKLMNOPQRrstuvwxyzABCDEFGHIJKLMNOPQqrstuvwxyzABCDEFGHIJKLMNO"
        "PqrstuvwxyzABCDEFGHIJKLMNOpqrstuvwxyzABCDEFGHIJKLMNpqrstuvwxyzABCDEF"
        "GHIJKLMopqrstuvwxyzABCDEFGHIJKLopqrstuvwxyzABCDEFGHIJKnopqrstuvwxyzA"
        "BCDEFGHIJnopqrstuvwxyzABCDEFGHImnopqrstuvwxyzABCDEFGHmnopqrstuvwxyzA"
        "BCDEFGlmnopqrstuvwxyzABCDEFlmnopqrstuvwxyzABCDEklmnopqrstuvwxyzABCDk"
        "lmnopqrstuvwxyzABCjklmnopqrstuvwxyzABjklmnopqrstuvwxyzAijklmnopqrstu"
        "vwxyzijklmnopqrstuvwxyhijklmnopqrstuvwxhijklmnopqrstuvwghijklmnopqrs"
        "tuvghijklmnopqrstufghijklmnopqrstfghijklmnopqrsefghijklmnopqrefghijk"
        "lmnopqdefghijklmnopdefghijklmnocdefghijklmncdefghijklmbcdefghijklbcd"
        "efghijkabcdefghijabcdefghi9abcdefgh9abcdefg89abcdef89abcde789abcd789"
        "abc6789ab6789a5678956784567456345342321"
    ),
}
SIX = (1,1,2,3,2,1,3,4,5,4,3,2,1,3,2,5,4,3,2,1,4,3,2)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def bound(n):
    return (n * (2*n - 1) + 2) // 3


def expected(n):
    return 0 if n == 1 else 23 if n == 6 else bound(n)


def exclude_22():
    goal = tuple(i for i in range(1, 7) for _ in range(2))

    @lru_cache(None)
    def reaches(s, left):
        if s == goal:
            return True
        if not left:
            return False
        for j in range(0, 10, 2):
            a, b, c, d = s[j:j+4]
            if b > c:
                t = s[:j] + tuple(sorted((a,c)) + sorted((b,d))) + s[j+4:]
                if reaches(t, left-1):
                    return True
        return False

    require(not reaches(goal[::-1], 22), "Unexpected shorter six-bin path")
    return reaches.cache_info().currsize


def half_six(s, back):
    frontier = {s}
    for t in range(11):
        nxt = set()
        for row in frontier:
            for j in range(0,10,2):
                a,b,c,d = row[j:j+4]
                if back:
                    if a < b and c < d and a < d:
                        nxt.add(row[:j]+(b,d,a,c)+row[j+4:])
                elif b > c and a > c and b > d:
                    nxt.add(row[:j]+(c,a,d,b)+row[j+4:])
        frontier = nxt
    return frontier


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


def apply(slots, i, flip):
    j = 2*i - 2
    a, b, c, d = slots[j:j+4]
    u, v = (a,c) if flip & 1 else (c,a)
    w, z = (b,d) if flip & 2 else (d,b)
    slots[j:j+4] = u, v, w, z


def seed(s):
    ranks = list(range(2*s, 0, -1))
    word = []
    for symbol in SEEDS[s]:
        i = DIGITS.index(symbol)
        require(1 <= i < s, "Invalid seed boundary")
        a, b, c, d = ranks[2*i-2:2*i+2]
        flip = int(c > a) + 2*int(d > b)
        apply(ranks, i, flip)
        word.append((i, flip))
    require(ranks == list(range(1, 2*s+1)), f"Seed {s} failed")
    require(len(word) == bound(s), f"Wrong length for seed {s}")
    require(word[:s-1] == [(j,0) for j in range(1,s)], "Incorrect opening")
    return word


def construct(n):
    if n in SEEDS:
        return seed(n)
    if n <= 1 or n % 2 == 0:
        raise ValueError(f"No seed supplied for {n} bins")
    m = (n+1)//2
    smaller = construct(m)
    T = [(j,0) for i in range(1,m) for j in range(i,n-i+1)]
    return T + smaller[m-1:] + T[::-1]


def verify(n, show=None):
    # Replay actual unordered piles labelled by origin, not destination.
    piles = [[i,i] for i in range(1,n+1)]
    goal = [p.copy() for p in piles[::-1]]
    ranks = list(range(2*n,0,-1))
    word = [] if n == 1 else ([(i,None) for i in SIX] if n == 6 else construct(n))
    require(len(word) == expected(n), f"Wrong length for {n}")
    check_boundaries(n, word)
    for step,(i,flip) in enumerate(word,1):
        require(1 <= i < n, "Out-of-range move")
        a, b = piles[i-1], piles[i]
        if n == 6:
            x,y = min(a), max(b)
        else:
            x = n - (ranks[2*i-1]-1)//2
            y = n - (ranks[2*i]-1)//2
            apply(ranks,i,flip)
        require(x in a and y in b and x != y, f"Illegal move {step}")
        if show == "moves":
            print(f"{step:5}   bin {i} gives {x}   bin {i+1} gives {y}")
        a.remove(x)
        b.remove(y)
        a.append(y)
        b.append(x)
    require(piles == goal, f"Incorrect final piles for {n}")
    if n not in (1,6):
        require(ranks == list(range(1,2*n+1)), "Incorrect distinct ranks")
    if show == "indices":
        print(*(i for i,flip in word))
    print(f"{n:5} bins   {len(word):8} swaps   verified")


if __name__ == "__main__":
    print("Six-bin exclusion checked over", exclude_22(), "state/depth pairs")
    print("Disjoint six-bin midpoint sets of sizes", *meet_six())
    if len(sys.argv) > 1:
        verify(int(sys.argv[1]), "moves" if "--moves" in sys.argv else "indices")
    else:
        sizes = set(range(1, 39+1)) | set(SEEDS)
        for s in SEEDS:
            sizes.update(1 + (s-1)*2**j for j in range(1,4))
        # Check an initial section of the family characterization as well.
        for n in range(2, 10000):
            m = n
            while m not in SEEDS and m % 2 == 1:
                m = (m+1)//2
            odd = (n-1) // ((n-1) & -(n-1))
            require((n == 6 or m in SEEDS) == (odd <= 37), "Family mismatch")
        for n in sorted(sizes):
            verify(n)
