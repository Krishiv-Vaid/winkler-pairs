from pathlib import Path
import sys
root=Path('../../winkler-pairs')
author=sys.argv[1]
src=Path('orig.tex').read_text()
body=src[src.index(r'\newpage'):]
body=body.replace(r'\section{',r'\papersection{').replace(r'\subsection{',r'\papersubsection{')
body=body.replace('The first term counts untouched bins, the second uses the capacity of the right bin, and the third bounds the change.', 'The first term counts labels above $t$ in the untouched prefix. The second uses the capacity of the right bin, and the third bounds the change.')
body=body.replace('At its end the original replay minimizes each prefix count, so equality holds for every threshold and prefix.', 'At the goal all labels above $t$ occupy the rightmost available slots. This minimizes every prefix count, forcing equality for every threshold and prefix.')
body=body.replace('The middle transposition therefore swaps inverted ranks.', 'Thus the exchange across the boundary swaps inverted ranks, even if a bin was untouched.')
body=body.replace('The descending list has $n(2n-1)$ inversions. Proposition 3 gives Winkler\'s lower bound $a(n)\\ge B(n)$ immediately. It also specifies how much freedom remains in a word of optimal length when the bound is attained. Out of the two optional transpositions per block, the total number omitted must be', r'The descending list has $n(2n-1)$ inversions. Since a block removes at most three, Proposition 3 gives Winkler\'s lower bound $a(n)\ge B(n)$. If equality holds, the total number of omitted optional transpositions must be'.replace("\\'","'"))
body=body.replace('During a wait at bin $j$, classify each other exchange by whether its boundary is less than $j$ or greater than $j$. A left exchange avoids $c_j$ and hence all future sweep transpositions. A right exchange is disjoint from every past sweep transposition.', 'While the tracked card waits at bin $j$, call an exchange left or right according as its boundary is less than or greater than $j$. A left exchange uses only bins through $j$ and avoids $c_j$, so it misses all future sweep transpositions. A right exchange uses only bins beyond $j$, so it misses all past sweep transpositions.')
body=body.replace('With functions composed right to left, $D=BCA$. Consequently', 'With functions composed right to left, $D=BCA$. Substituting $BC=DA^{-1}$ gives')
body=body.replace('This gives the stated form.', 'All such reorderings are free, so the length is unchanged.')
body=body.replace('It sends the descending list to the ascending list. Since', 'This involution sends the descending list to the ascending list. Since')
body=body.replace('Thus $Y=J(X)$ is precisely the state from which $T^{\\mathrm{rev}}$ reaches the goal.', 'Applying $J$ to each state along $T$ therefore gives a path from the goal to $Y=J(X)$ using the inverse blocks. Traversing this path backwards gives precisely $T^{\\mathrm{rev}}$ from $Y$ to the goal.')
body=body.replace('The lengths of the sweeps in $T$ sum to $m(m-1)$. The word has length $2m(m-1)+a(m)-(m-1)$. Subtracting the identity $B(2m-1)=B(m)+(2m-1)(m-1)$ proves the assertion, including when the ceiling rounds up.',r'The sweeps in $T$ have lengths $2m-2,2m-4,\ldots,2$, totaling $m(m-1)$. The construction costs $2m(m-1)+a(m)-(m-1)$ moves. The arguments of the ceilings in $B(2m-1)$ and $B(m)$ differ by the integer $(2m-1)(m-1)$, so subtracting the lower bound gives the claim.')
body=body.replace('The last seven instructions of the four-bin solution sort them.',r'The last seven instructions of the four-bin solution, with boundaries \texttt{1231212}, sort these ranks.')
body=body.replace('At each of the five boundaries of a state of sorted pairs, try the improving greedy exchange when it exists. Cache the state together with the remaining number of steps.', 'For each state we sorted the two entries in each bin and tried every boundary admitting an improving greedy exchange. We cached each state together with the number of steps remaining.')
body=body.replace('the previous size was 11, which is already certified.', 'the previous size was 11, which is already certified.')
body=body.replace('The accompanying Python scripts use only the standard library. Run these commands in the repository root. The second command prints one exchange per line, naming cards by their original bins. The third reads the actual words from the LaTeX appendices and checks the generated move lists separately.', 'The accompanying programs use only the Python standard library. The following commands reproduce the verification, print the 24-bin solution with cards labeled by origin, and audit the manuscript and move lists, respectively.')
body=body.replace('The default run tests sizes 1 through 39, the 23 stored words and the first three lifts of each stored size, removing duplicates.', 'The test set consists of sizes 1 through 39, the 23 stored base sizes and the first three lifts of each base size, with duplicates removed.')
body=body.replace('Data and authorship note', 'Data availability and use of AI')
body=body.replace('The repository contains the complete verification code, boundary words and a table of all 87 checked sizes. Discovery searches are unnecessary for checking the results. OpenAI Codex carried out the searches, drafted the proofs and manuscript, and wrote the verification code under human direction. This draft has not undergone independent peer review. The comparisons with previous work refer to the cited versions and make no claim of priority.', 'The supplementary files contain the verification code, the boundary words and the table of 87 checked sizes. The results can be checked without repeating the discovery searches. Under the author\'s direction, OpenAI Codex conducted the searches, drafted the proofs and manuscript, and wrote the verification code.')
body=body.replace('Each line continues the preceding line for the same size. Concatenate without spaces. Use the zero-based index in the alphabet below as the boundary index. \\texttt{a} means 10 and \\texttt{A} means 36. Zero is unused.',r'Concatenate the lines for each size without spaces. Each symbol denotes its position in the following alphabet, counting from zero. Thus \texttt{a} denotes 10 and \texttt{A} denotes 36. Zero is unused.')
body=body.replace('Concatenate the lines for each size without spaces. Each symbol denotes its position in the following alphabet, counting from zero. Thus', 'Join the lines for each size. Count from zero in the alphabet below, so')
body=body.replace('Zero is unused.', 'Zero is unused.')
body=body.replace('The final ranks are increasing, and every transposition used removed one inversion.', 'Thus all ranks finish in order, and each transposition removes one inversion.')
body=body.replace('This gives the stated form.', 'This gives the stated form.')
body=body.replace('All such reorderings are free, so the length is unchanged.', 'The length is unchanged.')
body=body.replace('The lengths of the sweeps', 'The lengths of the sweeps')
body=body.replace('For every $m\\ge 2$', 'For every $m\\ge 2$')

front=Path('front.tex').read_text().replace('AUTHORNAME',author)
(root/'main.tex').write_text(front+body)
bw=Path('orig-offline.tex').read_text().split(r'\def\ink')[0]
bw=bw[:bw.index(r'\font\sf=')]+r'''\font\smallface="STIX Two Text/OT:-liga;-clig" at 10.2pt
\font\smallbold="Times New Roman Bold" at 10.2pt
\font\smallitalic="Times New Roman Italic" at 10.2pt
\font\heading="Times New Roman Bold" at 16.4pt
\font\subhead="Times New Roman Bold" at 12.5pt
\font\titleface="Times New Roman Bold" at 23pt
\font\subtitleface="Times New Roman" at 17pt
\font\byline="STIX Two Text/OT:-liga;-clig" at 14pt
'''+bw[bw.index(r'\font\mathface='):]
bw=bw.replace('at 11.8pt','at 11.55pt').replace('at 12pt','at 11.55pt')
(root/'offline/offline.tex').write_text(bw+Path('bw-tail.tex').read_text())
