from pathlib import Path
import winkler_proof as w
import re
p=Path('main.tex')
s=p.read_text().split('\n\\cert{')[0].rstrip()+'\n'
s=re.sub(r'\$(\\texttt\{[0-9]+\})\$',r'\1',s)
s=s.replace('Write $n-1=q','For $n\\ge 2$ write $n-1=q').replace('If $n\\ge 2$ and $q\\le 37$, then','If $q\\le 37$, then')
s=s.replace('Theorem 1 covers each of these four sizes independently of those extra words.', 'Theorem 1 covers each of these four sizes independently of those extra words.')
s=s.replace('The boundary sequence \\texttt{11232134543213254321432} sorts six bins by Lemma 2 in 23 moves.', 'Greedy replay of \\texttt{11232134543213254321432} sorts six bins in 23 moves.')
s=s.replace('The first size outside the theorem is 40.', 'The first size outside the theorem is 40.')
for n,word in w.SEEDS.items():
 if n%2 and n!=11:continue
 if n==32:
  s+=r'''
\newpage
\section{B\quad Boundary certificates for 32 through 38}
Use the alphabet from Appendix A. In each group the first $s-1$ symbols give the opening sweep for size $s$. The last word supplies the base for all sizes $1+37\cdot 2^j$.
\par\vskip6pt
'''
 s+=f'\\cert{{{n}}}{{{len(word)}}}\n'
 for j in range(0,len(word),90):s+='\\linecode{'+word[j:j+90]+'}\n'
s+=r'''
\vskip10pt
\tableline
\captiontext{Certificate totals. The 19 groups in Appendices A and B contain 6,519 symbols. The separate 23-move word for six bins appears in Section 5.}
\end{document}
'''
s=s.replace('the appendix', 'the appendices').replace('The appendix prints','The appendices print').replace('in Appendix A', 'in Appendix A')
p.write_text(s)
