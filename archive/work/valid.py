from reduce import *
import sys
for line in open(sys.argv[1]):
 i,n,*x=map(int,line.split())
 if any(a>b for a,b in zip(x[::2],x[1::2])):continue
 if sum(a>b for j,a in enumerate(x) for b in x[j+1:])%3:continue
 print(line,end='')
