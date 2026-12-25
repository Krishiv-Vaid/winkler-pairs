from reduce import *
def anchored(x,side,path):
 if side:x=rev(x)
 for i in path:mv(x,i)
 return rev(x) if side else x
if __name__=='__main__':
 for n in [24,26,30,32]:
  x=list(range(2*n,0,-1))
  for i in range(1,n):mv(x,i)
  show(x)
