from direct import *
def expand(a):
 for j in range(0,len(a)-2,2):
  c,x,y,b=a[j:j+4]
  if c<x and y<b and c<b:
   v=a[:];v[j:j+4]=[x,b,c,y]
   yield v,j//2+1
def bb(m,h):
 x=Q(m)+list(range(2*m+1,2*(m+h)+1))
 level={tuple(x)}
 for d in range(1,21):
  level={tuple(t) for a in level for t,i in expand(list(a)) if good(t)}
  print(d,len(level))
  if d<4:
   for a in list(level)[:3]:show(a)
  if len(level)>30000:break
def good(v):
 return all(v[i]<v[i+1] for i in range(0,len(v),2))
if __name__=='__main__':bb(12,3)
