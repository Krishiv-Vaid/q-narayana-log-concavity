#include "elementary.hpp"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
using namespace std;
// Mesh eta = 1/R. The list mesh_steps is the set of allowed spans in units of 1/nu.
const int nu=2048, N=16*nu;
struct Bound{ double l,r; };
const int mesh_steps[]={1,3,6,10,15,20,25,30,36,42,50,60,70,82};
double v(double p){return p?sq(p/sh(p))/4:.25;}
double sinc(double x){return x?sn(x)/x:1;}
Bound atom(double p,double q,double w,double W,int mode){
 double a=v(q),b=v(p);
 if(mode==0)return {a,b};
 if(mode==1||mode==2){ // t, f and e bound T_3, T_5 and T_7, respectively.
  auto t=[](double z,double u){return (z*sqrt(z))*ch(u)/3;};
  auto f=[](double z,double u){return (z*z*sqrt(z))*(2*ch(3*u)+22*ch(u))/120;};
  auto e=[](double z,double u){return (z*z*z*sqrt(z))*(2*ch(5*u)+114*ch(3*u)+604*ch(u))/5040;};
  double l=t(a,p)-W*W*f(b,q),r=t(b,q)-w*w*f(a,p)+quart(W)*e(b,q);
  if(mode==1)return {.33*a-r,.33*b-l};
  return {.33*a+l,.33*b+r};
 }
 double X=p*w/2,Y=q*W/2;
 double u=sinc(X),z=sinc(Y);
 if(Y>3.1415926){
  z=max(0.,abs(sn((X+Y)/2))-(Y-X)/2)/Y;
  u=min(1.,(abs(sn((X+Y)/2))+(Y-X)/2)/X);
 }
 double l=.5*lp(W*W*a*z*z)/(W*W),r=w?.5*lp(w*w*b*u*u)/(w*w):b/2;
 if(mode==3)return {.63*a-r,.63*b-l};
 if(mode==4)return {l-.32*b,r-.32*a};
 return {w*w*l-.03*b,W*W*r-.03*a};
}
double lo[N+100],up[N+100],mn[N+100];
struct Table{
 double pl[N+1],pu[N+1],env[N+1];
 void build(int span){
  pl[0]=pu[0]=env[0]=0;
  for(int i=0;i<N;i++){
   double low=lo[i],hi=up[i];
   for(int t=i+1;t<=i+span;t++){low=min(low,lo[t]);hi=max(hi,up[t]);}
   pl[i+1]=pl[i]+low/nu;
   pu[i+1]=pu[i]+hi/nu;
   env[i+1]=env[i]+max(mn[i],0.)/nu;
  }
 }
 double pref(int a,int A){
  a=min(a,N);A=min(A,N);
  if(A-a>32)return pl[a]-(A-a)*.25/nu; return *min_element(pl+a,pl+A+1);
 }
 double mid(int a,int A){
  if(A-a>32)return pu[min(N,2*a)]-pu[min(N,a)]+(A-a)*3.0/nu;
  return *max_element(pu+min(N,2*a),pu+min(N,2*A)+1)-*min_element(pu+a,pu+A+1);
 }
 double tail(int a,int b){
  return env[min(N,a+b)]-env[min(N,a)];
 }
 double value(int a,int A,int b,int B,int c){
  return pref(b,B)+pref(a+b,A+B)-mid(a,A)-tail(c,B)-tail(c+a,B);
 }
}tab[2][14];
Bound one[2];
double w,W;
int mode;
void build(int m,int id){
 for(int i=0;i<N+90;i++){
  auto f=atom(double(i)/nu,double(i+1)/nu,w,W,m);
  lo[i]=f.l;up[i]=f.r;
 }
 mn[N+90]=1e-9;
 for(int i=N+89;i>=0;i--)mn[i]=max(mn[i+1],up[i]);
 for(int t=0;t<14;t++)tab[id][t].build(mesh_steps[t]);
 one[id]={*min_element(lo,lo+553),mn[1495]};
}
long visits=0;
void rec(int a,int A,int b,int B){
 if((A<=460&&B<=92)||!B)return;
 int c=A>=nu/2?b:max(b,nu-A-B);
 int t=0;double eta=min(.04,double(B)/nu/33);
 while(mesh_steps[t]<82 && 33*mesh_steps[t]<B)t++;
 visits++;
 double goal=mode==0?1.8*eta:0;
 double y=tab[0][t].value(a,A,b,B,c)-goal;
 if(mode==4)y=max(y,tab[1][t].value(a,A,b,B,c)-2.75*eta);
 if(y>1e-5)return;
 if(max(A-a,B-b)<=1){
  printf("fail %d w %.6f a%d b%d c%d eta%.6g y %.7g\n",mode,w,a,b,c,eta,y);exit(1);
 }
 if(A-a>B-b){int m=(a+A)/2;rec(a,m,b,B);rec(m,A,b,B);}
 else{int m=(b+B)/2;rec(a,A,b,m);rec(a,A,m,B);}
}
void run(int m,double x,double y){
 mode=m;w=x;W=y;
 build(mode,0);
 double margin=one[0].l-one[0].r-(mode==0?3.6/132:0);
 if(mode==4){
  build(5,1);
  margin=max(margin,one[1].l-one[1].r-5.5/132);
 }
 if(margin<1e-5){printf("small fail %d w %.5g error %.6g\n",m,w,margin);exit(1);}
 rec(0,N,0,N);
}
int main(){
 run(0,0,0);
 printf("variance ok %ld\n",visits);fflush(stdout);
 for(int m=1;m<=4;m++){
  int n=m==4?160:36;
  for(int j=0;j<n;j++)run(m,j*.025,(j+1)*.025);
  printf("mode %d ok %ld\n",m,visits);fflush(stdout);
 }
}
