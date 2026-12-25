from verify_more import *
def pos(p,n):
 x=list(range(2*n,0,-1))
 for i in p:
  j=2*i-2;a,b,c,d=x[j:j+4];x[j:j+4]=sorted([a,c])+sorted([b,d])
 return x==list(range(1,2*n+1))
def norm(p,n):
 for a in (p,p[::-1]):
  for b in (a,[n-i for i in a]):
   for j in range(len(p)):
    if b[j]!=1:continue
    w=b[j:]+[n-i for i in b[:j]]
    l=[];r=[];k=1
    for i in w:
     if i==k:k+=1
     elif i>k:l.append(i)
     else:r.append(i)
    if k!=n:continue
    v=list(range(1,n))+r+[n-i for i in l]
    if pos(v,n):return v
def seeds():
 d={2:[1,1],4:[1,2,3,1,2,3,1,2,1,2]}
 for n in (8,10,11,12,14,16,18,20,22,24,26,28,32):
  if n in (11,14):p=list(map(int,open('sol'+str(n)).read().split()))
  elif n==24:p=get(n)
  else:p=load(n,'defect'+str(n) if n%3==1 else 'v%da'%n)
  d[n]=p
 return d
if __name__=='__main__':
 for n,p in seeds().items():print(n,pos(p,n),bool(norm(p,n)))
