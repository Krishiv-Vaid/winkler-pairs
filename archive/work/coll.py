from next import *
import random
random.seed(4366)
D={int(s.split()[0]):list(map(int,s.split()[2:])) for s in open('uni36')}
def opt(x,r):
 q=[]
 for j in range(2,len(x),2):
  a,b,c,d=x[j-2:j+2]
  if a>c and b>d:
   if c%2 and c+1==a and c!=j-1 or b%2==0 and d+1==b and b!=j+2:continue
   q.append((b-c+random.random()*r,j//2))
 if q:return max(q)[1]
if __name__=='__main__':
 cases={}
 for _ in range(6500):
  t=random.choice(list(D)[:random.choice([8,16,50,866])])
  z=D[t][:];u=[];v=[];pr=random.choice([0,0.15,0.35,0.5,0.8])
  for i in range(random.randint(15,100)):
   b=random.random()<pr
   if b:z=rev(z)
   j=opt(z,random.choice([0,1,2,5,9]))
   if not j:break
   mv(z,j);(v if b else u).append(j)
   if b:z=rev(z)
  else:
   b=random.choice([True,False])
   if b:z=rev(z)
   if ok(z) and ok(rev(z)):cases[tuple(z)]=(t,u,v,b)
 print(len(cases))
 with open('ct36','w') as f:
  for i,z in enumerate(cases):print(i,len(z),*z,file=f)
 open('ctkey','w').write(repr(list(cases.values())))
