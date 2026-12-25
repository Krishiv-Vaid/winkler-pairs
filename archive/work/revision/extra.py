from itertools import product
def block(a,i):
    k=2*i-2
    x,y,z,w=a[k:k+4]
    a[k:k+4]=z,x,w,y
def B(n):
    return (n*(2*n-1)+2)//3
for m in range(2,151):
    n=2*m-1
    T=[t for i in range(1,m) for t in range(i,n-i+1)]
    X=list(range(2*n,0,-1))
    for i in T:block(X,i)
    target=[(4*(m-j),4*(m-j)+2) for j in range(1,m)]+[(2,n)]+[(n-2*r,n+2*r) for r in range(1,m)]
    assert list(zip(X[::2],X[1::2]))==target
    Y=[u for j in range(1,m) for u in (4*j-2,4*j)]+[n,4*m-2]+X[2*m:]
    back=list(range(1,2*n+1))
    for i in T:
        k=2*i-2
        a,b,c,d=back[k:k+4]
        back[k:k+4]=b,d,a,c
    assert back==Y
    a=list(range(2*m,0,-1))
    for i in range(1,m):block(a,i)
    assert [Y[v-1] for v in a]==X[:2*m]
    assert B(n)-B(m)==2*len(T)-m+1
print('Checked every slot formula and the ceiling identity for 2 <= m <= 150.')
for l,r in product(range(3),repeat=2):
    left,right=[0]*(2-l)+[1]*l,[0]*(2-r)+[1]*r
    for prefix in range(12):
        expected=max(prefix,prefix+l+r-2,prefix+l-1)
        assert expected==prefix+l-max(0,max(left)-min(right))
        assert all(expected<=prefix+l-x+y for x in left for y in right)
print('Greedy threshold transitions checked.')
