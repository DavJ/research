"""Reproduce the 1998 thesis section 2.4.2.1 errata in a temporary build.

Run alongside audit_checks.py: python audits/thesis-1998/bloch_errata_checks.py --root .
Requires NumPy, SciPy, SymPy, g++ (same compatibility shims as audit_checks.py).
The historical DOC and C++ source files are never altered.
"""
from pathlib import Path
import argparse
import hashlib
import shutil
import tempfile

import numpy as np
import sympy as sp

from audit_checks import DIPL, GAMMA, compile_lib, exact_bloch, old_bloch

DOCS = {
    "WORD/KAPIT2.DOC": "ee4952a65f68256a7a2e99b235135a2b33e9d27d",
    "WORD/PØÍLOHAC.DOC": "4b97f152dc665b20c1a9a461368ea858ce62a7d7",
}
def verify_doc(base):
    for rel, sha in DOCS.items():
        b = (base / rel).read_bytes()
        assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == sha
    print("Chapter 2 and appendix C: exact historical document hashes verified.")

def symbolic():
    p,a,b,s,al,be,d,u,v,m = sp.symbols("p a b s alpha beta delta u v m")
    K = sp.Matrix([[-be,-d,0],[d,-be,-1],[0,1,-al]])
    f = sp.Matrix([0,0,al]); q = sp.Matrix([u,v,m])
    P = (p*sp.eye(3)-K).det()
    assert sp.expand(P-((p+al)*(p+be)**2+(p+be)+d*d*(p+al))) == 0
    D = al*sp.Matrix([d,-be,d*d+be*be])/(al*(be*be+d*d)+be)
    assert (K*D+f).applyfunc(sp.simplify) == sp.zeros(3,1)
    theta=al-be
    x=theta*(9-2*theta**2-18*d**2)/54
    y2=27*(4*(d**2+1)**3+theta**2*(4*d**2*(2*d**2+theta**2-5)-1))/54**2
    phi=(3*(d*d+1)-theta**2)/9
    assert sp.simplify(y2-(x*x+phi**3)) == 0
    numer = (-a*sp.eye(3)-K).adjugate()*(a*q-f)
    # From p.15, where a,b are decay rates and the pole is -a.
    A_print = sp.Matrix([
        a*u*(1+(al-a)*(be-a))-d*al*(1+v*a)+d*a*(m+a*v),
        a*u*d*(al-a)+a*v*(al-a)*(be-a)-(m*a-al)*(be-a),
        a*u*d+a*v*(be-a)-(m*a-al)*((be-a)**2+d*d)])
    correction = 2*(m*a-al)*((be-a)**2+d*d)
    assert (numer-A_print-sp.Matrix([0,0,correction])).applyfunc(sp.simplify) == sp.zeros(3,1)
    A_print[2]+=correction
    assert (numer-A_print).applyfunc(sp.simplify) == sp.zeros(3,1)
    print("Symbolic checks PASS: characteristic polynomial, steady state,")
    print("Cardano radicand, and all three Laplace residue numerators after A_z sign correction.")

def replace_once(data, old, new):
    assert data.count(old)==1, old
    return data.replace(old,new)

def trial_source(original, rates=False, az=False, complex_root=False):
    data=original
    if rates:
        data=replace_once(data,b"roots(a,b,s,alpha,beta,delta);",
                          b"roots(a,b,s,alpha,beta,delta); a=-a; b=-b;")
        data=replace_once(data,b"TAU=-w1*t;",b"TAU=w1*t;")
    if az:
        data=replace_once(data,b"-(m0*a-alpha)*(pow((beta-a),2)+deltaSQ)",
                              b"+(m0*a-alpha)*(pow((beta-a),2)+deltaSQ)")
    if complex_root:
        data=replace_once(data,b"y=sqrt(27*",b"y=sqrt(complex(27*")
        data=replace_once(data,b"-1)))/54;",b"-1)),0))/54;")
    return data

def numerical(base):
    orig=(base/"DIPL3/ANALYT.HPP").read_bytes()
    rng=np.random.default_rng(1998)
    samples=[(10**rng.uniform(-1,1,2),rng.uniform(-3,3),
              rng.uniform(.01,2),rng.normal(size=3)) for _ in range(500)]
    with tempfile.TemporaryDirectory() as td:
        path=Path(td); src=path/"src"/"DIPL3";src.mkdir(parents=True)
        shutil.copyfile(base/"DIPL3/FFT2.HPP",src/"FFT2.HPP")
        for label,flags in [("rates only",(True,False,False)),
                            ("rates + A_z",(True,True,False)),
                            ("rates + A_z + complex sqrt",(True,True,True))]:
            work=path/label;work.mkdir()
            (src/"ANALYT.HPP").write_bytes(trial_source(orig,*flags))
            lib=compile_lib(src.parent,work,"DIPL3",["-DFINAL_VERSION"])
            count=[0,0,0]; max_pass=0.
            for (T1,T2),d,t,M in samples:
                result=old_bloch(lib,True,t,M,T1,T2,1.,1/GAMMA,d/GAMMA)
                ref=exact_bloch(M,t,T1,T2,1.,1/GAMMA,d/GAMMA)
                if not np.all(np.isfinite(result)): count[2]+=1;continue
                err=np.linalg.norm(result-ref)
                if err>1e-8:count[1]+=1
                else:count[0]+=1;max_pass=max(max_pass,err)
            print(f"{label}: pass/finite fail/nonfinite = {count}; max passing L2 error={max_pass:.6g}")
            if flags==(True,True,True):
                assert count==[500,0,0]
                M=np.array([.2,-.1,.8])
                for name,T1,T2,d,M0,B1 in [
                    ("repeated pole",1/3,1.,0.,1.,1/GAMMA),
                    ("zero equilibrium",1.,.5,.1,0.,1/GAMMA),
                    ("zero RF",1.,.5,.1,1.,0.)
                ]:
                    result=old_bloch(lib,True,.1,M,T1,T2,M0,B1,d/GAMMA)
                    ref=exact_bloch(M,.1,T1,T2,M0,B1,d/GAMMA)
                    assert np.all(np.isfinite(ref))
                    print(f"Edge case {name}: trial finite={np.all(np.isfinite(result))}; reference finite=True; L2 error={np.linalg.norm(result-ref):.6g}")
    assert (base/"DIPL3/ANALYT.HPP").read_bytes()==orig
    print("Original ANALYT.HPP unchanged.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,default=Path("."))
    base=parser.parse_args().root/DIPL
    verify_doc(base)
    symbolic()
    numerical(base)
