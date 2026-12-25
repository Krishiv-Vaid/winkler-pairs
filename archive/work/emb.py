from direct import *
import functools
@functools.lru_cache(None)
def pats(k):
 x=list(range(2*k,0,-1))
 fori=[Q(k),P(k),sub(list(range(2*k+2,0,-1)),1,1)]
 y=Q(k+1);W(y,1,k+1);fori.append([v-2 for v in y[2:]])
 return [(i,[ (u,v) for u in range(2*k) for v in range(u+1,2*k) if a[u]>a[v]],a) for i,a in enumerate(fori+list(map(mirror,fori))) if inv(a)%3==0]
def test(x,m):
 for s in range(0,len(x)-2*m+1,2):
  for p,pairs,a in pats(m):
   if all(x[i+s]>x[j+s] for i,j in pairs):
    y=x[:s]+yfrom(x[s:s+2*m],a)+x[s+2*m:]
    if ok(y) and ok(rev(y)):yield s//2,p,y
if __name__=='__main__':
 n=int(sys.argv[1]);f=open('data'+str(n))
 for r in f:
  i,l,*v=map(int,r.split())
  for m in range(n//2+1,n//2-4,-1):
   for s,p,y in test(v,m):print(i,m,p,s,*y)
