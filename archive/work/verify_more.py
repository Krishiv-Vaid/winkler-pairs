from extract import *
def load(n,name):
 t,*v=map(int,open(name).read().split())
 if name.startswith('defect'):
  t,j=divmod(t,100);v=[j]+v
 if name.startswith('rv'):v=v[::-1]
 u=iter(map(int,open('lib'+str(n)).readlines()[t].split()))
 def parse():
  a=[(next(u),next(u)) for j in range(next(u))]
  f,t=next(u),next(u)
  return a+[(f+j,n-j) for j in range(t)]
 x=parse();y=parse()
 return flat(x)+v+flat(y)[::-1]
def count(n,p):
 x=list(range(2*n,0,-1))
 bad=[]
 for step,i in enumerate(p):
  j=2*i-2;a,b,c,d=x[j:j+4]
  if a<c or b<d:bad.append((step,i,(a,b,c,d)))
  x[j:j+4]=sorted([a,c])+sorted([b,d])
 print('sorted',x==list(range(1,2*n+1)),'defects',bad)
if __name__=='__main__':
 n=int(sys.argv[1]);p=load(n,sys.argv[2]);verify(n,p);count(n,p)
