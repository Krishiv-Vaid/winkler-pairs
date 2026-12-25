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
