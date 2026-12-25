from ev import *
def get2(n,book,win):
 i,*p=map(int,open(win).read().split())
 u=iter(map(int,open(book).readlines()[i].split()))
 def parse():
  a=[(next(u),next(u)) for j in range(next(u))]
  f,t=next(u),next(u)
  return a+[(f+j,n-j) for j in range(t)]
 x=parse();y=parse();print(i,x,y,p)
 return flat(x)+p+flat(y)[::-1]
if __name__=='__main__':
 n=int(sys.argv[1]);verify(n,get2(n,*sys.argv[2:]))
