from ev import *
def full(n):
 return list(range(1,n))
def tri(n):
 return flat([(i,n+1-i) for i in range(1,n//2+1)])
def lift(p,m):
 n=2*m-1
 assert p[:m-1]==full(m)
 return tri(n)+p[m-1:]+tri(n)[::-1]
def ranks(n,p):
 a=list(range(2*n,0,-1))
 for i in p:
  j=2*i-2;x,y,z,t=a[j:j+4]
  a[j:j+4]=sorted([x,z])+sorted([y,t])
 return a
for n in [4,12,24]:
 if n==4:p=full(n)*2+full(n-1)*2
 if n==12:p=[n-i for i in map(int,open('sol12').read().split())]
 if n==24:p=get(n)[::-1];p=[n-i for i in p]
 print(n,p[:n]);print(ranks(n,p))
 if p[:n-1]==full(n):
  for i in range(3):
   p=lift(p,n);n=2*n-1;verify(n,p)
