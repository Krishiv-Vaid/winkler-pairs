from reduce import *
import ast
from inspect_v import ok
db=ast.literal_eval(open('patchkey').read())
D={int(s.split()[0]):list(map(int,s.split()[2:])) for s in open('rd30')}
k,l,r,f=db[1043]
paths={}
for id in [1691,1692,1682,1683,1684,1685,1686,1687,1693,1694,1695,1696]:
 for t in range(len(r),4,-1):
  x=rev(D[id])
  try:
   for i in r[:t]:mv(x,i)
  except:continue
  for u in range(1,len(x)//2):
   y=x[:]
   try:mv(y,u)
   except:continue
   for i in r[t:]:
    try:mv(y,i)
    except:break
   else:
    if ok(y) and ok(rev(y)):paths[tuple(rev(y))]=(id,[],r[:t]+[u]+r[t:],0)
  paths[tuple(rev(x))]=(id,[],r[:t],0)
with open('local','w')as g:
 for i,x in enumerate(paths):print(i,len(x),*x,file=g)
open('localkey','w').write(repr(list(paths.values())))
