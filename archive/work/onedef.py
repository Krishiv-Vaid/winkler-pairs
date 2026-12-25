from inspect_v import *
import sys
for line in open(sys.argv[1]):
 i,m,*v=map(int,line.split())
 for j in range(2,m,2):
  if v[j-1]<v[j]:continue
  if v[j-2]>v[j] or v[j-1]>v[j+1]:continue
  b=v[:];b[j-1],b[j]=b[j],b[j-1]
  if ok(b) and ok(rev(b)):print(i*100+j//2,m,*b)
