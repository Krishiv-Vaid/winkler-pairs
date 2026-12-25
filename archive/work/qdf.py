from reduce import *
import sys
for s in sys.argv[1:]:
 k=int(s)
 x=Q(k)
 for i in range(2,2*k,2):
  for d in [0,1]:
   y=x[:] if d==0 else rev(x)
   if not (y[i-2]<y[i]<y[i-1]<y[i+1]):continue
   y[i-1],y[i]=y[i],y[i-1]
   print(i//2,len(x),*y)
