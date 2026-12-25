#include <algorithm>
#include <iostream>
#include <random>
using namespace std;
using U=uint64_t;
U cache[1<<22],z[80][80];mt19937_64 rnd(729);
int n,ans,path[1000],best,mode;
long long cnt,limit;
struct S{
 int a[72],b[72];
 void init(){for(int i=0;i<n;i++)b[a[i]^1]=i^1;}
 void sw(int i){
 int x=a[i],y=a[i+1],v=a[i+2],w=a[i+3];
 a[i]=y;a[i+1]=w;a[i+2]=x;a[i+3]=v;
 for(int t=i;t<i+4;t++)b[a[t]^1]=t^1;
 }
 void us(int i){
 int x=a[i],y=a[i+1],v=a[i+2],w=a[i+3];
 a[i]=v;a[i+1]=x;a[i+2]=w;a[i+3]=y;
 for(int t=i;t<i+4;t++)b[a[t]^1]=t^1;
 }
 bool val(int x,int y){return x<y || (x==y+1&&(x&1));}
 bool feasible(int *u,int j){
 int i=u[j]&~1;return val(u==a?b[i]:a[i],u==a?b[i+1]:a[i+1]);
 }
 bool dfs(int d,U h,int block,int bb){
 if(++cnt>limit)return false;
 if(d>best)best=d;
 if(d==ans)return true;
 U &q=cache[h&((1<<22)-1)];if(q==h)return false;q=h;
 struct M{int s,i,j;};M m[80];int k=0;
 for(int side=0;side<2;side++){
 int *u=side?b:a;
 for(int i=0;i<n-2;i+=2){
 if((side?bb:block)>>(i/2)&1)continue;
 int x=u[i],y=u[i+1],v=u[i+2],w=u[i+3];
 if(x>y||v>w||x>w||!val(y,w)||!val(x,v))continue;
 int s=0;
 if(mode==0)s=y-v;
 if(mode==1)s=v-y;
 if(mode==2)s=-i;
 if(mode==3)s=i;
 if(mode==4)s=-abs(i-n/2);
 if(mode>=5)s=(mode%2?y-v:v-y)+rnd()%mode;
 if(y>w||x>v)s+=200;
 int j=k++;while(j&&m[j-1].s<s){m[j]=m[j-1];j--;}m[j]={s,i,side};
 }}
 for(int j=0;j<k;j++){
 int i=m[j].i,side=m[j].j;
 if(side)swap(a,b);
 U g=h;
 for(int t=i;t<i+4;t++)g^=side?z[a[t]^1][t^1]:z[t][a[t]];
 sw(i);
 bool ok=true;
 for(int t=i;t<i+4;t++){g^=side?z[a[t]^1][t^1]:z[t][a[t]];ok&=feasible(a,t);}
 if(side)swap(a,b);
 path[d]=(side?-1:1)*(i/2+1);
 int mask=~((7<<i/2)>>1);
 if(ok&&dfs(d+1,g,side?block:block&mask,side?bb&mask:bb))return true;
 if(side)swap(a,b);us(i);if(side)swap(a,b);
 if(cnt>limit)return false;
 if(side)bb|=1<<(i/2);else block|=1<<(i/2);
 }
 return false;
 }
};
int main(int argc,char**argv){
 for(auto &t:z)for(auto &v:t)v=rnd();
 limit=atoll(argv[1]);mode=atoi(argv[2]);int id;
 while(cin>>id>>n){
 S x={};for(int i=0;i<n;i++){cin>>x.a[i];x.a[i]--;}x.init();
 ans=0;cnt=0;best=0;
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)ans+=x.a[j]<x.a[i];
 if(ans%3)continue;ans/=3;
 if(x.dfs(0,rnd(),0,0)){
 cout<<id<<" ";for(int i=0;i<ans;i++)cout<<path[i]<<" ";cout<<endl;
 }
 cerr<<id<<" best "<<best<<"/"<<ans<<" cnt "<<cnt<<endl;
 }}
