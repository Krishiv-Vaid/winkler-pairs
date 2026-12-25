s=open("fast.cpp").read()
s=s.replace('if(mode==1)s=y-v;', '''if(mode==1)s=y-v;
  if(mode==7)s=(v==l || y==r?100:0)+y-v;
  if(mode==8)s=(v==l?200:y==r?100:0)+y-v;
  if(mode==9)s=(y==r?200:v==l?100:0)+y-v;
  if(mode==10)s=y-v+(i==l||i==r-3?8:0);
  if(mode==11)s=2*(y-v)+x-w;
  if(mode==12)s=y-v+abs(i-(l+r)/2);
  if(mode==13)s=y-v-(i>l+8?i-l-8:0);
  if(mode==14)s=y-v+(i>l+8?i-l-8:0);
  if(mode==15)s=y-v+rnd()%3;''')
open('by.cpp','w').write(s)
