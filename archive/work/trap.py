from functools import lru_cache
@lru_cache(None)
def six(s,k):
 if k==0:return () if s==tuple(j for j in range(1,7) for _ in range(2)) else None
 inv=sum(x>y for i,x in enumerate(s) for y in s[i+1:])
 if inv>3*k:return None
 for i in range(0,10,2):
  a,b,c,d=s[i:i+4]
  if b<=c:continue
  u=s[:i]+tuple(sorted([a,c])+sorted([b,d]))+s[i+4:]
  p=six(u,k-1)
  if p is not None:return (i//2+1,)+p
print(six(tuple(j for j in range(6,0,-1) for _ in range(2)),23))
