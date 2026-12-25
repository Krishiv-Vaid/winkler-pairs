from inspect_v import rev
def P(k):
 a=[2,2*k,2*k-4,2*k-2]
 for i in range(3,k+1):a.extend([max(2*k-2*i,1) if i!=k-1 else 3,2*k+5-2*i])
 return a
def mv(x,i):
 j=2*i-2
 a,b,c,d=x[j:j+4];assert a>c and b>d
 x[j:j+4]=c,a,d,b
def R(x,i,j):
 for u in range(i,j):mv(x,u)
def W(x,i,j):
 for u in reversed(range(i,j)):mv(x,u)
def show(x):print(' '.join('%2d/%2d'%tuple(x[i:i+2]) for i in range(0,len(x),2)))
def nest(x,i,j):
 while i<j:R(x,i,j);i+=1;j-=1
def trans(x,back):
 y=rev(x)
 for i in back:mv(y,i)
 return rev(y)
if __name__=='__main__':
 import sys
 k=int(sys.argv[1]);x=P(k);show(x)
 for c in sys.argv[2:]:exec(c);show(x)
def Q(k):return [2,2*k]+[v for a in range(2*k-2,3,-2) for v in (a,a+1)]+[1,3]
def trim(x):
 while x[-1:]==[len(x)] and x[-2]==len(x)-1:x=x[:-2]
 return x
def reduce(x,i=2):
 k=len(x)//2
 nest(x,i,k);x=rev(x);nest(x,i,k);return trim(x)
def sub(x,t,first=2):
 k=len(x)//2
 for _ in range(2):
  for i in range(t):R(x,first+i,k-i)
  x=rev(x)
 return trim(x)
