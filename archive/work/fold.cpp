#include <algorithm>
#include <iostream>
#include <random>
using namespace std;
int n,N,D,l[40],u[40],path[1000],best;
long long cnt,lim;
using U=uint64_t;
U cache[1<<24],z[40][40][40];
mt19937_64 rnd(1234);
int mode,level;
bool dfs(int d,U h,int forbid,int mask){
 if(++cnt>lim)return false;
 U &q=cache[h&((1<<24)-1)];if(q==h)return false;q=h;
 if(d>best)best=d;
 if(d==D){
 for(int i=1;i<=n;i++)if(l[i]+u[i]!=N)return false;
 return true;
 }
 int seen=0;
 for(int i=1;i<=n;i++){
  int x=l[i],y=u[i];
  if(x<=n)seen|=1<<x;
  if(y<=n)seen|=1<<y;
  if(y>n && (seen & (1<<(N-y))) && x+y!=N)return false;
  if(x>n && (seen & (1<<(N-x))))return false;
 }
 struct M{int s,i;};M m[40];int k=0;
 for(int i=1;i<=n;i++){
  if(forbid>>i&1)continue;
  int a=l[i],b=u[i],c=i==n?N-b:l[i+1],e=i==n?N-a:u[i+1];
  if(a<=c||b<=e||(i==n&&(b<=n||(mask>>(N-b)&1))))continue;
  int s=0;
  if(mode==0)s=i;
  if(mode==1)s=-i;
  if(mode==2)s=(b-c);
  if(mode==3)s=-abs(a+c-N)-abs(b+e-N);
  if(mode==4)s=rnd()%100;
  if(mode==5)s=(a+c==N)+(b+e==N);
  if(mode==6)s=-abs(b-c);
  int j=k++;while(j&&m[j-1].s<s){m[j]=m[j-1];j--;}m[j]={s,i};
 }
 for(int j=0;j<k;j++){
  int i=m[j].i;
  int a=l[i],b=u[i],c=i==n?N-b:l[i+1],e=i==n?N-a:u[i+1];
  U g=h^z[i][a][b]^z[i][c][a];
  l[i]=c;u[i]=a;
  if(i<n){l[i+1]=e;u[i+1]=b;g^=z[i+1][c][e]^z[i+1][e][b];}
  path[d]=i;
  if(dfs(d+1,g,forbid&~(7<<(i-1)),i==n?mask|(1<<c):mask))return true;
  l[i]=a;u[i]=b;if(i<n){l[i+1]=c;u[i+1]=e;}
  if(cnt>lim)return false;
  forbid|=1<<i;
 }
 return false;
}
int main(int argc,char**argv){
 for(auto &t:z)for(auto &q:t)for(auto &v:q)v=rnd();
 n=atoi(argv[1])/2;N=n*2+1;lim=atoll(argv[2]);mode=atoi(argv[3]);D=(n*(4*n-1)/3+n)/2;
 for(int i=1;i<=n;i++)l[i]=u[i]=N-i;
 if(dfs(0,1,0,0)){
  cerr<<"yes ";for(int i=0;i<D;i++)cout<<path[i]<<" ";cout<<endl;
 }
 cerr<<2*n<<" best "<<best<<"/"<<D<<" cnt "<<cnt<<" time "<<clock()*1./CLOCKS_PER_SEC<<endl;
}
