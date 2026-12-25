#include "elementary.hpp"
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cstdlib>
using namespace std;
const int D=2048, cap=12*D;
const double eps=1e-5;
double L(double x){return -ln0(sh(x)/ch(x));}
double C(double x){return x?ln0(sh(x)/x):0;}
double target(double h){return h*(9+1.3*ln0(1/(66*h)));}
struct Far{
 double l[cap+1],f[cap+1],v[cap+1],u[cap+1];
 bool comp;
 void build(bool cost){
  comp=cost;
  l[0]=f[0]=v[0]=u[0]=0;
  for(int i=1;i<=cap;i++){
   double x=double(i)/D,y=double(i-1)/D;
   double extra=cost?C(y):0;
   l[i]=l[i-1]+L(x)/D;
   v[i]=v[i-1]+extra/D;
   f[i]=f[i-1]+(y?(.5*lp(.5/sq(sh(y)))+extra):(ln0(D)+1.001))/D;
   u[i]=u[i-1]+(y?(L(y)+extra):(ln0(D)+1.001))/D;
  }
 }
 double pref(int i,int H,double T){
  i=min(i,cap);if(i<H)return v[i];
  double h=double(H)/D,p=double(i)/D;
  return v[i]+max(0.,.5*(l[i]-l[H]+h/2*(L(h)+L(p))-1.571/T-L(p)*(1/T+h*.5)));
 }
 double upper(int i,int j,int H,double T){
  i=min(i,cap);j=min(j,cap);if(j<=i)return 0;
  double h=double(H)/D;
  return min(u[j]-u[i],f[j]-f[i]+(1/T+h/2)/ch(2.*i/D));
 }
}far;
struct Mid{
 double pre[84][cap+1],up[cap+1];
 void build(bool cost,double w,double W){
  up[0]=0;
  for(int i=1;i<=cap;i++){
    double y=double(i-1)/D;
    double z=y?sn(min(1.5707963267948966,W*y/2))/sh(y):W/2;
    up[i]=up[i-1]+(.5*lp(z*z)+(cost?C(y):0))/D;
  }
  for(int H:{1,3,6,10,15,20,25,30,36,42,50,60,70,82}){
   pre[H][0]=0;
   for(int i=1;i<=cap;i++){
    double x=double(i-1)/D,y=double(i+H)/D;
    double t=x*w/2,v=y*W/2;
    double z=x?abs(sn(t))/sh(x):w/2;
    if(floor((t-1e-10)/pi0)!=floor((v+1e-10)/pi0) && x>0)z=0;
    else z=min({z,abs(sn(v))/sh(y),abs(sn(w*y/2))/sh(y),x?abs(sn(W*x/2))/sh(x):W/2});
    pre[H][i]=pre[H][i-1]+(.5*lp(z*z)+(cost?C(x):0))/D;
   }
  }
 }
 double pref(int i,int H){
  for(int h:{1,3,6,10,15,20,25,30,36,42,50,60,70,82})
   if(h>=H)return pre[h][min(cap,i)];
  abort();
 }
 double upper(int i,int j){return up[min(j,cap)]-up[min(i,cap)];}
}med;

long attempts;
bool compact;
int cut(int a,int b){return a>=550||b>=245?40:85;}
int hmax(int B){return min(82,(B+31)/32);}
void high(int a,int A,int b,int B,bool mid,double w=0);
void high(int a,int A,int b,int B,bool mid,double w){
 // parameters in units of 1/D
 if(!B|| (A<=460&&B<=92))return;
 if(compact && (a>D/2 || a+2*b>D))return;
 int c=A>=D/2?b:max(b,D-A-B);
 int H=hmax(B);
 double T=cut(a,b);
 if(mid&&w>=T)return;
 attempts++;
 double goal=target(double(H)/D);
 double y=far.pref(a+b,H,T)+far.pref(b,H,T)-far.upper(a,2*A,H,T)-far.upper(c,c+B,H,T)-far.upper(c+a,c+a+B,H,T);
 if(mid)y=med.pref(a+b,H)+med.pref(b,H)-med.upper(a,2*A)-med.upper(c,c+B)-med.upper(c+a,c+a+B);
 if(y>=goal+eps)return;
 if(max(B-b,A-a)<=1){
  printf("failed %d a %d b %d c %d H %d w %.4f got %.9g need %.9g\n",compact,a,b,c,H,w,y,goal);
  exit(1);
 }
 if(A-a>B-b){int m=(A+a)/2;high(a,m,b,B,mid,w);high(m,A,b,B,mid,w);}
 else{int m=(B+b)/2;high(a,A,b,m,mid,w);high(a,A,m,B,mid,w);}
}
int main(){
 for(int i=0;i<2;i++){
 compact=i;far.build(compact);
 int r=compact?D/2:cap;
 high(0,r,0,r,false); high(550,r,0,r,false); high(0,r,245,r,false);printf("far ok %d %ld\n",i,attempts);fflush(stdout);
 for(int j=160;j<3400;j+=(j<240?1:10)){
 double w=j/40.; med.build(compact,w,(j+(j<240?1:10))/40.);
 high(0,r,0,r,true,w);
 }
 printf("mid ok %d %ld\n",i,attempts);
 }
}
