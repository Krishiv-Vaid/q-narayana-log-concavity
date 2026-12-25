#pragma once
#include <flint/arb.h>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <chrono>
#include <atomic>
#include <vector>
#include <thread>
#include <cmath>
#ifndef BALL_BITS
#define BALL_BITS 64
#endif
constexpr slong bits=BALL_BITS;
struct Ball {
    arb_t x;
    Ball(){arb_init(x);}
    Ball(long n):Ball(){arb_set_si(x,n);}
    Ball(int n):Ball(long(n)){}
    Ball(double)=delete;
    Ball(const Ball& a):Ball(){arb_set(x,a.x);}
    Ball(Ball&& a) noexcept :Ball(){arb_swap(x,a.x);}
    Ball& operator=(const Ball& a){arb_set(x,a.x);return *this;}
    ~Ball(){arb_clear(x);}
    bool zero()const{return arb_is_zero(x);}
    void show()const{arb_printn(x,18,0);}
};
#define BIN(op,fn) inline Ball op(const Ball&a,const Ball&b){Ball c;fn(c.x,a.x,b.x,bits);return c;}
BIN(operator+,arb_add)
BIN(operator-,arb_sub)
BIN(operator*,arb_mul)
BIN(operator/,arb_div)
BIN(lowest,arb_min)
BIN(highest,arb_max)
#undef BIN
#define UN(op,fn) inline Ball op(const Ball&a){Ball c;fn(c.x,a.x,bits);return c;}
UN(root,arb_sqrt)
UN(sn,arb_sin)
UN(sh,arb_sinh)
UN(ch,arb_cosh)
UN(ex,arb_exp)
UN(lp,arb_log1p)
UN(ln0,arb_log)
UN(flr,arb_floor)
#undef UN
inline Ball operator-(const Ball&a){Ball c;arb_neg(c.x,a.x);return c;}
inline Ball magabs(const Ball&a){Ball c;arb_abs(c.x,a.x);return c;}
inline Ball sq(const Ball&a){return a*a;}
inline Ball quart(const Ball&a){return sq(sq(a));}
inline Ball Q(long n,long d){return Ball(n)/Ball(d);}
inline bool gt(const Ball&a,const Ball&b){return arb_gt(a.x,b.x);}
inline Ball pi(){Ball a;arb_const_pi(a.x,bits);return a;}
const Ball eps=Q(1,100000);
struct Timer {
    std::chrono::steady_clock::time_point start=std::chrono::steady_clock::now();
    Timer(){printf("FLINT %s, precision %ld bits\n",flint_version,long(bits));}
    ~Timer(){printf("Wall seconds %.3f\n",std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count());}
};
template<class F> void parallel(int size,F task){
    int n=getenv("JOBS")?atoi(getenv("JOBS")):3;
    if(n<1||n>16)std::abort();
    std::atomic<int> index{0};
    std::vector<std::thread> pool;
    for(int i=0;i<n;++i)pool.emplace_back([&]{
        for(;;){int j=index++;if(j>=size)break;task(j);}
        flint_cleanup();
    });
    for(auto& t:pool)t.join();
}
