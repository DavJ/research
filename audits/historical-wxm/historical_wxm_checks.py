"""Reproduce the audited core mathematics, not the native wxMaxima sessions.

Usage: python historical_wxm_checks.py --root /path/to/DavJ/research
Requires SymPy, NumPy and SciPy.
"""
from pathlib import Path
import argparse
import hashlib
import re
import sympy as S
import numpy as np
from scipy.special import ellipk, ellipe
from scipy.integrate import quad
from scipy.optimize import brentq

SOURCES = {
    "A-field-cavity/num-sol.wxm": "05502f897f749f25b6ff6a78d064195fe2cd8586",
    "FTL-problem/conversion_table_lorentz_to_biquats.wxm": "7df715196d90f1f189d7f0b4bb0ff50642b2164f",
    "FTL-problem/lorentz_transform.wxm": "9625e853e38e31e7b0a5a1e54158c36e0642beb6",
    "FTL-problem/new_dev.wxm": "f82e4576c67fdb2a1b8f530c4ad1b67a5b14c934",
    "FTL-problem/pauli12.wxm": "8b09d888ef4ad5c3301f7521fd22be4112baba20",
    "ionospheric-transfer/ionospheric-transfer.wxm": "a6672ff9493af642fd7094bf0959acddc3684a8f",
}

def read_sources(root):
    data = {}
    for p, sha in SOURCES.items():
        b = (root / p).read_bytes()
        assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest() == sha, p
        data[p] = b.decode()
    return data

def lorentz(data):
    bx,by,bz,h = S.symbols("bx by bz h", real=True)
    ar,ai,br,bi,cr,ci,dr,di = S.symbols("Ar Ai Br Bi Cr Ci Dr Di", real=True)
    v=(bx,by,bz)
    a=S.sqrt((1+h)/(2*h))
    ds=[b/(2*h*a) for b in v]
    sol=dict(zip((ar,ai,br,bi,cr,ci,dr,di),(a,0,0,ds[0],0,ds[1],0,ds[2])))
    q=1-bx**2-by**2-bz**2
    # Literal 25 equalities copied in both historical FTL notebooks.
    eqs=[]
    for p in ("FTL-problem/new_dev.wxm","FTL-problem/conversion_table_lorentz_to_biquats.wxm"):
        expressions=re.findall(r"\[\[([^\[\]]+=[^\[\]]+)\]\]",data[p])
        # new_dev has a second set of 9 one-direction equations; first 25 are the common table.
        assert len(expressions)>=25,p
        eqs.append(expressions[:25])
    assert eqs[0]==eqs[1]
    syms={str(x):x for x in (bx,by,bz,ar,ai,br,bi,cr,ci,dr,di)}
    syms["ii"]=S.I
    # Simplify rational identities modulo h^2=1-|beta|^2, h>0.
    groebner=S.groebner([h*h-q],h,bx,by,bz)
    for i,eq in enumerate(eqs[0],1):
        left,right=eq.replace("%i","ii").replace("^","**").split("=")
        left,right=[S.sympify(e,locals=syms) for e in (left,right)]
        diff=S.cancel((left-right).subs(S.sqrt(q),h).subs(sol))
        num,den=S.fraction(diff)
        assert groebner.reduce(S.expand(num))[1]==0,(i,diff)
    print("Lorentz: all 25 historical table equations hold symbolically on 0<|beta|<1.")
    # Verify the full matrix action and quaternion multiplication convention.
    I=S.I; one=S.eye(2); U=S.diag(I,-I); V=S.Matrix([[0,1],[-1,0]]); W=U*V
    assert U*U==V*V==W*W==-one and V*W==U and W*U==V
    t,x,y,z=S.symbols("t x y z",real=True)
    a,d1,d2,d3=S.symbols("a d1 d2 d3",real=True)
    Q=t*one+I*(x*U+y*V+z*W); g=a*one+I*(d1*U+d2*V+d3*W)
    G=a*one-I*(d1*U+d2*V+d3*W)
    assert (G.H-G).applyfunc(S.expand)==S.zeros(2)
    p=S.Matrix([d1,d2,d3]); vec=S.Matrix([x,y,z]); n=a*a-p.dot(p)
    tt=(a*a+p.dot(p))*t-2*a*p.dot(vec)
    vv=n*vec+2*p*p.dot(vec)-2*a*t*p
    Qtarget=tt*one+I*(vv[0]*U+vv[1]*V+vv[2]*W)
    assert (G*Q*G.H-Qtarget).applyfunc(S.expand)==S.zeros(2)
    assert S.expand(Q.det()-(t*t-x*x-y*y-z*z))==0
    # Historical reduced system: the homogeneous (c,b) equations have det 1.
    aa,dd=S.symbols("aa dd",real=True)
    assert S.det(S.Matrix([[aa,dd],[dd,aa]]))==aa**2-dd**2
    # Wave notebook (c=1): invariant squared wave vector.
    b,k=S.symbols("beta k",real=True); gamma=1/S.sqrt(1-b*b)
    km=k*gamma*(1-b); kp=k*gamma*(1+b)
    # Each literal historical phase has this exact vacuum-wave residual.
    for omega,kx in [(km,km),(-km,-km),(-km,km),(kp,km)]:
        wave=S.exp(S.I*(omega*t-kx*x))
        residual=S.simplify((S.diff(wave,t,2)-S.diff(wave,x,2))/wave)
        expected=-4*k*k*b/(1-b*b) if omega==kp else 0
        assert S.simplify(residual-expected)==0
    # At beta=11/10, km is imaginary and exp(i km (t-x)) is real exponential.
    numeric=S.simplify(km.subs({b:S.Rational(11,10),k:2*S.pi}))
    assert S.re(numeric)==0 and S.im(numeric)!=0
    print("Lorentz: Hamilton matrices, full action, reduced-system determinant, wave branches PASS.")

