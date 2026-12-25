def sim(n,k):
 b=[[i,i] for i in range(n,0,-1)]
 def mv(i):
  print(i,end=" ")
  a,h=b[i-1];c,d=b[i];assert a>=c and h>=d
  b[i-1]=[c,a];b[i]=[d,h]
 def w(i,j):
  for l in range(j-1,i-1,-1):mv(l)
 def r(i,j):
  for l in range(i,j):mv(l)
 for i in range(1,k+1):
  w(i,n+1-i);w(i,next(x for x in range(i+1,n+1) if b[x-1][0]==i))
 return b
import sys;sim(int(sys.argv[1]),int(sys.argv[2]))
