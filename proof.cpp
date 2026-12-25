#include "ball.hpp"
using namespace std;
constexpr int nu=2048,cap=12*nu;
const int mesh_steps[]={1,3,6,10,15,20,25,30,36,42,50,60,70,82};
Ball L(Ball x){return -ln0(sh(x)/ch(x));}
Ball gamma_cost(Ball x){return x.zero()?Ball(0):ln0(sh(x)/x);}
Ball target(Ball eta){return eta*(9+Q(13,10)*ln0(1/(66*eta)));}
using Vec=vector<Ball>;
struct Far{
 Vec l,f,v,u;
 void build(bool cost){
  l.resize(cap+1);f.resize(cap+1);v.resize(cap+1);u.resize(cap+1);
  for(int i=1;i<=cap;i++){
   Ball x=Q(i,nu),y=Q(i-1,nu);
   Ball extra=cost?gamma_cost(y):Ball(0);
   l[i]=l[i-1]+L(x)/nu;
   v[i]=v[i-1]+extra/nu;
   f[i]=f[i-1]+(i>1?lp(Q(1,2)/sq(sh(y)))/2+extra:ln0(nu)+Q(1001,1000))/nu;
   u[i]=u[i-1]+(i>1?L(y)+extra:ln0(nu)+Q(1001,1000))/nu;
  }
 }
 Ball pref(int i,int meshBound,int T)const{
  i=min(i,cap);if(i<meshBound)return v[i];
  Ball eta=Q(meshBound,nu),p=Q(i,nu);
  return v[i]+highest(0,(l[i]-l[meshBound]+eta/2*(L(eta)+L(p))-Q(1571,1000*T)-L(p)*(Q(1,T)+eta/2))/2);
 }
 Ball upper(int i,int j,int meshBound,int T)const{
  i=min(i,cap);j=min(j,cap);if(j<=i)return 0;
  Ball eta=Q(meshBound,nu);
  return lowest(u[j]-u[i],f[j]-f[i]+(Q(1,T)+eta/2)/ch(Q(2*i,nu)));
 }
};
struct Mid{
 Vec pre[83],up;
 int limit;
 void build(bool cost,int band){
  // Keep the same cap even for overextended compact boxes.
  limit=cap;
  Ball w=Q(band,40),W=Q(band+(band<240?1:10),40),guard=Q(1,10000000000L),pi0=pi();
  up.resize(limit+1);
  Vec corners(limit+83),left(limit+83),right(limit+83),extra(limit+83);
  for(int i=0;i<=limit+82;i++){
   Ball x=Q(i,nu),t=w*x/2,v=W*x/2;
   if(cost)extra[i]=gamma_cost(x);
   corners[i]=i?lowest(magabs(sn(t)),magabs(sn(v)))/sh(x):w/2;
   left[i]=flr((t-guard)/pi0);
   right[i]=flr((v+guard)/pi0);
   if(i<limit){
    Ball z=i?sn(lowest(pi0/2,v))/sh(x):W/2;
    up[i+1]=up[i]+(lp(sq(z))/2+extra[i])/nu;
   }
  }
  for(int span:mesh_steps){
   pre[span].resize(limit+1);
   for(int i=1;i<=limit;i++){
    int a=i-1,b=i+span;
    Ball z;
    if(!a||(arb_is_int(left[a].x)&&arb_is_int(right[b].x)&&arb_equal(left[a].x,right[b].x)))
     z=lowest(corners[a],corners[b]);
    pre[span][i]=pre[span][i-1]+(lp(sq(z))/2+extra[a])/nu;
   }
  }
 }
 Ball pref(int i,int meshBound)const{
  for(int span:mesh_steps)if(span>=meshBound)return pre[span][min(limit,i)];
  abort();
 }
 Ball upper(int i,int j)const{return up[min(j,limit)]-up[min(i,limit)];}
};
struct Search{
 bool compact;
 int band;
 const Far& far;
 Mid med;
 long attempts=0;
 void high(int a,int A,int b,int B){
  if(!B|| (A<=460&&B<=92))return;
  if(compact && (a>nu/2 || a+2*b>nu))return;
  int c=A>=nu/2?b:max(b,nu-A-B);
  int meshBound=min(82,(B+31)/32),T=a>=550||b>=245?40:85;
  if(band>=40*T)return;
  attempts++;
  Ball goal=target(Q(meshBound,nu));
  Ball y=band?med.pref(a+b,meshBound)+med.pref(b,meshBound)-med.upper(a,2*A)-med.upper(c,c+B)-med.upper(c+a,c+a+B)
     :far.pref(a+b,meshBound,T)+far.pref(b,meshBound,T)-far.upper(a,2*A,meshBound,T)-far.upper(c,c+B,meshBound,T)-far.upper(c+a,c+a+B,meshBound,T);
  if(gt(y,goal+eps))return;
  if(max(B-b,A-a)<=1){
   printf("failed %d a %d b %d c %d mesh %d band %d got ",compact,a,b,c,meshBound,band);
   y.show();printf(" need ");goal.show();puts("");exit(1);
  }
  if(A-a>B-b){int m=(A+a)/2;high(a,m,b,B);high(m,A,b,B);}
  else{int m=(B+b)/2;high(a,A,b,m);high(a,A,m,B);}
 }
 long run(){
  int r=compact?nu/2:cap;
  if(band)med.build(compact,band);
  high(0,r,0,r);
  if(!band){high(550,r,0,r);high(0,r,245,r);}
  return attempts;
 }
};
int main(){
 Timer timer;
 long total=0;
 for(bool compact:{false,true}){
  Far far;far.build(compact);
  total+=Search{compact,0,far,{}}.run();
  printf("far ok %d %ld\n",compact,total);fflush(stdout);
  atomic<long> visits{0};
  parallel(396,[&](int i){visits+=Search{compact,i<80?160+i:240+10*(i-80),far,{}}.run();});
  total+=visits;
  printf("mid ok %d %ld\n",compact,total);fflush(stdout);
 }
}
