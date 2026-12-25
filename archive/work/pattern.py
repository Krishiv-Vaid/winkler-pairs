from shapes import *
from ev import flat
def pattern(k):
 n=2*k
 p=[(k,1),(n,2)]+[(3+i,n-i) for i in range(k-1)]
 q=[(k,k-1),(k+1,k)]+[(2+i,n-i) for i in range(k-3)]
 def end(s):
  x=list(range(2*n,0,-1))
  for j in flat(s):mv(x,j)
  return x
 u,v=end(p),end(q)
 z=rev(both(u,v))
 assert sum(a>b for i,a in enumerate(z) for b in z[i+1:])+3*(len(flat(p))+len(flat(q)))==n*(2*n-1)
 return flat(p),flat(q),z
if __name__=='__main__':
 for k in range(9,26,2):
  _,_,z=pattern(k);print(k,len(z),*z)
