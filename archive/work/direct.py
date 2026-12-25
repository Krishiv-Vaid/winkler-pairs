from lone import *
def mirror(a):return [len(a)+1-u for u in a[::-1]]
def f(n):
 k=n//2
 x=list(range(2*n,0,-1));nest(x,1,n)
 for m in range(k,k-4,-1):
  for j,u in enumerate([Q(m),P(m),sub(list(range(2*(m+1),0,-1)),1,1)]):
   for s,v in enumerate([u,mirror(u)]):
    z=yfrom(x,v)
    if inv(z)%3==0:print(m*10+2*j+s,len(z),*z)
if __name__=='__main__':f(int(sys.argv[1]))
