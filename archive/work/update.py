from pathlib import Path
p=Path('basegen.py')
s=p.read_text().replace('for n in (29','''from derive import derived
d[34]=load(34,'rvfinal34')
d[38]=derived(38,'ans38')
if Path('ans36ok').exists():d[36]=derived(36,'ans36ok')
for n in (29''')
p.write_text(s)
p=Path('build.py')
s=p.read_text().replace('mx=33 if 30 in d else 29','mx=39 if 36 in d else 35')
s=s.replace('f.write_text(s)','''q=mx-2
family='at most '+str(q)+(' or equal to 37' if mx==35 else '')
s=s.replace('at most 31',family).replace('through 31 except 5',f'through {q} except 5').replace('n=33 the odd part is 1 and for n=34 it is 33.',f'n={mx} the odd part is {(mx-1)//2} and for n={mx+1} it is {mx}.').replace('here is 34.',f'here is {mx+1}.').replace('odd <= 31','odd <= 37' if mx==39 else 'odd <= 33 or odd == 37')
if mx==35:s=s.replace('even seed q+1.', 'even seed q+1. It also supplies the seed 38 for q=37.')
f.write_text(s)''')
p.write_text(s)
