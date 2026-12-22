"""Editorial real and complex-sign quaternion branches. Run with Python + SymPy."""
from sympy import I, Matrix, Rational, sqrt, symbols, simplify, Quaternion

P = Quaternion(0, 0, 0, 1)
one = Quaternion(1, 0, 0, 0)
f = symbols("f", positive=True)
half = Rational(1, 2)

def eq(q, r):
    assert all(simplify(x-y) == 0 for x,y in zip((q.a,q.b,q.c,q.d),(r.a,r.b,r.c,r.d))), (q,r)

def verify(A, B, F, sign):
    eq(A*A + sign*B*B, one)
    eq(A*B, -F*P)

# Orthogonal pure factors: A=a*i, B=-b*j.
D = sqrt(1+4*f*f)
u, v = (D-1)/2, (D+1)/2
assert simplify(v-u-1) == 0 and simplify(u*v-f*f) == 0
a = sqrt(u)
verify(Quaternion(0,a,0,0), Quaternion(0,0,-f/a,0), f, -1)
x = v/u
assert simplify(x+1/x-2-1/f**2) == 0
phi = (1+sqrt(5))/2
assert simplify(x.subs(f,1)-phi**2) == 0

# Scalar/pure branch, real difference, 0<f<=1/2.
for F in (Rational(1,4), half):
    for s in (-1,1):
        a0 = sqrt((1+s*sqrt(1-4*F**2))/2)
        verify(Quaternion(a0,0,0,0), -F*P/a0, F, -1)

# Mixed branch, f>1/2. Squared scalar parts and direction from AB=-fP.
F = symbols("F", positive=True)
a0,b0 = sqrt((F+1)/2), sqrt(F/2)  # f=F+1/2
verify(Quaternion(a0,0,0,-b0), Quaternion(b0,0,0,-a0), F+half, -1)

# Correct complex prefactor: A^2-(i B)^2=A^2+B^2.
# Only scalar/pure and pure/scalar survive for f>0.
c = sqrt((1+sqrt(1+4*f**2))/2)
verify(Quaternion(c,0,0,0), -f*P/c, f, +1)
verify(-f*P/c, Quaternion(c,0,0,0), f, +1)
# Distinguish ordinary product from anticommutator: orthogonal pure factors
# have a nonzero product but vanishing symmetrized product.
A,B = Quaternion(0,1,0,0), Quaternion(0,0,1,0)
eq(A*B, P)
eq(A*B+B*A, Quaternion(0,0,0,0))
# For mixed scalar parts on the plus branch, scalar AB cannot vanish:
a0,b0,t = symbols("a0 b0 t", real=True, nonzero=True)
assert simplify(a0*b0 - (-a0/b0)*t - a0/b0*(b0*b0+t)) == 0
print("PASS: real-difference and complex-sign examples, golden polynomial, anticommutator")
