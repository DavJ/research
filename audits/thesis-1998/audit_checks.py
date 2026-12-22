"""Audit 1998 Mathcad, FFT, Bloch and phantom samples without running legacy EXEs.

Requires Python, NumPy, SciPy and a C++17 compiler (g++).
Run: python audits/thesis-1998/audit_checks.py --root .
Legacy numerical kernels are built in temporary folders, with platform shims
only. Originals and historical binary executables are never modified or run.
"""
from pathlib import Path
import argparse
import ctypes as C
import csv
import hashlib
import itertools
import re
import shutil
import struct
import subprocess
import tempfile
import numpy as np
from scipy.linalg import expm

HERE=Path(__file__).resolve().parent
DIPL=Path("thesis-1998/DIPLOMKA")
GAMMA=2.675e8
A=np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")

def verify(root):
    with (HERE/"sources.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    for row in rows:
        b=(root/row["path"]).read_bytes()
        assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==row["sha"],row["path"]
    print(f"{len(rows)} exact source blobs verified.")
    return root/DIPL

def compile_lib(base,work,name,flags):
    out=work/name
    out.mkdir()
    for f in ("FFT2.HPP","ANALYT.HPP"):
        if (base/name/f).exists():shutil.copyfile(base/name/f,out/f)
    libpath=out/"legacy.so"
    subprocess.run(["g++","-std=c++17","-shared","-fPIC","-O2",*flags,
                    "-I"+str(out),"-I"+str(HERE/"compat"),
                    str(HERE/"compat/legacy_bridge.cpp"),"-o",str(libpath)],check=True)
    lib=C.CDLL(str(libpath))
    lib.transform.argtypes=[C.c_int,C.c_int,C.c_int,C.c_int,A,A]
    lib.transform.restype=C.c_int
    if name=="DIPL3":
        lib.bloch.argtypes=[C.c_int,C.c_double,A,C.c_double,C.c_double,C.c_double,C.c_double,C.c_double,A]
        lib.bloch.restype=None
        lib.legacy_roots.argtypes=[C.c_double,C.c_double,C.c_double,A]
        lib.legacy_roots.restype=None
    return lib

def transform(lib,x,inverse=False):
    x=np.ascontiguousarray(x,dtype=np.complex128)
    z,y,n=x.shape
    out=np.empty_like(x)
    rc=lib.transform(z,y,n,int(inverse),x.view(np.float64),out.view(np.float64))
    if rc!=0: raise ValueError(f"legacy transform returned {rc}")
    return out

def fft_checks(libs):
    rng=np.random.default_rng(1998)
    maximum=0.
    count=0
    for name,lib in libs.items():
        shapes=[(1,1,1),(1,1,8),(1,4,8),(1,8,4),(1,64,64)]
        if name=="DIPL3":shapes += [(2,4,8),(8,4,2),(4,1,8),(16,16,16)]
        for shape in shapes:
            axes=(-2,-1) if shape[0]==1 else (-3,-2,-1)
            x=rng.normal(size=shape)
            if name=="DIPL3":x=x+1j*rng.normal(size=shape)
            f=transform(lib,x)
            ref=np.fft.fftn(x,axes=axes)
            maximum=max(maximum,np.max(np.abs(f-ref)))
            np.testing.assert_allclose(f,ref,rtol=2e-12,atol=2e-11)
            np.testing.assert_allclose(np.sum(np.abs(f)**2)/np.prod([shape[i] for i in axes]),
                                       np.sum(np.abs(x)**2),rtol=2e-12)
            count+=1
            if name!="FFT2":
                g=transform(lib,f,True)
                np.testing.assert_allclose(g,x,atol=2e-12,rtol=2e-12)
                count+=1
        print(f"{name}: FFT kernels agree with NumPy; tested {len(shapes)} shapes.")
    # Guard the reference interface against silently rounding non-powers of two.
    try:transform(libs["DIPL3"],np.ones((1,3,5)))
    except ValueError:pass
    else:raise AssertionError("non-radix-two shape accepted")
    print(f"{count} transform comparisons and forward Parseval checks PASS; max absolute FFT error {maximum:.3g}.")

def histogram_curve(x,a,n=127):
    """Stable extension of PREVCHAR.MCD for positive a, x in [0,1]."""
    x=np.asarray(x,dtype=float)
    if a<=0 or np.any((x<0)|(x>1)):raise ValueError("outside historical domain")
    if a==1:return n*x
    v=np.log(a)*n
    if v>700: # avoid exp overflow at extreme parameter values
        with np.errstate(divide="ignore"):
            return np.logaddexp(np.log1p(-x),np.log(x)+v)/np.log(a)
    return np.log1p(x*np.expm1(v))/np.log(a)

def mathcad(base):
    text=(base/"WORD/PREVCHAR.MCD").read_bytes().decode("ascii")
    assert "^(127)" in text and "0.005;1" in text
    x=np.linspace(0,1,201)
    for a in [.97,.98,.99,.999,1,1.001,1.01,1.02,1.05,1+1e-12]:
        y=histogram_curve(x,a)
        np.testing.assert_allclose(y[[0,-1]],[0,127],atol=2e-12)
        assert np.all(np.diff(y)>0)
        if a!=1 and a!=1+1e-12:
            direct=np.log((a**127-1)*x+1)/np.log(a)
            np.testing.assert_allclose(y,direct,atol=3e-11)
    np.testing.assert_allclose(histogram_curve(x,1+1e-12),127*x,atol=1e-8)
    print("PREVCHAR.MCD: 8 original curves plus linear limit/near-limit verified.")
    s=(base/"WORD/T1FREQ.MCD").read_bytes().decode("cp1250")
    coeff=[]
    for name in ("A","B"):
        match=re.search(r"\{0:"+name+r"\}NAME\)\[\(\{0:k\}NAME\):([^\x11]+)",s)
        assert match,name
        coeff.append(np.array([float(i) for i in match.group(1).split(",")]))
    aa,bb=coeff
    np.testing.assert_array_equal(aa,[.00362,.00152,.000455,.001300,.0113,.00745])
    np.testing.assert_array_equal(bb,[.3082,.3477,.4203,.3618,.1743,.2488])
    f=np.array([1.,10.,64.,100.])
    t1=aa[None,:]*(f[:,None]*1e6)**bb[None,:]
    assert np.all(np.diff(t1,axis=0)>0) and np.all(t1>0)
    print("T1FREQ.MCD: all six historical coefficient pairs evaluated, plot selects indices 1,2,3,5,6.")
    for freq,row in zip(f,t1):print(f"  {freq:g} MHz: "+", ".join(f"{r:.6f}" for r in row)+" (historical model seconds)")

def exact_bloch(M,t,T1,T2,M0,B1,dB0):
    """Stable affine Bloch solution in original coordinate/sign convention.
    No division by B1, M0, eigenvalue gap or cubic discriminant.
    """
    if T1<=0 or T2<=0:raise ValueError("relaxation times must be positive")
    w1=GAMMA*B1; w0=GAMMA*dB0
    # Physical (Mx,My,Mz): normalized source used v=-My/M0.
    G=np.array([[-1/T2,w0,0],[-w0,-1/T2,w1],[0,-w1,-1/T1]])
    H=np.zeros((4,4));H[:3,:3]=G;H[2,3]=M0/T1
    return (expm(H*t)@np.r_[M,1])[:3]

def old_bloch(lib,driven,t,M,T1,T2,M0,B1,dB0):
    out=np.empty(3)
    lib.bloch(int(driven),t,np.ascontiguousarray(M,dtype=float),T1,T2,M0,B1,dB0,out)
    return out

def bloch_checks(lib):
    rng=np.random.default_rng(2212)
    for i in range(32):
        M=rng.normal(size=3); T1,T2=10**rng.uniform(-1,1,2)
        dB0=rng.uniform(-2,2)/GAMMA;t=rng.uniform(0,2);M0=rng.uniform(0,2)
        np.testing.assert_allclose(old_bloch(lib,False,t,M,T1,T2,M0,0,dB0),
                                   exact_bloch(M,t,T1,T2,M0,0,dB0),rtol=1e-12,atol=1e-12)
    print("solut0: 32 compiled historical cases agree with augmented matrix exponential.")
    M=np.array([.2,-.1,.8]); M0=1.; B1=1/GAMMA; T1=1.; T2=.5; dB0=0.
    h=1e-7
    old=old_bloch(lib,True,h,M,T1,T2,M0,B1,dB0)
    new=exact_bloch(M,h,T1,T2,M0,B1,dB0)
    np.testing.assert_allclose((old-M)/h,-(new-M)/h,atol=2e-6)
    print("solut1R derivative at t=0 (historical, expected):",(old-M)/h,(new-M)/h)
    for t in [.1,1.]:
        old=old_bloch(lib,True,t,M,T1,T2,M0,B1,dB0)
        new=exact_bloch(M,t,T1,T2,M0,B1,dB0)
        assert np.linalg.norm(old-new)>.1
        print(f"  t={t}: historical {old}, reference {new}, L2 error {np.linalg.norm(old-new):.6g}")
    bad=old_bloch(lib,True,.1,M,.25,1,1,B1,.1*B1)
    assert not np.all(np.isfinite(bad))
    assert np.all(np.isfinite(exact_bloch(M,.1,.25,1,1,B1,.1*B1)))
    print("solut1R: expected counterexamples confirmed (reversed derivative and nonfinite three-real-root case).")
    # Independent reference checks: exact semigroup, affine steady state,
    # and contraction of state differences, including zero drive and degenerate rates.
    for i in range(100):
        M=rng.normal(size=3); delta=rng.normal(size=3)
        T1,T2=10**rng.uniform(-1,1,2); M0=rng.uniform(0,2)
        B1=rng.uniform(-4,4)/GAMMA; dB0=rng.uniform(-4,4)/GAMMA
        t,u=rng.uniform(0,2,2)
        f=lambda m,dt:exact_bloch(m,dt,T1,T2,M0,B1,dB0)
        np.testing.assert_allclose(f(f(M,t),u),f(M,t+u),atol=2e-12,rtol=2e-12)
        bound=np.exp(-min(1/T1,1/T2)*t)*np.linalg.norm(delta)
        assert np.linalg.norm(f(M+delta,t)-f(M,t)) <= bound+1e-12
    np.testing.assert_allclose(exact_bloch([0,0,1],1,1,1,1,0,0),[0,0,1],atol=1e-14)
    print("Replacement affine Bloch reference: 100 semigroup and contraction cases PASS.")

def read_grid(path,dtype,components=1):
    b=path.read_bytes()
    if len(b)<6: raise ValueError("missing dimensions")
    nx,ny,nz=struct.unpack_from("<3H",b)
    if min(nx,ny,nz)<1:raise ValueError("empty grid")
    shape=(nz,ny,nx)+((components,) if components>1 else ())
    expected=6+np.prod(shape,dtype=np.int64)*np.dtype(dtype).itemsize
    if len(b)!=expected:raise ValueError("payload size mismatch")
    return np.frombuffer(b,dtype=dtype,offset=6).reshape(shape)

def phantom(base,lib):
    ex=base/"EXAMPLES"
    tissue=read_grid(ex/"FANTOM2D.NMR","<f4",3)
    archived=read_grid(ex/"FANTOM2D.CPL","<c16")
    signal=read_grid(ex/"SIGNÁL2D.CPL","<c16")
    assert tissue.shape==(1,64,64,3) and archived.shape==(1,64,64) and signal.shape==(16,16,16)
    b=(ex/"FANTOM2D.BOD").read_bytes()
    nx,ny,nz=struct.unpack_from("<3H",b)
    assert len(b)==6+256*21+nx*ny*nz*5
    entries=np.frombuffer(b,offset=6,count=256,dtype=[("index","u1"),("name","S20")])
    assert len(np.unique(entries["index"]))==256
    vox=np.frombuffer(b,offset=6+256*21,dtype=[("id","u1"),("temperature","<f4")]).reshape(nz,ny,nx)
    unique,counts=np.unique(vox["id"],return_counts=True)
    print("FANTOM2D.BOD dimensions, label counts:",(nx,ny,nz),list(zip(unique.tolist(),counts.tolist())))
    print("FANTOM2D.NMR material values (T1,T2,M0), counts:",np.unique(tissue.reshape(-1,3),axis=0,return_counts=True))
    mask=tissue[...,2]>1e-10
    assert np.unique(vox["id"][mask]).size==1 and np.unique(vox["id"][~mask]).size==1
    assert np.all(np.isfinite(archived)) and np.all(np.isfinite(signal))
    corr=np.corrcoef(abs(archived).ravel(),mask.ravel())[0,1]
    assert corr>.95
    print(f"Archived FANTOM2D.CPL magnitude versus tissue mask Pearson r={corr:.9f} (descriptive, not clinical).")
    # Exact legacy phase correction for centered voxel index (N-1)/2.
    for shape in [(1,8,16),(4,8,16)]:
        rng=np.random.default_rng(123); x=rng.normal(size=shape)+1j*rng.normal(size=shape)
        axes=tuple(i for i,n in enumerate(shape) if n>1)
        idx=np.indices(shape);phi=sum(np.pi*(1/n-1)*idx[i] for i,n in enumerate(shape) if n>1)
        # Signal sampled at k=0..N-1 from centered positions j-(N-1)/2.
        centered=np.fft.fftn(x,axes=axes)*np.exp(-1j*phi)
        np.testing.assert_allclose(transform(lib,centered*np.exp(1j*phi),True),x,atol=2e-12)
    idx=np.indices(signal.shape)
    phi=sum(np.pi*(1/n-1)*idx[i] for i,n in enumerate(signal.shape))
    recon=transform(lib,signal*np.exp(1j*phi),True)
    np.testing.assert_allclose(recon,np.fft.ifftn(signal*np.exp(1j*phi)),atol=2e-12)
    np.testing.assert_allclose(transform(lib,recon),signal*np.exp(1j*phi),atol=2e-12)
    print("Archived 16^3 complex sample: phase-corrected 3D inverse agrees with NumPy; roundtrip PASS.")
    return tissue,archived,signal,recon

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=HERE.parents[1])
    p.add_argument("--figure",type=Path,help="optional descriptive phantom PNG")
    a=p.parse_args()
    base=verify(a.root.resolve())
    mathcad(base)
    with tempfile.TemporaryDirectory() as d:
        work=Path(d)
        libs={name:compile_lib(base,work,name,flags) for name,flags in
              [("FFT2",[]),("IFFT2~1",["-DHAS_INVERSE"]),("DIPL3",["-DFINAL_VERSION"])]}
        fft_checks(libs)
        bloch_checks(libs["DIPL3"])
        tissue,archived,_,recon=phantom(base,libs["DIPL3"])
        if a.figure:
            import matplotlib.pyplot as plt
            fig,axs=plt.subplots(1,3,figsize=(10,3.8))
            for ax,img,name in zip(axs,[tissue[0,:,:,2],abs(archived[0]),abs(recon[8])],
                                   ["1998 tissue: M0","1998 archived complex magnitude","16³ sample: reconstructed slice"]):
                ax.imshow(img,cmap="gray");ax.set_title(name,fontsize=10);ax.axis("off")
            fig.tight_layout();fig.savefig(a.figure,dpi=150);plt.close(fig)

if __name__=="__main__":main()
