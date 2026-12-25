import sys
n=int(sys.argv[1]);db=open(sys.argv[2]).readlines()
def length(i):
 u=iter(map(int,db[i].split()))
 def p():
  a=[abs(next(u)-next(u)) for j in range(next(u))]
  f,t=next(u),next(u)
  return sum(a)+t*(n-f-t+1)
 return p()+p()
for s in open(sys.argv[3]):
 i,m,*v=map(int,s.split())
 if sum(a>b for j,a in enumerate(v) for b in v[j+1:])+3*length(i)==n*(2*n-1)+2:print(s,end='')
