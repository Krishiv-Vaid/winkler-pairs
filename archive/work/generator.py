from rd import *
def quality(x):
 if x[0]==1 or x[-1]==len(x):return False
 if any(u%2 and v==u+1 and u!=i+1 for i,(u,v) in enumerate(zip(x[::2],x[1::2]))):return False
 return all(a<b for a,b in zip(x[::2],x[1::2]))
def clean(x):return quality(x) and quality(rev(x))
def enum(x,t,p=()):
 if not t:
  v,q=strip(x)
  if len(v)<=len(x)//2+9 and clean(v):
   yield v,p,q
  return
 m=len(x)//2
 for j in range(1,m):
  z=x[:]
  for i in range(j+1,m+1):
   try:mv(z,i-1)
   except:break
   if i-j>1 and (j>5 and abs(j-m//2)>3):continue
   if clean(z):yield from enum(z,t-1,p+((j,i),))
 for j in range(3,m+1):
  z=x[:]
  for i in range(j-1,0,-1):
   try:mv(z,i)
   except:break
   if i==j-1:continue
   if clean(z):yield from enum(z,t-1,p+((j,i),))
if __name__=='__main__':
 for k in [19,21,23,25,27,29,31,33]:
  y=rev(after(k));R(y,(k+1)//2,k-1);y=trim(y)
  d={}
  for v,p,q in enum(y,2):d[tuple(v)]=p
  print(k,len(d))
  for v in sorted(d,key=len)[:2]:print(d[v]);show(v)
