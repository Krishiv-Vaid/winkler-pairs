def rev(v):return [(v.index((i^1)+1)^1)+1 for i in range(len(v))]
def ok(v):
 return all(v[i]<v[i+1] and (v[i:i+2]==[i+1,i+2] or v[i+1]<max(v[:i],default=0) or v[i]>min(v[i+2:],default=100)) for i in range(0,len(v),2))
if __name__=='__main__':
 for i,s in enumerate(open('cases')):
  if i in [0,2,715,730,840]:
   v=list(map(int,s.split()))[2:]
   print(v,ok(v),rev(v),ok(rev(v)))
