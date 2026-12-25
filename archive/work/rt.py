from inspect_v import *
import sys
for s in open(sys.argv[1]):
 i,n,*v=map(int,s.split())
 u=rev(v)
 print(i,n,*u)
