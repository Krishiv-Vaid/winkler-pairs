from reduce import *
for n in range(8,19):
 for m in range(n//2-1,n//2+2):
  for s in [0,n-m,1]:
   v=list(range(1,2*s+1))+[u+2*s for u in Q(m)]+list(range(2*(s+m)+1,2*n+1))
   print(n*10000+m*100+s,2*n,*v)
