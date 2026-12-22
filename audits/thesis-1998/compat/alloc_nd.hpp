// Allocation shim, not a port or test of the original allocator.
#pragma once
inline complex** CplxAlloc_2D(long int rows,long int cols){
    auto p=new complex*[rows];auto data=new complex[rows*cols]{};
    for(long int i=0;i<rows;i++)p[i]=data+i*cols;
    return p;
}
inline void CplxDealloc_2D(complex** p,long int=0,long int=0){
    delete[] p[0];delete[] p;
}
