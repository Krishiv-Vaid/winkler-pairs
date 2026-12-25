from reduce import *
from inspect_v import ok
import random
random.seed(1201)
d={}
for line in open('tb34'):
 t,l,*v=map(int,line.split())
 if t not in (41,40,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59):continue
 for j in range(450):
  x=v[:];w=[]
  for k in range(75):
   opts=[]
   for i in range(1,len(x)//2):
    a,b,c,e=x[2*i-2:2*i+2]
    if b<=c:continue
    if a>c and b>e:
     if c%2 and a==c+1 and c!=2*i-1:continue
     if e%2 and b==e+1 and b!=2*i+2:continue
     opts.append((b-c+random.uniform(0,j%8),i))
    elif a<c and b<e:
     z=x[:];z[2*i-1],z[2*i]=c,b
     if ok(z) and ok(rev(z)):d[tuple(z)]=(t,w+[i])
   if not opts:break
   i=max(opts)[1];mv(x,i);w.append(i)
a=list(d);random.shuffle(a);print(len(a))
with open('co34','w') as f:
 for i,v in enumerate(a[:4000]):print(i,len(v),*v,file=f)
open('ck34','w').write(repr([d[v] for v in a[:4000]]))
