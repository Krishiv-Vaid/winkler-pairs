from reduce import *
from inspect_v import ok
import sys,itertools
def side(k,sz):
 # begin with sz short or long W's then nest at offset
 init=list(range(2*k,0,-1))
 def rec(x,p,t):
  if t==0:
   for a in range(1,5):
    y=x[:];u=list(p)
    for i in range(a,(k+a+1)//2):
     j=k+a-i
     try:R(y,i,j)
     except:break
     u.append((i,j))
     if j<=k//2+5:yield y[:],u[:]
   return
  for a in [k,k-1,k-2,k-3]:
   for i in range(1,a):
    try:
     y=x[:];W(y,i,a)
    except:continue
    yield from rec(y,p+[(a,i)],t-1)
 yield from rec(init,[],sz)
def swap(j,k):return (2*k-j^1)+1
def conj(x):
 k=len(x)//2;return [swap(x[i^1],k) for i in range(2*k)]
def both(x,y):
 z=conj(y);pos={u:i+1 for i,u in enumerate(z)}
 for i,u in enumerate(x):
  if any(v<u and pos[v]>pos[u] for v in x[:i]):return
 v=[pos[u] for u in x];v=trim(v)
 while v[:2]==[1,2]:v=[u-2 for u in v[2:]]
 if not v:return []
 for p in (v,rev(v)):
  if not ok(p) or p[0]==1 or p[-1]==len(p):return
  if any(p[i]%2 and p[i+1]==p[i]+1 and p[i]!=i+1 for i in range(0,len(p),2)):return
 return v
def tryit(k,sz,cut):
 sets={}
 for s in range(sz+1):
  for x,p in side(k,s):
   sets.setdefault(tuple(x[-2*cut:]),{})[tuple(x)]=p
  print('sets',s,len(sets),sum(map(len,sets.values())),flush=True)
 ans={}
 for t,a in sets.items():
  other=tuple(swap(t[i^1],k) for i in range(len(t)))
  if other not in sets:continue
  for x,p in a.items():
   for y,q in sets[other].items():
    v=both(x,y)
    if v is not None:ans[tuple(v)]=p,q
 print('solutions',len(ans))
 for v in sorted(ans,key=len)[:4]:
  show(v);print(ans[v])
 return ans
if __name__=='__main__':tryit(*map(int,sys.argv[1:]))
