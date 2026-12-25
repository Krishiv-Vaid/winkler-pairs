exec(open('odd.py').read().split('print(')[0])
v=sum(b[:n//2],[])
for i in range(2,len(v)-1,2):
 u=[i if x==i+1 else i+1 if x==i else x for x in v]
 if any(x>y for x,y in zip(u[::2],u[1::2])):continue
 if any(u.index(x)<u.index(x+1) for x in range(1,n,2)):continue
 print(i//2,len(v),*u)
