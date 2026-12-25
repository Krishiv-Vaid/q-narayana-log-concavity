#include "ball.hpp"
Ball alpha(const Ball& w){
    Ball s=(w/2)/sn(w/2), a=1+w*w/4;
    return highest(Q(118,100)*s*ex(Q(32,1000)*w*s*s),root(a)*ex(Q(6,100)*w*a));
}
int main(){
    Timer timer;
    Ball mainpart,tail,flat;
    for(int i=0;i<1600;i++){
        Ball y=Q(i,1000),z=Q(i+1,1000);
        mainpart=mainpart+(Q(999,1000)*ex(-Q(63,100)*z*z)
             -Q(6,10)*ex(-Q(32,100)*y*y)*sq(Q(33,100)*z*z*z+Q(104,100)*z)/Q(36,10))/1000;
    }
    for(int i=1600;i<15000;i++){
        Ball y=Q(i,1000);
        tail=tail+alpha(lowest(Q(i+1,1000)/root(Q(36,10)),4))*ex(-Q(32,100)*y*y)/1000;
    }
    for(int i=1;i<=4000;i++)flat=flat+alpha(Q(i,1000))/1000;
    printf("Main ");mainpart.show();printf("\nGaussian through 15 ");tail.show();
    printf("\nEnvelope ");flat.show();puts("");
    return !(gt(mainpart,Q(705,1000))&&gt(Q(419,1000),tail)&&gt(Q(1005,100),flat));
}
