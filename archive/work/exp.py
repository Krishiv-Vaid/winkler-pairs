import sys
n=int(sys.argv[1])
b=[[i,i] for i in range(n,0,-1)]
p=[]
def m(i):
 a,h=b[i-1];c,d=b[i];assert a>=c and h>=d and (a!=c or a==i) and(h!=d or h==i+1)
 b[i-1]=[c,a];b[i]=[d,h];p.append(i)
def w(i,j):
 for l in range(j-1,i-1,-1):m(l)
def r(i,j):
 for l in range(i,j):m(l)
def show():
 print(len(p),b)
for c in sys.argv[2:]:
 exec(c)
