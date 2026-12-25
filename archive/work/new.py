from sweep import *
from inspect_v import *
def steps(b,p,m):
 v=b.copy()
 if all(move(v,i) for i in m):return v,p+m
def select():
 for k in range(2,n,2):
  b,p=steps(init,[],list(range(n-1,k-1,-1)))
  for y,s in pre(b,p,2,n-1,0):
   t=target(y)
   xx=[[i,i] for i in range(n,0,-1)]
   pp=[]
   for j in range(3,n+1):
    xx,pp=steps(xx,pp,list(range(j-1, (2 if j==n-1 else 1+j//2)-1,-1)))
   x,r=steps(xx,pp,list(range(1,n)))
   v=check(x,t)
   print(k,v,rev(v) if v else 'NA')
   if v:
    yield len(v),v,r,s
w=list(select())
with open('new_cases','w') as f:
 for i,(l,v,r,s) in enumerate(w):print(i,l,*v,file=f)
open('newpool','w').write(repr(w))
