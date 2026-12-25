from pathlib import Path
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):exec(open('basegen.py').read())
f=Path('../outputs/winkler_proof.py')
dig="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
mx=39 if 36 in d else 35
s=Path('theorem.txt').read_text().replace('MAXIMUM',str(mx))+Path('code.txt').read_text()
for n in sorted(d):
 if n==45:continue
 p=norm(d[n],n);assert p
 a=''.join(dig[i] for i in p)
 s+=f'    {n}: (\n'+''.join('        "'+a[i:i+68]+'"\n' for i in range(0,len(a),68))+'    ),\n'
s+=Path('end.txt').read_text().replace('MAXIMUM',str(mx))
q=mx-2
family='at most '+str(q)+(' or equal to 37' if mx==35 else '')
s=s.replace('at most 31',family).replace('through 31 except 5',f'through {q} except 5').replace('n=33 the odd part is 1 and for n=34 it is 33.',f'n={mx} the odd part is {(mx-1)//2} and for n={mx+1} it is {mx}.').replace('here is 34.',f'here is {mx+1}.').replace('odd <= 31','odd <= 37' if mx==39 else 'odd <= 33 or odd == 37')
if mx==35:s=s.replace('even seed q+1.', 'even seed q+1. It also supplies the seed 38 for q=37.')
f.write_text(s)
