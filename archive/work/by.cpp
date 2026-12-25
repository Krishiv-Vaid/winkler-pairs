#include <iostream>
#include <random>
#include <algorithm>
#include <vector>
using namespace std;
using U=uint64_t;
U cache[1<<24],z[80][80];mt19937_64 rnd(729);
int a[80],n,ans,path[1000],best,mode;
long long cnt,limit;
bool dfs(int d,U h,int forbid,int l,int r){
 if(++cnt>limit)return false;
 if(d>best)best=d;
 if(d==ans)return true;
 U &q=cache[h&((1<<24)-1)];if(q==h)return false;q=h;
 while(a[l]==l&&a[l+1]==l+1)l+=2;
 while(a[r]==r&&a[r-1]==r-1)r-=2;
 if(a[l]==l||a[r]==r)return false;
 int pmax=0;
 int pos[90];int minr[90];minr[r+1]=100;
 for(int i=r;i>=l;i--) {pos[a[i]]=i;minr[i]=min(a[i],minr[i+1]);}
 for(int i=l;i<=r;i+=2){
  int x=a[i],y=a[i+1];
  if(x<pmax||y>minr[i+2]){
   if(y>pmax&&x<minr[i+2])return false;
  }
  pmax=max(pmax,y);
 }
 int rev[90];
 for(int i=l;i<=r;i+=2){
  int x=pos[i+1],y=pos[i];
  rev[i]=x%2?x+1:x-1;rev[i+1]=y%2?y+1:y-1;
 }
 if(rev[l]==l||rev[r]==r)return false;
 pmax=0;
 for(int i=r;i>=l;i--)minr[i]=min(rev[i],minr[i+1]);
 for(int i=l;i<=r;i+=2){
  int x=rev[i],y=rev[i+1];
  if(y>pmax&&x<minr[i+2]&&(x!=i||y!=i+1))return false;
  pmax=max(pmax,y);
 }
 struct M{int s,i;};M m[40];int k=0;
 int mx=0,inv=0;
 for(int i=l;i<r-1;i+=2){
  int x=a[i],y=a[i+1],v=a[i+2],w=a[i+3];
  mx=max(mx,y);
  if(mx==i+1) {break;}
  if((forbid>>(i/2)&1)||x<v||y<w)continue;
  if((v%2==1&&v+1==x&&v!=i)||(w%2==1&&w+1==y&&w!=i+2))continue;
  int s=0;
  if(mode==0)s=max(r-v,y-l)*40+y-v;
  if(mode==1)s=y-v;
  if(mode==7)s=(v==l || y==r?100:0)+y-v;
  if(mode==8)s=(v==l?200:y==r?100:0)+y-v;
  if(mode==9)s=(y==r?200:v==l?100:0)+y-v;
  if(mode==10)s=y-v+(i==l||i==r-3?8:0);
  if(mode==11)s=2*(y-v)+x-w;
  if(mode==12)s=y-v+abs(i-(l+r)/2);
  if(mode==13)s=y-v-(i>l+8?i-l-8:0);
  if(mode==14)s=y-v+(i>l+8?i-l-8:0);
  if(mode==15)s=y-v+rnd()%3;
  if(mode==2)s=-i;
  if(mode==3)s=i;
  if(mode==4)s=rnd()%100;
  if(mode==5)s=abs(i-(l+r)/2);
  if(mode==6)s=-abs(i-(l+r)/2);
  int j=k++;while(j&&m[j-1].s<s){m[j]=m[j-1];j--;}m[j]={s,i};
 }
 for(int j=0;j<k;j++){
  int i=m[j].i;
  int x=a[i],y=a[i+1],v=a[i+2],w=a[i+3];
  U g=h^z[i][x]^z[i+1][y]^z[i+2][v]^z[i+3][w]^z[i][v]^z[i+1][x]^z[i+2][w]^z[i+3][y];
  a[i]=v;a[i+1]=x;a[i+2]=w;a[i+3]=y;path[d]=i/2+1;
  if(dfs(d+1,g,forbid&~(7<<(i/2+1)>>2),l,r))return true;
  a[i]=x;a[i+1]=y;a[i+2]=v;a[i+3]=w;
  if(cnt>limit)return false;
  forbid|=1<<(i/2);
 }
 return false;
}
int main(int argc,char**argv){
 for(auto &t:z)for(auto &v:t)v=rnd();
 limit=atoll(argv[1]);mode=atoi(argv[2]);int id;
 while(cin>>id>>n){
 for(int i=1;i<=n;i++)cin>>a[i];
 ans=0;cnt=0;best=0;
 for(int i=1;i<=n;i++)for(int j=1;j<i;j++)ans+=a[j]>a[i];
 ans/=3;
 if(dfs(0,rnd(),0,1,n)){
 cout<<id<<" ";for(int i=0;i<ans;i++)cout<<path[i]<<" ";cout<<endl;return 0;
 }
 if(best+3>=ans)cerr<<id<<" best "<<best<<"/"<<ans<<" cnt "<<cnt<<" time "<<clock()*1./CLOCKS_PER_SEC<<endl;
 }
}
