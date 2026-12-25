from direct import *
def good(v):
 if v[0]==1 or v[-1]==len(v):return False
 for i in range(0,len(v),2):
  if v[i]>v[i+1] or (v[i]%2 and v[i+1]==v[i]+1 and v[i]!=i+1):return False
 return True
def gen(n,s,c):
 k=n//2
 opt=[]
 for m in range(k+3,k-3,-1):
  for j,u in enumerate([Q(m),P(m),sub(list(range(2*(m+1),0,-1)),1,1)]):
   if inv(u)%3!=n*(2*n-1)%3:continue
   for h,v in enumerate([u,mirror(u)]):
    opt.append((m,j,h,v))
 targets={}
 for r in range(s+1):
  for x,p in side(n,r):
   for m,j,h,v in opt:
    if not k-c<=m<=k+c:continue
    if not all(x[i]<x[i+2] or x[i]>x[i+2] and v[i]>v[i+2] or x[i]>x[i+2] and v[i]<v[i+2] for i in []):continue
    if any(x[i]<x[i+2] and v[i]>v[i+2] for i in range(0,len(v)-2,2)):continue
    if any(x[i]<x[i+1] and v[i]>v[i+1] for i in range(len(v)-1)):continue
    z=yfrom(x,v)
    if not good(z):continue
    iz=[0]*len(z)
    for i,val in enumerate(z):iz[(val-1)^1]=(i^1)+1
    if not good(iz):continue
    if any(v[i]>v[l] and x[i]<x[l] for i in range(len(v)) for l in range(i+1,len(v))):continue
    if ok(z) and ok(iz):targets[tuple(z)]=(p,m,j,h)
  print(r,len(targets),file=sys.stderr)
 return targets
if __name__=='__main__':
 n,s,c=map(int,sys.argv[1:]);d=gen(n,s,c)
 with open('z'+str(n),'w') as f:
  for i,z in enumerate(d): print(i,len(z),*z,file=f)
 open('key'+str(n),'w').write(repr(list(d.values())))
