from reduce import *
import sys
n=int(sys.argv[1])
for t in range((n+2)//4,0,-1):
 x=sub(list(range(2*n,0,-1)),t,1)
 for i in range(0,t+1):
  if i:
   try:
    for j in [2*i,2*i-1]:W(x,i,1+x[::2].index(j))
   except:break
  v=[u-2*i for u in x[2*i:]]
  if all(v.index(j)>v.index(j+1) or v.index(j)==j-1 and v.index(j+1)==j for j in range(1,len(v),2)):
   print(100*t+i,len(v),*v)
