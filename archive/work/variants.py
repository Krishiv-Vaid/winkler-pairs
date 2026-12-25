from inspect_v import *
exec(open('odd.py').read().split('print(')[0])
v=sum(b[:n//2],[])
def mirror(a):return [len(a)+1-j for j in a[::-1]]
for i,u in enumerate([rev(v),mirror(v),mirror(rev(v)),v]):print(i,len(u),*u)
