from itertools import permutations
def search(n,d):
 start=list(range(2*n))
 def rec(x,p):
  if len(p)==d:
   mate=[x[i^1] for i in range(2*n)]
   if any(i==j or mate[j]!=i for i,j in enumerate(mate)):return
   if not set(range(n-1))<=set(p):return
   print(n,d,p,mate);return True
  for i in range(n-1):
   a,b,c,e=x[i*2:i*2+4]
   if a>c or b>e:continue
   y=x[:];y[2*i:2*i+4]=[c,a,e,b]
   if rec(y,p+[i]):return True
 return rec(start,[])
for n in range(2,10):
 for d in range(4,18,2):
  if d>=n+1 and search(n,d):break
