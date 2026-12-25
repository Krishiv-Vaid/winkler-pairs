from pathlib import Path
p=Path('theorem.txt')
s=p.read_text().replace('and for infinitely many larger n. It does not prove the conjecture for\nall n. For n >= 2 this covers exactly the sizes for which the odd','and for infinitely many larger n. The full conjecture remains unresolved\nhere. For n >= 2 this covers exactly the sizes for which the odd')
s=s.replace('flips when it decodes a seed. Once these flips are set, the sequence is a fixed permutation\nof slots, so it works with arbitrary objects substituted for the ranks.', 'flips when it decodes a seed. The decoded word permutes fixed slots,\nso it works with arbitrary objects substituted for the ranks.')
s=s.replace('References\n----------','''Coverage
--------
Write n-1 = q * 2^j with q odd. The substitution n -> 2n-1 doubles
n-1. For every odd q from 1 through 31 except 5 the file supplies the
even seed q+1. For q=5 use the exceptional solution at n=6 and start
the induction at 11 when j >= 1. Every additional seed also has odd
part of s-1 at most 31. This proves the stated coverage, since for
n=33 the odd part is 1 and for n=34 it is 33.

References
----------''')
p.write_text(s)
