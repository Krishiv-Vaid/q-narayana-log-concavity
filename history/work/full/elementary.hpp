#pragma once
#include <cassert>
#include <cmath>
#include <limits>
static_assert(std::numeric_limits<double>::is_iec559 && std::numeric_limits<double>::digits==53);
constexpr double pi0=3.14159265358979323846;
inline double sq(double a){return a*a;}
inline double quart(double a){return sq(sq(a));}
// All sine arguments are nonnegative. Use the nearest multiple of pi.
inline double sn(double x){
    int n=int(x/pi0+0.5);
    double y=x-n*pi0, z=-y*y, p=1;
    for(int k=12;k>0;k--)p=1+z*p/((2*k)*(2*k+1));
    return (n%2?-y:y)*p;
}
// |x| <= 82. Use a short series on [0,1], then repeated squaring.
inline double ex(double x){
    double z=std::abs(x);int n=0;
    while(z>1){z*=.5;n++;}
    double y=1;for(int k=20;k;k--)y=1+y*z/k;
    while(n--)y*=y;
    return x<0?1/y:y;
}
inline double sh(double x){
    if(x<=1){
        double z=x*x,p=1;
        for(int k=10;k;k--)p=1+z*p/(2*k*(2*k+1));
        return x*p;
    }
    double y=ex(x);return (y-1/y)*.5;
}
inline double ch(double x){double y=ex(x);return (y+1/y)*.5;}
inline double ln0(double x){
    int n;double y=2*std::frexp(x,&n);
    double u=(y-1)/(y+1),p=1./39;
    for(int k=37;k>0;k-=2)p=1./k+u*u*p;
    return (n-1)*0.69314718055994530942+2*u*p;
}
inline double lp(double x){return ln0(1+x);}
