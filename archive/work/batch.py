import ast,sys
n=int(sys.argv[1])
w=sum([ast.literal_eval(open('pool'+str(q)).read()) for q in range(1,4)],[])
with open('cases','w') as f:
 for i,(l,v,r,s) in enumerate(w):
  inv=sum(x>y for j,x in enumerate(v) for y in v[j+1:])
  assert inv+3*(len(s)+len(r))==n*(2*n-1)
  print(i,l,*v,file=f)
