from anchor import *
for n,p in seeds().items():
 p=norm(p,n)
 print(n,p[n-1:n*2])
