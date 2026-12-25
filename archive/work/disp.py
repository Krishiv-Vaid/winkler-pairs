exec(open('odd.py').read().split('print')[0])
k=n//2
def sh():print(' '.join('%2d/%2d'%tuple(t) for t in b[:k]))
sh()
for i in range(3,(k+4)//2):r(i,k+3-i)
sh()
for c in sys.argv[2:]:exec(c)
