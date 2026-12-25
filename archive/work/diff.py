from direct import *
import sys,collections
n=int(sys.argv[1])
def invcount(x):
 return sum(1 for i,a in enumerate(x) for b in x[:i] if b>a)
def check(m,j=0):
 c=collections.Counter()
 for line in open('data'+str(n)):
  i,l,*v=map(int,line.split())
  c[(invcount(v)-invcount(Q(m)))//3]+=1
 print(m,sorted(c.items())[:20])
for j in range(n//2-1,n//2+3):check(j)
