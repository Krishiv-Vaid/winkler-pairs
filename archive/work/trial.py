from next import *
def reduced(k):
 x=rev(read(34,670,2*k-34)[-1])
 W(x,1,3);W(x,1,(k+5)//2)
 assert x[:4]==[1,2,3,4]
 return [j-4 for j in x[4:]]
if __name__=='__main__':
 for k in [11,13,15,17,19,21,23]:
  x=reduced(k);show(x);show(rev(x))
  try:
   nest(x,1,k+1);show(x)
  except:show(x)
