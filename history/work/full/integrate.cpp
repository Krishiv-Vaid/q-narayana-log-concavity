#include "elementary.hpp"
#include <cstdio>
#include <algorithm>
using namespace std;
double bound(double w){
 double s=(w/2)/sn(w/2);
 return max(1.18*s*ex(.032*w*s*s),sqrt(1+w*w/4)*ex(.06*w*(1+w*w/4)));
}
int main(){
 double mainpart=0,tail=0,flat=0;
 for(int i=0;i<1600;i++){
  double y=i/1000.,z=(i+1)/1000.;
  mainpart+=.001*(.999*ex(-.63*z*z)-.6*ex(-.32*y*y)*sq(.33*z*z*z+1.04*z)/3.6);
 }
 for(int i=1600;i<15000;i++){
  double y=i/1000.;
  tail+=.001*bound(min((i+1)/1000./sqrt(3.6),4.))*ex(-.32*y*y);
 }
 for(int i=1;i<=4000;i++)flat+=.001*bound(i/1000.);
 printf("main %.8f, Gaussian tail %.8f, envelope integral %.8f\n",mainpart,tail,flat);
 if(mainpart<.705||tail>.419||flat>10.05)return 1;
}
