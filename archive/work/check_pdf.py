from pathlib import Path
import pdfplumber, re, collections
src=Path("main.tex").read_text()
words = re.findall(r"\\linecode\{(.*?)\}",src)
print('Certificate lines',len(words))
with pdfplumber.open('winkler-pairs.pdf') as f:
 all_lines = []
 for i,p in enumerate(f.pages,1):
  s=p.extract_text(x_tolerance=1)
  assert '(cid:' not in s
  if i>=8:
   lines=s.splitlines()
   all_lines.extend(lines)
  coords=[c for c in p.chars if c['text'].strip()]
  print(i,round(min(c['x0'] for c in coords)),round(max(c['x1'] for c in coords)),round(min(c['top'] for c in coords)),round(max(c['bottom'] for c in coords)))
  assert all(c['x0']>=60 and c['x1']<=552 and c['top']>20 and c['bottom']<770 for c in coords)
 assert len(f.pages)==9
 for word in words:
  assert word in all_lines,word
  del all_lines[:all_lines.index(word)+1]
 print(sum(map(len,words)),'matching certificate characters in the PDF')
