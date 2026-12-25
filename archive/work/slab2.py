def f(n):
 a=tuple(range(2*n))
 if n*(n-1)%3:return
 old={a:()}
 maxd=n*(n-1)//3
 allx=[old]
 for d in range(1,maxd+1):
  D={}
  for s,p in old.items():
   for i in range(0,2*n-2,2):
    x,y,z,t=s[i:i+4]
    u=s[:i]+(z,x,t,y)+s[i+4:]
    if x<z and y<t and y<z:D[u]=p+(i//2+1,)
  allx.append(D);old=D
  for s,p in D.items():
   v=tuple((2*n-1-j)^1 for j in s)
   if maxd-d<=d and v in allx[maxd-d]:
    print(n,d,p,allx[maxd-d][v]);return
 print(n,'no',len(old))
for n in range(2,9):f(n)
