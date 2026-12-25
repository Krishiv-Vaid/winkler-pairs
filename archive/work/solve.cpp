#include <algorithm>
#include <iostream>
#include <vector>
#include <cstdlib>
#include <cstdint>
#include <random>
using namespace std;
int n=24,ans=376;
int a[40],b[40],path[1000],best;
long long cnt,limit;
using U=uint64_t;
U cache[1<<24],z[40][40][40];
mt19937_64 rnd(1234);
bool legal(int i){
 return a[i]>=a[i+1] && b[i]>=b[i+1] && b[i]>a[i+1] && (a[i]!=a[i+1] || a[i]==i) && (b[i]!=b[i+1] || b[i]==i+1);
}
void mv(int i){
 int x=a[i],y=b[i]; a[i]=a[i+1]; b[i]=x; a[i+1]=b[i+1]; b[i+1]=y;
}
void undo(int i){
 int x=a[i+1],y=a[i]; a[i]=b[i]; b[i]=b[i+1]; a[i+1]=y; b[i+1]=x;
}
int mode=0;
bool dfs(int d,U h,int forbid,int l,int r){
 if(++cnt>limit)return false;
 if(d>best){best=d;if(best>ans-8)cerr<<best<<" "<<cnt<<"\n";}
 if(d==ans)return true;
 U &q=cache[h&((1<<24)-1)];if(q==h)return false;q=h;
 while(a[l]==l && b[l]==l)l++;
 while(a[r]==r && b[r]==r)r--;
 struct M{int s,i;}; M m[40];int k=0;
 int mx=0;
 for(int i=l;i<r;i++){
  mx=max(mx,b[i]);
  if(mx<=i)return false;
  if((forbid>>i&1)||!legal(i))continue;
  int s=0;
  if(mode==0)s=max(r-a[i+1],b[i]-l)*30+b[i]-a[i+1];
  if(mode==1)s=b[i]-a[i+1];
  if(mode==2)s=(r-a[i+1])*40+b[i];
  if(mode==3)s=(b[i])*40-a[i+1];
  if(mode==4)s=min(abs(i-l),abs(i-r+1));
  if(mode==5)s=rnd()%50+3*(b[i]-a[i+1]);
  if(a[i]==a[i+1]||b[i]==b[i+1])s+=10000;
  int j=k++;while(j&&m[j-1].s<s){m[j]=m[j-1];j--;}m[j]={s,i};
 }
 for(int j=0;j<k;j++){
  int i=m[j].i;
  U g=h^z[i][a[i]][b[i]]^z[i+1][a[i+1]][b[i+1]];
  mv(i);g^=z[i][a[i]][b[i]]^z[i+1][a[i+1]][b[i+1]];
  path[d]=i;
  if(dfs(d+1,g,forbid&~(7<<(i-1)),l,r))return true;
  undo(i);
  if(cnt>limit)return false;
  forbid|=1<<i;
 }
 return false;
}
int main(int argc,char**argv){
 for(auto &t:z)for(auto &u:t)for(auto &v:u)v=rnd();
 n=atoi(argv[1]);ans=n*(2*n-1)/3;limit=atoll(argv[2]);mode=atoi(argv[3]);
 for(int i=1;i<=n;i++)a[i]=b[i]=n+1-i;
 int d=0,i;
 while(cin>>i){if(!legal(i)){cerr<<"illegal "<<i<<" "<<d<<endl;return 1;}mv(i);path[d++]=i;}
 U h=0;for(i=1;i<=n;i++){cerr<<a[i]<<","<<b[i]<<" ";h^=z[i][a[i]][b[i]];}cerr<<"\nstart "<<d<<"\n";
 if(dfs(d,h,0,1,n)){
  for(i=0;i<ans;i++)cout<<path[i]<<" ";cout<<endl;
 }
 cerr<<"best "<<best<<" cnt "<<cnt<<" time "<<clock()*1./CLOCKS_PER_SEC<<endl;
}
