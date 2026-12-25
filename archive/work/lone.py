from shapes import *
def yfrom(x,v):
 b=x[:]
 for j,u in enumerate(v):b[u-1]=x[j]
 return b
def inv(v):
 return sum(x>y for i,x in enumerate(v) for y in v[i+1:])
def calc(n):
 k=n//2
 x=list(range(2*n,0,-1));nest(x,1,n);show(x)
 for m in (k-1,k,k+1):
  for a in [Q(m),P(m)]:
   for v in (a,[2*m+1-u for u in a[::-1]]):
    z=yfrom(x,v);show(z)
    print('deficit',inv(z)-inv(x)+inv(v),inv(z)%3,ok(z),ok(rev(z)))
if __name__=='__main__':calc(int(sys.argv[1]))
