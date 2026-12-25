import ast,sys
def flat(p):return [v for a,b in p for v in (range(a,b) if b>a else range(a-1,b-1,-1))]
def verify(n,p):
 b=[[i,i] for i in range(1,n+1)]
 x=list(range(2*n,0,-1))
 for i in p:
  assert 1<=i<n
  l,r=b[i-1],b[i];a,c=min(l),max(r);l.remove(a);r.remove(c);l.append(c);r.append(a)
  j=2*i-2;u,v,w,z=x[j:j+4];x[j:j+4]=w,u,z,v
 assert b==[[i,i] for i in range(n,0,-1)],b
 assert len(p)==(n*(2*n-1)+2)//3
 if n%3!=1:assert x==list(range(1,2*n+1))
 print('VERIFIED',n,len(p))
def get(n):
 i,*m=map(int,open('w'+str(n)).read().split())
 x,y=ast.literal_eval(open('db'+str(n)).read())[i]
 print(i,x,y);return flat(x)+m+flat(y)[::-1]
if __name__=='__main__':
 n=int(sys.argv[1]);verify(n,get(n))
