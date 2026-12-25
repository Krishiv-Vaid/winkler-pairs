from pathlib import Path
root=Path('../../winkler-pairs')
t=Path('bw.tex').read_text()
def change(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
change('It preserves adjacency because $D$ maps each bin to its mirror bin.',r'''It preserves adjacency because $D$ maps each bin to its mirror bin. By Lemma 2, each exchange in $A$ crosses a boundary between adjacent bins. We may order the slots within each bin freely at the end.''')
change('Transport the later slot addresses through these free reorderings, and sort the copies within each bin at the end. The length is unchanged.', 'Update the remaining slot addresses after each free reordering. The length is unchanged.')
start=t.index('Let $S$ interchange')
end=t.index('\n\n',start)
change(t[start:end],r'''On positions, $S$ swaps the slots within each bin. On values, $F$ replaces each even rank $u$ by $2n+2-u$ and each odd rank $u$ by $2n-u$. Both are involutions. Since $F$ commutes with every position permutation, $J=FS$ satisfies
\[
 \conjugation
\]
Indeed, $S P_i S$ sends $(a,b\mid c,d)$ to $(b,d\mid a,c)$ at the same boundary $i$. Applying $J$ along $T$ takes the descending start to the ascending goal and $X$ to $Y=J(X)$. Reversing this path of inverse blocks gives $T^{\mathrm{rev}}$ from $Y$ to the goal.''')
change('The displayed formulas give', 'Thus')
change(r'Use $U$ only on bins 1 through $m$. In $T^{\mathrm{rev}}$ reverse the instruction list but still execute each instruction as $P_i$.',r'Use $U$ on the first $m$ bins. In $T^{\mathrm{rev}}$ reverse the order of the blocks, retaining each $P_i$.')
signature="Under the author's direction, OpenAI Codex conducted the searches, drafted the proofs and manuscript, and wrote the verification code."
note="I used OpenAI Codex to assist with this work. It ran the searches, drafted the proofs and manuscript, and wrote the verification code. I raised the question of whether the relabeling in Theorem 5 changes the boundary index."
change(signature,note)
change('The supplementary files contain the verification code, the boundary words and the table of 87 checked sizes. The results can be checked without repeating the discovery searches.', 'The supplementary files include the code, boundary words and results for all 87 sizes.')
readme=Path('README.md').read_text()
assert signature in readme
(root/'README.md').write_text(readme.replace(signature,note))
change(r'\usepackage{mathptmx}',r'''\usepackage{mathptmx,accsupp}
\newcommand{\extractmath}[2]{%
  \BeginAccSupp{method=hex,unicode,ActualText=#1}#2\EndAccSupp{}}''')
off=Path('offline.tex').read_text()
off+=r'''
% Use a single Unicode replacement for the entire displayed expression.
\def\extractmath#1#2{\special{pdf:literal direct /Span << /ActualText <FEFF#1> >> BDC}#2\special{pdf:literal direct EMC}}
'''
(root/'offline/offline.tex').write_text(off)
def equation(tex,text):
    return '% Plain text: '+text+'\n '+r'\extractmath{'+text.encode('utf-16-be').hex().upper()+'}{%\n  '+tex+'}'
block=r's_{2i}\quad s_{2i-1}^{\alpha}\quad s_{2i+1}^{\beta}.'
change(' '+block,equation(block,'s_{2i} s_{2i-1}^{α} s_{2i+1}^{β}.'))
change(r' \conjugation',equation(r'J P_i J = S P_i S = P_i^{-1} \qquad (1\le i<n).','J P_i J = S P_i S = P_i^{-1}  (1 ≤ i < n).'))
(root/'main.tex').write_text(t)
change(r'\usepackage{mathptmx,accsupp}',r'''\usepackage{mathptmx,accsupp}
\newcommand{\boundaryblock}{s_{2i}\quad s_{2i-1}^{\alpha}\quad s_{2i+1}^{\beta}.}''') if False else None
t=t.replace('  '+block,'  '+r'\boundaryblock').replace(r'\usepackage{mathptmx,accsupp}',r'''\usepackage{mathptmx,accsupp}
\newcommand{\boundaryblock}{s_{2i}\quad s_{2i-1}^{\alpha}\quad s_{2i+1}^{\beta}.}''')
t=t.replace('  J P_i J = S P_i S',r'  J\,P_i\,J = S\,P_i\,S')
off+=r'''
% Keep the script glyphs on the same text baseline for PDF readers
% that ignore ActualText and infer reading order from glyph coordinates.
\def\boundaryblock{\hbox{\it s\mathface ₂\it ᵢ}\quad
  \hbox{\it s\mathface ₂\it ᵢ\mathface ₋₁\it ᵅ}\quad
  \hbox{\it s\mathface ₂\it ᵢ\mathface ₊₁\it ᵝ}.}
'''
(root/'main.tex').write_text(t)
(root/'offline/offline.tex').write_text(off)
off=off.replace('XeTeXgenerateactualtext=1','XeTeXgenerateactualtext=0')
off=off.replace(r'\mathface ₂',r'\body ₂').replace(r'\mathface ₋₁',r'\body ₋₁').replace(r'\mathface ₊₁',r'\body ₊₁').replace(r'\it ᵅ',r'\raise3.6pt\hbox{\its α}').replace(r'\it ᵝ',r'\raise3.6pt\hbox{\its β}')
(root/'offline/offline.tex').write_text(off)
off=off.replace(r'\def\boundaryblock',r'''\font\blockdigits="STIX Two Text" at 9.55pt
\def\boundaryblock''').replace(r'\body ₂',r'\blockdigits ₂').replace(r'\body ₋₁',r'\blockdigits ₋₁').replace(r'\body ₊₁',r'\blockdigits ₊₁').replace(r'3.6pt\hbox{\its',r'2.9pt\hbox{\its')
(root/'offline/offline.tex').write_text(off)
off=off.replace(r'2.9pt\hbox{\its',r'2.35pt\hbox{\its').replace(r'\it ᵢ',r'\blockindex ᵢ').replace(r'\font\blockdigits',r'''\font\blockindex="Times New Roman Italic" at 12.2pt
\font\blockdigits''').replace(r'₁\raise',r'₁\kern0.5pt\raise')
(root/'offline/offline.tex').write_text(off)
off=off.replace('Keep the script glyphs', 'Keep the subscript glyphs')
t=t.replace(r'Read a block from left to right in time, with both exponents in $\{ 0,1\}$.',r'Read the block from left to right, with exponents $\alpha,\beta\in\{0,1\}$.')
t=t.replace('permutation, $J=FS$ satisfies','permutation, the involution $J=FS$ satisfies')
t=t.replace(r'Indeed, $S P_i S$ sends',r'Indeed, $S\,P_i\,S$ sends')
t=t.replace('Applying $J$ along $T$ takes the descending start to the ascending goal and $X$ to $Y=J(X)$. Reversing this path of inverse blocks gives', 'Since $J$ sends the descending list to the ascending list, applying it along $T$ gives a path of inverse blocks from the goal to $Y=J(X)$. Reversing this path gives')
t=t.replace('Thus $Y_j=X_j$ for', 'Substitution gives $Y_j=X_j$ for')
newnote='I used OpenAI Codex to assist with the searches, proofs, manuscript and verification code. It ran the searches, drafted the proofs and text, and wrote the code. I identified the need to distinguish slot positions from card values in Theorem 5.'
newnote='OpenAI Codex assisted with this work by running the searches, drafting the proofs and manuscript, and writing the verification code. I flagged the ambiguity in Theorem 5 about whether the relabeling changes the boundary index.'
t=t.replace(note,newnote)
(root/'README.md').write_text(readme.replace(signature,newnote))
(root/'main.tex').write_text(t)
(root/'offline/offline.tex').write_text(off)
