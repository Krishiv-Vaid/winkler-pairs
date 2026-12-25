from expand import *
def grow(v):
 for j in range(2):
  for u,i in expand(v if j==0 else rev(v)):
   if good(u):yield tuple(u if not j else rev(u)),(j,i)
def explore(m,h,s,depth=20):
 x=list(range(1,2*s+1))+[2*s+u for u in Q(m)]+list(range(2*(s+m)+1,2*(m+h)+1))
 l={tuple(x)}
 for d in range(1,depth+1):
  l={t for a in l for t,_ in grow(list(a))}
  print(d,len(l))
  if not l or len(l)>30000:break
if __name__=='__main__':
 explore(12,3,0);explore(12,3,1)
