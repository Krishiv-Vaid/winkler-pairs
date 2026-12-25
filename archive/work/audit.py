import runpy,contextlib,io
p=runpy.run_path('../outputs/winkler_proof.py')
sizes=[int(s.split()[0]) for s in open('testlog').readlines()[2:]]
print(len(sizes),'sizes',max(sizes),'largest')
total=0
for n in sizes:
 if n in (1,6):continue
 w=p['construct'](n)
 a=list(range(2*n,0,-1));miss=0
 for i,flip in w:
  for j,omitted in [(2*i,False),(2*i-1,flip&1),(2*i+1,flip&2)]:
   if omitted:miss+=1;continue
   assert a[j-1]>a[j]
   a[j-1],a[j]=a[j],a[j-1]
 assert a==sorted(a)
 assert miss==2*(n%3==1)
print('All reduced expressions checked')
for n in sizes:
 f=io.StringIO()
 with contextlib.redirect_stdout(f):p['verify'](n,'moves')
 state=[[i]*2 for i in range(1,n+1)]
 k=0
 for k,s in enumerate(f.getvalue().splitlines()[:-1],1):
  t,b,i,g,x,c,j,h,y=s.split()
  i,j,x,y=map(int,(i,j,x,y))
  assert int(t)==k and j==i+1 and 1<=i<n
  L,R=state[i-1],state[j-1]
  L[L.index(x)],R[R.index(y)]=y,x
 assert state==[[i]*2 for i in range(n,0,-1)]
 assert k == (0 if n==1 else 23 if n==6 else -(-n*(2*n-1)//3))
 total+=k
print(total,'printed exchanges replayed')
