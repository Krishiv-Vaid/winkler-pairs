from derive import *
import ast
i,*a=map(int,open('out36').read().split())
t,u,v,b=ast.literal_eval(open('ctkey').read())[i]
print(t,u,v,b)
print(t,*u,*(a[::-1] if b else a),*v[::-1],file=open('check36','w'))
p=derived(36,'check36')
verify(36,p);assert norm(p,36)
import shutil
shutil.copy('check36','ans36ok')