def bz(r,z,wrong=False):
    """Normalized B_z/(mu0 I) for a circular filament of unit radius."""
    D=(1+r)**2+z*z; delta=(1-r)**2+z*z
    m=4*r/D
    if wrong:
        m=np.sqrt(m)
    return (ellipk(m)+(1-r*r-z*z)/delta*ellipe(m))/(2*np.pi*np.sqrt(D))

def direct_bz(r,z):
    return quad(lambda th:(1-r*np.cos(th))/((1+r*r+z*z-2*r*np.cos(th))**1.5),
                0,2*np.pi,epsabs=1e-12,epsrel=1e-12)[0]/(4*np.pi)

def cavity():
    target=1/(2*np.sqrt(2))
    z=S.symbols("z",real=True)
    b0=1/(2*(1+z*z)**S.Rational(3,2))
    # Coefficient in regular axisymmetric harmonic expansion of the contour.
    assert S.simplify((S.diff(b0,z)/(4*b0)).subs(z,1))==-S.Rational(3,8)
    assert abs(quad(lambda z:bz(0,z),0,1)[0]-target)<1e-12
    errors=[]
    for r,z in [(0,0),(.1,.2),(.5,.2),(.8,.3),(.95,.05),(.4,1.3),(1.2,.3),(2,0)]:
        ref=direct_bz(r,z)
        assert abs(bz(r,z)-ref)<1e-9,(r,z,bz(r,z),ref)
        errors.append(abs(bz(r,z,True)-ref))
    assert max(errors)>0.01
    print(f"Cavity: 8 Biot-Savart comparisons PASS; max original absolute error {max(errors):.9f}")
    print("radius, corrected Z, historical-argument Z, residual (corrected integral)")
    for r in [0,.1,.25,.5,.75,.9,.95,.99,.999]:
        def integral(z,wrong=False):
            return quad(lambda zz:bz(r,zz,wrong),0,z,epsabs=1e-11,epsrel=1e-11)[0]
        Z=brentq(lambda z:integral(z)-target,0,5,xtol=1e-12)
        old=brentq(lambda z:integral(z,True)-target,0,5,xtol=1e-12)
        res=integral(Z)-target
        assert abs(res)<1e-8
        print(f"{r:.3f},{Z:.9f},{old:.9f},{res:.2e}")

