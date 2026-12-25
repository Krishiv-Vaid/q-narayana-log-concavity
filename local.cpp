#include "ball.hpp"
using namespace std;
constexpr int nu=2048,N=16*nu;
constexpr int mesh_steps[]={1,3,6,10,15,20,25,30,36,42,50,60,70,82};
struct Bound{Ball l,r;};
Ball v(const Ball&p){return p.zero()?Q(1,4):sq(p/sh(p))/4;}
Ball sinc(const Ball&x){return x.zero()?Ball(1):sn(x)/x;}
Bound atom(Ball p,Ball q,const Ball&w,const Ball&W,int mode){
 Ball a=v(q),b=v(p);
 if(!mode)return {a,b};
 if(mode<=2){
  auto t=[](Ball z,Ball u){return z*root(z)*ch(u)/3;};
  auto f=[](Ball z,Ball u){return sq(z)*root(z)*(2*ch(3*u)+22*ch(u))/120;};
  auto e=[](Ball z,Ball u){return sq(z)*z*root(z)*(2*ch(5*u)+114*ch(3*u)+604*ch(u))/5040;};
  Ball l=t(a,p)-W*W*f(b,q),r=t(b,q)-w*w*f(a,p)+quart(W)*e(b,q);
  if(mode==1)return {Q(33,100)*a-r,Q(33,100)*b-l};
  return {Q(33,100)*a+l,Q(33,100)*b+r};
 }
 Ball X=p*w/2,Y=q*W/2,u=sinc(X),z=sinc(Y);
 if(!gt(Q(31415926,10000000),Y)){
  Ball mid=magabs(sn((X+Y)/2)),d=(Y-X)/2;
  z=highest(0,mid-d)/Y;
  u=X.zero()?Ball(1):lowest(1,(mid+d)/X);
 }
 Ball l=lp(W*W*a*z*z)/(2*W*W),r=w.zero()?b/2:lp(w*w*b*u*u)/(2*w*w);
 if(mode==3)return {Q(63,100)*a-r,Q(63,100)*b-l};
 if(mode==4)return {l-Q(32,100)*b,r-Q(32,100)*a};
 return {w*w*l-Q(3,100)*b,W*W*r-Q(3,100)*a};
}
using Vec=vector<Ball>;
// The inclusive window [i,i+span] is a suffix and a prefix of blocks of size span+1.
template<class Op> Vec windows(const Vec& x,int span,Op op){
 Vec f(x),g(x);
 for(int j=1;j<int(x.size());++j)if(j%(span+1))f[j]=op(f[j-1],x[j]);
 for(int j=int(x.size())-2;j>=0;--j)if((j+1)%(span+1))g[j]=op(g[j+1],x[j]);
 for(int i=0;i<N;i++)g[i]=op(g[i],f[i+span]);
 return g;
}
Ball range(const Vec& x,int l,int r,bool lower){
 Ball y=x[l];
 for(int j=l+1;j<=r;++j)y=lower?lowest(y,x[j]):highest(y,x[j]);
 return y;
}
struct Table{
 Vec pl,pu;
 void build(int span,const Vec&lo,const Vec&up){
  Vec l=windows(lo,span,lowest),u=windows(up,span,highest);
  pl.resize(N+1);pu.resize(N+1);
  for(int i=0;i<N;i++){
   pl[i+1]=pl[i]+l[i]/nu;
   pu[i+1]=pu[i]+u[i]/nu;
  }
 }
 Ball pref(int a,int A)const{
  a=min(a,N);A=min(A,N);
  if(A-a>32)return pl[a]-Q(A-a,4*nu);
  return range(pl,a,A,true);
 }
 Ball mid(int a,int A)const{
  if(A-a>32)return pu[min(N,2*a)]-pu[min(N,a)]+Q(3*(A-a),nu);
  return range(pu,min(N,2*a),min(N,2*A),false)-range(pu,a,A,true);
 }
};
struct Panels{
 Vec env;
 Table tab[14];
 Bound one;
 void build(int m,const Ball&w,const Ball&W){
  Vec lo(N+90),up(N+90),mn(N+91);
  for(int i=0;i<N+90;i++){
   auto f=atom(Q(i,nu),Q(i+1,nu),w,W,m);
   lo[i]=f.l;up[i]=f.r;
  }
  mn[N+90]=Q(1,1000000000);
  for(int i=N+89;i>=0;i--)mn[i]=highest(mn[i+1],up[i]);
  env.resize(N+1);
  for(int i=0;i<N;i++)env[i+1]=env[i]+highest(mn[i],0)/nu;
  for(int t=0;t<14;t++)tab[t].build(mesh_steps[t],lo,up);
  one={range(lo,0,552,true),mn[1495]};
 }
 Ball tail(int a,int b)const{return env[min(N,a+b)]-env[min(N,a)];}
 Ball value(int t,int a,int A,int b,int B,int c)const{
  return tab[t].pref(b,B)+tab[t].pref(a+b,A+B)-tab[t].mid(a,A)-tail(c,B)-tail(c+a,B);
 }
};
struct Band{
 Panels p[2];
 int mode,j;
 long visits=0;
 void rec(int a,int A,int b,int B){
  if((A<=460&&B<=92)||!B)return;
  int c=A>=nu/2?b:max(b,nu-A-B),t=0;
  while(mesh_steps[t]<82 && 33*mesh_steps[t]<B)t++;
  visits++;
  Ball eta=lowest(Q(1,25),Q(B,33*nu));
  Ball y=p[0].value(t,a,A,b,B,c);
  if(mode==0)y=y-Q(18,10)*eta;
  if(mode==4)y=highest(y,p[1].value(t,a,A,b,B,c)-Q(275,100)*eta);
  if(gt(y,eps))return;
  if(max(A-a,B-b)<=1){
   printf("fail mode %d band %d a %d b %d c %d margin ",mode,j,a,b,c);y.show();puts("");exit(1);
  }
  if(A-a>B-b){int m=(a+A)/2;rec(a,m,b,B);rec(m,A,b,B);}
  else{int m=(b+B)/2;rec(a,A,b,m);rec(a,A,m,B);}
 }
 long run(int m,int k){
  mode=m;j=k;
  Ball w=Q(j,40),W=Q(m?j+1:0,40);
  p[0].build(m,w,W);
  Ball margin=p[0].one.l-p[0].one.r-(mode==0?Q(36,1320):Ball(0));
  if(mode==4){
   p[1].build(5,w,W);
   margin=highest(margin,p[1].one.l-p[1].one.r-Q(55,1320));
  }
  if(!gt(margin,eps)){printf("small fail mode %d band %d\n",m,j);exit(1);}
  rec(0,N,0,N);return visits;
 }
};
int main(){
 Timer timer;
 long total=Band().run(0,0);
 printf("variance ok %ld\n",total);fflush(stdout);
 for(int m=1;m<=4;m++){
  atomic<long> visits{0};
  parallel(m==4?160:36,[&](int j){visits+=Band().run(m,j);});
  total+=visits;
  printf("mode %d ok %ld\n",m,total);fflush(stdout);
 }
}
