from shapes import *
from ev import flat
def read(n,i,delta=4):
 arr=list(map(int,open('lib'+str(n)).readlines()[i].split()))
 u=iter(arr)
 def cv(j):
  if j>n-5:return j+delta
  if j>4:return j+delta//2
  return j
 def parse():
  a=[(cv(next(u)),cv(next(u))) for j in range(next(u))]
  f,t=next(u),next(u)
  return a+[(f+j,n+delta-j) for j in range(t+delta//2)]
 p,q=parse(),parse()
 n+=delta
 def end(s):
  x=list(range(2*n,0,-1))
  for j in flat(s):mv(x,j)
  return x
 a,b=end(p),end(q)
 z=both(a,b)
 if not z:return
 if sum(a>b for i,a in enumerate(z) for b in z[i+1:])+3*(len(flat(p))+len(flat(q)))!=n*(2*n-1):return
 return flat(p),flat(q),z
if __name__=='__main__':
 for n in (36,38):
  a=n-4
  f=open('patterns'+str(n),'w')
  ids=[670,671,669,668,41,40,42,43,1602,1603,1920,1921]
  for t in dict.fromkeys(ids+list(range(2098))):
   try:r=read(a,t)
   except:continue
   if not r:continue
   v=r[-1]
   for i,x in enumerate((v,rev(v))):print(t*2+i,len(x),*x,file=f)
