import random
from itertools import permutations
def J(a):
    n2=len(a)
    return [n2+(0 if u%2 else 2)-u for k in range(n2) for u in [a[k^1]]]
def step(a,i,inverse=False):
    k=2*i-2
    b=a.copy()
    w,x,y,z=b[k:k+4]
    b[k:k+4]=[x,z,w,y] if inverse else [y,w,z,x]
    return b
rng=random.Random(22)
checks=0
for n in range(2,101):
    asc=list(range(1,2*n+1))
    assert J(asc[::-1])==asc
    for a in [asc,asc[::-1],rng.sample(asc,len(asc))]:
        assert J(J(a))==a
        for i in range(1,n):
            assert J(step(J(a),i))==step(a,i,True)
            assert step(J(step(J(a),i)),i)==a
            checks+=1
for tup in permutations(range(1,5)):
    a=list(tup)
    assert J(step(J(a),1))==step(a,1,True)
print(checks,'boundary checks and all 24 local orders passed.')
