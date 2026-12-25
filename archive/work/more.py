s=open('shape.cpp').read()
s=s.replace('if(j>4&&abs(j-k)>ext&&j<n-3)continue;', 'if(j>3&&abs(j-k)>ext&&j<n-1)continue;').replace('if(j-i>3&&i>4&&abs(i-k)>ext)continue;', 'if(j-i>1&&i>3&&abs(i-k)>ext)continue;')
s=s.replace('f<=6','f<=6').replace('if(j+1>=h)store','if(j+1>=h && j+1<=h+1)store')
open('more.cpp','w').write(s)
