#include <iostream>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <fstream>
#include <array>
using namespace std;
using U=uint64_t;
int n,k,h,ext;
struct State{
 array<unsigned char,74> a;
 unsigned char m=0,w[16];
 bool move(int i){
 int s=2*i-2;
 auto x=a[s],y=a[s+1],z=a[s+2],t=a[s+3];
 if(x<z||y<t||y<z)return false;
 a[s]=z;a[s+1]=x;a[s+2]=t;a[s+3]=y;
 return true;
 }
 bool wave(int x,int y){
 if(x<y){for(int i=x;i<y;i++)if(!move(i))return false;}
 else {for(int i=x-1;i>=y;i--)if(!move(i))return false;}
 w[m++]=x;w[m++]=y;
 return true;
 }
};
struct Ent{State s;int f,t;int next;};
unordered_map<U,int>heads;
vector<Ent> items;
unordered_map<U,char>seen,sol;
int ct=0; long long tries=0;
ofstream out;
bool ok(unsigned char *v,int m){
 if(v[0]==1||v[m-1]==m)return false;
 int hi=0;
 for(int i=0;i<m;i+=2){
  if(v[i]>v[i+1])return false;
  if(v[i]%2&&v[i]+1==v[i+1]&&v[i]!=i+1)return false;
  if(v[i+1]>hi&&v[i]!=i+1){
   bool found=false;
   for(int j=i+2;j<m;j+=2)if(v[j]<v[i]){found=true;break;}
   if(!found)return false;
  }
  hi=max(hi,int(v[i+1]));
 }
 return true;
}
void test(const Ent &x,const Ent &y){
 tries++;
 int m=2*(n-h);
 unsigned char pos[74],v[74],iv[74];
 auto &a=x.s.a; auto &b=y.s.a;
 for(int i=0;i<m;i++)pos[(2*n-b[i^1])^1]=i+1;
 for(int i=0;i<m;i++){
  v[i]=pos[a[i]-1];iv[(v[i]-1)^1]=(i^1)+1;
 }
 while(m>=2&&v[m-1]==m&&v[m-2]==m-1)m-=2;
 if(!m||!ok(v,m)||!ok(iv,m))return;
 U z=0;
 for(int i=0;i<m;i++){
  for(int j=0;j<i;j++)if(a[j]<a[i]&&v[j]>v[i])return;
  z=z*127+v[i];
 }
 if(!sol.emplace(z,1).second)return;
 cout<<ct++<<" "<<m;for(int i=0;i<m;i++)cout<<" "<<int(v[i]);cout<<"\n";
 for(auto p:{&x,&y}){
  out<<p->s.m/2;
  for(int j=0;j<p->s.m;j++)out<<" "<<int(p->s.w[j]);
  out<<" "<<p->f<<" "<<p->t<<" ";
 }
 out<<"\n";
}
void store(const State&s,int f,int t){
 U x=0,y=0,z=0;
 int m=2*(n-h);
 for(int i=m;i<2*n;i++){
  x=x*127+s.a[i];y=y*127+(((2*n-s.a[i^1])^1)+1);
 }
 for(int i=0;i<2*n;i++)z=z*127+s.a[i];
 if(!seen.emplace(z,1).second)return;
 Ent e={s,f,t,heads[x]};
 auto it=heads.find(y);
 if(it!=heads.end())for(int i=it->second;i>0;i=items[i-1].next){
  test(e,items[i-1]);test(items[i-1],e);
 }
 items.push_back(e);heads[x]=items.size();
}
void dfs(const State&s,int t){
 if(!t){
  for(int f=1;f<=6;f++){
   State z=s;
   for(int j=0;f+j<n-j;j++){
    bool yes=1;
    for(int i=f+j;i<n-j;i++)if(!z.move(i)){yes=0;break;}
    if(!yes)break;
    if(j+1>=h && j+1<=h+1)store(z,f,j+1);
   }
  }
  return;
 }
 for(int j=2;j<=n;j++){
  if(j>3&&abs(j-k)>ext&&j<n-1)continue;
  for(int i=1;i<j;i++){
   if(j-i>1&&i>3&&abs(i-k)>ext)continue;
   if(s.m>=2&&j<s.w[s.m-1])continue;
   State z=s;
   if(z.wave(j,i))dfs(z,t-1);
  }
 }
}
int main(int argc,char**argv){
 n=atoi(argv[1]);k=n/2;h=k-atoi(argv[2]);ext=atoi(argv[3]);out.open(argv[4]);
 State s;for(int i=0;i<2*n;i++)s.a[i]=2*n-i;
 for(int i=0;i<=atoi(argv[5]);i++){
 dfs(s,i);cerr<<i<<" entries "<<items.size()<<" tried "<<tries<<" found "<<ct<<endl;
 }
}
