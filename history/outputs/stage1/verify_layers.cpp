// Exact certificates for the central differences in the two-Gaussian sum.
// clang++ -std=c++17 -O3 -pthread verify_layers.cpp -o verify_layers && ./verify_layers 64
#include <algorithm>
#include <atomic>
#include <cstdlib>
#include <iostream>
#include <thread>
#include <vector>
using namespace std;
using Z=__int128;
using Poly=vector<Z>;
Z plusZ(Z a,Z b){Z c;
if(__builtin_add_overflow(a,b,&c))abort();return c;}
Z minusZ(Z a,Z b){Z c;
if(__builtin_sub_overflow(a,b,&c))abort();return c;}
void trim(Poly& p){while(!p.empty()&&!p.back())p.pop_back();}
// Get the product for the next index by multiplying the current product
// by (1-q^x)(1-q^y)/((1-q^u)(1-q^v)). All four arguments are positive.
void step(Poly& p,int x,int y,int u,int v){
    int n=int(p.size())+x+y-u-v;
    if(n<=0 || min({x,y,u,v})<1)abort();
    p.resize(max(n,int(p.size())));
    for(int t=n-1;t>=0;--t){
        Z c=p[t];
        if(t>=x)c=minusZ(c,p[t-x]);
        if(t>=y)c=minusZ(c,p[t-y]);
        if(t>=x+y)c=plusZ(c,p[t-x-y]);
        p[t]=c;
    }
    p.resize(n);
    for(int t=min(u,v);t<n;t++){
        Z c=p[t];
        if(t>=u)c=plusZ(c,p[t-u]);
        if(t>=v)c=plusZ(c,p[t-v]);
        if(t>=u+v)c=minusZ(c,p[t-u-v]);
        p[t]=c;
    }
}

vector<vector<Poly>> B;
void init(int n){
    B.resize(n+1);
    for(int i=0;i<=n;i++){
        B[i].resize(i+1);B[i][0]={1};
        for(int a=1;a<=i;a++){
            B[i][a]=B[i][a-1];
            step(B[i][a],i+1-a,1,a,1);
        }
    }
}

bool cert(int h,int U,int N,int y){
    int delta_y=(2*h*h+U*U+N*N-2*y*y)/4;
    // Combine the two orders of (i,h-i) before eliminating m.
    vector<Poly>P(h+1);
    for(int Y:{y,y+2}){
        int da=(U-h-Y)/2,dc=(N-h+Y)/2;
        int lo=max({0,-da,-dc}),hi=min({h,U-da,N-dc});
        Poly p;
        for(int i=lo;i<=hi;i++){
            int a=i+da,c=i+dc;
            if(i==lo){
                if(!a||a==U)p=B[N][c];
                else if(!c||c==N)p=B[U][a];
                else abort();
            } else step(p,U-a+1,N-c+1,a,c);
            auto& f=P[max(i,h-i)];
            if(f.size()<p.size())f.resize(p.size());
            for(int t=0;t<int(p.size());t++)f[t]=Y==y?plusZ(f[t],p[t]):minusZ(f[t],p[t]);
        }
    }
    Poly w,z,g;
    for(int i=h;i>=(h+1)/2;--i){
        int j=h-i,n=delta_y-i*i-j*j;
        auto& p=P[i];trim(p);
        if(p.empty()&&w.empty())continue;
        if(!j&&!w.empty())abort();
        int len=max({int(p.size()),int(w.size())+3*(i-j+1),n+1})+2*j*(2*j-1)+2;
        if(w.empty())len=max(int(p.size()),n+1)+1;
        // Expand R_i W_{i+1}. Verify the eventual period explicitly as well.
        int period = w.empty() ? 1 : 2*j*(2*j-1);
        z.swap(w);
        bool use=!z.empty();
        z.resize(len+period);
        if(use){
            int end=len+period;
            for(int t=end-1;t>=2*i+1;--t)z[t]=minusZ(z[t],z[t-2*i-1]);
            for(int t=end-1;t>=i+1;--t)z[t]=plusZ(z[t],z[t-i-1]);
            for(int t=j;t<end;t++)z[t]=minusZ(z[t],z[t-j]);
            for(int t=2*j-1;t<end;t++)z[t]=plusZ(z[t],z[t-2*j+1]);
        }
        // Generate the least coefficient allowed by both string tests.
        w.resize(len);
        g.resize(len);
        Z S=0;
        for(int t=0;t<len;t++){
            if(t<int(p.size()))S=plusZ(S,p[t]);
            S=minusZ(S,z[t]);
            int i1=min(t-1,n-1-t),i2=min(t-1,n-2*j-3-t);
            w[t]=max(i2>=0?w[i2]:Z(0),minusZ(i1>=0?g[i1]:Z(0),S));
            g[t]=S=plusZ(S,w[t]);
            if(w[t]<0 || S<0 || (i1>=0 && S<g[i1]) || (i2>=0 && w[t]<w[i2]))abort();
        }
        // Check a complete further period with zero new w coefficients.
        for(int t=len;t<len+period;++t){
            S=minusZ(S,z[t]);
            if(S<g[t-period])abort();
        }
        trim(w);
    }
    return w.empty();
}

int main(int argc,char**argv){
    int H=argc>1?atoi(argv[1]):20;
    if(H<1||H>64)return 2;
    init(2*H);
    atomic<int> next(1),count(0);
    auto run=[&](){
        for(;;){
            int h=next++;
            if(h>H)break;
            int ok=0;
            for(int U=0;U<=h;U++)for(int N=U;N<=2*h-U;N+=2){
                if(U==N||(!U&&N==2*h))continue; // analytic cases
                for(int y=(h-U)%2;y<(U+N)/2;y+=2){
                    if(!cert(h,U,N,y)){
                        cerr<<"Failure "<<h<<" "<<U<<" "<<N<<" "<<y<<endl;
                        abort();
                    }
                    ++ok;
                }
            }
            count+=ok;
        }
    };
    vector<thread> workers;
    for(int i=0;i<6;i++)workers.emplace_back(run);
    for(auto& t:workers)t.join();
    cout<<"Verified "<<count<<" certificates through h = "<<H<<endl;
}

