from anchor import *
from pathlib import Path
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()): d=seeds()
if Path('prize30').stat().st_size:
 from extract import get2
 with contextlib.redirect_stdout(io.StringIO()):d[30]=get2(30,'LB30','prize30')
d[30]=load(30,"rvfinal30")
from derive import derived
d[34]=load(34,'rvfinal34')
d[38]=derived(38,'ans38')
if Path('ans36ok').exists():d[36]=derived(36,'ans36ok')
for n in (29,31,35,41,45,57):
 with contextlib.redirect_stdout(io.StringIO()):
  import runpy
  x=runpy.run_path('../outputs/winkler.py')
  p=x['verify'](n)
 print(n,pos(p,n),bool(norm(p,n)))
 if n>32 or n==31:d[n]=p
for n in sorted(d):
 t=norm(d[n],n);print(n,bool(t))
 if t:verify(n,t)
