// c++ -O3 -std=c++17 check.cpp -o check && ./check 150
// Search for simple good roots by prime-field witnesses.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
using v3 = array<int,3>;
using tup = array<int,3>;
int p;
int mul(int a,int b){return a*b%p;}
int det(v3 a, v3 b, v3 c){
 int rs=0;
 for(int j=0;j<3;j++){
  int r=(j+1)%3,s=(j+2)%3;
  rs+=a[j]*((b[r]*c[s]-b[s]*c[r])%p);
 }
 return rs%p;
}
bool isprime(int n){for(int i=2;i*i<=n;i++)if(n%i==0)return false;return true;}
int main(int argc,char**argv){
 int maxe=argc>1?atoi(argv[1]):100;
 assert(maxe<2500);
 vector<tup> ls;
 for(int m=4;m<=maxe;m++)for(int l=2;l<m;l+=2)for(int k=(m&1)?1:2;k<l;k+=2){
    if(tup{k,l,m}!=tup{2,4,6})ls.push_back({k,l,m});
 }
 printf("m<=%d, EEE or OEO after exclusions, %zu cases\n",maxe,ls.size());
 for(p=max(maxe+1,11);p<5000&&!ls.empty();p++)if(isprime(p)){
   vector<vector<int>> pow(maxe+1,vector<int>(p,1));
   for(int i=1;i<=maxe;i++)for(int x=0;x<p;x++)pow[i][x]=x*pow[i-1][x]%p;
   vector<tup> todo;
   for(auto e:ls){
    bool ok=false;
    auto val=[&](int t){return v3{pow[e[0]][t],pow[e[1]][t],pow[e[2]][t]};};
    auto diff=[&](int t){v3 a{};for(int i=0;i<3;i++)a[i]=e[i]*pow[e[i]-1][t]%p;return a;};
    auto sub=[&](v3 a,v3 b){for(int i=0;i<3;i++)a[i]=(a[i]-b[i])%p;return a;};
    v3 a=val(1), b=val(2), c=val(3);
    for(int x=3;x<p-2;x++){
      v3 d=val(x+1),u=sub(a,c),v=sub(b,c),w=sub(d,c);
      if(!det(u,v,w)){
       v3 dx=diff(x),ddx{},y=sub(val(x+2),c);
       for(int i=0;i<3;i++)ddx[i]=mul(mul(e[i],e[i]-1),pow[e[i]-2<0?0:e[i]-2][x]);
       int der=det(sub(diff(x-2),dx),v,w)+det(u,sub(diff(x-1),dx),w)+det(u,v,sub(diff(x+1),dx));
       if(der%p&&det(v,w,y)&&det(dx,v,w)&&det(dx,ddx,w)&&
          ((u[0]*v[1]-u[1]*v[0])%p||(u[0]*v[2]-u[2]*v[0])%p||(u[1]*v[2]-u[2]*v[1])%p)){
        ok=true;break;
       }
      }
      a=b;b=c;c=d;
    }
    if(!ok)todo.push_back(e);
   }
   ls.swap(todo);
   if(ls.empty() || p<maxe+100)printf("prime %d, %zu remaining\n",p,ls.size());
 }
 for(auto e:ls)printf("pending %d %d %d\n",e[0],e[1],e[2]);
 return !ls.empty();
}
