from exp2 import *
def dist(a):
 return sum(1 for i in range(0,len(a),2) if a[i]<a[i+1])
def growfull(v):
 for j in range(2):
  for u,i in expand(v if j==0 else rev(v)):
   w=u if not j else rev(u)
   if all(a<b or a==b+1 and a%2==0 for a,b in zip(w[::2],w[1::2])):
    yield tuple(w),(j,i)
def explorefull(n,m):
 x=Q(m)+list(range(2*m+1,2*n+1))
 l={tuple(x):[]}
 for d in range(1,100):
  l={t:w+[p] for a,w in l.items() for t,p in growfull(list(a))}
  if tuple(range(2*n,0,-1)) in l:print(n,m,l[tuple(range(2*n,0,-1))]);return
  if not l or len(l)>20000:break
 print(n,m,d,len(l))
if __name__=='__main__':
 for n in [8,9,11,12,14,15]:
  for m in range(n//2-1,n//2+2):
   if (n*(2*n-1)-inv(Q(m)))%3==0:explorefull(n,m)
