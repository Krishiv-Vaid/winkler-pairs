from next import *
from anchor import norm,verify
def derived(n,filename):
 t,*a=map(int,open(filename).read().split())
 p,q,x=read(n-4,t//2)
 if t%2:a=a[::-1]
 return p+a+q[::-1]
if __name__=='__main__':
 n=int(sys.argv[1]);p=derived(n,'ans'+str(n));verify(n,p);print(bool(norm(p,n)))
