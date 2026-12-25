from reduce import *
import random
random.seed(947)
ids=[int(s.split()[0]) for s in open('record')]
def samples(a,mode):
 b=rev(a)
 result=[]
 for y in (a,b):
  opts=[]
  for i in range(1,len(a)//2):
   p,q,r,s=y[2*i-2:2*i+2]
   if p>r and q>s:
    if p==r+1 and r%2 and r!=2*i-1:continue
    if s+1==q and q%2==0 and q!=2*i+2:continue
    opts.append((q-r+random.uniform(0,mode),i))
  if not opts:return
  result.append(max(opts))
 return result
cases={}
tries=0
D={int(s.split()[0]):list(map(int,s.split()[2:])) for s in open('rd30')}
while tries<4500:
 tries+=1
 key=random.choice(ids)
 a=D[key][:];l=[];r=[]
 revprob=random.choice([0,.25,.5,.75,1])
 for j in range(random.randint(14,68)):
  opts=samples(a,random.choice([0,0,1,3,5]))
  if not opts:break
  if random.random()<revprob:
   t=opts[1][1]
   a=rev(a);mv(a,t);a=rev(a);r.append(t)
  else:
   t=opts[0][1];mv(a,t);l.append(t)
 else:
  flipped=random.randint(0,1)
  if flipped:a=rev(a)
  cases[tuple(a)]=(key,l,r,flipped)
with open('paths','w') as f:
 for i,v in enumerate(cases):print(i,len(v),*v,file=f)
open('patchkey','w').write(repr(list(cases.values())))
print(len(cases))
