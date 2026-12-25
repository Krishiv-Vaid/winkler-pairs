from anchor import *
import ast
i,*w=map(int,open('localhit').read().split())
id,l,r,f=ast.literal_eval(open('localkey').read())[i]
print(i,id,l,r,f)
p=l+(w[::-1] if f else w)+r[::-1]
open('rvdone30','w').write(' '.join(map(str,[id]+p)))
v=load(30,'rvdone30');verify(30,v)
print('norm',bool(norm(v,30)));verify(30,norm(v,30))
