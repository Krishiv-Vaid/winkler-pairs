import sys,itertools
n=int(sys.argv[1])
init=[[i,i] for i in range(n,0,-1)]
def move(b,i):
 a,h=b[i-1];c,d=b[i]
 if a<c or h<d or (a==c and a!=i) or (h==d and h!=i+1):return False
 b[i-1]=[c,a];b[i]=[d,h]
 return True
def pre(b,p,j,stop,exts):
 if j>stop:
  yield b,p
  return
 t=(j+1)//2
 for x in ([t] if j<=stop-exts else [t,t-1,t+1,t+2,1,2,3,4,t-2]):
  v=b.copy()
  if x<=0 or x>=j:continue
  steps=list(range(j-1,x-1,-1))
  if all(move(v,i) for i in steps):
   yield from pre(v,p+steps,j+1,stop,exts)
def push(b,p,q):
 if not q:
  yield b,p
  return
 j=next(i for i in range(n,0,-1) if b[i-1][1]!=i or b[i-1][0]!=i)
 for x in range(1,j):
  if b[x-1][1]!=j:continue
  v=b.copy()
  steps=list(range(x,j))
  if all(move(v,i) for i in steps):
   yield from push(v,p+steps,q-1)
def target(y):
 t=[[] for j in range(n+1)]
 for j,(a,b) in enumerate(y):
  t[n+1-b].append(2*j+1);t[n+1-a].append(2*j+2)
 for u in t:
  if u and (u[0]-1)//2==(u[1]-1)//2:u.reverse()
 return t
def check(b,t):
 a=[0]*(n+1);v=[]
 for j,(x,y) in enumerate(b):
  u=t[x][a[x]];a[x]+=1
  w=t[y][a[y]];a[y]+=1
  if x==y and x==j+1:u,w=w,u
  if u>w and x!=y:return
  if (u-1)//2==(w-1)//2 and u!=2*j+1 and x!=y:return
  v.extend([u,w])
 for i,x in enumerate(sum(b,[])):
  for j in range(i):
   if v[j]>v[i] and b[j//2][j%2]<x:return
 while len(v)>1 and v[-2:]==[len(v)-1,len(v)]:v=v[:-2]
 if v and (v[0]==1 or v[-1]==len(v)):return
 return v
def enum(k,q):
 S={}
 for b,p in pre(init,[],2,n,k):
  for x,r in push(b,p,q):
   S[tuple(sum(x,[]))]=(x,r)
 T={tuple(sum(y,[])):(target(y),s) for y,s in pre(init,[],2,n-q,k)}
 print(len(S),len(T),file=sys.stderr)
 count=0
 for x,r in S.values():
  for t,s in T.values():
   v=check(x,t)
   if v:
    count+=1
    yield len(v),v,r,s
 print(count,file=sys.stderr)
if __name__=='__main__':
 for q in range(1,4):
  w=sorted(enum(int(sys.argv[2]),q))
  if w:print(q,w[0][0:2])
  open('pool'+str(q),'w').write(repr(w))
