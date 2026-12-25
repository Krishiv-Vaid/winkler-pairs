from all import *
n,s,c=map(int,sys.argv[1:4]);D=tryit(n,s,c)
with open('sh'+str(n),'w') as f:
 for i,v in enumerate(sorted(D,key=len)):print(i,len(v),*v,file=f)
open('db'+str(n),'w').write(repr([D[v] for v in sorted(D,key=len)]))
