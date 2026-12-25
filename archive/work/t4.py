def sim(n,upto=None):
 b=[[i,i] for i in range(n,0,-1)]
 def mv(i):
  a,h=b[i-1];c,d=b[i];assert a>=c and h>=d
  b[i-1]=[c,a];b[i]=[d,h]
 def w(i,j):
  for k in range(j-1,i-1,-1):mv(k)
 for j in range(2,(upto or n)+1):
  w((j+1)//2,j)
 w(1,n-2);w(n//2,n-1);w(n//2,n);print(n,b)
 return b
for n in [12,18,24,26]: sim(n,n-3)