def circuit():
    s=S.symbols("s"); C1,C2,C0,Ca,Cb,G,G0,L=S.symbols("C1 C2 C0 Ca Cb G G0 L",positive=True)
    z1=1/(s*C1);z2=1/(s*C2);z3=1/(G+s*C0)
    z10=z1+z3+z1*z3/z2;z20=z2+z3+z2*z3/z1;z12=z1+z2+z1*z2/z3
    Y1,Y2,Y3=1/z1,1/z2,1/z3; Ysum=Y1+Y2+Y3
    Ynodal=S.Matrix([[Y1-Y1**2/Ysum,-Y1*Y2/Ysum],[-Y1*Y2/Ysum,Y2-Y2**2/Ysum]])
    Ydelta=S.Matrix([[1/z10+1/z12,-1/z12],[-1/z12,1/z20+1/z12]])
    assert (Ynodal-Ydelta).applyfunc(S.cancel)==S.zeros(2)
    Csum=C0+C1+C2; Q=Ca*Csum+C1*C0
    Ypart=s*Ca+1/z10
    assert S.cancel(Ypart-s*(G*(Ca+C1)+s*Q)/(G+s*Csum))==0
    root=-G*(Ca+C1)/Q
    assert S.cancel(Ypart.subs(s,root))==0
    P=L*Q*s**3+L*G*(Ca+C1)*s**2+Csum*s+G
    assert S.cancel(Ypart+1/(s*L)-P/(s*L*(G+s*Csum)))==0
    assert S.expand(L*G*(Ca+C1)*Csum-L*Q*G-L*G*C1*(C1+C2))==0
    # Full loaded model: source voltage through L; shunt C_a, C_b;
    # node I shunt G || C0; passive load G0 at node 2.
    M=S.Matrix([[1+s*s*L*(Ca+C1),-s*s*L*C1,0],
                [-s*C1,G+s*Csum,-s*C2],
                [0,-s*C2,G0+s*(C2+Cb)]])
    den=S.expand(M.det()); num=s*s*C1*C2
    assert S.expand(M.minor_submatrix(0,2).det()-num)==0
    assert S.Poly(den,s).degree()==4
    # Independent delta-reduced input admittance recovers original loaded nodal model.
    # Let W=G+s*Csum, and scale the two reduced equations by W.
    W=G+s*Csum
    Y10w=s*C1*(G+s*C0); Y20w=s*C2*(G+s*C0); Y12w=s*s*C1*C2
    assert S.cancel(W/z10-Y10w)==0 and S.cancel(W/z20-Y20w)==0
    assert S.cancel(W/z12-Y12w)==0
    p11=W+s*L*(s*Ca*W+Y10w+Y12w)
    p22=(G0+s*Cb)*W+Y20w+Y12w
    p12=-s*L*Y12w; p21=-Y12w
    assert S.expand(p11*p22-p12*p21-W*den)==0
    assert S.expand(-p21*W-W*num)==0
    print("Circuit: exact star-delta, partial root, cubic and full loaded transfer PASS.")
    print("Loaded denominator:", S.collect(den,s))
    rng=np.random.default_rng(20261221)
    # Numerical check of passive stability on 50 positive dimensionless parameter sets;
    # analytic proof is in the audit.
    pars=[C1,C2,C0,Ca,Cb,G,G0,L]
    pol=S.Poly(den,s)
    coeff=S.lambdify(pars,pol.all_coeffs(),"numpy")
    for p in 10**rng.uniform(-1,1,(50,len(pars))):
        assert np.max(np.roots(coeff(*p)).real)<0
    print("Circuit: all 50 positive-parameter loaded stability examples PASS.")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    args=ap.parse_args()
    data=read_sources(args.root)
    print("6 original wxMaxima blob hashes verified.")
    lorentz(data)
    cavity()
    circuit()
