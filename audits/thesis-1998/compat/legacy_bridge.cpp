#include <cmath>
#include <complex>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <limits>
#include <type_traits>
using complex = std::complex<double>;
using std::exp; using std::pow; using std::sqrt; using std::sin; using std::cos;
using std::real; using std::imag;
using WORD = std::uint16_t;
using BYTE = std::uint8_t;
#define huge
// Borland complex accepted integral scalars; std::complex<T> requires T.
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator/(complex a,T b){return a/double(b);}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator*(complex a,T b){return a*double(b);}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator*(T a,complex b){return double(a)*b;}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator+(complex a,T b){return a+double(b);}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator+(T a,complex b){return double(a)+b;}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator-(complex a,T b){return a-double(b);}
template<class T, std::enable_if_t<std::is_arithmetic_v<T> && !std::is_same_v<T,double>,int> =0>
complex operator-(T a,complex b){return double(a)-b;}
#include "FFT2.HPP"
#ifdef FINAL_VERSION
#include "ANALYT.HPP"
#endif
template<class T> struct Array3 {
    std::vector<T> data; std::vector<T*> rows; std::vector<T**> planes;
    Array3(int z,int y,int x):data(z*y*x),rows(z*y),planes(z){
        for(int i=0;i<z;i++){planes[i]=rows.data()+i*y;
            for(int j=0;j<y;j++)rows[i*y+j]=data.data()+(i*y+j)*x;}
    }
};
static int exponent(int n){
    if(n<=0 || n>=32768 || (n&(n-1)))return -1;
    int m=0;while(n>1){++m;n>>=1;}return m;
}
extern "C" int transform(int z,int y,int x,int inverse,const double* input,double* output){
    int mz=exponent(z),my=exponent(y),mx=exponent(x);
    if(mz<0||my<0||mx<0)return -1;
    Array3<complex> a(z,y,x),b(z,y,x);
    for(size_t i=0;i<a.data.size();++i)a.data[i]=complex(input[2*i],input[2*i+1]);
    int rc=-1;
#ifdef FINAL_VERSION
    if(z>1)rc=inverse?ifft3(a.planes.data(),b.planes.data(),mz,my,mx):fft3(a.planes.data(),b.planes.data(),mz,my,mx);
    else rc=inverse?ifft2(a.rows.data(),b.rows.data(),my,mx):fft2(a.rows.data(),b.rows.data(),my,mx);
#else
    if(z!=1)return -1;
    if(inverse){
#ifdef HAS_INVERSE
        rc=ifft2(a.rows.data(),b.rows.data(),my,mx);
#else
        return -1;
#endif
    }else{
        Array3<double> r(z,y,x);
        for(size_t i=0;i<a.data.size();++i){if(a.data[i].imag()!=0)return -1;r.data[i]=a.data[i].real();}
        rc=fft2(r.rows.data(),b.rows.data(),my,mx);
    }
#endif
    if(!rc)for(size_t i=0;i<b.data.size();++i){output[2*i]=b.data[i].real();output[2*i+1]=b.data[i].imag();}
    return rc;
}
#ifdef FINAL_VERSION
extern "C" void bloch(int driven,double t,const double* in,double T1,double T2,double M0,double B1,double dB0,double* out){
    SPACE mp{in[0],in[1],in[2]},m;
    if(driven)solut1R(&m,t,mp,T1,T2,M0,B1,dB0);
    else solut0(&m,t,mp,T1,T2,M0,dB0);
    out[0]=m.x;out[1]=m.y;out[2]=m.z;
}
extern "C" void legacy_roots(double alpha,double beta,double delta,double* out){
    complex a,b,s; roots(a,b,s,alpha,beta,delta);
    out[0]=a.real();out[1]=a.imag();out[2]=b.real();out[3]=b.imag();out[4]=s.real();out[5]=s.imag();
}
#endif
