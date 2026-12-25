exec(open('new.py').read().split('def select')[0])
def select(ext):
 S={}
 for b,p in pre([[i,i] for i in range(n-1,0,-1)],[],2,n-1,ext):
  val=steps([[n,n]]+b,[i+1 for i in p],list(range(1,n)))
  if val:
   x,r=val
   S[tuple(sum(x,[]))]=(x,r)
 T={}
 for k in range(1,n):
  b,p=steps(init,[],list(range(n-1,k-1,-1)))
  for y,s in pre(b,p,2,n-1,ext):
   T[tuple(sum(y,[]))]=(target(y),s)
 print(len(S),len(T),flush=True)
 ct=0
 for x,r in S.values():
  for t,s in T.values():
   v=check(x,t)
   if v and ok(v) and ok(rev(v)):
    yield len(v),v,r,s
w=sorted(select(int(sys.argv[2])))
print(len(w),w[0][:2] if w else '')
with open('new_cases','w') as f:
 for i,(l,v,r,s) in enumerate(w):print(i,l,*v,file=f)
open('newpool','w').write(repr(w))
