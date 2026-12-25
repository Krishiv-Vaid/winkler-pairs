from trial import *
def after(k):
 x=reduced(k)
 for j in range(1,(k+1)//2):R(x,j,k+2-j)
 return trim(x)
def strip(y,side=0):
 y=y[:];p=[]
 while y:
  m=len(y)//2;i=y.index(2*m)//2+1
  if i==m:return y,p
  try:
   z=y[:];R(z,i,m)
  except:return y,p
  if z[-2]!=2*m-1:return y,p
  p.append((i,m));y=trim(z)
 return y,p
if __name__=='__main__':
 for k in [15,17,19,21,23]:
  x=after(k)
  v,p=strip(rev(x));print(k,p);show(v);show(rev(v))
