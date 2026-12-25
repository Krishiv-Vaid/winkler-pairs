from random import Random
import runpy
r=Random(123)
def check(n,w):
 a=[i for i in range(2*n)]
 def label(x):return n-x//2
 A=[];C=[];B=[];tracked=None;j=0
 for i in w:
  i-=1
  ls=[2*i,2*i+1];rs=[2*i+2,2*i+3]
  r.shuffle(ls);r.shuffle(rs)
  p=max(ls,key=lambda z:(label(a[z]),a[z]==tracked));q=min(rs,key=lambda z:label(a[z]))
  if label(a[p])<=label(a[q]):continue
  if i==j and j<n-1:
   if j==0:tracked=a[p]
   assert a[p]==tracked
   C.append((p,q));j+=1
  elif i<j:B.append((p,q))
  else:A.append((p,q))
  a[p],a[q]=a[q],a[p]
 assert j==n-1 and [label(t) for t in a]==[i//2+1 for i in range(2*n)]
 D={x:i for i,x in enumerate(a)}
 new=C+B+[(D[p],D[q]) for p,q in A]
 b=list(range(2*n))
 for p,q in new:
  assert abs(p//2-q//2)==1
  b[p],b[q]=b[q],b[p]
 assert a==b
 assert all(y[1]==z[0] for y,z in zip(C,C[1:]))
 assert len(C)==n-1
proof=runpy.run_path('../outputs/winkler_proof.py')
for n in range(2,30):
 w=[i for i,v in proof['construct'](n)] if n!=6 else proof['SIX']
 for _ in range(20):check(n,w)
for n in range(2,35):
 for _ in range(15):
  w=[r.randrange(1,n) for i in range(3*n*n)]+list(range(1,n))* (2*n)
  check(n,w)
print('1055 normalization tests passed')
