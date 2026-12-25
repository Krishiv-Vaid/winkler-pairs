from pathlib import Path
f=Path('theorem.txt')
s=f.read_text().split('Normalizing a tight solution')[0]
s=s.replace('References\n----------',Path('lemma.txt').read_text()+'\nReferences\n----------').replace('put. Substitution at each newly fixed endpoint gives the state X after T:', 'put. Substituting at the fixed endpoints gives this state X after T.').replace('the instructions of T in reverse order. In that last part use P again,\nnot its inverse.', 'the instructions of T in reverse order. Each step in that last part\nstill uses P.').replace('with that unmodified sweep. Put','with that unmodified sweep. Allow arbitrary legal slot swaps and free\ninternal reorderings after the sweep. Put')
f.write_text(s)
